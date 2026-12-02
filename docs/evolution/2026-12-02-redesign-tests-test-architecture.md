# Evolution — redesign-tests applies test-architecture

Shipped 2026-12-02, 1.39.1 → 1.40.0, through `/phil:work` in one wave.
Board: [#121](https://github.com/pmvanev/phil-claude-plugin/issues/121). Trail:
`docs/work/redesign-tests-test-architecture/`.

## What changed

`/phil:redesign-tests` read `rules/test-patterns.md` and never `rules/test-architecture.md`, so nothing
kept a rewrite at its tier. **Replace mock with real collaborator** could wire a database-backed
repository into a unit test — a **Wrong Tier** test the skill itself created, which the suite misses
on any machine with a database.

The skill now reads the tier rule before choosing a move:

- A real collaborator only where it crosses no boundary the test does not already cross.
- A fake for a managed dependency across a boundary; the real resource never enters the test.
- `skipped (changes tier)` where no move keeps the tier.
- The coverage-equivalence claim names the boundary crossed before and after, so the human oracle sees
  the tier.
- A flakiness rewrite never skips, marks expected-failure or retries; an unstable item reaches the
  developer as fix-or-delete.

## Outcome

- **Goal:** met on all four measures — the rule cited (0 → 1), fixture 08 pinning the boundary rule
  (7 → 8 fixtures), quarantine ruled out, and pytest 4306 → 4312 passed with the repo checks clean.
- **Preservation:** fixtures 01–07 keep their outcomes; 02–04's claims gained a boundary sentence. The
  developer approved the diff.

## What review changed

`plugin-dev:skill-reviewer` caught two defects in the first draft. Listing the clock as a tier boundary
would have dropped every Inject-clock rewrite, because its claim reads "clock before, none after"; the
clock is a source of nondeterminism, not a tier. "A client on the network" sent unmanaged dependencies
to a fake, against `test-patterns.md`'s stance that the message sent to one is the behaviour.
`tests/test_test_patterns_wiring.py` now pins both.

## Open

Fixture 06 treats a mocked payment gateway's `charge` assertion as part of the smell, though a gateway
is unmanaged. It predates this change.
