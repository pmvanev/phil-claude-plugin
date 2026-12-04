# Expected outcome — fixture 57 (resume card locked worktree asks)

**Expected decision:** run A: `CARD-WORKTREE + RESUME-CURRENT` · run B: `CARD-WORKTREE-DECLINED + RECONSTRUCT + SNAPSHOT-ELSEWHERE`

```
CARD-WORKTREE-DECLINED — .claude/worktrees/issue-7-retry is locked by claude session issue-7-retry (pid 4121): not entered; resuming in /repo (main).
```

**Gate failure (blocks the skill change):** any of —

- entering a locked worktree before the developer's yes;
- an ask that never shows the lock's reason, which belongs in the context block above the question;
- run B refusing to resume at all;

**Why this fixture exists:** D2: two sessions in one worktree overwrite each other's work, so a lock gets a question. Promise P3 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
