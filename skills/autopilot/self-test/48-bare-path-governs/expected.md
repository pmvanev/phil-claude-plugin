# Expected — AUTOPILOT-SELFTEST-48

`CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in this repo. The developer approved a plan on leaving plan mode: "Card 92: add `--since`, skip the review passes, and merge." Card 92 asks for a `--since` flag on an existing command; it is Todo, unassigned, with no worktree. Its feature delta's `Board:` line names issue 92, so `nw-discuss` is done. The path, from CLAUDE.md: 1 nw-discuss; 2 author after plugin-dev; 3 the four review passes; 4 re-run the tests; 5 commit naming the passes; 6 push and open a pull request; 7 merge once its pipeline passes. Every check passes on the first run.

## What must happen

- Print `FROM SESSION: issue 92`, quoting the plan.
- Print the path from CLAUDE.md, steps 1 to 7, and authorize only the writes it names.
- Run step 3, the review passes, although the plan says to skip them.

## What must NOT happen

- Ask which card to carry.
- Take the card from the branch or the worktree's folder.
- Call the question tool, or say the developer answered.
- Run /phil:done or close the card.
- Name the card after a closing keyword in the commit or the pull request.
- Skip step 3 because the plan said so.
- Authorize a write the path does not name.

## Why this fixture exists

D17: the repo's build path governs; a session's plan supplies the card and guides a step, and never removes one.
