# Troubleshooting

| Problem | Fix |
|---------|-----|
| Skill does not appear after install | Check the folder is `~/.claude/skills/<skill-name>/SKILL.md` (one level deep). Restart Claude Code if the `skills` folder was just created. |
| Project init says templates are missing | You copied only `SKILL.md`. Copy the whole `thanapon-project-init` folder, including `templates/`. |
| github-ready cannot find `audit.py` | Copy the whole `thanapon-github-ready` folder, including `scripts/` and `templates/`. |
| Hooks do nothing | Confirm `.claude/settings.json` has the `hooks` block and the script paths exist. Run the command from the settings by hand. Restart the session or open `/hooks` so new hooks load. |
| bash hook reports `jq` is required | Install `jq`, or re-run project init and choose Node. |
| Prompts blocked at the limit | Run `/compact` or `/clear`. |
| `/plugin` is not recognized | Update Claude Code, or use a manual install method. |
| Symlink creation fails on Windows | Run PowerShell as Administrator or enable Developer Mode, or use manual copy. |
| github-ready reports a BLOCKER | A secret, `.env` or database file is tracked by git. Remove it, rotate the secret, and clean history before publishing. |
| `gh` commands fail | Run `gh auth status`. Branch protection needs admin rights and one finished CI run. |

Still stuck? Ask `ask-thanapon` (see [skills/ask-thanapon.md](skills/ask-thanapon.md)) or open an issue on the repo.
