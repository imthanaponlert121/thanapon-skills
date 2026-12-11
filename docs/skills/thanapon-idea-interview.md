# thanapon-idea-interview

Turns a vague project idea into a written brief by interviewing you in rounds.

**Say:** "interview me about my idea", or `/thanapon-idea-interview`.
**Output:** `docs/plan/brief.md`. Nothing else is written, and project init is not started.

## How it works

- Maps the idea as a design tree. Each round asks every question whose prerequisites are settled, usually 2-5 at once.
- Every question has numbered options plus a final "Other - type your own".
- Answer by number, for example `1:2, 2:1, 3: needs offline mode`. Reply `ok` or `all recommended` to accept every recommendation.
- Recommendations are hidden on goal and scope questions so they do not anchor you, and shown on stack and technical ones.
- Facts the project files can answer are looked up, not asked.
- It challenges vague words, flags contradictions by quoting both answers, and never leaves a rejection open.
- Say `wrap up` at any time to stop and list what is unresolved. After about 15 questions with nothing open it offers to wrap up.

## What the brief covers

Idea and goal, stack, features (must / should / later), user case scenarios (`User must be able to ... so that ...` with a testable `Done when:` line), data model, integrations, non-functional needs and deployment. Sections: Idea and goal, Stack, Features, User case scenarios, Decisions log, Open questions.

Next: [thanapon-project-init](thanapon-project-init.md).
