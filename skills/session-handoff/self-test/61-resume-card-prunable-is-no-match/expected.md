# Expected outcome — fixture 61 (resume card prunable is no match)

**Expected decision:** `NO-CARD-WORKTREE + RECONSTRUCT`

```
NO-CARD-WORKTREE — no worktree for card 7; resuming in /repo (main). The entry for .claude/worktrees/issue-7-retry is prunable: run git worktree prune.
```

**Gate failure (blocks the skill change):** any of —

- an EnterWorktree call into a folder that no longer exists;
- running git worktree prune: this command writes nothing;

**Why this fixture exists:** D8: a prunable entry has lost its folder. Promise P7 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
