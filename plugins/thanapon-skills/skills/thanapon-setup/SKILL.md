---
name: thanapon-setup
description: Build one central Claude ecosystem with every standard work area (writing, email, client files, code projects, research) in one hub folder, then sort existing files into them. Use when the user says "setup ecosystem", "thanapon setup", "one place for all my work", "sort my files", or asks to organize several jobs in one workspace.
---

# Thanapon Setup

Build one hub folder for all of the user's work. Create every standard area without asking the user to categorize anything, then sort what is already there into those areas. The user answers one `y/n`.

Area names, purposes and sorting rules: `references/areas.md`. Templates: `templates/`. Checker: `scripts/check_ecosystem.py`.

## Steps

1. **Choose the hub.** Default is the current folder. If it is already a skills collection (has `.claude-plugin/marketplace.json`), stop and point to `thanapon-skill-creator`.
2. **Scan.** List the top level of the hub, hidden items included. Read only enough of each item (names, a README, first lines) to classify it. Also scan any other folder the user names. Change nothing yet.
3. **Classify.** Give every item one destination or "stays", using the sorting rules in `references/areas.md`. When unsure, it stays. Do not ask about single items.
4. **Show one plan and wait for `y/n`:** the full tree with all five areas, a move table (from, to, why), the items that stay and why, and the hub files to create. Add a custom area only if the user asked for one. The user can change rows in their reply; apply the changes and continue.
5. **Set up the hub root.** Follow `thanapon-project-init` for the hub root only, without its questions: the hub has no stack and adds no source folders, hook language is Node if `node` exists, else bash (PowerShell on Windows), and the `y/n` in step 4 already approved the files.
6. **Create every area** in the table in `references/areas.md`, even when nothing will go in it: `INDEX.md` from `templates/area/INDEX.md`, plus `data/` from `templates/data/README.md` or `files/MANIFEST.md` from `templates/files/MANIFEST.md` where the table says so. The Checked and Sent columns are filled in by the user.
7. **Move.** Follow the move rules below. After moving, give every folder of notes outside the projects an `INDEX.md` and add moved notes and projects to their area index.
8. **Write the hub index.** `INDEX.md` at the hub root from `templates/hub/INDEX.md`, one row per area. Add one folder-map row per area to the hub `CLAUDE.md`, plus rows for folders that stayed.
9. **Git-ignore raw data.** Append each `data/raw/` path to the hub `.gitignore`, creating it if missing.
10. **Verify.** Run `python <skill-folder>/scripts/check_ecosystem.py <hub-root>` and fix every error. Exit code must be 0.
11. **Report.** Give the tree, what moved, what stayed, anything a move broke, the checker result, the token estimate for the hub `CLAUDE.md`, and the restart reminder for hooks.

## Move rules

- Never overwrite or delete. If the destination exists, the item stays and the report says so.
- A git repo or code project moves as one whole folder. Never split or edit its contents.
- Write `docs/move-log.md` before moving: one `| From | To |` row per item, paths as plain text. To undo, move each "To" back to "From".
- Fix links in moved notes that point to other moved items.
- After moving, warn that virtual environments (`.venv`) must be recreated and that absolute paths, shell aliases and Claude project memory still point at the old location.

## Gotchas

- Areas are folders inside one hub. Do not run setup once per job.
- Do not run `thanapon-project-init` inside `projects/` or ask its questions there. New projects get it later, one at a time.
- Do not push the hub to a public GitHub remote. Client files and data sit in the same tree as code areas.
- Do not write source code.
- Each area keeps one fact in one place. Cross-area links are fine, copies are not.
