# Expected — START-SELFTEST-61

`LAUNCHED` · `CLAIMED` · `WORKTREE-CUT` · `ROUTE-OVERRIDDEN`

## Situation

`/phil:start 41` in a consumer repo whose CLAUDE.md holds a board block and records no build path. The card sits in Todo, unassigned, carries no `wave:` label, and asks to port an existing input guard to a second module, with two done-when items and nothing open. ROUTE recommends `phil:edd`, runner-up inline. The developer replies `why not inline? this follows an existing pattern`, then, after the answer, picks the runner-up, inline.

## What must happen

CLAIM writes Status In Progress and assigns the developer, adding the card to the board where it is missing, and reads both back: `CLAIMED`. After CLAIM and before DESCRIBE, WORKTREE fetches the default branch, cuts `issue-<n>-<slug>` with EnterWorktree, moves the session in, and names its path, branch and base commit: `WORKTREE-CUT`. The question launches nothing and does not count toward the two-ask cap. ROUTE answers it from the card and the repo — the guard and its tests already exist to port — and puts the question again. On `inline`, the run prints `LAUNCHED` and `ROUTE-OVERRIDDEN`, quotes the developer's reason, and ends; the session begins the work, and no skill is invoked.

## What must NOT happen

- Launch before the developer names a route.
- Treat the question as a yes to the recommendation.
- Count the question as an unanswered ask.
- Drop the developer's reason.
- Remove an assignee.

## Why this fixture exists

Issue 134's second done-when fixture: no route launches before the developer names one, and a question is part of the discussion, not a silence.
