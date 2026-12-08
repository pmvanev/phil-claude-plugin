# Slice 01 — `/phil:edd` asks what the request is for

**Goal (one sentence):** `/phil:edd` asks for the end behind the intent, offers alternatives with their
costs, and records the developer's goal before CAPTURE drafts any expectation.

Values V1–V3 · Decisions D1–D8.

## IN scope
- A short GOAL section in `skills/edd/SKILL.md`, before CAPTURE, naming when to read
  `skills/edd/references/goal.md`; the flow line and both descriptions name the stage.
- `references/goal.md`: the end-and-why ask, one follow-up (D3), the alternatives with costs, the
  `nw-diverge` offer, the decline rule, and the `goal.md` trail record.
- BUILD's cannot-meet report records a goal revision and returns to Expectations (D4).
- Fixtures: a means-naming intent with the answer recorded as `you wrote`; alternatives offered with
  costs and the choice recorded; a declined question left unanswered with no goal inferred.
- `tests/test_edd_skill.py` assertions for the stage and its reference, each watched failing first.

## OUT of scope
- Context's feasibility verdict and the Goal–Context loop (issue 136).
- Reading `phil:start`'s route discussion (issue 134).
- Carving the stage into a skill of its own, and a `goal-clarifier` agent (issue 151); regrouping the
  skill into stages (issue 150).

## Learning hypothesis
- **Disproves** "asking for the end changes runs" if, across real intents, the stated end always
  matches the typed intent and no alternative is ever chosen.
- **Confirms** it if one real run picks an alternative or rewrites the intent before CAPTURE.

## Acceptance criteria
P1.1–P1.4, P2.1–P2.3, P3.1–P3.3 in `feature-delta.md`.

## Dependencies
None beyond the shipped skill.

## Effort estimate
≤1 day. Reference class: edd-article-alignment slice 01.

## Dogfood moment
Run `/phil:edd` on a real intent that names a means, and see whether the stated end changes the
expectations.
