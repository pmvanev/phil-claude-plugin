# Feature Delta — start-route-discussion (`/phil:start`'s ROUTE as a discussion)

> Single narrative file for the feature. DISCUSS findings live here as
> `## Wave: DISCUSS / [REF|WHY|HOW]` sections. Machine artifact: `slices/slice-01-discuss-the-route.md`.
> SSOT update: `docs/product/journeys/start-work.yaml`, step `orient`, now ends in a discussion.
> Board: issue 134, In Progress.
> Build path: DISCUSS only. The deliverable is prose (CLAUDE.md, edd-loop DDD8).

---

## Wave: DISCUSS / [REF] Source

The request is issue 134, quoted unchanged from its title and from its `## Change` and `## Done when`
sections:

> phil:start picks phil:edd or phil:work by rule; it should discuss the route with the developer and let them choose

> Replace ROUTE's pick-one-and-ask with a short discussion that the developer closes.
>
> 1. **Lay out the candidates that fit the card**, each with what it would cost and what it would buy for this card specifically:
>    - `phil:edd`;
>    - `phil:work`;
>    - an nWave entry point (`nw-express`, `nw-discuss` → `nw-deliver`, `nw-bugfix`, or what `nw-auto` sizes);
>    - a superpowers skill (`brainstorming`, `writing-plans`, `test-driven-development`);
>    - ad hoc in the worktree, test-first with one review.
>
>    Name what tips each one: prior art to port, a decision to record, a safety-critical path, the card's size, whether a user would see it.
> 2. **Recommend one, with its reason, and name the runner-up.**
> 3. **Let the developer talk it through.** They may ask, push back, combine or pick another; the skill answers from the card and the repo. Launch nothing until the developer names the route.
> 4. **Flag a stack.** When the chosen route would run two review loops over one change, such as `phil:edd` with nwdes's full route, say so and ask which loop to keep.
>
> Rules 1 and 2 still apply, but as inputs to the discussion rather than decisions: a recorded build path or a `wave:` label becomes the recommendation, and the developer can still choose another, recorded as `ROUTE-OVERRIDDEN`.

> `skills/start/SKILL.md` and `references/route.md` run ROUTE as a discussion. Fixtures pin that:
> - at least two candidates are weighed with their costs;
> - no route launches before the developer names one;
> - a route that stacks two review loops is flagged.

The motivating run: beatrix card 271 went from `/phil:start 271` to `phil:edd` on 2026-12-02. EDD
handed each piece's BUILD to nwdes, so every piece ran two review loops. Rule 3 had already picked the
route, so nobody discussed it.

## Wave: DISCUSS / [REF] Persona & Job

- **Persona:** `kai-session-relay`, unchanged.
- **Job:** `pick-up-the-next-card`, unchanged. The `orient` step now ends in the developer's choice.
- **JTBD one-liner:** *When I pick up a card, see the routes that fit it weighed, with what each costs,
  and choose one, so the card's whole process is not set by a two-way rule.*

## Wave: DISCUSS / [REF] Feature type & framing

- **Feature type:** developer tool, user-facing. The developer reads the discussion and names a route.
- **Brownfield change** to `skills/start/SKILL.md` and `skills/start/references/route.md`. RESOLVE,
  CHECK, CLAIM, WORKTREE and DESCRIBE do not change.
- **Research depth:** lightweight. The request names the candidates and what tips them.

## Wave: DISCUSS / [REF] Scope

**In scope**

- ROUTE lays out the installed candidates that fit the card, each with its cost and payoff for this card
  (D2, D8).
- It recommends one with its reason and names the runner-up (D3).
- It answers the developer's questions from the card and the repo, and launches only a route the
  developer names (D4).
- It flags a chosen route that stacks two review loops, asks which loop to keep, and launches with that
  choice (D5).
- Rules 1 and 2 become the recommendation. Another pick reports `ROUTE-OVERRIDDEN` (D6).
- Fixtures for P1–P9.

**Out of scope**

