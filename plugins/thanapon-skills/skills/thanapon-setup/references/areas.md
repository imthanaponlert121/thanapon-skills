# Areas

One hub holds every area of the user's work. Each area is a folder at the hub root. The hub is one ecosystem, not one ecosystem per job.

## Standard areas

Create all of these. Do not ask for names or purposes.

| Folder | Holds | Read when | Parts |
|--------|-------|-----------|-------|
| `writing/` | reports, drafts, essays, templates | writing or editing a document | notes |
| `email/` | email summaries, replies, decisions; mail itself is read through the Gmail connector in session | handling mail or messages | notes |
| `clients/` | client files and deliverables | preparing or checking a deliverable | notes, `files/` |
| `projects/` | code projects, one folder each | working on code | notes |
| `research/` | sources, study notes, extracted data | looking something up or studying | notes, `data/` |

## Sorting rules

| Item | Goes to |
|------|---------|
| Folder with `.git`, `package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod` or source files | `projects/<name>/` |
| Reports, drafts, CVs, cover letters, essays | `writing/` |
| Saved emails, message exports, communication templates | `email/` |
| Files made for or received from a client, invoices, contracts | `clients/files/`, one `MANIFEST.md` row each |
| Papers, course material, datasets | `research/`; datasets in `research/data/raw/` |

A folder that only groups projects (no `.git` or code of its own, such as `project/`) is not moved as one. Move each project in it into `projects/`. If a name is already taken there, that one stays and the report names both copies.

## Stays where it is

- Hidden files and folders (`.claude/`, `.git/`, `.env`).
- Hub scaffold: `CLAUDE.md`, `INDEX.md`, `docs/`, `README.md`, `LICENSE`, `.gitignore`.
- Anything a `CLAUDE.md`, `.claude/` setting or skill refers to by path, such as `shared/` or `logs/`. Search for the name before proposing a move.
- Package files at the hub root (`package.json`, lock files, `node_modules/`).
- Anything you cannot classify with confidence.

## Hub layout

```
<hub>/
  CLAUDE.md          from thanapon-project-init; folder map has one row per area
  INDEX.md           one row per area: area, read when
  docs/              hub docs from thanapon-project-init, plus move-log.md
  .claude/           hooks, from thanapon-project-init
  <area>/
    INDEX.md         purpose, status, notes table
    <note>.md
    data/            optional: README.md, raw/, processed/
    files/           optional: MANIFEST.md
  projects/
    INDEX.md         one row per project
    <project>/       keeps its own files; the hub checker does not look inside
```

## Rules

- Area folder names are lowercase kebab-case, unique at the hub root. Moved projects keep their own names.
- The hub `INDEX.md` lists areas only. Notes live in their area.
- Each fact lives in one area. A note in another area is linked, not copied.
- A file that belongs to two areas lives in the area that owns it, and the other area links to it.
- An area holds about 15 notes at most before it is split into sub-folders with their own `INDEX.md`.
