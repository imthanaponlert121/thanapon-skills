# thanapon-skills

A container repo for the Claude Code skills I build. Everything ships as one plugin, so a single install gives you every skill.

## Skills

| Skill | What it does |
|-------|--------------|
| `thanapon-idea-interview` | Interviews you one question at a time (answer `y`, `n` or a letter) until the idea, goal, stack, features and user scenarios are fully clear, then writes `idea-brief.md`. |
| `thanapon-project-init` | Scaffolds a repo with tiered context so Claude loads little at startup: a small `CLAUDE.md` (always loaded), `docs/` files (read on demand) and `docs/troubleshooting/` (linked only). Installs hooks that report session status and keep context under 150k tokens. Based on [Stop Wasting Tokens: How to Optimize Claude Code Context by 60%](https://medium.com/@jpranav97/stop-wasting-tokens-how-to-optimize-claude-code-context-by-60-bfad6fd477e5). |

## Install

In Claude Code:

```
/plugin marketplace add <github-username>/thanapon-skills
/plugin install thanapon-skills@thanapon-skills
```

To test from a local clone, use the folder path instead of `<github-username>/thanapon-skills`.

Update later with `/plugin marketplace update thanapon-skills`.

## Usage

1. Run the interview: say "interview me about my idea". It saves `idea-brief.md`.
2. Initialize the project: say "init project". It reads the brief, asks which hook language you want (bash, PowerShell or Node), and builds the structure.

## Token guard (thanapon-project-init)

- Warns at 100k and 130k tokens of context, blocks new prompts and tool calls at 150k. `/compact` and `/clear` are always allowed.
- Logs usage to `.claude/token-log.jsonl` and shows it in the status line.
- Set `CLAUDE_TOKEN_LIMIT` to change the limit.
- A hook cannot shrink context. One large tool result can pass the limit inside a single turn before any hook runs.
- Hook requirements: bash needs `jq`, Node needs Node installed, PowerShell needs Windows PowerShell or `pwsh`.

## Repository layout

```
.claude-plugin/marketplace.json
plugins/thanapon-skills/
├── .claude-plugin/plugin.json
└── skills/
    ├── thanapon-idea-interview/SKILL.md
    └── thanapon-project-init/
        ├── SKILL.md
        └── templates/        CLAUDE.md, docs, hooks (bash, PowerShell, Node), settings
```

To add a skill, create `plugins/thanapon-skills/skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter.

## License

MIT
