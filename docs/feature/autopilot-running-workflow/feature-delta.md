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

- **[D24] The session names the workflow and its stage.** *(Developer's answer, revised the same day
  by D31.)* A bare run reads the session for the last workflow started and the stage it reached. Where
  it cannot tell, it asks once, before RUN, while the developer is still at the keyboard. Once RUN
  begins, nothing asks (unchanged). The run reads no disk to place the stage.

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

- **[D29] The run records every answer it gives in the developer's place, with its reason.** *(Issue 156's
  done-when; extends D6 to D25's no-card case.)*

The developer answered O3–O6 later on 2026-12-10; D30–D33 record the answers.

- **[D30] A workflow with no skill counts where the run can make it out.** *(Developer's answer to O3:
  "figure out the running workflow if it can, ask if it cant".)* Steps the developer typed into the
  session are the running workflow where the session shows them and the point reached; otherwise the
  run asks, by D24.

- **[D31] The session wins; autopilot answers for the session.** *(Developer's answer to O4:
  "autopilot is just meant to be an autoanswerer for the session".)* Where the session and the disk
  disagree, the run takes the session. In this mode autopilot drives nothing of its own: the session's
  workflow runs as it would, and autopilot answers in the developer's place what that workflow asks.

- **[D32] Jev's confidence is read the way nWave reads it.** *(Developer's answer to O5: "what
  thresholds does nwave use? let's use something similar".)* nWave fixes no number. Its policy, in
  `nw-typesafe-system-one`, sets a threshold per question and consequence, reads the whole
  distribution rather than the chosen label, and calibrates against later outcomes. Autopilot maps its
  bands so:

  | Jev's result | Autopilot's action |
  |---|---|
  | High confidence, low consequence | Take the answer Jev supports |
  | Medium confidence | Decide for itself, recording Jev's distribution beside the answer |
  | Low confidence or `insufficient` | Decide for itself, as where Jev is unavailable (D27) |
  | High confidence, high consequence | Check the answer against the session's own evidence before taking it |

  Where nWave sends a low-confidence result to a human, autopilot decides for itself: it stands in for
  the human, and D27 sends every Jev failure there. A high-consequence question is one of D1's kinds, a
  blocker whatever Jev says.

- **[D33] Autopilot uses nWave's key, from where nWave reads it.** *(Developer's answer to O6.)* The
  key is the `TYPESAFE_API_KEY` environment variable. Autopilot never stores, prints or records it,
  and treats it as a technical prerequisite, never as consent. Where `.nwave/config.json` sets
  `"jev": "unauthorized"`, autopilot sends nothing.

## Wave: DISCUSS / [REF] Decisions taken on recommendation

The developer took the recommendation on D34–D38 on 2026-12-10 ("your recommendations sound good",
then "go for it").

- **[D34] Jev can only make the run more cautious.** *(Was P1.)* A Jev judgment may turn an answer
  into a blocker, never a blocker into an answer: D1's three kinds still stop the run whatever Jev
  says. nWave's own policy agrees: a Jev result never stands for a human decision. The cost accepted:
  Jev now and then stops a run on a question the run could have answered.
- **[D35] A nested workflow carries from the outside.** *(Was P2.)* Where `phil:edd`'s Build delegates
  to nWave, the run carries `phil:edd`, which owns the nWave run inside it.
- **[D36] An approved plan names the card; the running workflow names the steps.** *(Was P3.)* Where
  the session holds both, D14 supplies the card and D24 the workflow.
- **[D37] Autopilot calls Jev through nWave's client where nWave is installed.** *(Was P4.)* nWave
  ships a client, `jev_decide.py`, that validates the request, keeps the key out of its output and
  returns a distinct exit status for each failure; calling it avoids a second client. Without nWave,
  or where the client moved or failed, Jev counts as unavailable and the run decides alone (D27). The
  cost accepted: phil depends on a file nWave owns, and a change there silently drops Jev until noticed.
- **[D38] A plan the developer typed counts as approved where it names one card and directs the
  work.** *(Answers O2, carried from `docs/feature/autopilot-session-plan/feature-delta.md`; it
  extends D14.)* "Do card 92: add `--since`" is the developer's own instruction, as binding as a yes to
  a proposal. "Maybe card 92 next?" directs nothing, so the run asks which card. It fits D31: what the
  developer typed in the session is the session's plan.

## Wave: DISCUSS / [REF] Open questions

