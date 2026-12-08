# Progress

| Wave | Status | Oracle |
|---|---|---|
| W1 | done in `b7c8d45` | 13 `root` tests watched red, then green; `stamp` added (3 tests, watched red) when the stack grant could not fingerprint another worktree |
| W2 | done in `b7c8d45` | 9 `scan` tests watched red, then green |
| W3 | done in `b7c8d45`, after the developer's diff review | `tests/test_stack_command.py` handoff wiring |
| W4 | done in `b7c8d45`, after the developer's diff review | `tests/test_stack_command.py` stack wiring; git grants dropped |
| W5 | done in `b7c8d45`, after the developer's diff review | `tests/test_stack_command.py` resume grant; `check-readonly-commands.py` OK |
| W6 | done in `b7c8d45` | the fixture tests refused 4 times, as they should, then 472 green across the surface |
| W7 | done in `b7c8d45`, after the developer's diff review | version 1.41.0; `acceptance.feature` gained 8 scenarios |
| W8 | done in `b7c8d45`; full suite 4425 passed | `/phil:harden-instructions` and `phil:eos` applied. `plugin-dev:skill-reviewer` (needs improvement: 1 critical, 5 major) and `plugin-dev:plugin-validator` (pass with 2 major) found an unusable `UNREADABLE`, a root that shifted after an early push, stack steps that never resolved the root, a shell-stamped header, and `scan` letting a header's `commit:` reach `git rev-list --output` — reproduced: git wrote `CLOBBERED...HEAD`. All fixed test first; fixtures 51 and 52 added |

## After the build

| Step | Status | Record |
|---|---|---|
| Evidence, review, verdicts | done: 14 accepted, 1 dropped; 6 re-accepted after the fixes | `docs/edd/handoff-follows-the-session-worktree/verdicts.md` |
| Findings | done: `75ca7a7`, `83c90f0`, `09e9f8a`, `01da6fe`, `99727cc`, `6a4727a`, `250e838`, `8955e0c`, `94f6bb0` | `docs/edd/handoff-follows-the-session-worktree/stabilize.md` |
| Repair | done: ten refactorings, `61353d7` to `ad594d7`; `8f7a188` | `stabilize.md`, *Repair* |
| Document | done: the trail and `docs/evolution/2026-12-03-handoff-follows-the-session-worktree.md` | — |

Done is the developer's call, not this log's.
