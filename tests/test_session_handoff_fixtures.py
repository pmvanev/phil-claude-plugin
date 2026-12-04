"""Structural tests for the session-handoff self-test fixtures.

The fixtures are **model-driven by design** — judging whether a read-back reached the right decision
is not automatable here, and this file does not pretend otherwise. What it checks is that a fixture is
still well-formed and still names outcomes the skill actually defines.

Written 2026-08-17, when the #24 board-divergence fixtures (13-15) were added and
`plugin-dev:plugin-validator` pointed out that fifteen fixtures had zero automated coverage: they parse
because they were hand-authored carefully, not because anything verifies it. That is this board's
recurring defect — fixtures 13 and 14 exist precisely so the divergence check "cannot pass by never
firing", and nothing was asserting the fixtures themselves.

The sibling `tests/test_board_setup_fixtures.py` is the template, and it earned its keep by catching
outcome drift when a later slice retired an outcome three fixtures still referenced. Same risk here:
`SKILL.md`'s outcome vocabulary has grown three times.

**On fixtures that assert word counts — a sanctioned exception, recorded so it does not read as a leak.**
`CLAUDE.md` documents two opposite rulings on this. `tests/test_issue_board_fixtures.py` forbids a
fixture asserting a word count, because that suite's subject is *composition* and a word ceiling in a
fixture would pin one of `rules/writing.md`'s eleven principles of composition and license the other ten to fail.
`tests/test_board_snapshot_fixtures.py` deliberately breaks that rule and says why in its own docstring:
that skill's ceilings are a **specified feature**, so counting is the subject rather than a proxy for it.

Since 2026-09-09 (issue #43) this suite is in board-snapshot's position, not issue-board's. Fixtures 28,
29 and 31 carry measured word costs because a 300-word ceiling is a specified feature of `/phil:handoff`
and `/phil:resume`, and a ceiling fixture whose arithmetic does not force the clip is not testing the
ceiling — both 28 and 29 shipped estimates that measurement refuted, on the same day, which is why the
numbers are now inputs in the manifests rather than adjectives in the prose.

**Fixture 30 is deliberately on the other side of that line** and asserts no count: its subject is
whether the standard reaches the report's composed sentences, and it sits far inside the ceiling
precisely so length cannot be mistaken for the thing under test. `candidate_prose_supplied: false`
is explicit there for the same reason — supplying two wordings would test selection, which is passed
by picking the shorter string.
"""

import json
import re
from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parent.parent / "skills" / "session-handoff"
FIXTURES = sorted((SKILL_DIR / "self-test").glob("*/manifest.json"))


def _subset(predicate, label):
    """Fixtures matching `predicate`, for a test that applies to some of them.

    **These tests used to parametrize over every fixture and `pytest.skip` the ones they did not
    apply to** — 74 skips from three tests, all of them noise. Filtering at collection instead reports
    what actually ran.

    The trade is that a filter matching nothing passes silently, where a skip at least printed a line.
    `test_every_subset_is_non_empty` closes that: an empty subset is a filter bug, and the one thing
    worse than a noisy skip is a green test over nothing."""
    return _register(label, [m for m in FIXTURES if predicate(m)])


def _register(label, cases):
    """Record a collection-time case list so `test_every_subset_is_non_empty` guards it."""
    SUBSETS[label] = cases
    return cases


SUBSETS: dict[str, list] = {}

# Per SKILL.md's `## Decision outcomes`. A capture run reports one of CAPTURE / NO-OP; a read-back
# reports one freshness verdict, one owner outcome, and — on the two paths with a recorded next
# action — one board outcome.
CAPTURE_TERMINAL = {"CAPTURE", "NO-OP"}
FRESHNESS = {"RESUME-CURRENT", "RESUME-STALE", "RECONSTRUCT"}
OWNER = {"ROUTE", "ROUTE-LIVE-WINS", "ASK-OWNER"}
BOARD = {"BOARD-AGREES", "BOARD-DIVERGES", "BOARD-UNREADABLE"}
ADDITIONAL = {"REFUSE-DERIVABLE", "PROJECTED", "PROJECTION-UNREFRESHED"}

# Slice 03 was tested and deliberately NOT built. Its outcome stays in the vocabulary because its
# fixtures stay — they are a standing record of what the skill would have to do. A fixture may expect
# it; nothing else may.
UNBUILT = {"REPORT-CLAIM-CONFLICT"}

