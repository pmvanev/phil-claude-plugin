# Slice 02 — Count the hidden waits

**Goal (one sentence):** the run adds the nWave execution log, the changes to `CLAUDE.md` and the
pipeline inside the span, planning-document sizes, and waits on the developer counted from session
transcripts, so it finds every cause issue 77 found.

Story US-02 · Decisions D3, D4, D14, D22.

## IN scope
- The nWave execution log, where the repo has one.
- `CLAUDE.md` and pipeline-file commits inside the span, as a cause: rules changed under the delivery.
- Planning-document sizes over the span.
- Steps that closed only on a schedule, from the log and the pipeline schedules. *Measured as roadmap
  phases left open while later phases ran (D29), which replaced D26's schedule match.*
- Transcripts in `~/.claude/projects/`, read on this machine, yielding durations and counts only (D4).
- No transcripts on this machine: the report says those waits went uncounted (AC2.3).
- Fixture: a transcript holding a distinctive phrase, which no output carries (AC2.2).

- **Found by slice 01's dogfood (2026-12-04, counts only, D22):**
  - A card span over-includes where merge requests cite the feature card as context. On the feature behind
    issue 77, GitLab's related merge requests returned 93, across a 961 h span, against issue 77's 8 slice
    merges over 8 days. Narrow what joins a card, or add a dated span (`--from`/`--to`).
  - The title rule found 3 fix-ups against issue 77's ~25, because that repo names a fix after its bug's
    card. Count a merge as a fix-up when it closes or cites a card labelled as a bug, or when it lands on
    a file a slice merge changed days earlier.
  - Failed pipelines showed: 30 of 245 runs, 7.7 h. Telling where production found the bugs (cause 1)
    needs the main-branch and deploy pipelines told apart.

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
