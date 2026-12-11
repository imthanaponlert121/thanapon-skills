#!/usr/bin/env python3
"""Audit a repo for GitHub readiness. Usage: audit.py [repo_path]. Read-only."""
import json, re, subprocess, sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

def sh(*cmd):
    try:
        return subprocess.run(cmd, cwd=root, capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        return ""

def exists(p): return (root / p).exists()
def size(p): return len((root / p).read_text(errors="ignore")) if exists(p) else 0

stack = [n for n, f in [("node", "package.json"), ("python", "pyproject.toml"), ("python", "requirements.txt"),
                        ("go", "go.mod"), ("rust", "Cargo.toml")] if exists(f)]
remote = sh("git", "remote", "get-url", "origin")
m = re.search(r"github\.com[:/]([^/]+)/([^/.]+)", remote)
if not stack:
    exts = {".py": "python", ".js": "node", ".ts": "node", ".go": "go", ".rs": "rust"}
    stack = [exts[f.suffix] for f in root.glob("*.*") if f.suffix in exts]
test_cmd = ""
if exists("package.json"):
    try: test_cmd = "npm test" if "test" in json.loads((root / "package.json").read_text()).get("scripts", {}) else ""
    except Exception: pass
elif exists("pytest.ini") or exists("tests"): test_cmd = "pytest"

print(f"repo      {root}")
print(f"stack     {', '.join(sorted(set(stack))) or 'unknown'}")
print(f"remote    {remote or 'none'}" + (f"  ({m[1]}/{m[2]})" if m else ""))
print(f"branch    {sh('git','branch','--show-current') or 'n/a'}")
print(f"tests     {test_cmd or 'not detected'}")
print(f"docker    {'yes' if exists('Dockerfile') else 'no'}")
dirty = sh("git", "status", "--porcelain")
print(f"uncommitted {len(dirty.splitlines()) if dirty else 0} file(s)")

files = {
    "README.md": 1500, "LICENSE": 500, "CONTRIBUTING.md": 500, "SECURITY.md": 400, "CODE_OF_CONDUCT.md": 400,
    "CHANGELOG.md": 150, "docs/README.md": 100, "docs/how-to-use.md": 100, "docs/settings.md": 100,
    "docs/troubleshooting.md": 100, ".gitignore": 30, ".github/pull_request_template.md": 100,
    ".github/ISSUE_TEMPLATE/bug.yml": 100, ".github/ISSUE_TEMPLATE/feature.yml": 100,
    ".github/ISSUE_TEMPLATE/config.yml": 30, ".github/dependabot.yml": 60, ".github/CODEOWNERS": 5,
}
print("\nFILE                                   STATE")
for f, minsize in files.items():
    st = "missing" if not exists(f) else ("weak" if size(f) < minsize else "ok")
    print(f"{f:<38} {st}")
wf = list((root / ".github/workflows").glob("*.y*ml")) if exists(".github/workflows") else []
print(f"{'.github/workflows/*.yml':<38} {'ok (' + str(len(wf)) + ')' if wf else 'missing'}")

if exists("README.md"):
    n = len((root / "README.md").read_text(errors="ignore").splitlines())
    print(f"\nREADME lines: {n}" + ("  (long: move detail to docs/)" if n > 100 else ""))
    print("demo image:", "yes" if list(root.glob("docs/images/*.png")) or list(root.glob("docs/images/*.jpg")) else "no")
    heads = re.findall(r"^#{1,3} (.+)$", (root / "README.md").read_text(errors="ignore"), re.M)
    print("\nREADME headings:", "; ".join(heads[:15]) or "none")
if exists("LICENSE"):
    print("LICENSE first line:", (root / "LICENSE").read_text(errors="ignore").splitlines()[0][:60])

print("\nSECRETS CHECK (tracked files)")
tracked = sh("git", "ls-files").splitlines()
bad = [f for f in tracked if re.search(r"(^|/)\.env($|\.(?!example|sample))|\.(db|sqlite3?|pem|key|p12)$|\.db-(shm|wal)$|\.claude/\.credentials", f)]
pat = re.compile(r"(ghp_[A-Za-z0-9]{30,}|github_pat_\w{40,}|sk-[A-Za-z0-9_-]{30,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
hits = []
for f in tracked:
    p = root / f
    if p.is_file() and p.stat().st_size < 500_000 and not f.endswith(("package-lock.json", ".lock")):
        try:
            if pat.search(p.read_text(errors="ignore")): hits.append(f)
        except Exception: pass
print("  risky files tracked:", ", ".join(bad) or "none")
print("  secret-like strings:", ", ".join(hits) or "none")
if bad or hits: print("  BLOCKER: resolve before publishing; history may also need cleaning")

left = []
for f in [*root.glob("*.md"), *(root / ".github").rglob("*")] if exists(".github") else list(root.glob("*.md")):
    if f.is_file() and f.suffix in (".md", ".yml", ".yaml") and re.search(r"\{\{[A-Z_]+\}\}", f.read_text(errors="ignore")):
        left.append(str(f.relative_to(root)))
print("\nPLACEHOLDERS left:", ", ".join(left) or "none")
