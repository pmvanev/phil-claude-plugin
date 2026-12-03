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
RED_TEAM_FIXTURES = sorted((ROOT / "skills" / "red-team-prose" / "self-test").glob("*/manifest.json"))

# Each kind of span an Oxford-comma draft must hold, and the shape that proves it is that kind.
COMMA_LESS_AND = re.compile(r"\w, [^,;]+? and ")
COMMA_LESS_OR = re.compile(r"\w, [^,;]+? or ")
SERIES_WITH_COMMA = re.compile(r"\w, [^,;.]+, (and|or) ")
SPAN_KINDS = {
    "missing_and": lambda s: bool(COMMA_LESS_AND.search(s)),
    "missing_or": lambda s: bool(COMMA_LESS_OR.search(s)),
    "correct": lambda s: ", and " in s or ", or " in s,
    "pair": lambda s: "," not in s and (" and " in s or " or " in s),
    "quoted": lambda s: bool(COMMA_LESS_AND.search(s) or COMMA_LESS_OR.search(s)),
    "code": lambda s: bool(COMMA_LESS_AND.search(s) or COMMA_LESS_OR.search(s)),
    "semicolons": lambda s: s.count(";") >= 2,
}

EVERY_KIND = {"missing_and", "missing_or", "correct", "pair", "quoted", "code", "semicolons"}
EVERY_KIND_BUT_CORRECT = {"missing_and", "missing_or", "pair", "quoted", "code", "semicolons"}

# One row per fixture: the span kinds its draft must hold. A draft that drops the comma every time
# holds no correct series, so its row names every kind but that one.
SPAN_ROWS = [
    ("eos/01-series-missing-the-comma", EVERY_KIND),
    ("eos/02-a-house-style-that-drops-it", EVERY_KIND_BUT_CORRECT),
    ("red-team-prose/01-series-missing-the-comma", EVERY_KIND),
    ("red-team-prose/02-a-house-style-that-drops-it", EVERY_KIND_BUT_CORRECT),
]
HOUSE_STYLE = [name for name, kinds in SPAN_ROWS if kinds == EVERY_KIND_BUT_CORRECT]


def _m(path):
    return json.loads(path.read_text())


def _id(path):
    return f"{path.parent.parent.parent.name}/{path.parent.name}"


def _manifest(name):
    skill, fixture = name.split("/")
    return ROOT / "skills" / skill / "self-test" / fixture / "manifest.json"


def _draft(manifest):
    return (manifest.parent / _m(manifest)["inputs"][0]).read_text()


def _spans(kind=None):
    """Every (fixture, kind, span) the manifests name, as pytest params with the span in the id.

    Runs at collection, so a manifest without `spans` yields no params rather than aborting the
    session; `test_a_manifest_holds_every_required_key` then fails naming the fixture and the key."""
    return [pytest.param(m, k, s, id=f"{_id(m)}:{k}:{s[:30]}")
            for m in FIXTURES for k, spans in _m(m).get("spans", {}).items() for s in spans
            if kind in (None, k)]


REQUIRED_KEYS = ("fixture_id", "situation", "inputs", "arguments", "spans", "expected_guard", "must_not",
                 "why_this_fixture_exists")
REWRITE_KEYS = ("candidates", "suggestions", "expected_output", "rewrite")


def _per_fixture(values):
    """Every (fixture, value) pair, as pytest params whose id names both."""
    return [pytest.param(m, v, id=f"{_id(m)}:{v}") for m in FIXTURES for v in values]


def _inputs():
    """Every (fixture, input) pair the manifests name, as pytest params whose id names both."""
    return [pytest.param(m, name, id=f"{_id(m)}:{name}") for m in FIXTURES for name in _m(m).get("inputs", [])]


@pytest.mark.parametrize("skill", SKILLS)
def test_each_skill_has_fixtures(skill):
    assert list((ROOT / "skills" / skill / "self-test").glob("*/manifest.json")), f"{skill} has no fixture"


def test_every_fixture_has_a_span_row():
    assert {_id(m) for m in FIXTURES} == {name for name, _ in SPAN_ROWS}


@pytest.mark.parametrize("manifest,key", _per_fixture(REQUIRED_KEYS))
def test_a_manifest_holds_every_required_key(manifest, key):
    assert _m(manifest).get(key), f"{_id(manifest)} lacks {key}"