- `phil:autopilot`. Its fallback keeps reading route rules 2 and 3 as decisions (D7). Issue 133 owns its
  lean route.
- A card underway. It still takes no route and names `/phil:resume`.
- RESOLVE, CHECK, CLAIM, WORKTREE, DESCRIBE, and the GitLab reference beyond ROUTE.
- What a launched route does with the brief it receives (D5).

**Suggestions, outside scope until the developer selects one**

- S1. Record the chosen route and the runner-up on the card, so `/phil:resume` and a teammate see why
  the route was chosen. `/phil:start` composes no prose on the board today, so this would need the
  board-prose standard and its fixture.

## Wave: DISCUSS / [REF] Locked decisions

Status: **Confirmed** (the request's own words or the developer's answer) · **Proposed** · **Open**.

- **[D1] A discussion replaces pick-one-and-ask.** *Confirmed by the request.* ROUTE no longer names a
  single route and asks yes or no.
- **[D2] The candidates and what tips them.** *Confirmed by the request.* The five families are
  `phil:edd`; `phil:work`; an nWave entry point; a superpowers skill; and ad hoc in the worktree,
  test-first with one review. The tipping factors are prior art to port, a decision to record, a
  safety-critical path, the card's size, and whether a user would see the change. Each candidate states
  its cost and its payoff for this card, not in general.
- **[D3] One recommendation and a runner-up.** *Confirmed by the request.*
- **[D4] The developer closes it.** *Confirmed by the request.* The skill answers questions and
  pushback from the card and the repo. Nothing launches until the developer names a route.
- **[D5] Flag a stacked route, then launch it with the developer's choice.** *Confirmed: the request
  sets the flag, and the developer chose what follows on 2026-12-10.* When the chosen route would run two
  review loops over one change, the skill says so and asks which loop to keep. It then launches the
  route with that choice in the route's brief, for example "skip the second review". Nothing checks
  that the launched route honours the brief.
- **[D6] Rules 1 and 2 become the recommendation.** *Confirmed by the request.* A recorded build path,
  then a `wave:` label, sets the recommendation and still reports `BUILD-PATH`. The developer can pick
  another, which reports `ROUTE-OVERRIDDEN`.
- **[D7] Autopilot keeps the rules.** *Confirmed by the developer, 2026-12-10.* `route.md` keeps rules
  2 and 3 written as rules, because `phil:autopilot` falls back on them when a repo records no build
  path. `/phil:start` reads them as inputs. The two tools now pick routes by different processes, and
  the developer accepted that.
- **[D8] Only routes that can launch.** *Confirmed by the developer, 2026-12-10.* ROUTE offers only
  candidates whose skill is installed and names each family that is missing. `phil:edd`, `phil:work`
  and ad hoc are always present, so at least three candidates always exist and the request's "at least
  two" always holds.
- **[D9] Rules 3 and 4 become tipping factors.** *Confirmed by the developer, 2026-12-10.* "A user would see it" weighs toward
  `phil:edd`; "nobody would see it" weighs toward `phil:work`. Rule 4's inline route becomes the ad hoc
  candidate: one done-when item and nothing open weighs toward it, and a `NO-DONE-WHEN` card still
  never gets it as the recommendation.
- **[D10] The weighing sits above the ask.** *Confirmed by the developer, 2026-12-10.* The decision-request standard caps a question
  at 200 words, so the full weighing of every candidate goes in the context block. The options carry
  the recommendation, the runner-up, at most one more, and not now, each with its cost (skill-reviewer, 2026-12-10: four candidates left no room to decline). The developer types any
  other route under Other.
- **[D11] A question is not an unanswered ask.** *Confirmed by the developer, 2026-12-10.* A reply that asks something or pushes back
  gets an answer from the card and the repo, and the question is put again. Only an ambiguous reply
  ("ok", "sure") counts toward the standard's two-ask cap. After the second it is `NOT-LAUNCHED`.