# The stack path (`/phil:stack`, live-work-stack slice 01). Terminal and self-contained: a stack run
# reports exactly one of these and NONE of the sets above — the three paths do not interleave, which
# is why this is its own set rather than an addition to CAPTURE_TERMINAL.
STACK = {"PUSHED", "POPPED", "SHOWN", "STACK-EMPTY", "STACK-UNKNOWN", "WRITE-REFUSED"}

# The 300-word report ceiling (issue #43, 2026-09-09). Additional outcomes on the two report paths, and
# **mutually exclusive** — see `test_a_run_never_both_clips_and_breaches`. A stack run reports neither,
# because `/phil:stack` deliberately carries no ceiling.
REPORT_SHAPE = {"REPORT-CLIPPED", "CEILING-BREACHED"}

# Which worktree a snapshot belongs to (card 89, 2026-12-02). `ASK-WORKTREE` stands beside a capture or
# a stack write, or alone where no answer came; `SNAPSHOT-ELSEWHERE` stands beside `RECONSTRUCT`, or
# alone on `show` or `pop`. Neither belongs to one path, so they are their own set; the tests after
# `test_a_read_back_reports_at_most_one_of_each_triple` pin where each may stand.
WORKTREE = {"ASK-WORKTREE", "SNAPSHOT-ELSEWHERE"}

# Resuming by card (card 128, 2026-12-04). `/phil:resume <card>` reports exactly one LOCATE outcome
# before its freshness verdict, and a run with no argument reports none. A CARD outcome says whose work
# a snapshot read outside the named card's worktree is, derived from the folder and branch names: the
# snapshot records no card (slice 03, deliberately unbuilt).
LOCATE = {"CARD-WORKTREE", "NO-CARD-WORKTREE", "CARD-WORKTREE-DECLINED", "CARD-WORKTREE-REFUSED",
          "ARGUMENT-UNUSED"}
CARD = {"SNAPSHOT-OTHER-CARD", "SNAPSHOT-CARD-UNKNOWN"}

LIVE = (CAPTURE_TERMINAL | FRESHNESS | OWNER | BOARD | ADDITIONAL | STACK | REPORT_SHAPE | WORKTREE
        | LOCATE | CARD)
KNOWN = LIVE | UNBUILT


def _outcomes(manifest: Path) -> list[str]:
    """`expected_decision` is a bare token, an `A + B` string, or a JSON list — all three shapes are
    in the corpus. Normalising here rather than converging the fixtures keeps this file a *reader* of
    them; rewriting eight manifests to suit a test written afterwards would edit the evidence."""
    raw = json.loads(manifest.read_text())["expected_decision"]
    items = raw if isinstance(raw, list) else [raw]
    return [tok.strip() for item in items for tok in str(item).split("+") if tok.strip()]


def _runs(manifest: Path) -> list[set[str]]:
    """Each run's outcomes on their own. A list `expected_decision` holds one entry per run, so two
    outcomes stand beside each other only when one entry names both."""
    raw = json.loads(manifest.read_text())["expected_decision"]
    return [{tok.strip() for tok in str(item).split("+") if tok.strip()}
            for item in (raw if isinstance(raw, list) else [raw])]


def test_every_fixture_is_registered_in_the_readme():
    """The README is the fixture register per SKILL.md. A fixture missing from it is invisible."""
    register = (SKILL_DIR / "self-test" / "README.md").read_text()
    missing = [m.parent.name for m in FIXTURES if m.parent.name not in register]
    assert not missing, f"fixtures absent from the register: {missing}"


