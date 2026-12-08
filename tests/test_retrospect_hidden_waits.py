"""Slice 02 of `/phil:retrospect`: the waits the forge cannot see.

The run adds four local record families to slice 01's forge reads: session transcripts, read for times
alone (D4); the nWave execution log; commits that changed `CLAUDE.md` or a pipeline file inside the span;
and the size of the planning documents. Slice 01's dogfood added three forge changes: a date window that
clips any span (D25), a fix-up named by the bug card it closes or cites, and main-branch pipelines counted
apart from the rest. A merge whose branch begins `fix` is a fix-up (D27); fix merges sharing a branch stem
form one fix, so a fix that took several merges shows (D28); and a roadmap phase left open while later
phases ran replaces D26's schedule match (D29).

Everything here is synthetic: card 7 on an invented `acme/widgets` (D22).

Written 2026-12-08, with slice 02 of `docs/feature/retrospect/`.
"""
import json
import os
import re
import subprocess
from pathlib import Path

import pytest

import test_retrospect_measure as base

rm = base.rm
PHRASE = "ZEBRA-QUARTZ-LANTERN"  # a word no output may carry (AC2.2)
REASON = "SECRET-REASON-MARMALADE"  # free text in the nWave log, never printed


# --- transcripts ----------------------------------------------------------------------------------------

def _encode(path):
    return re.sub(r"[^A-Za-z0-9]", "-", str(path))


def _user(at, text, cwd, **extra):
    return {"type": "user", "timestamp": at, "cwd": cwd, "message": {"role": "user", "content": text}, **extra}


def _assistant(at, cwd, text=None, tool=None):
    content = [{"type": "text", "text": text or "done"}]
    if tool:
        content.append({"type": "tool_use", "id": tool[0], "name": tool[1], "input": {"q": PHRASE}})
    return {"type": "assistant", "timestamp": at, "cwd": cwd, "message": {"role": "assistant", "content": content}}


def _result(at, cwd, tool_id):
    return {"type": "user", "timestamp": at, "cwd": cwd,
            "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": tool_id,
                                                     "content": f"answer {PHRASE}"}]}}


def write_transcripts(root, repo):
    """Two transcripts in the repo, one in another: four waits inside the repo, 23.7 h in all."""
    repo, worktree, other = str(repo), f"{repo}/.claude/worktrees/issue-7-widget", "/work/elsewhere"
    main = [
        _assistant("2026-11-02T09:00:00Z", repo),
        _user("2026-11-02T12:00:00Z", f"please carry on {PHRASE}", repo),  # 3 h
        _assistant("2026-11-02T12:10:00Z", repo, tool=("q1", "AskUserQuestion")),
        _result("2026-11-02T13:10:00Z", repo, "q1"),  # 1 h: an answer to a question
        _assistant("2026-11-02T13:15:00Z", repo, tool=("b1", "Bash")),
        _result("2026-11-02T13:16:00Z", repo, "b1"),  # a tool result, no wait
        _assistant("2026-11-02T13:20:00Z", repo),
        _user("2026-11-02T13:21:00Z", "<command-name>/clear</command-name>", repo, isMeta=True),
        _user("2026-11-03T08:00:00Z", "<local-command-stdout>ok</local-command-stdout>", repo),
        _user("2026-11-03T08:00:00Z", f"morning {PHRASE}", repo),  # 18 h 40 min, overnight
    ]
    side = [_assistant("2026-11-03T10:00:00Z", worktree), _user("2026-11-03T11:00:00Z", "next", worktree)]  # 1 h
    foreign = [_assistant("2026-11-02T09:00:00Z", other), _user("2026-11-02T15:00:00Z", "x", other)]
    for cwd, name, rows in ((repo, "a", main), (worktree, "b", side), (other, "c", foreign)):
        folder = Path(root) / _encode(cwd)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{name}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))


# --- the nWave log --------------------------------------------------------------------------------------

def _event(sid, phase, at, status="EXECUTED", outcome="PASS"):
    return {"sid": sid, "p": phase, "s": status, "d": outcome, "t": at}


