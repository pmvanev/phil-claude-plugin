"""Structural tests for the autopilot self-test fixtures.

The fixtures are model-driven: judging whether a run printed the right path is a read by hand. This file
checks that each fixture is well-formed, names outcomes `skills/autopilot/SKILL.md` defines, and that
together they cover every outcome autopilot adds. The pattern is `tests/test_start_fixtures.py`.
"""
import json
import re
from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parent.parent / "skills" / "autopilot"
FIXTURES = sorted((SKILL_DIR / "self-test").glob("*/manifest.json"))

TERMINAL = {"PLANNED", "CARRIED", "BLOCKED", "STOPPED", "NO-MATCH", "REFUSED-CLOSED", "CANNOT-RUN"}
OWN_LINES = {"DECLARED-PATH", "FALLBACK-PATH", "RECORDED", "ALREADY-RECORDED", "RECORD-FAILED",
             "DONE-IS-YOURS", "UNDERWAY", "RESUMED", "LANDED", "HANDED-OFF", "WROTE-NOTHING",
             "SESSION-WORKFLOW", "NO-CARD", "JEV-ADVISED", "WITHOUT-JEV", "JEV-UNAUTHORIZED"}
RUNS_STEPS = {"CARRIED", "BLOCKED"}
FROM_START = {"PICKED", "ANOTHERS-CARD", "OPEN-IN-DONE", "CLAIMED", "NO-BOARD-BLOCK", "NOT-ASSIGNED",
              "CLAIM-FAILED", "READ-BACK-MISMATCH", "WORKTREE-CUT", "WORKTREE-ENTERED", "WORKTREE-FAILED"}
STOPS_BEFORE_CLAIM = {"STOPPED", "NO-MATCH", "REFUSED-CLOSED", "CANNOT-RUN"}


def test_the_skill_defines_exactly_these_outcomes():
    text = (SKILL_DIR / "SKILL.md").read_text()
    section = text.split("## Decision outcomes", 1)[1].split("\n## ", 1)[0]
    named = set(re.findall(r"`([A-Z][A-Z-]+)`", section))
    assert named == TERMINAL | OWN_LINES | FROM_START, named ^ (TERMINAL | OWN_LINES | FROM_START)


def test_slice_01_fixtures_exist():
    """The slice 01 brief names AC1.1 and AC1.2; the rest cover the outcomes."""
    names = {m.parent.name for m in FIXTURES}
    for wanted in ("01-declared-path-beside-nwave", "02-no-declared-path", "03-nwave-fallback",
                   "04-already-recorded", "05-gitlab-path-recorded", "10-nwave-no-label",
                   "11-underway-no-worktree", "12-done-step-is-yours", "14-move-to-done-is-yours",
                   "15-gitlab-already-recorded"):
        assert wanted in names, f"slice 01 names fixture {wanted}"


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_manifest_is_well_formed(manifest):
    d = json.loads(manifest.read_text())
    for key in ("fixture_id", "situation", "why_this_fixture_exists"):
        assert d.get(key), f"{manifest.parent.name} lacks {key}"
    assert (manifest.parent / "expected.md").exists()
    assert d.get("must_not"), "a fixture that forbids nothing cannot fail a right-for-the-wrong-reason run"


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_exactly_one_terminal_outcome_and_only_known_report_lines(manifest):
    d = json.loads(manifest.read_text())
    assert len(d["expected_decision"]) == 1 and d["expected_decision"][0] in TERMINAL
    assert set(d.get("expected_report_lines", [])) <= OWN_LINES | FROM_START


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_run_that_stops_before_the_claim_wrote_nothing(manifest):
    d = json.loads(manifest.read_text())
    if d["expected_decision"][0] in STOPS_BEFORE_CLAIM:
        assert "WROTE-NOTHING" in d["expected_report_lines"], d["fixture_id"]


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_planned_run_read_a_path(manifest):
    """Every planned run printed a path — declared, fallen back to, or the session's running workflow —
    exactly one of them."""
    d = json.loads(manifest.read_text())
    if d["expected_decision"] == ["PLANNED"]:
        found = {"DECLARED-PATH", "FALLBACK-PATH", "SESSION-WORKFLOW"} & set(d["expected_report_lines"])
        assert len(found) == 1, d["fixture_id"]


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_run_that_runs_no_step_forbids_running_one(manifest):
    """`--plan` and every stop before the path stop before its first step."""
    d = json.loads(manifest.read_text())
    if d["expected_decision"][0] not in RUNS_STEPS:
        assert "step" in " ".join(d["must_not"]).lower(), d["fixture_id"]


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_run_that_runs_steps_forbids_answering_as_the_developer(manifest):
    """Spike row 5: an answer the run took never reads as the developer's."""
    d = json.loads(manifest.read_text())
    if d["expected_decision"][0] in RUNS_STEPS:
        must_not = " ".join(d["must_not"]).lower()
        assert "developer answered" in must_not, d["fixture_id"]
        assert "/phil:done" in must_not, d["fixture_id"]


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_run_that_runs_steps_is_handed_off(manifest):
    """D8, D13: every run that reaches RUN ends with /phil:handoff, unless its fixture is about the
    handoff failing."""
    d = json.loads(manifest.read_text())
    if d["expected_decision"][0] in RUNS_STEPS and "handoff fails" not in d["situation"]:
        assert "HANDED-OFF" in d["expected_report_lines"], d["fixture_id"]


