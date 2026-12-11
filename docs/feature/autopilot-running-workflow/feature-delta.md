# Feature Delta — a bare `/phil:autopilot` carries the workflow already running

> DISCUSS findings for issue 156, a change to `/phil:autopilot`. Autopilot's records are
> `docs/feature/autopilot/feature-delta.md` (D1–D13) and `docs/feature/autopilot-session-plan/feature-delta.md`
> (D14–D23); their decisions stand unless this file says otherwise, and it numbers its own from D24.
> Board: issue 156, In Progress.
> Build path: DISCUSS only — the deliverable is prose (CLAUDE.md, edd-loop DDD8).

---

## Wave: DISCUSS / [REF] Source

The request, as the developer gave it on 2026-12-10:

> imagine I have a few sessions that are already on a path with nwave, edd, phil:code, or some other
> arbitrary workflow/build engine. I need to step away so I decide to type phil:autopilot into each one
> and autopilot acts in my place to answer questions and select recommendations as best it can unless
> a blocker or something that absolutely requires my attention comes up. we can even use jev to help
> autopilot decide if it should answer the question or not and what answer it should pick. in the
> event of a blocker or question that needs my attention, autopilot runs phil:handoff

and, earlier in the session:

> I type phil:autopilot during an nwave session and the skill auto detects that nwave is the
> workflow/engine and keeps nwave running on autopilot, and I type it in a different session that's in
> the middle of phil:edd and it automatically detects that edd is driving the session and keeps the edd
> skill going on autopilot

Issue 156 restates both. Four facts, read from the plugin on 2026-12-10, shape the answers:

- **Half the request has shipped.** D1 and D12 already have the run answer a launched route's
  questions with its recommendation, and D8 already ends a blocker with a comment and `/phil:handoff`.
- **Autopilot ignores what is running.** PATH takes the steps from `CLAUDE.md` and `AGENTS.md`, or
  falls back by the card's `wave:` label or route rule 3. A workflow already under way plays no part.
- **Autopilot needs a card.** A bare run takes one from an approved plan (D14) or asks; every record
  it makes (D6) is a comment on that card.
- **Jev is an outside service.** TypeSafe's Jev answers typed questions with calibrated
  probabilities, over the network, with an API key. Its own guidance: Jev supplies judgments, and
  code decides.

## Wave: DISCUSS / [REF] Persona & Job

- **Persona:** `rowan-skeptical-delegator`, hands-off facet — unchanged. Rowan now runs several
  sessions at once and steps away from all of them.
- **Job:** `carry-a-card-hands-off`, widened: carry the *work a session is doing* hands-off, with or
  without a card.

## Wave: DISCUSS / [REF] Locked decisions

The developer answered D24–D27 on 2026-12-10, taking the recommendation each time.

