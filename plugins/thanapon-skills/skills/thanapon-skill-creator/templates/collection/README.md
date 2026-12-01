# {{COLLECTION}}

{{TAGLINE}}

## Description

{{DESCRIPTION: what the collection is, why it is built as one plugin, what is planned next}}

## Table of contents

- [Skills](#skills)
- [Installation](#installation)
- [Usage](#usage)
- [Adding a skill](#adding-a-skill)
- [Changelog](#changelog)
- [Credits](#credits)
- [License](#license)

## Skills

| Skill | Purpose | Status |
|-------|---------|--------|
{{SKILL_ROWS: one row per skill, "| `name` | one-line purpose | ready |"}}

## Installation

Requirements: [Claude Code](https://code.claude.com) and `git`.

Clone the repo:

```
git clone https://github.com/{{GITHUB_USER}}/{{COLLECTION}}.git
cd {{COLLECTION}}
```

### Option 1: copy the skills (all projects)

macOS / Linux:

```
mkdir -p ~/.claude/skills
cp -R plugins/{{COLLECTION}}/skills/* ~/.claude/skills/
```

Windows (PowerShell):

```
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item "plugins\{{COLLECTION}}\skills\*" "$env:USERPROFILE\.claude\skills" -Recurse -Force
```

### Option 2: plugin marketplace

In Claude Code:

```
/plugin marketplace add {{GITHUB_USER}}/{{COLLECTION}}
/plugin install {{COLLECTION}}@{{COLLECTION}}
```

Plugin skills are namespaced as `{{COLLECTION}}:<skill-name>`.

### Updating

Pull the repo and copy again, or run `/plugin marketplace update {{COLLECTION}}`.

## Usage

{{USAGE: for each skill, the phrase that triggers it and what it produces}}

## Adding a skill

1. Create `plugins/{{COLLECTION}}/skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter.
2. Add a row to the Skills table above.
3. Add an entry to `CHANGELOG.md` and bump `version` in `plugin.json`.
4. Run `python <skill-creator>/scripts/validate.py .` and fix what it reports.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## Credits

{{CREDITS: people and sources this collection draws on, with links}}

## License

{{LICENSE_NAME}}, see [LICENSE](LICENSE).