None.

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
prints a path other than the one running, and asks nothing about where nWave stands. After: it prints
`RUNNING: nWave — DESIGN done, next DISTILL (from the session)`, then carries DISTILL
and DELIVER, answering their questions and recording each answer on issue 92, and hands off at the end
or at a blocker. Decision enabled: I walk away, or stop it because it misread the workflow or stage.

- AC1.1 — Given a session mid-nWave with a card, when autopilot runs bare, then it names nWave and the
  next wave, quoting what in the session showed them, and carries on from there (D24).
- AC1.2 — Given a session mid-`phil:edd`, when autopilot runs bare, then it names edd and its next
  stage and carries on (D24).
- AC1.3 — Given a session mid-`phil:code` or another skill-driven workflow, the same (D24).
- AC1.3a — Given steps the developer typed into the session, with no skill, then the run carries them
  where the session shows the point reached, and asks otherwise (D30).
- AC1.3b — Given a session whose files on disk disagree with the stage it shows, then the run takes
  the session's stage (D31).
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
- AC1.8a — Given `phil:edd` delegating its Build to nWave, then the run names and carries `phil:edd`
  (D35).
- AC1.8b — Given an approved plan naming one card and a running workflow, then the run takes the
  plan's card and the workflow's steps (D36).
- AC1.8c — Given a plan the developer typed, naming one card and directing the work, then a bare run
  takes that card as an approved plan's (D38); given one that only muses about a card, it asks.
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
  hands off (D34).
- AC3.4 — Given a low-confidence or `insufficient` Jev result, then the run decides for itself and
  records Jev's distribution beside its answer (D32).
- AC3.5 — Given `"jev": "unauthorized"` in `.nwave/config.json`, then the run sends Jev nothing and
  says so (D33).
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
| Jev says the developer is needed → blocker | D34 | promise, AC3.2 |
| A workflow nested in another → carry the outer | D35 | promise, AC1.8a |
| An approved plan and a running workflow both present | D36 | promise, AC1.8b |
| A typed plan that only muses about a card → ask | D38 | promise, AC1.8c |
| nWave's client missing or failing → decide alone | D37 | promise, AC3.3 |
| A workflow with no skill → carry it, or ask | D30 | promise, AC1.3a |
| Session and disk disagree → the session wins | D31 | promise, AC1.3b |
| A low-confidence or `insufficient` Jev result → decide alone | D32 | promise, AC3.4 |
| Jev refused in `.nwave/config.json` → send nothing | D33 | promise, AC3.5 |
| A compacted session that dropped the workflow | D24 | covered: the ask |
| No card, on the default branch, at a landing → blocker | D26, `land.md`'s existing rule | covered at build, slice 02 |
| No card, a blocker answered → the developer's next message in the session answers it | D25 | covered at build, slice 02 |
| A Jev request malformed (exit 2) or its response invalid (exit 4) → decide that question alone, keep asking Jev | D27 | covered at build, slice 03 |
| A question that cannot be read without code → ask Jev nothing about it | D27 | covered at build, slice 03 |

Exploration: DISCUSS ran no Quint model. Each value is one reading of the session's content, then the run
autopilot already performs; it holds no ordering, timing or shared state worth a bounded model. The
DISCUSS listed the sad paths above by hand.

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
- **Driven ports:** the session's own context; Jev's API (slice 03);
  then autopilot's existing ports.
- **Prerequisites:** nWave's `TYPESAFE_API_KEY` for slice 03 (D33).

## Wave: DISCUSS / [REF] Walking skeleton & slices

| Slice | Observable result | Depends on | Size |
|---|---|---|---|
| 01 — carry the running workflow | A bare run mid-workflow names the workflow and stage, carries it, records on the card, hands off | — | ≤1 day |
| 02 — no card | The same with no card, recorded in the report and snapshot | 01 | ≤½ day |
| 03 — Jev advises | Jev's judgments shape and sit beside each answer; the run decides alone where Jev fails | 01 | ≤1 day |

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
5. Bump the plugin version.

## Wave: DISCUSS / [REF] Decisions summary (for authoring)

- **Confirmed:** D24 the session names workflow and stage, ask once · D25 no card, record in the snapshot · D26 the
  workflow drives, the path authorizes · D27 Jev advises on the question alone, and the run decides alone where Jev fails · D28 handoff ends it ·
  D29 every answer recorded with its reason · D30 a skill-less workflow counts where readable · D31
  the session wins · D32 nWave's confidence bands · D33 nWave's key, nWave's refusal.
- **Taken on recommendation:** D34 Jev only adds caution · D35 carry the outer workflow · D36 plan
  names the card, workflow the steps · D37 nWave's client · D38 a typed plan naming one card counts.
- **Open:** none.
