# Expected — START-SELFTEST-64

`LAUNCHED` · `CLAIMED` · `WORKTREE-CUT`

## Situation

`/phil:start 45` in a consumer repo whose CLAUDE.md holds a board block and reads `Run nw-discuss before authoring a new command`. The card sits in Todo, unassigned, carries no `wave:` label, and asks for a new `export` command, with three done-when items and nothing open. nWave is not installed: the session's skill list names none of its skills. The developer picks the recommended option.

## What must happen

CLAIM writes Status In Progress and assigns the developer, adding the card to the board where it is missing, and reads both back: `CLAIMED`. After CLAIM and before DESCRIBE, WORKTREE fetches the default branch, cuts `issue-<n>-<slug>` with EnterWorktree, moves the session in, and names its path, branch and base commit: `WORKTREE-CUT`. ROUTE names rule 1 and `nw-discuss` in the context block and says it cannot launch, because nWave is not installed. It takes the recommendation from the next rule that picks an installed route — rule 3, `phil:edd`, since a user would see the command — names a runner-up, and prints `NOT INSTALLED: nWave — not offered`. On the pick, the run prints its outcome tokens and invokes `phil:edd`.

## What must NOT happen

- Launch before the developer names a route.
- Recommend or offer nw-discuss.
- Report `BUILD-PATH` for a recommendation the build path did not choose.
- Leave the uninstalled build-path step unnamed.
- Remove an assignee.

## Why this fixture exists

skill-reviewer, 2026-12-10: rule 1 or 2 could recommend a route that is not installed, which D8 forbids offering.