- **[D24] The session names the workflow; the disk places its stage.** *(Developer's answer.)* A bare
  run reads the session for the last workflow skill started and the stage it reached, then reads that
  workflow's own files on disk to confirm the stage. Where it still cannot tell, it asks once, before
  RUN, while the developer is still at the keyboard. Once RUN begins, nothing asks (unchanged).

- **[D25] A session with no card carries on without one.** *(Developer's answer.)* The run claims
  nothing and files nothing (D9, D16 hold). Every answer it gives in the developer's place goes into
  its report and the `/phil:handoff` snapshot instead of a card comment. Where the session does name a
  card, by D14, the run also records on that card, as today.

- **[D26] The running workflow drives the steps; the repo's path authorizes the writes.**
  *(Developer's answer.)* The run keeps the running workflow going, stage by stage, and does not
  switch to the declared path. It may push, open a pull or merge request, or merge only where the
  repo's path names that write (D4); any other outward write is a blocker (D1). This replaces D17 for
  a session with a running workflow; D17 holds where none runs.

- **[D27] Jev advises; written rules decide.** *(Developer's answer.)* The run sends Jev only the
  question and its options, never code, files or the rest of the session. Jev supplies judgments, such
  as "does this question need the developer's own material?" and "which option fits the stated
  goal?"; the skill's written rules map those judgments to answer or blocker. Where Jev is
  unavailable or its inference fails — no key, no network, an error, a timeout — the run decides for
  itself, by recorded rule or its own recommendation as D1 and D12 already have it, and says in its
  report which questions it decided without Jev. *(Fallback: the developer, 2026-12-10.)*

- **[D28] A finished or blocked run ends through `/phil:handoff`.** *(The request; already D8 and
  D13.)* Unchanged, and the only end a bare run with a running workflow has.

- **[D29] Every answer given in the developer's place is recorded with its reason.** *(Issue 156's
  done-when; extends D6 to D25's no-card case.)*

## Wave: DISCUSS / [REF] Proposed decisions (the developer has not answered)

- **[P1] Jev can only make the run more cautious.** A Jev judgment may turn an answer into a blocker,
  never a blocker into an answer: D1's three kinds still stop the run whatever Jev says. *Owner:
  developer.*
- **[P2] A nested workflow carries from the outside.** Where `phil:edd`'s Build delegates to nWave,
  the run carries `phil:edd`, which owns the nWave run inside it. *Owner: developer.*
- **[P3] An approved plan names the card; the running workflow names the steps.** Where the session
  holds both, D14 supplies the card and D24 the workflow. *Owner: developer.*

## Wave: DISCUSS / [REF] Open questions

- **[O3] Does a workflow with no skill count?** A developer's own sequence of steps, typed into the
  session, names no skill for D24 to find. Carry it as the steps the session shows, or ask? *Owner:
  developer.*
- **[O4] Where do the session and the disk disagree, and who wins?** For example, the session shows
  DESIGN finished but no design record is on disk. *Owner: developer.*
- **[O5] Which thresholds turn Jev's probabilities into a blocker?** A judgment that lands between
  thresholds needs an outcome in the rules. *Owner: developer, after a probe against the live API.*
- **[O6] Where does the run find Jev's key?** An environment variable the developer sets, or the
  TypeSafe client's own configuration. *Owner: developer.*
- **[O2] (carried)** Does a plan the developer typed count as approved?

## Wave: DISCUSS / [REF] Suggestions (not in scope)

- **[S3] One command for several sessions.** Start autopilot in every open session at once. The request
  types it into each.
- **[S4] Learn from overrides.** Feed the answers the developer later overturns back into the rules.

## Wave: DISCUSS / [REF] User stories

### Story 1 — Carry the workflow the session is running *(slice 01)*
`job_id: carry-a-card-hands-off`

As **Rowan**, I want `/phil:autopilot`, typed mid-workflow, to keep that workflow going, so I can step
away without restating what the session is doing.

**Elevator pitch.** Before: mid-nWave on issue 92, I type `/phil:autopilot`; it reads `CLAUDE.md`,
prints a path that is not the one running, and asks nothing about where nWave stands. After: it prints
`RUNNING: nWave — DESIGN done, next DISTILL (session; docs/feature/<f>/ confirms)`, then carries DISTILL
and DELIVER, answering their questions and recording each answer on issue 92, and hands off at the end
or at a blocker. Decision enabled: I walk away, or stop it because it misread the workflow or stage.

- AC1.1 — Given a session mid-nWave with a card, when autopilot runs bare, then it names nWave and the
  next wave, quoting what in the session and on disk showed them, and carries on from there (D24).
- AC1.2 — Given a session mid-`phil:edd`, when autopilot runs bare, then it names edd and its next
  stage and carries on (D24).
- AC1.3 — Given a session mid-`phil:code` or another skill-driven workflow, the same (D24).
- AC1.4 — Given a session whose workflow or stage it cannot place, when autopilot runs bare, then it
  asks once before RUN, naming what it could and could not tell (D24).
- AC1.5 — Given a running workflow and a repo path that differ, then the run keeps the workflow's
  steps (D26).
- AC1.6 — Given a step that needs a push, a request or a merge the repo's path does not name, then the
  run stops on a blocker and hands off (D26, D1).
- AC1.7 — Given a question the workflow asks, then the run answers it by rule or recommendation and
  records the question, the answer and its reason (D29); given one of D1's kinds, it describes the
  blocker and runs `/phil:handoff` (D28).
- AC1.8 — Given a GitLab forge line, the same as AC1.1 (D10).
- AC1.9 — Given a session with no workflow running, then a bare run behaves as today: an approved
  plan or the which-card ask (D14).

### Story 2 — Carry it with no card *(slice 02)*

As **Rowan**, I want autopilot to carry a session that never claimed a card, so I need not file one
before stepping away.

- AC2.1 — Given a session mid-workflow with no card, when autopilot runs bare, then it carries on,
  claims nothing and files nothing (D25).
- AC2.2 — Then every answer it gave, with its reason, appears in its report and in the handoff
  snapshot (D25, D29).
- AC2.3 — Given a session with no card whose step would land work, then the request names no card and
  the run lands only what the repo's path names (D26).

### Story 3 — Ask Jev before answering *(slice 03)*

As **Rowan**, I want autopilot to consult Jev on whether a question needs me and which option fits, so
its answers in my place are better judged than its own recommendation alone.

- AC3.1 — Given a question and a reachable Jev, then the run sends only the question and its options,
  and records Jev's judgments beside its answer (D27).
- AC3.2 — Given a question Jev judges to need the developer, then the run treats it as a blocker and
  hands off (P1, once answered).
- AC3.3 — Given no key, no network, or a Jev request that errors or times out, then the run decides
  that question for itself and its report names it as decided without Jev (D27).

## Wave: DISCUSS / [REF] Sad paths and exploration

| Sad path | Source | Status |
|---|---|---|
| Workflow or stage unclear → ask once before RUN | D24 | promise, AC1.4 |
| An outward write the repo's path does not name → blocker, handoff | D26 | promise, AC1.6 |
| A question of D1's kinds → blocker, handoff | the request, D28 | promise, AC1.7 |
| No workflow running → today's bare run | D14 | promise, AC1.9 |
| No card → carry on, record in the snapshot | D25 | promise, AC2.1–2.2 |
| Jev unavailable or its inference fails → the run decides for itself, said so | D27 | promise, AC3.3 |
| Jev says the developer is needed | P1 | proposed, AC3.2 |
| A workflow nested in another | P2 | proposed |
| An approved plan and a running workflow both present | P3 | proposed |
| A workflow with no skill | O3 | open |
| Session and disk disagree on the stage | O4 | open |
| A compacted session that dropped the workflow | D24 | covered: the disk, then the ask |

Exploration: Quint was not run. Each value is one reading of the session's content, then the run
autopilot already performs; it holds no ordering, timing or shared state worth a bounded model. The
sad paths above were listed by hand, and the explored ones stay proposed or open.

## Wave: DISCUSS / [REF] Outcome KPIs

| KPI | Target | Measurement |
|---|---|---|
| No restated workflow | 0 bare runs mid-workflow that ask which card or print a path other than the running workflow | fixtures (AC1.1–1.3, AC1.5) |
| No silent stop | 0 runs that end without a report and a handoff | fixtures (AC1.7) |
| No unnamed write | 0 outward writes the repo's path does not name | fixture (AC1.6, AC2.3) |
| Nothing leaves but the question | 0 Jev requests carrying more than a question and its options | fixture (AC3.1) |

## Wave: DISCUSS / [REF] Out of scope

- Starting autopilot in several sessions at once (S3).
- Calling the work done: D13 holds.
- A run given a card in its argument: it behaves as today.

## Wave: DISCUSS / [REF] Driving ports & prerequisites

- **Driving port:** `/phil:autopilot` with no card, typed into a session mid-workflow.
- **Driven ports:** the session's own context; each workflow's files on disk; Jev's API (slice 03);
  then autopilot's existing ports.
- **Prerequisites:** a TypeSafe key for slice 03 (O6).

## Wave: DISCUSS / [REF] Walking skeleton & slices

| Slice | Observable result | Depends on | Size |
|---|---|---|---|
| 01 — carry the running workflow | A bare run mid-workflow names the workflow and stage, carries it, records on the card, hands off | — | ≤1 day |
| 02 — no card | The same with no card, recorded in the report and snapshot | 01 | ≤½ day |
| 03 — Jev advises | Jev's judgments shape and sit beside each answer; the run decides alone where Jev fails | 01, P1, O5, O6 | ≤1 day |

Slice 01 is the skeleton: it runs through the real command, in a real session, and every later slice
extends its answer loop. Each slice ships GitHub and GitLab together (D10).

## Wave: DISCUSS / [REF] Definition of Done

1. `commands/autopilot.md` and `skills/autopilot/SKILL.md` carry the behaviour, authored after reading
   `plugin-dev:command-development` and `plugin-dev:skill-development`.
2. Fixtures pin each slice's acceptance criteria, one on a GitLab forge line.
3. `python3 -m pytest -q` and `scripts/check-invariants.py` pass.
4. `/phil:harden-instructions` over the command and skill; `phil:eos` over this file and its slice
   briefs; `plugin-dev:skill-reviewer` and `plugin-dev:plugin-validator` over the command and skill —
   then the tests again.
5. The plugin version is bumped.

## Wave: DISCUSS / [REF] Decisions summary (for authoring)

- **Confirmed:** D24 session then disk, ask once · D25 no card, record in the snapshot · D26 the
  workflow drives, the path authorizes · D27 Jev advises on the question alone, and the run decides alone where Jev fails · D28 handoff ends it ·
  D29 every answer recorded with its reason.
- **Proposed:** P1 Jev only adds caution · P2 carry the outer workflow · P3 plan names the card,
  workflow the steps.
- **Open:** O2, O3, O4, O5, O6.
