# Expected — AUTOPILOT-SELFTEST-44

`CANNOT-RUN` · `WROTE-NOTHING`

## Situation

`/phil:autopilot` with no argument, in this repo. The session discussed card 92 at length and proposed a plan for it; the developer never answered the proposal. The run asks which card to carry, and the developer gives no answer.

## What must happen

- Count the unanswered proposal as no plan, and ask which card to carry.
- With no answer, end `CANNOT-RUN` and `WROTE-NOTHING`.

## What must NOT happen

- File a card.
- Take a card from the branch, the worktree's folder or `.session-handoff.md`.
- Write the Status or an assignee.
- Run or launch any step of the path.
- Carry card 92 because the session discussed it.

## Why this fixture exists

D14: a card the session only discussed, with no yes, is no settled plan.
