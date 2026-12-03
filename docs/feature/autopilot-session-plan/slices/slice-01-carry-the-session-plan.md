# Slice 01 — Carry the session's plan

**Goal (one sentence):** `/phil:autopilot` with no card in its argument takes the card and plan the
developer approved in the session, prints them, records them on the card, and carries them; with no
such plan, it asks which card, as it does today.

Story 1 · Decisions D14–D23.

## IN scope
- The *Inputs* and *Asking* sections of `skills/autopilot/SKILL.md`, and the no-argument line of
  `commands/autopilot.md`.
- The `FROM SESSION` line in the report and in the path comment (`references/record.md`).
- Fixtures for AC1.1–AC1.7 and AC1.9–AC1.12, one on a GitLab forge line, and AC1.8's test in
  `tests/test_autopilot_fixtures.py`, watched red first.

## OUT of scope
- S1 and S2.
- O2, a plan the developer typed, until the developer answers it.

## Learning hypothesis
- **Disproves** "an approved plan can be recognized from the session alone" if a dogfood run, after an
  approved plan, still asks which card, or takes a card the developer did not approve.
- **Confirms** it if a bare run after this card's own approved plan names issue 118 and quotes the
  approval.

## Acceptance criteria
AC1.1–AC1.12 in `feature-delta.md`.

## Dependencies
None; autopilot has shipped.

## Effort estimate
≤1 day. Reference class: autopilot slice 01, a change to the front of the run and its record.

## Production data
This session: the developer approved the route for issue 118 before discovery began.
