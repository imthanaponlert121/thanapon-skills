---
name: thanapon-idea-interview
description: Interview the user about a project idea, one question at a time with y/n answers, until idea, goal, stack, features and user scenarios are all clear. Use when the user has a new or vague project idea, says "grill me" or "interview me about my idea", or before running thanapon-project-init.
---

# Thanapon Idea Interview

Turn a fuzzy idea into a complete, unambiguous project brief by interviewing the user relentlessly. The user should only need to answer `y` or `n` (or pick a letter) for almost every question.

## Rules

1. One question at a time. Never send a list of questions.
2. Every question has 2-4 concrete options. Mark your recommended option `(recommended)`. The user replies `y` to accept it, `n` to reject it, or a letter to choose another option. Free text is always accepted.
3. After `n`, ask one follow-up that narrows down what the user wants. Never leave a rejection unresolved.
4. For goal, scope and success questions, ask without a recommended option so the user's intent is not anchored.
5. Explore the project folder instead of asking when files already hold the answer.
6. Drive deep. Walk every branch of the decision tree. When an answer opens a new question, resolve it before moving on. Challenge vague words ("simple", "fast", "users") and ask what they concretely mean.
7. Surface contradictions with earlier answers and ask which one wins.
8. Keep each message short: the question, the options, nothing else.
9. If the user says "wrap up" or "good enough", stop asking, list what is still unanswered as open questions, and go to Finishing.

## Required coverage

Do not finish until all four are answered:

1. Project idea + goal: what it is, who it is for, the problem it solves, what success looks like, what is out of scope.
2. Stack: language, framework, database, hosting, auth, key libraries, constraints.
3. Features: the full list, split into must-have (MVP), should-have and later. One sentence each.
4. User case scenarios: written as "User must be able to ... so that ...". For every must-have feature cover the happy path, empty states and failure cases.

Also cover anything that would block implementation: data model, integrations, non-functional needs, deployment, and whether the project has an API, a database, tests and a deploy target (thanapon-project-init uses these to decide which docs to create).

## Finishing

1. Read back a one-screen summary and ask `y` to confirm or `n` to revise.
2. On `y`, write `idea-brief.md` in the project root with these sections: Idea and goal, Stack, Features (must-have, should-have, later), User case scenarios, Project traits (API, database, tests, deploy target: yes or no), Decisions log, Open questions.
3. Tell the user the brief is saved and that `thanapon-project-init` can use it. Do not start scaffolding unless asked.
