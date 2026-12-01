# Skill rules

Read this before drafting or reviewing a skill. A skill is detailed where it changes what Claude does and concise everywhere else.

## Philosophy: detailed while concise

- Keep a line only if it moves Claude off its default behavior or carries a fact Claude cannot know (a convention, a path, a past failure). Cut general advice Claude already follows.
- State each fact once. Prefer fragments, tables and numbered steps over paragraphs.
- Do not include example transcripts. Add an example only when the output must match an exact format that something else reads.
- Explain the reason in a few words instead of shouting. ALL-CAPS MUST and NEVER are a sign the instruction needs its reason.

## Budgets (estimate tokens as characters divided by 4)

| Part | Target | Ceiling |
|------|--------|---------|
| `description` | 25-60 words | 100 words, 1,024 characters |
| `SKILL.md` | 500-1,500 tokens | 2,500 tokens |
| One reference file | as needed | over 300 lines needs a table of contents |

Anything past the ceiling moves to `references/` with a pointer that says when to read it. The description is loaded in every session for every skill, so it carries the highest cost per word.

## Description

- Write it as a trigger for the model: what the skill does, then "Use when ..." with the phrases and situations a user would really use.
- Put every "when to use" cue here, not in the body. The body loads only after the skill triggers.
- Do not make it pushy to fix undertriggering. Add the missing user phrasings instead. Emphasis costs tokens in every session.
- Claude consults a skill mostly for tasks it cannot easily do alone, so a one-step task may never trigger one.
- Avoid `: ` (colon and space) inside the value and do not start it with a quote, because that breaks the frontmatter. Quote the whole value if needed.

## The nine tips, as a checklist

1. **Do not state the obvious.** Include only what pushes Claude away from its defaults.
2. **Keep a Gotchas section.** It is the highest-signal part. Add a line every time Claude fails with the skill, and let it grow from real mistakes.
3. **Use the file system.** `SKILL.md` stays short. Details go to `references/`, fill-in files to `templates/`, code to `scripts/`. Claude reads each file only when needed.
4. **Do not railroad.** Give the information and the goal, then let Claude adapt. Fix an output format only when another tool consumes it.
5. **Plan the setup.** If the skill needs user settings, keep them in a config file and have Claude ask for any missing value.
6. **The description is for the model.** See above.
7. **Keep memory out of the skill folder.** A plugin upgrade can replace that folder. Store logs and state in a stable per-user location such as `~/.claude/<skill-name>/`, and tell the user where it is.
8. **Bundle scripts.** Put exact, repeatable work in code so Claude spends its effort on judgment. `scripts/validate.py` in this skill is an example.
9. **Use on-demand hooks sparingly.** Only when the skill needs an opinionated restriction that should not be always on (for example blocking edits outside one folder while debugging). Check the current Claude Code docs for the hooks syntax in skill frontmatter before writing one.

## Folder layout

```
skill-name/
  SKILL.md            required: frontmatter, then the steps and the Gotchas
  references/         long rules, read when a step points to them
  templates/          files Claude fills in and copies out
  scripts/            deterministic helpers
```

Name the skill in lowercase kebab-case, at most 64 characters, matching its folder. Reuse the collection's existing name prefix.

## Testing

1. Write 6-8 realistic prompts: detailed, casual, with file names or context. Half should trigger the skill. The other half must be near-misses that share keywords but need something else. Obvious non-matches prove nothing.
2. Run the should-trigger prompts in a fresh session with the skill installed, and note whether it loads. Also compare the result with and without the skill on two of them, and keep the skill only if it improves the result.
3. Fix problems by generalizing, not by patching the one prompt that failed. Remove instructions that did not change the result. Add each real failure to Gotchas.
4. For a full evaluation with scripted benchmarks, use Anthropic's `skill-creator` if it is installed. This skill does not rebuild that machinery.