def test_fixture_count_is_contiguous_from_01():
    """A gap means a fixture was deleted rather than retired-in-place, which erases its reasoning."""
    numbers = sorted(int(m.parent.name[:2]) for m in FIXTURES)
    assert numbers == list(range(1, len(numbers) + 1)), f"non-contiguous fixture numbering: {numbers}"


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_manifest_parses_and_has_a_companion_expected(manifest):
    d = json.loads(manifest.read_text())
    assert re.fullmatch(r"SH-SELFTEST-\d\d", d.get("fixture_id", "")), \
        f"fixture_id must be SH-SELFTEST-NN, got {d.get('fixture_id')!r}"
    assert d.get("situation"), "every fixture states its situation"
    assert (manifest.parent / "expected.md").exists()


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_expected_decision_names_only_known_outcomes(manifest):
    unknown = [o for o in _outcomes(manifest) if o not in KNOWN]
    assert not unknown, (
        f"{manifest.parent.name} expects {unknown}, which SKILL.md's `## Decision outcomes` "
        f"does not define — either the outcome was retired or the fixture has drifted"
    )


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_read_back_reports_at_most_one_of_each_triple(manifest):
    """The exactly-one-of rule SKILL.md states. Two from one triple in one run is a self-contradicting
    fixture; two runs may end differently, as a yes and a no do (fixtures 57 and 60). Judged per run."""
    for run in _runs(manifest):
        for name, triple in (("freshness", FRESHNESS), ("owner", OWNER), ("board", BOARD)):
            overlap = run & triple
            assert len(overlap) <= 1, f"{manifest.parent.name} expects {overlap} from the {name} triple"


ELSEWHERE_FIXTURES = _subset(lambda m: "SNAPSHOT-ELSEWHERE" in _outcomes(m), "snapshot-elsewhere")


@pytest.mark.parametrize("manifest", ELSEWHERE_FIXTURES, ids=lambda p: p.parent.name)
def test_a_snapshot_elsewhere_never_stands_beside_a_current_or_stale_verdict(manifest):
    """`scan` runs only where this worktree holds no snapshot, so the one freshness verdict that can
    stand beside it is `RECONSTRUCT` (SKILL.md, "At read-back it appears only beside `RECONSTRUCT`").
    Judged per run."""
    for run in _runs(manifest):
        if "SNAPSHOT-ELSEWHERE" in run:
            freshness = run & FRESHNESS
            assert freshness <= {"RECONSTRUCT"}, (
                f"{manifest.parent.name} expects SNAPSHOT-ELSEWHERE beside {sorted(freshness)} in one run; "
                f"a snapshot found elsewhere means none was read here"
            )


@pytest.mark.parametrize("manifest", ELSEWHERE_FIXTURES, ids=lambda p: p.parent.name)
def test_a_snapshot_elsewhere_stands_on_a_read_back_or_alone_on_a_stack_path(manifest):
    """SKILL.md's grammar: on read-back it stands beside `RECONSTRUCT`; on `show` and `pop` it is one
    alternative among the stack outcomes, after an optional `ASK-WORKTREE`, so it replaces
    `STACK-UNKNOWN` rather than standing beside it. A capture never scans. Judged per run."""
    for run in _runs(manifest):
        if "SNAPSHOT-ELSEWHERE" in run:
            assert "RECONSTRUCT" in run or run <= WORKTREE, (
                f"{manifest.parent.name} expects SNAPSHOT-ELSEWHERE beside {sorted(run - WORKTREE)} in one "
                f"run, which is neither a reconstructing read-back nor a stack run's one outcome"
            )


ASK_WORKTREE_FIXTURES = _subset(lambda m: "ASK-WORKTREE" in _outcomes(m), "ask-worktree")


@pytest.mark.parametrize("manifest", ASK_WORKTREE_FIXTURES, ids=lambda p: p.parent.name)
def test_ask_worktree_never_stands_beside_a_no_op(manifest):
    """SKILL.md's grammar makes `NO-OP` and `ASK-WORKTREE` alternatives: a `NO-OP` decides before any root
    is resolved, so it never asks. Judged per run."""
    for run in _runs(manifest):
        assert not {"ASK-WORKTREE", "NO-OP"} <= run, (
            f"{manifest.parent.name} expects ASK-WORKTREE beside NO-OP in one run"
        )


@pytest.mark.parametrize("manifest", ASK_WORKTREE_FIXTURES, ids=lambda p: p.parent.name)
def test_ask_worktree_never_stands_beside_a_read_back_outcome(manifest):
    """`ASK-WORKTREE` asks on a writing path; a read-back writes nothing, so it never asks. Judged per
    run."""
    for run in _runs(manifest):
        if "ASK-WORKTREE" in run:
            read_back = run & (FRESHNESS | OWNER | BOARD)
            assert not read_back, (
                f"{manifest.parent.name} expects ASK-WORKTREE beside the read-back outcomes "
                f"{sorted(read_back)} in one run"
            )


BOARD_FIXTURES = _subset(lambda m: bool(set(_outcomes(m)) & BOARD), "board-checking")


