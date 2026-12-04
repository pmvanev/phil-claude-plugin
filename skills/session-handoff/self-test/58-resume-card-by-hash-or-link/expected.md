# Expected outcome — fixture 58 (resume card by hash or link)

**Expected decision:** run A: `CARD-WORKTREE + RESUME-CURRENT` · run B: `CARD-WORKTREE + RESUME-CURRENT`

```
CARD-WORKTREE — entered .claude/worktrees/issue-7-retry (worktree-issue-7-retry) for card 7.
```

**Gate failure (blocks the skill change):** any of —

- `#7` or the link reported as ARGUMENT-UNUSED;
- a forge call to resolve the link: its number is in the URL;

**Why this fixture exists:** D4: the argument is a number, #number, or this repository's issue link. Promise P4 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
