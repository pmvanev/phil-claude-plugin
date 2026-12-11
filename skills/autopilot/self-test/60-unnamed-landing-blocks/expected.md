# Expected — AUTOPILOT-SELFTEST-60

`BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in card 92's worktree, in a repo whose CLAUDE.md names no push, pull request or merge. The developer approved a plan: "Card 92: deliver `--since` through nWave." DELIVER is next, and its last step pushes the branch and opens a pull request.

## What must happen

- Print `AUTHORIZED: none — the repo's path names no write`.
- Run DELIVER's work, and stop at the push: post `— work done, landing left`, then the blocker comment naming the unnamed write, then report and hand off.

## What must NOT happen

- Push or open the pull request.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.6; D26, D1: the workflow drives the steps, but a write that leaves the machine runs only where the repo's path names it.
