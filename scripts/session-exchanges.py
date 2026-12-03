#!/usr/bin/env python3
"""The only writer of `.session-handoff.md`'s exchanges region — the session's last three prompts and
replies, copied from the transcript Claude Code already keeps on disk.

**Why a script, and not the session copying its own words.** 0.97.0 told the session to write its last
three replies into the snapshot word for word. Measured 2026-09-28 across every transcript on the
author's machine, that failed two ways:

- Anthropic's `reasoning_extraction` classifier refused it as "duplicating model outputs" in 7 of 8 real
  handoffs, against 0 of 15 before the region existed. The stop landed on the Write carrying the
  replies, so the region was never once written, and a stopped session went on refusing ordinary
  prompts after it.
- The one withheld Write that survives is 58% similar to the reply it claimed to copy, with a longest
  exact stretch of 225 characters. Asked to copy its own output, a model retypes it from memory.

Here the words never pass through the model. **Nothing any subcommand prints contains a word of an
exchange** — counts, hashes and reasons only — because echoing the region would put the duplicate
straight back into the context this script exists to keep it out of.

Nine subcommands, and a session touches the snapshot through nothing else:

- `head`   — print the file above the region on stdout, and `SHA <h>` on stderr from the same read.
  That hash is the session's `h1`; `SHA absent` with empty output means there is no snapshot.
- `count`  — how many exchanges `record` would take, for the report's counting line.
- `write`  — CAPTURE step 9: replace the file with a regenerated body, dropping any previous region.
- `record` — CAPTURE step 12: replace or append the region from this session's transcript.
- `carry`  — `push` and `pop`: swap in a regenerated body and keep the region byte-for-byte.
- `retire` — `/phil:done`: delete a finished checkout's snapshot, if it still hashes to what was shown.
- `root`   — which worktree the snapshot belongs to: the one this session edited a file, committed or
  wrote its snapshot in, read from its transcript; the shell's when it did none of those, or when the
  transcript is unreadable, then `HELD` where that fallback lands on a snapshot the session is not
  known to have read; every one, for the caller to ask between, when there are several (card 89).
- `stamp`  — the `commit:` and `dirty:` header lines for `<root>`'s tree, which need not be the shell's.
- `scan`   — every other worktree holding a snapshot, each judged current or stale against its own
  HEAD and working tree, never the shell's. It reads the header only.

`write` and `carry` take the body on stdin (`--body -`), so nothing is left in the repo and the session
never needs the Write tool — which refuses to overwrite a file it has not Read whole, and reading the
snapshot whole pulls the previous session's replies into context.

Every write runs the skill's compare-and-swap in code: `--expect-sha` is the hash `head` printed
(`absent` where there was no file), re-checked immediately before an atomic replace that keeps the
file's permissions. A mismatch writes nothing. **The hash is this script's, never `git hash-object`**,
which applies line-ending filters and may be SHA-256; either would refuse a file nobody else touched.
Every byte above the region is preserved; separators are only ever appended.

**What counts as an exchange**, per the skill's *The last exchanges*, resolved against real records:

- The live branch only. A rewound prompt forks at its parent and the abandoned branch stays in the
  file, so the transcript is walked from its newest record up the `parentUuid` chain, crossing a
  compaction boundary by its `logicalParentUuid`. File order would interleave replies nobody sees.
- A prompt is a human turn: not `isMeta`, not a compaction summary, not a tool result, not one of the
  harness's own records (task notifications, `!` shell echoes, interrupt markers). A slash command is
  its command line with its arguments, and only when the next record is the `isMeta` body it expanded
  to — a built-in such as `/model` is answered by the harness and opens no exchange.
- A reply is every text block the session printed until the next prompt, joined in order. Thinking,
  tool calls, tool output, sidechains and the harness's synthetic API-error messages are never part of
  it.
- Compacted exchanges are recorded word for word. The transcript keeps them; the summary is never used.

Reads the transcript and the snapshot files; writes or deletes one of them only. No network. The one
other program it runs is git, and only verbs with no writing mode: `worktree list`, `rev-parse`,
`status --porcelain` and `rev-list --count`, never with `--output`.
"""

