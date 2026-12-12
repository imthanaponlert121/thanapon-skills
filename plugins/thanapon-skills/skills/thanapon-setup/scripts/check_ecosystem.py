#!/usr/bin/env python3
"""Check a hub built by thanapon-setup. Python 3, standard library only.

  check_ecosystem.py [HUB_ROOT]   default: current folder

Checks the hub scaffold, the root index, every area (index, data, files),
links, placeholders and the hub CLAUDE.md token estimate.
Exit code 1 if any ERROR is reported.
"""
import re
import sys
from pathlib import Path

CLAUDE_WARN, CLAUDE_ERR = 800, 1000
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
PLACEHOLDER_RE = re.compile(r"\{\{[A-Z_]+\}\}")
SCAFFOLD = ["CLAUDE.md", "INDEX.md", "docs/INDEX.md", ".claude/settings.json"]
INDEX_NAMES = ("INDEX.md", "README.md", "MANIFEST.md")
SKIP_DIRS = {"node_modules", ".git", ".venv", "venv", "__pycache__", "dist", "build"}
NOT_AREAS = {"docs", ".claude"}
problems = []


def report(level, where, message):
    problems.append(level)
    print(f"{level} {where}: {message}")


def read(path):
    return path.read_text(encoding="utf-8-sig")


def in_project(path, area):
    """True if path is, or sits under, a code project nested inside the area.
    Every folder directly in projects/ is a project, as is any nested folder
    with .git or CLAUDE.md. The hub does not check anything inside one."""
    while path != area:
        if area.name == "projects" and path.parent == area and path.is_dir():
            return True
        if (path / ".git").exists() or (path.is_dir() and (path / "CLAUDE.md").is_file()):
            return True
        path = path.parent
    return False


def md_files(area):
    return [p for p in area.rglob("*.md")
            if not (set(p.relative_to(area).parts) & SKIP_DIRS) and not in_project(p, area)]


def check_text(md, root):
    text = read(md)
    for target in LINK_RE.findall(text):
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            continue
        target = target.split("#", 1)[0]
        if target and not (md.parent / target).exists():
            report("ERROR", md.relative_to(root), f"broken link: {target}")
    if PLACEHOLDER_RE.search(text):
        report("ERROR", md.relative_to(root), "unfilled {{PLACEHOLDER}} left in file")


def check_area(area, root):
    name = area.name
    if not (area / "INDEX.md").is_file() and not (area / "CLAUDE.md").is_file():
        report("ERROR", name, "area has neither INDEX.md nor CLAUDE.md")
    data = area / "data"
    if data.is_dir():
        if not (data / "README.md").is_file():
            report("ERROR", f"{name}/data/README.md", "missing")
        for sub in ("raw", "processed"):
            if not (data / sub).is_dir():
                report("ERROR", f"{name}/data/{sub}", "folder missing")
    files = area / "files"
    if files.is_dir() and not (files / "MANIFEST.md").is_file():
        report("ERROR", f"{name}/files/MANIFEST.md", "missing")
    # Every folder with notes needs an index.
    notes = md_files(area)
    for folder in sorted({p.parent for p in notes} - {area}):
        if not any((folder / n).is_file() for n in INDEX_NAMES):
            report("ERROR", folder.relative_to(root), "folder has notes but no INDEX.md")
    for md in notes:
        check_text(md, root)


def main(argv):
    root = Path(argv[1] if len(argv) > 1 else Path.cwd()).resolve()
    if not root.is_dir():
        print(f"ERROR {root}: not a folder")
        return 1

    for rel in SCAFFOLD:
        if not (root / rel).is_file():
            report("ERROR", rel, "missing; run thanapon-project-init at the hub root first")

    claude = root / "CLAUDE.md"
    claude_text = read(claude) if claude.is_file() else ""
    if claude.is_file():
        tokens = len(claude_text) // 4
        if tokens > CLAUDE_ERR:
            report("ERROR", "CLAUDE.md", f"about {tokens} tokens, ceiling is {CLAUDE_ERR}")
        elif tokens > CLAUDE_WARN:
            report("WARN", "CLAUDE.md", f"about {tokens} tokens, target is under {CLAUDE_WARN}")

    index = root / "INDEX.md"
    index_text = read(index) if index.is_file() else ""

    areas = sorted(
        p for p in root.iterdir()
        if p.is_dir() and p.name not in NOT_AREAS and not p.name.startswith(".")
        and p.name not in SKIP_DIRS
        and ((p / "INDEX.md").is_file() or (p / "CLAUDE.md").is_file())
    )
    if not areas:
        report("WARN", root, "no areas found; a hub needs at least one area folder")

    for area in areas:
        check_area(area, root)
        if f"{area.name}/" not in index_text:
            report("ERROR", "INDEX.md", f"hub index does not list area {area.name}/")
        if f"{area.name}/" not in claude_text:
            report("ERROR", "CLAUDE.md", f"folder map does not mention {area.name}/")

    for md in [p for p in (claude, index, root / "docs" / "INDEX.md") if p.is_file()]:
        check_text(md, root)

    errors = problems.count("ERROR")
    print(f"checked {len(areas)} area(s)")
    print(f"{errors} error(s), {problems.count('WARN')} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
