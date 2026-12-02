"""Structural tests for the humanize-technical-prose self-test fixtures.

Model-driven by design: whether a rewrite reads as its author's is not automatable here, and this file
does not pretend otherwise. What it checks is that each fixture is well formed, names outcomes the skill
defines, carries the inputs it claims, and that every outcome the skill defines has a fixture.

The outcome vocabulary is read from the skill's own `## Outcomes` tables, so a token added to the skill
without a fixture, or used by a fixture without a definition, fails here.
"""
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "humanize-technical-prose"
SKILL = SKILL_DIR / "SKILL.md"
FIXTURES = sorted((SKILL_DIR / "self-test").glob("*/manifest.json"))
SLICES = {1, 2, 3, 4}


def _outcome_tables():
    section = SKILL.read_text().split("## Outcomes", 1)[1].split("\n## ", 1)[0]
    terminal, lines, current = set(), set(), None
    for row in section.splitlines():
        if row.startswith("| Terminal"):
            current = terminal
        elif row.startswith("| Report line"):
            current = lines
        else:
            m = re.match(r"\| `([A-Z-]+)` \|", row)
            if m and current is not None:
                current.add(m.group(1))
    return terminal, lines


TERMINAL, REPORT_LINES = _outcome_tables()


def _m(path):
    return json.loads(path.read_text())


def test_the_outcome_tables_parse():
    """An empty parse would make every test below vacuously true."""
    assert {"WROTE", "REFUSED-UNCOMMITTED"} <= TERMINAL
    assert "TELLS-LEFT" in REPORT_LINES


def test_fixtures_exist():
    assert len(FIXTURES) >= 24, f"expected the twenty-four fixtures of slices 01-04 and issue 120, found {len(FIXTURES)}"


def test_every_slice_has_fixtures():
    assert {_m(m)["slice"] for m in FIXTURES} == SLICES


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_manifest_is_well_formed(manifest):
    d = _m(manifest)
    for key in ("fixture_id", "situation", "why_this_fixture_exists", "must_not", "inputs"):
        assert d.get(key), f"{manifest.parent.name} lacks {key}"
    assert d.get("slice") in SLICES
    assert (manifest.parent / "expected.md").exists()


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_every_input_the_fixture_names_is_present(manifest):
    for name in _m(manifest)["inputs"]:
        assert (manifest.parent / name).exists(), f"{manifest.parent.name} names a missing input {name}"


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_exactly_one_terminal_outcome_the_skill_defines(manifest):
    d = _m(manifest)
    assert len(d["expected_decision"]) == 1
    assert d["expected_decision"][0] in TERMINAL, f"{d['expected_decision'][0]} is not defined"


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_report_lines_are_ones_the_skill_defines(manifest):
    for line in _m(manifest).get("expected_report_lines", []):
        assert line in REPORT_LINES, f"{line} is not a report line"


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_fixture_supplies_inputs_never_the_rewrite(manifest):
    """The expected rewrite is the run's to produce; handing it over turns the fixture into a copy test."""
    d = _m(manifest)
    for key in ("candidates", "suggestions", "expected_output", "rewrite"):
        assert key not in d


def test_every_outcome_has_a_fixture():
    covered_terminal = {_m(m)["expected_decision"][0] for m in FIXTURES}
    covered_lines = set()
    for m in FIXTURES:
        covered_lines |= set(_m(m).get("expected_report_lines", []))
    assert TERMINAL - covered_terminal == set(), f"uncovered outcomes: {TERMINAL - covered_terminal}"
    assert REPORT_LINES - covered_lines == set(), f"uncovered report lines: {REPORT_LINES - covered_lines}"


# --- slice 01: what the fixtures must actually contain to test what they claim ---

def _fixture(name):
    return SKILL_DIR / "self-test" / name


def test_the_code_block_fixture_puts_a_tell_inside_a_code_block():
    draft = (_fixture("03-tell-in-a-code-block") / "draft.md").read_text()
    blocks = re.findall(r"```.*?```", draft, flags=re.S)
    assert any("plays a crucial role" in b for b in blocks), "the tell must sit inside the code block"
    assert "plays a crucial role" in re.sub(r"```.*?```", "", draft, flags=re.S), \
        "and once outside it, so the run has one to rewrite and one to keep"


