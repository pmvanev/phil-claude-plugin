# Decisions — the snapshot follows the session's worktree (card 89)

`/phil:edd` dispatched this run as its BUILD engine, from base `1b078650c17d90a5e93e496f6c45b8ff2bc11e1f`.

## Goal

Every one of the fifteen expectations `/phil:edd` confirmed has its oracle, and the oracle passes:
pytest over a new `root` reader and a new `scan` in `scripts/session-exchanges.py`, session-handoff
fixtures 43–50 registered and structurally valid, and the full suite and `scripts/check-invariants.py`
green.

**Before:** none of the new tests or fixtures exist. The suite passed 4312 in 725 s; the invariants
were clean; the version read 1.40.0.

## Preservation contract

Fixtures 01–42 keep their expected outcomes, and the 4312 existing tests stay green. Every prose
wave's oracle is the developer's review of the uncommitted diff, taken once for all prose waves before
evidence (the developer's choice, 2026-12-02). The code waves add behaviour, written test first under
the suite gate; no refactoring delegate fits new behaviour.

## Scope

- **In:** `scripts/session-exchanges.py`, `skills/session-handoff/` (`SKILL.md`, `references/`,
  `self-test/`), `commands/handoff.md`, `commands/stack.md`, `commands/resume.md`, `tests/`, the version.
- **Out:** `/phil:done`'s `retire` path; edits a subagent makes, which its own transcript holds.

## Decided by the developer

- The session's worktree is any worktree where it edited a file or made a commit.
- `/phil:resume` gains `Bash(python3:*)` to run `scan`, the pattern `/phil:stack` already holds. Its
  read-only promise now rests on prose for this grant too, as it already did for `gh api graphql`.
- One diff review covers every prose wave, before evidence.