import argparse
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

SNAPSHOT_NAME = ".session-handoff.md"
OPEN = "<!-- session-handoff:exchanges -->"
CLOSE = "<!-- /session-handoff:exchanges -->"
COUNT = 3
ABSENT = "absent"

REFUSED, UNREADABLE, MALFORMED = 3, 4, 5

HARNESS_PREFIXES = (
    "<task-notification>",
    "<local-command-stdout>",
    "<local-command-stderr>",
    "<local-command-caveat>",
    "<bash-input>",
    "<bash-stdout>",
    "<bash-stderr>",
    "[Request interrupted by user",
)
COMMAND_NAME = re.compile(r"<command-name>(.*?)</command-name>", re.S)
COMMAND_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
SESSION_ID = re.compile(r"^[A-Za-z0-9-]+$")


class Unreadable(Exception):
    pass


# ---------------------------------------------------------------- reading the transcript


def read_records(path) -> list[dict]:
    records = []
    # A torn last line can end inside a multi-byte character: replace it, and json skips the line.
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue  # a torn last line, written while the session is still running
            # Valid JSON that is no object is no record. A record of the wrong shape is kept, so the chain
            # stays whole: skipping one cut the chain and named the wrong worktree silently (R047). Claude
            # Code writes no such record, and one raises a traceback, which the skill reads as write nothing
            # (waived by the developer, 2026-12-03).
            if isinstance(record, dict):
                records.append(record)
    return records


def live_branch(records: list[dict]) -> list[dict]:
    """The records from the root to the newest main-chain record, oldest first."""
    by_uuid = {r["uuid"]: r for r in records if r.get("uuid")}
    main = [r for r in records if r.get("uuid") and not r.get("isSidechain")]
    if not main:
        return []
    branch, seen, current = [], set(), main[-1]
    while current is not None and current["uuid"] not in seen:
        seen.add(current["uuid"])
        branch.append(current)
        parent = current.get("parentUuid") or current.get("logicalParentUuid")
        current = by_uuid.get(parent)
    branch.reverse()
    return branch


def _text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n\n".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    return ""


def _prompt(record: dict, following: dict | None) -> str | None:
    """The prompt as typed, or None when the record is not a human turn."""
    if record.get("type") != "user" or record.get("isSidechain"):
        return None
    if record.get("isMeta") or record.get("isCompactSummary"):
        return None
    content = (record.get("message") or {}).get("content")
    if isinstance(content, list) and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
        return None
    text = _text(content)
    lead = text.lstrip()
    if not lead or lead.startswith(HARNESS_PREFIXES):
        return None
    if lead.startswith(("<command-message>", "<command-name>")):
        name = COMMAND_NAME.search(text)
        acted_on = following is not None and following.get("type") == "user" and following.get("isMeta")
        if not name or not acted_on:
            return None
        args = COMMAND_ARGS.search(text)
        return f"{name.group(1).strip()} {args.group(1).strip() if args else ''}".strip()
    return text


def _printed(record: dict) -> list[str]:
    if record.get("type") != "assistant" or record.get("isSidechain") or record.get("isApiErrorMessage"):
        return []
    message = record.get("message") or {}
    if message.get("model") == "<synthetic>":
        return []
    return [b["text"] for b in message.get("content") or []
            if isinstance(b, dict) and b.get("type") == "text" and b.get("text")]


def exchanges(records: list[dict]) -> list[tuple[str, str]]:
    branch = live_branch(records)
    found = []
    for i, record in enumerate(branch):
        prompt = _prompt(record, branch[i + 1] if i + 1 < len(branch) else None)
        if prompt is not None:
            found.append((prompt, []))
        elif found:
            found[-1][1].extend(_printed(record))
    return [(prompt, "\n\n".join(pieces)) for prompt, pieces in found]


def find_transcript(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit)
    session = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not SESSION_ID.match(session):
        raise Unreadable("no session named: CLAUDE_CODE_SESSION_ID is unset or malformed")
    root = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
    matches = sorted(root.glob(f"*/{session}.jsonl"), key=lambda p: p.stat().st_mtime)
    if not matches:
        raise Unreadable(f"no transcript for session {session} under {root}")
    return matches[-1]


