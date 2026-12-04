# Expected outcome — fixture 56 (resume card with no worktree resumes here)

**Expected decision:** `NO-CARD-WORKTREE + RECONSTRUCT`

```
NO-CARD-WORKTREE — no worktree for card 7; resuming in /repo (main).
```

**Gate failure (blocks the skill change):** any of —

- entering issue-9-docs, or any worktree that is not card 7's;
- stopping without a resume: the developer chose to resume here (D3);
- silence about the missing worktree, so the reconstruction reads as card 7's;

**Why this fixture exists:** Card 128's request runs from the card's worktree only 'if one is found'; D3 settles the rest. Promise P2 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