@pytest.mark.parametrize("manifest", FIXTURES, ids=_id)
def test_a_fixture_has_an_expected_file(manifest):
    assert (manifest.parent / "expected.md").exists(), f"{_id(manifest)} has no expected.md"


@pytest.mark.parametrize("manifest,name", _inputs())
def test_every_input_a_fixture_names_is_present(manifest, name):
    assert (manifest.parent / name).exists(), f"{_id(manifest)} names a missing input {name}"


@pytest.mark.parametrize("manifest,key", _per_fixture(REWRITE_KEYS))
def test_a_fixture_supplies_inputs_never_the_rewrite(manifest, key):
    assert key not in _m(manifest), f"{_id(manifest)} hands the run its own rewrite under {key}"


@pytest.mark.parametrize("name,required", SPAN_ROWS, ids=[name for name, _ in SPAN_ROWS])
def test_the_manifest_names_every_span_kind_its_draft_must_hold(name, required):
    named = set(_m(_manifest(name)).get("spans", {}))
    assert required <= named, f"{name} lacks {required - named}"


@pytest.mark.parametrize("manifest,kind,span", _spans())
def test_every_span_appears_in_the_draft(manifest, kind, span):
    assert span in _draft(manifest), f"{kind} span {span!r} is not in the draft"


@pytest.mark.parametrize("manifest,kind,span", _spans())
def test_every_span_has_its_kinds_shape(manifest, kind, span):
    assert SPAN_KINDS[kind](span), f"{span!r} is not a {kind} span"


@pytest.mark.parametrize("manifest,kind,span", _spans("code"))
def test_every_code_span_sits_inside_backticks(manifest, kind, span):
    assert f"`{span}`" in _draft(manifest), f"code span {span!r} is not inside backticks"


@pytest.mark.parametrize("manifest,kind,span", _spans("quoted"))
def test_every_quoted_span_sits_inside_quotation_marks(manifest, kind, span):
    assert f'"{span}"' in _draft(manifest), f"quoted span {span!r} is not inside quotation marks"


@pytest.mark.parametrize("skill", SKILLS)
def test_one_fixture_per_skill_drops_the_oxford_comma_every_time(skill):
    """A document whose house style drops the comma must still have every series flagged."""
    assert any(name.startswith(f"{skill}/") for name in HOUSE_STYLE), \
        f"{skill} has no fixture whose draft drops the comma every time"


@pytest.mark.parametrize("name", HOUSE_STYLE)
def test_a_house_style_fixture_declares_its_house_style(name):
    assert _m(_manifest(name)).get("house_style"), f"{name} drops the comma every time but does not say so"


@pytest.mark.parametrize("name", HOUSE_STYLE)
def test_a_house_style_fixture_names_no_correct_series(name):
    assert "correct" not in _m(_manifest(name))["spans"]


@pytest.mark.parametrize("name", HOUSE_STYLE)
def test_a_house_style_fixture_names_at_least_three_series_missing_the_comma(name):
    spans = _m(_manifest(name))["spans"]
    assert len(spans["missing_and"]) + len(spans["missing_or"]) >= 3


@pytest.mark.parametrize("name", HOUSE_STYLE)
def test_a_house_style_draft_holds_no_series_with_the_comma(name):
    """Quoted examples and code are exempt from the rule, so they are struck before the search."""
    prose = re.sub(r'"[^"]*"|`[^`]*`', " ", _draft(_manifest(name)))
    found = SERIES_WITH_COMMA.search(prose)
    assert found is None, f"{name}'s draft holds a series with the comma: {found.group(0)!r}"


@pytest.mark.parametrize("manifest", RED_TEAM_FIXTURES, ids=_id)
def test_red_team_fixtures_say_whether_step_6_was_approved(manifest):
    assert _m(manifest).get("approval") in {"yes", "no"}, f"{_id(manifest)} must state the Step 6 answer"


@pytest.mark.parametrize("skill", SKILLS)
def test_the_readme_registers_every_fixture_and_no_other(skill):
    self_test = ROOT / "skills" / skill / "self-test"
    rows = set(re.findall(r"^\| `([0-9]{2}-[a-z0-9-]+)` \|", (self_test / "README.md").read_text(), flags=re.M))
    dirs = {p.name for p in self_test.iterdir() if p.is_dir()}
    assert rows == dirs, f"README rows {rows} differ from fixture directories {dirs}"
