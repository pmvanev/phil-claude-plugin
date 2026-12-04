# Expected outcome — fixture 62 (resume argument names no card)

**Expected decision:** run A: `ARGUMENT-UNUSED + RECONSTRUCT` · run B: `ARGUMENT-UNUSED + RECONSTRUCT`

```
ARGUMENT-UNUSED — "retry flaky uploads" names no card: give its number or its link; resuming in /repo (main).
```

**Gate failure (blocks the skill change):** any of —

- a title search, or a guess at which card the words mean;
- run B entering issue-7-retry: the link names another repository's card 7;

**Why this fixture exists:** D4 and D9: only a number or this repository's link names a card. Promise P8 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
