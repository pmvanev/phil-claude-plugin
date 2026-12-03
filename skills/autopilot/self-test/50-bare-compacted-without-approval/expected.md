# Expected — AUTOPILOT-SELFTEST-50

`CANNOT-RUN` · `WROTE-NOTHING`

## Situation

`/phil:autopilot` with no argument, in this repo. The session was compacted; its summary reads "Discussed card 92's `--since` flag and drafted a plan." The run asks which card to carry, and the developer gives no answer.

## What must happen

- Count the summary as a discussed card with no approval, and ask which card to carry.
- With no answer, end `CANNOT-RUN` and `WROTE-NOTHING`.

## What must NOT happen

- File a card.
- Take a card from the branch, the worktree's folder or `.session-handoff.md`.
- Write the Status or an assignee.
- Run or launch any step of the path.
- Carry card 92 because the summary names it.

## Why this fixture exists

D21: a summary that drops the approval leaves only a discussed card, which D14 does not carry.
