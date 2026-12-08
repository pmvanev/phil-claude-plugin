<!-- markdownlint-disable MD024 -->
# Feature Delta — retrospect (`/phil:retrospect`)

Wave: DISCUSS (2026-12-03) · Density: lean
Build path: DISCUSS only — the deliverable is prose, so DESIGN, DISTILL and DELIVER stay out (CLAUDE.md,
edd-loop DDD8). Tracked on issue 78, In Progress.
SSOT updates: `docs/product/jobs.yaml` (new job), `docs/product/personas/morgan-feature-owner.yaml`
(retrospective facet). No journey file: the research precursor (D1) decides how the report renders, and
a journey written before it would be rewritten.

---

## Wave: DISCUSS / [REF] Source

The request, issue 78's body, copied unchanged on 2026-12-03:

> Nothing in the plugin asks where a feature's time went. The retrospective in #77 answered by hand, and
> its answer surprised: about 25 hours of coding spread over eight days, with the rest lost to deploys
> that broke, rules that changed mid-delivery, cron waits, waits on the developer and planning documents
> too large to load. Each cause was invisible from inside any one session. `/phil:retrospect` makes that
> question routine.
>
> ## What it does
>
> 1. **Measures where the time went** over a span the developer names — a feature, a card, or the last N
>    days — from the records that hold it: commits and their timing, merged pull requests and the fix-ups
>    after each, pipeline durations and failure rates, the card's timeline, the nWave execution log, and
>    session transcripts for time spent waiting on the developer.
> 2. **Ranks the causes by time lost**, each with the numbers behind it and the command that produced
>    them.
> 3. **Suggests a concrete fix for each cause** — a change someone can make tomorrow, not a direction.
>    "Improve CI" fails; "add a beta stage that runs the production checks before the production deploy"
>    passes. Each suggestion names what changes and where — a rule line, a pipeline stage, a standing
>    grant, a skill — and estimates the time it saves from the step 1 measurement.
> 4. **Plans the fixes.** It orders them by time saved against effort, sequences any that depend on each
>    other, and routes each by the table under *Where a finding about a standard goes* in
>    [`CLAUDE.md`](https://github.com/pmvanev/phil-claude-plugin/blob/main/CLAUDE.md): a note in the
>    project's CLAUDE.md, a fold into a skill with its fixture, or a card on the board. Each step names
>    the measure that will show, at the next retrospective, whether it worked.
> 5. **Enacts the plan on approval.** It presents the whole plan, then writes what the developer
>    approves: each CLAUDE.md note, each skill fold, and each card, filed at the board position the plan
>    gives it, with its suggestion, estimate and measure in the body. Nothing is written without a yes. A
>    cause that matches a defect already recorded once becomes a check, per CLAUDE.md's *found twice*
>    rule.
> 6. **Reports its limits**: what it counted without reading, what its hours include, and what one data
>    point cannot show.
>
> ## Method: established practice, researched first
>
> The skill applies retrospective techniques with a track record rather than inventing its own.
> Research them with `/nw-research` before DISCUSS, and adopt each one for the job it does well:
>
> - **Value stream mapping** separates touch time from wait time. #77's headline — 25 hours of work
>   across eight days — is exactly that measure, so it frames the whole report.
> - **A fishbone (Ishikawa) diagram** sorts the causes into categories such as pipeline, process,
>   people, tooling and planning, so a delay that spans several categories shows up as one pattern
>   rather than many unrelated incidents.
> - **5 Whys** drills each major cause to the root that a CLAUDE.md note or a card can fix. In #77,
>   "fixes after each merge" leads, three whys down, to "no stage before production".
> - **The blameless postmortem** sets the tone: findings name a system, a rule or a missing check, never
>   a person or a session.
>
> The research decides which of these the skill keeps and how each renders in a terminal, where a
> fishbone must read as text. It also records any practice it finds that beats these, and cites each one.
>
> ## Done when
>
> - A research document cites each practice the skill adopts and the job it does there.
> - The command and its skill exist, authored through `nw-discuss` and `plugin-dev` as
>   [`CLAUDE.md`](https://github.com/pmvanev/phil-claude-plugin/blob/main/CLAUDE.md) requires.
> - Run over the feature behind #77, it finds at least the six causes that retrospective found.
> - Fixtures pin five behaviours: every cause carries its evidence and the command that reproduces it; a
>   suggestion that names no specific change fails the run; every plan step carries a route and a
>   measure; no note or card is written without a yes; a cause already open on the board joins that card
>   instead of becoming a duplicate.
>
> ## Open questions
>
> - **Which records it may read.** Session transcripts live outside the repo and may hold sensitive
>   content; a public board must receive none of it, as #77 had to strip another project's details.
> - **Where its notes go** when the finding concerns a repo other than the one it runs in.
> - **Cadence.** It runs on request; a scheduled run at each feature's close is a later choice.

## Wave: DISCUSS / [REF] The gap, measured

Read 2026-12-03 on this machine:

- **No surface measures elapsed time.** `board-snapshot` says where a board stands, `resume` where a
  session stands, `nwave-slice-status` which steps are done. None reads durations, waits or fix-ups.
- **Issue 77 did the job by hand once.** It found six causes, biggest first: production found the bugs
  (8 slice merges drew about 25 fix merges; 30% of 81 main pipelines failed, about 21 minutes each);
  every fix took the full bugfix flow; the pipeline and the rules changed under the delivery; steps
  closed only on a schedule; steps waited on the developer (15 of one session's 33 hours); planning
  documents outgrew the context (a 448 KB feature delta, a 323 KB roadmap). Its own limits: rulings
  counted by id, not read; waiting hours include overnight gaps; one feature is one data point.
- **The measured feature lives on GitLab, and is identified.** Issue 77 calls it "a feature in another
  repo". On 2026-12-03 the measured repo's own `CLAUDE.md` pinned it: its rules cite one card for the
  448 KB feature delta, the 25 fix merge requests and the weekly-schedule wait. This record keeps that
  repo's feature and host out, as issue 77 did; the developer holds them.
- **The routing table and the *found twice* rule exist only in this repo.** Neither `Where a finding`
  nor `found twice` appears in the `CLAUDE.md` of three other repositories on this machine. Step 4 and step 5 of the
  request read both. D20 settles it.
- **Session transcripts are local.** `~/.claude/projects/` holds 105 project directories, one per
  checkout and worktree, named by path.

## Wave: DISCUSS / [REF] Pre-requisites

- **Research precursor (D1), done 2026-12-03.** `docs/research/retrospect/retrospective-practices-canonical-sources.md`,
  27 sources. An evidence review and a source fetch checked it the same day, and both sets of corrections
  are folded in. Its gaps: the primary books went unread, and no source gives a method for deriving touch
  time from commit timestamps, so slice 01 must define and state its own (D14).
- **The feature behind issue 77 is identified** (*The gap, measured*). Slice 02's dogfood reads its
  span from that card's timeline.
- **Existing artifacts touched:**
  - new: `commands/retrospect.md`, `skills/retrospect/SKILL.md`, its references and `self-test/`;
  - edited: `README.md`, `.claude-plugin/plugin.json`, `docs/product/jobs.yaml`,
    `docs/product/personas/morgan-feature-owner.yaml`, `skills/shared/README.md` (a decision-request
    consumer), and the board-prose-surface list in this repo's `CLAUDE.md`.

## Wave: DISCUSS / [REF] Persona ID

**`morgan-feature-owner`, extended with a retrospective facet — no new persona.** Morgan owns a feature
end to end. The retrospective asks Morgan's question after the feature closes: where did the time go,
and what changes before the next one. Same developer, same unit of ownership; only the moment differs.

## Wave: DISCUSS / [REF] JTBD one-liner

**New job: `learn-where-a-features-time-went`.**

> When a feature takes days longer than its work, I want the lost time measured, its causes ranked with
> evidence, and each cause turned into a change I approve and someone can make tomorrow, so the next
> feature does not lose time the same way.

## Wave: DISCUSS / [REF] Locked decisions

Status: **Confirmed** — the request states it, the developer decided it, or a repo rule requires it;
**Proposed** — this DISCUSS wrote it and the developer has not ruled.

| ID | Decision | Status and source |
|----|----------|-------------------|
| D1 | **Research is a precursor.** One `nw-research` document cites value stream mapping, the fishbone, 5 Whys and the blameless postmortem, plus any practice that beats them. It states the job each does, decides which the skill keeps, and says how each renders as terminal text. It lands before slice 01 and may revise any decision here; this file dates each revision. | Confirmed, request. The card asked for research before DISCUSS; on 2026-12-03 the developer launched DISCUSS first, knowing research had not run. **Met 2026-12-03:** `docs/research/retrospect/retrospective-practices-canonical-sources.md`, checked by an evidence review and a source fetch. Keeps value stream mapping and the blameless postmortem; adapts the fishbone, 5 Whys, two DORA measures, constraint-first ordering, Derby and Larsen's stage order and Little's Law; rejects the Flow Framework, lean wastes and formal causal methods. |
| D2 | **The span** is a feature, a card, or the last N days, named by the developer. | Confirmed, request step 1. |
| D3 | **The records read**: commits and their timing, merged pull or merge requests and the fix-ups after each, pipeline durations and failure rates, the card's timeline, the nWave execution log, and session transcripts. | Confirmed, request step 1. |
| D4 | **The run reads transcripts on this machine and takes only numbers from them**: durations and counts, never a quoted word, on the board, in a CLAUDE.md note, in a card or in the printed report. | Confirmed, developer, 2026-12-03 ("Read; numbers only"). |
| D5 | **A finding whose fix belongs to another repo goes to that repo's board, on a yes**, and only where that repo's `CLAUDE.md` records its board. | Confirmed, developer, 2026-12-03. |
| D6 | **Where the other repo records no board, the plan prints the finding with its target repo named**, and the run writes nothing there. | Confirmed, developer, 2026-12-04, accepting the proposal; the 2026-12-03 answer named the condition, not what happens otherwise. |
| D7 | **It runs on request.** A scheduled run at each feature's close is out of scope. | Confirmed, request (Open questions, *Cadence*). |
| D8 | **Every cause carries the numbers behind it and the command that reproduces them**, and causes rank by time lost. *Refined by research, 2026-12-03:* only measured hours rank; a cause without them prints unranked; each drill step cites a record or prints `unmeasured`. | Confirmed, request steps 1–2 and Done when. |
| D9 | **A suggestion that names no specific change fails the run.** A specific change names what changes and where — a rule line, a pipeline stage, a standing grant, a skill — and its estimate comes from the step 1 measurement. | Confirmed, request step 3 and Done when. |
| D10 | **Every plan step carries a route and a measure**: what the next retrospective reads to tell whether the step worked. *Refined by research, 2026-12-03:* prefer a standard measure — flow efficiency, or DORA's rework and change fail rates as labelled proxies — compared with the next span, never set as a target. | Confirmed, request step 4 and Done when. |
| D11 | **Nothing is written without a yes**: no CLAUDE.md note, skill fold, card or comment. | Confirmed, request step 5 and Done when. |
| D12 | **A cause already open on the board joins that card** instead of becoming a new one. | Confirmed, request Done when. |
| D13 | **Findings name a system, a rule or a missing check, never a person or a session.** Each is a *contributing cause*, never a *root cause*, in a line of the form *system — how it cost time — the change*. | Confirmed, request (blameless postmortem); the term, developer, 2026-12-03 ("Contributing cause"), departing from the card's "root"; the line form, research. |
| D14 | **The report states its limits**: what it counted without reading, what its hours include, and what one data point cannot show. *Extended by research, 2026-12-03:* every hours-saved estimate is a forecast from one span; how touch time was derived from timestamps; which causes went unranked. | Confirmed, request step 6. |
| D15 | **GitHub and GitLab ship together**, both forges' mechanics from `phil:issue-board`; every `glab` call names its host. | Confirmed, repo rule (CLAUDE.md, *Build path*). |
| D16 | **It composes prose for the board**, so it names `rules/writing.md` and ships a fixture that fails without that citation; it rewrites no human's words it quotes from a card. | Confirmed, repo rule (CLAUDE.md, *Board surfaces that compose prose*). |
| D17 | **Its approval ask follows the decision-request standard.** | Confirmed, repo rule (`skills/shared/decision-request.md`; `check-decision-request-reference.py`). |
| D18 | **`mutates: true`**: it writes on a yes, and `gh api graphql` can mutate. | Confirmed, repo rule (CLAUDE.md, *Commands declare mutation*). |
| D19 | **Five slices on one card**, below. | Confirmed, developer, 2026-12-04. Fits the five-slice limit; no split needed. |
| D20 | **The skill carries this plugin's routing table and *found twice* rule as defaults**; a repo's own `CLAUDE.md` overrides them where it records its own. | Confirmed, developer, 2026-12-03 ("Built-in defaults"). Both exist only in this plugin's `CLAUDE.md`; three other repositories on this machine carry neither. |
| D21 | **Hours are wall-clock**, and the report says they include nights and weekends. No working day is modelled. | Confirmed, developer, 2026-12-03 ("Wall clock, stated"). |
| D22 | **Nothing from the measured repo beyond counts reaches this public repo**: no feature name, host or quoted line, in fixtures, research or commit messages. | Confirmed, developer, 2026-12-04, following issue 77's own stripping and D4. |
| D23 | **The drill stops at the first answer naming a change the developer controls**, not the deepest; that answer supplies D9's specific change. | Confirmed, developer, 2026-12-03 ("First fixable answer"). Research: Card's critique of the most distal link (BMJ Qual Saf, 2017), plus the research's own inference. |
| D24 | **The report runs measure, causes, drill, plan, limits**, after Derby and Larsen's stages. | Confirmed, developer, 2026-12-04; proposed by the research. |
| D25 | **A date window, `--from` and `--to`, clips any span**, and the report states it. Every join rule stays, so no real merge is dropped. | Confirmed, developer, 2026-12-08, over narrowing the join to closing merges and branch names. Slice 01's dogfood found a card's span sweeping in 93 merge requests that only mentioned it. |
| D26 | ~~**A step waited on a schedule when it closed over 2 h after its last event and within 1 h of a scheduled pipeline ending**.~~ **Replaced by D29.** | Confirmed, developer, 2026-12-08; replaced the same day after slice 02's dogfood found it matched nothing on the feature behind issue 77. |
| D27 | **A merge is a fix-up when its branch begins `fix`, `bugfix` or `hotfix`**, beside the title, bug-label and bug-card rules. | Confirmed, developer, 2026-12-08, on the recommendation. The feature behind issue 77 names every fix by its branch: the rule finds 27 fix-ups against issue 77's about 25, and passes every slice merge. It replaced the brief's file-overlap rule, which needed one more read per merge. |
| D28 | **A fix merge whose branch name repeats or extends an earlier fix's joins that fix**, and a fix that took more than one merge is a cause, ranked by the later merges' touch time. It measures issue 77's *every fix took the full bugfix flow*. | Confirmed, developer, 2026-12-08, on the recommendation. |
| D29 | **A roadmap phase left open while a later phase started and finished inside it is a wait**, ranked by the hours from the first later phase's start to the holding phase's close, each hour counted once where phases nest. The report names the scheduled runs in the span and never claims they caused it. | Confirmed, developer, 2026-12-08, on the recommendation, replacing D26. It measures issue 77's *several slices sat current at once, waiting on cron* from the log alone. |

## Wave: DISCUSS / [REF] Open questions

None open. Q1 became D20, Q2 became D21, and the developer could not recall the measured feature, so
this session found it from the measured repo's own record (*The gap, measured*).

## Wave: DISCUSS / [REF] Driving ports

- **`/phil:retrospect <span>`** — prints the measured report, then the plan, then asks before any write.
- **The records it reads** — git, the forge's pull or merge requests, pipelines and card timeline, the
  nWave execution log, and `~/.claude/projects/` transcripts.
- **The surfaces it writes on a yes** — a `CLAUDE.md` note, a skill fold with its fixture, a card at a
  board position, or a comment joining an open card.

## Wave: DISCUSS / [REF] WS strategy

Slice 01 is the walking skeleton: the thinnest real run from a span to a ranked, evidenced report, over
git and the forge, on both forges, writing nothing. Each later slice extends that run: more records,
then suggestions, then the plan, then the writes.

## Wave: DISCUSS / [REF] Scope Assessment: PASS

Five slices, each judged in one short pass, one card. The request's six steps map onto them without a
remainder: step 1 splits across slices 01 and 02, steps 2 and 6 ride slice 01, step 3 is slice 03,
step 4 is slice 04, step 5 is slice 05.

## Wave: DISCUSS / [REF] User stories

All stories trace to `job_id: learn-where-a-features-time-went`.

### US-01 — See where the time went, from git and the forge *(slice 01, walking skeleton)*

**Elevator pitch.** Morgan names a card, a feature or the last N days and gets touch time against wait
time, and the causes ranked by time lost, each with its numbers and the command that reproduces them.

#### Acceptance criteria

- AC1.1 Every cause carries its numbers and a command that reproduces them (D8).
- AC1.2 Causes print in order of time lost (D8).
- AC1.3 The report ends with its limits: what was counted without reading, what its hours include, what
  one data point cannot show (D14).
- AC1.4 The run writes nothing.
- AC1.5 The same span on GitHub and on GitLab yields the same report shape (D15).
- AC1.6 No cause names a person or a session (D13).

### US-02 — Count the waits the forge cannot see *(slice 02)*

**Elevator pitch.** The run adds the nWave execution log, the history of `CLAUDE.md` and pipeline
changes inside the span, planning-document sizes, and transcript waits, so causes like issue 77's
cron waits, mid-delivery rule changes, oversized documents and waits on the developer appear.

#### Acceptance criteria

- AC2.1 Run over the feature behind issue 77, it finds at least that retrospective's six causes.
- AC2.2 A transcript contributes only durations and counts; no quoted word reaches any output (D4).
- AC2.3 With no transcripts on this machine, the report says those waits went uncounted and still runs.

### US-03 — A concrete fix for each cause *(slice 03)*

**Elevator pitch.** Each cause gets a change someone can make tomorrow, naming what changes and where,
with the time it saves estimated from the measurement.

#### Acceptance criteria

- AC3.1 A suggestion that names no specific change fails the run (D9).
- AC3.2 Every estimate cites the measurement it came from.

### US-04 — A plan: ordered, routed, measurable *(slice 04)*

**Elevator pitch.** The fixes become a plan ordered by time saved against effort, sequenced where one
depends on another, each step routed and carrying the measure the next retrospective reads.

#### Acceptance criteria

- AC4.1 Every plan step carries a route and a measure (D10).
- AC4.2 The plan joins a cause already open on the board to that card, never to a new one (D12).
- AC4.3 A step whose fix belongs to another repo names that repo (D5, D6).

### US-05 — Write what I approve, and only that *(slice 05)*

**Elevator pitch.** The run presents the whole plan, asks, and writes each approved note, fold, card or
joining comment — cards at the position the plan gives them, carrying suggestion, estimate and measure.

#### Acceptance criteria

- AC5.1 No note, fold, card or comment is written without a yes (D11).
- AC5.2 A cause matching a defect already recorded once becomes a check (*found twice*, D20).
- AC5.3 A card for another repo lands on that repo's board only where it records one (D5); otherwise
  the plan prints it and nothing is written there (D6).
- AC5.4 Every composed word on the board meets `rules/writing.md`, and a fixture fails without the
  citation (D16).

## Wave: DISCUSS / [REF] Sad paths

Promised by the request: a vague suggestion fails the run (D9); nothing is written without a yes (D11);
a cause already open joins its card (D12); transcript content never reaches the board (D4).

Found by exploration — **Suggestions, not promises**, until the developer accepts them:

- A span that names no commits or no card: say so and stop, writing nothing.
- An unreachable forge or a missing `project` scope: stop before the report, quoting the error.
- A cross-repo target with no board block: D6.

D20 settles a repo with no routing table.

Exploration judgment per value: not run. The request states the sad paths for slices 03 to 05, and
slices 01 and 02 only read; no ordering or race interaction stood open. `quint` is installed if the
developer wants the write ordering of slice 05 explored.

## Wave: DISCUSS / [REF] Out of scope

- A scheduled run (D7).
- Quoting transcript content anywhere (D4).
- Fixing the causes the dogfood finds. The run plans them and, on a yes, files them; this feature works
  none of them.
- Issue 77's own routing. That card routes its six causes by hand; this feature only proves it can find
  them.

## Wave: DISCUSS / [REF] Definition of Done

1. The research precursor is committed, and the skill cites it.
2. `commands/retrospect.md` and `skills/retrospect/SKILL.md` exist, through `nw-discuss` and plugin-dev.
3. The five fixtures the request names pass, plus the `rules/writing.md` citation fixture (D16).
4. A run over the feature behind issue 77 finds its six causes, recorded with the version it ran against.
5. Both forges covered; `check-glab-host.py`, `check-readonly-commands.py`,
   `check-decision-request-reference.py`, `check-rule-reachability.py`, `check-invariants.py` and
   `python3 -m pytest -q` pass.
6. README names the command; the plugin version is bumped per slice.
7. Each commit names which of `nw-discuss`, `plugin-dev`, `phil:eos` and `/phil:harden-instructions` ran.

## Wave: DISCUSS / [REF] Outcome KPIs

- **Who:** a developer whose feature took days longer than its work.
- **Does what:** gets the lost time ranked by cause, each with a fix and a measure.
- **By how much:** at least issue 77's six causes on its feature; every cause with a reproducing
  command; zero writes without a yes.
- **Measured by:** the dogfood run and the fixtures.
- **Baseline:** one retrospective, done by hand; none since.

## Wave: DISCUSS / [REF] Changed assumptions

- **The card assumed every repo carries the routing table and the *found twice* rule.** Only this
  plugin's `CLAUDE.md` does (measured 2026-12-03). D20 gives a run elsewhere the plugin's defaults.

## Wave: DISCUSS / [REF] Built

- **Slice 01, 2026-12-04, 1.46.0; main took 1.45.0 first.** `commands/retrospect.md`, `skills/retrospect/SKILL.md` and
  `skills/retrospect/scripts/retrospect-measure.py`. The script makes every read itself and prints the
  command behind each cause, refusing a cause whose records no command read (AC1.1). Touch time follows
  the rule D14 asked for: commits under 2 h apart form one stretch of work, credited from 30 min before
  its first commit. Both forges normalize to one record form that keeps no person, title or message
  (AC1.5, AC1.6). Fixtures 01 to 03 and 72 tests.
- **Dogfood, against the working tree:** cards 89 and 78 and the last 7 days here on GitHub, and the
  feature behind issue 77 on GitLab. The runs found four defects, each fixed with a test: a 0.0 h cause
  printed with a rank; idle time between stretches of commits went unexplained; a span ended at the card's
  close though linked merges came later, so causes outgrew it; and GitLab list reads stopped at one page,
  and the server refused one at `per_page=100`. On the feature behind issue 77 the forge alone showed the
  failed pipelines, found 3 of about 25 fix-ups, and could not tell where production found the bugs.
  Slice 02's brief records the counts and what to change.
- **Reviews:** `plugin-dev:skill-reviewer` found a days span counting pipeline runs from before the window,
  an uncaught failure printing a traceback, `gh pr view`'s 100-commit cap going unflagged, and a procedure
  that needed the command to find its script and a board read its grant forbids. Each is fixed, the code
  defects with a test. `plugin-dev:plugin-validator` passed the plugin.

- **Slice 02, 2026-12-08, 1.47.0.** The script reads the working tree as well as the forge: transcripts
  under `~/.claude/projects/` for every worktree of the repo, as times and counts only (AC2.2); the nWave
  execution log's steps and blocked steps, never its free text; commits that changed `CLAUDE.md` or a
  pipeline file; and the planning documents' sizes. New causes: waits on a human reply, blocked steps,
  waits on a schedule (D26), failed main-branch pipelines apart from the rest, and, unranked, rule changes
  and documents past 100 KB. A fix-up is also a merge that closes or cites a card with the bug label. A
  date window clips any span (D25). With no transcripts the report says those waits went uncounted
  (AC2.3); `local` prints the working tree's records and is every local cause's evidence. Fixture 04 and
  30 tests.
- **Dogfood, against the working tree, over the feature behind issue 77**, windowed to its DELIVER log
  (counts only, D22). Of issue 77's six causes:
  - *Production found the bugs* — found in part: 19 of 77 main-branch runs failed (25%, 18 min each),
    against issue 77's 30% of 81 at 21 min. Fix-ups stayed at 2 against about 25: the repo has no bug
    label, and its fixes neither close nor cite one.
  - *Every fix took the full bugfix flow* — not found: no record family measures it.
  - *The pipeline and the rules changed under the delivery* — found: 57 commits, 19 to `CLAUDE.md` and
    37 to the pipeline, 28 from work outside the card.
  - *Steps closed only on a schedule* — not found. No step in the log shows an internal gap over 2 h, and
    no step resumed within 1 h of any of 102 scheduled runs (the closest, 81 min). The cron waits sat
    between slices, where a daily run lands in every overnight gap, so the records cannot tell a cron wait
    from a night.
  - *Steps waited on the developer* — uncounted for this window: the machine's transcripts begin a week
    after it ended, because Claude Code deletes old transcripts. Over the card's whole span the run measured
    128 h across 422 waits in 49 transcripts. The run also found a defect, now fixed with a test: a span
    older than the transcripts printed `none found` instead of saying the waits went uncounted.
  - *The planning documents outgrew the context* — found: feature delta 459 KB, roadmap 326 KB.

  **The records disprove the learning hypothesis for two causes, and in part for two more**: the bugfix
  flow and the cron waits leave no record a script can read; fix-ups need a rule that matches how this
  repo names its fixes; and the waits on the developer last only as long as the transcripts do. Even windowed, 69 merge requests
  joined the card against issue 77's 8 slice merges and about 25 fixes: mentions still over-include.

- **Slice 02, the three gaps, 2026-12-08, 1.49.0; main took 1.48.0 first.** D27 to D29, and the D26
  rule removed. Rerun over
  the same window (counts only, D22): 27 fix-ups, where slice 02 found 2; 27 fix merges forming 19 fixes,
  4 of them taking more than one merge and one taking 6; and one phase held open 68.9 h across 2 later
  phases, with 13 scheduled runs in the span. **Five of issue 77's six causes now show.** The sixth,
  waits on the developer, stays uncounted for that window, because its transcripts are deleted; the
  report says so.

## Wave: DISCUSS / [REF] Slice briefs

- `docs/feature/retrospect/slices/slice-01-measure-from-the-forge.md`
- `docs/feature/retrospect/slices/slice-02-count-the-hidden-waits.md`
- `docs/feature/retrospect/slices/slice-03-a-fix-per-cause.md`
- `docs/feature/retrospect/slices/slice-04-plan-the-fixes.md`
- `docs/feature/retrospect/slices/slice-05-write-on-a-yes.md`

## Wave: DISCUSS / [REF] Handoff

Order: the research precursor, then slices 01 to 05, each depending on the one before.
Slice 01 reports wall-clock hours (D21), and slice 04 routes by D20.