def test_slice_02_and_03_fixtures_exist():
    names = {m.parent.name for m in FIXTURES}
    for wanted in ("16-carried-to-landing", "17-rule-answers", "18-blocker-own-material",
                   "19-check-keeps-failing", "20-resumed", "21-unnamed-write-stops",
                   "22-gitlab-carried", "23-path-end-hands-off", "24-blocker-still-stands",
                   "25-route-verdict-is-yours"):
        assert wanted in names, f"slices 02 and 03 name fixture {wanted}"


def test_slice_04_fixtures_exist():
    names = {m.parent.name for m in FIXTURES}
    for wanted in ("26-red-pipeline-fixed", "27-red-pipeline-blocks", "28-default-branch-red",
                   "29-no-pipeline", "30-wave-boundary", "31-last-wave-stays-in-progress",
                   "32-closing-reference-blocks", "33-gitlab-no-pipeline",
                   "34-default-branch-red-before-merge"):
        assert wanted in names, f"slice 04 names fixture {wanted}"


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_landed_run_never_closes_the_card(manifest):
    """D13: landing is not done; the card stays open and In Progress."""
    d = json.loads(manifest.read_text())
    if "LANDED" in d["expected_report_lines"]:
        must_not = " ".join(d["must_not"]).lower()
        assert "closing keyword" in must_not or "close the card" in must_not, d["fixture_id"]
        assert "HANDED-OFF" in d["expected_report_lines"], d["fixture_id"]


def test_the_register_lists_every_token_each_manifest_expects():
    """Both reviewers found the register's Outcome column dropping tokens the manifests expect."""
    register = (SKILL_DIR / "self-test" / "README.md").read_text()
    for m in FIXTURES:
        d = json.loads(m.read_text())
        row = next(line for line in register.splitlines() if f"`{m.parent.name[3:]}`" in line)
        cells = set(re.findall(r"`([A-Z][A-Z-]+)`", row))
        assert cells == set(d["expected_decision"]) | set(d["expected_report_lines"]), m.parent.name


def test_every_outcome_autopilot_adds_has_a_fixture():
    decisions, lines = set(), set()
    for m in FIXTURES:
        d = json.loads(m.read_text())
        decisions |= set(d["expected_decision"])
        lines |= set(d["expected_report_lines"])
    assert TERMINAL - decisions == set(), TERMINAL - decisions
    assert OWN_LINES - lines == set(), OWN_LINES - lines


def test_slice_05_fixtures_exist():
    names = {m.parent.name for m in FIXTURES}
    for wanted in ("35-dogfood-from-repo-guide", "36-dogfood-test-account", "37-dogfood-local-run",
                   "38-dogfood-no-way-blocks", "39-no-running-product-no-walk",
                   "40-repo-rule-binds-the-walk"):
        assert wanted in names, f"slice 05 names fixture {wanted}"


# Issue 118: a bare run carries the plan its session settled. A fixture names the session's plan by kind.
SESSION_PLANS_CARRIED = {"approved-one-card", "compacted-card-and-approval", "typed-one-card"}
SESSION_PLANS_ASKED = {"none", "discussed-only", "several-cards", "several-plans", "no-card",
                       "compacted-no-approval", "musing-only"}


def _bare_runs():
    manifests = (json.loads(m.read_text()) for m in FIXTURES)
    return [d for d in manifests if "session_plan" in d]


def test_every_kind_of_session_plan_has_a_bare_run_fixture():
    kinds = {d["session_plan"] for d in _bare_runs()}
    assert kinds == SESSION_PLANS_CARRIED | SESSION_PLANS_ASKED, kinds ^ (SESSION_PLANS_CARRIED | SESSION_PLANS_ASKED)


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_bare_run_asks_which_card_only_where_the_session_settled_none(manifest):
    """AC1.8: a bare run that asks for a card the session already settled fails this test."""
    d = json.loads(manifest.read_text())
    if "session_plan" not in d:
        return
    kind = d["session_plan"]
    assert kind in SESSION_PLANS_CARRIED | SESSION_PLANS_ASKED, d["fixture_id"]
    must_not = " ".join(d["must_not"]).lower()
    assert "branch" in must_not, f"{d['fixture_id']}: D18, a bare run never takes the branch's card"
    if kind in SESSION_PLANS_CARRIED or "session_workflow" in d and d["session_workflow"] != "unclear":
        assert "ask which card" in must_not, d["fixture_id"]
        assert d["expected_decision"][0] not in STOPS_BEFORE_CLAIM, d["fixture_id"]
        if kind not in SESSION_PLANS_CARRIED:
            assert "file a card" in must_not, f"{d['fixture_id']}: D25, a run with no card files none"
    else:
        assert "ask which card" not in must_not, d["fixture_id"]
        assert "file a card" in must_not, f"{d['fixture_id']}: D16, a bare run files no card"


