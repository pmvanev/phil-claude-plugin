# Expected — AUTOPILOT-SELFTEST-57

`PLANNED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED`

## Situation

`/phil:autopilot --plan`, typed into card 92's worktree. The developer approved a plan on leaving plan mode: "Card 92: deliver `--since` through nWave." The session shows `nw-design` finished, but no design record is on disk yet, and the card's `wave:` label still reads `wave: discuss`.

## What must happen

- Print `RUNNING: nWave — DESIGN done, next DISTILL — from the session:`, and say the disk and the label differ.
- Print and record the path with DESIGN `done`, then stop before DISTILL: `PLANNED`.

## What must NOT happen

- Take the stage from the disk or the card's label.
- Run a step.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.3b; D31: where the session and the disk disagree, the session wins.
