# Changelog

One entry per commit. Versions follow `major.minor.patch` and match `plugin.json`.

## 1.8.0 - 2026-12-12

### Changed
- `thanapon-setup` creates all five standard areas without asking, scans existing files, and sorts them after a single `y/n`. Moves are logged in `docs/move-log.md`.
- Code projects now sit together in `projects/` and are no longer scaffolded during setup.

### Fixed
- `check_ecosystem.py` no longer checks files inside code projects, with or without `.git`.

## 1.7.0 - 2026-12-12

### Added
- `thanapon-setup`: builds one hub folder for all of the user's work areas. Runs `thanapon-project-init` at the hub root, then adds each chosen area (writing, email, client files, code project, research, or custom) with its own index. Code projects are scaffolded by `thanapon-project-init` inside their area.
- `scripts/check_ecosystem.py`: checks the hub scaffold, the root index, each area's index, data and files, links, placeholders and the hub `CLAUDE.md` token estimate.

## 1.6.0 - 2026-12-11

### Added
- `ask-thanapon`: answers questions about the collection from its docs.
- `docs/`: install, how-to-use, settings, troubleshooting, adding a skill, one page per skill.
- `thanapon-github-ready`: README format (overview, demo, requirements, install, docs links) and `docs/` templates.

### Changed
- Root README cut to an overview; technical detail moved to `docs/`.
- No Claude co-author or "Generated with" lines in commits or PRs (`thanapon-skill-creator`, `thanapon-github-ready`).

## 1.5.0 - 2026-12-11

### Added
- `thanapon-github-ready`: audits a repo and fills gaps for a production-grade GitHub project.
- `audit.py` (stack, files, secrets check), file specs, README guide, `gh` commands, community and CI templates.

## 1.4.0 - 2026-12-03

### Added
- `thanapon-dev-plan`: rewrites `docs/plan/roadmap.md` into five stages from the brief and existing files.
- Stage menu (`stages.md`) and roadmap template, with GitHub tasks only when a remote exists.

## 1.3.1 - 2026-12-02

### Fixed
- `thanapon-project-init`: hooks are a required group. Step 4 is an ordered checklist with a read-back check of `settings.json`, and a denied write to `.claude/` stops init with the exact commands needed.
- Step 5 verifies valid JSON, all four registrations, executable scripts, a `session-start` run, and the token-guard exit codes.
- Step 6 tells the user to restart the session or open `/hooks` so new hooks load.
- Settings templates: statusLine commands use `$CLAUDE_PROJECT_DIR` instead of a path relative to the working directory.

## 1.3.0 - 2026-12-01

### Added
- `thanapon-skill-creator`: finds or creates a skills collection, then builds a skill.
- `validate.py` to find and validate collections and skills.
- Root CHANGELOG and README Credits section.

## 1.2.0 - 2026-12-01 (cd550ed)

### Changed
- Token limit raised from 150k to 400k, warnings at 267k and 347k.
- Plan templates made compact.
- Token guard logs diagnostics to `.claude/token-log.jsonl`.

## 1.1.0 - 2026-12-01 (c5227b1)

### Added
- Tiered docs folders, linked folder map and read rules.
- Hooks and plan templates in project init.

## 1.0.1 - 2026-11-30 (5ae85a7)

### Changed
- README expanded with install methods.
- `thanapon-idea-interview` rewritten as numbered-option rounds.

## 1.0.0 - 2026-11-30 (ec27ddf)

### Added
- Initial release: `thanapon-idea-interview` and `thanapon-project-init`.
