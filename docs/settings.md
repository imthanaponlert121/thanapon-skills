# Settings

Everything you can change after install. Only `thanapon-project-init` installs configurable parts.

## Token guard

Installed into each project by `thanapon-project-init`. It tracks context size and enforces a hard limit.

| Context size | Behavior |
|--------------|----------|
| under 267k | silent |
| 267k and above | notice shown to you |
| 347k and above | stronger warning |
| 400k and above | new prompts and tool calls are blocked until you run `/compact` or `/clear` |

- Context is read from the session transcript: input + cache creation + cache read + output tokens of the latest response. Subagent traffic is ignored.
- Each prompt's count is appended to `.claude/token-log.jsonl`. The status line shows live usage.
- `/compact` and `/clear` always pass through.
- **Change the limit:** set the `CLAUDE_TOKEN_LIMIT` environment variable.
- It runs from `UserPromptSubmit` and `PreToolUse` hooks registered in `.claude/settings.json`. Copying the scripts alone does nothing.

Limits to know: a hook cannot shrink context, so one huge tool result can pass 400k before any hook runs. The bash version needs `jq`.

## Hook language

You choose Node, bash or PowerShell when you run project init. To switch, re-run project init and pick another, or edit the commands in `.claude/settings.json`.

If a hook command fails because `$CLAUDE_PROJECT_DIR` does not expand in your shell, change the command in `.claude/settings.json` to a path relative to the project root.

## Session-start hook

Runs when a session starts. Prints the git branch and last commit, suggests the doc matching recently changed files, points to `docs/plan/roadmap.md`, warns about database changes, and notes production, staging or development from `.env.production` / `.env.staging`.

## Context rules

`CLAUDE.md` holds rules telling Claude what not to read. They are instructions, not a block. Only the token guard blocks.
