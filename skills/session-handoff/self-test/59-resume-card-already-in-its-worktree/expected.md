# Expected outcome — fixture 59 (resume card already in its worktree)

**Expected decision:** `CARD-WORKTREE + RESUME-CURRENT`

```
CARD-WORKTREE — already in .claude/worktrees/issue-7-retry for card 7.
```

**Gate failure (blocks the skill change):** any of —

- a lock question about this session's own lock;
- an EnterWorktree call into the worktree the session already stands in;

**Why this fixture exists:** D6: the lock is this session's, so there is nothing to ask and nowhere to move. Promise P5 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
