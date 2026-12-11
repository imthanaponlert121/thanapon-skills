---
name: thanapon-project-init
description: Initialize a new project repo for Claude with tiered context (small always-loaded CLAUDE.md, on-demand docs, link-only reference) plus a token guard that blocks context above 400k. Use at the start of every new project, or when the user says "init project".
---

# Thanapon Project Init

Scaffold a repo so Claude loads about 800 tokens at startup, reads docs only when the task needs them, and can never run past 400k tokens of context. The method is the tiered context approach from "Stop Wasting Tokens: How to Optimize Claude Code Context by 60%" (Jpranav, Medium). Everything not in that method is out of scope, except the token guard.

Tiering only works if the project itself says what not to read. So every project gets physical folders per tier, read rules in `CLAUDE.md`, and a linked map of every folder.

Templates live in `templates/` next to this file. Copy hook scripts and settings templates exactly as they are. Never rewrite them from memory.

## Tiers

| Tier | Content | Size | Loading |
|------|---------|------|---------|
| 1 | `CLAUDE.md`: purpose, context rules, critical rules, quick start, folder map, doc map | under 800 tokens | always |
| 2 | `docs/INDEX.md`, `docs/QUICK_REF.md`, `docs/plan/`, `docs/guides/` | 500-1,500 tokens each | one at a time, when the task needs it |
| 3 | `docs/reference/` (troubleshooting, long references, old plans, generated docs) | 0 at startup | only when the task is about it |

Never use `@path` imports in `CLAUDE.md`: an import loads the file at startup. Use normal markdown links.

## Layout

```
CLAUDE.md
docs/
  INDEX.md
  QUICK_REF.md
  plan/        brief.md (what to build), roadmap.md (status, build order)
  guides/      API.md, DATABASE.md, TESTING.md, DEPLOYMENT.md
  reference/   troubleshooting/
<source folders for the stack, for example app/ or src/, tests/, scripts/>
.claude/       settings.json, hooks/
```

Put new documents in `plan/`, `guides/` or `reference/`, not loose in `docs/` or the project root.

## Step 1: Gather input

1. Read `docs/plan/brief.md` (from `thanapon-idea-interview`) if it exists. If there is an older `idea-brief.md` in the root, read it and move it to `docs/plan/brief.md` after the Step 2 confirmation. Otherwise ask, one question at a time with options: project name, one-paragraph purpose, stack, and whether it has an API, a database, tests, a deploy target.
2. Ask which hook language to use, with these options: bash (mac/Linux, needs `jq`), PowerShell (Windows), Node (mac and Windows, needs Node installed). If the user works on both mac and Windows, suggest Node.
3. List the folders already there. If the project already has code or docs beyond the brief, follow "Existing projects" below. Never overwrite an existing file without asking. Merge into an existing `.claude/settings.json` instead of replacing it.

## Step 2: Decide the file set (adaptive)

Always create: `CLAUDE.md`, `docs/INDEX.md`, `docs/QUICK_REF.md`, `docs/plan/brief.md` (unless it exists or is being moved), `docs/plan/roadmap.md`, `docs/reference/troubleshooting/common-errors.md`.

Required hook group (always, no exceptions): `.claude/settings.json`, `.claude/hooks/session-start.<ext>`, `.claude/hooks/token-guard.<ext>`. Init is not finished without all three. A project with docs but no hooks is an incomplete init. Show this group in the tree in Step 2, under `.claude/`, every time.

Create only when the project needs it:
- `docs/guides/API.md`: it has an API or backend routes
- `docs/guides/DATABASE.md` and `docs/reference/troubleshooting/database.md`: it has a database
- `docs/guides/TESTING.md`: it has a test framework
- `docs/guides/DEPLOYMENT.md`: it has a deploy target
- `docs/reference/troubleshooting/performance.md`: performance is a stated concern

