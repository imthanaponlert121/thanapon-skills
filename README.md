# thanapon-skills

A container repo for the [Claude Code](https://code.claude.com) skills I build for my own workflow. Every skill lives in one place and can be installed manually, by symlink, or as a plugin.

- [Skills](#skills)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [thanapon-project-init in detail](#thanapon-project-init-in-detail)
- [Token guard](#token-guard)
- [Repository layout](#repository-layout)
- [Adding a skill](#adding-a-skill)
- [Troubleshooting](#troubleshooting)
- [Changelog](#changelog)
- [Credits](#credits)
- [License](#license)

## Skills

| Skill | Purpose |
|-------|---------|
| `thanapon-idea-interview` | Turns a vague idea into a written brief (`docs/plan/brief.md`) by interviewing you in rounds of numbered-option questions. |
| `thanapon-project-init` | Scaffolds a project with tiered context so Claude loads little at startup, and installs hooks that keep context under 400k tokens. |
| `thanapon-skill-creator` | Builds a new skill inside a skills collection repo, and creates the collection (plugin, README, CHANGELOG, license) if you have none. |

They work alone, but are designed as a pair: the interview writes `docs/plan/brief.md`, and project init reads it to decide which files the project needs.

### thanapon-skill-creator

Finds your skills collection (current folder, parents, children) and asks whether to use it, or scaffolds a new one. It then interviews you in numbered-option rounds, drafts the skill under the rule "detailed while concise", validates it with `scripts/validate.py`, and updates the README table, CHANGELOG and plugin version. It never pushes.

Run the validator yourself from the repository root:

```
python plugins/thanapon-skills/skills/thanapon-skill-creator/scripts/validate.py .
```

### thanapon-idea-interview

Maps the idea as a design tree and works through it in rounds. Each round asks every question whose prerequisites are already settled, usually 2-5 at once.

- Every question has numbered options, plus a final "Other - type your own".
- You answer compactly by number, for example `1:2, 2:1, 3: needs offline mode`. Reply `ok` or `all recommended` to accept every recommendation in the round.
- Recommendations are hidden on goal and scope questions so they don't anchor you, and shown on stack and technical questions.
- Facts the project files can answer are looked up, not asked.
- It challenges vague words, flags contradictions by quoting both answers, and never leaves a rejection open.
- Say `wrap up` at any time to stop and list what is unresolved. After about 15 questions with nothing open, it offers to wrap up.
- It must cover: idea and goal, stack, features (must / should / later), user case scenarios (`User must be able to ... so that ...` with a testable `Done when:` line), plus data model, integrations, non-functional needs and deployment.
- Output: `docs/plan/brief.md` with the sections Idea and goal, Stack, Features, User case scenarios, Decisions log and Open questions. It writes nothing else and does not start project init.

### thanapon-project-init

Scaffolds a repo around three tiers of context, based on the method in [Stop Wasting Tokens: How to Optimize Claude Code Context by 60%](https://medium.com/@jpranav97/stop-wasting-tokens-how-to-optimize-claude-code-context-by-60-bfad6fd477e5).

| Tier | Content | Size | Loading |
|------|---------|------|---------|
| 1 | `CLAUDE.md`: purpose, context rules, critical rules, quick start, linked folder map and doc map | under 800 tokens | always |
| 2 | `docs/INDEX.md`, `docs/QUICK_REF.md`, `docs/plan/`, `docs/guides/` | 500-1,500 tokens each | one at a time, when the task needs it |
| 3 | `docs/reference/` | none at startup | only when the task is about it |

The context rules are instructions Claude follows, not a hard block. Only the token guard blocks.

It also installs a session-start hook and a token guard. Details are [below](#thanapon-project-init-in-detail).

## Requirements

- [Claude Code](https://code.claude.com), a recent version.
- `git`, to clone this repo.
- For `thanapon-project-init` hooks, one of:
  - Node.js, for the Node hooks (works on macOS, Linux and Windows)
  - `bash` and `jq`, for the bash hooks (macOS and Linux)
  - Windows PowerShell or `pwsh`, for the PowerShell hooks (Windows)

You choose the hook language when you run project init.

## Installation

Pick one method. Manual copy is the simplest and does not need the plugin marketplace.

Clone the repo:

```
git clone https://github.com/imthanaponlert121/thanapon-skills.git
cd thanapon-skills
```

The skills are the two folders under `plugins/thanapon-skills/skills/`. Each is a self-contained skill directory with a `SKILL.md`.

### Method 1: Manual copy, all projects (recommended)

Skills in `~/.claude/skills/` are available in every project on your machine.

macOS / Linux:

```
mkdir -p ~/.claude/skills
cp -R plugins/thanapon-skills/skills/* ~/.claude/skills/
```

Windows (PowerShell):

```
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item "plugins\thanapon-skills\skills\*" "$env:USERPROFILE\.claude\skills" -Recurse -Force
```

Copy the whole folder, including `templates/` inside `thanapon-project-init`. The skill reads its templates from there.

### Method 2: Manual copy, one project only

Skills in a project's `.claude/skills/` apply to that project only, and can be committed with it.

macOS / Linux:

```
mkdir -p /path/to/your-project/.claude/skills
cp -R plugins/thanapon-skills/skills/* /path/to/your-project/.claude/skills/
```

Windows (PowerShell):

```
New-Item -ItemType Directory -Force "C:\path\to\your-project\.claude\skills" | Out-Null
Copy-Item "plugins\thanapon-skills\skills\*" "C:\path\to\your-project\.claude\skills" -Recurse -Force
```

### Method 3: Symlink (updates with `git pull`)

Link each skill folder instead of copying it, so pulling the repo updates your installed skills. Claude Code follows symlinked skill folders.

macOS / Linux:

```
mkdir -p ~/.claude/skills
ln -s "$PWD/plugins/thanapon-skills/skills/thanapon-idea-interview" ~/.claude/skills/thanapon-idea-interview
ln -s "$PWD/plugins/thanapon-skills/skills/thanapon-project-init" ~/.claude/skills/thanapon-project-init
```

Windows (PowerShell, run as Administrator or with Developer Mode on):

```
$skills = "$env:USERPROFILE\.claude\skills"
New-Item -ItemType Directory -Force $skills | Out-Null
New-Item -ItemType SymbolicLink -Path "$skills\thanapon-idea-interview" -Target "$PWD\plugins\thanapon-skills\skills\thanapon-idea-interview"
New-Item -ItemType SymbolicLink -Path "$skills\thanapon-project-init" -Target "$PWD\plugins\thanapon-skills\skills\thanapon-project-init"
```

If creating links fails on Windows, use Method 1 instead.

### Method 4: Plugin marketplace (optional)

This repo is also a Claude Code plugin marketplace. In Claude Code:

```
/plugin marketplace add imthanaponlert121/thanapon-skills
/plugin install thanapon-skills@thanapon-skills
```

Plugin skills are namespaced, so you invoke them as `thanapon-skills:thanapon-idea-interview` and `thanapon-skills:thanapon-project-init`. Manually installed skills use the plain names.

### Updating

- Method 1 and 2: `git pull`, then copy the folders again.
- Method 3: `git pull`.
- Method 4: `/plugin marketplace update thanapon-skills`, then `/plugin update thanapon-skills@thanapon-skills`, then restart Claude Code.

### Verifying the install

Start Claude Code and type `/`. Both skill names should appear in the list. Changes under `~/.claude/skills/` are normally picked up without a restart. If a skill does not show up, restart Claude Code, especially if you just created the `skills` folder.

## Usage

1. In a new, empty project folder, start Claude Code.
2. Say "interview me about my idea", or type `/thanapon-idea-interview`. Answer each round by number. It saves `docs/plan/brief.md`.
3. Say "init project", or type `/thanapon-project-init`. It reads the brief, asks which hook language you want, shows the files it plans to create, and waits for your confirmation before writing anything.
4. Check the report it gives you: the created tree, the `CLAUDE.md` token estimate, the hook language, and the warn/block thresholds.

Project init never overwrites an existing file, and merges into an existing `.claude/settings.json`.

## thanapon-project-init in detail

### What gets created

Always:

```
CLAUDE.md
.claude/settings.json
.claude/hooks/session-start.<js|sh|ps1>
.claude/hooks/token-guard.<js|sh|ps1>
docs/INDEX.md
docs/QUICK_REF.md
docs/plan/brief.md                          what to build
docs/plan/roadmap.md                        status and build order
docs/reference/troubleshooting/common-errors.md
```

Only when the project needs them (decided from the brief, or by asking):

| File | Created when |
|------|--------------|
| `docs/guides/API.md` | the project has an API or backend routes |
| `docs/guides/DATABASE.md`, `docs/reference/troubleshooting/database.md` | the project has a database |
| `docs/guides/TESTING.md` | the project has a test framework |
| `docs/guides/DEPLOYMENT.md` | the project has a deploy target |
| `docs/reference/troubleshooting/performance.md` | performance is a stated concern |

It also proposes source folders for your stack.

### Existing projects

Run project init in a project that already has files (including one set up by version 1.0.0) and it proposes a move table into `plan/`, `guides/` and `reference/`. Nothing moves until you confirm.

### CLAUDE.md structure

In order: overview and tech line, context rules (what not to read), critical rules, quick start, a folder map linking every project folder, a doc table with "Read when" for each doc, and a short troubleshooting table. API, schema and architecture detail is linked, never inlined.

### Session-start hook

Runs when a session starts. Prints the git branch and last commit, suggests the relevant doc based on files changed since the previous commit (only if that doc exists), points to `docs/plan/roadmap.md`, warns about database changes, and notes whether the project looks like production, staging or development from `.env.production` / `.env.staging`.

### Verification

After writing files, the skill tests the token guard with a generated payload, estimates `CLAUDE.md` startup tokens (characters divided by 4, target under 800, ceiling 1,000), checks that the folder map covers every folder, and checks that every link points to something that exists.

## Token guard

Installed by `thanapon-project-init` into each project. It tracks how large the context is and enforces a hard limit.

| Context size | Behavior |
|--------------|----------|
| under 267k | silent |
| 267k and above (two-thirds of the limit) | notice shown to you |
| 347k and above (13/15 of the limit) | stronger warning |
| 400k and above | new prompts and tool calls are blocked until you run `/compact` or `/clear` |

- Current context is read from the session transcript as input + cache creation + cache read + output tokens of the latest response. Subagent traffic is ignored.
- Each prompt's count is appended to `.claude/token-log.jsonl`.
- The status line shows live usage against the limit.
- `/compact` and `/clear` are always allowed through.
- Set the `CLAUDE_TOKEN_LIMIT` environment variable to change the 400k limit.
- It runs from `UserPromptSubmit` and `PreToolUse` hooks, registered in `.claude/settings.json`. Copying the scripts alone does nothing; they must be registered.

Limits you should know about:

- A hook cannot shrink context. One large tool result can push a single turn past 400k before any hook runs.
- The bash version needs `jq`. Without it the hook reports an error and does not enforce the limit.
- The PowerShell scripts have not been tested on every Windows setup. If a hook command fails because `$CLAUDE_PROJECT_DIR` does not expand in your shell, switch the command in `.claude/settings.json` to a path relative to the project root.

## Repository layout

```
.claude-plugin/marketplace.json            marketplace manifest (Method 4)
plugins/thanapon-skills/
├── .claude-plugin/plugin.json             plugin manifest
└── skills/
    ├── thanapon-idea-interview/
    │   └── SKILL.md
    ├── thanapon-skill-creator/
    │   ├── SKILL.md
    │   ├── references/                    skill rules, README style, changelog rules
    │   ├── templates/                     collection and skill templates
    │   └── scripts/validate.py            finds and validates a collection
    └── thanapon-project-init/
        ├── SKILL.md
        └── templates/
            ├── CLAUDE.md                  tier 1 template
            ├── docs/                      tier 2 and tier 3 templates
            ├── hooks/                     session-start and token-guard (js, sh, ps1)
            └── settings/                  settings.json per hook language
CHANGELOG.md                               what changed in each commit
LICENSE
README.md
```

## Adding a skill

1. Create `plugins/thanapon-skills/skills/<skill-name>/SKILL.md`.
2. Start the file with frontmatter containing `name` (matching the folder) and `description` (what it does and when to use it).
3. Put any supporting files in the same folder.
4. Add a row to the Skills table in this README, add a [CHANGELOG](CHANGELOG.md) entry, and bump the plugin version.

Or ask Claude to run `thanapon-skill-creator`, which does all of this and validates the result.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Skill does not appear after install | Check the folder is `~/.claude/skills/<skill-name>/SKILL.md` (one level deep), and restart Claude Code if the `skills` folder was just created. |
| Project init says templates are missing | You copied only `SKILL.md`. Copy the whole `thanapon-project-init` folder, including `templates/`. |
| Hooks do nothing | Confirm `.claude/settings.json` contains the `hooks` block and that the script paths exist. Run the command from the settings by hand. |
| bash hook reports `jq` is required | Install `jq`, or re-run project init and choose Node. |
| Prompts blocked at the limit | Run `/compact` or `/clear`. |
| `/plugin` is not recognized | Update Claude Code, or use a manual install method. |

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## Credits

- Context tiers: ["Stop Wasting Tokens: How to Optimize Claude Code Context by 60%"](https://medium.com/@jpranav97/stop-wasting-tokens-how-to-optimize-claude-code-context-by-60-bfad6fd477e5).
- Skill-building tips: ["9 Tips for Building Claude Agent Skills"](https://medium.com/@tahirbalarabe2/9-tips-for-building-claude-agent-skills-3bca85c47a26).
- README style: [How to Write a Good README File](https://www.freecodecamp.org/news/how-to-write-a-good-readme-file/), freeCodeCamp.
- Skill testing ideas: Anthropic's [skill-creator](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/skills/skill-creator/SKILL.md).

## License

MIT, see [LICENSE](LICENSE).
