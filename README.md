# thanapon-skills

Claude Code skills that take a project from a vague idea to a published GitHub repo, built for my own workflow and free to use.

## Overview

Starting a project with Claude usually means re-explaining the idea, burning context on docs, and polishing the repo by hand at the end. These skills handle each stage:

- **Interview** you about the idea and write a clear brief.
- **Set up** the project so Claude loads little context, with a hard token limit.
- **Plan** the build in five staged steps and keep the roadmap current.
- **Publish** with a production-grade README, docs, CI and GitHub templates.
- **Ask** questions about the skills themselves, and **build** new ones.

## Skills

| Skill | What it does | Docs |
|-------|--------------|------|
| `thanapon-idea-interview` | Turns an idea into `docs/plan/brief.md` by numbered-option interview | [doc](docs/skills/thanapon-idea-interview.md) |
| `thanapon-project-init` | Scaffolds a project with tiered context and a token guard | [doc](docs/skills/thanapon-project-init.md) |
| `thanapon-dev-plan` | Rewrites `docs/plan/roadmap.md` into five stages | [doc](docs/skills/thanapon-dev-plan.md) |
| `thanapon-github-ready` | Audits a repo and fills README, docs, CI, templates, release | [doc](docs/skills/thanapon-github-ready.md) |
| `thanapon-skill-creator` | Builds a new skill inside a skills collection | [doc](docs/skills/thanapon-skill-creator.md) |
| `thanapon-setup` | Builds one hub for all your work areas: writing, email, client files, code projects | [doc](docs/skills/thanapon-setup.md) |
| `ask-thanapon` | Answers questions about using this collection | [doc](docs/skills/ask-thanapon.md) |

The first three work as a chain: interview, then init, then plan. The others run on any repo at any time. See [how to use](docs/how-to-use.md).

## Requirements

- [Claude Code](https://code.claude.com), a recent version
- `git`
- For project init hooks: Node.js, or `bash` with `jq`, or PowerShell

## Installation

```
git clone https://github.com/imthanaponlert121/thanapon-skills.git
cd thanapon-skills
mkdir -p ~/.claude/skills
cp -R plugins/thanapon-skills/skills/* ~/.claude/skills/
```

Restart Claude Code, type `/`, and the skill names appear. Windows, symlink, per-project and plugin-marketplace installs are in [installation](docs/installation.md).

## Need help?

Say **"ask thanapon"** followed by your question, or use `/ask-thanapon`. It reads these docs and answers.

## Documentation

| Doc | Read when |
|-----|-----------|
| [How to use](docs/how-to-use.md) | You want the order to run the skills |
| [Installation](docs/installation.md) | You want other install methods or to update |
| [Settings](docs/settings.md) | You want to change the token limit or hooks |
| [Troubleshooting](docs/troubleshooting.md) | Something does not work |
| [Adding a skill](docs/adding-a-skill.md) | You want to add your own |
| [All docs](docs/README.md) | You want the full list |

## Changelog, credits, license

- [CHANGELOG.md](CHANGELOG.md)
- Credits: [context tiers](https://medium.com/@jpranav97/stop-wasting-tokens-how-to-optimize-claude-code-context-by-60-bfad6fd477e5), [skill-building tips](https://medium.com/@tahirbalarabe2/9-tips-for-building-claude-agent-skills-3bca85c47a26), [README style](https://www.freecodecamp.org/news/how-to-write-a-good-readme-file/), [Anthropic's skill-creator](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/skills/skill-creator/SKILL.md)
- MIT, see [LICENSE](LICENSE).
