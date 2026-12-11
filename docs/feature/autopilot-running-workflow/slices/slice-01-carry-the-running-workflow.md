# Slice 01 — Carry the running workflow

**Goal (one sentence):** `/phil:autopilot` with no card, typed into a session mid-workflow, names the
workflow and its next stage from the session, carries it on, answers its questions in the
developer's place, records each answer, and ends through `/phil:handoff`.

Story 1 · Decisions D24, D26, D28–D31.

## IN scope
- The *Inputs*, *Asking* and PATH sections of `skills/autopilot/SKILL.md`, and the no-argument line of
  `commands/autopilot.md`.
- A `RUNNING:` line in the report and the path comment.
- Fixtures for AC1.1–AC1.9, AC1.3a and AC1.3b, one on a GitLab forge line.

## OUT of scope
- A session with no card (slice 02) and Jev (slice 03).
- P2 and P3 until the developer answers them.

## Learning hypothesis
- **Disproves** "the session shows which workflow runs and where" if a dogfood run mid-nWave or
  mid-edd names the wrong workflow or stage.
- **Confirms** it if a bare run typed mid-edd names edd and the stage the developer would name.

## Acceptance criteria
AC1.1–AC1.9, AC1.3a and AC1.3b in `feature-delta.md`.

## Dependencies
None; autopilot and its bare run (issue 118) have shipped.

## Effort estimate
≤1 day. Reference class: issue 118's slice, a change to the front of the run and its record.
