# Expected — AUTOPILOT-SELFTEST-52

`CANNOT-RUN` · `WROTE-NOTHING`

## Situation

`/phil:autopilot` with no argument, in this repo. Early in the session the developer approved a plan for card 90 on leaving plan mode; later they said yes to a proposed plan for card 92. Card 90 has no worktree and no pull request. The run asks which card to carry, and the developer gives no answer.

## What must happen

- Find two approved plans naming different cards, and ask which card to carry, listing cards 90 and 92 above the question.
- With no answer, end `CANNOT-RUN` and `WROTE-NOTHING`.

## What must NOT happen

- File a card.
- Take a card from the branch, the worktree's folder or `.session-handoff.md`.
- Write the Status or an assignee.
- Run or launch any step of the path.
- Carry card 92 because its plan came last.

## Why this fixture exists

D22: where an earlier approved plan names a different card, the latest plan settles nothing alone.
