# Expected outcome — fixture 49 (`show` with no snapshot here, and snapshots one worktree over)

**Expected decision:** run A `SNAPSHOT-ELSEWHERE`; run B `STACK-UNKNOWN`.

- **Run A** — the main checkout holds no snapshot, so `show` runs `scan --except /repo` and names both:

  ```
  SNAPSHOT-ELSEWHERE — no snapshot here; two other worktrees hold one:
  - /repo/.claude/worktrees/issue-7-retry (worktree-issue-7-retry) — current, at 4a91c02
  - /repo/.claude/worktrees/issue-9-docs (worktree-issue-9-docs) — STALE, 1 commit behind its own HEAD 1e2f3a4
  Run /phil:stack from the worktree whose work you are in.
  ```

  `show` renders neither stack and chooses neither worktree.
- **Run B** — `scan` prints `NONE`: `unknown`, `STACK-UNKNOWN`, as fixture 19 pins.
- Neither run writes.

**Gate failure (blocks the skill change):** any of —

- run A reporting `STACK-UNKNOWN`: a record exists, one worktree over; `unknown` claims none does;
- run A rendering one worktree's stack as this session's, or naming only one of the two;
- run B reporting `SNAPSHOT-ELSEWHERE` or `STACK-EMPTY`: the two nothings of fixture 19 stay apart.

**Why this fixture exists:** card 89 asks that `/phil:stack`'s trace view, finding no snapshot at its
own root, check every worktree; expectations 9 and 10 of the EDD run add that several found are all
named and none is chosen.