LOG = [
    _event("01-01", "RED", "2026-11-02T09:30:00Z"), _event("01-01", "GREEN", "2026-11-02T09:40:00Z"),
    _event("01-01", "COMMIT", "2026-11-02T09:50:00Z"),
    _event("01-02", "RED", "2026-11-02T10:00:00Z"),
    _event("01-02", "GREEN", "2026-11-02T10:10:00Z", "SKIPPED", f"BLOCKED_BY_DEPENDENCY: {REASON}"),
    _event("01-02", "RED", "2026-11-02T14:10:00Z"),  # dispatched again 4 h later
    _event("01-02", "GREEN", "2026-11-02T14:20:00Z"), _event("01-02", "COMMIT", "2026-11-02T14:30:00Z"),
    _event("01-03", "RED", "2026-11-02T14:40:00Z"), _event("01-03", "GREEN", "2026-11-02T14:50:00Z"),
    _event("01-03", "COMMIT", "2026-11-03T02:20:00Z"),
    _event("01-04", "RED", "2026-11-03T03:00:00Z"),
    _event("02-01", "RED", "2026-11-03T08:00:00Z"),  # phase 02 starts and ends inside phase 01
    _event("02-01", "COMMIT", "2026-11-03T09:00:00Z"),
    _event("01-04", "COMMIT", "2026-11-04T07:00:00Z"),  # phase 01 stays open 23 h past phase 02's start
]
SCHEDULES = [{"id": 90, "created_at": "2026-11-03T01:30:00Z", "updated_at": "2026-11-03T02:00:00Z", "failed": False},
             {"id": 91, "created_at": "2026-10-20T01:30:00Z", "updated_at": "2026-10-20T02:00:00Z", "failed": True}]


def write_feature(repo, delta_kb=120, roadmap_kb=50):
    feature = Path(repo) / "docs" / "feature" / "widget"
    (feature / "deliver").mkdir(parents=True, exist_ok=True)
    (feature / "deliver" / ("execution" + "-log.json")).write_text(
        json.dumps({"schema_version": "3.0", "feature_id": "widget", "events": LOG}))
    (feature / "feature-delta.md").write_text("x" * delta_kb * 1024)
    (feature / "deliver" / "roadmap.json").write_text("y" * roadmap_kb * 1024)
    return "widget"


# --- a real git history ---------------------------------------------------------------------------------

def _git(repo, *args, at=None):
    env = dict(os.environ, GIT_AUTHOR_NAME="A", GIT_AUTHOR_EMAIL="a@example.invalid", GIT_COMMITTER_NAME="A",
               GIT_COMMITTER_EMAIL="a@example.invalid")
    if at:
        env.update(GIT_AUTHOR_DATE=at, GIT_COMMITTER_DATE=at)
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=env,
                          check=True).stdout.strip()


def make_repo(tmp_path):
    """Four commits: CLAUDE.md before the span, CLAUDE.md and the pipeline inside it, and plain code."""
    repo = tmp_path / "acme-widgets"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    shas = {}
    for key, path, at in (("before", "CLAUDE.md", "2026-11-01T10:00:00Z"),
                          ("rules", "CLAUDE.md", "2026-11-02T10:00:00Z"),
                          ("pipeline", ".gitlab-ci.yml", "2026-11-03T09:00:00Z"),
                          ("code", "src/app.py", "2026-11-03T10:00:00Z")):
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(key)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", f"{key} {PHRASE}", at=at)
        shas[key] = _git(repo, "rev-parse", "HEAD")
    return repo, shas


@pytest.fixture
def world(tmp_path):
    repo, shas = make_repo(tmp_path)
    feature = write_feature(repo)
    transcripts = tmp_path / "projects"
    write_transcripts(transcripts, repo)
    return {"repo": repo, "shas": shas, "feature": feature, "transcripts": transcripts}


def _local(world, **overrides):
    args = dict(repo_dir=str(world["repo"]), start="2026-11-02T08:00:00Z", end="2026-11-04T17:00:00Z",
                feature=world["feature"], transcripts_dir=str(world["transcripts"]))
    args.update(overrides)
    return rm.collect_local(rm.run, **args)