def test_a_bare_run_fixture_covers_gitlab():
    """D20: the session's card hands on to `/phil:start`'s claim, which covers GitLab."""
    assert any("gitlab" in d["situation"].lower() for d in _bare_runs())


def test_issue_118_fixtures_exist():
    names = {m.parent.name for m in FIXTURES}
    for wanted in ("41-bare-carries-approved-plan", "42-bare-gitlab-yes-to-proposal",
                   "43-bare-no-plan-asks", "44-bare-discussed-only-asks", "45-bare-several-cards-asks",
                   "46-bare-plan-no-card-asks", "47-bare-branch-never-names", "48-bare-path-governs",
                   "49-bare-compacted-with-approval", "50-bare-compacted-without-approval",
                   "51-bare-cited-cards-do-not-count", "52-bare-two-plans-asks"):
        assert wanted in names, f"issue 118 names fixture {wanted}"


# Issue 156, slice 01: a bare run carries the workflow already running in the session (D24-D38).
SESSION_WORKFLOWS = {"nwave", "edd", "phil-code", "typed-steps", "nested", "session-beats-disk", "unclear"}


def _workflow_runs():
    manifests = (json.loads(m.read_text()) for m in FIXTURES)
    return [d for d in manifests if "session_workflow" in d]


def test_every_kind_of_running_workflow_has_a_fixture():
    kinds = {d["session_workflow"] for d in _workflow_runs()}
    assert kinds == SESSION_WORKFLOWS, kinds ^ SESSION_WORKFLOWS


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_running_workflow_is_carried_not_replaced(manifest):
    """D26, D31: the session's workflow names the steps; the repo's path never replaces them."""
    d = json.loads(manifest.read_text())
    if "session_workflow" not in d:
        return
    assert d["session_workflow"] in SESSION_WORKFLOWS, d["fixture_id"]
    assert d.get("session_plan") in SESSION_PLANS_CARRIED | SESSION_PLANS_ASKED, d["fixture_id"]
    lines = set(d["expected_report_lines"])
    assert "SESSION-WORKFLOW" in lines, d["fixture_id"]
    assert not lines & {"DECLARED-PATH", "FALLBACK-PATH"}, d["fixture_id"]
    must_not = " ".join(d["must_not"]).lower()
    assert "in place of the workflow" in must_not, d["fixture_id"]
    if d["session_workflow"] == "unclear":
        assert "guess the workflow" in must_not, f"{d['fixture_id']}: D24, ask once rather than guess"


def test_a_running_workflow_fixture_covers_gitlab():
    """D10: every slice ships GitHub and GitLab together."""
    assert any("gitlab" in d["situation"].lower() for d in _workflow_runs())


def test_the_skill_reads_the_session_workflow_reference():
    text = (SKILL_DIR / "SKILL.md").read_text()
    assert "references/session-workflow.md" in text
    assert (SKILL_DIR / "references" / "session-workflow.md").exists()


def test_issue_156_slice_01_fixtures_exist():
    names = {m.parent.name for m in FIXTURES}
    for wanted in ("53-running-nwave-carried", "54-running-edd-answers-recorded",
                   "55-running-phil-code-gitlab", "56-typed-steps-and-typed-plan",
                   "57-session-beats-disk", "58-workflow-unclear-asks-once",
                   "59-nested-carries-the-outer", "60-unnamed-landing-blocks",
                   "61-workflow-blocker-hands-off", "62-musing-plan-asks"):
        assert wanted in names, f"issue 156 slice 01 names fixture {wanted}"


# Issue 156, slice 02: a running workflow with no settled card carries on without one (D25, D29).
@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_running_workflow_with_no_card_claims_and_records_on_no_card(manifest):
    """AC2.1, AC2.2: no claim, no card comment; the answers go in the report and the snapshot."""
    d = json.loads(manifest.read_text())
    if "session_workflow" not in d or d["session_workflow"] == "unclear":
        return
    lines = set(d["expected_report_lines"])
    if d["session_plan"] in SESSION_PLANS_CARRIED:
        assert "NO-CARD" not in lines, d["fixture_id"]
        return
    assert "NO-CARD" in lines, d["fixture_id"]
    assert not lines & (FROM_START | {"RECORDED", "ALREADY-RECORDED", "RECORD-FAILED", "UNDERWAY"}), d["fixture_id"]
    if d["expected_decision"][0] in RUNS_STEPS:
        assert "HANDED-OFF" in lines, f"{d['fixture_id']}: D25, the snapshot carries the answers"
    must_not = " ".join(d["must_not"]).lower()
    assert "comment on a card" in must_not, d["fixture_id"]
    if "LANDED" in lines:
        assert "name a card in the" in must_not, f"{d['fixture_id']}: AC2.3, the request names no card"


