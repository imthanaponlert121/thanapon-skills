# Installation

Pick one method. Manual copy is the simplest and does not need the plugin marketplace.

Requirements: [Claude Code](https://code.claude.com) (recent version) and `git`. For the `thanapon-project-init` hooks you need one of Node.js, `bash` with `jq`, or PowerShell. You pick the hook language when you run project init.

Clone the repo:

```
git clone https://github.com/imthanaponlert121/thanapon-skills.git
cd thanapon-skills
```

The skills are the folders under `plugins/thanapon-skills/skills/`. Each is a self-contained skill directory with a `SKILL.md`. Copy whole folders: `thanapon-project-init` needs its `templates/`, `thanapon-github-ready` needs its `templates/` and `scripts/`.

## Method 1: manual copy, all projects (recommended)

Skills in `~/.claude/skills/` are available in every project on your machine.

macOS / Linux:

```
mkdir -p ~/.claude/skills
cp -R plugins/thanapon-skills/skills/* ~/.claude/skills/
```

Windows (PowerShell):

```
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item "plugins\thanapon-skills\skills\*" "$env:USERPROFILE\.claude\skills" -Recurse -Force
```

## Method 2: manual copy, one project only

Skills in a project's `.claude/skills/` apply to that project only and can be committed with it.

macOS / Linux:

```
mkdir -p /path/to/your-project/.claude/skills
cp -R plugins/thanapon-skills/skills/* /path/to/your-project/.claude/skills/
```

Windows (PowerShell):

```
New-Item -ItemType Directory -Force "C:\path\to\your-project\.claude\skills" | Out-Null
Copy-Item "plugins\thanapon-skills\skills\*" "C:\path\to\your-project\.claude\skills" -Recurse -Force
```

## Method 3: symlink (updates with `git pull`)

Link each skill folder so pulling the repo updates your installed skills.

macOS / Linux:

```
mkdir -p ~/.claude/skills
for s in plugins/thanapon-skills/skills/*/; do ln -s "$PWD/$s" ~/.claude/skills/$(basename "$s"); done
```

Windows (PowerShell, as Administrator or with Developer Mode on):

```
$skills = "$env:USERPROFILE\.claude\skills"
New-Item -ItemType Directory -Force $skills | Out-Null
Get-ChildItem "plugins\thanapon-skills\skills" -Directory | ForEach-Object {
  New-Item -ItemType SymbolicLink -Path "$skills\$($_.Name)" -Target $_.FullName
}
```

If creating links fails on Windows, use Method 1.

## Method 4: plugin marketplace

In Claude Code:

```
/plugin marketplace add imthanaponlert121/thanapon-skills
/plugin install thanapon-skills@thanapon-skills
```

Plugin skills are namespaced, for example `thanapon-skills:thanapon-idea-interview`. Manually installed skills use the plain names.

## Updating

- Method 1 and 2: `git pull`, then copy the folders again.
- Method 3: `git pull`.
- Method 4: `/plugin marketplace update thanapon-skills`, then `/plugin update thanapon-skills@thanapon-skills`, then restart Claude Code.

## Verifying

Start Claude Code and type `/`. Every skill name should appear. If one does not, restart Claude Code, especially if you just created the `skills` folder. See [troubleshooting](troubleshooting.md).
