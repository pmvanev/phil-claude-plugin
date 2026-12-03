"""What a session's shell command changed, and which snapshot files it read, from the command text.

`session-exchanges.py root` reads a session's Bash calls through `shell_effects`. A heuristic, kept
apart from the snapshot writer because it changes whenever a new writing command turns up.
"""

import os
import re
import shlex

SNAPSHOT_NAME = ".session-handoff.md"

# Git verbs that change a worktree's files, index or HEAD. `stash list` and `stash show` only read.
CHANGING = {"add", "am", "apply", "checkout", "cherry-pick", "clean", "commit", "merge", "mv", "pull",
            "rebase", "reset", "restore", "revert", "rm", "stash", "switch"}
# Shell commands that write a file they name, and which of their arguments they write.
WRITERS = {"tee": "all", "touch": "all", "rm": "all", "mv": "all", "cp": "last"}
REDIRECT = re.compile(r"^(?:\d*|&)>>?(.*)$")
# `session-exchanges.py`'s own writes: a push made before the session's first edit put a snapshot
# somewhere, and that worktree holds the session's work as surely as an edit does.
SNAPSHOT_WRITES = {"write", "carry", "record"}
# Shell commands that show a file's text. Naming the snapshot is not reading it: `ls` and
# `session-exchanges.py head`, which `/phil:stack show` runs, put no word of it before the session.
READERS = {"cat", "head", "tail", "less", "more"}
SED_SCRIPT_FLAG = re.compile(r"^-[A-Za-z]*[ef].")  # `-es/a/b/`, `-nes/a/b/`: the script joined to its flag
HEREDOC = re.compile(r"(?<!<)<<(?!<)(-?)\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2")


def _resolve(base: str, path: str) -> str:
    """`path` as the shell resolves it from `base`, `~` expanded."""
    return os.path.join(base, os.path.expanduser(path))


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
            where = _resolve(where, args[i + 1])
            i += 2
        elif flag.startswith("--work-tree="):
            where = _resolve(where, flag.split("=", 1)[1])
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


def shell_effects(command: str, cwd: str) -> tuple[list[str], list[str]]:
    """What a shell command changed, and which snapshot files it read, as paths.

    A heuristic over the command text, deliberately plain: `cd`, `git [-C dir] <verb>`, `>` and `>>`,
    `sed -i`, the writers in WRITERS, and `session-exchanges.py`'s own `--file`; READERS for reads.
    Heredoc bodies are cut first. A command it cannot parse marks nothing, and `root` then asks before
    writing over a snapshot the session is not known to have read."""
    changed, read, here = [], [], cwd
    for segment in _segments(_without_heredocs(command)):
        targets, words = _redirects(_words(segment))
        changed += [_resolve(here, t) for t in targets]
        if not words:
            continue
        name, args = os.path.basename(words[0]), words[1:]
        if name in READERS:
            read += [_resolve(here, w) for w in args if w.endswith(SNAPSHOT_NAME)]
        if name == "cd" and args:
            here = _resolve(here, args[0])
        elif name == "git":
            changed += _git_changes(args, here)
        elif name == "sed" and any(a.startswith("-i") or a.startswith("--in-place") for a in args):
            changed += [_resolve(here, f) for f in _sed_targets(args)]
        elif name in WRITERS:
            files = _positionals(args)
            changed += [_resolve(here, f) for f in (files if WRITERS[name] == "all" else files[-1:])]
        script = next((i for i, w in enumerate(words) if w.endswith("session-exchanges.py")), None)
        if script is not None and script + 1 < len(words) and words[script + 1] in SNAPSHOT_WRITES:
            target = _file_option(words[script + 2:])
            if target:
                changed.append(_resolve(here, target))
    return changed, read
