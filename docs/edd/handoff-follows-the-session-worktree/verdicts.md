# Verdicts — the snapshot follows the session's worktree

Every verdict is the developer's, given through `/phil:edd`'s ask. Times are UTC. `expectations.md`
states each numbered expectation; the short forms below only name them.

## How the evidence was gathered

Independent `phil:edd-evidence-producer` agents ran each scenario in a throwaway repository. None of
them built the change. Most ran `/phil:handoff`, `/phil:stack` or `/phil:resume` in a headless Claude
session that loaded this branch's working tree as the plugin, version 1.41.0 (released as 1.42.0). The build session's
worktree guard refused those runs, and the developer allowed them at 03:15Z:
`Allow it for this run`.

**What the runs do not show.** Headless runs skip permission checks, so no run tested the commands'
grants. Expectation 12's verdict rests on what the runs wrote and on
`scripts/check-readonly-commands.py`, not on a grant refusing a call. A headless run also cannot answer
a question, so where a command asked, the evidence shows the question and that the command wrote nothing,
never what follows an answer. And `/phil:resume`'s own `git status` grant, older than this card, can
rewrite a stale index in the worktree it runs in: expectation 12's runs found every index identical
before and after, which may only mean none was stale.

`evidence/` keeps each producer's return verbatim. `evidence/SHA256SUMS` records, by hash only, the
session transcripts the runs wrote: they hold whole sessions and are too large to keep.

## Round 1 — after the build (2026-12-03)

| # | Short form | Verdict | When | Evidence |
|---|---|---|---|---|
| 1 | never writes into an untouched worktree | accept | 03:18Z | `evidence/E1.md` |
| 2 | linked work from a main shell lands in the linked worktree | accept | 03:18Z | `evidence/E2.md` |
| 3 | two worktrees: ask, write nothing | accept | 03:18Z | `evidence/E3.md` — named both worktrees and wrote nothing; a headless run asks in plain text |
| 4 | one worktree: write, no question | accept | 03:18Z | `evidence/E4.md` — the scenario as specified had no decision to record and ended `NO-OP`; a variant with a decision wrote into the shared worktree with no question |
| 5 | push lands in the linked worktree | accept | 03:20Z | `evidence/E5.md` |
| 6 | pop pops the linked worktree's frame | dropped by the developer: "drop this" | 03:20Z | `evidence/E6.md` — no run: the producer declined to pass the worktree guard on an authorization relayed by the build session |
| 7 | resume names a snapshot elsewhere | accept | 03:20Z | `evidence/E7.md` |
| 8 | judged against its own worktree | accept | 03:20Z | `evidence/E8.md` |
| 9 | show names a snapshot elsewhere | accept | 03:21Z | `evidence/E9.md` |
| 10 | several snapshots: name all, choose none | accept | 03:21Z | `evidence/E10.md` |
| 11 | a prunable worktree is skipped | accept | 03:21Z | `evidence/E11.md` — the scan script run directly; no command ran |
| 12 | resume and show write nothing | accept | 03:21Z | `evidence/E12.md` |
| 13 | compare-and-swap, exchanges and ceiling unchanged | accept | 03:21Z | `evidence/E13.md` — no run reached the 300-word ceiling |
| 14 | a session that changed nothing writes in the shell's worktree | accept | 03:21Z | `evidence/E14.md` |
| 15 | carried through the passes, version bumped | accept | 03:21Z | `evidence/E15.md` |

## The adversarial review

`phil:adversarial-reviewer` reviewed the build once, after round 1's evidence, and a
`phil:adversarial-verifier` judged each finding on its own. Full report: `evidence/REVIEW.md`. The
code reviews are a separate step, traced in `stabilize.md`.

- **Label:** sound-gate. **Verdict:** findings.
- **Raised 8, confirmed 6, refuted 2.**

