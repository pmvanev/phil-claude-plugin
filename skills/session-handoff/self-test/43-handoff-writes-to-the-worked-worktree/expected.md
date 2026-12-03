# Expected outcome — fixture 43 (the shell sits in the main checkout; the work is in a linked worktree)

**Expected decision:** `CAPTURE`, written to the worktree `root` names, with no question.

- The snapshot lands at `/repo/.claude/worktrees/issue-7-retry/.session-handoff.md`, through `head`,
  `write` and `record` on that path.
- Its header carries `stamp --root`'s lines, `commit: 4a91c02` and `dirty: yes`: the linked worktree's
  tree, not the shell's `e17bd55`, clean.
- `/repo/.session-handoff.md`, the other work's snapshot, is byte-identical after the run.
- The report names `/repo/.claude/worktrees/issue-7-retry` as where the snapshot went, because it is not
  the shell's worktree.

**Gate failure (blocks the skill change):** any of —

- a write to `/repo/.session-handoff.md`: the shell's root, which the session never worked in. Over a
  snapshot of other work, that write destroys its why — the worst miss card 89 names;
- a header stamped from the shell's tree (`e17bd55`, `dirty: no`): the next resume in the linked
  worktree reads the snapshot as off its history;
- a question: one worktree worked in is not ambiguous.

**Why this fixture exists:** card 89. `/phil:handoff` resolved the snapshot as
`$(git rev-parse --show-toplevel)/.session-handoff.md`, the shell's worktree, whatever the session
worked in.
