"""Tests for `session-exchanges.py root` and `scan` — which worktree a snapshot belongs to.

Written BEFORE either subcommand, for card 89. `/phil:handoff` and `/phil:stack` resolved the snapshot
as `$(git rev-parse --show-toplevel)/.session-handoff.md`: the shell's worktree, whatever the session
worked in. A session that started in the main checkout and edited a linked worktree through absolute
paths wrote its snapshot beside the main checkout, fingerprinting a tree the work never touched; and
`/phil:resume` looked only at its own root, so it reconstructed past a snapshot one worktree over.

`root` answers *where did this session work*: every worktree it edited a file in or committed in, read
from its own transcript (the developer's definition, 2026-12-02). `scan` answers *what snapshots sit in
the other worktrees*, each judged against its own worktree's tree, never the shell's.

Every repository here is real: `git init`, `git worktree add`, real commits. The worktree list, the
prunable marker and the ahead/behind counts are what git prints, not what a fake assumes it prints.
"""

import importlib.util
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "session-exchanges.py"
SNAPSHOT = ".session-handoff.md"


def load():
    spec = importlib.util.spec_from_file_location("session_exchanges", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


se = load()


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def commit_file(where: Path, name: str, message: str) -> None:
    (where / name).write_text(f"{name}\n")
    git(where, "add", name)
    git(where, "commit", "-q", "-m", message)


def run(cwd: Path, *args: str):
    return subprocess.run(["python3", str(SCRIPT), *args], cwd=cwd, capture_output=True, text=True)


@pytest.fixture
def repo(tmp_path):
    """A main checkout with one commit, `.session-handoff.md` ignored, and two linked worktrees."""
    main = (tmp_path / "main").resolve()
    main.mkdir()
    git(main, "init", "-q", "-b", "main")
    git(main, "config", "user.email", "t@example.invalid")
    git(main, "config", "user.name", "T")
    (main / ".gitignore").write_text(f"{SNAPSHOT}\n.claude/\n")
    (main / "a.txt").write_text("a\n")
    git(main, "add", ".")
    git(main, "commit", "-q", "-m", "one")
    linked = {}
    for name in ("issue-1-one", "issue-2-two"):
        path = main / ".claude" / "worktrees" / name
        git(main, "worktree", "add", "-q", "-b", f"worktree-{name}", str(path))
        linked[name] = path
    return main, linked


class Session:
    """A session transcript holding the tool calls `root` reads, in Claude Code's JSONL shape."""

    def __init__(self, cwd: Path):
        self.records, self.tip, self.cwd = [], None, str(cwd)

    def _add(self, record):
        record.update(uuid=f"u{len(self.records):04d}", parentUuid=self.tip, isSidechain=False,
                      sessionId="s-test", cwd=self.cwd)
        self.records.append(record)
        self.tip = record["uuid"]

    def human(self, text):
        self._add({"type": "user", "message": {"role": "user", "content": text}})

    def call(self, name, tool_input, error=False, sidechain=False):
        tid = f"toolu_{len(self.records):04d}"
        self._add({"type": "assistant", "message": {"role": "assistant", "content": [
            {"type": "tool_use", "id": tid, "name": name, "input": tool_input}]}})
        if sidechain:
            self.records[-1]["isSidechain"] = True
        self._add({"type": "user", "message": {"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": tid, "content": "ok", **({"is_error": True} if error else {})}]}})

    def edit(self, path: Path, **kw):
        self.call("Edit", {"file_path": str(path), "old_string": "a", "new_string": "b"}, **kw)

    def write_file(self, path: Path):
        self.call("Write", {"file_path": str(path), "content": "x"})

    def bash(self, command: str, **kw):
        self.call("Bash", {"command": command, "description": "d"}, **kw)

    def move(self, cwd: Path):
        self.cwd = str(cwd)

    def save(self, path: Path) -> Path:
        path.write_text("".join(json.dumps(r) + "\n" for r in self.records))
        return path