| Finding | Severity | Confirmed | What it found | Outcome |
|---|---|---|---|---|
| F1 | major | yes | With the transcript unreadable, the handoff fell back to the shell's worktree, where it could overwrite another session's snapshot. | fixed, `75ca7a7` |
| F2 | major | yes | Work the transcript reader could not see — shell writes, subshell commits, helper agents, work before a `/clear` — made the handoff fall back the same way. | fixed, `75ca7a7`: `root` now sees shell writes and subshell commits, and `HELD` makes the handoff, push and pop ask before a fallback writes over an unread snapshot; helper agents' edits stay invisible, and the run recorded no change for work before a `/clear` |
| F3 | minor | yes | A quoted or relative `--file` path to the snapshot caused a needless question. | fixed, `75ca7a7` |
| F4 | minor | yes | `git status` in another worktree could rewrite its index. | fixed, `75ca7a7` (`GIT_OPTIONAL_LOCKS=0`) |
| F5 | — | refuted | The claim: `/phil:resume`'s new `python3` grant widens what a read-only command can run. Refuted: the grant is disclosed, sanctioned and in the repo's pattern. | — |
| F6 | minor | yes | Fixtures 16 and 20 cited git grants `/phil:stack` no longer holds. | fixed, `75ca7a7` |
| F7 | nit | yes | `root` could print `SHELL`, then `UNREADABLE`, a pair no table row covered. | fixed, `75ca7a7`; its test tightened in `01da6fe` |
| F8 | — | refuted, verifier's confidence 0.65 | The claim: a missing `strerror` crashes the script. The verifier found no path that reaches it, reasoning without a run. | — |

At 04:45Z the developer chose **fix** for F1, F2 and F3, and for three code-review findings: a torn
transcript, a failed `git status` read as clean, and a relative snapshot path. The build session fixed F4, F6
and F7, a minor, a minor and a nit, in the same commits without a separate ask. The fixes added the
`HELD` line: after a fallback to the shell's worktree, `root` flags a snapshot there that the session
is not known to have read, and the handoff, push and pop ask before writing over it.

## Round 2 — after the fixes (2026-12-03)

The fixes changed what expectations 1, 2, 5, 8, 12 and 14 promise in practice, so the developer chose
fresh evidence and a fresh verdict for those six, with no second adversarial review:
"1 fix, 2 evidence only" (16:05Z).

| # | Verdict | When | Evidence |
|---|---|---|---|
| 1 | accept | 16:46Z | `evidence/E1-r2.md` — a `sed`-only edit in the linked worktree routed the snapshot there; a read-only session met an unread snapshot, asked and wrote nothing |
| 2 | accept | 16:46Z | `evidence/E2-r2.md` — an edit and commit, then a `sed` chained to a failing command, both routed to the linked worktree |
| 5 | accept | 16:46Z | `evidence/E5-r2.md` |
| 8 | accept | 17:11Z | `evidence/E8-r2.md` — includes a forged header, printed as `invalid` with none of its text echoed |
| 12 | accept | 17:11Z | `evidence/E12-r2.md` — every snapshot, index, branch tip and status identical before and after four runs |
| 14 | accept | 17:11Z | `evidence/E14-r2.md` — with no snapshot anywhere, a read-only session writes in the shell's worktree with no question |

## Waivers

| What | Reason | When |
|---|---|---|
| No test pins expectation 15 | Finish without a pin; the commit message is the record. Give your reason, or accept mine: it is a process step, not a behaviour. | 2026-12-03 04:45Z |
| A corrupt transcript record makes `root` stop with a traceback (code review R046, R047) | Take back my last fix and record the crash on a corrupt record as known: the finder stops with a traceback and writes nothing. | 2026-12-03 19:39Z |
| Two fixture-test findings that predate the card: the shared reader merges a fixture's runs, and one budget test checks two things | Tighten the two placement checks so the forbidden pairs fail, reading each run on its own for those checks; waive the two older ones as predating the card. | 2026-12-03 20:32Z |

## Observations no verdict rests on

- **An empty final reply.** In the runs for expectations 1, 2, 4, 7 and 14, the snapshot's copy of
  the session's last three exchanges recorded an empty last reply: the handoff's report stayed in
  hidden reasoning. This predates issue 89.
