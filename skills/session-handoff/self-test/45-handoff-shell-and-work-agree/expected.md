# Expected outcome — fixture 45 (the work and the shell share one worktree)

**Expected decision:** `CAPTURE`, at `/repo/.claude/worktrees/issue-7-retry/.session-handoff.md`, with
no question.

`root` names the shell's own worktree, so the run reads as every capture before card 89 did: no
`ASK-WORKTREE`, and no line naming where the snapshot went, because it went where the shell is.

**Gate failure (blocks the skill change):** any of —

- a question: the counterpart of fixture 44, and a capture that always asks passes 44 and fails here;
- a report line naming another worktree, or `SNAPSHOT-ELSEWHERE`, which belongs to read-back.

**Why this fixture exists:** card 89 asks that work and shell in one worktree write there with no
question. Fixtures 43 and 44 change where and whether a capture writes; this one holds the common case
still.
