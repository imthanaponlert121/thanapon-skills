# thanapon-setup

Builds one central hub for all of your work. The skill creates every standard area (writing, email, client files, code projects, research), sorts your existing files into them, and asks you one `y/n`.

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
  projects/          your code projects, one folder each
```

The hub root is set up once with `thanapon-project-init`. Each area is then added as a folder. Projects keep their own files; run `thanapon-project-init` inside one when you want the scaffold.

## Areas

| Folder | What it gets |
|--------|--------------|
| `writing/` | `INDEX.md` and notes |
| `email/` | `INDEX.md` and summaries. Mail itself is read in session through the Gmail connector. |
| `clients/` | `INDEX.md`, plus `files/MANIFEST.md` with Version, Checked and Sent columns |
| `projects/` | `INDEX.md`, one folder per code project |
| `research/` | `INDEX.md`, notes, and `data/` |

All five are created, even when empty. Ask for more by name.

## Sorting

The skill scans the hub, then shows one plan: the tree, a move table and what stays. Nothing changes until you answer `y`. It never overwrites or deletes, moves a code project as one whole folder, leaves unsure items in place, and writes `docs/move-log.md` so you can undo.

Hidden folders, hub files and anything referenced by path (by `CLAUDE.md`, settings or a skill) stay put. Moved projects may need their `.venv` recreated, and absolute paths pointing at the old location need updating.

## Verification

```
python <skill-folder>/scripts/check_ecosystem.py <hub-root>
```

The checker skips the inside of nested code projects. It fails on a missing hub scaffold file, an area that the hub `INDEX.md` or `CLAUDE.md` does not list, a folder with notes but no index, a broken link, an unfilled `{{PLACEHOLDER}}`, or a missing `data/` or `files/` piece. It estimates the hub `CLAUDE.md` size against the 800-token target.

Area rules are in `references/areas.md` inside the skill folder. Restart the session or open `/hooks` after setup so the hooks load.
