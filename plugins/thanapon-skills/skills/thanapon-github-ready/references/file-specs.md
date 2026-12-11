# File specs

Quality bar per file. Mark a file `weak` in the audit when it misses a line below.

| File | Must contain |
|------|--------------|
| `README.md` | See `readme-guide.md`: overview, demo, requirements, installation, links to docs. Under about 100 lines. |
| `docs/` | `README.md` index, `how-to-use.md`, `settings.md`, `troubleshooting.md`, plus per-feature pages. See `readme-guide.md`. |
| `LICENSE` | Full text with year and holder. Get text with `gh api licenses/<spdx> --jq .body` (spdx as lowercase, e.g. `mit`, `apache-2.0`). Match `package.json` or `pyproject` license field. |
| `CONTRIBUTING.md` | Dev setup (real commands), test and lint commands, branch and commit convention, PR checklist, how to report a bug. |
| `SECURITY.md` | Supported versions, private reporting route (GitHub advisory link or a contact the user gave), response time, scope. |
| `CODE_OF_CONDUCT.md` | Expected behavior, unacceptable behavior, enforcement contact, link to Contributor Covenant 2.1 as the basis. |
| `CHANGELOG.md` | Keep a Changelog layout, newest first, versions match the package version. Start from `git log` if missing. |
| `.github/ISSUE_TEMPLATE/` | `bug.yml` (steps, expected, actual, version, environment), `feature.yml`, `config.yml` with blank issues off and a link to Discussions or the README. |
| `.github/pull_request_template.md` | Summary, linked issue, test evidence, checklist (tests, docs, changelog). |
| `.github/workflows/ci.yml` | Triggers on push to the default branch and on pull_request. Install, lint or typecheck if the project has them, test. Pin Node or Python to the project's version. Least-privilege `permissions: contents: read`. |
| `.github/dependabot.yml` | One entry per package ecosystem in use, plus `github-actions`. Weekly. |
| `.github/CODEOWNERS` | Default owner is the repo owner. |
| `.gitignore` | Covers dependencies, build output, `.env*`, local databases, editor files. |
| Release notes | From CHANGELOG for the version, plus upgrade notes if a migration exists. |

## Release checklist

1. Version bumped in the manifest and CHANGELOG, dated.
2. CI green on the default branch.
3. Tag `vX.Y.Z` on the release commit.
4. `gh release create` with the notes file (user approves).

## Repo metadata

- Description: one sentence, under 350 characters, no trailing period needed, states what it does.
- Topics: 5-12, lowercase, hyphenated, from the stack and the problem domain.
- Homepage: only if a live URL or docs site exists.

## Commits and pull requests
No `Co-Authored-By: Claude` trailer and no "Generated with Claude Code" line in commit messages or PR bodies. Commit message: short summary, then bullets. Never commit or push unless asked.