def _records(world, **overrides):
    records, _ = base._github()
    local, command = _local(world, **overrides)
    records["local"] = local
    for family in local:
        records["commands"][family] = [command] if local[family] is not None else []
    records["schedules"] = SCHEDULES
    records["commands"]["schedules"] = ["gh run list -R acme/widgets --event schedule"]
    records["commits"].append({"sha": world["shas"]["rules"], "authored_at": "2026-11-02T09:59:00Z", "merge": 10})
    return records


def _cause(result, key):
    return next((c for c in result["causes"] if c["key"] == key), None)


# --- AC2.2 transcripts give times and counts, never a word ----------------------------------------------

def test_waits_on_a_human_reply_are_measured_from_the_transcripts(world):
    result = rm.measure(_records(world))
    wait = _cause(result, "human-wait")
    assert wait is not None
    assert wait["hours"] == pytest.approx(3 + 1 + 18 + 40 / 60 + 1)
    assert wait["category"] == "waits"
    assert "4 waits across 2 transcripts" in wait["numbers"]
    assert "18.7 h in gaps over 8 h" in wait["numbers"]


def test_a_transcript_from_another_repo_is_not_read(world):
    local, _ = _local(world)
    assert local["transcripts"]["count"] == 2


def test_a_wait_outside_the_span_is_not_counted(world):
    records = _records(world, start="2026-11-03T00:00:00Z")
    records["span"]["start"] = "2026-11-03T00:00:00Z"
    result = rm.measure(records)
    assert _cause(result, "human-wait")["hours"] == pytest.approx(8 + 1)  # the overnight wait, clipped


def test_no_word_of_a_transcript_reaches_the_records_or_the_report(world):
    records = _records(world)
    report = rm.render(rm.measure(records))
    assert PHRASE not in json.dumps(records)
    assert PHRASE not in report
    assert "AskUserQuestion" not in json.dumps(records)


# --- AC2.3 no transcripts on this machine ---------------------------------------------------------------

def test_no_transcripts_on_this_machine_says_the_waits_went_uncounted(world, tmp_path):
    records = _records(world, transcripts_dir=str(tmp_path / "nowhere"))
    report = rm.render(rm.measure(records))
    assert _cause(rm.measure(records), "human-wait") is None
    limits = base._section(report, "LIMITS")
    assert "no transcripts on this machine for this repo, so waits on a human reply went uncounted" in limits


def test_transcripts_that_begin_after_the_span_starts_say_so_rather_than_none_found(world):
    """Claude Code deletes old transcripts, so a span reaching back past them is partly uncounted, not quiet."""
    records = _records(world)
    records["span"]["start"], records["span"]["end"] = "2026-10-20T00:00:00Z", "2026-10-25T00:00:00Z"
    records["card"]["claimed_at"] = records["card"]["closed_at"] = None
    records["local"]["transcripts"]["count"], records["local"]["transcripts"]["waits"] = 0, []
    report = rm.render(rm.measure(records))
    assert "waits on a human reply" not in report.split("none found:", 1)[-1].split("\n", 1)[0]
    limits = base._section(report, "LIMITS")
    assert "transcripts on this machine begin 2026-11-02 09:00Z, so waits on a human reply before it went " \
           "uncounted; Claude Code deletes old transcripts" in limits


def test_transcripts_that_all_predate_the_span_are_found_not_absent(world):
    """Every transcript is older than the span: the limits say none falls in it, never that none exists."""
    for path in world["transcripts"].rglob("*.jsonl"):
        os.utime(path, (0, 0))
    records = _records(world, start="2026-12-01T00:00:00Z", end="2026-12-02T00:00:00Z")
    assert records["local"]["transcripts"]["found"] is True and records["local"]["transcripts"]["count"] == 0
    limits = base._section(rm.render(rm.measure(records)), "LIMITS")
    assert "no transcripts on this machine" not in limits
    assert "no transcript on this machine falls in the span, so waits on a human reply went uncounted" in limits


def test_a_named_feature_with_no_planning_documents_says_so(world):
    for name in ("feature-delta.md", "deliver/roadmap.json"):
        (world["repo"] / "docs" / "feature" / "widget" / name).unlink()
    limits = base._section(rm.render(rm.measure(_records(world))), "LIMITS")
    assert "not counted: planning documents, as the feature named holds none" in limits


def test_the_local_records_name_where_the_transcripts_begin(world):
    local, _ = _local(world)
    assert local["transcripts"]["earliest"] == "2026-11-02T09:00:00Z"


