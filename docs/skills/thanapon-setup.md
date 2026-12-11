# thanapon-setup

Builds one central hub for all of your work. You pick the areas (writing, email, client files, code projects, or your own), and the skill builds them in one folder with one index and one set of rules.

**Say:** "setup ecosystem", "thanapon setup", or `/thanapon-skills:thanapon-setup`.
**Needs:** the whole skill folder, including `templates/` and `scripts/`, and Python 3 for the checker.

## The hub

```
<hub>/
  CLAUDE.md          context rules and folder map (from thanapon-project-init)
  INDEX.md           one row per area
  docs/              hub docs (from thanapon-project-init)
  .claude/           hooks (from thanapon-project-init)
  <area>/            one folder per area, with INDEX.md
  <code-area>/       code project, scaffolded by thanapon-project-init
```

The hub root is set up once with `thanapon-project-init`. Each area is then added as a folder. A code project is an area too, and it keeps its own `CLAUDE.md` and hooks.

## Area kinds

| Kind | What it gets |
|------|--------------|
| Writing and reports | `INDEX.md` and notes |
| Email and communication | `INDEX.md` and summaries. Mail itself is read in session through the Gmail connector. |
| Client files and deliverables | `INDEX.md`, plus `files/MANIFEST.md` with Version, Checked and Sent columns |
| Code project | a folder scaffolded by `thanapon-project-init` |
| Research and knowledge | `INDEX.md`, notes, and `data/` |

The skill asks which areas you want and what each one holds, shows the full tree, and waits for `y/n`. It never overwrites a file.

## Verification

```
python <skill-folder>/scripts/check_ecosystem.py <hub-root>
```

The checker fails on a missing hub scaffold file, an area that the hub `INDEX.md` or `CLAUDE.md` does not list, a folder with notes but no index, a broken link, an unfilled `{{PLACEHOLDER}}`, or a missing `data/` or `files/` piece. It estimates the hub `CLAUDE.md` size against the 800-token target.

Area rules are in `references/areas.md` inside the skill folder. Restart the session or open `/hooks` after setup so the hooks load.