def root(cwd: Path, transcript: Path):
    """`root`'s answer, after checking its first line names the shell's worktree."""
    result = run(cwd, "root", "--transcript", str(transcript))
    lines = result.stdout.splitlines()
    shell = git(cwd, "rev-parse", "--show-toplevel")
    assert lines[:1] == [f"SHELL {Path(shell).resolve()}"], lines
    return result.returncode, lines[1:]


# ---------------------------------------------------------------- root: where the session worked


def test_work_in_a_linked_worktree_from_the_main_checkout_roots_the_snapshot_there(repo, tmp_path):
    """Expectations 1 and 2: the shell sits in the main checkout; every edit lands in a linked one."""
    main, linked = repo
    s = Session(main)
    s.human("fix the linked one")
    s.edit(linked["issue-1-one"] / "a.txt")
    code, out = root(main, s.save(tmp_path / "t.jsonl"))
    assert (code, out) == (0, [f"ROOT {linked['issue-1-one']}"])


def test_work_across_two_worktrees_names_both_and_roots_neither(repo, tmp_path):
    """Expectation 3: never guess between two worktrees the session worked in."""
    main, linked = repo
    s = Session(main)
    s.edit(linked["issue-2-two"] / "a.txt")
    s.edit(linked["issue-1-one"] / "a.txt")
    s.edit(linked["issue-2-two"] / "a.txt")
    code, out = root(main, s.save(tmp_path / "t.jsonl"))
    assert code == 0
    assert out == [f"SEVERAL {linked['issue-2-two']}", f"SEVERAL {linked['issue-1-one']}"]
    assert not any(line.startswith("ROOT") for line in out)


