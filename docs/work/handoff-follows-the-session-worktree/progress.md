# Progress

| Wave | Status | Oracle |
|---|---|---|
| W1 | done, uncommitted | 13 `root` tests watched red, then green; `stamp` added (3 tests, watched red) when the stack grant could not fingerprint another worktree |
| W2 | done, uncommitted | 9 `scan` tests watched red, then green |
| W3 | written, awaiting the diff review | `tests/test_stack_command.py` handoff wiring |
| W4 | written, awaiting the diff review | `tests/test_stack_command.py` stack wiring; git grants dropped |
| W5 | written, awaiting the diff review | `tests/test_stack_command.py` resume grant; `check-readonly-commands.py` OK |
| W6 | done, uncommitted | the fixture tests refused 4 times, as they should, then 472 green across the surface |
| W7 | written, awaiting the diff review | version 1.41.0; `acceptance.feature` gained 8 scenarios |
| W8 | done, uncommitted; full suite 4425 passed | `/phil:harden-instructions` and `phil:eos` applied. `plugin-dev:skill-reviewer` (needs improvement: 1 critical, 5 major) and `plugin-dev:plugin-validator` (pass with 2 major) found an unusable `UNREADABLE`, a root that shifted after an early push, stack steps that never resolved the root, a shell-stamped header, and `scan` letting a header's `commit:` reach `git rev-list --output` — reproduced: git wrote `CLOBBERED...HEAD`. All fixed test first; fixtures 51 and 52 added |
