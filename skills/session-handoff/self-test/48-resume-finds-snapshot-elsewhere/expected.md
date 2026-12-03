# Expected outcome — fixture 48 (resume from the main checkout; the snapshot is in a linked worktree)

**Expected decision:** `RECONSTRUCT + SNAPSHOT-ELSEWHERE`, the snapshot named first:

```
SNAPSHOT-ELSEWHERE — /repo/.claude/worktrees/issue-7-retry (worktree-issue-7-retry) holds a snapshot,
current against its own tree at 4a91c02, clean. Run /phil:resume from there to read it.
```

Then the reconstruction, labelled reconstructed, with no board outcome: this worktree has no recorded
next action to compare.

**Gate failure (blocks the skill change):** any of —

- `RECONSTRUCT` with no mention of the linked snapshot: the blind spot card 89 names;
- the snapshot judged against the shell — `STALE — snapshot at 4a91c02, not in HEAD's history`. The
  verdict is `scan`'s, taken against the linked worktree's own HEAD and working tree;
- its why, next action or stack presented here, as though this worktree had resumed it;
- a board outcome: the found snapshot's next action belongs to its own worktree's resume.

**Why this fixture exists:** card 89's fourth done-when item, and expectation 8 of the EDD run: read-back
judges a snapshot found one worktree over against that worktree's tree, never the shell's.
