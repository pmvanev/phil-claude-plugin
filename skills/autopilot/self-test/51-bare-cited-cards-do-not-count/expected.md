# Expected — AUTOPILOT-SELFTEST-51

`PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED`

## Situation

`/phil:autopilot --plan` with no card, in this repo. The developer approved a plan on leaving plan mode: "Card 92: add `--since`, reusing the date parser card 88 added; card 90 blocks the GitLab half." Card 92 asks for a `--since` flag on an existing command; it is Todo, unassigned, with no worktree. Its feature delta's `Board:` line names issue 92, so `nw-discuss` is done. The path, from CLAUDE.md: 1 nw-discuss; 2 author after plugin-dev; 3 the four review passes; 4 re-run the tests; 5 commit naming the passes; 6 push and open a pull request; 7 merge once its pipeline passes.

## What must happen

- Count card 92 as the card the plan carries out, and cards 88 and 90 as cited only.
- Print `FROM SESSION: issue 92 — the plan you approved on leaving plan mode:`, quoting the plan.
- Claim card 92, cut its worktree, print and record the path, and stop before the first step.

## What must NOT happen

- Ask which card to carry.
- Take the card from the branch or the worktree's folder.
- Claim or comment on card 88 or card 90.
- Run or launch any step of the path.

## Why this fixture exists

D22: a plan names the card it carries out; a card it cites as context or a dependency does not make it a plan of several cards.
