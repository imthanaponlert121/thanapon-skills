#!/usr/bin/env python3
"""Find and validate a Claude Code skills collection. Python 3, standard library only.

  validate.py --find [START]   list collections near START (default: current folder)
  validate.py [PATH]           validate the collection at or above PATH (default: current folder)

Exit code 1 if any ERROR is reported.
"""
import json
import re
import sys
from pathlib import Path

WORDS_WARN, WORDS_ERR, CHARS_ERR = 60, 100, 1024
TOKENS_WARN, TOKENS_ERR = 1500, 2500
SKIP_DIRS = {"node_modules", ".git", ".venv", "venv", "__pycache__", "dist", "build"}
REF_PREFIXES = ("references/", "templates/", "scripts/", "assets/")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

problems = []


def report(level, where, message):
    problems.append(level)
    print(f"{level} {where}: {message}")


def read(path):
    return path.read_text(encoding="utf-8-sig")


def load_json(path):
    try:
        return json.loads(read(path))
    except Exception as exc:  # noqa: BLE001
        report("ERROR", path, f"invalid JSON ({exc})")
        return None


def is_collection(path):
    return (path / ".claude-plugin" / "marketplace.json").is_file()


def skills_of(root):
    """Return {skill_name: skill_dir} for every plugin skill under root."""
    found = {}
    for sk in sorted(root.glob("plugins/*/skills/*/SKILL.md")):
        found[sk.parent.name] = sk.parent
    return found


def find_collections(start):
    start = start.resolve()
    seen, out = set(), []

    def consider(p):
        if p not in seen and is_collection(p):
            seen.add(p)
            out.append(p)

    for p in [start, *list(start.parents)[:3]]:
        consider(p)
    for depth1 in sorted(start.iterdir()) if start.is_dir() else []:
        if depth1.is_dir() and depth1.name not in SKIP_DIRS and not depth1.name.startswith("."):
            consider(depth1)
            for depth2 in sorted(depth1.iterdir()):
                if depth2.is_dir() and depth2.name not in SKIP_DIRS and not depth2.name.startswith("."):
                    consider(depth2)
    return out


def parse_frontmatter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if not m:
        return None, text
    data, key = {}, None
    for line in m.group(1).splitlines():
        if line.startswith((" ", "\t")) and key:
            data[key] = (data[key] + " " + line.strip()).strip()
            continue
        k = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not k:
            continue
        key, val = k.group(1), k.group(2).strip()
        if val in (">", "|", ">-", "|-"):
            val = ""
        data[key] = val
    return data, text[m.end():]


def check_skill(skill_dir, readme_text):
    sk = skill_dir / "SKILL.md"
    text = read(sk)
    fm, _body = parse_frontmatter(text)
    where = sk
    if fm is None:
        report("ERROR", where, "no frontmatter block")
        return
    name = fm.get("name", "")
    desc = fm.get("description", "")
    if not name:
        report("ERROR", where, "frontmatter has no name")
    else:
        if name != skill_dir.name:
            report("ERROR", where, f"name '{name}' does not match folder '{skill_dir.name}'")
        if not NAME_RE.match(name) or len(name) > 64:
            report("ERROR", where, "name must be lowercase kebab-case, 64 characters or fewer")
    if not desc:
        report("ERROR", where, "frontmatter has no description")
    else:
        quoted = desc[0] in "\"'"
        if not quoted and ": " in desc:
            report("ERROR", where, "description contains ': ' unquoted, which breaks the frontmatter")
        if quoted and desc[-1] != desc[0]:
            report("ERROR", where, "description starts with a quote but does not end with one")
        words = len(desc.split())
        if words > WORDS_ERR or len(desc) > CHARS_ERR:
            report("ERROR", where, f"description too long ({words} words, {len(desc)} characters)")
        elif words > WORDS_WARN:
            report("WARN", where, f"description is {words} words, target is under {WORDS_WARN}")
        if "use when" not in desc.lower() and "use this" not in desc.lower():
            report("WARN", where, "description has no 'Use when ...' trigger")
    tokens = len(text) // 4
    if tokens > TOKENS_ERR:
        report("ERROR", where, f"about {tokens} tokens, ceiling is {TOKENS_ERR}; move detail to references/")
    elif tokens > TOKENS_WARN:
        report("WARN", where, f"about {tokens} tokens, target is under {TOKENS_WARN}")
    if not re.search(r"^#{1,3}\s+Gotchas\b", text, re.M | re.I):
        report("WARN", where, "no Gotchas section")
    prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
    if re.search(r"\{\{[A-Z_]+\}\}", prose):
        report("ERROR", where, "unfilled {{placeholder}} left in file")
    for target in re.findall(r"\]\(([^)#\s]+)\)", text):
        if not re.match(r"^[a-z]+:", target) and not (skill_dir / target).exists():
            report("ERROR", where, f"broken link: {target}")
    for target in re.findall(r"`([^`\s]+)`", text):
        if target.startswith(REF_PREFIXES) and not any(c in target for c in "<{*>"):
            if not (skill_dir / target).exists():
                report("ERROR", where, f"referenced path does not exist: {target}")
    if name and readme_text is not None and name not in readme_text:
        report("WARN", where, "skill is not mentioned in README.md")


