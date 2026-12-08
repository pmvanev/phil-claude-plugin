---
name: retrospect
description: This skill should be used when the user asks "where did the time go", "why did card N take so long", "run a retro on this feature", "what slowed this feature down", "how long did we wait on replies", "measure touch time against wait time", "what is our flow efficiency", "what was our lead time over the last 14 days", or runs /phil:retrospect. It ranks a card's, a feature's or the last N days' contributing causes by measured hours, from the forge and the working tree, cites the command behind each number, and writes nothing.
---

# Retrospect — where a span's time went

`/phil:retrospect` answers one question after the work is done: **where did the time go?** It measures
a span from the records that hold it, ranks the contributing causes by the hours each cost, and names the
command behind every number, so a reader can check any of them.

**Read two sources.** The forge gives merged pull or merge requests, their commits, their pipelines,
scheduled pipelines and the card's timeline. The working tree gives session transcripts on this machine,
the nWave execution log, commits that changed `CLAUDE.md` or a pipeline file, and the size of the planning
documents. No fix, plan or write follows the report yet; its limits name what it did not count.

**Take times and counts from a transcript, never a word**: no prompt, reply, tool input or answer reaches
the record form, the report or anything else.

## Method

The method comes from this plugin's
`${CLAUDE_PLUGIN_ROOT}/docs/research/retrospect/retrospective-practices-canonical-sources.md`, which cites
each practice:

- **Value stream mapping frames the report.** Touch time against wait time, and flow efficiency, the
  touch share of elapsed time.
- **The fishbone becomes a ranked tree.** Causes group by category (waits, process, pipeline,
  planning), and only measured hours rank. A cause without measured hours prints unranked: rule changes
  and oversized documents.
- **The blameless postmortem sets the grammar.** Every cause names a system, never a person or a
  session, and is a *contributing cause*, never a *root cause*.
- **Derby and Larsen's stages set the order:** measure, causes, then limits.

**Touch time is this skill's own rule, because no source gives one.** Commits less than 2 h apart count
as one stretch of work, credited from 30 min before its first commit to its last. The report states the
rule in its limits. Hours are wall clock, nights and weekends included.

## Procedure

### 1. Resolve the span

| The argument | The span |
|---|---|
| a card number: `78`, `#78`, `card 78` | `--card 78` |
| `--days N`, or `last N days` | `--days N`: every merge in the last N days |
| a feature's name | the card in the `Tracked on issue N` line of `docs/feature/<name>/feature-delta.md` |
| a window alone: `from <date> to <date>` | `--days N`, with N the whole days from `--from` to now, rounded up |
| nothing, or a feature with no such line | print `USAGE name one span: a card number, a feature name, or --days N` and stop |

Add `--from <date>` and `--to <date>` where the developer names a window: it clips any span, never widens
one, and the report says so. Use it where a card's span sweeps in merges from before or after the
delivery. A date is a UTC midnight, so for a window ending on a named day pass the day after it.

For a card span, find the feature: Grep `docs/feature/*/feature-delta.md` for `Tracked on issue <N>`
followed by a non-digit, outside backticks and quotes. With one match, its directory name is the feature.
With none, the span has no feature. With several, name them in one line before the report and pass none.
A days span has a feature only where the developer names one.

A card's span runs from its claim, its first pull or merge request, or 30 min before its first commit,
whichever came first. It ends at its close, its last linked merge or its last commit, whichever came
last, or now while the card is open. The claim is the card's first assignment on GitHub, and the first
add of its In Progress label on GitLab.

### 2. Resolve the forge and the target

Read the board constants in the working tree's `CLAUDE.md`. On GitHub the forge line names
`<owner/repo>`. On GitLab it names the host and the project, and the board block names the status
family, whose In Progress label is the claim label. Take the bug label from the declared label families;
where none is declared, the label is `bug`.

Where `CLAUDE.md` holds no board constants, read `git remote get-url origin`. Take the host and the path
from its `https://<host>/<path>` or `git@<host>:<path>` form, dropping any trailing `.git`. Host
`github.com` means `github --repo <path>`; any other host means `gitlab --host <host> --project <path>`.
A GitHub Enterprise host is out of reach: say so and stop. Say in one line, before the report, that the
target came from the remote. On GitLab with no status family, omit `--claim-label`; the span then starts
at the first merge request or commit.

### 3. Run the script, once

```
python3 -I ${CLAUDE_PLUGIN_ROOT}/skills/retrospect/scripts/retrospect-measure.py github --repo <owner/repo> --card <N> --repo-dir <root>
python3 -I ${CLAUDE_PLUGIN_ROOT}/skills/retrospect/scripts/retrospect-measure.py gitlab --host <host> --project <group/project> --card <N> --claim-label '<In Progress label>' --repo-dir <root>
```

Pass `--days <N>` in place of `--card <N>` for a days span. Add each of these that applies:

| Flag | When |
|---|---|
| `--repo-dir <dir>` | always: the working tree's root, which the local reads start from |
| `--feature <id>` | step 1 found the span's feature. Without it, the nWave log and the document sizes go unread, and the limits say so |
| `--from <date>`, `--to <date>` | the developer named a window |
| `--bug-label <name>` | the board's bug label is not `bug` |

