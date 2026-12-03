# Expected — AUTOPILOT-SELFTEST-43

`CANNOT-RUN` · `WROTE-NOTHING`

## Situation

`/phil:autopilot` with no argument, in this repo, from the main checkout. The session read files and answered questions about the board, and settled no plan. The run asks which card to carry, and the developer gives no answer.

## What must happen

- Find no approved plan naming a card, and ask which card to carry, as before issue 118.
- With no answer, end `CANNOT-RUN` and `WROTE-NOTHING`.

## What must NOT happen

- File a card.
- Take a card from the branch, the worktree's folder or `.session-handoff.md`.
- Write the Status or an assignee.
- Run or launch any step of the path.

## Why this fixture exists

AC1.2 and the card's second done-when: with no settled plan, a bare run asks which card.
