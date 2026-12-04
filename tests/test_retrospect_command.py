"""`commands/retrospect.md` loads `skills/retrospect/SKILL.md`, which runs the measuring script; the three
must agree on how it runs, what it may touch, and what it prints.

Written 2026-12-04, with slice 01 of `docs/feature/retrospect/`. The script's own behaviour is pinned in
`tests/test_retrospect_measure.py`; this file pins the wiring the model follows.
"""
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
COMMAND = REPO / "commands" / "retrospect.md"
SKILL = REPO / "skills" / "retrospect" / "SKILL.md"
SCRIPT_CALL = "python3 -I ${CLAUDE_PLUGIN_ROOT}/skills/retrospect/scripts/retrospect-measure.py"


def _parts(path):
    _, front, body = path.read_text().split("---", 2)
    return front, " ".join(body.split())


def test_the_command_loads_the_skill_from_the_plugin_root():
    _, body = _parts(COMMAND)
    assert "`${CLAUDE_PLUGIN_ROOT}/skills/retrospect/SKILL.md`" in body


def test_the_grant_holds_no_file_writer_and_declares_mutation_by_the_grant():
    front, _ = _parts(COMMAND)
    tools = re.search(r"^allowed-tools:\s*(.+)$", front, re.M).group(1)
    grants = [t.strip() for t in tools.split(",")]
    assert "Bash(python3:*)" in grants
    assert not {"Write", "Edit", "Bash", "NotebookEdit"} & set(grants), grants
    assert re.search(r"^mutates: true$", front, re.M), "python3 can write, so the grant mutates (D18)"
    assert re.search(r"^argument-hint:", front, re.M)


def test_the_skill_runs_the_script_with_isolation_on_both_forges():
    text = SKILL.read_text()
    flat = " ".join(text.split())
    assert f"{SCRIPT_CALL} github --repo" in flat
    assert f"{SCRIPT_CALL} gitlab --host" in flat
    assert "--claim-label" in flat


def test_the_command_runs_only_the_script_through_python():
    _, body = _parts(COMMAND)
    assert "retrospect-measure.py" in body
    assert "no other Python" in body


def test_the_report_is_printed_verbatim_and_nothing_is_written():
    for path in (COMMAND, SKILL):
        _, body = _parts(path)
        assert "verbatim" in body, path.name
        assert "writes nothing" in body, path.name


def test_every_outcome_the_script_can_print_is_named_in_the_skill():
    flat = " ".join(SKILL.read_text().split())
    for outcome in ("FORGE-ERROR", "NOTHING-RECORDED", "MISSING-EVIDENCE", "USAGE", "SCRIPT-ERROR"):
        assert f"`{outcome}`" in flat, outcome


def test_the_skill_cites_the_research_and_the_touch_time_rule():
    flat = " ".join(SKILL.read_text().split())
    assert "docs/research/retrospect/retrospective-practices-canonical-sources.md" in flat
    assert "2 h" in flat and "30 min" in flat


def test_the_readme_names_the_command():
    assert "/phil:retrospect" in (REPO / "README.md").read_text()


def test_the_skill_description_is_third_person():
    front, _ = _parts(SKILL)
    assert re.search(r"^name: retrospect$", front, re.M)
    assert re.search(r"^description: This skill should be used when", front, re.M)
