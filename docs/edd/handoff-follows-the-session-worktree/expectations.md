# Expectations — the snapshot follows the session's worktree

Card: [issue 89](https://github.com/pmvanev/phil-claude-plugin/issues/89). Captured 2026-12-02 by
`/phil:edd`, confirmed by the developer at 22:46Z. This file, written when the run ended, holds what was
promised and how it was routed; `verdicts.md`
holds what the developer decided on the evidence, and `stabilize.md` the tests that pin it.

`/phil:handoff`, `/phil:stack push` and `/phil:stack pop` wrote the snapshot to the root of the
shell's worktree. When the shell sat in the main checkout while the session worked in a linked
worktree, the snapshot landed in the main checkout, away from the work, and `/phil:resume` looked only
at its own root.

## What counts as the session's worktree

The card left one question open:

> **What counts as the work's worktree.** The paths the session edited, the worktree whose branch gained commits, or both. A read-only session edits nothing and commits nothing.

The developer answered `Edits or commits (Recommended)`. Restated by this run: any worktree where
the session edited a file or made a commit, both read from the session transcript by
`scripts/session-exchanges.py`.

## The expectations, worst miss first

Provenance: `composed` is a line this run wrote. Where a line restates the card, the card's own words
follow it, labelled `you wrote`. The fixtures named below are the `session-handoff` skill's, under
`skills/session-handoff/self-test/`.

| # | Expectation | Provenance |
|---|---|---|
| 1 | `/phil:handoff` never writes into a worktree the session did not work in, so it cannot overwrite another worktree's snapshot. | composed — something that must not happen |
| 2 | When a shell in the main checkout works in a linked worktree, `/phil:handoff` writes the snapshot to the linked worktree. | composed from the card; you wrote: "work in a linked worktree from a shell in the main checkout writes the snapshot to the linked worktree;" |
| 3 | When the session worked across two worktrees, `/phil:handoff` stops to ask a question naming both and writes nothing until it is answered. | composed from the card; you wrote: "work across two worktrees stops for a question naming both;" |
| 4 | When the work and the shell share one worktree, `/phil:handoff` writes there without asking, as before. | composed from the card; you wrote: "work and shell in one worktree write there with no question;" |
| 5 | When a shell in the main checkout works in a linked worktree, `/phil:stack push` records the frame in the linked worktree's snapshot. | composed from the card; you wrote: "a `push` from a shell in the main checkout, during work in a linked worktree, records the frame in the linked worktree's snapshot." |
| 6 | When a shell in the main checkout works in a linked worktree, `/phil:stack pop` pops from the linked worktree's snapshot instead of reporting that no stack exists. | composed — split from the card's *What changes*, which names pop but pins no fixture for it |
| 7 | When `/phil:resume` finds no snapshot at its own root, it names any snapshot in a linked worktree before reconstructing. | composed from the card; you wrote: "a resume from the main checkout names a snapshot sitting in a linked worktree;" |
| 8 | A snapshot found in another worktree is judged current or stale against that worktree's HEAD and dirty state, never the shell's. | composed — judged against the shell's tree, a correct snapshot reads "STALE, not in HEAD's history" (fixture 41's path) |
| 9 | When `/phil:stack show` finds no snapshot at its own root, it names any snapshot in another worktree instead of rendering `unknown`. | composed — split from the card; unknown is not none (fixtures 12, 19 and 25) |
| 10 | When snapshots sit in several other worktrees, `/phil:resume` and `/phil:stack show` name every one and choose none. | composed — edge case |
| 11 | The scan skips a worktree whose folder is gone (`prunable`) and never reports it as holding a snapshot. | composed — an edge case `/phil:start` and `/phil:done` already handle |
| 12 | `/phil:resume` and `/phil:stack show` still write nothing, and any git verb added to their grants has no writing mode. | composed — must not happen; git's `--output=<file>` wound |
| 13 | The compare-and-swap, the exchanges region and the 300-word ceiling work as before in whichever worktree is chosen. | composed — existing behaviour (fixtures 17, 32 and 36) |
| 14 | A session that edited nothing and committed nothing writes to the shell's worktree, as before. | composed — this run's suggested answer to the card's open question, confirmed by the developer with the rest of this list at 22:46Z |
| 15 | The `session-handoff` skill and `/phil:handoff`, `/phil:resume` and `/phil:stack` carry the change, through plugin-dev and `/phil:harden-instructions`, with the version bumped. | composed from the card; you wrote: "The skill, `/phil:handoff`, `/phil:resume` and `/phil:stack` carry the change, authored through `plugin-dev` and passed through `/phil:harden-instructions` as [`CLAUDE.md`](https://github.com/pmvanev/phil-claude-plugin/blob/main/CLAUDE.md) requires, with the version bumped." |

Rows 7 and 9 differ in wording only: the scan they both rely on covers every worktree but the
command's own, the main checkout included.

## Classification and routing

All fifteen are **checkable**: a test or a scripted run can assert each. None is qualitative, and none
needs an approval test.

| # | Oracle named at CLASSIFY |
|---|---|
| 1 | pytest over the transcript-to-worktree reader in `scripts/session-exchanges.py`, and a self-test fixture |
| 2–4 | the same reader, and a self-test fixture each |
| 5, 6, 9 | `tests/test_stack_command.py`, and a self-test fixture |
| 7, 10, 11 | pytest over the worktree scan, and a self-test fixture (11: a `prunable` porcelain entry) |
| 8 | a self-test fixture asserting `RESUME-CURRENT`, not an off-history `STALE` |
| 12 | `scripts/check-readonly-commands.py` and `tests/test_check_readonly_commands.py` |
| 13 | `tests/test_session_exchanges.py` and fixtures 17, 32 and 36, unchanged and green |
| 14 | pytest: the reader returns nothing, so the shell's root is used |
| 15 | the version diff, the passes named in the commit, and `scripts/check-invariants.py` |

**Trusted to the tests:** none. No expectation was left to the builder's own tests: the developer
chose independent evidence for all fifteen (22:47Z).

**Routing:** `phil:work`, which built the change to `scripts/session-exchanges.py` test first and the
skill's prose gated by its self-test fixtures. This repo's `CLAUDE.md` keeps nWave's DESIGN, DISTILL
and DELIVER waves out of its own skills (edd-loop DDD8), so the build did not go through nWave. The
developer chose this route at 22:47Z.
