# README and docs guide (project)

For an application or library repo. For a skills-collection README, `thanapon-skill-creator` has its own style.

The README is a short front door, not the manual. A stranger reads it in a minute and knows what the project is, sees it, installs it, and finds the docs. Technical detail does not belong here.

## Facts first
Collect from `package.json` / `pyproject.toml`, `CLAUDE.md`, `docs/plan/brief.md`, scripts and the `Dockerfile`. A claim with no source in the repo does not go in.

## README sections, in order
1. **Title**, one-sentence value statement, badges (CI, license, version) only if real.
2. **Overview**: the problem, who it is for, 3-5 plain-language bullets from the Must features. No jargon, no internals.
3. **Demo**: a screenshot `docs/images/demo.png` (and more if useful). See below.
4. **Requirements**: tools and versions, as a short list.
5. **Installation**: numbered commands that work from a clean clone, plus the one command to run it. Test each against the scripts.
6. **Documentation**: a table linking the `docs/` pages.
7. **Contributing, Security, License**: one line each, linking the files; license named.

Target under 100 lines. Nothing that needs scrolling past the first screen to answer "what is this and how do I run it". Add a table of contents only if the README passes 100 lines.

## Demo screenshot
- UI project: start the app, capture the main screen with the built-in browser or screenshot tools, save to `docs/images/demo.png`. Use sample data. Show the user the image and confirm it holds no private data before linking it.
- CLI or library: a terminal screenshot of one typical run, or skip.
- Cannot capture (needs login, secrets, hardware): ask the user to supply it, or omit the section. Never draw or fake one.
- Link with alt text: `![Board with cards in nine columns](docs/images/demo.png)`.

## docs/ folder
Put everything technical here, one topic per file, each starting with one line saying what it covers. Always:

| File | Holds |
|------|-------|
| `docs/README.md` | Index table: page, read when |
| `docs/how-to-use.md` | Main tasks as steps, commands or short walkthroughs |
| `docs/settings.md` | Configuration: env var table (name, purpose, default, required), config files. Never real values |
| `docs/troubleshooting.md` | Problem and fix table, from real errors seen in the repo |

Add when they apply:

| File | When |
|------|------|
| `docs/installation.md` | Install has options (Docker, several OS) or more than one screen of steps |
| `docs/deployment.md` | A Dockerfile, compose file or deploy target exists |
| `docs/architecture.md` | Several moving parts a contributor must understand |
| `docs/api.md` | The project exposes an API |
| `docs/<name>/` per feature | Several skills, modules, commands or features. One page each in `docs/<kind>/<name>.md` (for example `docs/skills/`, `docs/modules/`), indexed from `docs/README.md` and from the README |

Reuse existing docs. If the project already has `docs/guides/` or similar, link to it instead of duplicating, and only add what is missing.

## Style
- Plain English, short sentences, real commands in fenced blocks with a language tag.
- Do not repeat what the code says. Link to docs for depth.
- No emoji headings, no marketing words like "blazing" or "seamless".
- Relative links, so they work on GitHub and in a clone.