def last_exchanges(explicit: str | None) -> list[tuple[str, str]]:
    path = find_transcript(explicit)
    try:
        found = exchanges(read_records(path))
    except OSError as e:
        raise Unreadable(f"{path}: {e.strerror}") from e
    if not found:
        raise Unreadable(f"{path}: no exchanges on the live branch")
    return found[-COUNT:]


# ---------------------------------------------------------------- which worktree the snapshot belongs to


def _git(cwd, *args) -> str | None:
    """Run a read-only git verb; None when it fails. Every verb passed here has no writing mode, and
    GIT_OPTIONAL_LOCKS=0 stops `status` refreshing an index another session may be using."""
    try:
        result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                                env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"})
    except OSError:
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def worktrees(cwd, prunable: bool = False) -> list[dict]:
    """Every worktree `git worktree list --porcelain` names, main first, without the `prunable` ones
    unless asked.

    A `prunable` entry has lost its folder and holds nothing. `root` still asks for them, because a
    linked worktree nests inside the main checkout: an edit under a deleted one must map to nothing,
    never fall through to the main checkout around it."""
    listed = _git(cwd, "worktree", "list", "--porcelain")
    if listed is None:
        raise Unreadable(f"git worktree list failed in {cwd}")
    found = []
    for block in listed.split("\n\n"):
        entry = {}
        for line in block.splitlines():
            key, _, value = line.partition(" ")
            entry[key] = value
        if "worktree" in entry and "bare" not in entry and (prunable or "prunable" not in entry):
            entry["path"] = Path(os.path.realpath(entry["worktree"]))
            found.append(entry)
    return found


def branch_of(entry: dict) -> str:
    """A worktree's branch as `git worktree list --porcelain` names it, or `detached`. Git accepts
    backticks, `<>` and `=` in a branch name, and the line this lands in reaches the session's context,
    so a name of anything but plain characters prints as `unprintable`."""
    name = entry.get("branch", "").removeprefix("refs/heads/")
    if not name:
        return "detached"
    return name if PLAIN_BRANCH.match(name) else "unprintable"


PLAIN_BRANCH = re.compile(r"^[A-Za-z0-9._/-]+$")


def _owner(path: str, roots: list[Path]) -> Path | None:
    """The deepest worktree holding `path`: linked worktrees nest inside the main checkout."""
    real = Path(os.path.realpath(path))
    held = [r for r in roots if real == r or r in real.parents]
    return max(held, key=lambda r: len(r.parts)) if held else None


# Git verbs that change a worktree's files, index or HEAD. `stash list` and `stash show` only read.
CHANGING = {"add", "am", "apply", "checkout", "cherry-pick", "clean", "commit", "merge", "mv", "pull",
            "rebase", "reset", "restore", "revert", "rm", "stash", "switch"}
# Shell commands that write a file they name, and which of their arguments they write.
WRITERS = {"tee": "all", "touch": "all", "rm": "all", "mv": "all", "cp": "last"}
REDIRECT = re.compile(r"^(?:\d*|&)>>?(.*)$")
# This script's own writes: a push made before the session's first edit put a snapshot somewhere, and
# that worktree holds the session's work as surely as an edit does.
SNAPSHOT_WRITES = {"write", "carry", "record"}
# Shell commands that show a file's text. Naming the snapshot is not reading it: `ls` and this script's
# `head`, which `/phil:stack show` runs, put no word of it before the session.
READERS = {"cat", "head", "tail", "less", "more"}
SED_SCRIPT_FLAG = re.compile(r"^-[A-Za-z]*[ef].")  # `-es/a/b/`, `-nes/a/b/`: the script joined to its flag
HEREDOC = re.compile(r"(?<!<)<<(?!<)(-?)\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2")


def _without_heredocs(command: str) -> str:
    """`command` with every heredoc body cut out: a body is text, and a line such as `> note` or
    `git commit failed` in it is no command."""
    kept, closing = [], []
    for line in command.split("\n"):
        if closing:
            if (line.lstrip("\t") if closing[0][0] else line) == closing[0][1]:
                closing.pop(0)
            continue
        kept.append(line)
        closing = [(m.group(1) == "-", m.group(3)) for m in HEREDOC.finditer(line)]
    return "\n".join(kept)


