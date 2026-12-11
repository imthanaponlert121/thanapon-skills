# thanapon-dev-plan

Rewrites `docs/plan/roadmap.md` into five development stages, from the brief and the files that already exist.

**Say:** "plan development stages", "rewrite roadmap", "dev plan", or `/thanapon-dev-plan`.
**Writes:** plan documents only, never product code. It asks no questions: gaps become listed assumptions.

## Stages

1. Core feature
2. Test core feature: Claude's automated checks, plus your manual checklist on a simple throwaway UI
3. UI development
4. Final evaluate and test
5. Ship. GitHub tasks appear only when the project has a GitHub remote.

Each stage has owner-tagged tasks (`[Claude]` or `[You]`), a Claude checks list, a You check list, an exit gate and a `todo`/`doing`/`done` marker. A stage starts only after you sign off the previous exit gate.

## How it works

1. Reads the brief, old roadmap, `CLAUDE.md` and recent commits, and samples code only where needed.
2. Detects a GitHub remote, CI, README, LICENSE, test command and deploy target.
3. Marks each feature built, tested, shipped or missing, with evidence. `done` needs a passing test or a user check, never just files existing.
4. Writes the roadmap, keeping finished work as `done` one-liners.
5. Shows the proposal and a diff summary. It overwrites the roadmap only after you approve. The old roadmap stays in git history, or `roadmap-archive.md` if untracked.

Safe to re-run mid-project: finished tasks stay `done` and the `doing` marker moves to the real current stage.

The GitHub tasks in the Ship stage are carried out by [thanapon-github-ready](thanapon-github-ready.md).
