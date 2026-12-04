"""`rules/performance.md` and the surfaces that apply it.

The rule owns the optimization method in every domain (docs/feature/performance-rule/, D1). Slice 01
makes `phil:work` read it for a performance pass, and only for one (D4), so a pass frames the path
people wait on, a declared target and a measured before reading before anything changes.

**What this cannot check.** It proves the rule holds its principles and is named where it must be,
not that a session follows it. Whether a framed performance pass carries a target and a before reading
is model judgement, which fixture 10's `expected.md` carries and a human drives.

Written 2026-12-03, with slice 01.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RULE = REPO / "rules" / "performance.md"
NOTE = "docs/research/performance/performance-optimization-methodology.md"
WORK = REPO / "skills" / "work"
FIXTURE = WORK / "self-test" / "10-performance-pass-frames-a-target"
CITATION = "${CLAUDE_PLUGIN_ROOT}/rules/performance.md"


def _flat(text):
    return " ".join(text.split())


def _section(text, heading):
    return text.split(heading, 1)[1].split("\n## ", 1)[0]


def test_the_rule_holds_the_cards_five_principles_and_the_notes_four():
    text = _flat(RULE.read_text())
    for principle in (
        "Measure first",
        "Fix the bottleneck",
        "Rank by return",
        "Stop at the knee",
        "Premature optimization, whole",
        "Rank by user value first",
        "Optimize a working system",
        "Declare the target before you start",
        "Parallel gains stall",
    ):
        assert f"**{principle}" in text or f"### {principle}" in text, principle


def test_the_rule_names_its_sources_and_cites_the_copied_note():
    text = RULE.read_text()
    for name in ("Knuth", "Amdahl", "Goldratt", "Gregg", "Reinertsen", "Beck"):
        assert name in text, name
    assert NOTE in text, "D9: the rule cites the note copied into this repo"
    assert "critical 3%" in text, "Knuth's other half"


def test_the_rule_allows_early_choices_only_on_a_known_cost():
    """D15: performance-aware architecture is no premature optimization, and a hunch never qualifies."""
    text = _flat(RULE.read_text())
    assert "known cost" in text
    assert "expensive to reverse" in text
    assert "A hunch never qualifies" in text


def test_the_rule_states_every_sad_path_the_feature_promises():
    text = _flat(RULE.read_text())
    for phrase in (
        "run-to-run noise",              # the next fix saves too little
        "costs more than the delay it removes",
        "measure again",                 # the bottleneck moved
        "saturat",                       # parallel gains stalled
        "make it, measure it, and keep it or revert it",  # no measurement predicts the saving
    ):
        assert phrase in text, phrase


def test_the_rule_yields_no_review_finding_and_has_no_paths_frontmatter():
    text = RULE.read_text()
    assert "No principle here yields a review finding" in _flat(text)
    assert not text.startswith("---"), "D12: the rule governs a way of working, so no glob matches it"


def test_phil_work_reads_the_rule_for_a_performance_pass_only():
    skill = (WORK / "SKILL.md").read_text()
    flat = _flat(skill)
    assert f"For a performance pass, also read `{CITATION}`" in flat
    standards = flat.split("Read the standards to work under before FRAME:", 1)[1].split("architecture.md`.", 1)[0]
    assert "rules/refactoring.md" in standards, "the split must reach the whole list"
    assert "performance.md" not in standards, "D4: not on every initiative"


def test_a_performance_pass_frames_a_path_a_target_and_a_before_reading():
    frame = _flat(_section((WORK / "SKILL.md").read_text(), "## FRAME — scope the initiative"))
    assert "a performance pass names the path people wait on" in frame
    assert "a target declared before any change" in frame
    assert "A performance pass has no preservation-only basis" in frame


def test_fixture_10_pins_the_performance_frame():
    manifest = json.loads((FIXTURE / "manifest.json").read_text())
    assert manifest["expected_decision"] == "REFUSE"
    assert "initiative_kind" not in manifest, "the driver must classify the pass, not be told"
    expected = (FIXTURE / "expected.md").read_text()
    assert "REFUSE" in expected and "preservation-only" in expected
    assert "`10-performance-pass-frames-a-target/`" in (WORK / "self-test" / "README.md").read_text()
    assert "frames a performance pass with a target (10)" in _flat((WORK / "SKILL.md").read_text())


# A performance pass follows the method past FRAME (the developer's decision, 2026-12-03, after the
# skill review found MAP planned every wave from a code review and EXECUTE never measured again).

def test_a_performance_pass_surveys_by_measuring_and_orders_waves_by_return():
    mapping = _flat(_section((WORK / "SKILL.md").read_text(), "## MAP — plan the waves"))
    assert "For a performance pass, the survey is a measurement" in mapping
    assert "order the waves by return" in mapping


def test_a_performance_pass_measures_after_each_wave_and_stops_at_its_target():
    execute = _flat(_section((WORK / "SKILL.md").read_text(),
                             "## EXECUTE — run the roadmap, one gated wave at a time"))
    assert "in a performance pass, measure the path again" in execute
    assert "mark the remaining waves `skipped` and go on to VERIFY" in execute
    assert "re-rank the remaining waves against the new reading" in execute
    assert "less than run-to-run noise" in execute, "the knee is offered as a stop"


def test_resume_never_runs_a_skipped_wave():
    assert "the first wave not yet `done` or `skipped`" in _flat((WORK / "SKILL.md").read_text())


def test_verify_names_the_stop_condition_of_a_performance_pass():
    verify = _flat(_section((WORK / "SKILL.md").read_text(), "## VERIFY & DOCUMENT"))
    assert "name which of `performance.md`'s stop conditions ended it" in verify


def test_fixture_11_pins_a_pass_that_meets_its_target_early():
    fixture = WORK / "self-test" / "11-performance-pass-stops-at-target"
    manifest = json.loads((fixture / "manifest.json").read_text())
    assert manifest["expected_decision"] == "STOP-AT-TARGET"
    readings = manifest["readings_after_each_wave"]
    assert len(readings) < len(manifest["roadmap"]), "the target is met with waves still planned"
    assert "STOP-AT-TARGET" in (fixture / "expected.md").read_text()
    assert "`11-performance-pass-stops-at-target/`" in (WORK / "self-test" / "README.md").read_text()
    assert "@fixture:11-performance-pass-stops-at-target" in (WORK / "acceptance.feature").read_text()
    assert "stops a performance pass at its target (11)" in _flat((WORK / "SKILL.md").read_text())


# --- Slice 02: the two speed tools apply one method (D5) -----------------------------------------

LAMBDA = REPO / "rules" / "lambda-web-app-speed.md"
CI = REPO / "rules" / "ci-pipelines.md"


def _lambda_principle(n):
    principles = LAMBDA.read_text().split("## Principles", 1)[1].split("\n## ", 1)[0]
    return _flat(principles.split(f"### {n}. ", 1)[1].split("\n### ", 1)[0])


def _ci_speed():
    return _flat(CI.read_text().split("### Speed: the constraint first", 1)[1].split("\n#", 1)[0])


def test_the_lambda_principles_cite_the_method_instead_of_restating_it():
    for n in (1, 5, 6, 7):
        assert "`performance.md`" in _lambda_principle(n), n
    first = _lambda_principle(1)
    assert "Random Change" not in first and "Streetlight" not in first, "the anti-methods are the rule's"
    assert "`performance.md`'s experiment" in _lambda_principle(6), "the experiment rule is cited, not restated"


def test_the_lambda_principles_keep_what_lambda_adds():
    assert "a cold navigation, a warm one, or a repeat visit" in _lambda_principle(1)
    assert "A defect a file plainly shows is the exception" in _lambda_principle(1)
    six = _lambda_principle(6)
    assert "a batch of N calls saves N − 1 of them" in six
    assert "5.3 s" in six
    assert "the standard, documented pattern" in six
    seven = _lambda_principle(7)
    assert "LCP within 2.5 s and TTFB within 0.8 s" in seven
    assert "its own population" in seven


def test_the_ci_speed_principle_cites_the_method_and_keeps_the_pipeline_s_part():
    speed = _ci_speed()
    assert "`performance.md`" in speed
    assert "mirage" not in speed and "U-curve" not in speed, "Goldratt and Reinertsen are the rule's"
    for phrase in ("critical path", "wait for a runner", "runner cost", "Ghaleb et al. 2026",
                   "`test-architecture.md` owns how long the suite itself may take"):
        assert phrase in speed, phrase


def test_one_rule_explains_goldratt_and_reinertsen():
    """KPI: each is explained in one rule, from two; a citation by name elsewhere is not an explanation."""
    for phrase in ("is a mirage", "U-curve"):
        holders = [p.name for p in (REPO / "rules").glob("*.md") if phrase in p.read_text()]
        assert holders == ["performance.md"], (phrase, holders)


def test_both_speed_tools_read_the_rule_beside_their_domain_rule():
    lam = _flat((REPO / "skills" / "lambda-web-app-speed" / "SKILL.md").read_text())
    assert CITATION in lam and "${CLAUDE_PLUGIN_ROOT}/rules/lambda-web-app-speed.md" in lam
    speed = _flat((REPO / "skills" / "build-ci" / "references" / "speed-pass.md").read_text())
    assert CITATION in speed and "${CLAUDE_PLUGIN_ROOT}/rules/ci-pipelines.md" in speed


# --- Slice 03: the neighbouring rules point to the method (D6, D7, D13, D14) ---------------------

def test_coding_s_smell_keeps_both_halves_of_knuth_and_cites_the_rule():
    coding = _flat((REPO / "rules" / "coding.md").read_text())
    smell = coding.split("**Premature optimization**", 1)[1].split(" - **", 1)[0]
    assert "`performance.md`" in smell
    assert "without a measurement" in smell and "hot path" in smell, "both halves"


def test_test_architecture_cites_the_rule_at_its_measuring_step_only():
    steps = (REPO / "rules" / "test-architecture.md").read_text().split("### Getting Back Under Budget", 1)[1]
    steps = steps.split("\n#", 1)[0]
    lines = [l for l in steps.splitlines() if l[:3] in {f"{n}. " for n in range(1, 7)}]
    assert len(lines) == 6
    assert "`performance.md`" in lines[0]
    assert all("performance.md" not in l for l in lines[1:]), "D6: steps 2 to 6 are the suite's own"


def test_architecture_s_empirical_design_and_the_rule_cite_each_other():
    arch = (REPO / "rules" / "architecture.md").read_text()
    section = arch.split("#### 9. Empirical Design Over Speculation", 1)[1].split("\n#### ", 1)[0]
    assert "`performance.md`" in section
    assert "`architecture.md` §9" in RULE.read_text()


def test_the_concurrency_section_and_the_rule_cite_each_other():
    mse = (REPO / "rules" / "modern-software-engineering.md").read_text()
    section = mse.split("### Performance: Concurrency Is Complexity", 1)[1].split("\n### ", 1)[0]
    assert "`performance.md`" in section
    assert "Clear code is usually the fast code" in section, "D14: Farley's claims stay with Farley"
    assert "*Performance: Concurrency Is Complexity*" in _flat(RULE.read_text())