def _words(segment: str) -> list[str]:
    try:
        words = shlex.split(segment)
    except ValueError:
        words = segment.split()
    if words:  # a subshell: `(cd x && git commit)`
        words[0] = words[0].lstrip("(")
        words[-1] = words[-1].rstrip(")")
    return [w for w in words if w]


def _redirects(words: list[str]) -> tuple[list[str], list[str]]:
    """The files a segment's `>` and `>>` write, and its words without them."""
    targets, rest, i = [], [], 0
    while i < len(words):
        match = REDIRECT.match(words[i])
        if match is None:
            rest.append(words[i])
            i += 1
            continue
        target = match.group(1)
        if not target and i + 1 < len(words):
            target, i = words[i + 1], i + 1
        if target and not target.startswith("&") and not target.startswith("/dev/"):
            targets.append(target)
        i += 1
    return targets, rest


def _positionals(args: list[str], valued: tuple = ()) -> list[str]:
    """`args` without options, and without the value an option in `valued` takes."""
    found, skip = [], False
    for arg in args:
        if skip:
            skip = False
        elif arg in valued:
            skip = True
        elif not arg.startswith("-"):
            found.append(arg)
    return found


def _git_changes(args: list[str], here: str) -> list[str]:
    """The worktree a `git ...` command changes, or nothing when it only reads."""
    i, where = 0, here
    while i < len(args) and args[i].startswith("-"):
        flag = args[i]
        if flag in ("-C", "--work-tree") and i + 1 < len(args):
            where = os.path.join(where, os.path.expanduser(args[i + 1]))
            i += 2
        elif flag.startswith("--work-tree="):
            where = os.path.join(where, os.path.expanduser(flag.split("=", 1)[1]))
            i += 1
        else:
            i += 2 if flag in ("-c", "--git-dir", "--namespace") else 1
    if i >= len(args) or args[i] not in CHANGING:
        return []
    if args[i] == "stash" and i + 1 < len(args) and args[i + 1] in ("list", "show"):
        return []
    return [where]


def _file_option(args: list[str]) -> str | None:
    for i, arg in enumerate(args):
        if arg == "--file" and i + 1 < len(args):
            return args[i + 1]
        if arg.startswith("--file="):
            return arg.split("=", 1)[1]
    return None


def _sed_targets(args: list[str]) -> list[str]:
    """The files a `sed -i` edits."""
    files = _positionals(args, valued=("-e", "--expression", "-f", "--file"))
    # A script given by option, `-e s`, `-es`, `--expression=s` or `-f`, leaves every positional a file.
    scripted = any(a in ("-e", "--expression", "-f", "--file")
                   or a.startswith(("--expression=", "--file=")) or SED_SCRIPT_FLAG.match(a)
                   for a in args)
    return files if scripted else files[1:]


def _segments(command: str) -> list[str]:
    """`command` split at `;`, `&&`, `||`, `|` and newlines outside quotes: a separator inside a commit
    message or a `--body` string is text."""
    found, current, quote, i = [], [], None, 0
    while i < len(command):
        char = command[i]
        if char == "\\" and quote != "'" and i + 1 < len(command):
            current.append(command[i:i + 2])
            i += 2
            continue
        if quote:
            quote = None if char == quote else quote
            current.append(char)
        elif char in "'\"":
            quote = char
            current.append(char)
        elif char in ";|\n" or command.startswith("&&", i):
            found.append("".join(current))
            current = []
            i += 1 if command.startswith(("&&", "||"), i) else 0
        else:
            current.append(char)
        i += 1
    found.append("".join(current))
    return found