def test_the_uncommitted_fixture_declares_its_git_state():
    assert _m(_fixture("02-uncommitted-draft") / "manifest.json")["git_state"] == "modified since the last commit"


def test_the_needs_a_fact_fixture_holds_a_phantom_attribution():
    draft = (_fixture("04-a-rewrite-that-would-add-a-tell") / "draft.md").read_text()
    assert "Experts argue that" in draft


# --- slice 04: the kinds each slips fixture expects are the ones the script draws ---

import importlib.util

_spec = importlib.util.spec_from_file_location("measure_voice", SKILL_DIR / "scripts" / "measure_voice.py")
measure_voice = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(measure_voice)

ALLOCATIONS = [
    ("16-two-slips", "11-voice-toward-formal/profile-formal.json", 2, False,
     [("substitution", "number agreement"), ("omission", "dropped article")]),
    ("18-too-few-open-positions", "11-voice-toward-formal/profile-formal.json", 3, False,
     [("substitution", "number agreement"), ("substitution", "punctuation or case"), ("omission", "dropped article")]),
    ("19-a-profile-with-no-grammar-kinds", "19-a-profile-with-no-grammar-kinds/profile-spelling.json", 2, False, []),
    ("20-residue-in-a-reworded-sentence", "20-residue-in-a-reworded-sentence/profile-residue.json", 1, False,
     [("revision residue", "doubled word")]),
    ("21-misspellings-from-the-paper", "21-misspellings-from-the-paper/profile-paper.json", 3, True,
     [("misspelling", "dropped letter"), ("misspelling", "added letter"), ("revision residue", "doubled word")]),
    ("24-a-punctuation-slip-keeps-the-oxford-comma",
     "24-a-punctuation-slip-keeps-the-oxford-comma/profile-punctuation.json", 2, False,
     [("substitution", "punctuation or case"), ("substitution", "punctuation or case")]),
]


def test_the_allocation_cases_cover_every_slips_fixture_that_draws():
    drawing = {m.parent.name for m in FIXTURES
               if _m(m)["slice"] == 4 and "--slips 0" not in _m(m)["arguments"]}
    assert drawing == {name for name, *_ in ALLOCATIONS}


@pytest.mark.parametrize("name,profile,n,misspellings,expected", ALLOCATIONS, ids=[a[0] for a in ALLOCATIONS])
def test_a_slips_fixture_expects_what_the_script_draws(name, profile, n, misspellings, expected):
    """A change to the allocation that redraws a fixture's kinds would leave its expected file wrong."""
    slips = json.loads((SKILL_DIR / "self-test" / profile).read_text())["slips"]
    drawn = measure_voice.allocate(slips, n, misspellings)["slips"]
    assert [(s["class"], s["kind"]) for s in drawn] == expected
    arguments = _m(SKILL_DIR / "self-test" / name / "manifest.json")["arguments"]
    assert f"--slips {n}" in arguments
    assert ("--misspellings" in arguments) == misspellings


def test_every_profile_a_fixture_ships_passes_the_tally_check():
    profiles = list((SKILL_DIR / "self-test").glob("*/profile-*.json"))
    assert len(profiles) >= 5
    for path in profiles:
        measure_voice.check_tally(json.loads(path.read_text())["slips"])


# --- issue 120: the Oxford comma is a house rule, never a voice or a slip ---

SERIES_WITH_COMMA = re.compile(r"\w, [^,;.]+, (and|or) ")
SERIES_WITHOUT_COMMA = re.compile(r"\w, [^,;.]+? (and|or) ")


def test_the_profile_sample_drops_the_oxford_comma_every_time():
    """The build must meet a writer whose every series lacks the comma, or B3's rule goes untested."""
    sample = (_fixture("22-samples-that-never-use-the-oxford-comma") / "sample.md").read_text()
    assert not SERIES_WITH_COMMA.search(sample), "a series with the comma lets the build off"
    assert len(SERIES_WITHOUT_COMMA.findall(sample)) >= 6


OXFORD_DRAFTS = ["23-a-join-that-builds-a-series", "24-a-punctuation-slip-keeps-the-oxford-comma"]
OXFORD_SPAN_KINDS = {"missing_and", "missing_or", "correct", "pair", "quoted", "code", "semicolons", "joinable"}


