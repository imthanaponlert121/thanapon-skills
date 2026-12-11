# Stages

Pick from these menus. Drop what does not apply and add project-specific tasks. Each task is one line with one verifiable outcome and an owner.

## 1. Core feature

Goal: the smallest working logic or backend, no polish.

- `[Claude]` Build each Must feature's logic. State the input and output of every task.
- `[Claude]` Put external calls (paid APIs, CLIs) behind a fake for tests.
- `[Claude]` Add limits and error paths the brief names (budget, timeout, caps).

Exit gate: the core works from a script or an API call.

## 2. Test core feature

Goal: prove the core works before any UI work.

Claude checks:
- Unit and integration tests pass, using fakes.
- Type check and lint pass.
- The app starts and one core scenario runs end to end.

You check (simple throwaway UI first, such as a bare HTML page, CLI or basic form):
- One numbered pass/fail step per Must scenario from the brief, copied from its `Done when:` line.
- One failure-path step (bad input, limit hit).

Exit gate: all automated tests pass and the user confirms the core by hand.

## 3. UI development

Goal: the real interface on top of a proven core. Starts only after stage 2 sign-off.

- `[Claude]` Design screens and components, then build them.
- `[Claude]` Handle empty, loading and error states on every screen.
- `[Claude]` Responsive pass (phone, laptop) and accessibility pass (keyboard, labels, contrast).

Claude checks: UI tests or a screenshot run, type check, no console errors.
You check: walk each screen with real data and note what to change.

Exit gate: the user reviews the UI and approves it.

## 4. Final evaluate and test

Goal: find what is left before shipping.

Claude checks:
- Full test suite and one end-to-end run.
- Every Must and Should requirement and scenario in the brief, traced to a test or a check.
- Security and secrets scan (no tokens, keys or personal data in files or history).
- Migration review, if the project has a database.
- Performance sanity check on the slowest path.

You check: run the brief's scenarios once as a real user.

Record each finding as fixed or deferred, with deferred items listed in a "Deferred" section of the roadmap.

Exit gate: no open blockers.

## 5. Ship

Goal: released, deployed and verified.

Always:
- `[Claude]` Update the version, CHANGELOG and docs.
- `[Claude]` Write or confirm deploy steps, then `[You]` run the deploy.
- `[Claude]` Post-ship smoke test, listed as steps.

Only when the project has a GitHub remote:
- `[Claude]` Work on a branch and open a pull request. Never force-push to the main branch.
- `[Claude]` CI workflow (tests and type check).
- `[Claude]` README, LICENSE, issue and pull request templates.
- `[Claude]` Repo description and topics, release tag and release notes.
- `[Claude]` Confirm no secrets are committed (scan before the first push of the release).
- `[You]` Approve the pull request and the push.

Exit gate: shipped and verified by the smoke test.
