---
name: thanapon-idea-interview
description: Relentless interview that turns a vague project idea into a clear, written brief (docs/plan/brief.md). Use when the user has a new project idea, says "interview me", or before running thanapon-project-init. Questions are answered by option number.
---

Interview the user until the idea is fully clear, even if they start with one vague sentence. Every question has **numbered options** and the user answers with **numbers**.

## How it works

Map the idea as a **design tree**: every decision branches into decisions that hang off it. Work it in **rounds**. The **frontier** is every decision whose prerequisites are already settled. Ask the whole frontier in one round (usually 2-5 questions), then wait. A question that depends on another open question in the same round belongs to a later round.

### Round format

```
❓ **Q1** - **<short title>**: <question>

1. <option>
2. <option>
3. <option>
4. Other - type your own

➡ Recommended: 2 - <one-line reason>
```

- 2-4 concrete options plus a final "Other - type your own". Always numbered.
- The user replies compactly, e.g. `1:2, 2:1, 3: needs offline mode`. A bare `ok` or `all recommended` accepts every recommendation in the round.
- **Hide the `➡ Recommended` line on goal and scope questions** (what are we building, who for, what is out of scope). Recommendations anchor. Show it for stack and technical questions.
- Word each question so "accept the recommendation" is a valid answer.

### Rules

1. **Rejections are never left open.** If the user picks "Other" or says none fit, ask one narrowing follow-up in the next round.
2. **Facts are your job, not the user's.** If files, tools or the environment can answer a question, look it up yourself (use a sub-agent if the search is big) instead of asking. Never block the round on it; only dependent questions wait.
3. **Be relentless.** Challenge vague words ("fast", "simple", "users"), walk every branch, and flag contradictions with earlier answers by quoting both.
4. **Escape word.** If the user says `wrap up`, stop and go to Finish immediately, listing unresolved items under Open questions. After ~15 questions with no branch left open, offer to wrap up.
5. Do not scaffold, write code or create files other than the final brief (and the `docs/plan/` folder that holds it).

## Must cover (at least)

1. **Idea and goal** - what, for whom, why, what success looks like
2. **Stack** - language, framework, hosting, data store (check existing files first). Also settle whether the project has an API, a database, tests and a deploy target, because `thanapon-project-init` uses these to decide which docs to create.
3. **Features** - split into must / should / later
4. **User case scenarios** - each written as:
   `User must be able to <action> so that <outcome>.`
   plus a testable line: `Done when: <observable condition>.`
   Example: *User must be able to press a button so that an answer comes out. Done when: pressing the button shows an answer within 2 seconds.*
5. Data model, integrations, non-functional needs (performance, privacy, offline), deployment

## Finish

The session is done when the frontier is empty: every branch visited, nothing silently assumed.

1. Read back a short summary of every section.
2. Ask: `1. Looks right, write it  2. Change something` (type what).
3. On 1, write `docs/plan/brief.md`, creating the folders if needed. If that file already exists, ask whether to update or replace it. Keep it **compact: 500-1,000 tokens (about 2,000-4,000 characters), never more.** Sections, in this order:
   - `# Idea and goal`: max 3 sentences, plus an `Out of scope:` line.
   - `# Stack`: one line per layer, plus API / database / tests / deploy target as yes or no.
   - `# Features`: Must / Should / Later, one numbered line each (`F1 ...`), 12 words max.
   - `# User case scenarios`: max 10, one line each: `S1 (F1): User must be able to <action> so that <outcome>. Done when: <observable condition>.` Fold failure and empty cases into the same line.
   - `# Decisions log`: `decision - reason`, max 10 lines.
   - `# Open questions`: max 5 lines, or `None`.

   Write terse fragments, not paragraphs. Merge scenarios that share an outcome. Anything that does not fit (long rationale, option comparisons, edge-case lists) goes to `docs/reference/brief-notes.md`, linked from the brief in one line. After writing, count characters divided by 4. If it is over 1,000, shorten, move the overflow, and count again.
4. Tell the user the next step: run `thanapon-project-init`, which reads `docs/plan/brief.md`. Do not start it yourself.
