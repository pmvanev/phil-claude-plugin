# Slice 02 — Carry it with no card

**Goal (one sentence):** `/phil:autopilot` with no card, typed into a session mid-workflow that settled
no card, carries the workflow on without claiming or filing one, and puts every answer it gave, with
its reason, in its report and the `/phil:handoff` snapshot.

Story 2 · Decisions D25, D26, D29.

## IN scope
- *The card* and RECORD in `skills/autopilot/references/session-workflow.md`, the matching lines of
  `skills/autopilot/SKILL.md`, and the no-argument and landing lines of `commands/autopilot.md`.
- A `NO CARD:` line, a `DECIDED:` list in the report, and the `NO-CARD` report token.
- Fixtures for AC2.1–AC2.3, one on a GitLab forge line and one ending at a blocker.

## OUT of scope
- Jev (slice 03).
- A bare run with neither a running workflow nor a card, which still asks which card (D14).

## Learning hypothesis
- **Disproves** "the report and the snapshot hold the answers well enough without a card" if a
  developer back at the keyboard cannot tell from the snapshot what the run decided in their place.
- **Confirms** it if they can name each answer and its reason from the snapshot alone.

## Acceptance criteria
AC2.1–AC2.3 in `feature-delta.md`.

## Dependencies
Slice 01, merged as pull request 160.

## Effort estimate
Under half a day. Reference class: slice 01, a change to the front of the run; this one removes steps
rather than adding them.
