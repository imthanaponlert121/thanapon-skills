# Changelog

One entry per commit. Versions follow `major.minor.patch` and match `plugin.json`.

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