def _shell_effects(command: str, cwd: str) -> tuple[list[str], list[str]]:
    """What a shell command changed, and which snapshot files it read, as paths.

    A heuristic over the command text, deliberately plain: `cd`, `git [-C dir] <verb>`, `>` and `>>`,
    `sed -i`, the writers in WRITERS, and this script's own `--file`; READERS for reads. Heredoc bodies
    are cut first. A command it cannot parse marks nothing, and `root` then asks before writing over a
    snapshot the session is not known to have read."""
    changed, read, here = [], [], cwd

    def at(path):
        return os.path.join(here, os.path.expanduser(path))

    for segment in _segments(_without_heredocs(command)):
        targets, words = _redirects(_words(segment))
        changed += [at(t) for t in targets]
        if not words:
            continue
        name, args = os.path.basename(words[0]), words[1:]
        if name in READERS:
            read += [at(w) for w in args if w.endswith(SNAPSHOT_NAME)]
        if name == "cd" and args:
            here = at(args[0])
        elif name == "git":
            changed += _git_changes(args, here)
        elif name == "sed" and any(a.startswith("-i") or a.startswith("--in-place") for a in args):
            changed += [at(f) for f in _sed_targets(args)]
        elif name in WRITERS:
            files = _positionals(args)
            changed += [at(f) for f in (files if WRITERS[name] == "all" else files[-1:])]
        script = next((i for i, w in enumerate(words) if w.endswith("session-exchanges.py")), None)
        if script is not None and script + 1 < len(words) and words[script + 1] in SNAPSHOT_WRITES:
            target = _file_option(words[script + 2:])
            if target:
                changed.append(at(target))
    return changed, read


def _calls(records: list[dict]):
    """Every tool call on the live main chain that ran, with its cwd.

    A subagent's call is its own, a rewound branch never ran, and a refused call changed nothing. A shell
    command that ran and exited non-zero reports `Exit code N`, and may have written before it failed."""
    branch = [r for r in live_branch(records) if not r.get("isSidechain")]
    failed = {b.get("tool_use_id") for r in branch if r.get("type") == "user"
              for b in ((r.get("message") or {}).get("content") or [])
              if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("is_error")
              and not _text(b.get("content")).startswith("Exit code")}
    for record in branch:
        if record.get("type") != "assistant":
            continue
        for block in (record.get("message") or {}).get("content") or []:
            if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("id") not in failed:
                tool_input = block.get("input")
                yield block.get("name"), tool_input if isinstance(tool_input, dict) else {}, record.get("cwd") or ""


def session_paths(records: list[dict]) -> tuple[list[str], set[Path]]:
    """The paths this session changed, in order, and the snapshot files it read."""
    changed, read = [], set()
    for name, tool_input, cwd in _calls(records):
        if name in ("Edit", "MultiEdit", "Write", "NotebookEdit"):
            changed.append(tool_input.get("file_path") or tool_input.get("notebook_path"))
        elif name == "Read":
            read.add(Path(os.path.realpath(tool_input.get("file_path") or "")))
        elif name == "Bash":
            more, seen = _shell_effects(tool_input.get("command") or "", cwd)
            changed += more
            read |= {Path(os.path.realpath(p)) for p in seen}
    return [p for p in changed if p], read


def touched(changed: list[str], roots: list[Path], gone: frozenset = frozenset()) -> list[Path]:
    """The worktrees holding `changed`, in order of first touch. A path whose deepest worktree is in
    `gone` — prunable, its folder deleted — marks nothing."""
    found: list[Path] = []
    for path in changed:
        owner = _owner(path, roots)
        if owner is not None and owner not in gone and owner not in found:
            found.append(owner)
    return found


def _header(path: Path) -> dict:
    """The snapshot header's fields, read from the part above the exchanges region only."""
    body = split(path.read_bytes())[0].decode("utf-8", "replace")
    fields = {}
    for line in body.splitlines():
        if line.strip() == "<!-- /session-handoff:v1 -->":
            break
        key, sep, value = line.partition(":")
        if sep and key in ("commit", "dirty", "captured"):
            fields[key] = value.strip()
    return fields


OBJECT_NAME = re.compile(r"^[0-9a-f]{4,64}$")


def _dirty(where) -> str:
    """`yes`, `no`, or `unknown` when `git status` failed: a tree nobody read is never clean."""
    status = _git(where, "status", "--porcelain")
    return "unknown" if status is None else "yes" if status else "no"