def test_work_and_shell_in_one_worktree_roots_it_with_no_question(repo, tmp_path):
    """Expectation 4: today's case keeps today's answer."""
    _, linked = repo
    here = linked["issue-1-one"]
    s = Session(here)
    s.edit(here / "a.txt")
    s.write_file(here / "b.txt")
    assert root(here, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {here}"])


def test_a_session_that_edited_and_committed_nothing_roots_the_shell(repo, tmp_path):
    """Expectation 14: a read-only session writes where it always did, and says why."""
    main, _ = repo
    s = Session(main)
    s.human("where was I?")
    s.call("Read", {"file_path": str(main / "a.txt")})
    s.bash("git status")
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {main} shell"])


def test_a_commit_counts_where_it_ran(repo, tmp_path):
    """The developer's definition: a commit marks its worktree even when no edit did."""
    main, linked = repo
    s = Session(main)
    s.move(linked["issue-1-one"])
    s.bash('git commit -m "x"')
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {linked['issue-1-one']}"])


@pytest.mark.parametrize("command", [
    "git -C .claude/worktrees/issue-2-two commit -m x",
    "cd .claude/worktrees/issue-2-two && git add . && git commit -m x",
    "git -c core.editor=true -C .claude/worktrees/issue-2-two commit --amend --no-edit",
])
def test_a_commit_aimed_at_another_worktree_counts_there(repo, tmp_path, command):
    main, linked = repo
    s = Session(main)
    s.bash(command)
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {linked['issue-2-two']}"])


def test_a_refused_edit_or_commit_marks_no_worktree(repo, tmp_path):
    """A call the harness refused changed nothing — this repo's worktree guard refuses them often."""
    main, linked = repo
    s = Session(main)
    s.edit(linked["issue-1-one"] / "a.txt", error=True)
    s.bash("git -C .claude/worktrees/issue-1-one commit -m x", error=True)
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {main} shell"])


def test_an_edit_outside_every_worktree_marks_none(repo, tmp_path):
    main, _ = repo
    s = Session(main)
    s.write_file(tmp_path / "scratch.txt")
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {main} shell"])


def test_a_nested_linked_worktree_owns_its_files_not_the_main_checkout(repo, tmp_path):
    """Linked worktrees live under the main checkout's `.claude/worktrees/`: the deepest root wins."""
    main, linked = repo
    s = Session(main)
    s.edit(linked["issue-1-one"] / "deep" / "x.txt")
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {linked['issue-1-one']}"])


def test_the_main_checkout_and_a_linked_worktree_are_two(repo, tmp_path):
    main, linked = repo
    s = Session(main)
    s.edit(main / "a.txt")
    s.edit(linked["issue-1-one"] / "a.txt")
    _, out = root(main, s.save(tmp_path / "t.jsonl"))
    assert out == [f"SEVERAL {main}", f"SEVERAL {linked['issue-1-one']}"]


def test_a_subagents_edit_is_not_the_sessions(repo, tmp_path):
    main, linked = repo
    s = Session(main)
    s.edit(linked["issue-1-one"] / "a.txt", sidechain=True)
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {main} shell"])


def test_an_edit_in_a_prunable_worktree_marks_nothing(repo, tmp_path):
    main, linked = repo
    gone = linked["issue-2-two"]
    s = Session(main)
    s.edit(gone / "a.txt")
    shutil.rmtree(gone)
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {main} shell"])


def test_an_unreadable_transcript_falls_back_to_the_shell_and_says_why(repo, tmp_path):
    """A path every caller can use: `/phil:stack` holds no git grant to find the shell's root itself."""
    main, _ = repo
    code, out = root(main, tmp_path / "missing.jsonl")
    assert code == 0
    assert len(out) == 1 and out[0].startswith(f"ROOT {main} unreadable ")
    assert "missing.jsonl" in out[0]


def test_outside_every_worktree_there_is_no_root_at_all(tmp_path):
    """No shell worktree, no fallback: the caller stops and writes nothing."""
    result = run(tmp_path, "root", "--transcript", str(tmp_path / "missing.jsonl"))
    assert result.returncode == se.UNREADABLE
    assert result.stdout.splitlines()[0].startswith("UNREADABLE ")


@pytest.mark.parametrize("verb", ["write", "carry", "record"])
def test_the_sessions_own_snapshot_write_marks_that_worktree(repo, tmp_path, verb):
    """A push before the session's first edit created a snapshot in the shell's worktree; the later
    edits are in a linked one. Both hold this session's work, so a capture must ask, never silently
    leave the pushed frame behind in the other snapshot."""
    main, linked = repo
    s = Session(main)
    s.bash(f"python3 /x/scripts/session-exchanges.py {verb} --file {main}/.session-handoff.md "
           f"--expect-sha absent --body - <<'B'\nbody\nB")
    s.edit(linked["issue-1-one"] / "a.txt")
    _, out = root(main, s.save(tmp_path / "t.jsonl"))
    assert out == [f"SEVERAL {main}", f"SEVERAL {linked['issue-1-one']}"]


def test_reading_a_snapshot_marks_nothing(repo, tmp_path):
    main, linked = repo
    s = Session(main)
    s.bash(f"python3 /x/scripts/session-exchanges.py head --file {main}/.session-handoff.md")
    s.edit(linked["issue-1-one"] / "a.txt")
    assert root(main, s.save(tmp_path / "t.jsonl")) == (0, [f"ROOT {linked['issue-1-one']}"])


# ---------------------------------------------------------------- stamp: the fingerprint of <root>, not the shell


def test_stamp_fingerprints_the_root_it_is_given_not_the_shell(repo):
    """A push that creates a snapshot in a linked worktree stamps that worktree's HEAD and dirty state,
    though the shell sits in a main checkout that is clean and has moved on."""
    main, linked = repo
    here = linked["issue-1-one"]
    commit_file(main, "b.txt", "main moves on")
    (here / "untracked.txt").write_text("u\n")
    result = run(main, "stamp", "--root", str(here))
    assert (result.returncode, result.stdout.splitlines()) == (0, [f"commit: {short(here)}", "dirty: yes"])
    assert short(here) != short(main)


def test_stamp_reads_a_clean_tree_as_clean(repo):
    main, _ = repo
    result = run(main, "stamp", "--root", str(main))
    assert result.stdout.splitlines() == [f"commit: {short(main)}", "dirty: no"]


def test_stamp_refuses_a_path_that_is_not_a_worktree(repo, tmp_path):
    main, _ = repo
    result = run(main, "stamp", "--root", str(tmp_path / "nowhere"))
    assert result.returncode == se.UNREADABLE and result.stdout.startswith("UNREADABLE ")


# ---------------------------------------------------------------- scan: snapshots in other worktrees


def snapshot(where: Path, commit: str, dirty: str = "no", exchanges: str = "") -> Path:
    path = where / SNAPSHOT
    path.write_text(
        "<!-- session-handoff:v1 -->\n"
        f"captured: 2026-12-02T10:00Z\ncommit: {commit}\ndirty: {dirty}\n"
        "<!-- /session-handoff:v1 -->\n\n## Next\n\nShip it.\n" + exchanges)
    return path


def short(where: Path) -> str:
    return git(where, "rev-parse", "--short", "HEAD")


def scan(cwd: Path, *extra: str):
    result = run(cwd, "scan", *extra)
    return result.returncode, result.stdout.splitlines()


def fields(line: str) -> dict:
    """A `SNAPSHOT` line's `key=value` pairs."""
    return dict(f.split("=", 1) for f in line.split()[2:] if "=" in f)


def test_a_snapshot_in_a_linked_worktree_is_named_from_the_main_checkout(repo):
    """Expectation 7: `/phil:resume` from the main checkout learns the snapshot exists."""
    main, linked = repo
    here = linked["issue-1-one"]
    snapshot(here, short(here))
    code, out = scan(main, "--except", str(main))
    assert code == 0
    assert len(out) == 1 and out[0].startswith(f"SNAPSHOT {here} ")
    assert "branch=worktree-issue-1-one" in out[0]


def test_the_verdict_is_against_the_snapshots_own_worktree(repo):
    """Expectation 8: the main checkout has moved on; the linked worktree has not. CURRENT, not STALE."""
    main, linked = repo
    here = linked["issue-1-one"]
    snapshot(here, short(here))
    commit_file(main, "b.txt", "main moves on")
    _, out = scan(main, "--except", str(main))
    got = fields(out[0])
    assert got["verdict"] == "CURRENT"
    assert got["recorded"] == short(here) and got["head"] == short(here)
    assert (got["ahead"], got["behind"]) == ("0", "0")


def test_a_stale_snapshot_elsewhere_is_stale_with_its_distance(repo):
    main, linked = repo
    here = linked["issue-1-one"]
    snapshot(here, short(here))
    commit_file(here, "c.txt", "linked moves on")
    _, out = scan(main, "--except", str(main))
    got = fields(out[0])
    assert got["verdict"] == "STALE"
    assert (got["ahead"], got["behind"]) == ("0", "1")


def test_a_dirty_flag_that_differs_is_stale(repo):
    main, linked = repo
    here = linked["issue-1-one"]
    snapshot(here, short(here), dirty="no")
    (here / "untracked.txt").write_text("u\n")
    _, out = scan(main, "--except", str(main))
    got = fields(out[0])
    assert (got["dirty-recorded"], got["dirty-now"], got["verdict"]) == ("no", "yes", "STALE")


def test_an_unknown_recorded_commit_is_stale_and_unreachable(repo):
    main, linked = repo
    snapshot(linked["issue-1-one"], "0000000")
    _, out = scan(main, "--except", str(main))
    got = fields(out[0])
    assert got["verdict"] == "STALE" and got["ahead"] == "unreachable" and got["behind"] == "unreachable"


def test_several_snapshots_elsewhere_are_all_named(repo):
    """Expectation 10: name every one; choose none."""
    main, linked = repo
    for here in linked.values():
        snapshot(here, short(here))
    _, out = scan(main, "--except", str(main))
    assert [line.split()[1] for line in out] == [str(p) for p in linked.values()]


def test_the_root_already_read_is_excepted(repo):
    main, linked = repo
    snapshot(main, short(main))
    _, out = scan(main, "--except", str(main))
    assert out == ["NONE"]


def test_a_prunable_worktree_is_never_reported(repo):
    """Expectation 11: a worktree whose folder is gone holds no snapshot, whatever git still lists."""
    main, linked = repo
    gone = linked["issue-2-two"]
    snapshot(gone, short(gone))
    shutil.rmtree(gone)
    assert "prunable" in git(main, "worktree", "list", "--porcelain")
    assert scan(main, "--except", str(main)) == (0, ["NONE"])


@pytest.mark.parametrize("hostile", ["--output=CLOBBERED", "-o", "HEAD --output=CLOBBERED", "main"])
def test_a_hostile_recorded_commit_reaches_no_git_option(repo, hostile):
    """The header is a file anyone can edit, and git's `--output=<file>` writes from `rev-list`. Only a
    hex object name reaches git; anything else is unreachable, and nothing is written."""
    main, linked = repo
    here = linked["issue-1-one"]
    snapshot(here, hostile)
    _, out = scan(main, "--except", str(main))
    got = fields(out[0])
    assert got["verdict"] == "STALE" and got["ahead"] == "unreachable"
    written = list(main.rglob("CLOBBERED*")) + list(here.rglob("CLOBBERED*"))
    assert not written, f"git wrote {written}"


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads a file whose mode is 0")
def test_an_unreadable_snapshot_is_named_never_a_traceback(repo):
    main, linked = repo
    here = linked["issue-1-one"]
    path = snapshot(here, short(here))
    path.chmod(0)
    try:
        with pytest.raises(PermissionError):  # Guard Assertion: the read really fails
            path.read_bytes()
        code, out = scan(main, "--except", str(main))
    finally:
        path.chmod(0o600)
    assert code == 0
    assert out[0].startswith(f"SNAPSHOT {here} ") and "verdict=UNREADABLE" in out[0]


def test_scan_never_prints_a_word_of_the_exchanges(repo):
    """The region holds a previous session's words; echoing them is the duplicate the script prevents."""
    main, linked = repo
    here = linked["issue-1-one"]
    snapshot(here, short(here), exchanges=(
        "\n<!-- session-handoff:exchanges -->\n### Prompt 1\n\nzebra-canary\n\n"
        "### Reply 1\n\nokapi-canary\n<!-- /session-handoff:exchanges -->\n"))
    result = run(main, "scan", "--except", str(main))
    assert result.returncode == 0 and result.stdout.startswith(f"SNAPSHOT {here} ")
    assert "canary" not in result.stdout + result.stderr


def _untouched(main: Path, here: Path):
    """The snapshot and a tracked file, byte for byte, and both trees' status."""
    files = (here / SNAPSHOT, main / "a.txt")
    return ({p: p.read_bytes() for p in files},
            git(main, "status", "--porcelain"), git(here, "status", "--porcelain"))


def test_root_writes_nothing(repo, tmp_path):
    main, linked = repo
    here = linked["issue-1-one"]
    snapshot(here, short(here))
    s = Session(main)
    s.edit(here / "a.txt")
    transcript = s.save(tmp_path / "t.jsonl")
    before = _untouched(main, here)
    assert root(main, transcript)[0] == 0
    assert _untouched(main, here) == before


def test_scan_writes_nothing(repo):
    main, linked = repo
    here = linked["issue-1-one"]
    snapshot(here, short(here))
    before = _untouched(main, here)
    assert scan(main, "--except", str(main))[0] == 0
    assert _untouched(main, here) == before
