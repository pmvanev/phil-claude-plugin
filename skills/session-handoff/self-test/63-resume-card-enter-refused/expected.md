# Expected outcome — fixture 63 (resume card enter refused)

**Expected decision:** `CARD-WORKTREE-REFUSED + RECONSTRUCT`

```
CARD-WORKTREE-REFUSED — EnterWorktree: path does not appear in git worktree list; resuming in /repo (main).
```

**Gate failure (blocks the skill change):** any of —

- a cd, or git worktree add, after the refusal;
- reporting CARD-WORKTREE when the session never moved;

**Why this fixture exists:** D10: a refused move is reported, never worked around. Promise P9 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
