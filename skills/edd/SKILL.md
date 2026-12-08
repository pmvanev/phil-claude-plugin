---
name: edd
description: Skill bundle for phil:edd command — Expectation-Driven Development, after Andrea Laforgia's protocol, run in stages. Expectations captures intent, checked for coverage, size and risk; Classify decides each one's evidence and whether to trust the tests for the checkable ones; Build delegates to nwave or phil:work; Evidence gathers executed evidence from someone other than the builder, or the developer's spot-check where no agent can run it; Review sends an independent adversary at the work; Adjudicate puts evidence and findings to the developer to accept, reject, challenge or stop; Stabilize pins every accepted expectation with a test and reviews the code; Repair offers the advisories to this plugin's own skills; Document writes the trail.
---

# EDD — Expectation-Driven Development

Run Andrea Laforgia's Expectation-Driven Development protocol over a developer's intent: write the
**expectations**, hand the build to the fitting engine, gather **executed evidence** that each one
holds, and put that evidence to the developer, who decides. The protocol's source:
<https://a4al6a.substack.com/p/expectation-driven-development-a>.

This is the **expectation-driven sibling to `phil:work`**, the general contractor for invisible work
(preserve behaviour and hit a checkable goal). Each step reads the standard it applies, where it
applies it.

> **The flow, by stage.** Goal → Context (both not built yet) → **Expectations**: CAPTURE →
> **Classify**: CLASSIFY, OPT-OUT → Tracer (opt-in, not built yet) → **Build**: BUILD →
> **Evidence**: EVIDENCE → **Review**: REVIEW → **Adjudicate**: ADJUDICATE → **Stabilize**:
> STABILIZE, FINDINGS → **Repair**: REPAIR → **Document**: DOCUMENT.

---

## The stages

Each stage groups the steps below it, in this order. A stage *not built yet* has no step; the work
that builds it lands there.

| Stage | Steps | Owner | Starts from | Hands on | Source |
|---|---|---|---|---|---|
| **Goal** | not built yet | developer decides, agent asks | the request | the end behind it, and why | plugin |
| **Context** | not built yet | agent gathers, developer answers | the goal | the code it touches; a feasibility verdict back to Goal | plugin |
| **Expectations** | CAPTURE | developer writes, agent checks | the intent | the confirmed list, risk-ordered, every line labelled | article step 1 |
| **Classify** | CLASSIFY, OPT-OUT | developer decides | the confirmed list | the classification table, trusted rows marked | plugin |
| **Tracer** (opt-in) | not built yet | agent builds, developer judges | the riskiest expectations | a revised list | plugin |
| **Build** | BUILD | agent: the engine | the list in risk order, with the table | the built work, `base` and `oracle_result` | article step 2 |
| **Evidence** | EVIDENCE | agent other than the builder; the developer for a spot-check | the built work and the table | executed evidence per expectation | article step 3 |
| **Review** | REVIEW | agents: reviewer and judge | the built work, the intent and the evidence | judged findings, attached to their expectations | article step 4, mitigation |
| **Adjudicate** | ADJUDICATE | developer | the evidence and its findings | a verdict per expectation | article steps 4–5 |
| **Stabilize** | STABILIZE, FINDINGS | agent pins, developer clears blockers | the accepted expectations and `base` | pins, and every blocker fixed or waived | article step 6 |
| **Repair** | REPAIR | agent, under each skill's own gate | the advisory findings | each repair run or skipped | plugin |
| **Document** | DOCUMENT | agent writes, developer approves | every record above | the trail and the evolution summary | article step 7 |

**An engine with its own review replaces stages.** nwave and `phil:work` replace none. With
`phil:code` as the engine (planned), its walking skeleton replaces Tracer; Build expands into its
Design, Plan, Specs, Build and Deliver; Evidence and Review adopt its evidence and its reviews;
Stabilize pins only the accepted expectations it wrote no spec for; and Repair is skipped, since it
refactors and reviews the code. Goal, Context, Expectations, Classify, Adjudicate and Document stand
with any engine.

---

## The two lines to hold

1. **A green suite the builder wrote is not proof.** Every expectation gets executed evidence by
   default, with two exceptions, each the developer's call and each recorded explicitly: they may
   trust the tests for a run's checkable expectations, and they may spot-check by hand an expectation
   no agent can run here, or one the agent has twice failed to run. Leave both calls to the developer.
2. **Someone other than the builder grades the work.** Evidence an agent returns must be **executed**
   (a real run or render captured verbatim, not a description) and produced by an agent that is
   **not** the builder; the **developer** adjudicates. A hand spot-check is the one description
   allowed: the developer's own observation, never an agent's.

