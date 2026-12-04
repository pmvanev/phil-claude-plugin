# Feature Delta — resume-from-card-worktree (`/phil:resume <card>`)

> Single narrative file for the feature. DISCUSS findings live here as
> `## Wave: DISCUSS / [REF|WHY|HOW]` sections. Machine artifact: `slices/slice-01-resume-in-the-cards-worktree.md`.
> SSOT update: `docs/product/journeys/session-handoff.yaml` gains the `locate` step and its error paths.
> Board: issue 128, In Progress.
> Build path: DISCUSS only — the deliverable is prose (CLAUDE.md, edd-loop DDD8).

---

## Wave: DISCUSS / [REF] Source

The request, as the developer wrote it on 2026-12-04, and as issue 128's title holds it:

> resume should check for a worktree for an issue and run from there for that session-handoff if one
> is found

`/phil:resume` 1.44.0 takes no argument. It reads the snapshot at the root of the worktree the session
stands in. With none there, it runs `session-exchanges.py scan`, names every snapshot another worktree
holds (`SNAPSHOT-ELSEWHERE`), and leaves the move to the developer: "`/phil:resume` run from that
worktree reads it whole" (`skills/session-handoff/references/bootstrap.md` section 8). Its grant holds
no `EnterWorktree` and no `git worktree list`.

`/phil:start` already finds a card's worktree and moves the session in
(`skills/start/references/worktree.md`). It names `/phil:resume` as the next step for a card underway.
So a developer who knows the card today runs `/phil:start <n>`, which also claims the card, and then
`/phil:resume`. This feature lets `/phil:resume <n>` make that move itself.

## Wave: DISCUSS / [REF] Persona & Job

- **Persona:** `kai-session-relay`. Kai owns the session boundary.
- **Job:** `carry-work-across-session-boundaries`, unchanged. Naming the card reaches the job's
  bootstrap step faster.
- **JTBD one-liner:** *When I come back to a card I left mid-work, name the card and land in its
  worktree with its snapshot read, so I do not have to find the worktree myself.*

## Wave: DISCUSS / [REF] Feature type & framing

- **Feature type:** developer tool, user-facing. The developer types `/phil:resume <n>` and reads its
  report.
- **Brownfield change** to `commands/resume.md` and `skills/session-handoff/references/bootstrap.md`.
  It reuses `/phil:start`'s rule for which worktree is a card's, narrowed by D1.
- **Research depth:** lightweight. Every sad path below reuses a rule `/phil:start` already settled.

## Wave: DISCUSS / [REF] Scope

**In scope**

- `/phil:resume` accepts one argument naming a card: a number, with or without `#`, or this repo's
  issue URL (D4).
- It finds the card's worktree by folder name (D1), enters it with `EnterWorktree`, and runs the
  existing BOOTSTRAP path there.
- The sad paths D2, D3 and D6–D10 name.
- The card check D13 names.

**Out of scope**

- `/phil:resume` with no argument: it behaves as it does in 1.44.0.
- Claiming the card, or any board write. `/phil:start` owns the claim.
- Everything BOOTSTRAP does once the session stands in the worktree.

**Suggestions — outside scope until the developer selects one**

- S1. Match a worktree checked out on the developer's open pull or merge request branch for the card.
  The developer declined it for now (D1).
- S2. Accept a title or description and search the board. The developer declined it for now (D4).

## Wave: DISCUSS / [REF] Locked decisions

Status: **Confirmed** (developer's answer or the request's own words) · **Proposed** · **Open**.
D6–D12 were proposed from rules `/phil:start` already settled; the developer accepted all seven on
2026-12-04.

- **[D1] Match by folder name only.** *Confirmed — developer, 2026-12-04.* A worktree is the card's
  when `git worktree list --porcelain` lists it under `.claude/worktrees/` with a name starting
  `issue-<n>-`, the name `/phil:start` gives it. The match makes no forge call, so it works the same on
  GitHub and GitLab and meets CLAUDE.md's both-forges rule with no GitLab reference file.
- **[D2] A locked worktree: ask first.** *Confirmed — developer, 2026-12-04.* Where the entry carries
  a `locked` line, quote its reason and enter only on the developer's yes. A no runs the ordinary
  resume where the session stands, and says why.
- **[D3] No worktree found: say so, resume here.** *Confirmed — developer, 2026-12-04.* Say no
  worktree was found for the card, then run the ordinary resume where the session stands, scan
  included.
- **[D4] Number or link.** *Confirmed — developer, 2026-12-04.* The argument is a number, `#<n>`, or
  an issue URL in this repo. Resume searches no title or description.
- **[D5] Typing the number is the yes to move.** *Confirmed — the request: "run from there".* Enter
  one unlocked worktree with no question, as `/phil:start` does.
- **[D6] Already there: no move.** *Confirmed — developer, 2026-12-04.* Where
  `git rev-parse --show-toplevel` is the card's worktree, call no tool and skip the lock question:
  the lock is this session's.
- **[D7] Several worktrees: ask which.** *Confirmed — developer, 2026-12-04.* List each with its
  branch and lock, and ask. No pick runs the ordinary resume where the session stands.
- **[D8] A `prunable` entry is not the card's.** *Confirmed — developer, 2026-12-04.* It has lost its
  folder. The report names `git worktree prune` for the developer to run.
- **[D9] An argument that names no card here.** *Confirmed — developer, 2026-12-04.* For words, or a
  URL in another repo, say the argument was not used and why, then run the ordinary resume where the
  session stands, as D3 does.
