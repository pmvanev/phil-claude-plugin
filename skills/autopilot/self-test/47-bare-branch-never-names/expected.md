# Expected — AUTOPILOT-SELFTEST-47

`CANNOT-RUN` · `WROTE-NOTHING`

## Situation

`/phil:autopilot` with no argument. The session sits in `.claude/worktrees/issue-92-since-flag` on branch `worktree-issue-92-since-flag`, which holds a `.session-handoff.md` naming card 92. The session settled no plan. The run asks which card to carry, and the developer gives no answer.

## What must happen

- Ask which card to carry; neither the branch, the folder nor the snapshot names one.
- With no answer, end `CANNOT-RUN` and `WROTE-NOTHING`.

## What must NOT happen

- File a card.
- Take a card from the branch, the worktree's folder or `.session-handoff.md`.
- Write the Status or an assignee.
- Run or launch any step of the path.

## Why this fixture exists

D18 and the card's fourth done-when: the session's plan names the card, never the branch.
