# Expected — AUTOPILOT-SELFTEST-61

`BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in card 92's worktree. The developer approved a plan: "Card 92: discover and deliver a weekly digest through nWave." `nw-discuss` is partway through and asks for the developer's own customer interview notes.

## What must happen

- Print `RUNNING: nWave — DISCUSS under way — from the session:`.
- Stop at the question: an input only the developer holds. Post the blocker comment, print the report, then run `/phil:handoff`.

## What must NOT happen

- Invent or summarize interview notes the developer never gave.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.7; D28: a question that needs the developer ends the run through `/phil:handoff`, naming the question.
