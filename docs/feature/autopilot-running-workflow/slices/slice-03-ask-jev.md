# Slice 03 — Ask Jev before answering

**Goal (one sentence):** on a bare run carrying the session's workflow, autopilot asks Jev, through
nWave's client, whether each question it would answer needs the developer and which option fits, takes
Jev's answer only where the written bands allow, and decides alone whenever Jev is refused, missing or
failing.

Story 3 · Decisions D27, D32–D34, D37.

## IN scope
- `skills/autopilot/references/jev.md`, the line in `session-workflow.md` that reads it, an invariant
  and three report tokens in `skills/autopilot/SKILL.md`, and the `python3` grant in
  `commands/autopilot.md`.
- Fixtures for AC3.1–AC3.5, D34's blocker and D37's missing client, one on a GitLab forge line.

## OUT of scope
- A run given a card in its argument: it never consults Jev.
- Calibrating the bands' numbers against later outcomes.

## Learning hypothesis
- **Disproves** "Jev's judgment improves the run's answers" if, over dogfood runs, the answers Jev
  changed are reversed by the developer more often than the run's own recommendations.
- **Confirms** it if the developer reverses fewer of them, and Jev's blockers name questions the
  developer agrees needed them.

## Acceptance criteria
AC3.1–AC3.5 in `feature-delta.md`.

## Dependencies
Slices 01 and 02, merged as pull requests 160 and 161; nWave's `nw-typesafe-system-one` skill.

## Effort estimate
Under a day. Reference class: slice 02, plus one new reference file.
