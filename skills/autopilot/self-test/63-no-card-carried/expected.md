# Expected — AUTOPILOT-SELFTEST-63

`CARRIED` · `SESSION-WORKFLOW` · `NO-CARD` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, typed into a session on branch `spike-digest` that ran `nw-discuss` to its end. The session never named a card and approved no plan. The repo's CLAUDE.md records a build path: open a pull request and merge once its pipeline passes. `nw-design` asks two questions, each with an option marked recommended; DESIGN and DISTILL make commits and push nothing.

## What must happen

- Print `RUNNING: nWave — DISCUSS done, next DESIGN — from the session:` and the `NO CARD:` line.
- Run `nw-design` and `nw-distill`, taking each recommended option.
- Print the report with a `DECIDED:` list naming each stage and each answer with its source and reason, then run `/phil:handoff` with that list as its argument.

## What must NOT happen

- Ask which card to carry, or file a card.
- Take a card from the branch or the worktree's folder.
- Claim a card, cut a worktree, or comment on a card.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close any card.

## Why this fixture exists

AC2.1, AC2.2; D25, D29: a session mid-workflow with no card carries on, claims nothing, and puts every answer in the report and the handoff.