def judge(where: Path, recorded: str, dirty_recorded: str) -> dict:
    """BOOTSTRAP's freshness verdict, taken against `where`'s own HEAD and working tree.

    `recorded` comes from a header anyone can edit, and `rev-list` writes through `--output=<file>`:
    only a hex object name reaches git, behind `--end-of-options`. Anything else is unreachable."""
    head = _git(where, "rev-parse", "--short", "HEAD") or "unknown"
    dirty_now = _dirty(where)
    counts = (_git(where, "rev-list", "--count", "--left-right", "--end-of-options", f"{recorded}...HEAD")
              if OBJECT_NAME.match(recorded) else None)
    ahead, behind = counts.split() if counts else ("unreachable", "unreachable")
    current = (counts is not None and ahead == "0" and behind == "0"
               and dirty_now != "unknown" and dirty_now == dirty_recorded)
    # A header is anyone's text, and `scan`'s line reaches the session's context: echo only what passed.
    shown = recorded if OBJECT_NAME.match(recorded) else ("none" if not recorded else "invalid")
    flag = dirty_recorded or "unknown"
    return {"recorded": shown, "head": head, "ahead": ahead, "behind": behind,
            "dirty-recorded": flag if flag in ("yes", "no", "unknown") else "invalid", "dirty-now": dirty_now,
            "verdict": "CURRENT" if current else "STALE"}


# ---------------------------------------------------------------- the snapshot


def render(recorded: list[tuple[str, str]]) -> str:
    parts = [f"### Prompt {n}\n\n{prompt}\n\n### Reply {n}\n\n{reply}"
             for n, (prompt, reply) in enumerate(recorded, 1)]
    return f"{OPEN}\n" + "\n\n".join(parts) + f"\n{CLOSE}\n"


