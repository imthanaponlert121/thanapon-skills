---
name: thanapon-project-init
description: Initialize a new project repo for Claude with tiered context (small always-loaded CLAUDE.md, on-demand docs, link-only reference) plus a token guard that blocks context above 150k. Use at the start of every new project, or when the user says "init project".
---

# Thanapon Project Init

Scaffold a repo so Claude loads about 800 tokens at startup, reads docs only when the task needs them, and can never run past 150k tokens of context. The method is the tiered context approach from "Stop Wasting Tokens: How to Optimize Claude Code Context by 60%" (Jpranav, Medium). Everything not in that method is out of scope, except the token guard.

Templates live in `templates/` next to this file. Copy hook scripts and settings templates exactly as they are. Never rewrite them from memory.

## Tiers

| Tier | Content | Size | Loading |
|------|---------|------|---------|
| 1 | `CLAUDE.md`: project name, 50-100 word purpose, critical rules, quick-start commands, emergency troubleshooting | under 800 tokens | always |
| 2 | `docs/QUICK_REF.md`, `INDEX.md`, `API.md`, `DATABASE.md`, `TESTING.md`, `DEPLOYMENT.md` | 500-1,500 tokens each | only when the task needs it |
| 3 | `docs/troubleshooting/*`, long references, changelogs, generated docs | 0 at startup | never, linked only |

## Step 1: Gather input

1. If `idea-brief.md` exists in the project root (from `thanapon-idea-interview`), read it. Otherwise ask, one question at a time with options: project name, one-paragraph purpose, stack, and whether it has an API, a database, tests, a deploy target.
2. Ask which hook language to use, with these options: bash (mac/Linux, needs `jq`), PowerShell (Windows), Node (mac and Windows, needs Node installed). If the user works on both mac and Windows, suggest Node.
3. Check the target folder. Never overwrite an existing file. Merge into an existing `.claude/settings.json` instead of replacing it.

## Step 2: Decide the file set (adaptive)

Always create: `CLAUDE.md`, `docs/QUICK_REF.md`, `docs/INDEX.md`, `docs/troubleshooting/common-errors.md`, `.claude/settings.json`, `.claude/hooks/session-start.<ext>`, `.claude/hooks/token-guard.<ext>`.

Create only when the project needs it:
- `docs/API.md`: it has an API or backend routes
- `docs/DATABASE.md` and `docs/troubleshooting/database.md`: it has a database
- `docs/TESTING.md`: it has a test framework
- `docs/DEPLOYMENT.md`: it has a deploy target
- `docs/troubleshooting/performance.md`: performance is a stated concern

Show the proposed tree and ask `y/n` before writing anything.

## Step 3: Write the files

Fill every `{{PLACEHOLDER}}` in the templates from the brief or the user's answers. Leave no placeholder in the output. If a value is unknown, ask or drop the line.

CLAUDE.md rules:
- Keep this order: overview, tech line, critical rules, quick start, troubleshooting table, key files, where to find more.
- Critical rules go at the top and are numbered. Base set to adapt: never commit secrets, run tests before committing, never force-push to main, review database migrations before deploying, run type checks. Drop rules that do not apply. Add this rule: "Context is limited to 150k tokens by .claude/hooks/token-guard. Run /compact when warned."
- Do not put full API, schema or architecture references in CLAUDE.md. Link to the doc instead.
- Do not duplicate troubleshooting across files. Keep the table short (4-5 rows) and link to the full doc.
- Link only to docs that exist.

Tier 2 docs: one topic each, 500-1,500 tokens, from `templates/docs/TOPIC.md`. `QUICK_REF.md` and `INDEX.md` use their own templates.
Tier 3 docs: from `templates/docs/troubleshooting/TOPIC.md`.

## Step 4: Install hooks

1. Copy `templates/hooks/session-start.<ext>` and `token-guard.<ext>` to `.claude/hooks/`. On mac/Linux run `chmod +x` on the files.
2. Take `templates/settings/<language>.json` and merge it into `.claude/settings.json`. Keep any hooks and settings already there.
3. Hooks must be registered in settings.json to run. Copying scripts alone does nothing.

What the token guard does:
- Reads the latest usage from the session transcript and takes current context as input + cache creation + cache read + output tokens.
- Logs each prompt's token count to `.claude/token-log.jsonl`.
- `UserPromptSubmit`: warns at 100k and 130k, blocks the prompt at 150k. `/compact` and `/clear` are always allowed through.
- `PreToolUse`: blocks tool calls at 150k.
- Status line shows live usage against the limit.
- `CLAUDE_TOKEN_LIMIT` overrides the 150k limit.

Limits to state to the user: a hook cannot shrink context, and one large tool result can pass 150k inside a single turn before any hook runs.

## Step 5: Verify

1. Pipe a sample hook payload into the installed `token-guard` and confirm exit code 0 under the limit, exit code 2 at or above it. Build the payload from a temporary transcript file.
2. If the settings command uses `$CLAUDE_PROJECT_DIR` and the test fails on the user's shell, switch the command to a path relative to the project root and re-test.
3. Estimate CLAUDE.md startup tokens: word count of the first 200 lines times 0.75. Target under 800, hard ceiling 1,000. Trim if over.
4. Confirm every link in CLAUDE.md and INDEX.md points to a file that exists.
5. If `git` is available and the folder is not a repo, offer `git init`.

## Step 6: Report

Give: the created tree, the CLAUDE.md token estimate, the hook language chosen, the warn/block thresholds, and anything that failed verification. Do not paste file contents.