def test_records_from_slice_01_still_measure_and_name_every_family_unread():
    records, _ = base._github()
    limits = base._section(rm.render(rm.measure(records)), "LIMITS")
    for family in ("transcripts", "nWave log", "rule and pipeline changes", "planning documents"):
        assert f"not counted: {family}" in limits, family


# --- the nWave log --------------------------------------------------------------------------------------

def test_the_log_yields_steps_and_blocked_steps_without_its_free_text(world):
    records = _records(world)
    log = records["local"]["log"]
    assert [s["sid"] for s in log["steps"]] == ["01-01", "01-02", "01-03", "01-04", "02-01"]
    assert REASON not in json.dumps(records)
    blocked = _cause(rm.measure(records), "blocked")
    assert blocked["hours"] == pytest.approx(4.0)
    assert blocked["category"] == "process"
    assert "1 blocked step" in blocked["numbers"]


def test_the_headline_counts_the_steps(world):
    head = base._section(rm.render(rm.measure(_records(world))), "WHERE THE TIME WENT")
    assert re.search(r"steps +5 nWave steps · 1 blocked", head), head


def test_a_phase_left_open_while_later_phases_ran_is_a_wait(world):
    """Phase 01 stayed open from phase 02's start, 2026-11-03 08:00, to its own close the next day: 23 h."""
    cause = _cause(rm.measure(_records(world)), "phase-overlap")
    assert cause["hours"] == pytest.approx(23.0)
    assert cause["category"] == "waits"
    assert cause["line"] == "roadmap phases stayed open while later phases ran"
    assert cause["numbers"] == "1 phase open across 1 later one · 1 scheduled run in the span"


def test_a_phase_with_no_later_phase_inside_it_is_none_found(world):
    records = _records(world)
    records["local"]["log"]["steps"] = [s for s in records["local"]["log"]["steps"] if s["sid"].startswith("01-")]
    assert _cause(rm.measure(records), "phase-overlap") is None


def test_the_phase_rule_names_what_the_log_cannot_say(world):
    limits = base._section(rm.render(rm.measure(_records(world))), "LIMITS")
    assert "a roadmap phase stayed open when a later phase started and finished inside it; the log does not say " \
           "why: a scheduled check, a review or a wait on a person" in limits


def test_no_log_names_both_step_causes_uncounted(world):
    records = _records(world, feature=None)
    limits = base._section(rm.render(rm.measure(records)), "LIMITS")
    assert "not counted: nWave log" in limits
    assert _cause(rm.measure(records), "phase-overlap") is None


# --- rules and the pipeline changed during the delivery ------------------------------------------------

def test_commits_changing_the_rules_or_the_pipeline_inside_the_span_are_counted(world):
    records = _records(world)
    changes = records["local"]["rules"]
    assert sorted((c["rules"], c["pipeline"]) for c in changes) == [(False, True), (True, False)]
    cause = _cause(rm.measure(records), "rules-changed")
    assert cause["hours"] is None
    assert cause["numbers"] == "2 commits: 1 changed CLAUDE.md, 1 the pipeline · 1 from work outside the card"


def test_rule_changes_print_unranked(world):
    report = rm.render(rm.measure(_records(world)))
    assert "the rules or the pipeline changed during the delivery" in report.split("unranked", 1)[1]


def test_no_commit_message_reaches_the_records(world):
    assert PHRASE not in json.dumps(_records(world)["local"])


# --- planning documents --------------------------------------------------------------------------------

def test_a_planning_document_past_the_threshold_is_a_cause(world):
    cause = _cause(rm.measure(_records(world)), "documents")
    assert cause["hours"] is None and cause["category"] == "planning"
    assert cause["numbers"] == "feature delta 120 KB · roadmap 50 KB · threshold 100 KB"


def test_documents_under_the_threshold_are_none_found(world):
    write_feature(world["repo"], delta_kb=40, roadmap_kb=50)
    assert _cause(rm.measure(_records(world)), "documents") is None


# --- every local cause carries the command that reproduces it ------------------------------------------

def test_the_local_command_reproduces_the_local_records(world):
    local, command = _local(world)
    argv = rm.shell_split(command)
    assert argv[:2] == ["python3", "-I"] and argv[3] == "local"
    done = subprocess.run(argv, capture_output=True, text=True, timeout=60)
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout) == local


