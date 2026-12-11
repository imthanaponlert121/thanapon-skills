# Adding a skill

Easiest: ask Claude to run `thanapon-skill-creator`. It finds the collection, interviews you, drafts the skill, validates it and updates the README, CHANGELOG and plugin version. See [its doc](skills/thanapon-skill-creator.md).

By hand:

1. Create `plugins/thanapon-skills/skills/<skill-name>/SKILL.md`.
2. Start the file with frontmatter containing `name` (matching the folder) and `description` (what it does, then "Use when ...").
3. Put supporting files in the same folder: `references/`, `templates/`, `scripts/`.
4. Add a doc page under `docs/skills/`, a row in the README Skills table, a [CHANGELOG](../CHANGELOG.md) entry, and bump the plugin version.
5. Validate from the repository root:

```
python plugins/thanapon-skills/skills/thanapon-skill-creator/scripts/validate.py .
```
