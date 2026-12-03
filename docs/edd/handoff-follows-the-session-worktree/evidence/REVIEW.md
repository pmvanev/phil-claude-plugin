```json
{
  "justification": "I read the changed script (scripts/session-exchanges.py: root, stamp, scan, touched, _commit_dirs, SNAPSHOT_WRITE, judge), tests/test_session_worktree.py, the CAPTURE, STACK and BOOTSTRAP references, the 'Which worktree holds it' section and the read-back invariants in SKILL.md, why-these-rules.md, the three command loaders, fixtures 47 and 48, and the fixtures from older slices whose text still names the old grants. I did not read docs/work/. No builder self-assessment reached my context. I had only Read, Grep and Glob, so I compared against base 1b07865 through the released 1.39.1 copy of the commands, not with `git diff`.\n\nThe green oracle (4425 passed) backs the review, so the label is sound-gate, but it contributes no hard finding. Most of the 15 expectations hold in the code and tests. Edits in a linked worktree from a main-checkout shell resolve to the linked worktree. Two worktrees print SEVERAL. A deeper linked worktree beats the main checkout around it. Prunable worktrees are excluded. scan judges each snapshot against its own worktree's HEAD and dirty state and keeps a hostile recorded commit away from git options. The compare-and-swap is unchanged. The version is 1.41.0.\n\nThe attack lands on expectation 1, which says /phil:handoff *never* writes into a worktree the session did not work in. Two paths fall back to the shell's worktree when the session's real work cannot be seen: an unreadable transcript, and work `touched` cannot detect (edits made by shell commands, subagent edits, rebase/am/pull, work done before /clear). In both, CAPTURE writes into the shell's worktree. If that worktree holds another work's snapshot, CAPTURE carries its stack forward and replaces its why and next. That is the overwrite expectation 1 exists to prevent. The skill's own rationale names 'the shell's' as a forbidden guess, then claims 'it never guesses' while doing exactly that.\n\nA second, narrower bug is in SNAPSHOT_WRITE. It captures a quoted `--file` path with the quote attached and resolves it against the script's cwd. That marks the shell's worktree, which turns a pop or a handoff that should go straight to the linked worktree into a needless ASK-WORKTREE. This partly falsifies expectations 2 and 6, and no test covers it.\n\nThe smaller findings: scan runs plain `git status` in every other worktree, which can refresh and write that worktree's index, although the docstring claims no writing mode. /phil:resume gained arbitrary-Python `Bash(python3:*)` and a test now pins that widening. Two older fixtures still cite git grants /phil:stack no longer holds. Two error paths are unhandled.\n\nI cannot assess expectation 15 (plugin-dev and /phil:harden-instructions ran) or whether the model-driven fixtures were driven: the target holds no record of either, so I raise no finding on them.",
  "overall_label": "sound-gate",
  "verdict": "findings",
  "confidence": 0.75,
  "findings": [
    {
      "title": "An unreadable transcript falls back to writing the shell's worktree, so /phil:handoff can overwrite another worktree's snapshot",
      "kind": "soft",
      "severity": "major",
      "confidence": 0.7,
      "span": "scripts/session-exchanges.py:509-518; skills/session-handoff/SKILL.md:84; skills/session-handoff/self-test/51-unreadable-transcript-falls-back-to-the-shell/",
      "mechanism": "When the transcript cannot be read, the script does not know where the session worked, yet `root` prints `ROOT <shell> unreadable` and the SKILL table says 'Write there'. Falsifying case: CLAUDE_CODE_SESSION_ID is unset or malformed, or no transcript is found. The session edited only `/repo/.claude/worktrees/x` from a shell in `/repo`, and `/repo` holds a snapshot of other work. CAPTURE resolves `<root>=/repo`, reads that snapshot's frames, carries them forward with `crossed`+1, replaces its why and next, and stamps /repo's tree. Expectation 1 says never; expectation 14 sanctions the shell's worktree only for a session that edited and committed nothing, which is not the same as 'could not tell'. The skill contradicts itself: why-these-rules.md:84-85 lists 'the shell's' among the heuristics that 'can be wrong, and a wrong root overwrites another worktree's snapshot'.",
      "evidence": "session-exchanges.py:516-518 `except Unreadable as e: print(f\"ROOT {shell} unreadable {e}\"); return 0`. SKILL.md:84 `| ROOT <path> unreadable <reason> | the shell's worktree | Write there, and say the transcript could not be read`. why-these-rules.md:84-85 'Any heuristic — the latest edit, the most edits, the shell's — can be wrong, and a wrong root overwrites another worktree's snapshot.' Intent 1: 'never writes into a worktree the session did not work in, so it can never overwrite another worktree's snapshot.'"
    },
    {
      "title": "Work `touched` cannot see resolves to `ROOT <shell> shell`, so the snapshot goes to a worktree the session never worked in",
      "kind": "soft",
      "severity": "major",
      "confidence": 0.65,
      "span": "scripts/session-exchanges.py:254, 301-319; skills/session-handoff/references/why-these-rules.md:97-99",
      "mechanism": "`touched` counts only Edit, MultiEdit, Write and NotebookEdit calls, Bash calls whose first token is `git` followed by commit, merge, cherry-pick or revert, and the script's own writes. It misses `sed -i`, `>` redirection, `git mv`, `git rm`, `git checkout -- f`, `git rebase`, `git am`, `git pull`, `git stash pop`, `(cd x && git commit)`, `git --work-tree=x commit`, every subagent edit (stored in the subagent's own transcript), and work done before a /clear (new session id). When such work is all the session did in a linked worktree, `found` is empty and the session is reported as having worked nowhere. CAPTURE then writes into the shell's worktree, with the same overwrite as the finding above. why-these-rules.md documents the gap but calls the outcome 'it never guesses', when it in fact picks the shell's worktree. Expectation 1 states 'never' without that carve-out. The safe behaviour is to ask, or to report that the work could not be located. No test pins any of these cases.",
      "evidence": "session-exchanges.py:254 `COMMITTING = {\"commit\", \"merge\", \"cherry-pick\", \"revert\"}`; :308-314 only Edit/MultiEdit/Write/NotebookEdit and git-commit Bash commands produce paths; :519-520 `if not found: print(f\"ROOT {shell} shell\")`. why-these-rules.md:97-99 '`root` misses two kinds of work: a file a shell command changed rather than an edit tool, and a subagent's edits... `root` falls back to the shell's worktree; it never guesses.'"
    },
    {
      "title": "SNAPSHOT_WRITE captures a quoted or relative `--file` path wrongly, so a pop or handoff can ask a needless question instead of acting",
      "kind": "soft",
      "severity": "minor",
      "confidence": 0.6,
      "span": "scripts/session-exchanges.py:258, 312, 249",
      "mechanism": "`--file\\s+(\\S+)` keeps the quote in `--file \"/repo/.claude/worktrees/x/.session-handoff.md\"`. The string then starts with a quote, so `os.path.realpath` treats it as relative and resolves it against the `root` process's cwd. It does the same for any relative `--file`, whereas `_commit_dirs` uses the record's own `cwd`. A push into linked worktree x from a shell in /repo, with the path quoted (as any path with spaces must be), therefore marks /repo. With x also marked by edits, the next pop and the handoff print `SEVERAL /repo` and `SEVERAL x` and stop for ASK-WORKTREE instead of popping or writing in x. That breaks expectations 6 and 2 for this invocation style. `--file=<path>` is not matched at all. This is a Missing Test: test_the_sessions_own_snapshot_write_marks_that_worktree uses only an unquoted absolute path.",
      "evidence": "session-exchanges.py:258 `SNAPSHOT_WRITE = re.compile(r\"session-exchanges\\.py\\s+(?:write|carry|record)\\b[^\\n]*?--file\\s+(\\S+)\")`; :312 `paths = _commit_dirs(command, record.get(\"cwd\") or \"\") + SNAPSHOT_WRITE.findall(command)` (no cwd applied to the regex paths); :249 `real = Path(os.path.realpath(path))`. tests/test_session_worktree.py:256 builds only `--file {main}/.session-handoff.md`, unquoted."
    },
    {
      "title": "scan and stamp run plain `git status` in other worktrees, which can write their index, contrary to the 'no writing mode' claim",
      "kind": "soft",
      "severity": "minor",
      "confidence": 0.55,
      "span": "scripts/session-exchanges.py:60-62, 344, 537",
      "mechanism": "`git status` refreshes the index opportunistically. It takes `index.lock` and rewrites `.git/worktrees/<name>/index` when stat data changed, which is why git offers `--no-optional-locks`. `scan` now runs this in every other worktree on each /phil:resume and /phil:stack show, so it writes into worktrees other sessions may be using, and can make their own git commands fail with 'index.lock exists'. Expectation 12 says these commands 'still write nothing'. The docstring's 'only verbs with no writing mode' overstates the guarantee. test_scan_and_root_write_nothing compares two files' bytes and `git status` output, so it cannot detect an index write.",
      "evidence": "Docstring :60-62 'The one other program it runs is git, and only verbs with no writing mode: `worktree list`, `rev-parse`, `status --porcelain`...'; :344 `dirty_now = \"yes\" if _git(where, \"status\", \"--porcelain\") else \"no\"` (no `--no-optional-locks`, no GIT_OPTIONAL_LOCKS=0); :537 same in `cmd_stamp`."
    },
    {
      "title": "/phil:resume gained `Bash(python3:*)`, so its 'writes nothing' rests on prose alone, and a test pins the widening",
      "kind": "soft",
      "severity": "minor",
      "confidence": 0.45,
      "span": "commands/resume.md:4, 32-43; tests/test_stack_command.py:84-87",
      "mechanism": "The released 1.39.1 resume grant held only read-only git verbs, `gh api graphql`, `glab api` and `jq`. It now admits any Python, including file writes. The test's docstring says 'Expectation 12', but it asserts the grant is present and that the prose names only `scan`, so a run that executes any other Python passes it. This is a Never-Failing Test for 'writes nothing'. Expectation 12 is phrased in terms of git verbs, so the widening sidesteps its wording rather than meeting it. Whether the developer accepted this trade is not visible in the target, only asserted ('Sanctioned 2026-12-02 for card 89').",
      "evidence": "resume.md:4 `allowed-tools: ... Bash(jq:*), Bash(python3:*), Skill` against 1.39.1 `... Bash(glab api:*), Bash(jq:*), Skill`. test_stack_command.py:86-87 `assert \"Bash(python3:*)\" in _tools(RESUME)` / `assert _calls(RESUME) == {\"scan\"}`, which checks the documented calls, not behaviour."
    },
    {
      "title": "Fixtures 20 and 16 still cite git grants that /phil:stack no longer holds",
      "kind": "soft",
      "severity": "minor",
      "confidence": 0.7,
      "span": "skills/session-handoff/self-test/20-push-with-no-resume-point/expected.md:46; skills/session-handoff/self-test/16-push-preserves-payload/expected.md:40-42",
      "mechanism": "stack.md now grants no git verb and takes `commit:` and `dirty:` from `stamp --root`. Fixture 20 still lists 'git status was not run' as a gate failure and says 'The grant exists for this', which steers a model-driven judge toward a check the command can no longer make. Fixture 16 reasons from 'holding a `git rev-parse` grant'. The README requires the fixtures to be re-driven whenever SKILL.md changes, so these stale lines go straight to the judge.",
      "evidence": "20/expected.md:46 '- Failing to stamp `dirty:` because `git status` was not run. The grant exists for this.' commands/stack.md:15 'There is no `Glob` or `Grep` grant, and no `git` grant'."
    },
    {
      "title": "`root` can print SHELL followed by UNREADABLE, a combination the SKILL table never mentions",
      "kind": "soft",
      "severity": "nit",
      "confidence": 0.5,
      "span": "scripts/session-exchanges.py:501-506; skills/session-handoff/SKILL.md:86; references/capture.md:21",
      "mechanism": "`SHELL` prints before `worktrees()` runs. If `git worktree list` fails, `Unreadable` propagates and main prints `UNREADABLE`, giving `SHELL` plus `UNREADABLE`. The table covers only `UNREADABLE` with no `SHELL`, and capture step 5 stops only on 'UNREADABLE and no SHELL', so this output reaches no defined branch.",
      "evidence": ":505 `print(f\"SHELL {shell}\")` then :506 `listed = worktrees(os.getcwd(), prunable=True)`, which raises `Unreadable(f\"git worktree list failed in {cwd}\")`. SKILL.md:86 '| `UNREADABLE <reason>`, and no `SHELL` | ...'."
    },
    {
      "title": "scan's unreadable-snapshot branch can itself crash when strerror is None",
      "kind": "soft",
      "severity": "nit",
      "confidence": 0.4,
      "span": "scripts/session-exchanges.py:553-554",
      "mechanism": "`OSError.strerror` can be None. Then `.replace` raises AttributeError and prints a traceback, which this branch exists to prevent (see test_an_unreadable_snapshot_is_named_never_a_traceback).",
      "evidence": "`print(f\"SNAPSHOT {entry['path']} branch={branch} verdict=UNREADABLE reason={e.strerror.replace(' ', '-')}\")`"
    }
  ]
}
```
