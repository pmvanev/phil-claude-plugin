"""`/phil:stack show` names the verb that bare `/phil:stack` runs.

Asked for 2026-10-22: the skill calls the read verb `show` throughout, and the command offered only
`push` and `pop` by name, so `/phil:stack show` fell through prose that said what to do with no argument,
`push` and `pop`, and nothing else.
"""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
COMMAND = REPO / "commands" / "stack.md"
STACK_PATH = REPO / "skills" / "session-handoff" / "references" / "stack.md"


def _frontmatter(path):
    return path.read_text().split("---", 2)[1]


def _flat(path):
    return " ".join(path.read_text().split("---", 2)[2].split())


def test_the_argument_hint_offers_show():
    hint = re.search(r"^argument-hint: (.+)$", _frontmatter(COMMAND), re.M).group(1)
    assert "[show]" in hint, hint


def test_the_command_runs_show_for_the_word_or_no_argument():
    assert "No argument, or `show`, shows the stack." in _flat(COMMAND)


def test_the_show_path_names_both_invocations():
    heading = re.search(r"^## show — (.+)$", STACK_PATH.read_text(), re.M).group(1)
    assert "`/phil:stack`" in heading and "`/phil:stack show`" in heading, heading


# ---------------------------------------------------------------- card 89: the worktree the session worked in

HANDOFF = REPO / "commands" / "handoff.md"
RESUME = REPO / "commands" / "resume.md"
SCRIPT_CALL = re.compile(r"session-exchanges\.py (\w+)")


def _calls(path):
    return set(SCRIPT_CALL.findall(path.read_text()))


def _prose(path):
    """A reference file has no frontmatter, so `_flat` cannot read it."""
    return " ".join(path.read_text().split())


def _tools(path):
    return re.search(r"^allowed-tools: (.+)$", _frontmatter(path), re.M).group(1)


def test_push_pop_and_show_resolve_the_root_before_any_read():
    """Expectations 5 and 6: a push or pop from the main checkout lands in the worktree the session
    worked in, so every verb resolves `<root>` with `root` before `head`."""
    flat = _prose(STACK_PATH)
    assert "All three resolve `<root>` first, with `root`" in flat
    assert flat.index("resolve `<root>` first") < flat.index("## push")


def test_the_stack_command_calls_the_scripts_worktree_subcommands():
    assert {"root", "stamp", "scan", "head", "carry"} <= _calls(COMMAND)


def test_pops_one_delete_goes_through_retire_under_the_hash_it_read():
    """Plugin validation, 2026-12-02: popping the last frame off a push-created snapshot deletes the file,
    and the command named no call that could, leaving free-form Python through `Bash(python3:*)`."""
    assert "retire" in _calls(COMMAND)
    assert "through `retire`, `--expect-sha` `h1`" in _prose(STACK_PATH)


def test_show_looks_elsewhere_before_it_may_render_unknown():
    """Expectation 9: `SHA absent`, or several worktrees, send `show` to `scan` before `unknown`."""
    assert ("skip `head` and go to *Found elsewhere*; `SHA absent` goes there too, before it may render `unknown`"
            in _prose(STACK_PATH))


def test_pop_on_an_absent_snapshot_looks_elsewhere_writing_nothing():
    assert "`SHA absent` goes to *Found elsewhere*, writing nothing" in _prose(STACK_PATH)


def test_found_elsewhere_reports_and_leaves_the_choice_to_the_human():
    flat = _prose(STACK_PATH)
    assert "report `SNAPSHOT-ELSEWHERE`" in flat and "**Leave the choice to the human**" in flat


def test_the_stack_command_holds_no_git_grant():
    """The script runs every git verb the stack path needs; a git grant would have nothing to do."""
    assert "git" not in _tools(COMMAND), _tools(COMMAND)


def test_handoff_resolves_and_stamps_the_root():
    assert {"root", "stamp", "head", "count", "write", "record"} <= _calls(HANDOFF)


def test_resume_calls_scan_and_no_writing_subcommand():
    """Expectation 12: the python3 grant exists for `scan` alone, which writes nothing.

    Card 128 (D11) grants `git worktree list` to find a named card's worktree; no other `git worktree`
    verb and no `git -C` joins it."""
    assert "Bash(python3:*)" in _tools(RESUME)
    assert _calls(RESUME) == {"scan"}
    grants = re.findall(r"Bash\(git (?:worktree \w+|-C)[^)]*\)", _tools(RESUME))
    assert grants == ["Bash(git worktree list:*)"], grants
