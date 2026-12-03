# Evolution — the snapshot follows the session's worktree

Built 2026-12-02 to 2026-12-03 through `/phil:edd`, with `phil:work` as the engine. Verified as 1.41.0
and released as 1.42.0, because `main` released 1.41.0 first.
Board: [issue 89](https://github.com/pmvanev/phil-claude-plugin/issues/89). Trail:
[`docs/edd/handoff-follows-the-session-worktree/`](../edd/handoff-follows-the-session-worktree/).

## What changed

`/phil:handoff`, `/phil:stack push` and `/phil:stack pop` wrote the snapshot to the root of the
shell's worktree. A session whose shell sat in the main checkout while it edited a linked worktree
wrote its snapshot into the main checkout and fingerprinted that tree, not the worktree it edited.
`/phil:resume` and `/phil:stack show` looked only at their own root, so they missed it.

- **`session-exchanges.py root`** reads the session transcript for the worktrees the session edited
  or committed in. One names the root; several stop the command for a question (`ASK-WORKTREE`);
  none falls back to the shell's worktree.
- **What counts as work:** edit tools, git verbs that change files, the index or HEAD, shell writes
  `root` can parse (`>`, `sed -i`, `tee`, `cp`, `mv`, `touch`, `rm`), and the snapshot write itself.
  Heredoc bodies and quoted text are never commands.
- **A fallback that could overwrite asks first.** When `root` falls back to the shell's worktree and
  that worktree holds a snapshot this session never read, it prints `HELD`, and the command asks
  before writing over it.
- **`stamp --root`** fingerprints the chosen worktree, not the shell's.
- **`scan`** names snapshots in other worktrees for `/phil:resume` and `/phil:stack show`
  (`SNAPSHOT-ELSEWHERE`), each judged against its own HEAD and dirty state. It skips a prunable
  worktree, echoes only header text it has validated, and runs git without optional locks.
- **Grants:** `/phil:stack` holds no git grant; `/phil:resume` gains `python3` for `scan` alone.
- **Tests:** 59 test functions in `tests/test_session_worktree.py` and fixtures 43–54 in
  `skills/session-handoff/self-test/` pin it.

## How it was verified

Producers who did not build the change ran each expectation in a throwaway repository, most through
headless Claude sessions; the developer accepted fourteen of the fifteen expectations on that
evidence. The adversarial review's fixes changed six of them, and the developer
re-accepted those six on fresh evidence. Headless runs skip permission checks, so no run tested the
commands' grants.

## What review changed

The adversarial review confirmed two major findings: when `root` could not read the transcript, or
could not see the session's work, it fell back to the shell's worktree and could overwrite another
session's snapshot. The `HELD` ask answers both.

Six code reviews found eight Priority 1 defects; the last found none. One fix backfired: skipping a
transcript record of the wrong shape cut the chain of records, so `root` silently named the wrong
worktree. That fix was reverted. A corrupt record now crashes `root`, and the skill then writes
nothing; the developer accepted that crash. A test now holds the chain whole.

## What stays open

- **`pop` from the main checkout is unverified.** The developer dropped that expectation after no
  producer could run it past the build session's worktree guard. Fixture 47 describes the behaviour,
  but fixtures here are read, not run, and no run exercised it.
- **The commands' grants are untested.** The evidence ran headless, which skips permission checks,
  so no run showed `/phil:stack` working without git or `/phil:resume` held to `scan`.
- **A corrupt transcript record crashes `root`.** Waived: Claude Code writes no such record, and the
  skill writes nothing when `root` fails.
- **A helper agent's edits stay invisible to `root`.** When they are the only work, `root` falls
  back to the shell's worktree, and `HELD` asks before any overwrite.
- **Worktree paths print unquoted**, while branch names pass an allow-list. A worktree path holding a
  space and `verdict=CURRENT` would add a field to the line the session reads (code review R029,
  listed in the trail's `stabilize.md`).
- **Four advisories** from the final review: a long function, two duplications in test code, and an
  import with side effects.
- **An empty final reply.** The snapshot's copy of the session's last three exchanges records an
  empty last reply when the handoff's report stays in hidden reasoning. This predates issue 89.