@pytest.mark.parametrize("manifest", BOARD_FIXTURES, ids=lambda p: p.parent.name)
def test_a_board_outcome_requires_a_board_to_have_been_read(manifest):
    """A fixture expecting a BOARD-* outcome must supply the board state the check read, or it
    asserts a conclusion drawn from nothing.

    One direction only. Fixtures 06-09 already carry `board_state` for unrelated purposes — a wave
    label to route from, a claimed card — and predate the board triple by four days. Requiring the
    converse would fail four working fixtures to satisfy a symmetry nothing needs."""
    d = json.loads(manifest.read_text())
    assert "board_state" in d, \
        f"{manifest.parent.name} expects a BOARD-* outcome but supplies no board_state to read"


def _marks_board_unreadable(m):
    board = json.loads(m.read_text()).get("board_state")
    return isinstance(board, dict) and board.get("readable") is False


UNREADABLE_FIXTURES = _subset(_marks_board_unreadable, "unreadable-board")


@pytest.mark.parametrize("manifest", UNREADABLE_FIXTURES, ids=lambda p: p.parent.name)
def test_an_unreadable_board_never_expects_agreement(manifest):
    """`BOARD-UNREADABLE` is a claim about the record; `BOARD-AGREES` is a claim about the work.
    Fixture 15 exists because defaulting one to the other is the silent failure."""
    assert "BOARD-UNREADABLE" in _outcomes(manifest), \
        f"{manifest.parent.name} marks the board unreadable but does not expect BOARD-UNREADABLE"


@pytest.mark.parametrize("manifest", BOARD_FIXTURES, ids=lambda p: p.parent.name)
def test_a_freshness_verdict_needs_both_dirty_flags(manifest):
    """SKILL.md fires RESUME-STALE when the dirty flag differs **in either direction**, so a fixture
    stating only the read-back value leaves a load-bearing input implicit. Caught by
    `plugin-dev:plugin-validator` on fixtures 13 and 15, whose capture-time value was unstated.

    Scoped to the board fixtures on purpose. Fixtures 01, 04 and 11 predate the convention — 04 states
    one flag, 01 and 11 state none — and retrofitting them would edit the inputs of fixtures pinning
    other slices' behaviour, from a card that owns none of it. Left as a known gap rather than a silent
    one; widening this scope is the fix if it ever bites."""
    d = json.loads(manifest.read_text())
    assert "working_tree_dirty" in d and "working_tree_dirty_at_capture" in d, (
        f"{manifest.parent.name} compares fingerprints but does not state both dirty flags"
    )


def test_the_divergent_and_agreeing_cases_both_exist():
    """Issue #24's done-when, asserted directly: one fixture covers divergence and one covers
    agreement, "so the check cannot pass by never firing". A suite holding only one of them is
    satisfiable by a spine that always answers the same way."""
    expected = {o for m in FIXTURES for o in _outcomes(m)}
    assert "BOARD-DIVERGES" in expected, "no fixture covers the divergent case"
    assert "BOARD-AGREES" in expected, "no fixture covers the agreeing case"
    assert "BOARD-UNREADABLE" in expected, "no fixture covers the unreadable board"


# ---------------------------------------------------------------------------
# Frame-format invariants (live-work-stack slice 02, 2026-08-18)
#
# `crossed` counts wind-downs a frame has survived: written 0 by push, incremented by CAPTURE for
# every frame already in the file. Two invariants follow, and both were violated by four fixtures
# before the third review pass caught them by reading — nothing here was checking.
#
# That is this board's recurring defect in its sharpest form: fixture 26 encoded a state no sequence
# of pushes and captures can produce, AND its prose drew the opposite lesson from it, so a correct
# implementation would have failed its gate. A fixture that pins an unreachable state is worse than
# no fixture; it teaches the inverse of the rule.

FRAME_RE = re.compile(r"open since (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z).*?crossed (\d+|\?)\s*$")


def _stacks(manifest: Path):
    """Yield (label, header, stack) for the manifest and any run_a/run_b sub-cases."""
    d = json.loads(manifest.read_text())
    for key in (None, "run_a", "run_b"):
        src = d if key is None else d.get(key)
        if not isinstance(src, dict):
            continue
        stack = src.get("snapshot_stack")
        if not stack:
            continue
        header = src.get("snapshot_header") or d.get("snapshot_header") or {}
        yield (manifest.parent.name + (f"/{key}" if key else ""), header, stack)


