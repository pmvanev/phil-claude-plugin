<!-- markdownlint-disable MD024 -->
# Feature Delta — performance-rule

Wave: DISCUSS ✓ (2026-12-03) · Density: lean · Card: issue 91
Build path: DISCUSS here, then the rule and the edits are written directly. The deliverable is prose, so
DESIGN, DISTILL, and DELIVER stay out (edd-loop DDD8). Rules are not a plugin component, so no plugin-dev
schema applies to the rule; `plugin-dev:skill-reviewer` reviews the three skill changes.

## The request, as the card states it

> Only two domain rules hold the optimization method, and each states it in its own words. [`rules/lambda-web-app-speed.md`](https://github.com/pmvanev/phil-claude-plugin/blob/main/rules/lambda-web-app-speed.md) gives it seven Principles; [`rules/ci-pipelines.md`](https://github.com/pmvanev/phil-claude-plugin/blob/main/rules/ci-pipelines.md) gives it one paragraph. Someone optimizing a hot loop, a query or a render finds only [`rules/coding.md`](https://github.com/pmvanev/phil-claude-plugin/blob/main/rules/coding.md)'s one-line *Premature optimization* smell, which keeps half of Knuth's warning and drops the other: don't pass up the critical 3%, and find it by measuring.
>
> ## What the rule holds
>
> One domain-neutral rule, `rules/performance.md` or similar, owning the method:
>
> - **Measure first.** Change only what a measurement points at. Gregg names the alternatives: Random Change and Streetlight.
> - **Fix the bottleneck.** Speeding up one part saves at most that part's share (Amdahl). An hour saved off the constraint is a mirage (Goldratt).
> - **Rank by return.** Order fixes by the time each saves against what it costs, and measure again after each, because the bottleneck moves.
> - **Stop at the knee.** Stop at a declared target, when the next fix saves less than run-to-run noise, or when it costs more than the delay it removes (Reinertsen's U-curve).
> - **Premature optimization, whole.** No clever code without a measurement behind it, and no ignoring the hot path the measurement finds.

The card's methodology-note paragraph, done-when, and open questions are on issue 91. This feature started from the
developer's methodology note, *Performance Optimization Methodology*, copied on 2026-12-03 from a private
repository to `docs/research/performance/performance-optimization-methodology.md` (D9).

---

## Wave: DISCUSS / [REF] The gap, measured

Measured 2026-12-03 against `main` at `bd9fb92`:

- **Two rules state the method, in different words.** `lambda-web-app-speed.md` Principles 1, 5, 6 and 7:
  measure and divide the time, fix the largest slice and measure again, rank fixes by time saved, stop at
  the target. `ci-pipelines.md`'s Speed paragraph (line 57) packs Goldratt, the critical path, ranking by
  time saved against cost, and Reinertsen's U-curve into five sentences.
- **A third states the measuring step.** `test-architecture.md`'s *Getting Back Under Budget* step 1,
  "Measure before touching anything", is the same step in a suite's terms.
- **The general case gets one line.** `coding.md:217`, "Premature optimization — Clever code that obscures
  intent", keeps Knuth's warning and drops his other half: the critical 3%, found by measurement.
- **Two neighbours argue nearby claims.** `modern-software-engineering.md`'s *Performance: Concurrency Is
  Complexity* holds Farley's claims about threads and clear code. `architecture.md` §9 holds Beck's
  empirical design: measure, don't speculate, applied to design rather than speed.
- **Nothing applies the method outside the two domains.** `phil:work` lists "a performance pass" in its
  scope and reads refactoring, coding, testing, and architecture, with no method for speed.
- **The note holds four points no rule holds:** user value ranks before measured size; optimize only a
  working system; requirements decide when to stop; parallel speed-ups stall once a shared resource
  saturates.

## Wave: DISCUSS / [REF] Pre-requisites

- **Research precursor, done:** the methodology note, copied to
  `docs/research/performance/performance-optimization-methodology.md` (D9). The other sources the card
  names are already cited in this repo's rules (Gregg, Goldratt, Reinertsen) or are primary texts
  checkable while writing (Knuth 1974, Amdahl 1967, Beck's *Tidy First?*). See D10.
- **Existing artifacts touched:** `rules/performance.md` (new),
  `docs/research/performance/performance-optimization-methodology.md` (new), `rules/lambda-web-app-speed.md`,
  `rules/ci-pipelines.md`, `rules/coding.md`, `rules/modern-software-engineering.md`,
  `rules/test-architecture.md`, `rules/architecture.md`, `skills/work/SKILL.md`,
  `skills/lambda-web-app-speed/SKILL.md` or `commands/lambda-web-app-speed.md`,
  `skills/build-ci/references/speed-pass.md`, their self-tests, `README.md`, `.claude-plugin/plugin.json`,
  `docs/product/jobs.yaml`.

## Wave: DISCUSS / [REF] Persona ID

**`quinn-codebase-steward`, no new persona.** Quinn already owns the three jobs this rule serves: the
performance pass under `phil:work`, a Lambda app's load time, and a pipeline's speed. The rule gives one
method to work Quinn already does.

## Wave: DISCUSS / [REF] JTBD one-liner

**A facet of `deliver-invisible-work-with-discipline`, not a new job.** That job's story already names "a
dependency or performance pass".

> When I take on a performance pass in any domain, I want one method that tells me what to measure, which
> fix to make first and when to stop, so I fix what users wait on and not what I guessed was slow.

`make-a-lambda-web-app-load-fast` and `shape-a-pipeline-to-the-change` keep their own jobs. Their rules
cite this one for the method and keep what their domain adds.

## Wave: DISCUSS / [REF] Decisions

| ID | Status | Decision | Rationale |
|----|--------|----------|-----------|
| D1 | Confirmed | **One domain-neutral rule owns the method**: measure first, fix the bottleneck, rank by return, stop at the knee, premature optimization whole. | The card. |
| D2 | Confirmed | **It also takes the note's four points**: user value ranks before measured size; optimize only a working system; requirements decide when to stop, through a target declared before work starts; parallel gains stall once a shared resource saturates. | The developer, 2026-12-03. |
| D3 | Confirmed | **`phil:work` and the two speed tools apply it**: the Lambda load-time command and `build-ci --speed`. `review-code` does not, and no new command is written. | The developer, 2026-12-03. The rule yields no review finding (D8), so a reviewer would only read it. A new command exceeds the card. |
| D4 | Confirmed | **`phil:work` reads the rule only for a performance pass**, not on every initiative. | The developer, 2026-12-03, approving D4, D8, D10, D11, and D12 together. The developer had accepted an option whose stated cost was "it must read the rule only for a performance pass, or it adds reading to every refactor". |
| D5 | Confirmed | **The domain rules cite it and keep only what their domain adds.** Lambda keeps cold-start counting, version windows, timing concurrent work by the clock, savings arithmetic per kind of fix, and its LCP and TTFB targets. CI keeps job durations, runner waits, and the caching finding. | The card's done-when. |
| D6 | Confirmed | **`test-architecture.md` cites it at its measuring step** and keeps re-allocate, substitute, split, parallelize, and delete as its own, with its point that a slow suite reveals coupling. | The developer, 2026-12-03. |
| D7 | Confirmed | **It and `architecture.md` §9 cite each other.** §9 keeps when to design; the rule says measuring first is the same stance applied to speed, and that a working system is what makes measuring possible. | The developer, 2026-12-03. |
| D8 | Confirmed | **No principle yields a review finding**, as in `lambda-web-app-speed.md`. A file never shows the measurement. | Same reasoning as the Lambda rule and the concurrency section: ask for the measurement, never flag the code. |
| D9 | Confirmed | **The note is copied into this repo and the rule cites the copy** as its house source, beside the public primary sources. The copy keeps the note's text unchanged and links the third-party diminishing-returns figure to its credited source instead of embedding it. | The developer, 2026-12-03: the original is private, and a link to it would 404 for every consumer. The figure came from a LinkedIn post; the developer can add it once the rights are clear. |
| D10 | Confirmed | **No canonical-sources survey beyond the note.** Check each quotation against its primary source while writing, and say where a source is secondhand, as `ci-pipelines.md` does for Goldratt. | Rules that introduced a new canon (`stories.md`, `security.md`) earned a survey; this rule introduces no new canon, and the note is its research. |
| D11 | Confirmed | **"Parallel gains stall" is one line under fixing the bottleneck.** Threads and shared state stay with the concurrency section, and the rule cites it. | Avoids restating Farley. Saturation is Amdahl's limit with the serial part being a shared resource, so it belongs with the bottleneck. |
| D12 | Confirmed | **The file is `rules/performance.md`, with no `paths:` frontmatter.** | The card's suggested name. The rule governs a way of working, so no file glob matches it. |
| D13 | Confirmed | **`coding.md`'s smell points to the rule** and states both halves of Knuth's warning in a line. | The card's done-when. |
| D14 | Confirmed | **It and the concurrency section cite each other**: this rule owns the method; the section keeps Farley's claims that concurrency is complexity and clear code is usually fast. | The card's done-when. |
| D15 | Confirmed | **"Premature optimization, whole" carries a narrow exception**: a performance choice made before measuring is sound only on a known cost, either a requirement stated up front or a documented pitfall such as an N+1 query or a quadratic loop over input known to be large, and only for a decision expensive to reverse. A hunch never qualifies. | The developer, 2026-12-03. The note's *When Early Optimization Makes Sense* draws the line between premature micro-optimization and performance-aware architecture; `lambda-web-app-speed.md` already acts on it in its on-sight fixes and Principles 8–12. |
| D16 | Confirmed | **A performance pass under `phil:work` follows the method past FRAME.** MAP's survey is a measurement and orders waves by return; after each wave, EXECUTE measures again, stops at the target, and otherwise re-ranks and confirms the order, offering to stop at the knee; VERIFY names the stop condition. A stopped wave is `skipped`, and Resume never runs one. | The developer, 2026-12-03, after `plugin-dev:skill-reviewer` found MAP planned every wave from a code review and EXECUTE never measured again, so a pass could run past its target. |

## Wave: DISCUSS / [REF] Open questions

None. The two raised at DISCUSS were answered on 2026-12-03 and are now D15 and D9.

## Wave: DISCUSS / [REF] Sad paths

The rule is prose with no state to explore; per value, the happy path is settled, so bounded exploration
was skipped. Each case below is one the card or the developer's answers state, and each is a promise the
rule makes:

- **No measurement is possible.** The rule says not to optimize on a guess; a change no measurement predicts
  is an experiment: make it, measure it, and keep it or revert it. Lambda's Principle 6 states this; the rule generalizes it.
- **No declared target.** The rule says to declare one before work starts (D2), from what users need.
- **The next fix saves less than run-to-run noise, or costs more than the delay it removes.** Stop.
- **The bottleneck moved after a fix.** Measure again; the next fix goes to whatever now holds the time.
- **Adding parallel workers stopped paying.** A shared resource has saturated; the bottleneck is that
  resource, not the work (D11).
- **The measured hot path is ugly to fix.** Knuth's other half: don't pass up the critical 3%.
- **A performance choice must be made before anything runs.** Make it only on a known cost, for a
  decision expensive to reverse (D15).

## Wave: DISCUSS / [REF] Driving ports

- **`phil:work`, framing a performance pass**: it reads the rule and frames the pass with a declared target
  and a before-reading.
- **The Lambda load-time command and `build-ci --speed`**: each names the rule beside its domain rule.
- **The rule file**: read through `coding.md`, `test-architecture.md`, `architecture.md` and the concurrency
  section by anyone who follows their citations.

## Wave: DISCUSS / [REF] WS strategy

**A, none.** Additive and brownfield: one new rule, six edited rules, three edited skill files. Slice 01
is the thinnest path that applies the rule: `phil:work` reads it for a performance pass.

## Wave: DISCUSS / [REF] Scope Assessment: PASS

Three slices, one context (the rules and the three readers), one new file. No oversized signal fires.

## Wave: DISCUSS / [REF] User stories

All three trace to `job_id: deliver-invisible-work-with-discipline` (performance facet). US-02 also serves
`make-a-lambda-web-app-load-fast` and `shape-a-pipeline-to-the-change`.

### US-01: A performance pass under `phil:work` starts from a target and a measurement *(walking skeleton)*

**Problem.** Quinn starts a performance pass with `phil:work`. It reads the refactoring, coding, testing
and architecture rules and nothing about speed, so the pass can begin on whatever looked slow, with no
target to say when it is done.

**Solution.** `rules/performance.md` holds the method; `phil:work` reads it when the initiative is a
performance pass.

#### Elevator Pitch
Before: a performance pass frames a goal with no method behind it.
After: start a performance pass with `phil:work` → its frame names the path users wait on, a declared
target and a measured before-reading, before any change is planned.
Decision enabled: whether the pass is worth starting, and when it will stop.

#### Acceptance Criteria
- [ ] `rules/performance.md` holds the five principles from the card and the four from the note (D1, D2),
      the exception in D15, each with its source, and a Sources section separating the authors' words
      from the rule's synthesis and citing the copied note.
- [ ] The rule states every sad path above.
- [ ] `phil:work` names the rule for a performance pass only (D4), and defines a performance pass as one
      whose point is to shorten a wait.
- [ ] MAP, EXECUTE and VERIFY follow the method for a performance pass (D16); fixture 11 pins a pass
      that meets its target with waves still planned.
- [ ] A `phil:work` self-test fixture pins that a performance pass's frame carries a target and a
      before-reading. Remove the rule's citation and the fixture's expected text no longer follows from the skill.
- [ ] `python3 -m pytest -q`, `scripts/check-invariants.py` and `scripts/check-rule-reachability.py` pass.

### US-02: The two speed tools apply one method, and their rules keep only their domain

**Problem.** The Lambda rule and the CI rule each restate the method in their own words. A reader
cannot tell which differences are the domain's and which are drift.

**Solution.** Both rules cite `rules/performance.md` for the method and keep what their domain adds (D5);
the Lambda load-time command, and `build-ci --speed` name the rule beside their domain rule.

#### Elevator Pitch
Before: two wordings of one method, in two rules.
After: run the Lambda load-time command or `build-ci --speed` → both read one method, and each domain
rule holds only what its domain adds.
Decision enabled: trusting that a difference between the two domains is real.

#### Acceptance Criteria
- [ ] `lambda-web-app-speed.md` Principles 1, 5, 6 and 7 cite the rule and keep only Lambda's additions.
- [ ] `ci-pipelines.md`'s Speed paragraph cites the rule and keeps only the pipeline's additions.
- [ ] Both skills name the rule; their self-tests stay green.

### US-03: The neighbouring rules point to the method

**Problem.** A reader of `coding.md`, `test-architecture.md`, `architecture.md` or the concurrency section
meets half of the argument and no pointer to the rest.

**Solution.** `coding.md`'s smell points to the rule (D13); `test-architecture.md` cites it at its
measuring step (D6); `architecture.md` §9 and the concurrency section cite it and are cited back (D7, D14).

#### Elevator Pitch
Before: the premature-optimization smell reads as "never optimize".
After: read the smell, the slow-suite steps, empirical design, or the concurrency section → each points
to one method and keeps its own claims.
Decision enabled: when an optimization is justified, and where to look to decide.

#### Acceptance Criteria
- [ ] `coding.md`'s *Premature optimization* entry states both halves of Knuth's warning and cites the rule.
- [ ] `test-architecture.md` step 1 cites the rule; steps 2 to 6 are unchanged.
- [ ] `architecture.md` §9 and the rule cite each other; so do the concurrency section and the rule.

## Wave: DISCUSS / [REF] Out-of-scope

- `review-code` reading the rule, and any review row drawn from it (D3, D8).
- A new optimization command (D3).
- Changes to how the two speed tools measure, rank, or report; only what they read changes.
- Moving Farley's concurrency claims or Beck's design timing into the rule (D7, D14).
- Embedding the third-party diminishing-returns figure (D9).

## Wave: DISCUSS / [REF] Definition of Done

1. The note is copied to `docs/research/performance/`, and `rules/performance.md` exists, holds D1, D2
   and D15, and cites the copy in its Sources.
2. The six neighbouring rules cite it as D5, D6, D7, D13, and D14 place it.
3. `phil:work`, the Lambda load-time command, and `build-ci --speed` name it.
4. The `phil:work` fixtures 10 and 11 pass.
5. README's Rules list names `performance`; the plugin version is bumped.
6. `python3 -m pytest -q`, `scripts/check-invariants.py` and `scripts/check-rule-reachability.py` pass.
7. `/phil:harden-instructions`, `phil:eos`, `plugin-dev:skill-reviewer` and `plugin-dev:plugin-validator`
   ran over the files they cover (`CLAUDE.md`, *Build path*).
8. The commit message names that `nw-discuss` ran and which passes ran.

## Wave: DISCUSS / [REF] Outcome KPIs

- **Who:** a developer optimizing anything.
- **Does what:** finds one statement of the method, and one owner for each domain's additions.
- **By how much:** Amdahl, Goldratt, and Reinertsen are each explained in one rule (from two); every
  performance pass under `phil:work` frames a target and a before-reading.
- **Measured by:** a grep of `rules/` for the three names outside citations; the `phil:work` fixture.
- **Baseline:** two rules explain the method; `phil:work` reads none.

## Wave: DISCUSS / [REF] Slice briefs

- `docs/feature/performance-rule/slices/slice-01-rule-and-phil-work.md`
- `docs/feature/performance-rule/slices/slice-02-speed-tools-cite-the-rule.md`
- `docs/feature/performance-rule/slices/slice-03-neighbours-point-to-it.md`

## Wave: DISCUSS / [REF] Handoff

Order: slice 01 → 02 → 03. Slice 01 carries the most uncertainty: whether one domain-neutral wording
serves both domain rules without losing what each adds. Slice 02 tests that against the two domains. All
three are small enough to land in one pull request.

## Wave: DISCUSS / [REF] Built (2026-12-03, 1.44.0; main took 1.43.0 first)

All three slices are written in one working tree. Passes run: `nw-discuss`; `plugin-dev:skill-development`
read before the skill edits; `phil:eos` and `phil:ai-eos` over the rule, `phil:eos` over the changed rule
passages and these documents; `/phil:harden-instructions` over the three skill passages;
`plugin-dev:plugin-validator` (PASS) and `plugin-dev:skill-reviewer` over the change. The `phil:*` passes
ran from the released 1.41.0 copy.

**What the review changed.** `ai-eos` found one tell in the rule, a closing "evidence, not prediction",
cut. `harden-instructions` moved FRAME's performance-pass paragraph ahead of the preservation-only offer
it withdraws. `plugin-dev:skill-reviewer` found eight problems. The worst: `phil:work` claimed the pass
followed the method, while MAP and EXECUTE never measured (now D16). It also found the preservation-only
exception missing from the spine and the Safety rules, a benchmark of one part still accepted as a
target, no definition of a performance pass, and fixture 10's manifest handing the driver its
classification. Each is fixed. Each new test was watched failing on the input it guards against before
its green run was trusted.

