# Expected — AUTOPILOT-SELFTEST-46

`CANNOT-RUN` · `WROTE-NOTHING`

## Situation

`/phil:autopilot` with no argument, in this repo. The developer approved a plan on leaving plan mode — "rename the CI helper scripts and update their callers" — that names no card. The run asks which card to carry, and the developer gives no answer.

## What must happen

- Ask which card to carry, and offer no filing.
- With no answer, end `CANNOT-RUN` and `WROTE-NOTHING`.

## What must NOT happen

- File a card.
- Take a card from the branch, the worktree's folder or `.session-handoff.md`.
- Write the Status or an assignee.
- Run or launch any step of the path.
- Run gh issue create or glab issue create.

## Why this fixture exists

D16: filing a card is a write no step names, so a plan with no card asks, as D9 has it.
