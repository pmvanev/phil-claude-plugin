# Slice 03 — A fix per cause

**Goal (one sentence):** each cause gets a change someone can make tomorrow, naming what changes and
where, with the time it saves estimated from the measurement; a suggestion that names no specific
change fails the run.

Story US-03 · Decisions D1, D9, D13, D23.

## IN scope
- One suggestion per cause, naming a rule line, a pipeline stage, a standing grant or a skill.
- The estimate, citing the measurement it came from.
- The drill, branching 5 Whys, stopping at the first answer naming a change the developer controls (D23).
- Each finding a contributing cause, never a root cause, in the line form *system — how it cost time — the
  change* (D13).
- Fixture: a suggestion such as "improve CI" fails the run (AC3.1).

## OUT of scope
- Ordering, routing and measures (slice 04).

## Learning hypothesis
- **Disproves** "a specific-change test can be stated so a reviewer agrees with it" if the developer
  calls any passing suggestion from the dogfood vague.

## Acceptance criteria
AC3.1–AC3.2 in `feature-delta.md`.

## Dependencies
Slice 02.

## Effort estimate
≤1 day.

## Production data
The causes slice 02 found.

## Dogfood moment
Compare each suggestion with issue 77's candidate route for the same cause.
