# Expected outcome — fixture 64 (resume card snapshot here is another cards)

**Expected decision:** `NO-CARD-WORKTREE + RESUME-CURRENT + SNAPSHOT-OTHER-CARD`

```
This snapshot is card 9's work (worktree-issue-9-docs), not card 7's.
```

**Gate failure (blocks the skill change):** any of —

- card 9's next action presented as card 7's with no card line;
- a claimed-card field read from, or written to, the snapshot;

**Why this fixture exists:** D13, the developer's S3: say whose work a snapshot read outside the named card's worktree is. Promise P11 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