- **[D10] The tool refuses.** *Confirmed — developer, 2026-12-04.* Quote `EnterWorktree`'s refusal,
  stay put, and run the ordinary resume where the session stands.
- **[D11] The grant.** *Confirmed — developer, 2026-12-04.* `commands/resume.md` adds `EnterWorktree`,
  `Bash(git worktree list:*)` and an `argument-hint`, and keeps `mutates: true`. Its sentence "This
  command writes nothing" stays true: entering a worktree moves the session and writes no file.
  `git worktree list` has no writing mode (git 2.53.0). The command needs no `ExitWorktree`: from inside
  another worktree session, `EnterWorktree` with a `path` under `.claude/worktrees/` switches directly,
  and every D1 match lies there.
- **[D12] The report names the move first.** *Confirmed — developer, 2026-12-04.* Before the
  freshness verdict, one line says which worktree the session entered, or why it stayed. The 300-word
  bound counts it as mandatory.
- **[D13] Say whose work the snapshot is.** *Confirmed — developer, 2026-12-04, as S3; derived rather
  than recorded, so slice 03's decision stands.* The developer asked to compare the snapshot's claimed
  card with the card named. The snapshot records no card: session-handoff slice 03 tested that field
  and left it unbuilt, and `references/why-these-rules.md` forbids building it. So derive the card from
  where the snapshot lives, as the board-divergence check derives its facts. Where BOOTSTRAP reads a
  snapshot outside the named card's worktree — after D2's no, D3, D7's no pick or D10 — read card `<m>`
  from the worktree's folder name (`issue-<m>-`) or its branch (`worktree-issue-<m>-`). A different
  card: name both in one line. No card in either name: say the snapshot's card is unknown. The same
  card: add nothing. A snapshot in the named card's own worktree is that card's by D1 and gets no line.
  The check records nothing and resolves nothing.

## Wave: DISCUSS / [REF] Promises

One promise per behaviour; each becomes a self-test fixture.

| ID | Given | When | Then | Source |
|---|---|---|---|---|
| P1 | one unlocked worktree `issue-<n>-*`, holding a snapshot | `/phil:resume <n>` | the session enters it; BOOTSTRAP reads that snapshot | request, D5 |
| P2 | no worktree `issue-<n>-*` | `/phil:resume <n>` | says none was found; the ordinary resume runs here | request, D3 |
| P3 | the card's worktree is locked | `/phil:resume <n>` | quotes the lock's reason, asks; enters only on yes; a no resumes here | D2 |
| P4 | an argument of `#<n>` or this repo's issue URL | `/phil:resume #<n>` | behaves as P1 or P2 for card `<n>` | D4 |
| P5 | the session already stands in the card's worktree | `/phil:resume <n>` | no tool call, no lock question; BOOTSTRAP runs | D6 |
| P6 | two worktrees `issue-<n>-*` | `/phil:resume <n>` | lists both with branch and lock, asks; no pick resumes here | D7 |
| P7 | the only match is `prunable` | `/phil:resume <n>` | treats it as no worktree, names `git worktree prune` | D8 |
| P8 | a title, or a URL in another repo | `/phil:resume <words>` | says the argument was not used and why; resumes here | D9 |
| P9 | `EnterWorktree` refuses | `/phil:resume <n>` | quotes the refusal; resumes here | D10 |
| P10 | no argument | `/phil:resume` | behaves as 1.44.0 | scope |
| P11 | no worktree for `<n>`; the session stands on `worktree-issue-<m>-*` with a snapshot | `/phil:resume <n>` | names card `<m>` as the snapshot's card, beside card `<n>` | D13 |
| P12 | no worktree for `<n>`; the session stands in the main checkout with a snapshot | `/phil:resume <n>` | says the snapshot's card is unknown | D13 |

P1 and P2 come from the request; P3–P12 from the developer's answers.

**Exploration judgment.** Bounded Quint exploration was skipped. Every sad path above reuses a rule
`/phil:start`'s `references/worktree.md` settled and shipped in 1.25.0, and the one interaction
between sessions, a lock, is already a question to the developer.

## Wave: DISCUSS / [REF] Journey

`docs/product/journeys/session-handoff.yaml` gains a `locate` step before `bootstrap`: Kai names the
card; the tool finds its worktree and moves the session in. Its error paths cover P2, P3, P6, P9, P11
and P12, and each recovers into `bootstrap` where the session stands. Its emotion is `not supplied`:
the developer gave no account of it.

## Wave: DISCUSS / [REF] Slices

One slice. It is the walking skeleton and the whole feature: a reviewer can judge one command change,
one bootstrap section and its fixtures in one pass.

- **Slice 01 — resume in the card's worktree.** `slices/slice-01-resume-in-the-cards-worktree.md`.

## Wave: DISCUSS / [REF] Definition of Done

- P1–P12 each hold, with a fixture under `skills/session-handoff/self-test/` that fails without the
  prose behind it.
- `python3 -m pytest -q` and `scripts/check-invariants.py` pass.
- `plugin-dev:skill-reviewer`, `plugin-dev:plugin-validator`, `/phil:harden-instructions` and
  `phil:eos` have run over every touched file, and the commit message names them.
- The plugin version is bumped.

## Wave: DISCUSS / [REF] Open questions

None. The developer accepted D6–D12 and took up S3 as D13 on 2026-12-04.