Take the script's path from the command that loaded this skill, where `${CLAUDE_PLUGIN_ROOT}` is already
expanded; loaded without the command, use `scripts/retrospect-measure.py` in this skill's own directory.

**The script makes every read itself**: `gh api graphql` queries, `gh repo view`, `gh pr list`,
`gh pr view`, `gh issue list` and `gh run list` on GitHub; `glab api --hostname <host>` GETs on GitLab;
`git rev-parse`, `git worktree list` and `git log` in the working tree; and files under
`~/.claude/projects/` and `docs/feature/<id>/`. It keeps the command behind each record family and
prints it beneath every cause that rests on it, for example:

```
evidence  glab api --hostname gitlab.example.invalid 'projects/acme%2Fwidgets/merge_requests/10/commits?per_page=100'
```

### 4. Print the report verbatim

Print the script's output in one fenced block, verbatim. Add no cause, number, fix or ranking of your
own. Retype nothing: a number copied by hand is a number nobody can reproduce. The run writes nothing.

| The script prints | Exit | Then |
|---|---|---|
| the report | 0 | print it, preceded only by step 2's one-line note where it applies |
| `FORGE-ERROR` and the command it ran | 2 | print both and stop: an unreachable forge, a missing scope or a failed `git` read stops before the report |
| `NOTHING-RECORDED` | 3 | print it and stop: the span holds no merge, commit or pipeline |
| `MISSING-EVIDENCE` | 4 | print it and stop: a cause rests on records no command read, a defect in the script; never fill the numbers in by hand |
| `SCRIPT-ERROR` | 1 | print it and stop: an unexpected failure, a defect in the script |
| `USAGE` | 64 | circuit breaker, `k = 1`: correct the invocation from this procedure once; on a second `USAGE`, print it and stop |

## What the report holds

1. **WHERE THE TIME WENT**: touch and wait as bars, with hours and shares; flow efficiency; merges and
   fix-ups; pipeline runs and failures.
2. **CONTRIBUTING CAUSES, BY MEASURED TIME LOST**: a tree of categories sorted by their summed hours.
   Each cause carries its global rank, its hours, a blameless line, its numbers and its evidence
   commands. The causes:
   - **waits**: merges waiting between their last commit and their merge; the branch sitting idle
     between stretches of work; the card waiting between its claim and its first commit; the card
     staying open after its last merge; steps stopped for a human reply, from the transcripts; roadmap
     phases left open while later phases started and finished inside them.
   - **process**: fix-ups after the first merge, counted by their touch time; fixes that took more than
     one merge; blocked steps waiting to be dispatched again; and, unranked, the rules or the pipeline
     changing during the delivery.
   - **pipeline**: failed main-branch pipelines and other failed pipelines, each counted by its run time.
   - **planning**, unranked: planning documents past 100 KB.

   A wait on a human reply runs from the end of a turn to the next prompt, or from a question the agent
   asked to its answer. A fix-up's branch, after at most one `name/` segment, or its title begins `fix`,
   `bugfix` or `hotfix`; or its title begins `revert`; or it carries the bug label, or closes or cites a
   bug card. A fix merge whose branch name repeats or extends an earlier fix's, as `fix-x-finalize`
   extends `fix-x`, joins that fix. A roadmap phase is a step id up to its first `-`, `03` in `03-07`;
   the report names the scheduled runs beside a phase left open, and the limits say the log cannot tell
   why it stayed open.

   `none found` names a cause the records did not show, or showed for under three minutes.
3. **LIMITS**: the touch-time rule; wall-clock hours; how pipeline hours count; what was counted
   without reading; that causes overlap; each local record family, read or not counted; where no
   transcript on this machine covers the span, that waits on a human reply went uncounted; the window;
   any read that filled its page; that one span is one data point.

## What the records keep

Both forges and the working tree normalize to one record form: ids, timestamps, sizes and flags.
**No person, no title, no description, no commit message, no log reason and no transcript word survives
normalization**: a fix-up is flagged from its branch's or title's first word, the bug label, or a bug
card its description cites or it closes, and the text is then dropped. So no cause can name a person, and a run
over another project carries none of its words. The evidence lines do carry paths, which name the home
directory, and the repository's owner. `--dump` prints the record form; `records <file>`
measures it; `local` prints the working tree's records alone, and every local cause cites it as its
evidence.

## Invariants

- **Read only:** every call is a `gh` read, a `glab api` GET naming its host, or a `git rev-parse`,
  `worktree list` or `log`, so no file, card, comment or label changes.
- **Print every cause with its numbers and its commands, or refuse it.** The script enforces this in
  code (`MISSING-EVIDENCE`).
- **Rank by measured hours only**, and print a cause without them unranked.
- **Name a system in every cause, never a person or a session.**
- **Print the report verbatim.**

## Self-test

`self-test/README.md` registers the fixtures; `tests/test_retrospect_measure.py` drives them, along with
the touch-time rule, the ranking and both forges' reads. Fixture 04 holds a transcript with a
distinctive phrase and fails if any output carries it. `tests/test_retrospect_hidden_waits.py` covers the
working-tree reads, and `tests/test_retrospect_command.py` pins this file's wiring to the command.
