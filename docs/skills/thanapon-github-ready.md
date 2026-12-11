# thanapon-github-ready

Audits a repo and fills the gaps to make it production-grade on GitHub. Works on any repo at any time.

**Say:** "make this repo GitHub ready", "write the README", "add CI and templates", "prepare to publish", "release notes", or `/thanapon-github-ready`.

## Steps

1. **Audit** with `scripts/audit.py`: stack, remote, test command, each file ok / weak / missing, and a secrets check on tracked files.
2. **Ask once** for missing values only: license, copyright holder, contacts. It never invents a contact.
3. **Gap report** as a table. It waits for your approval. Weak files get a proposed diff, not a rewrite.
4. **Write** what is missing: README, `docs/` guides, LICENSE, CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, CHANGELOG, issue and PR templates, CI workflow, dependabot, CODEOWNERS.
5. **Verify**: re-audit, YAML parses, links resolve, no placeholders left, secrets clean, tests run once.
6. **GitHub settings**: shows the `gh` commands for description, topics, branch protection and release, and runs each only on your yes.

It never pushes, force-pushes, or publishes a release without asking. It adds no Claude co-author or "generated with" lines to commits or pull requests.

## README format

Short and non-technical: a clear overview, a demo screenshot when possible, requirements, installation, and links to the docs for everything else. Detail lives in `docs/`: how to use, settings, troubleshooting, and one page per skill, module or feature when there are several.

## Limits

- A tracked `.env`, database, key or token is a blocker. Git history needs cleaning, not just deleting the file.
- Branch protection needs admin rights and one finished CI run.
- A skills-collection README belongs to [thanapon-skill-creator](thanapon-skill-creator.md).