def test_every_local_cause_prints_its_evidence(world):
    report = rm.render(rm.measure(_records(world)))
    for line in ("steps stopped for a human reply", "blocked steps waited to be dispatched again",
                 "roadmap phases stayed open while later phases ran",
                 "the rules or the pipeline changed during the delivery", "planning documents grew past 100 KB"):
        block = report.split(line, 1)[1].split("─ ", 1)[0]
        assert "evidence  " in block, line


def test_a_local_cause_without_its_command_is_refused(world):
    records = _records(world)
    records["commands"]["transcripts"] = []
    with pytest.raises(rm.MissingEvidence, match="transcripts"):
        rm.measure(records)


def test_no_local_cause_names_a_person_or_a_session(world):
    causes = base._section(rm.render(rm.measure(_records(world))), "CONTRIBUTING CAUSES")
    assert "session" not in causes.lower()


# --- D25 a date window clips any span ------------------------------------------------------------------

def test_a_window_clips_a_card_span_and_skips_merges_outside_it():
    fake = base.GitHubFake()
    records = rm.collect_github(fake, "acme/widgets", card=7, now=base.NOW,
                                window=("2026-11-03T12:00:00Z", "2026-11-05T00:00:00Z"))
    assert [m["id"] for m in records["merges"]] == [11]
    assert not any(c[:4] == ["gh", "pr", "view", "10"] for c in fake.calls)
    assert records["span"]["start"] == "2026-11-03T12:00:00Z"
    assert "window" in records["span"]["label"]


def test_a_window_clips_a_gitlab_card_too():
    fake = base.GitLabFake()
    records = rm.collect_gitlab(fake, "gitlab.example.invalid", "acme/widgets", card=7, now=base.NOW,
                                claim_label="status::in progress",
                                window=("2026-11-03T12:00:00Z", "2026-11-05T00:00:00Z"))
    assert [m["id"] for m in records["merges"]] == [11]
    assert not any("merge_requests/10/commits" in c[-1] for c in fake.calls)


def test_the_window_is_stated_in_the_limits():
    records = rm.collect_github(base.GitHubFake(), "acme/widgets", card=7, now=base.NOW,
                                window=("2026-11-03T12:00:00Z", "2026-11-05T00:00:00Z"))
    limits = base._section(rm.render(rm.measure(records)), "LIMITS")
    assert "the span is clipped to the window 2026-11-03 12:00Z → 2026-11-05 00:00Z" in limits


def test_the_cli_takes_a_window():
    done = base._cli("github", "--repo", "acme/widgets", "--card", "7", "--from", "not-a-date")
    assert done.returncode == 64 and "USAGE" in done.stdout


# --- a fix-up is named by the bug card it closes or cites ---------------------------------------------

class BugCardGitHub(base.GitHubFake):
    """Pull request 11 is titled plainly but closes card 9, which carries the bug label."""

    def __call__(self, argv):
        if argv[:3] == ["gh", "pr", "list"]:
            rows = json.loads(super().__call__(argv))
            for row in rows:
                if row["number"] == 11:
                    row["title"] = "Handle empty input"
                    row["body"] = "Closes #9"
            return json.dumps(rows)
        if argv[:3] == ["gh", "issue", "list"]:
            self.calls.append(list(argv))
            return json.dumps([{"number": 9}])
        return super().__call__(argv)


def test_a_merge_citing_a_bug_card_is_a_fix_up():
    records = rm.collect_github(BugCardGitHub(), "acme/widgets", card=7, now=base.NOW)
    assert {m["id"]: m["fix"] for m in records["merges"]} == {10: False, 11: True}


def test_a_merge_citing_a_plain_card_is_not():
    class Plain(BugCardGitHub):
        def __call__(self, argv):
            if argv[:3] == ["gh", "issue", "list"]:
                self.calls.append(list(argv))
                return "[]"
            return super().__call__(argv)
    records = rm.collect_github(Plain(), "acme/widgets", card=7, now=base.NOW)
    assert {m["id"]: m["fix"] for m in records["merges"]} == {10: False, 11: False}


