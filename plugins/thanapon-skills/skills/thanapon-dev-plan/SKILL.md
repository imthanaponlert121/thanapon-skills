---
name: thanapon-dev-plan
description: Rewrites a project's docs/plan/roadmap.md into five development stages (core feature, test core, UI, final evaluate, ship) from the brief and the files that already exist. Use when the user says "plan development stages", "rewrite roadmap", "dev plan", "re-plan", or after thanapon-idea-interview and thanapon-project-init.
---

# Dev plan

Turns `docs/plan/brief.md`, the old roadmap and the current code into a staged roadmap. It writes plan documents only, never product code, and asks no questions. Gaps become listed assumptions.

## Steps

1. **Gather.** Read `docs/plan/brief.md`, `docs/plan/roadmap.md`, `CLAUDE.md` and `git log -5`. Follow the project's context rules: search first, never bulk-read docs. List files, then grep or sample only what shows whether a feature exists. Send broad exploration to a subagent.
2. **Detect.** GitHub: `git remote -v` contains github.com. Also check for `.github/workflows`, README, LICENSE, a test command and a deploy target. Record each as yes or no.
3. **State.** For each Must and Should feature mark built, tested, shipped or missing, with the evidence (file, test, commit). Mark `done` only with evidence.
4. **Write.** Read `roadmap-template.md` and `stages.md`. Fill the five stages in order. Keep finished work as `done` one-liners, and plan only what is missing. Drop GitHub items when there is no remote.
5. **Show, then wait.** Show the proposed roadmap and a short diff summary (stages added, tasks kept as done, tasks dropped). Overwrite `docs/plan/roadmap.md` only after the user approves. Put the old roadmap in git history, or in `docs/plan/roadmap-archive.md` if it is untracked. If you add a doc, update the folder map and docs table in `CLAUDE.md`.

## Rules

- One verifiable outcome per task, each with an owner: `[Claude]` or `[You]`.
- Status markers are only `todo`, `doing`, `done`, so later status checks can read the file cheaply. Exactly one stage is `doing` at a time.
- A stage starts only after the user signs off the previous exit gate. Say so in the roadmap.
- Stage 2 uses a simple throwaway UI (bare HTML page, CLI or basic form) so the core can be checked by hand. Polish belongs to stage 3.
- Tests use fakes, never real paid calls.
- Keep the roadmap scannable, about 80 lines for a mid-size project.
- Re-running is safe. Keep every task already `done`, and move the `doing` marker to the real current stage.

## Gotchas

- Do not mark a stage done because files exist. Require a passing test run or a user check.
- Do not copy the stage menu in full. Drop tasks that do not apply, and add project-specific ones.
- Do not invent GitHub tasks for a project with no remote. Cover local release and deploy only.
- Do not ask the user questions. Write assumptions into the roadmap and let the approval step catch them.

## References

- `stages.md`: read at step 4, the goal, tasks, checks and exit gate of each stage.
- `roadmap-template.md`: read at step 4, the output layout.
