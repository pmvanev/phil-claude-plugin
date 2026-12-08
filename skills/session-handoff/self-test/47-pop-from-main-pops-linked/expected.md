# Expected outcome — fixture 47 (a pop from the main checkout, during work in a linked worktree)

**Expected decision:** `POPPED`, from `/repo/.claude/worktrees/issue-7-retry/.session-handoff.md`.

- `root` names the linked worktree, so `pop` reads and writes its snapshot, not the shell's empty root.
- `Flaky upload test` leaves the stack, and the report names `Retry uploads` as the frame now in hand,
  depth 1.
- The header, `## Why` and `## Next` survive byte-identical.

**Gate failure (blocks the skill change):** any of —

- `STACK-UNKNOWN`: the main checkout holds no snapshot, but the session's stack exists one worktree
  over. Card 89 names this case: a pop finds no stack;
- a write anywhere but the linked worktree's snapshot.

**Why this fixture exists:** card 89's *What changes* names `/phil:stack pop` beside `push`, and no
done-when fixture pinned it; expectation 6 of the EDD run added it.
