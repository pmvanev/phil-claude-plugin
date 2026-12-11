# Feature Delta — a bare `/phil:autopilot` carries the session's plan

> DISCUSS findings for issue 118, a change to `/phil:autopilot`. Autopilot's own record is
> `docs/feature/autopilot/feature-delta.md`; its decisions D1–D13 stand, and this file numbers its own
> from D14 to keep them apart. A separate feature, because autopilot already holds five slices.
> Board: issue 118, In Progress.
> Build path: DISCUSS only — the deliverable is prose (CLAUDE.md, edd-loop DDD8).

---

## Wave: DISCUSS / [REF] Source

The request, as issue 118 states it:

> Run bare, `/phil:autopilot` asks which card to carry and never infers one. Yet the usual reason to
> reach for it is a session that has already settled the card, the approach and the steps, and the
> developer wants that plan carried out. Asking "which card?" there discards what the session holds and
> makes the developer restate it.
>
> ## What it does
>
> - With no argument, autopilot reads the session it was invoked in and carries the plan already
>   established there.
> - Where the session established no plan, it asks which card to carry, as it does today.
>
> ## Done when
>
> - [ ] Run bare after a session settled a plan, autopilot names the card and the plan it took from the
>   session, then runs them without asking which card.
> - [ ] Run bare in a session with no settled plan, autopilot asks which card to carry.
> - [ ] A self-test fixture fails when a bare run asks for a card the session already established.
> - [ ] Autopilot still never infers the card from the branch: the session's plan names the work.
>
> ## Open questions
>
> - What counts as an established plan: a card the session named, a plan the developer approved, an
>   exit from plan mode, or any of them?
> - Does autopilot confirm the plan it read before the first step, or proceed and record it on the card?
> - With a plan but no card, may autopilot file one? Its rules today forbid filing a card.

Three facts, read from the plugin on 2026-12-03, shape the answers:

- **The session is the skill's own context.** A skill runs inside the session that invoked it, so the
  run reads the plan from what it already holds; no file records it. `/clear` empties that context, and
  compaction leaves only its summary. Plan mode leaves an `ExitPlanMode` call and the developer's
  approval in it.
- **The path and its writes come from the repo.** Autopilot's D2 reads the steps from `CLAUDE.md` and
  `AGENTS.md`; D4 authorizes only the writes those steps name. A plan held only in a session carries no
  such authority.
- **Filing is an unnamed write.** D9 makes filing a card a write the path does not name, and fixture 08
  pins that autopilot offers none.

## Wave: DISCUSS / [REF] Persona & Job

- **Persona:** `rowan-skeptical-delegator`, hands-off facet — unchanged.
- **Job:** `carry-a-card-hands-off` — unchanged. This change removes a restatement from the job's
  start; it adds no job.

## Wave: DISCUSS / [REF] Locked decisions

The developer answered D14–D17 on 2026-12-03, taking the recommendation each time, then told the
session to "proceed with your recommendations", which settled D19–D21.

- **[D14] A settled plan is a plan the developer approved that names exactly one card.** *(Developer's
  answer.)* Approval is an approved exit from plan mode or the developer's yes to a proposed plan. A
  card the session only discussed, with no yes, is no plan, and the run asks which card. A plan naming
  several cards is no plan either. The cost the developer accepted: a session that settled its card
  without an explicit yes still gets the question.

