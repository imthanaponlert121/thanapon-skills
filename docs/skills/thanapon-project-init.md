# thanapon-project-init

Scaffolds a project repo for Claude with tiered context, and installs hooks that keep context under a limit. Based on [Stop Wasting Tokens: How to Optimize Claude Code Context by 60%](https://medium.com/@jpranav97/stop-wasting-tokens-how-to-optimize-claude-code-context-by-60-bfad6fd477e5).

**Say:** "init project", or `/thanapon-project-init`.
**Needs:** the whole skill folder, including `templates/`.

It reads `docs/plan/brief.md` if there is one, asks which hook language you want, shows the files it plans to create, and waits for your confirmation. It never overwrites an existing file.

## Context tiers

| Tier | Content | Size | Loading |
|------|---------|------|---------|
| 1 | `CLAUDE.md`: purpose, context rules, critical rules, quick start, linked folder map and doc map | under 800 tokens | always |
| 2 | `docs/INDEX.md`, `docs/QUICK_REF.md`, `docs/plan/`, `docs/guides/` | 500-1,500 tokens each | one at a time, when the task needs it |
| 3 | `docs/reference/` | none at startup | only when the task is about it |

## What gets created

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

Only when the project needs them (from the brief, or by asking):

| File | Created when |
|------|--------------|
| `docs/guides/API.md` | the project has an API or backend routes |
| `docs/guides/DATABASE.md`, `docs/reference/troubleshooting/database.md` | the project has a database |
| `docs/guides/TESTING.md` | the project has a test framework |
| `docs/guides/DEPLOYMENT.md` | the project has a deploy target |
| `docs/reference/troubleshooting/performance.md` | performance is a stated concern |

It also proposes source folders for your stack.

## Existing projects

In a project that already has files (including one from version 1.0.0) it proposes a move table into `plan/`, `guides/` and `reference/`. Nothing moves until you confirm.

## CLAUDE.md structure

Overview and tech line, context rules (what not to read), critical rules, quick start, a folder map linking every project folder, a doc table with "Read when" for each doc, and a short troubleshooting table. API, schema and architecture detail is linked, never inlined.

## Verification

After writing, the skill tests the token guard with a generated payload, estimates the `CLAUDE.md` startup tokens (characters divided by 4, target under 800, ceiling 1,000), checks the folder map covers every folder, and checks every link points to something that exists.

Hook behavior and the token limit are in [settings](../settings.md). Restart the session or open `/hooks` after init so the new hooks load.