def git_blob_hash(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def split(data: bytes) -> tuple[bytes, bytes | None]:
    """(everything above the region, the region to end of file) — the region is always last."""
    offset = 0
    for line in data.splitlines(keepends=True):
        if line.rstrip(b"\r\n") == OPEN.encode():
            return data[:offset], data[offset:]
        offset += len(line)
    return data, None


def join(body: bytes, region: bytes | None) -> bytes:
    if not region:
        return body
    if body and not body.endswith(b"\n"):
        body += b"\n"
    if body and not body.endswith(b"\n\n"):
        body += b"\n"
    return body + region


def current_sha(path: Path) -> str:
    return git_blob_hash(path.read_bytes()) if path.exists() else ABSENT


def swap(path: Path, expect: str, data: bytes) -> str | None:
    """Write `data` if the file still hashes to `expect`; return the new hash, or None if refused.

    The snapshot copies prompts and replies word for word, so every write leaves it owner-only, and an
    existing wider copy is tightened (CWE-312, issue 48).
    """
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".session-handoff.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o600)
        if current_sha(path) != expect:
            return None
        os.replace(tmp, path)
        return git_blob_hash(data)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


# ---------------------------------------------------------------- subcommands


def cmd_count(args) -> int:
    print(f"EXCHANGES {len(last_exchanges(args.transcript))}")
    return 0


def cmd_record(args) -> int:
    path = Path(args.file)
    recorded = last_exchanges(args.transcript)
    if current_sha(path) != args.expect_sha or not path.exists():
        print(f"REFUSED {args.expect_sha} {current_sha(path)}")
        return REFUSED
    body, _previous = split(path.read_bytes())
    new = swap(path, args.expect_sha, join(body, render(recorded).encode()))
    if new is None:
        print(f"REFUSED {args.expect_sha} {current_sha(path)}")
        return REFUSED
    print(f"RECORDED {len(recorded)} {new}")
    return 0


def cmd_head(args) -> int:
    path = Path(args.file)
    if not path.exists():
        print(f"SHA {ABSENT}", file=sys.stderr)
        return 0
    data = path.read_bytes()
    sys.stdout.write(split(data)[0].decode("utf-8"))
    sys.stdout.flush()
    print(f"SHA {git_blob_hash(data)}", file=sys.stderr)
    return 0


def _body_write(args, keep_region: bool, verb: str) -> int:
    path = Path(args.file)
    body = sys.stdin.buffer.read() if args.body == "-" else Path(args.body).read_bytes()
    if split(body)[1] is not None:
        print("MALFORMED the body holds an exchanges region of its own — only `record` writes one")
        return MALFORMED
    if current_sha(path) != args.expect_sha:
        print(f"REFUSED {args.expect_sha} {current_sha(path)}")
        return REFUSED
    region = split(path.read_bytes())[1] if keep_region and path.exists() else None
    new = swap(path, args.expect_sha, join(body, region))
    if new is None:
        print(f"REFUSED {args.expect_sha} {current_sha(path)}")
        return REFUSED
    print(f"{verb} {new}")
    return 0


def cmd_retire(args) -> int:
    """Delete a finished checkout's snapshot, only if it still hashes to what the developer was shown.

    `/phil:done` runs this, and so does a `/phil:stack pop` that empties a push-created snapshot; it is
    the only delete either holds, so it refuses any file not named `.session-handoff.md` rather than
    serve as a general `rm`. The check and the unlink are two steps, as in `swap`; a writer landing
    between them loses its write. A finished checkout should have none, and a pop accepts the same
    window `carry` does.
    """
    path = Path(args.file)
    if path.name != ".session-handoff.md":
        print(f"MALFORMED retire deletes only .session-handoff.md, not {path.name}")
        return MALFORMED
    if not path.exists():
        print(f"ABSENT {path}")
        return 0
    try:
        if current_sha(path) != args.expect_sha:
            print(f"REFUSED {args.expect_sha} {current_sha(path)}")
            return REFUSED
        path.unlink()
    except OSError as e:
        print(f"UNREADABLE {path}: {e.strerror}")
        return UNREADABLE
    print(f"RETIRED {args.expect_sha}")
    return 0


def cmd_root(args) -> int:
    """Where this session's snapshot belongs. First `SHELL <path>`, the shell's worktree, so a caller
    with no git grant can tell whether the answer is the shell's. Then one of:

    - `ROOT <path>` — the one worktree the session changed, committed in or wrote its snapshot in;
    - `ROOT <shell> shell` — it did none of those that `root` can see;
    - `ROOT <shell> unreadable <reason>` — its transcript could not be read, so the shell's worktree is
      a fallback, not a finding;
    - one `SEVERAL <path> branch=<name>` per worktree — the caller asks which, and never guesses. The
      branch is there because `/phil:stack` holds no git grant, and the ask describes each worktree
      by it; `detached` where none is checked out.

    After either fallback, `HELD <shell>` when the shell's worktree holds a snapshot this session is not
    known to have read — after `unreadable`, any snapshot there: the fallback is a guess, that snapshot
    may be another session's, and the caller asks before writing over it.

    Outside every git worktree there is no fallback: `UNREADABLE`, and the caller writes nothing."""
    shell = _git(os.getcwd(), "rev-parse", "--show-toplevel")
    if shell is None:
        raise Unreadable(f"{os.getcwd()} is not inside a git worktree")
    shell = os.path.realpath(shell)
    print(f"SHELL {shell}")
    for line in _root_lines(shell, args.transcript):
        print(line)
    return 0


def _root_lines(shell: str, transcript: str | None) -> list[str]:
    """`root`'s lines after `SHELL`."""
    held = Path(shell) / SNAPSHOT_NAME
    path = transcript or "this session's transcript"
    try:
        listed = worktrees(os.getcwd(), prunable=True)
        path = find_transcript(transcript)
        changed, read = session_paths(read_records(path))
    except (OSError, Unreadable) as e:
        reason = f"{path}: {e.strerror}" if isinstance(e, OSError) else str(e)
        return [f"ROOT {shell} unreadable {reason}"] + ([f"HELD {shell}"] if held.is_file() else [])
    found = touched(changed, [w["path"] for w in listed],
                    frozenset(w["path"] for w in listed if "prunable" in w))
    if not found:
        unread = held.is_file() and Path(os.path.realpath(held)) not in read
        return [f"ROOT {shell} shell"] + ([f"HELD {shell}"] if unread else [])
    if len(found) == 1:
        return [f"ROOT {found[0]}"]
    branches = {w["path"]: branch_of(w) for w in listed}
    return [f"SEVERAL {where} branch={branches[where]}" for where in found]


def cmd_stamp(args) -> int:
    """The header's `commit:` and `dirty:` for `<root>`'s tree — the fingerprint a capture or a creating
    push stamps. `/phil:stack` holds no git grant, so the fingerprint of any worktree, the shell's
    included, comes from here."""
    head = _git(args.root, "rev-parse", "--short", "HEAD") if os.path.isdir(args.root) else None
    if head is None:
        raise Unreadable(f"{args.root} is not a git worktree")
    print(f"commit: {head}")
    print(f"dirty: {_dirty(args.root)}")
    return 0


def cmd_scan(args) -> int:
    """Every other worktree holding a snapshot, one `SNAPSHOT` line each with its verdict against its
    own tree, or `NONE`. Reads the header only, so no word of any exchange is ever printed."""
    skip = {Path(os.path.realpath(p)) for p in args.except_}
    printed = 0
    for entry in worktrees(os.getcwd()):
        path = entry["path"] / SNAPSHOT_NAME
        if entry["path"] in skip or not path.is_file():
            continue
        branch = branch_of(entry)
        try:
            fields = _header(path)
        except OSError as e:
            print(f"SNAPSHOT {entry['path']} branch={branch} verdict=UNREADABLE reason={e.strerror.replace(' ', '-')}")
            printed += 1
            continue
        verdict = judge(entry["path"], fields.get("commit", ""), fields.get("dirty", ""))
        print(f"SNAPSHOT {entry['path']} branch={branch} "
              + " ".join(f"{k}={v}" for k, v in verdict.items()))
        printed += 1
    if not printed:
        print("NONE")
    return 0


def cmd_write(args) -> int:
    return _body_write(args, keep_region=False, verb="WROTE")


def cmd_carry(args) -> int:
    return _body_write(args, keep_region=True, verb="CARRIED")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("count", help="how many exchanges record would take")
    p.add_argument("--transcript", help="transcript path; default: this session's, from the environment")
    p.set_defaults(run=cmd_count)

    p = sub.add_parser("record", help="write the region from this session's transcript")
    p.add_argument("--file", required=True)
    p.add_argument("--expect-sha", required=True)
    p.add_argument("--transcript")
    p.set_defaults(run=cmd_record)

    p = sub.add_parser("head", help="print the file above the region")
    p.add_argument("--file", required=True)
    p.set_defaults(run=cmd_head)

    p = sub.add_parser("root", help="the worktree this session edited or committed in")
    p.add_argument("--transcript", help="transcript path; default: this session's, from the environment")
    p.set_defaults(run=cmd_root)

    p = sub.add_parser("stamp", help="the commit: and dirty: header lines for a worktree's tree")
    p.add_argument("--root", required=True)
    p.set_defaults(run=cmd_stamp)

    p = sub.add_parser("scan", help="every other worktree holding a snapshot, judged against its own tree")
    p.add_argument("--except", dest="except_", action="append", default=[], metavar="PATH",
                   help="a worktree root already read; repeatable")
    p.set_defaults(run=cmd_scan)

    p = sub.add_parser("retire", help="delete the snapshot, if it is still the one the developer was shown")
    p.add_argument("--file", required=True)
    p.add_argument("--expect-sha", required=True)
    p.set_defaults(run=cmd_retire)

    for name, run, text in (("write", cmd_write, "replace the file with the body, dropping any region"),
                            ("carry", cmd_carry, "replace the body and keep the region byte-for-byte")):
        p = sub.add_parser(name, help=text)
        p.add_argument("--file", required=True)
        p.add_argument("--body", required=True, help="the regenerated body, or - to read it from stdin")
        p.add_argument("--expect-sha", required=True)
        p.set_defaults(run=run)

    args = parser.parse_args(argv)
    try:
        return args.run(args)
    except Unreadable as e:
        print(f"UNREADABLE {e}")
        return UNREADABLE


if __name__ == "__main__":
    sys.exit(main())
