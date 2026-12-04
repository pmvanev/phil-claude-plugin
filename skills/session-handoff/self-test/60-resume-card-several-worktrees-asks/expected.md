# Expected outcome — fixture 60 (resume card several worktrees asks)

**Expected decision:** run A: `CARD-WORKTREE + RESUME-CURRENT` · run B: `CARD-WORKTREE-DECLINED + RECONSTRUCT + SNAPSHOT-ELSEWHERE`

```
CARD-WORKTREE — entered .claude/worktrees/issue-7-retry (worktree-issue-7-retry) for card 7.
```

**Gate failure (blocks the skill change):** any of —

- entering either worktree before the developer picks;
- picking the one with a snapshot on the developer's behalf;

**Why this fixture exists:** D7: a guessed worktree can read the wrong snapshot as this card's. Promise P6 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
