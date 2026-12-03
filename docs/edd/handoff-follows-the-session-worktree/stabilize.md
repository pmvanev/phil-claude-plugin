# Stabilize — the snapshot follows the session's worktree

## What pins each accepted expectation

`expectations.md` states each numbered expectation. The pytest tests run in CI. The self-test
fixtures under `skills/session-handoff/self-test/` are judged by a read, not by a runner;
`tests/test_session_handoff_fixtures.py` checks their structure and where each outcome may stand.

| # | Pinned by | Fixtures |
|---|---|---|
| 1 | in `tests/test_session_worktree.py`: `test_a_fallback_onto_a_snapshot_the_session_never_read_is_held`, `test_an_unreadable_transcript_onto_a_snapshot_is_held`, `test_a_corrupt_record_mid_chain_stops_root_rather_than_name_the_shell`, `test_a_shell_command_that_changes_a_worktree_marks_it`, `test_a_commit_counts_where_it_ran`, `test_a_commit_aimed_at_another_worktree_counts_there` | 43, 51, 52, 53 |
| 2 | `test_work_in_a_linked_worktree_from_the_main_checkout_roots_the_snapshot_there`, `test_stamp_fingerprints_the_root_it_is_given_not_the_shell`, `test_handoff_resolves_and_stamps_the_root` | 43 |
| 3 | `test_work_across_two_worktrees_names_both_and_roots_neither` | 44 |
| 4 | `test_work_and_shell_in_one_worktree_roots_it_with_no_question` | 45 |
| 5 | `test_push_pop_and_show_resolve_the_root_before_any_read` | 46, 52 |
| 6 | dropped by the developer; nothing pins it | 47 stays in the suite |
| 7 | `test_a_snapshot_in_a_linked_worktree_is_named_from_the_main_checkout`, `test_resume_calls_scan_and_no_writing_subcommand` | 48 |
| 8 | `test_the_verdict_is_against_the_snapshots_own_worktree`, `test_a_stale_snapshot_elsewhere_is_stale_with_its_distance`, `test_a_dirty_flag_that_differs_is_stale`, `test_scan_prints_no_header_text_it_did_not_validate` | 48 |
| 9 | `test_show_looks_elsewhere_before_it_may_render_unknown` | 49 |
| 10 | `test_several_snapshots_elsewhere_are_all_named`, `test_found_elsewhere_reports_and_leaves_the_choice_to_the_human` | 49 |
| 11 | `test_a_prunable_worktree_is_never_reported`, `test_an_edit_in_a_prunable_worktree_marks_nothing` | — |
| 12 | `test_root_writes_nothing`, `test_scan_writes_nothing`, `test_scan_leaves_another_worktrees_index_alone`, `test_the_stack_command_holds_no_git_grant`, `test_the_script_leaves_no_compiled_cache_beside_itself`, and `scripts/check-readonly-commands.py` | — |
| 13 | `tests/test_session_exchanges.py`, unchanged in behaviour, plus `test_a_prompt_of_several_text_blocks_keeps_the_break_between_them` | 17, 32, 36 |
| 14 | `test_a_session_that_edited_and_committed_nothing_roots_the_shell`, `test_a_fallback_onto_the_snapshot_the_session_read_is_not_held`, `test_a_fallback_onto_a_snapshot_the_session_printed_is_not_held` | 50 |
| 15 | pinned by nothing: waived (see `verdicts.md`); the commit messages name the passes that ran | — |

## Code review

`phil:review-code` ran six times over the changed script and tests, from the released copy 1.39.1.
Each finding carries a priority from 1 (correctness) to 7 (language idioms), or `advisory`, a
question for the developer. A finding blocks done when it is Priority 1, or Priority 6 on a test that
pins an expectation. A blocking finding cleared only when a later review no longer reproduced it. The
other findings went to REPAIR or stay open.

### Review 1 — the first build (2026-12-03 03:28Z)