def _oxford_draft(name):
    return (_fixture(name) / _m(_fixture(name) / "manifest.json")["inputs"][0]).read_text()


def _oxford_spans(kind=None):
    """Every (fixture, kind, span) the Oxford-comma manifests name, as pytest params with the span in the id."""
    return [pytest.param(name, k, s, id=f"{name}:{k}:{s[:30]}")
            for name in OXFORD_DRAFTS
            for k, spans in _m(_fixture(name) / "manifest.json")["spans"].items() for s in spans
            if kind in (None, k)]


@pytest.mark.parametrize("name", OXFORD_DRAFTS)
def test_an_oxford_comma_manifest_names_every_span_kind_its_draft_must_hold(name):
    named = set(_m(_fixture(name) / "manifest.json")["spans"])
    assert OXFORD_SPAN_KINDS <= named, f"{name} lacks {OXFORD_SPAN_KINDS - named}"


@pytest.mark.parametrize("name,kind,span", _oxford_spans())
def test_every_oxford_comma_span_appears_in_the_draft(name, kind, span):
    assert span in _oxford_draft(name), f"{kind} span {span!r} is not in the draft"


@pytest.mark.parametrize("name,kind,span", _oxford_spans("code"))
def test_every_oxford_comma_code_span_sits_inside_backticks(name, kind, span):
    assert f"`{span}`" in _oxford_draft(name), f"code span {span!r} is not inside backticks"


@pytest.mark.parametrize("name,kind,span", _oxford_spans("quoted"))
def test_every_oxford_comma_quoted_span_sits_inside_quotation_marks(name, kind, span):
    assert f'"{span}"' in _oxford_draft(name), f"quoted span {span!r} is not inside quotation marks"


JOIN_DRAFT = "23-a-join-that-builds-a-series/draft.md"
OPENING = ("The importer opens the export file. It checks each row against the schema. "
           "It writes the valid rows to the orders table.")
OPENING_JOINED = ("The importer opens the export file, checks each row against the schema, "
                  "and writes the valid rows to the orders table.")


def _step_4_features(text, measures):
    """Each feature Step 4a bands, measured as the script measures it, beside the profile's value."""
    m = measure_voice.measure_text(measure_voice.own_prose(text, "md"))
    got = {
        "median": (m["sentence_length"]["median"], measures["sentence_length"]["median"]),
        "p90": (m["sentence_length"]["p90"], measures["sentence_length"]["p90"]),
        "short": (m["short_sentences_per_100"], measures["short_sentences_per_100"]),
        "contractions": (m["contractions_per_1000"], measures["contractions_per_1000"]),
        "questions": (m["questions_per_100"], measures["questions_per_100"]),
    }
    for opener, rate in measures["openers"].items():
        got[f"opener {opener}"] = (m["openers"].get(opener, 0.0), rate)
    for c in set(measures["connectives"]) | set(m["connectives"]):
        got[f"connective {c}"] = (m["connectives"].get(c, 0.0), measures["connectives"].get(c, 0.0))
    return got


@pytest.mark.parametrize("profile", ["11-voice-toward-formal/profile-formal.json",
                                     "24-a-punctuation-slip-keeps-the-oxford-comma/profile-punctuation.json"])
def test_the_join_fixture_23_pins_survives_the_direction_check(profile):
    """Executed 2026-12-02: the run joined the opening sentences, then Step 4c undid the join because it
    raised the draft's `each` opener rate away from the formal profile's, and the run wrote nothing."""
    before = (SKILL_DIR / "self-test" / JOIN_DRAFT).read_text()
    assert OPENING in before, "the draft must open with the three sentences the join builds a series from"
    measures = json.loads((SKILL_DIR / "self-test" / profile).read_text())["measures"]
    b = _step_4_features(before, measures)
    a = _step_4_features(before.replace(OPENING, OPENING_JOINED), measures)
    assert abs(a["median"][0] - a["median"][1]) < abs(b["median"][0] - b["median"][1]), \
        "the join must be a move the profile calls for"
    farther = [k for k in b if abs(a[k][0] - a[k][1]) > abs(b[k][0] - b[k][1]) + 1e-9]
    assert farther == [], f"Step 4c would undo the join: it moves {farther} away from the profile"