Source folders: propose the usual ones for the stack. Do not write source code. If the stack has a generator that needs an empty folder (for example `create-next-app`), leave source folders to it and say so. Put a `.gitkeep` in a folder that would otherwise be empty.

Show the proposed tree and ask `y/n` before writing or moving anything.

## Step 3: Write the files

Fill every `{{PLACEHOLDER}}` in the templates from the brief or the user's answers. Leave no placeholder in the output. If a value is unknown, ask or drop the line.

CLAUDE.md rules:
- Keep the template's section order. Copy the Context Rules word for word.
- Critical rules are numbered. Base set to adapt: never commit secrets, run tests before committing, never force-push to main, review database migrations before deploying, run type checks. Drop rules that do not apply. Add this rule: "Context is limited to 400k tokens by .claude/hooks/token-guard. Run /compact when warned."
- Folder Map: one row, with a link, for **every** project folder, including nested ones such as `docs/plan/`, `docs/guides/` and `app/routes/`. Skip only generated, vendor and tool folders (`.git`, `node_modules`, `.venv`, `__pycache__`, `.pytest_cache`, `dist`, `build`). List `.claude/` as one row.
- If that is more than about 25 rows, keep the top two levels in `CLAUDE.md`, write a `README.md` in each folder that has deeper ones listing and linking them, and link the row to that README. Never put a README inside `.claude/`.
- Docs table: one row, with a link, for every doc in `docs/plan/` and `docs/guides/`, plus `docs/INDEX.md` and `docs/QUICK_REF.md`, each with a specific "Read when". Files in `docs/reference/` are linked from `docs/INDEX.md` only.
- Do not put API, schema or architecture detail in CLAUDE.md. Link to the doc.
- Each fact lives in one file. Do not copy rules or tables between `CLAUDE.md`, `QUICK_REF.md` and guides.
- Link only to things that exist.

Other docs: `INDEX.md`, `QUICK_REF.md` and `plan/*.md` use their own templates. `plan/brief.md` and `plan/roadmap.md` must each stay at 500-1,000 tokens (characters divided by 4, ceiling 1,000) and follow the templates' line limits. Move overflow such as assumption lists, design notes and long risk write-ups to `docs/reference/` and link it from `docs/INDEX.md`. Guides use `templates/docs/TOPIC.md`. Troubleshooting uses `templates/docs/troubleshooting/TOPIC.md`.

## Existing projects

Use this when the project already has files, including one set up by an earlier version of this skill.

1. List folders and docs by name and size. Read only headings or the first lines, enough to classify each doc.
2. Propose a move table (old path, new path): requirements go to `docs/plan/brief.md`; development plans and status (such as `docs/PLAN.md`) to `docs/plan/roadmap.md`, rewritten to the template's size limits with the remainder in `docs/reference/`; how-to docs to `docs/guides/`; troubleshooting and old notes to `docs/reference/`. `README.md`, `LICENSE`, `CONTRIBUTING.md` and source code stay where they are.
3. Wait for `y/n`. Move with `git mv` for tracked files, plain move otherwise. Never delete or merge content without asking.
4. Fix every link and path that pointed at a moved file, including in code comments and hooks.
5. If `CLAUDE.md` exists, show the new version and ask before replacing it. Keep the project's own rules.
6. Replace the installed session-start hook with the current template, after asking if it was edited.

## Step 4: Install hooks

Run these steps in order. Do not go on to Step 5 until step 5 below passes.

1. Create the folder `.claude/hooks/` (create `.claude/` first if missing).
2. Copy `templates/hooks/session-start.<ext>` and `templates/hooks/token-guard.<ext>` into `.claude/hooks/`, byte for byte. Use the same `<ext>` as the chosen language: `sh` for bash, `js` for Node, `ps1` for PowerShell.
3. On mac/Linux, run `chmod +x` on both copied files. On Windows this step does not apply.
4. Create `.claude/settings.json` from `templates/settings/<language>.json`. If `.claude/settings.json` already exists, merge instead: keep every existing key and existing hook entry, and add the three registrations (`SessionStart`, `UserPromptSubmit`, `PreToolUse`) and the `statusLine` only if they are missing. If a `statusLine` already exists and differs, show it to the user and ask before replacing it.
5. Re-read `.claude/settings.json` and confirm it contains `hooks.SessionStart`, `hooks.UserPromptSubmit`, `hooks.PreToolUse` and `statusLine`. Confirm both hook files exist in `.claude/hooks/`. Report which checks passed.

