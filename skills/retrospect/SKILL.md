---
name: retrospect
description: This skill should be used when the user asks "where did the time go", "why did card 78 take so long", "what slowed this feature down", "measure touch time against wait time", "what is our flow efficiency", "what was our lead time over the last 14 days", or runs /phil:retrospect. It measures a card, a feature or the last N days from the forge, GitHub or GitLab, ranks the contributing causes by measured hours with the command behind each number, and writes nothing.
---

# Retrospect — where a span's time went

`/phil:retrospect` answers one question after the work is done: **where did the time go?** It measures
a span from the records that hold it, ranks the contributing causes by the hours each cost, and names the
command behind every number, so a reader can check any of them.

**Read the forge alone:** merged pull or merge requests, their commits, their pipelines and the
card's timeline. Transcripts, the nWave log, rule changes and document sizes stay unread, and no fix,
plan or write follows the report yet; the report's limits name what it did not count.

## Method

The method comes from this plugin's
`${CLAUDE_PLUGIN_ROOT}/docs/research/retrospect/retrospective-practices-canonical-sources.md`, which cites
each practice:

- **Value stream mapping frames the report.** Touch time against wait time, and flow efficiency, the
  touch share of elapsed time.
- **The fishbone becomes a ranked tree.** Causes group by category (waits, process, pipeline), and only
  measured hours rank. A cause without measured hours prints unranked; every cause the forge yields has
  hours, so only later record families will print one.
- **The blameless postmortem sets the grammar.** Every cause names a system, never a person or a
  session, and is a *contributing cause*, never a *root cause*.
- **Derby and Larsen's stages set the order:** measure, causes, then limits. The drill and the plan come
  between causes and limits once the skill suggests fixes.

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
| nothing, or a feature with no such line | print `USAGE name one span: a card number, a feature name, or --days N` and stop |

A card's span runs from its claim, its first pull or merge request, or 30 min before its first commit,
whichever came first. It ends at its close, its last linked merge or its last commit, whichever came
last, or now while the card is open. The claim is the card's first assignment on GitHub, and the first
add of its In Progress label on GitLab.

### 2. Resolve the forge and the target

Read the board constants in the working tree's `CLAUDE.md`. On GitHub the forge line names
`<owner/repo>`. On GitLab it names the host and the project, and the board block names the status
family, whose In Progress label is the claim label.

Where `CLAUDE.md` holds no board constants, read `git remote get-url origin`. Take the host and the path
from its `https://<host>/<path>` or `git@<host>:<path>` form, dropping any trailing `.git`. Host
`github.com` means `github --repo <path>`; any other host means `gitlab --host <host> --project <path>`.
A GitHub Enterprise host is out of reach: say so and stop. Say in one line, before the report, that the
target came from the remote. On GitLab with no status family, omit `--claim-label`; the span then starts
at the first merge request or commit.

### 3. Run the script, once

```
python3 -I ${CLAUDE_PLUGIN_ROOT}/skills/retrospect/scripts/retrospect-measure.py github --repo <owner/repo> --card <N>
python3 -I ${CLAUDE_PLUGIN_ROOT}/skills/retrospect/scripts/retrospect-measure.py gitlab --host <host> --project <group/project> --card <N> --claim-label '<In Progress label>'
```

Pass `--days <N>` in place of `--card <N>` for a days span. Take the script's path from the command that
loaded this skill, where `${CLAUDE_PLUGIN_ROOT}` is already expanded; loaded without the command, use
`scripts/retrospect-measure.py` in this skill's own directory.

**The script makes every read itself**: `gh api graphql` queries, `gh pr list`, `gh pr view` and
`gh run list` on GitHub; `glab api --hostname <host>` GETs on GitLab. It keeps the command behind each
record family and prints it beneath every cause that rests on it, for example:

```
evidence  glab api --hostname gitlab.example.invalid 'projects/acme%2Fwidgets/merge_requests/10/commits?per_page=100'
```

### 4. Print the report verbatim

Print the script's output in one fenced block, verbatim. Add no cause, number, fix or ranking of your
own. Retype nothing: a number copied by hand is a number nobody can reproduce. The run writes nothing.

| The script prints | Exit | Then |
|---|---|---|
| the report | 0 | print it, preceded only by step 2's one-line note where it applies |
| `FORGE-ERROR` and the command it ran | 2 | print both and stop: an unreachable forge or a missing scope stops before the report |
| `NOTHING-RECORDED` | 3 | print it and stop: the span holds no merge, commit or pipeline |
| `MISSING-EVIDENCE` | 4 | print it and stop: a cause rests on records no command read, a defect in the script; never fill the numbers in by hand |
| `SCRIPT-ERROR` | 1 | print it and stop: an unexpected failure, a defect in the script |
| `USAGE` | 64 | circuit breaker, `k = 1`: correct the invocation from this procedure once; on a second `USAGE`, print it and stop |

## What the report holds

1. **WHERE THE TIME WENT**: touch and wait as bars, with hours and shares; flow efficiency; merges and
   fix-ups; pipeline runs and failures.
2. **CONTRIBUTING CAUSES, BY MEASURED TIME LOST**: a tree of categories sorted by their summed hours.
   Each cause carries its global rank, its hours, a blameless line, its numbers and its evidence
   commands. The slice 01 causes:
   - **waits**: merges waiting between their last commit and their merge; the branch sitting idle
     between stretches of work, which the forge cannot explain; the card waiting between its claim and
     its first commit; the card staying open after its last merge.
   - **process**: fix-ups after the first merge, counted by their touch time.
   - **pipeline**: failed pipelines, counted by their run time.

   `none found` names a cause the records did not show, or showed for under three minutes.
3. **LIMITS**: the touch-time rule; wall-clock hours; how pipeline hours count; what was counted
   without reading; that causes overlap; what the forge cannot see; any read that filled its page; that
   one span is one data point.

## What the records keep

Both forges normalize to one record form: ids, timestamps and flags. **No person, no title and no
commit message survives normalization**: a fix-up is flagged from its title's first word or a `bug`
label, and the title is then dropped. So no cause can name a person, and a run over another project
carries none of its words. `--dump` prints the record form; `records <file>` measures it.

## Invariants

- **Read only:** every call is a `gh` read or a `glab api` GET naming its host, so no file, card,
  comment or label changes.
- **Print every cause with its numbers and its commands, or refuse it.** The script enforces this in
  code (`MISSING-EVIDENCE`).
- **Rank by measured hours only**, and print a cause without them unranked.
- **Name a system in every cause, never a person or a session.**
- **Print the report verbatim.**

## Self-test

`self-test/README.md` registers the fixtures; `tests/test_retrospect_measure.py` drives them, along with
the touch-time rule, the ranking and both forges' reads, and `tests/test_retrospect_command.py` pins this
file's wiring to the command.