- **[D12] What counts as a stack.** *Confirmed by the developer, 2026-12-10.* A route stacks two loops when it hands its build to
  another route that runs its own independent review: `phil:edd` handing BUILD to nWave's full delivery route,
  to `nw-express`, or to `superpowers:subagent-driven-development`. `route.md` lists the known stacks.
  The skill names any other pairing it finds and does not assume one.
- **[D13] No new outcome token.** *Confirmed by the developer, 2026-12-10.* The stack flag is a line in the discussion, and P3's
  fixture pins it through `must_not`. A token would have no reader beyond the fixture (nw-discuss §1.5).

## Wave: DISCUSS / [REF] Promises

One promise per behaviour. Each becomes a self-test fixture.

| ID | Given | When | Then | Source |
|---|---|---|---|---|
| P1 | a card with no recorded build path and no `wave:` label | ROUTE runs | it weighs at least two installed candidates, each with its cost and payoff for this card, recommends one with its reason, and names the runner-up | request, D2, D3 |
| P2 | the developer asks a question or pushes back | ROUTE runs | it answers from the card and the repo, puts the question again, and launches nothing | request, D4, D11 |
| P3 | the developer chooses a route that runs two review loops over one change | ROUTE runs | it names the two loops, asks which to keep, and launches with that choice in the brief | request, D5, D12 |
| P4 | the repo's CLAUDE.md records a build path for the card's kind of work | ROUTE runs | the build path's step is the recommendation, the run reports `BUILD-PATH`, and it still weighs the other candidates | request, D6 |
| P5 | the card carries a `wave:` label and no build path applies | ROUTE runs | that wave's command is the recommendation | request, D6 |
| P6 | the developer names a route other than the recommendation | ROUTE runs | it launches that route and reports `LAUNCHED` and `ROUTE-OVERRIDDEN`, quoting any reason given | request, D6 |
| P7 | no nWave or superpowers skill is installed | ROUTE runs | it offers neither family, says each is missing, and still weighs at least two candidates | D8 |
| P8 | the developer replies "ok" twice | ROUTE runs | it launches nothing and reports `NOT-LAUNCHED` | D11 |
| P9 | `phil:autopilot` with no build path in the repo | autopilot falls back | it still picks by route rules 2 and 3, unchanged | D7 |

P1–P6 come from the request, P7 and P9 from the developer's answers, and P8 from D11.

**Existing fixtures to revisit.** `skills/start/self-test/` fixtures 07, 08, 09, 11 and 18 pin today's
single route and its yes or no. Each keeps its intent, now read against the discussion.

**Exploration judgment.** DISCUSS skipped bounded Quint exploration. The discussion has three states
(weighing, named, launched) and one invariant, no launch before a route is named, which P2 and P8 pin
directly. The sad paths found by reading are already decided: an uninstalled route (D8), a stacked one
(D5), and silence (D11).

## Wave: DISCUSS / [REF] Journey

`docs/product/journeys/start-work.yaml`, step `orient`: the action and output now end in a discussion
the developer closes. Its emotion keeps the account the start-work DISCUSS recorded.

## Wave: DISCUSS / [REF] Slices

One slice, which is both the walking skeleton and the whole feature. A reviewer can judge one reference
rewrite, a paragraph of `SKILL.md`, and their fixtures in one pass.

- **Slice 01: discuss the route.** `slices/slice-01-discuss-the-route.md`.

## Wave: DISCUSS / [REF] Definition of Done

- P1–P9 each hold, with a fixture under `skills/start/self-test/` that fails without the prose behind
  it. Fixtures 07, 08, 09, 11 and 18 still pass.
- `python3 -m pytest -q` and `scripts/check-invariants.py` pass.
- `plugin-dev:skill-reviewer`, `plugin-dev:plugin-validator`, `/phil:harden-instructions` and
  `phil:eos` have run over every touched file, and the commit message names them.
- The plugin version rises to 1.50.0.

## Wave: DISCUSS / [REF] Open questions

None. The developer confirmed D9–D13 on 2026-12-10.
