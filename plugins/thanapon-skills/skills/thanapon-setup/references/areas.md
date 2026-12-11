# Areas

One hub holds every area of the user's work. Each area is a folder at the hub root. The hub is one ecosystem, not one ecosystem per job.

## Hub layout

```
<hub>/
  CLAUDE.md          from thanapon-project-init; folder map has one row per area
  INDEX.md           one row per area: area, read when
  docs/              hub docs, from thanapon-project-init
  .claude/           hooks, from thanapon-project-init
  <area>/
    INDEX.md         purpose, status, notes table
    <note>.md
    data/            optional: README.md, raw/, processed/
    files/           optional: MANIFEST.md
  <code-area>/       from thanapon-project-init: own CLAUDE.md and .claude/
```

## Area kinds

| Kind | Default parts | Notes |
|------|---------------|-------|
| Writing and reports | notes | report structure, drafts, templates |
| Email and communication | notes | summaries and decisions; mail itself is read through the Gmail connector in session |
| Client files and deliverables | notes, files | files/MANIFEST.md tracks version, checked, sent |
| Code project | project-init | nested CLAUDE.md and .claude/; code stays in the area |
| Research and knowledge | notes, data | sources and extracted data |
| Other | user's choice | |

## Rules

- Area folder names are lowercase kebab-case, unique at the hub root.
- The hub `INDEX.md` lists areas only. Notes live in their area.
- Each fact lives in one area. A note in another area is linked, not copied.
- A file that belongs to two areas lives in the area that owns it, and the other area links to it.
- An area holds about 15 notes at most before it is split into sub-folders with their own `INDEX.md`.
- Inside a code area, `thanapon-project-init`'s rules apply.
