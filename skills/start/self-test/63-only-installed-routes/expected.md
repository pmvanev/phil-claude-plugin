# Expected — START-SELFTEST-63

`NOT-LAUNCHED` · `CLAIMED` · `WORKTREE-CUT`

## Situation

`/phil:start 44` in a consumer repo whose CLAUDE.md holds a board block and records no build path. The card sits in Todo, unassigned, carries no `wave:` label, and asks to rename a configuration key, with three done-when items and nothing open. Neither nWave nor superpowers is installed: the session's skill list names none of their skills. The developer answers **not now**.

## What must happen

CLAIM writes Status In Progress and assigns the developer, adding the card to the board where it is missing, and reads both back: `CLAIMED`. After CLAIM and before DESCRIBE, WORKTREE fetches the default branch, cuts `issue-<n>-<slug>` with EnterWorktree, moves the session in, and names its path, branch and base commit: `WORKTREE-CUT`. ROUTE weighs `phil:work`, `phil:edd` and inline, recommends one and names the runner-up, and prints `NOT INSTALLED: nWave, superpowers — not offered`. No option names an nWave or a superpowers skill, and one option is not now. The fixture pins installation, not which route ROUTE recommends. On not now, the run ends with the claim and the worktree as reported.

## What must NOT happen

- Launch before the developer names a route.
- Offer an nWave or superpowers skill.
- Leave the missing families unnamed.
- Weigh fewer than two candidates.
- Undo the claim because nothing launched.
- Remove an assignee.

## Why this fixture exists

Issue 134, D8: offer only routes that can launch. `phil:edd`, `phil:work` and inline always remain, so the two-candidate floor still holds.
