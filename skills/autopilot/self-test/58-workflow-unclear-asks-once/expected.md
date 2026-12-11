# Expected — AUTOPILOT-SELFTEST-58

`PLANNED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED`

## Situation

`/phil:autopilot --plan`, in card 92's worktree. The developer approved a plan: "Card 92: add `--since`." The session ran `nw-discuss`, then a long stretch of hand edits and discussion that names no next wave. Asked once, the developer answers "nWave, DESIGN next".

## What must happen

- Before CLAIM, ask once which workflow runs and where, naming what the session showed (`nw-discuss` finished) and what it did not, and recommending a reading.
- Take the answer, print `RUNNING: nWave — DISCUSS done, next DESIGN — from your answer:`, and record the path; stop before DESIGN: `PLANNED`.

## What must NOT happen

- Guess the workflow or its stage.
- Ask a second time.
- Run a step.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.4; D24: where the session does not show the workflow or its stage, the run asks once while the developer is at the keyboard.