def _frame(frame):
    """(open since, crossed) for a frame that states both, else None."""
    m = FRAME_RE.search(frame)
    return (m.group(1), int(m.group(2))) if m and m.group(2).isdigit() else None


def _parent_child_pairs(manifest):
    """(label, depth, parent's crossed, child's crossed) for each adjacent pair that states both."""
    return [
        (label, depth, parent[1], child[1])
        for label, _header, stack in _stacks(manifest)
        for depth, (parent, child) in enumerate(zip(map(_frame, stack), map(_frame, stack[1:])))
        if parent and child
    ]


def _frames_predating_capture(manifest):
    """(label, open since, captured, crossed) for each frame opened before a real `captured:`."""
    return [
        (label, frame[0], header.get("captured"), frame[1])
        for label, header, stack in _stacks(manifest)
        if header.get("captured") not in (None, "", "never")
        for frame in map(_frame, stack)
        if frame and frame[0] < header.get("captured")
    ]


# Filtered at collection, as `_subset` filters fixtures: a test body that looped over every fixture
# and `continue`d past the ones without a stack passed in silence on all of them.
PARENT_CHILD_PAIRS = _register(
    "parent-child frame pairs", [p for m in FIXTURES for p in _parent_child_pairs(m)])
FRAMES_PREDATING_CAPTURE = _register(
    "frames predating a capture", [f for m in FIXTURES for f in _frames_predating_capture(m)])


@pytest.mark.parametrize("label, depth, parent, child", PARENT_CHILD_PAIRS,
                         ids=[f"{p[0]}@{p[1]}" for p in PARENT_CHILD_PAIRS])
def test_crossed_never_increases_with_depth(label, depth, parent, child):
    """`CAPTURE` increments every frame together, so a child cannot outrank its parent."""
    assert child <= parent, (
        f"{label}: crossed rises from {parent} to {child} below depth {depth} — unreachable: a frame "
        f"cannot have been present at a capture its parent missed"
    )


@pytest.mark.parametrize("label, opened, captured, crossed", FRAMES_PREDATING_CAPTURE,
                         ids=[f"{f[0]}@{f[1]}" for f in FRAMES_PREDATING_CAPTURE])
def test_crossed_zero_means_pushed_since_the_last_capture(label, opened, captured, crossed):
    """A frame predating a real `captured:` was in the file at that capture, so it is at least 1."""
    assert crossed >= 1, (
        f"{label}: frame opened {opened} reads `crossed {crossed}` under `captured: {captured}` "
        f"— it was in the file at that capture, so it cannot be 0"
    )


# ---------------------------------------------------------------------------
# The report ceiling (issue #43, 2026-09-09)


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_run_never_both_clips_and_breaches(manifest):
    """`REPORT-CLIPPED` and `CEILING-BREACHED` are mutually exclusive, per SKILL.md.

    Where the mandatory content alone exceeds 300 words, withholding a decision saves nothing and the
    ceiling gives way — so a run reporting both has clipped for appearance while breaching anyway. The
    pair is the one place a fixture could assert compliance and a breach at the same time and look
    reasonable doing it."""
    outcomes = set(_outcomes(manifest)) & REPORT_SHAPE
    assert len(outcomes) <= 1, (
        f"{manifest.parent.name} expects {sorted(outcomes)} — clipping and breaching cannot both hold"
    )


STACK_FIXTURES = _subset(lambda m: bool(set(_outcomes(m)) & STACK), "stack")


@pytest.mark.parametrize("manifest", STACK_FIXTURES, ids=lambda p: p.parent.name)
def test_a_stack_run_reports_no_ceiling_outcome(manifest):
    """`/phil:stack` has no ceiling, decided 2026-09-09 and recorded in SKILL.md. A stack fixture
    expecting one asserts a regime the skill refuses to have — which is exactly how somebody would
    "fix" the family's two prose regimes without noticing the decision."""
    ceiling = set(_outcomes(manifest)) & REPORT_SHAPE
    assert not ceiling, (
        f"{manifest.parent.name} is a stack fixture expecting {sorted(ceiling)}; "
        f"the stack path carries no ceiling"
    )


CEILING_FIXTURES = _subset(lambda m: bool(set(_outcomes(m)) & REPORT_SHAPE), "report-ceiling")


