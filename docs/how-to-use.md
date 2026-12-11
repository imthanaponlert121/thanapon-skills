# How to use

The skills work alone. The first three are designed as a chain for a new project.

## The chain

1. **Interview.** In a new, empty folder start Claude Code and say "interview me about my idea" (or `/thanapon-idea-interview`). Answer each round by number. It saves `docs/plan/brief.md`. See [thanapon-idea-interview](skills/thanapon-idea-interview.md).
2. **Init.** Say "init project" (or `/thanapon-project-init`). It reads the brief, asks which hook language you want, shows the files it plans to create and waits for your confirmation. See [thanapon-project-init](skills/thanapon-project-init.md).
3. **Plan.** Say "plan development stages" (or `/thanapon-dev-plan`). It proposes a five-stage `docs/plan/roadmap.md` and writes it only after you approve. Re-run it any time. See [thanapon-dev-plan](skills/thanapon-dev-plan.md).

## Any time, any repo

- **Publish.** Say "make this repo GitHub ready" (or `/thanapon-github-ready`). It audits the repo, shows a gap report, then fills README, LICENSE, CI, templates and more. See [thanapon-github-ready](skills/thanapon-github-ready.md).
- **Build a skill.** Say "make a new skill" (or `/thanapon-skill-creator`). See [thanapon-skill-creator](skills/thanapon-skill-creator.md).
- **Ask a question.** Say "ask thanapon how do I ..." (or `/ask-thanapon`) for help with the collection itself. See [ask-thanapon](skills/ask-thanapon.md).

## Safe by design

No skill pushes to GitHub, force-pushes, or overwrites an existing file without your approval. Project init never overwrites a file and merges into an existing `.claude/settings.json`.
