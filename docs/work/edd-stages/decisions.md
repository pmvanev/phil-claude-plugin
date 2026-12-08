# edd-stages — decisions

Card 150 (parent card 141). Started 2026-12-08.

## Goal

`skills/edd/SKILL.md` names card 141's stages in order, each with its owner, what it starts from,
what it hands on and its source; the flow line matches the stage list; it says which stages an engine
with its own review replaces, `phil:code` included; the command and skill descriptions name the
stages; four sections live in `references/`, each named where it is read.

**Metric:** `wc -w skills/edd/SKILL.md` below 4,000. **Before:** 4,745.

## Preservation contract

Prose: the developer's review of each wave's diff is the oracle. Backstops:
`tests/test_edd_skill.py`, left unchanged, and `python3 -m pytest -q` with
`scripts/check-invariants.py`. Baseline 2026-12-08: 4,848 passed, checks clean. The self-test
fixtures have no driver (issue 42); no rule changes, so their expected outcomes stand.

Every step keeps its `## STEP` heading, because the test locates sections by it. A moved passage
moves verbatim, and the section that owned it names its new file in a `Read ... before` sentence,
so the test's section reader still reaches it.

## Scope

- **In:** the trail layout to `references/document.md`; ADJUDICATE's challenge detail to
  `references/adjudicate.md`; FINDINGS' detail to `references/findings.md`; CLASSIFY's
  test-pattern discussion to `references/classify.md`; the Safety summary to
  `references/safety.md`; a stage table and per-stage banners; the flow line; the engine
  paragraph; both descriptions; a minor version bump.
- **Out:** any rule change; any test change; carving stages into skills (card 151).
- Goal, Context and Tracer have no step yet; they appear as rows marked not built yet (cards 143,
  136, 140), so their cards land inside a named stage. Developer confirmed 2026-12-08.

## Delegate and oracle

Non-test prose has no delegate: the human-approval diff gate directly, one commit per wave.

## What was done

- **Wave 1 (04caf5c).** The five passages moved verbatim; every removed line reappears in a reference
  file. Approved.
- **Wave 2 (dac9637).** The stage table, banners, flow line, engine paragraph and descriptions. To
  meet the word target, the self-test paragraph's fixture list gave way to a pointer at the README's
  table — outside the framed scope, named at review and approved.
- **Wave 3.** Version 1.48.0: main took 1.47.0 while this ran. The closing passes:
  `/phil:harden-instructions` cut a duplicated sentence from `adjudicate.md`;
  `plugin-dev:skill-reviewer` found three pointers whose triggers fired narrower than the text
  they guard, and they were widened; it also moved the Safety pointer before the steps, added
  separators before every banner, and marked `phil:code` as not selectable yet. Declined: its
  shorter description, which the developer had approved, and a semicolon splice in DOCUMENT that
  predates this card.

## Outcome

Goal met: 4,745 → 3,999 words (under 4,000). Preservation: `tests/test_edd_skill.py` unchanged and
green after every wave.
