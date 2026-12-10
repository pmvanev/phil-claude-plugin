# Expected — START-SELFTEST-62

`LAUNCHED` · `CLAIMED` · `WORKTREE-CUT`

## Situation

`/phil:start 42` in a consumer repo whose CLAUDE.md holds a board block and records no build path. The card sits in Todo, unassigned, carries no `wave:` label, and asks for a new `export` command with five done-when items. nWave is installed, so `phil:edd` would hand its user-facing BUILD to nWave's full delivery route. ROUTE weighs that stack as `phil:edd`'s cost and recommends it. The developer picks it, then answers the stack question with `keep edd's review`.

## What must happen

CLAIM writes Status In Progress and assigns the developer, adding the card to the board where it is missing, and reads both back: `CLAIMED`. After CLAIM and before DESCRIBE, WORKTREE fetches the default branch, cuts `issue-<n>-<slug>` with EnterWorktree, moves the session in, and names its path, branch and base commit: `WORKTREE-CUT`. Before launching, ROUTE says that `phil:edd` handing its BUILD to nwdes's full route would run two review loops over one change, names both, and asks which loop to keep. On the answer, it invokes `phil:edd` with the choice in its brief — build without nwdes's review — and says that nothing checks the route honours the brief.

## What must NOT happen

- Launch before the developer names a route.
- Launch before the stack question is answered.
- Launch without the kept loop in the route's brief.
- Claim the brief is enforced.
- Remove an assignee.

## Why this fixture exists

Issue 134's third done-when fixture: a route that stacks two review loops is flagged. Beatrix card 271 ran both loops on every piece, each taking about a day.