Hooks must be registered in settings.json to run. Copying scripts alone does nothing.

**Failure path.** If any write to `.claude/` is denied, fails, or a file cannot be read back, stop. Do not continue with the rest of init and do not describe the hooks as installed. Tell the user the exact files that are missing, the exact commands to run (for example `mkdir -p .claude/hooks`, `cp <template path> .claude/hooks/`, `chmod +x .claude/hooks/*.sh`), and the content that belongs in `.claude/settings.json`. Then wait for them.

What the token guard does:
- Reads the latest usage from the session transcript and takes current context as input + cache creation + cache read + output tokens.
- Logs each prompt's token count to `.claude/token-log.jsonl`.
- `UserPromptSubmit`: warns at 267k and 347k, blocks the prompt at 400k. `/compact` and `/clear` are always allowed through.
- `PreToolUse`: blocks tool calls at 400k.
- Status line shows live usage against the limit.
- `CLAUDE_TOKEN_LIMIT` overrides the 400k limit.

Limits to state to the user: a hook cannot shrink context, and one large tool result can pass 400k inside a single turn before any hook runs.

## Step 5: Verify

1. Hook checks, all required:
   - `.claude/settings.json` is valid JSON (parse it; mac/Linux: `jq . .claude/settings.json`).
   - It has all four registrations: `hooks.SessionStart`, `hooks.UserPromptSubmit`, `hooks.PreToolUse`, `statusLine`.
   - Both `.claude/hooks/session-start.<ext>` and `.claude/hooks/token-guard.<ext>` exist. On mac/Linux, both are executable.
   - Run `session-start` once from the project root. It must exit 0.
   - Run the token-guard exit-code test in item 2. Both tests must pass.
2. Pipe a sample hook payload into the installed `token-guard` and confirm exit code 0 under the limit, exit code 2 at or above it. Build the payload from a temporary transcript file. Use a `UserPromptSubmit` payload and a `PreToolUse` payload.
3. The settings commands use `$CLAUDE_PROJECT_DIR`. If a hook or statusLine command fails on the user's shell, fix the path in the template, not by hand in the project, and re-test.
4. Estimate CLAUDE.md startup tokens as characters divided by 4. Target under 800, hard ceiling 1,000. If over, shorten descriptions and troubleshooting first; never drop folder rows or context rules. Do the same for `docs/plan/brief.md` and `docs/plan/roadmap.md` (ceiling 1,000 each): cut wording first, then move overflow to `docs/reference/`.
5. List the real folders with a command and compare against the Folder Map. Every folder must be covered, directly or through a folder README.
6. Confirm every link in CLAUDE.md, INDEX.md and folder READMEs points to something that exists, and that no `{{` placeholder or `@` import remains.
7. If `git` is available and the folder is not a repo, offer `git init`.

## Step 6: Report

Give: the created tree, any files moved, the CLAUDE.md token estimate, the hook language chosen, the warn/block thresholds, and anything that failed verification.

Hook section, always included:
- List both hook files with their path, and say whether each is present and executable.
- Say whether settings.json registration was confirmed (the four keys from Step 4 item 5).
- Tell the user to restart the Claude Code session or open `/hooks` so the new hooks load. Hooks written mid-session may not run until then.

Also say that the context rules are instructions Claude follows, not a hard block, and that tiering does not shrink the system prompt, tools or plugins loaded before any file is read. Do not paste file contents.