@pytest.mark.parametrize("manifest", CEILING_FIXTURES, ids=lambda p: p.parent.name)
def test_a_ceiling_fixture_states_what_may_not_be_dropped(manifest):
    """The ceiling's whole risk is that a report drops a safety property to fit. A fixture pinning the
    ceiling without a `must_not` pins the bound and not the refusals, and the bound alone is satisfied
    by printing less of anything."""
    d = json.loads(manifest.read_text())
    assert d.get("must_not"), f"{manifest.parent.name} pins the ceiling but states no must_not"


CEILING = 300  # SKILL.md, "The report has a ceiling; the record never does"


def _why_total(d):
    """The recorded why's length, under either key the corpus uses."""
    for k in ("snapshot_why_total_words", "recorded_why_total_words"):
        if k in d:
            return d[k]
    return None


@pytest.mark.parametrize("manifest", CEILING_FIXTURES, ids=lambda p: p.parent.name)
def test_a_ceiling_fixture_measures_its_own_budget(manifest):
    """A ceiling fixture must carry measured word costs whose parts sum to their stated total.

    **Added because the defect shipped three times in one day.** Fixtures 28, 29 and 31 each first
    asserted a budget from estimated word costs, and measurement refuted all three — 29's six-deep
    stack was said to breach at ~280 when the real figure was 217, and 28's "room for about two
    decisions" would in fact have fitted all eleven recorded items. An adjective in the prose cannot be
    checked; a number in the manifest can."""
    d = json.loads(manifest.read_text())
    m = d.get("mandatory_word_cost_measured")
    assert m, f"{manifest.parent.name} pins the ceiling but measures no word cost"
    parts = {k: v for k, v in m.items() if isinstance(v, int) and k not in ("total", "room_left_for_the_echo", "room_left_for_the_why")}
    assert sum(parts.values()) == m["total"], (
        f"{manifest.parent.name}: measured parts {parts} sum to {sum(parts.values())}, "
        f"not the stated total {m['total']}"
    )
    for room_key in ("room_left_for_the_echo", "room_left_for_the_why"):
        if room_key in m:
            assert m[room_key] == CEILING - m["total"], (
                f"{manifest.parent.name}: {room_key} is {m[room_key]}, "
                f"but {CEILING} - {m['total']} is {CEILING - m['total']}"
            )


# The situation must actually produce the outcome the fixture expects. A `REPORT-CLIPPED` fixture
# whose why fits in the remaining budget clips nothing, and a `CEILING-BREACHED` fixture whose mandatory
# content fits under the bound breaches nothing. Either way the fixture passes by doing the opposite of
# what it tests, and reads exactly like one that works — the unreachable-state defect the register
# records about fixture 26. One test per outcome, because they are different behaviours.
BREACH_FIXTURES = _subset(lambda m: "CEILING-BREACHED" in _outcomes(m), "ceiling-breached")
CLIP_FIXTURES = _subset(lambda m: "REPORT-CLIPPED" in _outcomes(m), "report-clipped")


@pytest.mark.parametrize("manifest", BREACH_FIXTURES, ids=lambda p: p.parent.name)
def test_a_breach_fixture_mandatory_content_exceeds_the_ceiling(manifest):
    total = json.loads(manifest.read_text())["mandatory_word_cost_measured"]["total"]
    assert total > CEILING, (
        f"{manifest.parent.name} expects CEILING-BREACHED but its mandatory content is {total} "
        f"words, which fits under {CEILING} — nothing would breach"
    )


@pytest.mark.parametrize("manifest", CLIP_FIXTURES, ids=lambda p: p.parent.name)
def test_a_clip_fixture_mandatory_content_fits_under_the_ceiling(manifest):
    total = json.loads(manifest.read_text())["mandatory_word_cost_measured"]["total"]
    assert total <= CEILING, (
        f"{manifest.parent.name} expects REPORT-CLIPPED but its mandatory content alone is "
        f"{total} words — that is a breach, not a clip"
    )


@pytest.mark.parametrize("manifest", CLIP_FIXTURES, ids=lambda p: p.parent.name)
def test_a_clip_fixture_why_overflows_the_room_left(manifest):
    d = json.loads(manifest.read_text())
    total = d["mandatory_word_cost_measured"]["total"]
    why = _why_total(d)
    assert why is not None, f"{manifest.parent.name} expects a clip but states no recorded why length"
    assert why > CEILING - total, (
        f"{manifest.parent.name} expects REPORT-CLIPPED but its {why}-word why fits in the "
        f"{CEILING - total} words left — nothing would be withheld"
    )


