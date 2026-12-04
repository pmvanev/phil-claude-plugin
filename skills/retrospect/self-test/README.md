# retrospect — Self-Test

Every failure these fixtures pin is silent: a cause printed without the command behind it reads as well as
one printed with it, and a name in a cause line reads as a finding. Each fixture hands the measuring script
a record file and names what its report must and must not hold. `tests/test_retrospect_measure.py` drives
every one; run it whenever `skills/retrospect/SKILL.md`, its `scripts/` or `commands/retrospect.md`
changes.

All records are synthetic, card 7 on an invented `acme/widgets` (D22): no fixture carries a record from a
real repo.

## What the fixtures pin

| Fixture | Situation | Expected outcome |
|---|---|---|
| `01-every-cause-carries-evidence/` | a GitHub card with two merges, one a fix-up, and two failed pipelines | five causes ranked by measured hours, each with its numbers and the commands that read them; the report ends with its limits (AC1.1, AC1.2, AC1.3) |
| `02-no-person-or-session/` | the same card on GitLab, its records carrying a name, a handle and an address | none of the three printed, and no cause names a session (AC1.6) |
| `03-a-cause-without-a-command/` | fixture 01 with the pipeline reads' commands removed | `MISSING-EVIDENCE`, exit 4, and no report (AC1.1) |

`FORGE-ERROR`, `NOTHING-RECORDED`, `SCRIPT-ERROR`, `USAGE`, the days span, an open card and pipelines
outside the span are pinned by tests in `tests/test_retrospect_measure.py`, not by fixtures here.

## Layout

Each fixture holds `records.json`, the record form `retrospect-measure.py --dump` prints, and
`manifest.json`: what it pins, the `now` it runs at, the exit code it expects, and the lines its output
must and must not contain.

## How to drive one by hand

```
python3 -I skills/retrospect/scripts/retrospect-measure.py records <fixture>/records.json --now <manifest now>
```
