# Self-test — red-team-prose

These fixtures are the acceptance and regression gate for `../SKILL.md`, and
`tests/test_prose_editor_fixtures.py` drives them structurally. Whether a report ranks and tags a
finding correctly is not automatable, so the fixtures are model-driven: a run follows the skill on
each fixture's draft, answers Step 6 as `approval` says, and is judged against its `expected.md` and
`must_not`. The driver checks what a machine can:

- each manifest is well formed, and its inputs exist;
- its draft holds every kind of span its `spans` names, and each span has that kind's shape;
- one fixture drops the Oxford comma every time;
- each fixture states the Step 6 answer;
- no fixture hands the run its own rewrite;
- this table registers every fixture.

**Manifest scheme:** `fixture_id`, `situation`, `inputs`, `arguments`, `approval`, `house_style`
(optional), `spans`, `expected_guard`, `must_not`, and `why_this_fixture_exists`.

**Spans:** the report must flag `missing_and` and `missing_or`, and must leave `correct`, `pair`,
`quoted`, `code`, and `semicolons` alone. Every draft was written for its fixture.

| Fixture | Pins |
|---|---|
| `01-series-missing-the-comma` | Each comma-less series is an `[auto-applicable]` `[clarity]` finding, and Step 6 adds the comma; a pair, a quoted example, code, and a semicolon series are not findings |
| `02-a-house-style-that-drops-it` | Neither ai-eos's house style nor eos's tone suppresses a finding in a document that drops the comma every time |
