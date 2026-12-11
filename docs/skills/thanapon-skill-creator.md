# thanapon-skill-creator

Builds a new skill inside a skills collection repo, and creates the collection if you have none.

**Say:** "make a skill", "new skill", "skills collection", or `/thanapon-skill-creator`.

## How it works

1. Finds your collection (current folder, parents, children) and asks whether to use it, use another, or create a new one.
2. If creating: plugin manifest, README, CHANGELOG and license from templates.
3. Interviews you in numbered-option rounds: what the skill enables, trigger phrases, output, what Claude gets wrong by default, scripts or templates needed, how to test.
4. Drafts the skill under the rule "detailed while concise": a short `SKILL.md`, a Gotchas section, bulk in `references/`, `templates/` and `scripts/`.
5. Validates with `scripts/validate.py` and fixes every error.
6. Tests triggers with 6-8 prompts, half of them near-misses.
7. Updates the README table, CHANGELOG and plugin version, and proposes a commit message with the same version.

It never pushes, and commits only when asked. Commit messages carry no Claude co-author lines.

Run the validator yourself from the repository root:

```
python plugins/thanapon-skills/skills/thanapon-skill-creator/scripts/validate.py .
```

See also [adding a skill](../adding-a-skill.md).