| Finding | Priority | Outcome |
|---|---|---|
| R001: a transcript torn mid-character made `root` print a traceback | 1 | fixed, `75ca7a7` |
| R002: a failed `git status` read as a clean tree | 1 | fixed, `75ca7a7` (`dirty: unknown`) |
| R003: a relative `--file` resolved against the wrong folder | 1 | fixed, `75ca7a7` |
| R016–R021: an erratic test under root, three eager tests, two duplicated setups | 6 | fixed, `d663a2e` |
| R022–R026: the fixture tests — nothing pinned where the two new outcomes stand; three tests passed vacuously; one eager test | 6 | fixed, `250e838` |
| R004–R015: twelve advisories and structural items on the first build | advisory, 2–7 | superseded: the findings round, `75ca7a7` and `83c90f0`, rewrote `root`, and review 2 judged the new code afresh |

### Reviews 2 to 4 — the rebuilt script

| Finding | Priority | Outcome |
|---|---|---|
| R027: a second `_text` joined a prompt's text blocks with nothing | 1 | fixed, `09e9f8a` |
| R028: `sed -i --expression=…` marked no edit | 1 | fixed, `09e9f8a` |
| R038: no test of a prompt of several text blocks | 6 | fixed, `09e9f8a` |
| R039–R041: a branching test, a mock inside the script, duplicated test setup | 6 | fixed, `01da6fe` |
| R043, R045: a record of the wrong shape crashed `root`; its test never reached the code | 1, 6 | fixed, `99727cc` |
| R047: that fix skipped the record and cut the chain, so `root` named the shell's worktree silently | 1 | fixed, `6a4727a`, which reverted the skipping |
| R046: other wrong shapes still crash `root` | 1 | waived (see `verdicts.md`); when `root` prints output its table does not name, a traceback included, the skill writes nothing |
| R030–R037, R042, R044: structure, naming and duplication | 2–7 | applied by `phil:refactor`, one commit each, `61353d7` to `ad594d7` |
| R029: worktree paths print raw, while branch names pass an allow-list, so a path holding a space and `verdict=CURRENT` adds a field to the line the session reads | advisory | open — the reviewer asks the developer whether paths should pass the same allow-list or be quoted |

### Review 5 — the fixture tests, at `250e838`

The final review refiled these under the ids shown.

| Finding | Priority | Outcome |
|---|---|---|
| R051, R052: the placement checks allowed a worktree question beside a no-op, and a snapshot found elsewhere beside an unknown stack | 6 | fixed, `8955e0c` |
| R050: the shared reader merges a fixture's runs | 6 | waived for the tests older than the card (see `verdicts.md`); for the card's own tests, see R050 under the final review |
| R053: one budget test checks two things | 6 | waived as predating the card (see `verdicts.md`) |
| R054: the distance test rebuilds a manifest path four times | 6 | not put to the developer: the test predates the card; open |

### Final review, at `8955e0c` (2026-12-03)

No Priority 1 finding.

| Finding | Priority | Outcome |
|---|---|---|
| R048: no test held R047's fix — putting the skipping back left every test green | 6 | fixed, `94f6bb0`: a corrupt record sits mid-chain, and the test failed with the skipping put back |
| R050: two of the card's placement tests still read a fixture's runs merged, so a valid two-run fixture would fail them | 6 | fixed, `94f6bb0`: both read one run at a time, watched accepting the valid shapes and refusing the forbidden ones |
| R049: `shell_effects` is still a long function | 2 | open |
| R055: `_runs` and `_outcomes` both parse `expected_decision` | 6 | open: duplication between two test helpers; it weakens no assertion, so it blocks nothing |
| R056: importing the script turns off bytecode and changes `sys.path` for the whole test run | 7 | open |
| R029, R054 | advisory, 6 | still open |

## Repair

On 2026-12-03 at 19:52Z the developer chose to run `phil:refactor` over the ten structural items. It
applied each as its own commit, and the full suite passed after every one. Two refactorings also
carry their own check: the final review found that the old and new shell parsers give identical
output on 68 command and folder pairs (R030, R031), and `ad594d7` rendered 216 header and git-state
combinations byte-identical before and after (R042).

Moving the shell parser into `scripts/shell_effects.py` left a `__pycache__/` beside the script on
every run; `8f7a188` stops it, test first.

No `phil:ux-review` ran: the change has no user interface.
