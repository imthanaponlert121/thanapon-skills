# {{PROJECT_NAME}}

{{OVERVIEW: 50 words, what the project is and who it is for}}

Stack: {{TECH_LINE}}

## Context Rules
1. Do not read docs to "get oriented". This file is enough to start.
2. Before a task, open only the doc whose "Read when" matches. Usually one, never the whole docs/ folder.
3. Never bulk-read (`cat docs/*`, several docs or folders "just in case"). Search first, then read the part you need.
4. docs/reference/ and .claude/ stay closed unless the task is about them.
5. When you add, move or remove a folder or doc, update the maps below in the same change.
6. Status questions: use docs/plan/roadmap.md, `git log -5` and one test run. Do not read source files to verify. Send broad code exploration to a subagent, and trim long command output with `head` or `grep`.

## Critical Rules
{{CRITICAL_RULES: numbered, 4-7 rules, the most important first}}

## Quick Start
```
{{QUICK_START_COMMANDS: install, dev, test, build}}
```

## Folder Map
| Folder | Holds |
|--------|-------|
{{FOLDER_ROWS: one row per project folder, "| [path/](path/) | a few words |"}}

## Docs
| Doc | Read when |
|-----|-----------|
{{DOC_ROWS: one row per existing doc, "| [docs/x.md](docs/x.md) | the task that needs it |"}}

## Troubleshooting
| Issue | Fix |
|-------|-----|
{{TROUBLESHOOTING_ROWS: 3-5 issue/fix pairs}}
