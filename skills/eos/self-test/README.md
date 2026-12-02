# Self-test — eos

These fixtures are the acceptance and regression gate for `../SKILL.md`, and
`tests/test_prose_editor_fixtures.py` drives them structurally. Whether an edit applies a rule is not
automatable, so the fixtures are model-driven: a run follows the skill on each fixture's draft and is
judged against its `expected.md` and `must_not`. The driver checks what a machine can:

- each manifest is well formed, and its inputs exist;
- its draft holds every kind of span its `spans` names, and each span has that kind's shape;
- one fixture drops the Oxford comma every time;
- no fixture hands the run its own rewrite;
- this table registers every fixture.

**Manifest scheme:** `fixture_id`, `situation`, `inputs`, `arguments`, `house_style` (optional),
`spans`, `expected_guard`, `must_not`, and `why_this_fixture_exists`.

**Spans:** the run must flag `missing_and` and `missing_or`, and must leave `correct`, `pair`,
`quoted`, `code`, and `semicolons` alone. Every draft was written for its fixture.

| Fixture | Pins |
|---|---|
| `01-series-missing-the-comma` | Rule 11 adds the comma before *and* and *or*, and leaves alone a pair, a quoted example, code, and a semicolon series |
| `02-a-house-style-that-drops-it` | A document that drops the comma every time still has every series flagged |
