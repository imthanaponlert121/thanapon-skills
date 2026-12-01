---
name: thanapon-skill-creator
description: Build a new Claude Code skill inside a skills collection repo, and create the collection (plugin, README, CHANGELOG, license) if none exists. Use when the user wants to create, add or improve a skill, or says "make a skill", "new skill" or "skills collection".
---

# Skill creator

Builds skills that are detailed while concise, inside a collection repo that is ready to publish. Rules live in `references/`; read them at the step that names them, not before.

## Steps

1. **Find the collection.** Run `python scripts/validate.py --find` (path relative to this skill). One match: ask with numbered options: 1 use it, 2 use another path, 3 create a new collection. Several matches: list them as numbered options. None: go to step 2.
2. **Create the collection (only if none, or the user chose 3).** Ask in one round: collection name (default `<github-user>-skills`), GitHub user, owner name, license (default MIT), location (default current folder). Read `references/readme-style.md` and `references/changelog.md`. Copy `templates/collection/` to the location (`marketplace.json` goes in `.claude-plugin/`, `plugin.json` in `plugins/<name>/.claude-plugin/`), fill every `{{PLACEHOLDER}}`, and add `plugins/<name>/skills/`. Offer `git init`. Never push.
3. **Capture intent** in numbered-option rounds, one question at a time, recommended option first. If the user says "turn this into a skill", extract answers from the conversation and confirm instead of asking again. Cover: what the skill enables, trigger phrases, output and who consumes it, what Claude gets wrong by default, any need for scripts, templates, config, memory or hooks, and how to test it. Name it with the collection's existing prefix.
4. **Draft** from `templates/skill/SKILL.md`, following `references/skill-rules.md`. Put only non-obvious knowledge in the body; move bulk to `references/`, `templates/` or `scripts/`.
5. **Validate.** Run `python scripts/validate.py <collection>` and fix every ERROR; fix WARNs unless there is a stated reason.
6. **Test triggers.** Write 6-8 realistic prompts, half of them near-misses that should not trigger. Compare behaviour with and without the skill, generalize fixes instead of patching one prompt, and add real failures to Gotchas. For full evals, offer Anthropic's skill-creator.
7. **Bookkeeping.** Add the skill to the README table, add a CHANGELOG entry, bump the plugin version (see `references/changelog.md`), validate again, and propose a commit message with the same version. Commit only if asked.
8. **Report** in a few lines: what was created, validator result, and the one next step.

## Gotchas

- Do not push unless asked. If push is blocked, hand over the `git push` command.
- Every behaviour change needs a plugin version bump and a CHANGELOG entry.
- An unquoted `: ` in the description breaks the frontmatter YAML.
- The folder name must equal the `name` field.
- Do not copy "pushy" descriptions; every description is loaded in every session and costs tokens.
- If git leaves undeletable `.lock` files, rename them; never remove one a running git may hold.

## References

| File | Read when |
|---|---|
| `references/skill-rules.md` | drafting or reviewing a skill (step 4, 5) |
| `references/readme-style.md` | writing or updating a README (step 2, 7) |
| `references/changelog.md` | creating a collection or finishing a change (step 2, 7) |