def test_the_bug_label_is_a_parameter():
    fake = BugCardGitHub()
    rm.collect_github(fake, "acme/widgets", card=7, now=base.NOW, bug_label="type::bug")
    issue_list = next(c for c in fake.calls if c[:3] == ["gh", "issue", "list"])
    assert issue_list[issue_list.index("--label") + 1] == "type::bug"


def test_no_body_reaches_the_records():
    records = rm.collect_github(BugCardGitHub(), "acme/widgets", card=7, now=base.NOW)
    assert "Closes" not in json.dumps(records)


# --- main-branch pipelines count apart from the rest ---------------------------------------------------

class MainGitHub(base.GitHubFake):
    """Runs read by a merge commit ran on main; runs read by a branch ran there."""

    def __call__(self, argv):
        out = super().__call__(argv)
        if argv[:3] == ["gh", "run", "list"] and "--commit" in argv:
            return json.dumps([dict(r, headBranch="main") for r in json.loads(out)])
        return out


def test_failed_main_branch_pipelines_are_a_cause_of_their_own():
    result = rm.measure(rm.collect_github(MainGitHub(), "acme/widgets", card=7, now=base.NOW))
    main = _cause(result, "failed-main")
    branch = _cause(result, "failed-pipelines")
    assert main["numbers"].startswith("1 of 2 main-branch runs failed")
    assert main["line"] == "main-branch pipelines failed after a merge"
    assert branch["numbers"].startswith("1 of 3 runs failed")


def test_the_headline_splits_main_from_branch_pipelines():
    head = base._section(rm.render(rm.measure(rm.collect_github(MainGitHub(), "acme/widgets", card=7,
                                                                 now=base.NOW))), "WHERE THE TIME WENT")
    assert "5 runs · 2 failed (40%) · main branch 1 of 2 failed" in head


# --- the reads stay reads ------------------------------------------------------------------------------

def test_the_local_reads_run_only_read_only_git(world, monkeypatch):
    calls = []

    def spy(argv):
        calls.append(argv)
        return rm.run(argv)
    rm.collect_local(spy, repo_dir=str(world["repo"]), start="2026-11-02T08:00:00Z", end="2026-11-04T17:00:00Z",
                     feature=world["feature"], transcripts_dir=str(world["transcripts"]))
    assert calls and all(c[0] == "git" and c[3] in ("rev-parse", "worktree", "log") for c in calls), calls
    assert not any(a.startswith("--output") for c in calls for a in c)


# --- D27 a fix is named by its branch; D28 a fix that took several merges ------------------------------

@pytest.mark.parametrize("branch,fix", [
    ("fix-listing", True), ("fix/listing", True), ("bugfix/listing", True), ("hotfix-login", True),
    ("someone/fix-listing", True), ("fixes-for-x", True),
    ("fixture-loader", False), ("prefix-option", False), ("issue-7-fix", False), ("feature-slice-01", False)])
def test_a_branch_beginning_fix_names_a_fix_up(branch, fix):
    assert rm.is_fix("Add the thing", [], branch=branch) is fix


def _merge(n, merged):
    return {"id": n, "created_at": merged, "merged_at": merged, "sha": f"m{n}", "fix": False}


def test_fix_merges_sharing_a_branch_stem_are_one_fix():
    merges = [_merge(1, "2026-11-02T10:00:00Z"), _merge(2, "2026-11-02T12:00:00Z"),
              _merge(3, "2026-11-02T14:00:00Z"), _merge(4, "2026-11-02T16:00:00Z"),
              _merge(5, "2026-11-02T18:00:00Z")]
    titles = {1: ("Slice 01", [], set(), "feature-slice-01"),
              2: ("Seed the model", [], set(), "fix-seed-model"),
              3: ("Finish the seed fix", [], set(), "fix-seed-model-finalize"),
              4: ("Format the probe", [], set(), "fix-probe"),
              5: ("Second half", [], set(), "fix-seed-model-m2")}
    marked = {m["id"]: (m["fix"], m.get("fix_of")) for m in rm._mark_fixups(merges, titles)}
    assert marked == {1: (False, None), 2: (True, 2), 3: (True, 2), 4: (True, 4), 5: (True, 2)}
    assert "fix-seed" not in json.dumps(merges)