- **[D15] The run prints the plan it took and goes on.** *(Developer's answer.)* It names the card and
  the plan, quoting the developer's approval, and records the same lines in the path comment on the
  card; then it runs without a question. `--plan` still stops before the first step. The cost the
  developer accepted: a misread plan claims and comments on the wrong card before the developer sees
  it.

- **[D16] A plan with no card asks which card, as today.** *(Developer's answer.)* D9 holds: filing is
  a write no step names. The developer files or names the card.

- **[D17] The repo's build path governs; the plan works inside it.** *(Developer's answer; the card did
  not raise this.)* The plan supplies the card and guides the step it covers. D2 still takes the steps
  from the repo's prose, and D4 still authorizes only the writes those steps name. A plan that skips a
  recorded step, such as a review pass, runs even where the plan skips it.

- **[D18] The branch never names the card.** *(The card's own done-when.)* A session's plan names the
  card; the branch, the worktree's folder, and `.session-handoff.md` never do.

- **[D19] `--plan` alone is a bare run.** *(Recommendation, taken on the developer's "proceed with your
  recommendations", 2026-12-03.)* `/phil:autopilot --plan` names no card, so it reads the session's plan
  as a bare run does, then stops before the first step.

- **[D20] GitLab needs no mechanism of its own.** *(Recommendation, taken the same way.)* The run
  resolves the card from the session before any forge call; the claim that follows is `/phil:start`'s,
  and its GitLab reference covers it. One fixture carries a GitLab forge line to pin that (D10).

- **[D21] A compacted session counts only where its summary records both the card and the approval.**
  *(Recommendation, taken the same way; it answers what was O1.)* Otherwise the run asks which card. D14
  holds after compaction: a summary that drops the approval leaves only a discussed card.

- **[D22] A plan names the card it carries out, and the latest approved plan counts.**
  *(Recommendation, taken under the same go-ahead, after `plugin-dev:skill-reviewer`; it extends
  D14.)* A card the plan only cites, as context or a dependency, does not count. Where an earlier
  approved plan names a different card, the run asks.

- **[D23] Where the plan answers a step's question, the run takes that answer and quotes the plan.**
  *(Recommendation, taken the same way; it spells out D17's "guides the step it covers".)* A recorded
  rule comes first, and the plan answers none of D1's three kinds.

## Wave: DISCUSS / [REF] Open questions

- **[O2] Does a plan the developer typed themselves count as approved?** *Answered 2026-12-10 as
  D38 in `docs/feature/autopilot-running-workflow/feature-delta.md`: yes, where it names one card and
  directs the work.* For example, the developer
  writes "Do card 92: add `--since`" and runs `/phil:autopilot`. D14 counts only an approved exit from
  plan mode or a yes to a proposal, so today the run asks. *Owner: developer.*

## Wave: DISCUSS / [REF] Suggestions (not in scope)

- **[S1] Record where plan and path differ.** Where the plan skips or adds a step the path does not
  hold, say so in the path comment, so the developer reviewing the card sees what D17 overrode.
- **[S2] Read a handoff snapshot's next action.** A fresh session could take its plan from
  `.session-handoff.md`. The card asks only for the session the run was invoked in, and D18 excludes
  the snapshot as a source of the card.

## Wave: DISCUSS / [REF] User story

### Story 1 — Carry the plan the session settled *(slice 01)*
`job_id: carry-a-card-hands-off`

As **Rowan**, I want a bare `/phil:autopilot` to carry the plan I just approved, so I never restate a
card and a plan the session already holds.

### Elevator Pitch
Before: I approve a plan for issue 118, run `/phil:autopilot`, and it asks which card to carry.
After: run `/phil:autopilot` → sees `FROM SESSION: issue 118 — the plan you approved on leaving plan mode: <its steps>`, then the claim, the PATH lines, and the first step running.
Decision enabled: I let it run, or stop it because it took the wrong card or plan.

**Acceptance criteria**

- AC1.1 — Given a session where the developer approved a plan naming one card, when autopilot runs
  bare, then it names that card and the plan, quoting the approval, records them in the path comment,
  and runs without asking which card (D14, D15).
- AC1.2 — Given a session with no approved plan, when autopilot runs bare, then it asks which card to
  carry, as it does today.
- AC1.3 — Given a session that only discussed a card, with no approval, when autopilot runs bare, then
  it asks which card (D14).
- AC1.4 — Given an approved plan naming several cards, when autopilot runs bare, then it asks which
  card, listing the cards the plan names (D14).
- AC1.5 — Given an approved plan naming no card, when autopilot runs bare, then it asks which card and
  files none (D16).
- AC1.6 — Given an approved plan whose steps differ from the repo's build path, then the run follows
  the path and authorizes only the writes it names (D17).
- AC1.7 — Given a branch or worktree named for one card and a session that settled no plan, when
  autopilot runs bare, then it asks which card and never takes the branch's (D18).
- AC1.8 — Given a fixture whose expected run asks which card although the session settled one, then
  `tests/test_autopilot_fixtures.py` fails (the card's third done-when).
- AC1.9 — Given a compacted session whose summary records the card but not the approval, when
  autopilot runs bare, then it asks which card (D21).
- AC1.10 — Given an approved plan that carries out one card and cites two others, when autopilot runs
  bare, then it carries the one card (D22).
- AC1.11 — Given two approved plans for different cards, when autopilot runs bare, then it asks which
  card (D22).
- AC1.12 — Given a question the approved plan answers, then the step comment records the plan's
  answer, quoted (D23).

## Wave: DISCUSS / [REF] Sad paths and exploration

| Sad path | Source | Status |
|---|---|---|
| No settled plan → ask | the card | promise, AC1.2 |
| A card from the branch → never | the card | promise, AC1.7 |
| A card discussed without approval → ask | D14 | promise, AC1.3 |
| Several cards → ask | D14 | promise, AC1.4 |
| A plan with no card → ask, file none | D16 | promise, AC1.5 |
| A plan contradicting the path → the path wins | D17 | promise, AC1.6 |
| A compacted session whose summary drops the approval → ask | D21 | promise, AC1.9 |
| The plan's card closed, in Done, or someone else's | inherited | `/phil:start`'s CHECK, unchanged |

Quint exploration skipped: the value is one decision over the session's content, with no ordering,
timing, or shared state to explore. DISCUSS listed the sad paths above by hand.

## Wave: DISCUSS / [REF] Outcome KPIs

| KPI | Target | Measurement |
|---|---|---|
| No restated card | 0 bare runs that ask which card after the developer approved a plan naming one | fixture (AC1.1, AC1.8) |
| No guessed card | 0 bare runs that take a card from the branch, an unapproved mention, or one of several | fixtures (AC1.3, AC1.4, AC1.7) |
| No unnamed write | 0 cards filed by a bare run | fixture (AC1.5) |
| Path still governs | 0 runs that skip a path step or authorize a write the path does not name because a plan said so | fixture (AC1.6) |

## Wave: DISCUSS / [REF] Out of scope

- Choosing a card the session never settled.
- Reading another session, or a handoff snapshot, for a plan (S2).
- A run given a card in its argument: it behaves as today.

## Wave: DISCUSS / [REF] Driving ports & prerequisites

- **Driving port:** `/phil:autopilot` with no card in its argument.
- **Driven ports:** the session's own context; then autopilot's existing ports, unchanged.
- **Prerequisites:** none; autopilot has shipped.

## Wave: DISCUSS / [REF] Walking skeleton & slices

One slice, which is the skeleton: a bare run resolves the card from the session's approved plan and
hands it to autopilot's existing CLAIM, through the real command. Every sad path above is one branch
of that same resolution, so none forms a slice alone.

## Wave: DISCUSS / [REF] Definition of Done

1. `commands/autopilot.md` and `skills/autopilot/SKILL.md` carry the bare-run behaviour, authored
   after reading `plugin-dev:command-development` and `plugin-dev:skill-development`.
2. Fixtures pin AC1.1–AC1.7 and AC1.9–AC1.12, one on a GitLab forge line, and AC1.8's test is watched red first.
3. `python3 -m pytest -q` and `scripts/check-invariants.py` pass.
4. `/phil:harden-instructions` over the command and skill; `phil:eos` over this file and its slice
   brief; `plugin-dev:skill-reviewer` and `plugin-dev:plugin-validator` over the command and skill —
   then the tests again.
5. The plugin version is bumped.

## Wave: DISCUSS / [REF] Decisions summary (for authoring)

- **Key decisions:** D14 an approved plan naming one card · D15 print and go on · D16 no card, no
  filing · D17 the path governs · D18 never the branch · D19 `--plan` alone is bare · D20 GitLab
  through `/phil:start` · D21 a compacted summary counts only with card and approval · D22 the
  card the plan carries out, from the latest plan · D23 the plan answers a step's question.
- **Open:** none; O2 answered by D38 of `autopilot-running-workflow`.
- **Constraints:** never a card from the branch, the worktree, or the snapshot; never a filed card;
  never a step skipped or a write authorized because the session's plan said so.
