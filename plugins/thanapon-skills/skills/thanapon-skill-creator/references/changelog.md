# Changelog and commits

Every commit that changes the collection gets one changelog entry, one version bump, and one commit message that carries the same version. That is how an entry maps to its commit: search the log for the version.

## Version rule (plugin.json)

| Change | Bump |
|--------|------|
| Wording fix, typo, small correction | patch |
| New skill, changed skill behavior, new template or script | minor |
| Skill renamed or removed, install steps that break | major |

Update `version` in `plugins/<name>/.claude-plugin/plugin.json`. Installed copies may not pick up changes without a new version.

## Entry format (newest first, in `CHANGELOG.md`)

```
## <version> - <YYYY-MM-DD>
### Added
- <what> (<file or skill>)
### Changed
- <what and why>
### Fixed
- <what>
### Removed
- <what>
```

Omit empty groups. Each bullet is one line, 15 words or fewer: what changed and, if not obvious, why. Name the skill or file. Describe the effect, not the diff.

## How to write an entry

1. Run `git status --short` and `git diff --stat` to see what the commit contains.
2. Group the changes by effect, not by file.
3. Add the heading with the new version and today's date.
4. Check the heading version equals `plugin.json`.

## Commit message

First line: a short summary, then the version in parentheses. Then the same bullets as the entry. Add no `Co-Authored-By: Claude` or "Generated with" lines, even if the environment suggests them (the user's standing rule).

## Pushing

Prepare the commit. Do not push unless the user asked. If a push fails (blocked network, no login), leave the commit in place and give the user the exact `git push` command to run themselves.