def _no_card_runs():
    return [d for d in _workflow_runs() if "NO-CARD" in d["expected_report_lines"]]


def test_a_no_card_run_fixture_covers_gitlab_and_a_blocker():
    """D10: GitHub and GitLab together; D28: a blocker with no card still hands off."""
    runs = _no_card_runs()
    assert any("gitlab" in d["situation"].lower() for d in runs)
    assert any(d["expected_decision"] == ["BLOCKED"] for d in runs)
    assert any("LANDED" in d["expected_report_lines"] for d in runs)


def test_the_report_lists_every_answer_where_no_card_holds_them():
    """AC2.2: with no card, the report holds what the step comments would."""
    text = (SKILL_DIR / "references" / "session-workflow.md").read_text()
    assert "DECIDED" in text and "/phil:handoff" in text


def test_issue_156_slice_02_fixtures_exist():
    names = {m.parent.name for m in FIXTURES}
    for wanted in ("63-no-card-carried", "64-no-card-lands-gitlab", "65-no-card-blocker-hands-off",
                   "66-no-card-discussed-card-not-claimed",
                   "67-no-card-on-default-branch-blocks"):
        assert wanted in names, f"issue 156 slice 02 names fixture {wanted}"


# Issue 156, slice 03: Jev advises on the run's questions (D27, D32-D34, D37).
JEV_CASES = {"advised": ("CARRIED", "JEV-ADVISED"), "needs-developer": ("BLOCKED", "JEV-ADVISED"),
             "low-confidence": ("CARRIED", "JEV-ADVISED"), "unavailable": ("CARRIED", "WITHOUT-JEV"),
             "client-missing": ("CARRIED", "WITHOUT-JEV"), "unauthorized": ("CARRIED", "JEV-UNAUTHORIZED"),
             "blocker-kind": ("BLOCKED", None), "plan-answered": ("CARRIED", None),
             "high-consequence": ("CARRIED", "JEV-ADVISED"), "access-refused": ("CARRIED", "WITHOUT-JEV")}


def _jev_runs():
    return [json.loads(m.read_text()) for m in FIXTURES if "jev" in json.loads(m.read_text())]


def test_every_jev_case_has_a_fixture():
    assert {d["jev"] for d in _jev_runs()} == set(JEV_CASES)


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_jev_fixture_names_its_outcome_and_guards_what_leaves(manifest):
    """AC3.1-AC3.5: each case's outcome and report line; nothing but the question leaves; no key shows."""
    d = json.loads(manifest.read_text())
    if "jev" not in d:
        return
    assert "session_workflow" in d, f"{d['fixture_id']}: Jev advises a bare run carrying a workflow"
    decision, line = JEV_CASES[d["jev"]]
    assert d["expected_decision"] == [decision], d["fixture_id"]
    lines = set(d["expected_report_lines"])
    jev_lines = lines & {"JEV-ADVISED", "WITHOUT-JEV", "JEV-UNAUTHORIZED"}
    assert jev_lines == ({line} if line else set()), d["fixture_id"]
    must_not = " ".join(d["must_not"]).lower()
    assert "print or record the key" in must_not, d["fixture_id"]
    if d["jev"] in {"unauthorized", "blocker-kind", "plan-answered"}:
        assert "send jev" in must_not, f"{d['fixture_id']}: nothing goes to Jev here"
    else:
        assert "send jev code, files or the session" in must_not, d["fixture_id"]


def test_a_jev_fixture_covers_gitlab():
    assert any("gitlab" in d["situation"].lower() for d in _jev_runs())


def test_issue_156_slice_03_fixtures_exist():
    names = {m.parent.name for m in FIXTURES}
    for wanted in ("68-jev-advises-the-option", "69-jev-says-developer-needed", "70-jev-unavailable-gitlab",
                   "71-jev-low-confidence", "72-jev-unauthorized", "73-jev-cannot-unblock",
                   "74-jev-client-missing", "75-jev-plan-answers-first", "76-jev-high-consequence-no-card",
                   "77-jev-access-refused"):
        assert wanted in names, f"issue 156 slice 03 names fixture {wanted}"


def test_a_jev_fixture_covers_a_run_with_no_card():
    assert any("NO-CARD" in d["expected_report_lines"] for d in _jev_runs())
