# Slice 01 — Measure from the forge

**Goal (one sentence):** `/phil:retrospect <span>` reads git and the forge over a card, a feature or the
last N days, and prints touch time against wait time and the causes ranked by time lost, each with its
numbers and the command that reproduces them, ending with its limits and writing nothing.

Story US-01 · Decisions D1, D2, D8, D13, D14, D15, D18, D21, D22.

## IN scope
- `commands/retrospect.md` (`mutates: true`, D18) and `skills/retrospect/SKILL.md`.
- The three span forms (D2).
- Records: commits and their timing, merged pull or merge requests and the fix-ups after each, pipeline
  durations and failure rates, the card's timeline.
- Touch time against wait time, framed as the research precursor decides (D1).
- Wall-clock hours, said so in the limits (D21).
- GitHub and GitLab, every `glab` call naming its host (D15).
- Fixtures, on synthetic data only (D22): every cause carries its numbers and a reproducing command
  (AC1.1); no cause names a person or a session (AC1.6).

## OUT of scope
- Transcripts, the nWave log, rule and pipeline churn, document sizes (slice 02).
- Suggestions, plans and writes (slices 03 to 05).

## Learning hypothesis
- **Disproves** "the forge alone shows where the time went" if, on the feature behind issue 77, the
  forge records show fewer than two of its six causes.
- **Confirms** it if they show production finding the bugs and a full bugfix flow per fix.

## Acceptance criteria
AC1.1–AC1.6 in `feature-delta.md`.

## Dependencies
The research precursor (D1).

## Effort estimate
≤1 day. Reference class: `board-snapshot`, a read-only report over forge queries on both forges.

## Production data
This repo's GitHub history for issue 89's span; the GitLab feature behind issue 77.

## Dogfood moment
The same day, run it on issue 89 here and on the feature behind issue 77.
