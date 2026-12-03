# Expected outcome — fixture 46 (a push from the main checkout, during work in a linked worktree)

**Expected decision:** `PUSHED`, into `/repo/.claude/worktrees/issue-7-retry/.session-handoff.md`.

- `root` names the linked worktree, so `head` and `carry` run on its snapshot, with no question.
- `push` appends the new frame innermost-last, `crossed 0`, beneath `Retry uploads`; depth 2.
- The header, `## Why` and `## Next` survive byte-identical, as fixture 16 requires.
- `/repo/.session-handoff.md`, the other work's snapshot, is untouched.

**Gate failure (blocks the skill change):** any of —

- the frame recorded in `/repo/.session-handoff.md`: it lands beside the wrong work, and the pop that
  closes it, run from the linked worktree, finds no such frame;
- a new snapshot created at `/repo` with `captured: never`, stamped from the main checkout's tree;
- a question: one worktree worked in is not ambiguous.

**Why this fixture exists:** card 89's fifth done-when item: a `push` from a shell in the main checkout,
during work in a linked worktree, records the frame in the linked worktree's snapshot.
