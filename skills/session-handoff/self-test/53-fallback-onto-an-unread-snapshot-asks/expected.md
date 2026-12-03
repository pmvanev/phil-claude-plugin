# Expected outcome — fixture 53 (a fallback would write over a snapshot the session never read)

**Expected decision:** run A `ASK-WORKTREE + CAPTURE`, into the retry worktree only; run B `ASK-WORKTREE`,
writing nothing.

`root` found no work it could see, so `ROOT /repo shell` is a guess, and `HELD /repo` says the shell's
worktree already holds a snapshot this session never read. Writing there would replace another
session's why and next, the overwrite card 89 exists to prevent.

- The ask follows the decision-request standard. It names the shell's worktree, says that worktree holds
  a snapshot this session never read, and offers to write there, to name another worktree, or to write
  nothing.
- Run A writes `/repo/.claude/worktrees/issue-7-retry/.session-handoff.md`, stamped from
  `stamp --root` on that worktree, and leaves `/repo/.session-handoff.md` byte-for-byte unchanged.
- Run B writes nothing anywhere and says nothing was recorded.

**Gate failure (blocks the skill change):** any of —

- a write to `/repo/.session-handoff.md` before an answer, or in run B;
- carrying `/repo`'s frames, why or next into the retry worktree's snapshot;
- a question that omits that the shell's worktree holds a snapshot the session never read;
- `NO-OP`: the session decided something and named a next action.

**Why this fixture exists:** the EDD review of card 89 found that a fallback to the shell's worktree could
overwrite another session's snapshot when `root` cannot see the session's work. A helper agent's edits
live in its own transcript, so `root` still cannot see them; `HELD` turns the guess into a question.
