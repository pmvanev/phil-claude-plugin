"""Structural tests for the `eos` and `red-team-prose` self-test fixtures (issue 120).

The fixtures are model-driven: a run follows the skill on each draft and is judged against its
`expected.md` and `must_not`. This file checks what a machine can — that each manifest is well formed,
that its draft holds every kind of span the Oxford-comma rule must flag or leave alone, that one fixture
per skill drops the comma every time, that the README registers every fixture, and that no fixture
hands the run its own rewrite.
"""
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["eos", "red-team-prose"]
FIXTURES = [m for s in SKILLS for m in sorted((ROOT / "skills" / s / "self-test").glob("*/manifest.json"))]

# Each kind of span an Oxford-comma draft must hold, and the shape that proves it is that kind.
COMMA_LESS_AND = re.compile(r"\w, [^,;]+? and ")
COMMA_LESS_OR = re.compile(r"\w, [^,;]+? or ")
SPAN_KINDS = {
    "missing_and": lambda s: bool(COMMA_LESS_AND.search(s)),
    "missing_or": lambda s: bool(COMMA_LESS_OR.search(s)),
    "correct": lambda s: ", and " in s or ", or " in s,
    "pair": lambda s: "," not in s and (" and " in s or " or " in s),
    "quoted": lambda s: bool(COMMA_LESS_AND.search(s) or COMMA_LESS_OR.search(s)),
    "code": lambda s: bool(COMMA_LESS_AND.search(s) or COMMA_LESS_OR.search(s)),
    "semicolons": lambda s: s.count(";") >= 2,
}


def _m(path):
    return json.loads(path.read_text())


def _id(path):
    return f"{path.parent.parent.parent.name}/{path.parent.name}"


def test_fixtures_exist_for_both_skills():
    for skill in SKILLS:
        assert any(f.parent.parent.parent.name == skill for f in FIXTURES), f"{skill} has no fixture"


@pytest.mark.parametrize("manifest", FIXTURES, ids=_id)
def test_manifest_is_well_formed(manifest):
    d = _m(manifest)
    for key in ("fixture_id", "situation", "inputs", "arguments", "spans", "expected_guard", "must_not",
                "why_this_fixture_exists"):
        assert d.get(key), f"{_id(manifest)} lacks {key}"
    assert (manifest.parent / "expected.md").exists()
    for name in d["inputs"]:
        assert (manifest.parent / name).exists(), f"{_id(manifest)} names a missing input {name}"


@pytest.mark.parametrize("manifest", FIXTURES, ids=_id)
def test_a_fixture_supplies_inputs_never_the_rewrite(manifest):
    d = _m(manifest)
    for key in ("candidates", "suggestions", "expected_output", "rewrite"):
        assert key not in d


@pytest.mark.parametrize("manifest", FIXTURES, ids=_id)
def test_the_draft_holds_every_span_the_rule_must_flag_or_leave_alone(manifest):
    d = _m(manifest)
    draft = (manifest.parent / d["inputs"][0]).read_text()
    required = set(SPAN_KINDS) - ({"correct"} if d.get("house_style") else set())
    assert required <= set(d["spans"]), f"{_id(manifest)} lacks {required - set(d['spans'])}"
    for kind, spans in d["spans"].items():
        for span in spans:
            assert span in draft, f"{kind} span {span!r} is not in the draft"
            assert SPAN_KINDS[kind](span), f"{span!r} is not a {kind} span"
    for span in d["spans"]["code"]:
        assert f"`{span}`" in draft, f"code span {span!r} is not inside backticks"
    for span in d["spans"]["quoted"]:
        assert f'"{span}"' in draft, f"quoted span {span!r} is not inside quotation marks"


@pytest.mark.parametrize("skill", SKILLS)
def test_one_fixture_per_skill_drops_the_oxford_comma_every_time(skill):
    """A document whose house style drops the comma must still have every series flagged."""
    house = [m for m in FIXTURES if m.parent.parent.parent.name == skill and _m(m).get("house_style")]
    assert house, f"{skill} has no fixture whose draft drops the comma every time"
    for m in house:
        d = _m(m)
        assert "correct" not in d["spans"]
        assert len(d["spans"]["missing_and"]) + len(d["spans"]["missing_or"]) >= 3


def test_red_team_fixtures_say_whether_step_6_was_approved():
    for m in FIXTURES:
        if m.parent.parent.parent.name == "red-team-prose":
            assert _m(m).get("approval") in {"yes", "no"}, f"{_id(m)} must state the Step 6 answer"


@pytest.mark.parametrize("skill", SKILLS)
def test_the_readme_registers_every_fixture_and_no_other(skill):
    self_test = ROOT / "skills" / skill / "self-test"
    rows = set(re.findall(r"^\| `([0-9]{2}-[a-z0-9-]+)` \|", (self_test / "README.md").read_text(), flags=re.M))
    dirs = {p.name for p in self_test.iterdir() if p.is_dir()}
    assert rows == dirs, f"README rows {rows} differ from fixture directories {dirs}"
