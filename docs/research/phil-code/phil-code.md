# phil:code

Notes toward [#38](https://github.com/pmvanev/phil-claude-plugin/issues/38): the engine that carries a
piece of work from confirmed expectations to delivered code, nested inside `phil:edd`.

"BSSN" means Best Simple System for Now: `rules/best-simple-system-for-now.md`.

## The flow

1. **Goal:** understand the story, the desired end state and why it matters.
2. **Context:** spirit-walk the code and learn the architecture the change touches.
3. **Expectations:** say, at a high level, what I should see when we're done.
4. **Design:** design the change, DevOps included. An architecture reviewer checks it against
   `architecture.md`, BSSN and `modern-software-engineering.md`, catching both over-engineering and duct
   tape. A delivery reviewer checks the DevOps design against `continuous-delivery.md`, `ci-pipelines.md`
   and `iac.md`, through `phil:review-ci`. An adversarial review then checks that the architecture, the
   code design and the delivery design mesh, and that nothing was skipped.
5. **Plan:** cut the work into vertical slices, each an end-to-end piece of value, and order them. A slice
   reviewer checks each slice against `rules/stories.md`, its size, and the dependency graph.
6. **Specs:** distill executable specs for a slice from the expectations: BDD, ATDD and the like. A test
   reviewer checks them against `testing.md` and `test-architecture.md`, and confirms each spec tests the
   right thing and fails before any code exists.
7. **Build:** write the slice's code by double-loop TDD. A code reviewer checks it for practices, security
   and coverage, and the code is refactored under its tests.
8. **Deliver:** ship the slice through continuous delivery where the project has it, or through whatever
   delivery method it uses.
9. **Demonstrate:** show each expectation working on the delivered software. Someone other than the
   builder gathers the evidence, an independent adversary reviews the work, and I accept, reject or
   challenge each expectation.

**Every stage that produces something is reviewed.** The maker and the reviewer iterate until the reviewer
is satisfied, and the stage hands nothing on before then.

### Vertical slices

Specs, Build and Deliver run once per slice, in Plan's order:

- **Slice on value, not on layers.** A slice is one end-to-end workflow: one UI interaction, the API call
  behind it and the database write behind that. "Finish onboarding a new user" is a slice; "finish the
  database" is not.
- **The first slice is a walking skeleton.** Its behaviour is minimal, but it stubs every package,
  connection, port, adapter, spec and test the later slices extend, so its structure gets the most care.
  It also serves as #140's tracer: the slice most likely to prove the plan wrong.
- **Plan again after the first slice.** What the skeleton taught may change the design, the expectations
  or the slices. Expect a light pass; on a major change, return to that stage.
- **Order by dependency.** Plan records hard dependencies, enablers and slices that can run in parallel,
  draws the graph, and gives each slice a "done when" in a story written to `rules/stories.md`.
- **Change the order as you learn.** Parallel slices run in their own worktrees and sync with `main`
  often.

## The split: phil:edd outside, phil:code inside

The twelve `phil:edd` cards in Todo (#132 to #143, with #141 defining the stages) give `phil:edd` the
Goal, Context and Expectations stages, and it already holds Evidence, Review and Adjudicate. Two skills
should not both own those stages, so they nest:

| Stage | Owner |
|---|---|
| Goal | `phil:edd` |
| Context | `phil:edd` |
| Expectations | `phil:edd` |
| Design | `phil:code` |
| Plan | `phil:code` |
| Specs | `phil:code` |
| Build | `phil:code` |
| Deliver | `phil:code` |
| Demonstrate | `phil:edd`: its Evidence, Review and Adjudicate stages |

- **`phil:edd` is the outer loop.** It decides what to build and whether it was built.
- **`phil:code` is the engine.** `phil:edd`'s Build stage hands it the confirmed goal, context and
  expectations, and gets back delivered software. It replaces nWave as this repo's engine, which is what
  #38 asks for.
- **`phil:code` applies this plugin's rules.** nWave applies its own standards; `phil:code` applies
  `coding.md`, `testing.md`, `continuous-delivery.md` and the rest.
- **Its reviews count once.** Per #132, `phil:edd` adopts an engine's own review in place of running its
  own. With `phil:code` as the engine, this repo sets that boundary rather than working around nWave's.

### Shared stage skills

`phil:edd` and `phil:code` share four stages, so each becomes a skill of its own that either can call:

| Skill | Stage | Today, in `phil:edd` | Cards |
|---|---|---|---|
| Goal | Goal | none | #143 |
| Context | Context | none | #136 |
| Create expectations | Expectations | CAPTURE, CLASSIFY, OPT-OUT | #138 |
| Validate expectations | Demonstrate | EVIDENCE, REVIEW, ADJUDICATE | #132, #139 |

- **Each records to a file.** Goal writes `goal.md`, Context its record and feasibility verdict, Create
  expectations the confirmed list, and Validate expectations each verdict with its evidence. A caller reads
  the file instead of running the stage again.
- **Each knows only its stage.** None names `phil:edd`, `phil:code` or the other's trail, so any caller can
  use it. `phil:work` and `phil:start` (#134) could reuse Goal and Context as well.
- **Nested, they run once.** When `phil:edd` calls `phil:code`, it hands over its records, and `phil:code`
  skips the stages they cover.
- **Validate expectations takes an engine's evidence.** Per #132, it adopts an engine's own evidence and
  review where they cover an expectation, and gathers its own only for the rest.

With all four carved out, `phil:edd` and `phil:code` differ only in who builds. `phil:edd` sequences the four
shared skills around any engine (nWave, `phil:work` or `phil:code`); `phil:code` runs Design, Plan, Specs,
Build and Deliver between them.

## phil:code's agents

`phil:code` brings its own agents, each held to this plugin's rules rather than nWave's:

| Agent | Stage | Rules it applies |
|---|---|---|
| Architect: three or four options, ranked | Design | `architecture.md`, BSSN, `modern-software-engineering.md` |
| Architecture reviewer | Design | `architecture.md`, BSSN, `modern-software-engineering.md` |
| Delivery designer | Design, Deliver | `continuous-delivery.md`, `ci-pipelines.md`, `ci-runners.md`, `iac.md`, `terraform.md` |
| Delivery reviewer, through `phil:review-ci` | Design | `continuous-delivery.md`, `ci-pipelines.md`, `iac.md` |
| Design adversary: the pieces mesh, nothing skipped | Design | `phil:adversarial-reviewer` and `phil:adversarial-verifier` |
| Slice planner: slices, order and dependency graph | Plan | `stories.md`, BSSN |
| Slice reviewer | Plan | `stories.md` |
| Spec writer: executable specs from expectations | Specs | `testing.md`, `test-architecture.md`, `test-patterns.md`, `stories.md` |
| Test reviewer: right thing tested, fails first | Specs | `testing.md`, `test-architecture.md` |
| Software crafter: double-loop TDD | Build | `coding.md`, `clean-craftsmanship.md`, `testing.md`, `refactoring.md`, the language rules |
| Code reviewer: practices, security, coverage | Build | `coding.md`, `security.md`, `testing.md` |
| Refactorer | Build | `refactoring.md`, `refactoring-catalog.md` |
| Deliverer: ships through the project's route | Deliver | `continuous-delivery.md`, `ci-pipelines.md` |

## Open questions

- **One skill or two.** With the four shared skills carved out, does `phil:edd` remain a skill of its own,
  or become `phil:code` with its engine stages delegated?
- **Demonstrate after Deliver.** `phil:edd` gathers evidence before merging today. Demonstrating on
  delivered software means evidence comes from staging or production. What happens when a project has no
  deployed environment?
- **Specs before the build.** `phil:code` writes executable specs before it builds; #135 keeps the article's
  order, pinning expectations as tests only after acceptance. With specs already written, Stabilize shrinks
  to checking that every accepted expectation has a spec that reads as it.
- **The tracer slice.** The walking skeleton serves as #140's tracer when `phil:code` is the engine. With
  another engine, `phil:edd` still needs #140's own tracer.
- **Lean route.** #133 asks for a lean route through `phil:edd`, and a small change needs one through
  `phil:code` too. One sizing decision should serve both.

## Raw notes, unedited

### The flow

I think I have a much simpler flow in mind and we should note it down:

goal (understand story and desired end state and why) -> context (spirit walk and understand relevant code and architecture) -> expectations (at a high level. what I should see when we're done) -> design (including devops) -> specs/distill (create executable specs/expectations, bdd, atdd, etc.) -> build (and code review, and refactor with tests, etc.) -> deliver (via cd ideally, or whatever delivery method the project uses)

### The split, and Demonstrate

yes write the split into phil:code

also another wave in phil:code after deliver is demonstrating expectations (which is the evidence, review, adjudicate you mentioned). Yeah I think you're right about nesting them.

then phil:code can have its own software-crafter and other agents to support my ideal skills/workflow based on the coding and testing and cd rules I have in this project

### Modular Goal and Context

it would be great if the context and goal phases/agents/skills I already have planned for edd were modular so that they could be used in phil:code as well

### Modular expectations

it would also be great if some "validate-expectations" type phase/skill was modular enough to use in both phil:code and edd. and if the "create-expectations" phase/skill was modular enough to be used in both

### A Plan stage for vertical slices

phil-code should also mention our vertical slice approach. I think we need a plan stage in phil:code maybe between design and specs/distill that let's us slice up work into vertical slices

### Reviews at every stage

do we have test reviews explicitely written into our spec/distill stage? do we have bssn and other design and architecture best practice reviews written into the desing stage? including our devops design?

do we have code reviews and refactors written inout our build stage?

if not, let's make sure we mention that. let's also clear the old content in phil-code and stick to just what I have talked about today