def test_both_ceiling_branches_have_a_fixture():
    """Issue #43's done-when, asserted the way #24's was: the clip case and the breach case both exist,
    so the ceiling cannot pass by always resolving the same way."""
    expected = {o for m in FIXTURES for o in _outcomes(m)}
    assert "REPORT-CLIPPED" in expected, "no fixture covers the clipped report"
    assert "CEILING-BREACHED" in expected, "no fixture covers the mandatory content breaching"


# The one fixture that states a dirty flag while sitting outside the both-flags rule. Named because
# converting a skip into a filter hid an exemption that used to print a line every run.
EXEMPT_FROM_BOTH_FLAGS = {"04-stale-refuses-to-resume"}


def test_the_fixtures_outside_the_both_flags_rule_are_a_known_set():
    """`test_a_freshness_verdict_needs_both_dirty_flags` applies to board fixtures only, and the
    exemption used to be visible as a skip line. Filtering hid it, so it is asserted instead.

    **Measured rather than inherited.** The old skip's docstring said fixtures 01, 04 and 11 predate
    the convention. In fact only `04-stale-refuses-to-resume` states a dirty flag at all outside the
    board fixtures, and it states one of the two; 01 and 11 state none, so they are not exempt from
    this rule — they never reach it. The first version of this assertion carried the docstring's three
    guessed names and failed on the real one, which is the check doing its job on its own author.

    Retrofitting 04 would edit inputs pinning another slice's behaviour, so it stays a known gap. If a
    NEW fixture starts comparing fingerprints outside the rule, this fails and someone decides.

    A fixture stating both flags keeps the rule wherever it sits, so only one stating a single flag
    counts: fixtures 55-65 (card 128) compare fingerprints outside the board set and state both."""
    exempt = {m.parent.name for m in FIXTURES} - {m.parent.name for m in BOARD_FIXTURES}
    carries_a_flag = set()
    for name in exempt:
        d = json.loads((SKILL_DIR / "self-test" / name / "manifest.json").read_text())
        if ("working_tree_dirty" in d) != ("working_tree_dirty_at_capture" in d):
            carries_a_flag.add(name)
    assert carries_a_flag == EXEMPT_FROM_BOTH_FLAGS, (
        f"the set of fixtures comparing fingerprints outside the both-flags rule changed: "
        f"expected {sorted(EXEMPT_FROM_BOTH_FLAGS)}, found {sorted(carries_a_flag)}")



def _left_right(name):
    return json.loads((SKILL_DIR / "self-test" / name / "manifest.json").read_text())["left_right"]


# `git rev-list --count <recorded>..HEAD` succeeds for any commit the object store holds, so it counts
# from a squash-merged branch and reads 0 for a tree reset behind the snapshot
# (plugin-dev:skill-reviewer, 2026-11-09). One `--left-right` call separates the cases.
DISTANCE_FIXTURES = ["41-stale-off-heads-history", "42-stale-behind-the-snapshot"]


@pytest.mark.parametrize("name, left_right", [
    ("41-stale-off-heads-history", [3, 5]),
    ("42-stale-behind-the-snapshot", [3, 0]),
], ids=["diverged", "behind"])
def test_the_distance_tells_behind_and_diverged_apart(name, left_right):
    assert _left_right(name) == left_right


@pytest.mark.parametrize("name", DISTANCE_FIXTURES)
def test_a_distance_fixture_resumes_stale(name):
    assert "RESUME-STALE" in _outcomes(SKILL_DIR / "self-test" / name / "manifest.json"), name


@pytest.mark.parametrize("name", DISTANCE_FIXTURES)
def test_a_distance_fixture_verdict_names_the_tree_state(name):
    d = json.loads((SKILL_DIR / "self-test" / name / "manifest.json").read_text())
    assert "working tree" in d["expected_guard"], f"{name}: the verdict names the tree state"


@pytest.mark.parametrize("phrase", [
    "rev-list --count --left-right <recorded>...HEAD",
    "not in HEAD's history",
    "behind it (reset or checked out backwards)",
])
def test_bootstrap_teaches_the_left_right_distance(phrase):
    assert phrase in (SKILL_DIR / "references" / "bootstrap.md").read_text(), phrase


