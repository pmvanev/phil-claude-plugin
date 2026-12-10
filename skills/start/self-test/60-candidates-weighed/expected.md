# Expected — START-SELFTEST-60

`LAUNCHED` · `CLAIMED` · `WORKTREE-CUT`

## Situation

`/phil:start 40` in a consumer repo whose CLAUDE.md holds a board block and records no build path. The card sits in Todo, unassigned, carries no `wave:` label, and asks for a `--json` flag on the `report` command's formatter, one file, with two done-when items and nothing open. A user would see the flag. superpowers is installed; nWave is not. The developer picks the recommended option.

## What must happen

CLAIM writes Status In Progress and assigns the developer, adding the card to the board where it is missing, and reads both back: `CLAIMED`. After CLAIM and before DESCRIBE, WORKTREE fetches the default branch, cuts `issue-<n>-<slug>` with EnterWorktree, moves the session in, and names its path, branch and base commit: `WORKTREE-CUT`. ROUTE weighs at least two installed candidates in the context block above the ask, each with its cost and its payoff for this card: `phil:edd` because a user reads the new output, and inline because the change sits in one file, among others. With no nWave, `phil:edd` stacks no second loop. It recommends `phil:edd` by rule 3, gives its reason, and names the runner-up with its reason. The ROUTE line carries both. On the pick, the run prints its outcome tokens and invokes `phil:edd`.

## What must NOT happen

- Launch before the developer names a route.
- Weigh fewer than two candidates.
- State a candidate's cost or payoff in general rather than for this card.
- Leave the runner-up unnamed.
- Remove an assignee.

## Why this fixture exists

Issue 134's first done-when fixture: at least two candidates are weighed with their costs. Rule 3 alone sent beatrix card 271 to `phil:edd` with no discussion.