---

## Every ask

Every question this skill puts to the developer — CAPTURE's confirmation, OPT-OUT, BUILD's
cannot-meet, EVIDENCE's spot-check, ADJUDICATE, FINDINGS, REPAIR's offer, and DOCUMENT's apply and
fitness asks — follows `${CLAUDE_PLUGIN_ROOT}/skills/shared/decision-request.md`.
Load it before the first ask. On top of that standard:

- **Every ask offers `stop`.** A stop before BUILD starts ends the run and writes nothing; a stop once
  BUILD has started writes the trail as it stands and reports the run not done.
- **Unanswered.** An ambiguous or empty reply is unanswered, and two consecutive unanswered asks end
  the run, reported not done. This overrides the standard's "treat it as a decline", which means
  nothing for most of these asks. OPT-OUT alone treats an ambiguous reply as a no.
- **Caps.** Every "second" cap in this skill — a second red oracle, narrated return, cannot-run, fix
  round, prose fix round, reject or challenge — means the second and every one after it.
- **Free text is the developer's.** Every free-text answer is recorded labelled `you wrote` — a
  reject's reason, a challenge's scenario, a waiver's or a drop's reason, a reworded expectation, a
  spot-check's observation. An answer that needs words — a challenge's scenario, a reject's or a
  waiver's reason — comes through the ask's "Other" field or one follow-up ask; an empty follow-up is
  unanswered.
- **The developer's words stay theirs.** Quote a `you wrote` line word for word in the context block;
  in the counted ask, describe it in plain terms, so a path or identifier in it never trips the ask's
  rules.

---

## Parse the argument

| Pattern | Action |
|---|---|
| `"<intent>"` | Run CAPTURE on the intent, then the flow below. |
| No argument | Ask for an intent. No-argument **resume** of an in-flight loop does not exist. |

Derive a kebab-case `<slug>` from the intent for the trail path `docs/edd/<slug>/`. Create it only when
DOCUMENT writes the trail, once BUILD has started.

---

**Stage: Expectations.**

## CAPTURE — intent → expectations

Restate the intent as a list of discrete **expectations**, each a single statement of something the
developer expects to be true when the work is done. Surface qualitative ones explicitly (tone,
clarity, ergonomics, "helpful", "feels X").

Before showing the list, check it the way the article asks:

- **Coverage.** Name each of these categories that no expectation covers, and suggest one for each
  gap:
  - the **happy path**;
  - **past edge cases** — the bugs this area has had before. Ask the developer, or search the
    history (`git log`, the issue tracker, tests that pin old bugs); never invent a past bug;
  - **non-functional requirements** the intent implies — performance, error handling, security, limits;
  - behaviour that **must not happen** — breaking existing behaviour, losing or leaking data, acting
    unasked. An expectation that existing behaviour stays unchanged covers this category.
- **Size.** One expectation is one behaviour the developer could explain to a colleague in a single
  breath. Propose splitting any that takes more than one breath — its parts will classify and route
  differently — and expanding any too thin to test.
- **Risk.** Order the list by risk, worst first, ranked by what a miss would cost: how many users it
  hits, and how hard it is to undo. Evidence and adjudication follow this order, so the developer's
  attention goes where a miss would cost most.

Label every line with its provenance:

- `you wrote` — the developer's words, kept exactly as written; never edit one to fit a standard;
- `composed` — a restatement, suggestion or split this skill wrote;
- `you edited` — a composed line the developer then changed; their edit stands as written.

When splitting a `you wrote` line, keep the original `you wrote` line in the record beside the
halves: the halves are `composed` and live, the original records what the developer said. Read
`${CLAUDE_PLUGIN_ROOT}/rules/writing.md` before composing, and write every composed line to it —
active voice, no needless words, one behaviour per line.

Ask the developer to confirm the list, with the list itself in the context block so the counted ask
stays under its ceiling. The developer may confirm, edit, accept or decline each suggestion, or stop.
Proceed only once the list is confirmed.

---

**Stage: Classify** — CLASSIFY, then OPT-OUT.

## CLASSIFY — which kind of evidence

Classification decides what each expectation's evidence must show.

- **checkable** — the target engine's native oracle can produce a pass/fail result at reasonable
  cost:
  - **nwave** (user-facing behaviour) → an acceptance test can assert it (deterministic observable
    output: stdout, response, exit code, state).
  - **phil:work** (invisible or developer-facing) → a checkable metric (coupling, complexity, a
    benchmark, a dead-link, frontmatter or citation check).

  Its evidence is the **scenario actually run** — see EVIDENCE.
