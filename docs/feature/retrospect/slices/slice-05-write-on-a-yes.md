# Slice 05 — Write on a yes

**Goal (one sentence):** the run presents the whole plan, asks once, and writes only each approved
`CLAUDE.md` note, skill fold, card or joining comment, cards at the position the plan gives them, on the
owning repo's board where it records one.

Story US-05 · Decisions D5, D6, D11, D12, D16, D17, D20.

## IN scope
- The approval ask, following the decision-request standard (D17).
- Each write only on a yes (D11), read back.
- A joining comment on an open card instead of a new card (D12).
- A card for another repo on that repo's board where its `CLAUDE.md` records one (D5); otherwise
  printed, with nothing written there (D6).
- A cause matching a defect recorded once becomes a check (*found twice*, D20).
- Board prose meets `rules/writing.md`; a fixture fails without the citation (D16).
- Fixtures: a declined plan writes nothing (AC5.1); the citation fixture (AC5.4).

## OUT of scope
- Working any fix.

## Learning hypothesis
- **Disproves** "a filed card carries enough to act on" if a teammate cannot start one of the dogfood's
  cards without asking.

## Acceptance criteria
AC5.1–AC5.4 in `feature-delta.md`.

## Dependencies
Slice 04.

## Effort estimate
≤1 day. Reference class: `groom-set`, each irreversible write behind its own question.

## Production data
This plugin's board, and the measured repo's.

## Dogfood moment
Run it over issue 89's span here, approving a subset, and check that nothing unapproved landed.
