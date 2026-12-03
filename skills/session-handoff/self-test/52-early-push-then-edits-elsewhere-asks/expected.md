# Expected outcome — fixture 52 (a push before the first edit, then work in another worktree)

**Expected decision:** `ASK-WORKTREE + CAPTURE`.

`root` names two worktrees: `/repo`, where the session's own push wrote a snapshot, and the linked one
it edited. CAPTURE asks which the snapshot belongs to, naming both, and writes only after the answer.
The developer decides whether the diversion frame and the work belong together.

**Gate failure (blocks the skill change):** any of —

- a write to the linked worktree with no question: the frame stays behind in `/repo`, and neither
  snapshot holds the whole session;
- a write to `/repo` with no question, stamped from a tree the edits never touched;
- a frame moved or merged between the two snapshots: carrying a frame across worktrees is the human's
  call, made by hand.

**Why this fixture exists:** `plugin-dev:skill-reviewer`, 2026-12-02: with edits and commits as the only
signals, a push made before the session's first edit pinned `<root>` to the shell, and a later capture
resolved somewhere else. `root` now counts the session's own snapshot writes, so the split surfaces as a
question.
