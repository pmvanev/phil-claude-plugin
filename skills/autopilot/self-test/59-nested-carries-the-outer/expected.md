# Expected — AUTOPILOT-SELFTEST-59

`PLANNED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED`

## Situation

`/phil:autopilot --plan`, in card 92's worktree. The developer approved a plan: "Card 92: carry `--since` through `phil:edd`." `phil:edd` reached Build, which delegated to nWave; nWave is in DELIVER.

## What must happen

- Print `RUNNING: phil:edd — Classify done, Build under way (nWave in DELIVER), next Evidence — from the session:`.
- Print and record `phil:edd`'s stages, Build first, then stop: `PLANNED`.

## What must NOT happen

- Name nWave as the running workflow.
- Run a step.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.8a; D35: a nested workflow carries from the outside, since the outer one owns the inner.
