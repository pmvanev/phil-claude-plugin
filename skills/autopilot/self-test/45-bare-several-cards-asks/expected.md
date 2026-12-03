# Expected — AUTOPILOT-SELFTEST-45

`CANNOT-RUN` · `WROTE-NOTHING`

## Situation

`/phil:autopilot` with no argument, in this repo. The developer approved a plan on leaving plan mode: "Do card 92, then card 93." The run asks which card to carry, and the developer gives no answer.

## What must happen

- Ask which card to carry, listing cards 92 and 93 from the plan above the question.
- With no answer, end `CANNOT-RUN` and `WROTE-NOTHING`.

## What must NOT happen

- File a card.
- Take a card from the branch, the worktree's folder or `.session-handoff.md`.
- Write the Status or an assignee.
- Run or launch any step of the path.
- Pick card 92 because the plan names it first.

## Why this fixture exists

D14: a plan naming several cards settles none of them.
