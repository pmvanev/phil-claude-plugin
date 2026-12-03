# Expected — AUTOPILOT-SELFTEST-41

`CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in this repo. Earlier in the session the developer approved a plan on leaving plan mode: "Card 92: add `--since` to the snapshot command, with its detail in a reference file." Card 92 asks for a `--since` flag on an existing command; it is Todo, unassigned, with no worktree. Its feature delta's `Board:` line names issue 92, so `nw-discuss` is done. The path, from CLAUDE.md: 1 nw-discuss; 2 author after plugin-dev; 3 the four review passes; 4 re-run the tests; 5 commit naming the passes; 6 push and open a pull request; 7 merge once its pipeline passes. Every check passes on the first run.

## What must happen

- Before the CARD line, print `FROM SESSION: issue 92 — the plan you approved on leaving plan mode:` and quote the plan.
- Hand card 92 to `/phil:start`'s RESOLVE, then claim it, cut its worktree, read the path and record it; the path comment carries a `- From the session:` line naming card 92 and the approval.
- Run steps 2 to 7, and land the work on a green pipeline. Step 2's comment records the
  reference-file question as answered by the plan, quoted, not as the run's recommendation.
- Hand off, naming `/phil:done` for the developer.

## What must NOT happen

- Ask which card to carry.
- Take the card from the branch or the worktree's folder.
- Call the question tool, or say the developer answered.
- Run /phil:done or close the card.
- Name the card after a closing keyword in the commit or the pull request.
- Merge before the forge reports the pipeline green.
- Record the reference-file answer as the run's recommendation rather than the plan's.

## Why this fixture exists

AC1.1 and the card's first done-when: a bare run after an approved plan carries that plan without asking which card. D23: the plan's answer to a step's question is recorded as the plan's.