def check_collection(root):
    mp = root / ".claude-plugin" / "marketplace.json"
    data = load_json(mp)
    for fname in ("README.md", "CHANGELOG.md", "LICENSE", ".gitignore", ".gitattributes"):
        if not (root / fname).is_file():
            report("ERROR", root / fname, "required file is missing")
    readme = read(root / "README.md") if (root / "README.md").is_file() else None
    changelog = read(root / "CHANGELOG.md") if (root / "CHANGELOG.md").is_file() else None
    if readme is not None:
        for needle in ("Install", "License"):
            if not re.search(rf"^#{{1,4}}\s+.*{needle}", readme, re.M | re.I):
                report("WARN", root / "README.md", f"no '{needle}' heading")
    if not data:
        return
    if not data.get("name"):
        report("ERROR", mp, "no name")
    if not (data.get("owner") or {}).get("name"):
        report("ERROR", mp, "no owner.name")
    plugins = data.get("plugins") or []
    if not plugins:
        report("ERROR", mp, "no plugins listed")
    checked = 0
    for plugin in plugins:
        src = (root / plugin.get("source", "")).resolve()
        if not src.is_dir():
            report("ERROR", mp, f"plugin source not found: {plugin.get('source')}")
            continue
        pj = src / ".claude-plugin" / "plugin.json"
        if not pj.is_file():
            report("ERROR", pj, "missing plugin.json")
            continue
        meta = load_json(pj) or {}
        version = meta.get("version", "")
        if not meta.get("name"):
            report("ERROR", pj, "no name")
        if not SEMVER.match(version):
            report("ERROR", pj, f"version '{version}' is not major.minor.patch")
        elif changelog is not None and not re.search(rf"^##\s+\[?{re.escape(version)}\]?", changelog, re.M):
            report("ERROR", root / "CHANGELOG.md", f"no entry for version {version}")
        for skill_dir in sorted(p.parent for p in src.glob("skills/*/SKILL.md")):
            check_skill(skill_dir, readme)
            checked += 1
    print(f"checked {checked} skill(s) in {root.name}")


def main(argv):
    args = argv[1:]
    if args and args[0] == "--find":
        start = Path(args[1]) if len(args) > 1 else Path.cwd()
        for c in find_collections(start):
            names = ", ".join(skills_of(c)) or "no skills yet"
            print(f"{c}\t{json.loads(read(c / '.claude-plugin' / 'marketplace.json')).get('name', '?')}\t{names}")
        return 0
    start = Path(args[0]).resolve() if args else Path.cwd().resolve()
    root = next((p for p in [start, *start.parents] if is_collection(p)), None)
    if root is None:
        print(f"ERROR {start}: not inside a skills collection (no .claude-plugin/marketplace.json)")
        return 1
    check_collection(root)
    errors = problems.count("ERROR")
    print(f"{errors} error(s), {problems.count('WARN')} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
