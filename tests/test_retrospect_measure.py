"""`skills/retrospect/scripts/retrospect-measure.py`, which `/phil:retrospect` measures with (slice 01).

The report rests on numbers a reader can reproduce, so the script makes every forge read itself and keeps
the exact command behind each number: a cause with no command is refused, not printed (AC1.1). Both forges
normalize to one record form, so one span reads the same on GitHub and GitLab (AC1.5). Touch time comes
from commit timestamps under a rule the report states (D14), because no source gives one.

The forge here is a fake: synthetic card 7, the same work on both forges (D22: synthetic data only).

Written 2026-12-04, with slice 01 of `docs/feature/retrospect/`.
"""
import importlib.util
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "skills" / "retrospect" / "scripts" / "retrospect-measure.py"
SELF_TEST = REPO / "skills" / "retrospect" / "self-test"
NOW = datetime(2026, 11, 5, 12, 0, tzinfo=timezone.utc)


def _module():
    spec = importlib.util.spec_from_file_location("retrospect_measure", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules["retrospect_measure"] = module
    spec.loader.exec_module(module)
    return module


rm = _module()

# --- the synthetic card: claimed, two merges (the second a fix), five pipelines (two failed) ------------

CLAIMED = "2026-11-02T08:00:00Z"
CLOSED = "2026-11-04T17:00:00Z"
PEOPLE = ("Alice Example", "alice@example.invalid", "bob-handle")

PRS = [
    {"n": 10, "title": "Add the widget", "branch": "issue-7-widget", "created": "2026-11-02T12:00:00Z",
     "merged": "2026-11-03T10:00:00Z", "sha": "m10", "labels": [],
     "commits": [("a1", "2026-11-02T09:30:00Z"), ("a2", "2026-11-02T10:00:00Z"), ("a3", "2026-11-02T11:00:00Z")]},
    {"n": 11, "title": "fix: widget crash on empty input", "branch": "issue-7-fix", "created": "2026-11-03T14:00:00Z",
     "merged": "2026-11-04T09:00:00Z", "sha": "m11", "labels": [],
     "commits": [("b1", "2026-11-03T13:00:00Z"), ("b2", "2026-11-03T13:45:00Z")]},
]
UNRELATED_PR = {"n": 12, "title": "Other work", "branch": "issue-70-other", "created": "2026-11-02T12:00:00Z",
                "merged": "2026-11-02T13:00:00Z", "sha": "m12", "labels": [], "commits": [("c1", "2026-11-02T12:30:00Z")]}

RUNS = {  # keyed by branch or merge sha
    "issue-7-widget": [(6, "failure", "2026-11-01T10:00:00Z", "2026-11-01T10:30:00Z"),  # before every span
                       (1, "failure", "2026-11-02T12:00:00Z", "2026-11-02T12:30:00Z"),
                       (2, "success", "2026-11-02T13:00:00Z", "2026-11-02T13:20:00Z")],
    "m10": [(3, "failure", "2026-11-03T10:00:00Z", "2026-11-03T10:40:00Z")],
    "issue-7-fix": [(4, "success", "2026-11-03T14:00:00Z", "2026-11-03T14:20:00Z")],
    "m11": [(5, "success", "2026-11-04T09:00:00Z", "2026-11-04T09:30:00Z")],
}


class GitHubFake:
    def __init__(self, fail=None):
        self.calls = []
        self.fail = fail

    def __call__(self, argv):
        self.calls.append(list(argv))
        if self.fail and self.fail in " ".join(argv):
            raise rm.ForgeError(argv, "HTTP 401: Bad credentials")
        if argv[:3] == ["gh", "api", "graphql"]:
            return json.dumps({"data": {"repository": {"issue": {
                "createdAt": "2026-11-01T00:00:00Z", "closedAt": CLOSED,
                "timelineItems": {"totalCount": 3, "nodes": [
                    {"__typename": "AssignedEvent", "createdAt": CLAIMED,
                     "assignee": {"login": PEOPLE[2], "name": PEOPLE[0]}},
                    {"__typename": "CrossReferencedEvent", "createdAt": "2026-11-02T12:00:00Z",
                     "isCrossRepository": False, "source": {"number": 10}},
                    {"__typename": "ClosedEvent", "createdAt": CLOSED}]}}}}})
        if argv[:3] == ["gh", "pr", "list"]:
            return json.dumps([
                {"number": p["n"], "title": p["title"], "headRefName": p["branch"], "createdAt": p["created"],
                 "mergedAt": p["merged"], "labels": [{"name": n} for n in p["labels"]],
                 "mergeCommit": {"oid": p["sha"]}, "author": {"login": PEOPLE[2]}}
                for p in PRS + [UNRELATED_PR]])
        if argv[:3] == ["gh", "pr", "view"]:
            p = next(p for p in PRS + [UNRELATED_PR] if str(p["n"]) == argv[3])
            return json.dumps({"commits": [
                {"oid": sha, "authoredDate": at, "committedDate": "2026-11-05T00:00:00Z",
                 "authors": [{"name": PEOPLE[0], "email": PEOPLE[1], "login": PEOPLE[2]}]}
                for sha, at in p["commits"]]})
        if argv[:3] == ["gh", "repo", "view"]:
            return json.dumps({"defaultBranchRef": {"name": "main"}})
        if argv[:3] == ["gh", "issue", "list"]:
            return "[]"
        if argv[:3] == ["gh", "run", "list"] and "--event" in argv:
            return "[]"
        if argv[:3] == ["gh", "run", "list"]:
            key = argv[argv.index("--branch") + 1] if "--branch" in argv else argv[argv.index("--commit") + 1]
            return json.dumps([{"databaseId": i, "conclusion": c, "createdAt": s, "updatedAt": e,
                                "displayTitle": PEOPLE[0]} for i, c, s, e in RUNS.get(key, [])])
        raise AssertionError(f"unexpected call {argv}")


class GitLabFake:
    def __init__(self, fail=None):
        self.calls = []
        self.fail = fail

    def __call__(self, argv):
        self.calls.append(list(argv))
        if self.fail and self.fail in " ".join(argv):
            raise rm.ForgeError(argv, "404 Not Found")
        assert argv[:4] == ["glab", "api", "--hostname", "gitlab.example.invalid"], argv
        path = argv[-1]
        listing = "--paginate" in argv
        proj = "projects/acme%2Fwidgets/"
        if path == proj[:-1]:
            return json.dumps({"id": 1, "default_branch": "main"})
        assert path.startswith(proj), path
        rest = path[len(proj):]
        if rest.startswith("issues?"):
            assert listing, "a list read must paginate"
            return "[]"
        if rest.startswith("pipelines?source=schedule"):
            assert listing, "a list read must paginate"
            return "[]"
        if rest == "issues/7":
            return json.dumps({"iid": 7, "created_at": "2026-11-01T00:00:00Z", "closed_at": CLOSED,
                               "author": {"name": PEOPLE[0]}})
        if rest.startswith("issues/7/resource_label_events"):
            return json.dumps([{"action": "add", "created_at": CLAIMED, "label": {"name": "status::in progress"},
                                "user": {"username": PEOPLE[2]}},
                               {"action": "add", "created_at": "2026-11-01T01:00:00Z", "label": {"name": "bug"}}])
        if rest.startswith("issues/7/related_merge_requests"):
            return json.dumps([_mr(PRS[0])])
        if rest.startswith("merge_requests?"):
            assert listing, "a list read must paginate"
            rows = [_mr(p) for p in PRS + [UNRELATED_PR]]
            return json.dumps(rows[:1]) + json.dumps(rows[1:])
        m = re.match(r"merge_requests/(\d+)/commits", rest)
        if m:
            p = next(p for p in PRS + [UNRELATED_PR] if p["n"] == int(m.group(1)))
            return json.dumps([{"id": sha, "authored_date": at, "committed_date": "2026-11-05T00:00:00Z",
                                "author_name": PEOPLE[0], "author_email": PEOPLE[1]} for sha, at in p["commits"]])
        m = re.match(r"pipelines\?(ref|sha)=([^&]+)", rest)
        if m:
            status = {"failure": "failed", "success": "success"}
            return json.dumps([{"id": i, "status": status[c], "created_at": s, "updated_at": e,
                                "user": {"name": PEOPLE[0]}} for i, c, s, e in RUNS.get(m.group(2), [])])
        raise AssertionError(f"unexpected path {path}")


def _mr(p):
    return {"iid": p["n"], "title": p["title"], "source_branch": p["branch"], "created_at": p["created"],
            "merged_at": p["merged"], "state": "merged", "labels": p["labels"], "merge_commit_sha": p["sha"],
            "squash_commit_sha": None, "sha": "head-" + p["sha"], "author": {"name": PEOPLE[0]}}


def _github(fake=None):
    fake = fake or GitHubFake()
    return rm.collect_github(fake, "acme/widgets", card=7, now=NOW), fake


def _gitlab(fake=None):
    fake = fake or GitLabFake()
    return rm.collect_gitlab(fake, "gitlab.example.invalid", "acme/widgets", card=7,
                             claim_label="status::in progress", now=NOW), fake


def _report(records):
    return rm.render(rm.measure(records))


def _section(report, heading):
    body = report.split(heading, 1)[1]
    return re.split(r"\n(?=[A-Z][A-Z ,]+\n)", body, maxsplit=1)[0]


# --- the touch-time rule (D14) ---------------------------------------------------------------------------

def _at(hhmm):
    return datetime(2026, 11, 2, int(hhmm[:2]), int(hhmm[3:]), tzinfo=timezone.utc)


def test_commits_under_the_gap_join_one_stretch_credited_from_the_lead_in():
    hours = rm.touch_hours([_at("09:30"), _at("10:00"), _at("11:00")], gap_minutes=120, lead_minutes=30)
    assert hours == pytest.approx(2.0)


def test_a_gap_at_or_over_the_threshold_starts_a_new_stretch():
    hours = rm.touch_hours([_at("09:00"), _at("11:00"), _at("11:30")], gap_minutes=120, lead_minutes=30)
    assert hours == pytest.approx(0.5 + 1.0)


def test_a_lone_commit_counts_its_lead_in_only():
    assert rm.touch_hours([_at("09:00")], gap_minutes=120, lead_minutes=30) == pytest.approx(0.5)


def test_no_commits_is_no_touch_time():
    assert rm.touch_hours([], gap_minutes=120, lead_minutes=30) == 0


def test_the_rule_is_stated_in_the_limits_with_its_numbers():
    limits = _section(_report(_github()[0]), "LIMITS")
    assert "less than 2 h apart" in limits and "30 min before" in limits


# --- AC1.1 every cause carries its numbers and a command that reproduces them --------------------------

def test_every_cause_carries_numbers_and_a_reproducing_command():
    report = _report(_github()[0])
    causes = _section(report, "CONTRIBUTING CAUSES")
    blocks = re.findall(r"^\s*[│ ]*[├└]─ (\d+) (.+?)\n((?:.*\n)*?)(?=^\s*[│ ]*[├└]─ \d+ |^\s*[├└]─ [a-z]|\Z)",
                        causes, re.M)
    assert len(blocks) == 6, causes
    for _rank, line, body in blocks:
        assert re.search(r"\d", line), line
        assert re.search(r"evidence +(gh|glab) ", body), f"cause '{line}' carries no command:\n{body}"


def test_a_cause_whose_records_name_no_command_is_refused():
    records, _ = _github()
    records["commands"]["pipelines"] = []
    with pytest.raises(rm.MissingEvidence, match="pipelines"):
        rm.measure(records)


def test_the_commands_are_the_ones_the_script_ran():
    records, fake = _github()
    ran = {" ".join(c) for c in fake.calls}
    for family, commands in records["commands"].items():
        for command in commands:
            assert rm.shell_split(command) in [c for c in fake.calls], (family, command)
    assert ran


# --- AC1.2 causes in order of time lost ----------------------------------------------------------------

def test_causes_rank_by_hours_lost():
    report = _report(_github()[0])
    causes = _section(report, "CONTRIBUTING CAUSES")
    ranked = [(int(r), float(h)) for r, h in re.findall(r"[├└]─ (\d+) .*?(\d+\.\d) h", causes)]
    assert [r for r, _ in ranked] != [], causes
    by_rank = [h for _, h in sorted(ranked)]
    assert by_rank == sorted(by_rank, reverse=True), ranked
    assert sorted(by_rank, reverse=True)[:3] == [42.2, 25.5, 8.0]


def test_pauses_between_stretches_of_work_are_a_wait():
    """Between 11:00 on day one and 13:00 on day two the branch sat idle: 26 h less the 30 min lead-in."""
    causes = _section(_report(_github()[0]), "CONTRIBUTING CAUSES")
    assert re.search(r"25\.5 h  the branch sat idle between stretches of work", causes), causes
    assert "1 pause · longest 25.5 h" in causes


def test_a_cause_under_three_minutes_is_none_found():
    records, _ = _github()
    for merge in records["merges"]:
        merge["merged_at"] = max(c["authored_at"] for c in records["commits"] if c["merge"] == merge["id"])
    report = _report(records)
    assert "waited between their last commit" not in report
    assert "none found:" in report and "merges waiting on their last commit" in report.split("none found:", 1)[1]


def test_categories_sort_by_their_summed_hours():
    causes = _section(_report(_github()[0]), "CONTRIBUTING CAUSES")
    order = re.findall(r"^\s*[├└]─ ([a-z]+) \.", causes, re.M)
    assert order == ["waits", "process", "pipeline"], order


def test_the_headline_splits_touch_from_wait():
    head = _section(_report(_github()[0]), "WHERE THE TIME WENT")
    assert re.search(r"touch .* 3\.2 h +6%", head), head
    assert re.search(r"wait .* 53\.8 h +94%", head), head
    assert "flow efficiency 6%" in head


def test_the_span_runs_from_the_claim_to_the_close():
    report = _report(_github()[0])
    assert "57.0 h wall clock" in report.splitlines()[0] + report.splitlines()[1]


def test_merges_after_the_close_extend_the_span_and_no_cause_outgrows_it():
    """A card closed before its last linked merge: the span runs to that merge, and every cause fits."""
    records, _ = _github()
    records["card"]["closed_at"] = "2026-11-03T12:00:00Z"
    records["span"]["end"] = "2026-11-03T12:00:00Z"
    fixed = rm.respan(records)
    assert fixed["span"]["end"] == "2026-11-04T09:00:00Z"
    result = rm.measure(fixed)
    assert all(c["hours"] <= result["elapsed"] for c in result["causes"])
    assert "open-after-merge" not in {c["key"] for c in result["causes"]}


def test_no_cause_counts_hours_outside_the_span():
    records, _ = _github()
    records["span"]["start"] = "2026-11-03T00:00:00Z"
    result = rm.measure(records)
    wait = next(c for c in result["causes"] if c["key"] == "merge-wait")
    assert wait["hours"] == pytest.approx(10.0 + 19.25)


def test_a_cause_with_no_hours_is_listed_unranked():
    records, _ = _github()
    result = rm.measure(records)
    result["causes"].append({"key": "x", "category": "planning", "hours": None,
                             "line": "planning documents grew", "numbers": "2 documents", "family": "commits"})
    report = rm.render(result)
    assert "unranked" in report and "planning documents grew" in report.split("unranked", 1)[1]


# --- AC1.3 the report ends with its limits -------------------------------------------------------------

def test_the_report_ends_with_its_limits():
    report = _report(_github()[0])
    headings = re.findall(r"^([A-Z][A-Z ,]+)$", report, re.M)
    assert headings[-1] == "LIMITS"
    assert headings == ["WHERE THE TIME WENT", "CONTRIBUTING CAUSES, BY MEASURED TIME LOST", "LIMITS"]
    limits = _section(report, "LIMITS")
    for needed in ("counted without reading", "wall clock, nights and weekends included", "one data point",
                   "not counted"):
        assert needed in limits, needed


def test_the_limits_say_how_merges_join_a_card_and_what_large_commits_hide():
    limits = _section(_report(_github()[0]), "LIMITS")
    assert "a merge joins the card when it closes or mentions it, or its branch names it" in limits
    assert "work committed in a few large commits reads as wait" in limits


def test_a_days_span_does_not_explain_card_linking():
    records = rm.collect_github(GitHubFake(), "acme/widgets", days=3, now=NOW)
    assert "joins the card" not in _section(_report(records), "LIMITS")


def test_a_list_that_fills_its_page_is_named_in_the_limits():
    records, _ = _github()
    records["truncated"] = ["pull requests"]
    assert "pull requests: the read filled its page" in _section(_report(records), "LIMITS")


# --- AC1.4 the run writes nothing ----------------------------------------------------------------------

def test_every_github_call_is_a_read():
    _, fake = _github()
    for call in fake.calls:
        joined = " ".join(call)
        assert call[:3] in (["gh", "api", "graphql"], ["gh", "pr", "list"], ["gh", "pr", "view"],
                            ["gh", "run", "list"], ["gh", "repo", "view"], ["gh", "issue", "list"]), call
        assert "mutation" not in joined
        if call[:3] == ["gh", "api", "graphql"]:
            assert joined.split("query=", 1)[1].lstrip().startswith("query"), call


def test_every_gitlab_call_is_a_get_naming_its_host():
    _, fake = _gitlab()
    for call in fake.calls:
        assert call[:3] == ["glab", "api", "--hostname"], call
        assert set(call[4:-1]) <= {"--paginate"}, call
        assert not {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"} & set(call), call


def test_the_script_opens_nothing_for_writing():
    source = SCRIPT.read_text()
    assert not re.search(r"open\([^)]*['\"][wax]", source)
    assert "write_text" not in source and "write_bytes" not in source


# --- AC1.5 one span, both forges, one report shape -----------------------------------------------------

def _shape(report):
    """The report with each run of command lines collapsed to one marker: the forges take different reads."""
    lines = []
    for line in report.splitlines():
        if re.match(r"^[\s│]*(evidence +)?(gh |glab |\(\+\d+ more)", line):
            if lines and lines[-1] == "<command>":
                continue
            line = "<command>"
        lines.append(line)
    report = "\n".join(lines)
    report = re.sub(r"\b(GitHub|GitLab)\b", "<forge>", report)
    report = re.sub(r"\b(pull|merge) requests?\b", "<merge>", report)
    return report


def test_github_and_gitlab_yield_the_same_report():
    assert _shape(_report(_github()[0])) == _shape(_report(_gitlab()[0]))


def test_gitlab_list_reads_paginate_and_join_their_pages():
    records, fake = _gitlab()
    assert sorted(m["id"] for m in records["merges"]) == [10, 11]
    assert not records["truncated"]
    lists = [c for c in fake.calls if "?" in c[-1]]
    assert lists and all("--paginate" in c for c in lists), lists


def test_concatenated_pages_parse_as_one_list():
    assert rm.load_pages('[1, 2][3]\n[4]') == [1, 2, 3, 4]
    assert rm.load_pages('{"a": 1}') == {"a": 1}


def test_gitlab_claim_is_the_first_add_of_the_claim_label():
    records, _ = _gitlab()
    assert records["card"]["claimed_at"] == CLAIMED


# --- AC1.6 no cause names a person or a session --------------------------------------------------------

@pytest.mark.parametrize("collect", [_github, _gitlab])
def test_no_person_reaches_the_report(collect):
    records, _ = collect()
    dumped = json.dumps(records)
    report = _report(records)
    for name in PEOPLE:
        assert name not in dumped and name not in report, name


def test_no_title_reaches_the_report():
    report = _report(_github()[0])
    assert "widget crash" not in report and "Add the widget" not in report


def test_no_cause_names_a_session():
    causes = _section(_report(_github()[0]), "CONTRIBUTING CAUSES")
    assert "session" not in causes.lower()


# --- which merges belong to the card -------------------------------------------------------------------

def test_a_card_owns_merges_it_references_or_whose_branch_names_it():
    records, _ = _github()
    assert sorted(m["id"] for m in records["merges"]) == [10, 11]


@pytest.mark.parametrize("branch,owned", [
    ("issue-7-widget", True), ("worktree-issue-7-widget", True), ("7-widget", True), ("feature/issue-7", True),
    ("issue-70-other", False), ("17-widget", False), ("issue-7x", False)])
def test_the_branch_rule(branch, owned):
    assert rm.branch_names_card(branch, 7) is owned


@pytest.mark.parametrize("title,labels,fix", [
    ("fix: widget crash", [], True), ("Fix the parser", [], True), ("fix(parser): x", [], True),
    ("hotfix login", [], True), ("Revert \"Add x\"", [], True), ("Bugfix for y", [], True),
    ("Add a prefix option", [], False), ("Affix the label", [], False), ("Add x", ["bug"], True)])
def test_a_fix_up_is_named_by_its_title_or_a_bug_label(title, labels, fix):
    assert rm.is_fix(title, labels) is fix


def test_the_first_merge_is_never_a_fix_up():
    records, _ = _github()
    first = min(records["merges"], key=lambda m: m["merged_at"])
    assert first["fix"] is False


# --- the last N days ------------------------------------------------------------------------------------

def test_a_days_span_takes_the_merges_inside_it():
    fake = GitHubFake()
    records = rm.collect_github(fake, "acme/widgets", days=3, now=NOW)
    assert records["span"]["label"] == "last 3 days"
    assert sorted(m["id"] for m in records["merges"]) == [10, 11, 12]
    assert records["card"] is None
    assert not any(c[:3] == ["gh", "api", "graphql"] for c in fake.calls)


def test_pipelines_outside_the_span_are_not_counted():
    result = rm.measure(_github()[0])
    assert (result["pipeline_count"], result["failed_count"]) == (5, 2)
    days = rm.measure(rm.collect_github(GitHubFake(), "acme/widgets", days=3, now=NOW))
    assert 6 not in {p["id"] for p in days["records"]["pipelines"] if rm.overlaps(p, days["records"]["span"])}
    assert "35 min each on average" in rm.render(result)


def test_a_pull_request_at_gh_s_commit_cap_is_named_truncated():
    many = dict(PRS[0], commits=[(f"z{i}", "2026-11-02T09:30:00Z") for i in range(100)])
    original = PRS[0]
    PRS[0] = many
    try:
        records, _ = _github()
    finally:
        PRS[0] = original
    assert "commits" in records["truncated"]


# --- sad paths -----------------------------------------------------------------------------------------

def _cli(*args, stdin=None):
    return subprocess.run([sys.executable, "-I", str(SCRIPT), *args], capture_output=True, text=True,
                          input=stdin, timeout=60)


def test_an_empty_span_says_so_and_stops():
    records, _ = _github()
    records["merges"], records["commits"], records["pipelines"] = [], [], []
    done = _cli("records", "-", stdin=json.dumps(records))
    assert done.returncode == 3, done
    assert "NOTHING-RECORDED" in done.stdout


def test_a_forge_error_stops_before_the_report_quoting_it():
    with pytest.raises(rm.ForgeError, match="Bad credentials"):
        _github(GitHubFake(fail="graphql"))


def test_the_cli_reports_a_forge_error_and_exits_2(monkeypatch, capsys):
    monkeypatch.setattr(rm, "run", GitHubFake(fail="graphql"))
    code = rm.main(["github", "--repo", "acme/widgets", "--card", "7", "--now", "2026-11-05T12:00:00Z"])
    out = capsys.readouterr().out
    assert code == 2 and "FORGE-ERROR" in out and "Bad credentials" in out
    assert "WHERE THE TIME WENT" not in out


def test_an_unexpected_failure_is_a_script_error_not_a_traceback(monkeypatch, capsys):
    monkeypatch.setattr(rm, "run", GitHubFake())
    code = rm.main(["github", "--repo", "no-slash", "--card", "7"])
    out = capsys.readouterr().out
    assert code == 1 and out.startswith("SCRIPT-ERROR"), out


def test_the_cli_needs_one_span():
    done = _cli("github", "--repo", "acme/widgets")
    assert done.returncode == 64


def test_records_round_trip_through_the_cli():
    records, _ = _github()
    done = _cli("records", "-", "--now", "2026-11-05T12:00:00Z", stdin=json.dumps(records))
    assert done.returncode == 0, done.stderr
    assert done.stdout == _report(records) + "\n"


# --- the self-test fixtures (synthetic data only, D22) -------------------------------------------------

FIXTURES = sorted(p for p in SELF_TEST.iterdir() if p.is_dir()) if SELF_TEST.exists() else []


def test_there_are_fixtures():
    assert {p.name for p in FIXTURES} >= {"01-every-cause-carries-evidence", "02-no-person-or-session"}


def _with_transcript(fixture, manifest, tmp_path):
    """Lay the fixture's transcript under a repo directory of its own, run `local` over the span, and return
    the records with the local families attached, plus every byte `local` printed."""
    repo = tmp_path / "repo"
    repo.mkdir()
    folder = tmp_path / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(repo))
    folder.mkdir(parents=True)
    text = (fixture / manifest["transcript"]).read_text().replace("{repo}", str(repo))
    (folder / "session.jsonl").write_text(text)
    records = json.loads((fixture / "records.json").read_text())
    span = rm.respan(records)["span"]
    done = _cli("local", "--repo-dir", str(repo), "--from", span["start"], "--to", span["end"],
                "--transcripts-dir", str(tmp_path / "projects"))
    assert done.returncode == 0, done.stdout + done.stderr
    command = rm.shell_join(["python3", "-I", str(SCRIPT), "local", "--repo-dir", str(repo), "--from", span["start"],
                             "--to", span["end"], "--transcripts-dir", str(tmp_path / "projects")])
    return rm.attach_local(records, json.loads(done.stdout), command), done.stdout


@pytest.mark.parametrize("fixture", FIXTURES, ids=lambda p: p.name)
def test_each_fixture_reaches_its_expected_report(fixture, tmp_path):
    manifest = json.loads((fixture / "manifest.json").read_text())
    printed = ""
    if "transcript" in manifest:
        records, printed = _with_transcript(fixture, manifest, tmp_path)
        done = _cli("records", "-", "--now", manifest["now"], stdin=json.dumps(records))
    else:
        done = _cli("records", str(fixture / "records.json"), "--now", manifest["now"])
    assert done.returncode == manifest["exit"], done.stdout + done.stderr
    for line in manifest["must_contain"]:
        assert line in done.stdout, line
    for word in manifest["must_not_contain"]:
        assert word not in done.stdout, word
        assert word not in printed, word
