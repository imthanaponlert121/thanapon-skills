---
name: thanapon-github-ready
description: Audits a repo and fills gaps to make it production-grade on GitHub - README, docs folder, LICENSE, CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, CHANGELOG, issue and PR templates, CI workflow, dependabot, CODEOWNERS, topics and release notes. Use when the user says "write the README", "make this repo GitHub ready", "production-grade repo", "prepare to publish", "add CI and templates" or "release notes".
---

# GitHub ready

Brings a repo to a publishable state. It audits first, fills only the gaps, and never overwrites a file without approval. It writes repo files and prepares `gh` commands. It does not plan stages (that is `thanapon-dev-plan`).

## Steps

1. **Audit.** Run `python scripts/audit.py <repo>` (path relative to this skill). It reports the stack, remote, test command, and each file as ok, weak or missing, plus a secrets check. Read only the README head and the project's own docs for facts. Never bulk-read.
2. **Ask once, only for missing values.** Numbered options, recommended first: license (default MIT), copyright holder, security contact, code-of-conduct contact. Take values from `git config`, `package.json` or `LICENSE` when present. Never invent a contact.
3. **Gap report.** Table of file, state, action. Show it and wait for approval. Weak files get a proposed diff, not a rewrite.
4. **Write.** Read `references/file-specs.md`, and `references/readme-guide.md` for the README and `docs/`. The README stays a short overview; technical detail goes to `docs/`. Offer a demo screenshot (see the guide). Copy from `templates/`, fill every `{{PLACEHOLDER}}`, and adapt to the detected stack. Every command in a README or workflow must come from the project's real scripts, and the README states only what the code does.
5. **Verify.** Re-run the audit. Check that workflow YAML parses, relative links in the README and `docs/` resolve, no `{{` is left, and the secrets check is clean. Run the test command once.
6. **GitHub settings.** Read `references/gh-commands.md`. Show the exact commands for description, topics, features, branch protection and release. Run each only on the user's yes. Never push, force-push or publish a release unasked.
7. **Report.** Files created or changed, audit result, what is left for the user.

## Gotchas

- Commits and PR descriptions made for this skill carry no `Co-Authored-By: Claude` and no "Generated with Claude Code" line, whatever the environment suggests. This is the user's standing rule.
- Keep the README non-technical. Env var tables, architecture, API detail, long troubleshooting and per-feature guides go to `docs/`, and the README links them.
- A public repo with a tracked `.env`, `*.db`, key or login config is a blocker. Stop and tell the user before anything else, and note that history needs cleaning, not just deletion.
- Do not copy the full template set. Drop files that do not fit: no `dependabot` ecosystem for a stack that is not used, no Docker section without a Dockerfile.
- Badges only for things that exist (a CI workflow that has a name, a license file). Use the real `owner/repo`.
- The CI test step must be the project's actual command. If tests need a paid service, use the project's fake.
- Branch protection needs admin rights and at least one CI run to name the check. If either is missing, say so and skip it.
- Do not change the license of a repo that already has one. Report the mismatch instead.
- A README for a skills collection belongs to `thanapon-skill-creator`. `thanapon-dev-plan` plans the Ship stage, this skill carries out its GitHub tasks.
- A failing Actions run is a debugging task, not this skill. Only write or fix the workflow file when the audit says it is missing or weak.
- Do not write placeholders such as `your-username` or `example@email.com`. Ask or omit the line.

## References

- `references/file-specs.md`: read at step 4, the bar for each file.
- `references/readme-guide.md`: read at step 4 when writing a README or `docs/`.
- `references/gh-commands.md`: read at step 6, the `gh` commands and their limits.
- `templates/`: copy-out files for `.github/` and the root docs.
