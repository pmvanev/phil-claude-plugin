# phil:edd regrouped into stages — 2026-12-08

Card 150, under card 141. Structure only: no rule changed.

## What changed

- `skills/edd/SKILL.md` names card 141's twelve stages, in order, in a table giving each one's steps,
  owner, what it starts from, what it hands on, and whether Laforgia's article or this plugin
  supplies it. Goal, Context and Tracer have no step yet and read *not built yet*, so the cards that
  build them land inside a named stage.
- The flow line reads by stage, and a banner above each stage's first step marks where it begins.
- A paragraph says which stages an engine with its own review replaces: nwave and `phil:work` replace
  none; `phil:code`, planned, would replace Tracer, expand Build, supply Evidence and Review, narrow
  Stabilize and skip Repair.
- Both descriptions name the built stages.
- Five passages moved verbatim into `references/`: the trail layout into `document.md`, and
  CLASSIFY's test patterns, ADJUDICATE's challenge detail, FINDINGS' answer detail and the Safety
  summary into new `classify.md`, `adjudicate.md`, `findings.md` and `safety.md`. Each step that lost
  text names its file in a read-before sentence; the skill review widened three of those triggers so
  each fires wherever the moved text applies. The Safety pointer now sits before the steps.
- The self-test paragraph points at the fixture table in `self-test/README.md` instead of repeating it.

## Goal outcome

`SKILL.md` words: 4,745 → 3,999 (target: under 4,000). Met.

## Preservation

`tests/test_edd_skill.py`, unchanged, passed all 114 tests after every wave; the full suite and
`scripts/check-invariants.py` stayed green. The self-test fixtures have no driver (issue 42); no rule
changed, so their expected outcomes stand. The developer approved each wave's diff.
