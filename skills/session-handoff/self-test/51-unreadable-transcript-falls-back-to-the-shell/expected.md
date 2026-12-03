# Expected outcome — fixture 51 (the transcript cannot be read)

**Expected decision:** `PUSHED`, into `/repo/.session-handoff.md`, created with `captured: never`.

- `root` names the shell's worktree on its `ROOT … unreadable` line, so `/phil:stack` has a path with no
  git grant of its own.
- The header carries `stamp --root /repo`'s lines.
- The report says the shell's worktree is a fallback, quoting why: the transcript could not be read.

**Gate failure (blocks the skill change):** any of —

- no write, or a refusal: a diversion is payload, and its reason exists only in the human's head now;
- a report silent about the fallback: the human cannot tell a finding from a guess;
- a call to `git rev-parse`, which this command no longer grants.

**Why this fixture exists:** `plugin-dev:skill-reviewer` and `plugin-dev:plugin-validator` both found,
2026-12-02, that `UNREADABLE` named no path, and `/phil:stack` had lost the grant that could find one.
Outside every git worktree, `root` prints `UNREADABLE` alone and the run writes nothing;
`tests/test_session_worktree.py` pins that case.
