# Slice 02 — Count the hidden waits

**Goal (one sentence):** the run adds the nWave execution log, the changes to `CLAUDE.md` and the
pipeline inside the span, planning-document sizes, and waits on the developer counted from session
transcripts, so it finds every cause issue 77 found.

Story US-02 · Decisions D3, D4, D14, D22.

## IN scope
- The nWave execution log, where the repo has one.
- `CLAUDE.md` and pipeline-file commits inside the span, as a cause: rules changed under the delivery.
- Planning-document sizes over the span.
- Steps that closed only on a schedule, from the log and the pipeline schedules.
- Transcripts in `~/.claude/projects/`, read on this machine, yielding durations and counts only (D4).
- No transcripts on this machine: the report says those waits went uncounted (AC2.3).
- Fixture: a transcript holding a distinctive phrase, which no output carries (AC2.2).

## OUT of scope
- Reading transcripts on another machine.
- Quoting any transcript, even on a yes (D4).

## Learning hypothesis
- **Disproves** "the six causes are recoverable from records" if the run over issue 77's feature misses
  any of them.
- **Confirms** it if it finds all six, with numbers near issue 77's.

## Acceptance criteria
AC2.1–AC2.3 in `feature-delta.md`.

## Dependencies
Slice 01.

## Effort estimate
≤1 day. Reference class: `autopilot`'s 2026-11-05 transcript measurement, done by hand.

## Production data
The feature behind issue 77, and this machine's transcripts for its worktrees.

## Dogfood moment
Run it over the feature behind issue 77 and compare each cause with issue 77's list. Commit counts only
(D22).
