---
name: ask-thanapon
description: Answers questions about using the thanapon-skills collection - which skill to use, how to install or update, what a setting does, why a skill or hook fails. Use when the user says "ask thanapon", "how do I use thanapon-skills", "which thanapon skill should I use", "thanapon skill not working" or asks about thanapon-idea-interview, thanapon-project-init, thanapon-dev-plan, thanapon-github-ready or thanapon-skill-creator.
---

# Ask thanapon

Answers questions about the thanapon-skills collection from its docs. It only answers. To run a skill, point the user to that skill.

## Steps

1. **Match the topic** with `references/doc-map.md`: install, how-to-use, settings, troubleshooting, or one skill's page.
2. **Read that one page.** Look for a local clone first (`find ~ -maxdepth 4 -type d -name thanapon-skills`, then `docs/` inside it). If none, fetch the raw URL from the map with `curl -s`. Read one page, never the whole docs folder.
3. **Answer** in a few lines: the exact command or phrase to say, then the link to the page. Quote nothing long.
4. **If the docs do not cover it**, say so and suggest opening an issue on the repo. Do not guess.

## Gotchas

- Docs describe the latest version. If the user's installed skill behaves differently, ask for the plugin version (`/plugin` list, or the skill folder's date) and point to `CHANGELOG.md`.
- Plugin-installed skills are namespaced (`thanapon-skills:thanapon-project-init`), manual installs are not. Give the form that matches how they installed.
- Do not run installers, `gh` or `git` commands for the user here. Show the command and let them run it.
- Questions about their own project, not the collection, are not for this skill.

## References

- `references/doc-map.md`: read at step 1, topic to doc page, with local path and raw URL.
