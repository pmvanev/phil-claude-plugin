# Decisions — redesign-tests applies test-architecture

Card: [#121](https://github.com/pmvanev/phil-claude-plugin/issues/121). Framed 2026-12-02 under
`/phil:work`; the developer approved the contract the same day.

## Goal and its before reading

1. `skills/redesign-tests/SKILL.md` cites `rules/test-architecture.md` and reads it before choosing a
   move. Before: 0 citations. Target: at least 1, pinned by `tests/test_test_patterns_wiring.py`.
2. A rewrite uses a real collaborator only inside the test's boundary, a fake across one, and skips
   when no fake exists; the coverage-equivalence claim names the boundary crossed before and after,
   and they match. Before: unstated, 7 fixtures. Target: stated, pinned by fixture
   `08-boundary-mock-takes-a-fake`, 8 fixtures, the new one checked well formed and green.
3. A flakiness rewrite never quarantines — no skip, xfail or retry. Before: unstated. Target: stated.
4. `python3 -m pytest -q` and `scripts/check-invariants.py` pass.

## Preservation contract

Fixtures 01–07 keep their outcomes. Skill prose has no delegate, so the oracle is the developer's
review of the uncommitted diff.

## Scope

- **In:** `skills/redesign-tests/` (SKILL.md, `acceptance.feature`, self-test fixture 08 and its
  README row), `tests/test_test_patterns_wiring.py`, the plugin version.
- **Out:** `refactor-tests`, `review-code`, and the rules. Wrong Tier and Missing Boundary Test stay
  report-only, as `rules/test-patterns.md` routes them.

## Roadmap

One wave, so no roadmap file: the survey found one cohesive change to one skill.

## Wave 1 — what was done

- The skill reads `rules/test-architecture.md` before choosing a move. *Keep the test at its tier*
  allows a real collaborator only where it crosses no new boundary, a fake for a managed dependency
  across one, and never the real resource; a move that keeps no tier skips the item as
  `skipped (changes tier)`. The coverage-equivalence claim names the boundary before and after. A
  flakiness rewrite never skips, marks expected-failure or retries, and an unstable item reaches the
  developer as fix-or-delete.
- Fixture 08 pins a mocked database repository rewritten onto the existing fake. Fixtures 02–04 gained
  the boundary in their claims, so every apply fixture's claim fits the template.
- Six tests in `tests/test_test_patterns_wiring.py` pin the citation, the boundary in the claim, the
  clock kept out of the tier list, every fixture claim's boundary, and fixture 08. Each refused the
  input that motivated it: the old SKILL.md, fixture 03's old claim, a tier list naming the clock, and
  a rewrite wiring in `PostgresOrderRepo`.

## Review findings acted on

`plugin-dev:skill-reviewer` rated the first draft *needs improvement*. Its findings held against the
rules, and the draft changed:

- Listing the clock as a tier boundary would have dropped every Inject-clock rewrite.
- "A client on the network" sent unmanaged dependencies to a fake, against `test-patterns.md`'s stance.
- Step 2's `FakePaymentGateway` example implied a real gateway safe to call would do.

Left on the card: fixture 06 treats a mocked payment gateway's `charge` assertion as part of the smell,
though a gateway is unmanaged and asserting the message is the right test. It predates this change.

`plugin-dev:plugin-validator` passed. Two of its notes stay open by choice: the skill's `description`
lacks trigger phrases, a frontmatter change outside this card's scope; and fixture 08's manifest carries
an optional `rejected_move` key.

## Gates

- **Goal:** (1) citations 0 → 1, target ≥ 1, met. (2) fixtures 7 → 8 and the boundary rule stated,
  met. (3) quarantine unstated → stated, met. (4) pytest 4306 → 4312 passed; `check-invariants.py`
  clean, met. The suite ran in two parts: `tests/test_iac_rule.py` and `tests/test_terraform_rule.py`
  hung inside the full run on this machine and passed alone in 0.03 s; neither touches this change.
- **Preservation:** fixtures 01–07 keep their outcomes; 02–04's claims gained a boundary sentence only.
  The developer's diff review is the oracle.
