# Slice 01 — Discuss the route

**Goal (one sentence):** `/phil:start`'s ROUTE weighs the installed routes that fit the card,
recommends one and names the runner-up, flags a route that stacks two review loops, and launches only
the route the developer names.

Promises P1–P9 · Decisions D1–D13 · Issue 134.

## IN scope
- `skills/start/references/route.md`: the candidates, the tipping factors, the recommendation and
  runner-up, the discussion, the known stacks, and rules 2 and 3 kept as written for `phil:autopilot`.
- `skills/start/SKILL.md`: ROUTE's outline and the `ROUTE-OVERRIDDEN` and `NOT-LAUNCHED` wording.
- Self-test fixtures for P1–P9, and revisions to fixtures 07, 08, 09, 11 and 18.

## OUT of scope
- `phil:autopilot` (D7).
- Recording the route on the card (S1).
- Any step before ROUTE.

## Learning hypothesis
- **Disproves** "a weighed discussion changes the route a developer takes" if, across the next five
  `/phil:start` runs, the developer always takes the recommendation without a question.
- **Confirms** it if at least one run ends in `ROUTE-OVERRIDDEN` or a stack flag that changes the
  launch.

## Acceptance criteria
P1–P9 in `feature-delta.md`.

## Dependencies
`skills/shared/decision-request.md`, for the ask's ceiling and the two-ask cap.

## Effort estimate
Under a day. Reference class: `/phil:start` slice 01, whose ROUTE this rewrites.

## Dogfood moment
Run `/phil:start` on the next card in Todo and read the discussion before naming a route.
