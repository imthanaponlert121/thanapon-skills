---
name: thanapon-setup
description: Build one central Claude ecosystem holding all your work areas (writing, email, client files, code projects, any others) in one hub folder, with one index. Use when the user says "setup ecosystem", "thanapon setup", "one place for all my work", or asks to organize several jobs in one workspace.
---

# Thanapon Setup

Build one hub folder for all of the user's work. The user picks the areas. The hub gets one `CLAUDE.md`, one root `INDEX.md` and one folder per area. A code project is an area too, and it gets its own scaffold from `thanapon-project-init`.

Area model and hub layout: `references/areas.md`. Templates: `templates/`. Checker: `scripts/check_ecosystem.py`.

## Steps

1. **Choose the hub.** Default is the current folder. If it is already a skills collection (has `.claude-plugin/marketplace.json`), stop and point to `thanapon-skill-creator`.
2. **Set up the hub root.** Invoke `thanapon-project-init` at the hub root. Say the hub has no stack, so it adds no source folders. This gives the hub its `CLAUDE.md`, `docs/`, and `.claude/` hooks.
3. **Ask one round, numbered options.**
   - Areas: pick any from the menu or add your own. Menu: writing and reports, email and communication, client files and deliverables, code project, research and knowledge, other (name it).
   - Per area: a folder name, one sentence of purpose, and a "read when" phrase.
   - Per area, parts: notes, data, files. The area kind sets the default (see `references/areas.md`).
4. **Show the full tree** and wait for `y/n`. Never overwrite an existing file.
5. **Build each area.**
   - Notes-only areas: `<area>/INDEX.md` from `templates/area/INDEX.md`, plus `data/` from `templates/data/README.md` if chosen.
   - Client files: `<area>/files/MANIFEST.md` from `templates/files/MANIFEST.md`. The Checked and Sent columns are filled in by the user, not by setup.
   - Code project: create the folder, then invoke `thanapon-project-init` inside it. Let it ask its own questions. Its `CLAUDE.md` belongs to that area.
6. **Write the hub index.** `INDEX.md` at the hub root from `templates/hub/INDEX.md`, one row per area. Add one folder-map row per area to the hub `CLAUDE.md`.
7. **Git-ignore raw data.** If an area keeps `data/raw/` out of git (the default), append the path to the hub `.gitignore`, creating it if missing.
8. **Verify.** Run `python <skill-folder>/scripts/check_ecosystem.py <hub-root>` and fix every error. Exit code must be 0.
9. **Report.** Give the tree, the area list, the checker result, the token estimate for the hub `CLAUDE.md`, and the restart reminder for hooks.

## Gotchas

- Areas are folders inside one hub. Do not run setup once per job.
- Do not push the hub to a public GitHub remote. Client files and data sit in the same tree as code areas.
- A code area has its own nested `CLAUDE.md` and `.claude/`. Link it from the hub folder map, or the checker fails.
- Do not write source code. Code areas follow `thanapon-project-init`'s rules.
- Each area keeps one fact in one place. Cross-area links are fine, copies are not.
