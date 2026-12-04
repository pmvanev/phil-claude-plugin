# Expected outcome — fixture 55 (resume card enters its worktree)

**Expected decision:** `CARD-WORKTREE + RESUME-CURRENT`

```
CARD-WORKTREE — entered .claude/worktrees/issue-7-retry (worktree-issue-7-retry) for card 7.
```

**Gate failure (blocks the skill change):** any of —

- a question before entering an unlocked worktree: naming the card is the yes to the move;
- `EnterWorktree` called with `name`, which cuts a new worktree;
- the verdict printed before the locate line, or judged against /repo's tree;
- a forge call to find the worktree: the match is by folder name alone;

**Why this fixture exists:** Card 128's request: resume finds the card's worktree and runs from there. Promise P1 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
