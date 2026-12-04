# Slice 04 — Plan the fixes

**Goal (one sentence):** the fixes become a plan ordered by time saved against effort, sequenced where
one depends on another, each step routed by the repo's table or the plugin's default and carrying the
measure the next retrospective reads.

Story US-04 · Decisions D5, D6, D10, D12, D20.

## IN scope
- Ordering by time saved against effort; sequencing dependent steps.
- Routing by the repo's own table where it has one, else the plugin's (D20).
- A measure per step (D10).
- A cause already open on the board, planned as joining that card (D12).
- A step whose fix belongs to another repo, naming that repo (D5, D6).
- Fixtures: every step carries a route and a measure (AC4.1); an open matching card is joined (AC4.2).

## OUT of scope
- Any write (slice 05).

## Learning hypothesis
- **Disproves** "the plugin's table routes another repo's causes well" if the developer re-routes more
  than one step of the dogfood plan.

## Acceptance criteria
AC4.1–AC4.3 in `feature-delta.md`.

## Dependencies
Slice 03.

## Effort estimate
≤1 day.

## Production data
The feature behind issue 77, whose causes route both into its own repo and into this plugin.

## Dogfood moment
Compare the plan with the routes issue 77 records.