def test_a_fix_that_took_several_merges_is_a_cause():
    records, _ = base._github()
    records["merges"].append({"id": 12, "created_at": "2026-11-04T10:00:00Z", "merged_at": "2026-11-04T12:00:00Z",
                              "sha": "m12", "fix": True, "fix_of": 11})
    for merge in records["merges"]:
        if merge["id"] == 11:
            merge["fix_of"] = 11
    records["commits"].append({"sha": "d1", "authored_at": "2026-11-04T11:00:00Z", "merge": 12})
    cause = _cause(rm.measure(records), "fix-flow")
    assert cause["category"] == "process"
    assert cause["line"] == "some fixes took more than one merge"
    assert cause["numbers"] == "2 fix merges form 1 fix · 1 took more than one merge, up to 2 · hours are the later merges' touch time"
    assert cause["hours"] == pytest.approx(0.5)


def test_the_limits_say_how_a_fix_is_named():
    limits = base._section(rm.render(rm.measure(base._github()[0])), "LIMITS")
    assert "fix-ups, named by a branch or a title beginning fix, bugfix or hotfix, a title beginning revert, a " \
        "bug label, or a bug card they close or cite" in limits
    assert "fix merges whose branch names repeat or extend an earlier fix's count as one fix" in limits


def test_a_later_phase_is_later_in_time_not_in_its_name(world):
    """Phase ids need no padding: phase 10 opening inside phase 9 still counts."""
    records = _records(world)
    for step in records["local"]["log"]["steps"]:
        step["sid"] = step["sid"].replace("01-", "9-").replace("02-", "10-")
    assert _cause(rm.measure(records), "phase-overlap")["hours"] == pytest.approx(23.0)


def test_a_second_merge_from_the_same_fix_branch_joins_its_fix():
    merges = [_merge(1, "2026-11-02T10:00:00Z"), _merge(2, "2026-11-02T12:00:00Z"), _merge(3, "2026-11-02T14:00:00Z")]
    titles = {1: ("Slice 01", [], set(), "feature-slice-01"), 2: ("Seed", [], set(), "fix-seed"),
              3: ("Seed again", [], set(), "fix-seed")}
    assert [m["fix_of"] for m in rm._mark_fixups(merges, titles)] == [None, 2, 2]


def test_a_branch_extending_a_slice_branch_joins_no_fix():
    merges = [_merge(1, "2026-11-02T10:00:00Z"), _merge(2, "2026-11-02T12:00:00Z"), _merge(3, "2026-11-02T14:00:00Z")]
    titles = {1: ("Slice 01", [], set(), "feature-slice-01"), 2: ("fix: the slice", [], set(), "feature-slice-01-2"),
              3: ("fix: no branch", [], set(), "")}
    assert [m["fix_of"] for m in rm._mark_fixups(merges, titles)] == [None, 2, 3]


def test_nested_phases_count_each_hour_once(world):
    """Phase 01 holds 02, which holds 03: the hours are the union, and two later phases are named, not three."""
    records = _records(world)
    records["local"]["log"]["steps"] = [
        {"sid": "01-01", "start": "2026-11-02T10:00:00Z", "end": "2026-11-02T20:00:00Z"},
        {"sid": "02-01", "start": "2026-11-02T11:00:00Z", "end": "2026-11-02T19:00:00Z"},
        {"sid": "03-01", "start": "2026-11-02T12:00:00Z", "end": "2026-11-02T13:00:00Z"}]
    cause = _cause(rm.measure(records), "phase-overlap")
    assert cause["hours"] == pytest.approx(9.0)
    assert cause["numbers"].startswith("2 phases open across 2 later ones")


def test_no_log_names_what_went_unmeasured(world):
    limits = base._section(rm.render(rm.measure(_records(world, feature=None))), "LIMITS")
    assert "not counted: nWave log, so blocked steps and phases left open went unmeasured" in limits


def test_records_without_fix_families_do_not_claim_none_found():
    records, _ = base._github()
    for merge in records["merges"]:
        merge.pop("fix_of", None)
    report = rm.render(rm.measure(records))
    none_found = report.split("none found:", 1)[1].split("\n", 1)[0] if "none found:" in report else ""
    assert "more than one merge" not in none_found