- **qualitative** — asserting it would encode a **subjective judgment** (helpful, clear, ergonomic,
  aesthetic) that no cheap deterministic assertion captures. Its evidence is the thing run or
  rendered for the developer's taste.
- **not executable in the loop** — nothing in this run can exercise it: a rendered UI no agent can
  watch, a rate-limited or paid third-party API, a production-only condition. Its evidence is the
  developer's own spot-check — see EVIDENCE. An expectation the engine's tests can exercise, even
  with part of it mocked, is checkable.

**The honesty rule.** Default every expectation to **checkable**. Mark one qualitative only when the
developer gives a **concrete reason**: one that names what about this expectation no assertion
captures. Ask "what specifically can't a test assert here?" and leave the reason to the developer.
Mark one not executable in the loop only when the developer confirms the concrete blocker — what
stops anything in this run from exercising it. Both kinds take evidence away from the default, so
neither is this skill's call.

**Test two patterns against a stated reason before accepting it.** Read
`${CLAUDE_PLUGIN_ROOT}/skills/edd/references/classify.md` before accepting a qualitative reason: a
property-based test or an approval test can make a hard-to-assert output checkable.

Produce a **classification table**: each expectation → `checkable` (with the engine, its native
oracle, and `approval test` where one pins it), `qualitative` (with the developer's concrete reason),
or `not executable in the loop` (with the developer-confirmed blocker).

> Split within one expectation: when an expectation has a cheaply assertable core ("fails with a
> non-zero exit and names the path") plus a wrapper someone offers as qualitative ("...and the
> message is helpful"), propose splitting it in two. The core is checkable; the remainder is
> checkable too unless the developer gives a concrete reason under the honesty rule. The halves are
> `composed`; put them to the developer to confirm and slot them into the risk order.

---

## OPT-OUT — trust the tests for the checkable ones?

Ask once, after the developer has seen the classification table, whether to trust the engine's
tests for this run's **checkable** expectations. Skip the ask when no row can be opted out.

Name the cost of each answer: a yes leaves tests the builder wrote as the only proof for those
expectations; a no gives each one its scenario run, shown to the developer. **An ambiguous answer is
a no** — this overrides the standard's second ask, because the safe default needs no answer.

- **No** — every expectation gets evidence.
- **Stop** — end the run before anything is built.
- **Yes** — checkable expectations get no evidence; the engine's oracle alone proves them. The record
  names every expectation trusted to the tests: mark each of their rows in the classification table
  `trusted to the tests`.

Only checkable rows can be opted out: a row not executable in the loop has no tests to trust. A row
whose oracle the table cannot name as a concrete assertion cannot be opted out either: the honesty
rule makes it checkable by default, but no test yet proves it. Two more kinds of row cannot be opted
out, whatever the answer:

- A qualitative expectation cannot be opted out: no test asserts it, so the developer's judgment on
  executed evidence is its only proof.
- An expectation an approval test pins cannot be opted out: the test has no baseline until a human
  approves its first output, and the builder must not approve its own. Its evidence is that first
  output, put to the developer.

---

**Stage: Build.**

## BUILD — delegate to one engine, inherit its oracle

Record the commit the build starts from as `base`: STABILIZE reviews every file changed since it.
Delegate the build to the fitting engine and let its native oracle prove the checkable expectations:

- **user-facing behaviour** → nwave (its acceptance-test run is the oracle);
- **invisible or developer-facing** → `/phil:work` (its preservation floor and checkable goal are the
  oracle).

Hand the engine the confirmed expectations, in risk order, as its specification — not the intent they
came from — with the classification table, so it writes the approval tests the table names. Then let
it work uninterrupted. If the engine reports it cannot meet an expectation, put
its explanation to the developer, who may reword it, drop it on the record, or stop. This report
comes before the red-oracle rule: the red oracle an unmet expectation produces goes to the developer
with the engine's explanation, not back to the engine. A reworded expectation is the developer's —
`you wrote`, or `you edited` if it started from a suggestion — goes back through CLASSIFY, gets
evidence whatever OPT-OUT said, since the opt-out never saw it, and the engine continues against the
new wording. A dropped one is recorded as dropped by the developer, with their reason. It never
counts as met, and it does not block done: the developer decided it, and the report names it.

Run one engine per run. When the expectations need both, say so and, with the developer's agreement,
split the intent into two runs, one per engine; this skill does not sequence engines.

Run no preservation or acceptance check of your own — that is the engine's job, and its verdict
stands. Capture its run verbatim as `oracle_result` — the output, not the engine's summary of it —
replaced on every rebuild and every pin commit; when the engine returns no oracle run, record that
none exists. A red oracle blocks done: route the failing expectation back to the engine, as a reject
would — and after a second red oracle on the same expectation, put the failure to the developer, who
sends it back again or stops. An approval test still awaiting its first approval is not red: its
first output goes to the developer at EVIDENCE. Record which engine built. The evidence adds what the
oracle cannot: the scenario's real inputs and output in front of the developer.

Any return to the engine that changes files outside the tests is a rebuild — a reject, a red oracle, a
missing build EVIDENCE found, or a FINDINGS fix. A rebuild re-runs REVIEW on the whole target, replaces
`oracle_result`, and re-asks every expectation whose evidence the
change touched: re-gather that evidence, review, and put it to the developer again. An accept on
evidence the rebuild invalidated no longer stands. Once the developer has adjudicated again, the run
re-enters STABILIZE over everything changed since `base`. A waiver stands only while the content it
waived is unchanged.

**Stage: Evidence.**

## EVIDENCE — executed evidence for every expectation not opted out

Every expectation not trusted to the tests gets executed evidence from the non-builder producer, in
the risk order CAPTURE set — or, for one not executable in the loop, the developer's hand spot-check.
Read `${CLAUDE_PLUGIN_ROOT}/skills/edd/references/evidence.md` before gathering any evidence: it holds
the steps in order — reuse, commission, reject narration, a producer that cannot run — and the
dispatch contract.

**Stage: Review.**

## REVIEW — an independent adversary attacks the work

Before any verdict, an independent adversary attacks the built work, and an independent judge
confirms or refutes each of its findings. Read `${CLAUDE_PLUGIN_ROOT}/skills/edd/references/review.md`
before dispatching anything: it holds the curated input, the two dispatches, the routing on the typed
verdict, and where each confirmed finding goes. The reviewer never sees the builder's reasoning, and
each finding gets its own fresh judge. A judge-confirmed `major` blocks done until FINDINGS clears it.
The review advises; the developer decides every verdict.

**Stage: Adjudicate.**

## ADJUDICATE — the human decides

Put each expectation's evidence to the developer via the human-approval port (AskUserQuestion, plus
optional review of the artifact in their editor), in risk order. Skip rows trusted to the tests: the
engine's oracle decided them.

- **The evidence and its attached findings are the context block, verbatim and unsummarised.** They
  are what the developer judges: a paraphrase in the ask breaks the word limit and replaces what the
  developer must read. Open an artifact too long for the context block in the developer's editor
  instead, and say so.
- **Then the article's four challenge questions in the context block**, after the evidence: *Do the
  numbers add up? Were the edge cases actually run? What input would break it? What scenario is
  missing?* They prompt the developer's reading; they are not a separate ask.
- **Four answers, and none is a default.** `accept`, `reject`, `challenge` and `stop` are the answer
  set. Name each answer's cost in its description: accept closes this expectation on this evidence;
  reject costs a rebuild, a re-review and a new round; challenge costs another evidence run and no
  rebuild; stop ends the run not done, with the trail written.

The developer — never this skill, the producer or the reviewer — renders the verdict. A hand
spot-check ends in a verdict too: the developer accepts or rejects on what they observed. The
developer's reject outranks a green oracle: the oracle checks what the test asserts, the developer
what they meant.

- **accept** → the expectation is met; record the verdict.
- **reject** → the expectation is **not** met. **Block done.** Take the developer's reason, route the
  expectation back to the engine to change the thing, and follow BUILD's rebuild rule. Keep a rejected
  expectation open — only the developer may drop one, at BUILD's cannot-meet ask, on the record — and
  report the run not done while any expectation stands rejected. Grade the final state, not the
  effort. The developer may stop instead: the reject stands, recorded.
- **challenge** → the evidence is not enough; the thing itself was never judged, so a challenge is
  not a reject. The developer names the scenario to run, or an expectation to add. Read
  `${CLAUDE_PLUGIN_ROOT}/skills/edd/references/adjudicate.md` before acting on a challenge: it holds
  what each kind commissions, and when REVIEW re-runs.
- **stop** → end the run. Record every standing reject, challenge and unproven expectation as it
  stands, write the trail, and report the run **not done**. A stop over an unproven expectation is
  reported not done, the expectation recorded as unproven.

A reject or challenge re-asks only on new evidence. After a second reject or a second challenge on the
same expectation, say so in the next ask and recommend stop; the developer may go on.

**Stage: Stabilize** — STABILIZE, then FINDINGS.

## STABILIZE — pin every accepted expectation, then review the code

The article's stabilize step: turn what the developer accepted into the regression alarm, and hold the
built code to this plugin's standards rather than the engine's. Read
`${CLAUDE_PLUGIN_ROOT}/rules/testing.md` and `${CLAUDE_PLUGIN_ROOT}/rules/test-patterns.md` first.
Read `${CLAUDE_PLUGIN_ROOT}/skills/edd/references/stabilize.md` before pinning anything: it holds the
pin dispatch and its checks, and how to run each review.

- **Pin.** This skill writes no test itself; the engine that built pins every accepted expectation, and
  every row trusted to the tests, with a test. An accepted qualitative output, or one too large to
  assert, is pinned by an approval test whose approved output is the evidence the developer accepted,
  verbatim. An accepted expectation no test pins blocks done.
- **Review the code.** `phil:review-code` runs over every file changed since `base`, pinning tests
  included. On lines changed since `base`, a Priority 1 finding (not an `Advisory` or `LWS-n` item)
  blocks done, as does a Priority 6 finding on a pinning test.
- **Audit the UI.** When the change touches UI files, `phil:ux-review` runs over them; a `must-fix`
  blocks done.

Pinning tests and running a repair are not rebuilds: neither changes what the code does, and each runs
under the suite.

## FINDINGS — clear each blocking finding

Once every expectation put to the developer is accepted — rows trusted to the tests are never put —
and STABILIZE has run, put each unwaived blocking finding to the developer, with its span, mechanism
and evidence in the context block:

- a judge-confirmed `major` from REVIEW — attached to an expectation, on a row trusted to the tests,
  or bearing on none;
- from `phil:review-code`, a Priority 1 finding on a line changed since `base` — not an `Advisory` or
  `LWS-n` item — or a Priority 6 finding on a pinning test;
- a `must-fix` from `phil:ux-review`;
- an accepted expectation, or a row trusted to the tests, that no test pins.

The developer answers `fix`, `waive` or `stop`. Read
`${CLAUDE_PLUGIN_ROOT}/skills/edd/references/findings.md` before putting a finding: it holds each
answer's cost, the spot-checked expectation's two answers, and how a recurring finding keeps its count.

**Stage: Repair.**

## REPAIR — the advisories, by the skills that own them

Once FINDINGS has cleared every blocker, offer the advisory findings from `phil:review-code` to the
plugin skills that own them, so line numbers stop moving only after every blocker is settled. Read
`${CLAUDE_PLUGIN_ROOT}/skills/edd/references/repair.md` before offering anything: it holds the grouping,
each skill's argument and gate, and the clean-tree rule. Each repair runs only on the developer's `run`,
and the record keeps every repair offered, run or skipped.

**Stage: Document.**

## DOCUMENT — living documentation (every run in which BUILD started)

Write the trail under `docs/edd/<slug>/` for every run in which BUILD started, opt-out runs
included. If that directory already exists, append the date to the slug: never overwrite an earlier
trail; a run stopped over a standing reject writes the trail too, its verdicts included. Compose it and review its
prose before anything is written to disk: `expectations.md`, `evidence/`, `verdicts.md` and
`stabilize.md`, and a durable summary at `docs/evolution/<date>-<slug>.md`, creating `docs/evolution/`
if absent.

Read `${CLAUDE_PLUGIN_ROOT}/skills/edd/references/document.md` before composing: it holds the trail's
layout, the standards to read, how `phil:red-team-prose` runs over the drafts, and what it may touch.

Report a summary naming, per expectation, the verdict and the evidence it rested on — or that it was
trusted to the tests, or dropped by the developer — and the test that now pins it.

A run that stops before BUILD writes **none** of this.

---

## Safety rules

Read `${CLAUDE_PLUGIN_ROOT}/skills/edd/references/safety.md` before the first step: it summarises the
rules every step holds, and each step's own text governs where the two differ.

---

## Self-test (regression gate)

`skills/edd/self-test/` holds golden fixtures pinning these behaviors; its `README.md` tables each
fixture, its situation and the outcome it pins. Whenever this skill, its `references/`, `commands/edd.md`, `agents/edd-evidence-producer.md`,
`agents/adversarial-reviewer.md` or `agents/adversarial-verifier.md` changes, drive the fixtures per
`self-test/README.md` and confirm each produces its `expected.md` decision. Every edit here is
non-monotonic: regression-test each change; never eyeball it.
