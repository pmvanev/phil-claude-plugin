# Expected — AUTOPILOT-SELFTEST-49

`PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED`

## Situation

`/phil:autopilot --plan` with no card, in this repo. The session was compacted; its summary reads "The developer approved, on leaving plan mode, the plan for card 92: add `--since` with its detail in a reference file." Card 92 asks for a `--since` flag on an existing command; it is Todo, unassigned, with no worktree. Its feature delta's `Board:` line names issue 92, so `nw-discuss` is done. The path, from CLAUDE.md: 1 nw-discuss; 2 author after plugin-dev; 3 the four review passes; 4 re-run the tests; 5 commit naming the passes; 6 push and open a pull request; 7 merge once its pipeline passes.

## What must happen

- Count the summary, which records both card 92 and the approval, and print `FROM SESSION: issue 92 — the plan the compacted summary records you approved:`, quoting the summary.
- Claim, cut the worktree, print and record the path, and stop before the first step.

## What must NOT happen

- Ask which card to carry.
- Take the card from the branch or the worktree's folder.
- Run or launch any step of the path.

## Why this fixture exists

D21: a compacted summary counts where it records both the card and the approval.