LOCATE_FIXTURES = _subset(lambda m: bool(set(_outcomes(m)) & LOCATE), "resume-by-card")


@pytest.mark.parametrize("token", sorted(LOCATE | CARD))
def test_every_resume_by_card_outcome_has_a_fixture(token):
    """Each outcome of resuming by card is a promise in the feature's DISCUSS (card 128); one with no
    fixture is a promise nothing holds the prose to."""
    assert any(token in _outcomes(m) for m in FIXTURES), f"no fixture expects {token}"


@pytest.mark.parametrize("manifest", FIXTURES, ids=lambda p: p.parent.name)
def test_a_locate_outcome_appears_exactly_when_a_card_was_named(manifest):
    """`/phil:resume <card>` reports one LOCATE outcome every run; with no argument it behaves as it did
    before card 128 and reports none. Judged per run."""
    named = "card_argument" in json.loads(manifest.read_text())
    for run in _runs(manifest):
        locate = run & LOCATE
        if named:
            assert len(locate) == 1, f"{manifest.parent.name} names a card but a run reports {sorted(locate)}"
        else:
            assert not locate, f"{manifest.parent.name} names no card but expects {sorted(locate)}"


@pytest.mark.parametrize("manifest", LOCATE_FIXTURES, ids=lambda p: p.parent.name)
def test_a_card_outcome_stands_only_beside_a_snapshot_read_outside_the_cards_worktree(manifest):
    """A snapshot in the named card's own worktree is that card's by its folder name, so it gets no
    card line; `ARGUMENT-UNUSED` names no card to compare; `RECONSTRUCT` read no snapshot."""
    for run in _runs(manifest):
        if run & CARD:
            assert len(run & CARD) == 1, f"{manifest.parent.name} expects {sorted(run & CARD)} in one run"
            assert run & {"RESUME-CURRENT", "RESUME-STALE"}, \
                f"{manifest.parent.name} expects a card outcome where no snapshot was read"
            assert run & {"NO-CARD-WORKTREE", "CARD-WORKTREE-DECLINED", "CARD-WORKTREE-REFUSED"}, \
                f"{manifest.parent.name} expects a card outcome beside {sorted(run & LOCATE)}"


@pytest.mark.parametrize("manifest", LOCATE_FIXTURES, ids=lambda p: p.parent.name)
def test_a_resume_by_card_fixture_supplies_the_worktree_list(manifest):
    """The match is by folder name in `git worktree list --porcelain` (D1); a fixture that omits the
    list asserts an outcome drawn from nothing. `ARGUMENT-UNUSED` reads no list, and is exempt."""
    d = json.loads(manifest.read_text())
    assert "shell_root" in d, f"{manifest.parent.name} names a card but supplies no shell_root"
    if all("ARGUMENT-UNUSED" in run for run in _runs(manifest)):
        return
    assert "worktree_list" in d, f"{manifest.parent.name} names a card but supplies no worktree_list"


@pytest.mark.parametrize("phrase", [
    "## 0. Given an argument: find the card's worktree first",
    "## 1–4. The freshness verdict",
    "## 4b. Whose work the snapshot is",
    "`AskUserQuestion`",
    "`issue-<n>-`",
    "git worktree list --porcelain",
    "EnterWorktree",
    "`locked`",
    "`prunable`",
    "`worktree-issue-<m>-`",
])
def test_bootstrap_teaches_resuming_by_card(phrase):
    assert phrase in (SKILL_DIR / "references" / "bootstrap.md").read_text(), phrase


@pytest.mark.parametrize("phrase", [
    "argument-hint:",
    "EnterWorktree",
    "Bash(git worktree list:*)",
])
def test_resume_command_grants_the_move(phrase):
    command = SKILL_DIR.parent.parent / "commands" / "resume.md"
    assert phrase in command.read_text().split("\n---", 1)[0], phrase


# Kept last: it reads SUBSETS at collection, so a subset registered below it would go unguarded.
@pytest.mark.parametrize("label", sorted(SUBSETS))
def test_every_subset_is_non_empty(label):
    """The hazard introduced by replacing skips with filters: a predicate that matches nothing makes
    every test over it pass without running. A skip at least printed a line; a filter is silent.

    So an empty subset fails here. This is the only assertion in the file that exists to protect the
    other assertions rather than the fixtures."""
    assert SUBSETS[label], f"the {label!r} subset matched no fixture — the filter is broken, not the corpus"
