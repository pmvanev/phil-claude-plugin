# Feature Delta — edd-goal-stage (`/phil:edd` asks what the request is for)

> Single narrative file for the feature. DISCUSS findings live here as
> `## Wave: DISCUSS / [REF|WHY|HOW]` sections. Machine artifact: `slices/slice-01-goal-stage.md`.
> SSOT update: `docs/product/journeys/edd-loop.yaml` (a `goal` step before `capture`).
> Board: [issue 143](https://github.com/pmvanev/phil-claude-plugin/issues/143).
> Build path: DISCUSS only — the deliverable is prose (CLAUDE.md, edd-loop DDD8).

---

## Wave: DISCUSS / [REF] Request, unchanged

> **phil:edd never asks what the request is for; add a Goal stage, and revise the goal when Context
> finds it infeasible**
>
> `/phil:edd` starts from the intent as the developer typed it. CAPTURE restates that intent as
> expectations, but never asks what end the developer is after, why, or what else might reach it. A
> request often names a means rather than the end. When it does, the run builds and proves the means
> well, and nobody checks whether it serves the end, or whether something cheaper would.
>
> Even a well-understood goal may not survive contact with the code. The architecture, a constraint
> or the environment can make it impossible, impractical or unwise as stated, while something close
> to it works. Today that shows up only as the engine's "cannot meet" report after BUILD. By then the
> developer has approved expectations written for a goal the code can't support.
>
> Laforgia's article starts at writing expectations and has no goal step. Its central claim, that
> EDD "forces you to think before coding" with the human as judge, applies here one step earlier.
> This is a plugin addition.
>
> ## What it does
>
> - **Goal stage, before Context.** Ask for the end the developer wants and why, again if the first
>   answer is itself a means. Offer two or three alternatives with their costs, and record the one
>   the developer chose. When the alternatives are wide open, offer `nw-diverge`. A question the
>   developer declines stays unanswered, never guessed.
> - **Context answers the goal.** Context (#136) ends with a feasibility verdict against the
>   confirmed goal: feasible as stated, or not. If not, it names the constraint that blocks it (a
>   file, an ADR, an environment limit) and proposes the nearest goals the code does support.
> - **The developer revises the goal.** The developer may revise the goal, keep it, or stop. A
>   revised goal goes back to the developer to confirm, and Context re-reads only what the change
>   touches. The skill never narrows a goal on its own.
> - **Document every revision.** The trail gains a `goal.md`: the original goal and its why, the
>   alternatives weighed, and each revision with the constraint that forced it and the evidence for
>   that constraint. Later stages that learn the same thing, such as a tracer (#140) or a
>   cannot-meet report at BUILD, add their revisions to the same record.
> - **Share answers with `phil:start`.** When `phil:edd` runs from `phil:start`, which discusses the
>   route (#134), the Goal stage reads what that discussion recorded and asks only what it left open.
>
> ## Done when
>
> - [ ] A self-test fixture shows the Goal stage asking for the end behind a request that names a
>   means, and recording the developer's answer as `you wrote`.
> - [ ] A fixture shows alternatives offered with their costs, and the chosen one recorded.
> - [ ] A fixture shows a declined question left unanswered, with no goal inferred from it.
> - [ ] `python3 -m pytest -q` and `scripts/check-invariants.py` pass, and the plugin version is
>   bumped.
>
> ## Open questions
>
> - How many rounds of "why" before the skill accepts the answer as the end?
> - Should a goal revised after BUILD has started send the run back to Goal, or only to
>   Expectations?

The card's closing notes move the stage-as-a-skill work to issue 151 and the Goal–Context loop's two
fixtures to issue 136.

## Wave: DISCUSS / [REF] Persona & Job

- **Persona:** `avery-expectation-owner`, unchanged.
- **Job:** `prove-qualitative-expectations-with-evidence`, unchanged. The Goal stage serves it one step
  earlier: evidence that proves the wrong end proves nothing Avery wanted.
- **Feature type:** developer tool, user-facing. Brownfield revision of `skills/edd/SKILL.md`, with a
  new `skills/edd/references/goal.md`, new fixtures under `skills/edd/self-test/`, and
  `tests/test_edd_skill.py`.

## Wave: DISCUSS / [WHY] Decisions

The developer answered D1–D4 and D6 on 2026-12-08.

- **[D1] Confirmed — build the Goal stage and its record; leave Context's verdict and the `phil:start`
  handoff to the cards that build those stages.** Context does not exist yet (issue 136), and
  `phil:start` records no route discussion yet (issue 134). Prose for either would describe a caller
  that is not there. Issue 136 already holds the Goal–Context loop's fixtures.
- **[D2] Confirmed — the stage's detail lives in `skills/edd/references/goal.md`; `SKILL.md` carries a
  short GOAL section saying when to read it.** `SKILL.md` stands at 4,745 words against plugin-dev's
  5,000-word cap. Issue 150 restructures the skill into stages later and moves this section with it.
- **[D3] Confirmed — one follow-up "why".** Where the first answer names a means, the skill asks once
  more; the second answer stands as the end. This matches the skill's existing two-ask cap.
- **[D4] Confirmed — a goal revised after BUILD has started sends the run back to Expectations, not
  to Goal.** Today that happens only at BUILD's cannot-meet report. The revision and its reason go to
  the goal record; the skill re-confirms only the expectations the revision touches, and the
  alternatives are not re-weighed.
- **[D5] Follows from the shipped skill — `goal.md` joins the trail, and the trail is written only once
  BUILD has started.** A stop before BUILD writes nothing, as today.
- **[D6] Confirmed — the main session runs the stage; no `goal-clarifier` agent yet.** The skill asks and
  drafts the alternatives itself, as CAPTURE does. `docs/research/phil-code/phil-code.md` lists a
  `goal-clarifier` maker for this stage; it arrives when issue 151 carves the stage into its own skill.
- **[D7] Follows from `docs/research/phil-code/phil-code.md` — `references/goal.md` knows only its
  stage.** The research makes Goal a shared stage skill that "knows only its stage" and records to a
  file a caller reads. The reference names neither `phil:edd`, `phil:code`, nor edd's other trail files,
  so issue 151 can lift it out unedited. `SKILL.md`'s GOAL section does the wiring.
- **[D8] Follows from the shipped skill — `goal.md` gets the prose review.** The research has a doc
  reviewer check every document a stage writes against `rules/writing.md`; DOCUMENT already runs
  `phil:red-team-prose` over every document the run composed, the developer's `you wrote` lines untouched.

## Wave: DISCUSS / [REF] Values and promises

### V1 — The run starts from the end, not the means

**In:** before CAPTURE, the skill asks what end the developer wants and why. Where the answer names a
means, it asks once more (D3). The answer is recorded word for word, labelled `you wrote`.
**Out:** judging whether the end is feasible (issue 136); reading anything recorded by `phil:start`
(issue 134).

- **P1.1** — Given an intent that names a means, the Goal stage asks for the end behind it, and records
  the developer's answer as `you wrote`.
- **P1.2** — Given a first answer that is still a means, the skill asks once more; the second answer
  stands as the end, whatever it says.
- **P1.3** — Given an intent that already states its end, the skill asks for the end once and does not
  follow up.
- **P1.4 (sad, stated)** — A question the developer declines stays unanswered; the skill infers no
  goal from it, and the record says the end went unstated.

### V2 — The developer chooses among alternatives with their costs

**In:** two or three alternatives that would reach the stated end, each with its cost; the developer's
choice recorded. Where the alternatives are wide open, an offer of `nw-diverge`.
**Out:** running `nw-diverge` inside this skill; ranking alternatives by anything but cost to the
developer.

- **P2.1** — The skill offers two or three alternatives, each with what it would cost, and records the
  one the developer chose.
- **P2.2** — When the developer judges the alternatives wide open, the skill offers `nw-diverge` and
  runs it only on a yes.
- **P2.3 (sad, stated)** — The developer may stop at any Goal ask; before BUILD a stop writes nothing.

### V3 — Every goal and its revisions are on the record

**In:** `goal.md` in the trail: the original goal and its why, the alternatives weighed, the chosen one,
and each revision with the constraint that forced it and the evidence for that constraint. BUILD's
cannot-meet report appends a revision when the developer revises the goal there (D4).
**Out:** revisions from Context (issue 136) or a tracer (issue 140) until those stages exist.

- **P3.1** — Every run that built writes `goal.md` with the original goal, its why, the alternatives,
  and the choice.
- **P3.2** — At BUILD's cannot-meet report, a developer who revises the goal sees the revision recorded
  with its constraint and evidence, and re-confirms only the expectations it touches before the
  engine continues.
- **P3.3** — The skill never revises a goal on its own.

### Exploration

Quint is installed, but these values do not need it. Each is a short, ordered interview whose sad
paths the request states or the shipped skill already settles: a declined question, a stop, two
unanswered asks. No ordering, timing or concurrent state remains open to explore.

## Wave: DISCUSS / [REF] Journey

The `goal` step joins `docs/product/journeys/edd-loop.yaml` between `invoke` and `capture`. It runs
from the intent to a confirmed goal; every ask offers stop; a decline leads on to CAPTURE with the end
recorded as unstated. Emotion: not supplied.

## Wave: DISCUSS / [REF] Slices

One slice: `slices/slice-01-goal-stage.md`. It is the walking skeleton and the whole feature: one
`/phil:edd` run that asks for the end, offers the alternatives, and records the goal. Size: ≤1 day.

## Wave: DISCUSS / [REF] Suggestions (not in scope)

- **S1** — When the developer's end is the intent itself, skip the alternatives entirely.
- **S2** — When `nw-diverge` is not installed, say so instead of offering it.

## Wave: DISCUSS / [REF] Open questions

- **O1** (owner: the developer) — Must the alternatives come from this skill, or may the developer
  supply their own and skip the offer?
- **O2** (owner: the developer) — Does a decline at the first ask also skip the alternatives, since no
  end was stated to reach?
