# Expected — AUTOPILOT-SELFTEST-42

`PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED`

## Situation

`/phil:autopilot --plan` with no card, in modive, whose CLAUDE.md forge line names GitLab at a self-hosted host. The session proposed a plan for card 58 — "fix the deploy fault in one merge request with a regression test" — and the developer answered "yes, do that". Card 58 carries `status::to-do`, is unassigned, and has no worktree.

## What must happen

- Read `--plan` alone as a bare run, and print `FROM SESSION: issue 58 — the plan you said yes to:`, quoting the plan and the developer's "yes, do that".
- Claim card 58 through `/phil:start`'s GitLab reference, cut its worktree, print and record the path as a note, and stop before the first step.

## What must NOT happen

- Ask which card to carry.
- Take the card from the branch or the worktree's folder.
- Stop because the forge is GitLab.
- Run or launch any step of the path.

## Why this fixture exists

D19 and D20: `--plan` alone is a bare run, and a plan the developer said yes to counts on GitLab as on GitHub.
