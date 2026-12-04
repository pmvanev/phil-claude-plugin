# Slice 03 — The neighbouring rules point to the method

**Goal.** A reader of the premature-optimization smell, the slow-suite steps, empirical design, or the
concurrency section finds one pointer to the method, and each keeps its own claims.

**Story:** US-03 · **Job:** deliver-invisible-work-with-discipline (performance facet)

## IN scope
- `rules/coding.md`'s *Premature optimization* entry: both halves of Knuth's warning, and the citation (D13).
- `rules/test-architecture.md` step 1 cites the rule; steps 2–6 unchanged (D6).
- `rules/architecture.md` §9 and the rule cite each other (D7).
- `rules/modern-software-engineering.md`'s *Performance: Concurrency Is Complexity* and the rule cite each
  other (D14).

## OUT scope
- Moving any claim between these rules; each keeps what it owns.

## Learning hypothesis
Disproves "a citation is enough" **if** a smell or a step still reads as "never optimize" with the
citation in place.

## Acceptance criteria
See US-03 in `feature-delta.md`.

## Dependencies
- Slice 01.

## Effort / reference class
≤ 2 hours. Four one-line citations and one rewritten smell entry.

## Production data
`coding.md:217`, `test-architecture.md` *Getting Back Under Budget*, `architecture.md` §9,
`modern-software-engineering.md` lines 118–134, as of `bd9fb92`.
