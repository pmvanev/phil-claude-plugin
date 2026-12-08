# phil:code

Notes toward [#38](https://github.com/pmvanev/phil-claude-plugin/issues/38): the engine that carries a
piece of work from confirmed expectations to delivered code, nested inside `phil:edd`.

"BSSN" means Best Simple System for Now: `rules/best-simple-system-for-now.md`.

## The flow

1. **Goal:** understand the story, the desired end state and why it matters.
2. **Context:** spirit-walk the code and learn the architecture the change touches.
3. **Expectations:** say, at a high level, what I should see when we're done.
4. **Design:** design the change, DevOps included, from the canonical patterns a researcher finds and any
   spike it runs. An architecture reviewer checks it against
   `architecture.md`, BSSN and `modern-software-engineering.md`, catching both over-engineering and duct
   tape. A delivery reviewer checks the DevOps design against `continuous-delivery.md`, `ci-pipelines.md`
   and `iac.md`, through `phil:review-ci`. An adversarial review then checks that the architecture, the
   code design and the delivery design mesh, and that nothing was skipped.
5. **Plan:** cut the work into vertical slices, each an end-to-end piece of value, and order them. A slice
   reviewer checks each slice against `rules/stories.md`, its size, and the dependency graph.
6. **Specs:** distill executable specs for a slice from the expectations: BDD, ATDD and the like. A test
   reviewer checks them against `testing.md` and `test-architecture.md`, and confirms each spec tests the
   right thing and fails before any code exists.
7. **Build:** write the slice's code by double-loop TDD. A refactorer cleans it under its tests, a code
   reviewer checks practices and coverage, and a security reviewer checks it against `security.md`.
8. **Deliver:** ship the slice through continuous delivery where the project has it, or through whatever
   delivery method it uses.
9. **Demonstrate:** show each expectation working on the delivered software. Someone other than the
   builder gathers the evidence, an independent adversary reviews the work, and I accept, reject or
   challenge each expectation.

**Every stage that produces something is reviewed.** A doc reviewer checks every document a stage writes
against `rules/writing.md`.

### Review loops

Every maker–checker pair runs the same bounded loop. Finster caps his loops the same way (two correction
cycles, then a human), and `phil:edd`'s FINDINGS step loops only on blocking findings.

1. **Review in full once.** The reviewer reads the whole work and labels each finding *blocking* (breaks a
   rule, wrong behaviour, a security hole) or *advisory* (could be better).
2. **Rework the blocking findings only.** Advisory findings go to the slice's backlog, for the refactorer
   or a later slice.
3. **Re-review the rework only.** The same reviewer checks that each blocking finding is resolved, and reads
   only the rework's diff for anything it broke. A fresh full pass finds new nits each round and never
   converges.
4. **Stop after two re-reviews.** Anything still blocking goes to me with the finding, both attempts, and the
   maker's and reviewer's positions. Two failed rounds usually mean a disagreement over the design or a rule,
   which is mine to settle.
5. **Send a disputed finding to a judge.** When the maker disputes a finding, an independent judge rules on
   it, as `phil:adversarial-verifier` does for `phil:edd`, rather than the pair arguing it out.

**The same reviewer re-reviews; a fresh one checks each slice once.** The same reviewer converges, because it
checks its own findings. Independence comes from a fresh reviewer that reads each finished slice once, such
as the security reviewer or the design adversary.

### Inside Build

**Who writes which tests.** The test-crafter writes the executable specs before any code exists, and
runs the review loop with the test-reviewer; its specs fail by design, so it does no red-green-refactor.
The software-crafter writes the unit tests, inside its own double loop:

- **Outer:** enable one spec or a few, so they fail.
- **Inner:** red-green-refactor at unit level until the unit tests pass and the code is clean.
- **Then** run the enabled specs and the unit tests together, and repeat until all pass.

**"Refactored enough" is decided in three layers, never by the crafter alone:**

1. **Each cycle, the crafter checks the code its change lands in.** It writes to every rule that applies,
   loaded once: `coding.md`, the language rule, `testing.md` and `refactoring.md`. Its check each cycle is
   narrower: Beck's four rules of simple design (`coding.md` §10) as the priority order, and
   `refactoring.md`'s smell table as the triggers. The full audit against every rule is the code
   reviewer's. BSSN keeps the crafter from refactoring toward an imagined future. This bar is "clean
   enough to move on", not "finished".
2. **The code reviewer judges it,** through the review loop: blocking findings are reworked, advisory
   ones go to the backlog.
3. **The refactorer finishes it on a computed stop.** It runs `phil:refactor-loop` over the backlog and
   its own proposals, and stops when its proposer, scored against a frozen rubric, has no actionable
   proposal, or at its iteration cap. The suite stays green after every change, and no agent declares
   the loop done.

**Look past the diff.** A small diff can worsen a smell already there: the tenth case added to a switch is
one line, but it makes the switch a smell. So the check asks whether the change adds to an existing smell,
not only whether the diff is clean. `refactoring.md` already says how: "make the change easy, then make the
easy change", refactoring *before* the feature. The crafter refactors first, here Replace Conditional with
Polymorphism, in a structure-only commit, then adds the case in a behaviour commit.

Who does the refactoring depends on its reach:

| Reach | Who | How |
|---|---|---|
| **Local:** inside the files the slice already touches, a few callers | the crafter | refactors first, in a structure-only commit, then adds the behaviour |
| **Wide:** many callers, crosses a module, changes an interface other slices rely on, or collides with a parallel slice | the crafter stops and raises it | a design change: Plan inserts an enabler slice ahead of this one, run by the refactorer through `phil:refactor-loop`, with the architecture reviewer or me deciding |

- **Tests before restructuring.** Every caller of the code being restructured needs tests. Where they are
  missing, the refactorer first writes characterization tests that capture what the code does now.
- **The reviewer looks past the diff too.** A change that worsens an existing smell without addressing it
  is a code-review finding.

So each slice's Build runs: the crafter's TDD loop, the code review, the refactorer, then a fresh reviewer
reads the whole slice once.

**Proving red came first.** "The crafter does red-green-refactor" is a prose instruction, and #38's DES
research says a prose instruction to follow TDD is not enforcement. One cheap mechanism: the crafter
captures each failing run before writing the code that passes it, and the code reviewer refuses a cycle
with no red on record.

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

## Enforcement without DES

`phil:code` has no DES. Today two things enforce anything: CI, which runs the full suite before a merge, and
`phil:refactor-loop`'s own cages (a computed stop, a hook that blocks test-file edits, a revert on a red
suite). The stage order, the double TDD loop, the review loops and their cap are prose, and a prose
instruction is not enforcement (#38).

Each way an agent could cut a corner gets a small mechanism instead, most of them patterns this repo
already runs:

| An agent could… | Mechanism | Precedent here |
|---|---|---|
| **Skip a stage** | Run the stage order as a Workflow script, so the order is code; or keep a state file the conductor advances, with a check that each stage's output exists before the next starts. | `phil:refactor-loop`'s Workflow path |
| **Skip a review, or move on before approval** | Each reviewer writes a verdict file naming the commit it reviewed. A script refuses the next stage or the merge when the verdict is missing, not approved, or names an older commit than the one shipping. | nWave's `des-verify-integrity`, in miniature |
| **Skip red** | The crafter records each failing run in a log. A hook refuses edits to production code with no failing run on record for the cycle, and the code reviewer refuses a cycle with no red. | `phil:refactor-loop`'s hook guards |
| **Weaken or delete a spec** | File ownership by hook: the software-crafter cannot edit spec files, and the test-crafter cannot edit production code. Only the test-crafter changes a spec, and the test-reviewer reviews the change. | `phil:refactor-loop`'s test-file lockbox |
| **Skip or disable a test** | A check that fails on a new skip, xfail or only marker in the diff, or on a fall in the test count; a CI gate on coverage of changed lines. | `scripts/check-invariants.py`-style checks |
| **Rubber-stamp a review** | Reviewers get read-only tools. A fresh reviewer reads each slice once, and the acceptance examiner checks the expectations on delivered software without seeing the source. | `phil:edd`'s evidence producer and adversarial reviewer |
| **Never stop at the review cap** | The cap lives in the state file or the Workflow script, not the prompt. | `phil:refactor-loop`'s iteration cap |

**Build the first five with `phil:code`:** the stage order, verdict files tied to the reviewed commit, the
red log, file ownership and the skipped-test check. Each is a script or a hook, and each ships with a
fixture it is seen to refuse, per this repo's rule for a new check. Demonstrate stays the last backstop:
skipped work shows when an independent agent runs the expectations on delivered software.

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

`phil:edd` owns four stages that other skills need too, so each becomes a skill of its own:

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
- **`phil:code` reads them; it never calls them.** `phil:edd` calls the skills and hands their files to
  `phil:code`, so each stage runs once. See "One entry point" below.
- **Validate expectations takes an engine's evidence.** Per #132, it adopts an engine's own evidence and
  review where they cover an expectation, and gathers its own only for the rest.

`phil:edd` sequences the four shared skills around any engine (nWave, `phil:work` or `phil:code`);
`phil:code` runs Design, Plan, Specs, Build and Deliver between them.

**Classify is the handoff.** `phil:edd`'s Classify decides what `phil:code` writes specs for. Each checkable
expectation becomes an executable spec the test-crafter writes before the build. A qualitative or
not-executable one gets no spec and goes straight to Demonstrate.

### One entry point (decided 2026-12-08)

`phil:edd` is the only entry point for a change a user would see, with `phil:code` as its default engine.
`phil:work` keeps invisible technical work. Run alone, `phil:code` is the engine without the acceptance
loop; it does not call the four shared skills itself, so no second route reaches the same workflow.

## The agents

Three sources shaped this list: Bryan Finster's [dev-team](https://devteam.bryanfinster.com/), nWave, and
Andrea Laforgia's [claude-code-agents](https://github.com/andrealaforgia/claude-code-agents/tree/main). All
three hold one principle: **whoever makes a thing never checks it.** Each maker below has a checker.

How far the sources were read: Finster's agent roster and workflow pages, whose roster gives each agent's
job but not its stage or hand-off, so the stages credited to his agents here are inferred; Laforgia's
README and five of his 25 agent files (problem-analyzer, user-story-writer, atdd-developer, clean-coder
and refactoring-advisor), the rest from the README alone; nWave's agents as installed here.

### Makers

| Agent | Stage | Why |
|---|---|---|
| `goal-clarifier` | Goal | Draws out the end behind a request that names a means. Laforgia's problem-analyzer "produces problem understanding only"; Finster's product manager clarifies requirements. Shared with `phil:edd` (#143). |
| `context-gatherer` | Context | Reads the code, the architecture and the delivery setup, and returns a feasibility verdict. Finster's codebase-recon writes a record "that other agents consume", which is the shared-file pattern above. Shared with `phil:edd` (#136). |
| `expectation-writer` | Expectations | Drafts candidate expectations and their mockups, and checks each for precision and count; the developer confirms every one. nWave's product owner and Laforgia's story writer each own this step. Shared with `phil:edd` (#138). |
| `architect` | Design | Ranks three or four options against `architecture.md` and BSSN. All three sources have one. |
| `ci-cd-crafter` | Design, Deliver | Designs the pipeline, the IaC and the release route, then ships each slice through them. nWave's platform architect spans both design and delivery the same way. |
| `slice-planner` | Plan | Cuts the work into vertical slices, orders them and draws the dependency graph. Laforgia's story writer slices by Elephant Carpaccio; Finster's `/plan` decomposes into vertical slices. Neither makes the architect do it. |
| `test-crafter` | Specs | Writes executable specs from the expectations, in domain language. nWave's acceptance designer and Finster's QA engineer own this, apart from the crafter, so the code never writes its own oracle. |
| `software-crafter` | Build | Builds each slice by double-loop TDD to `coding.md` and `testing.md`. |
| `refactorer` | Build | Refactors under green tests, reusing the `phil:refactor-loop` agents. Laforgia gives REFACTOR to a separate clean-coder; Finster keeps "code-modifying agent personas" apart from the software engineer (ADR 29). |
| `researcher` | Design, any stage | Finds the canonical pattern for the thing being built, and runs a spike when a plan's feasibility is in doubt. nWave has both a researcher and a spike; the architect shouldn't guess. |

### Checkers

| Agent | Checks | Why |
|---|---|---|
| `architecture-reviewer` | `architect` | Catches over-engineering and duct tape against `architecture.md`, BSSN and `modern-software-engineering.md`. Finster's design critic and nWave's architect reviewer. |
| `ci-cd-reviewer` | `ci-cd-crafter` | Checks the delivery design through `phil:review-ci`. nWave's platform reviewer; Laforgia's devops-evaluator. |
| `design-adversary` | the whole design | Checks that architecture, code design and delivery mesh, and that nothing was skipped. Finster's strategic critic. Reuses `phil:adversarial-reviewer` and `phil:adversarial-verifier`. |
| `slice-reviewer` | `slice-planner` | Checks each slice against `stories.md`, its size, and that parallel slices don't collide. Finster's parallelization and acceptance-test critics. |
| `test-reviewer` | `test-crafter` | Checks that each spec tests the right thing and fails first, against `testing.md`. Laforgia's test-design-reviewer scores Farley's eight properties; Finster runs test-review and test-smell-review. |
| `code-reviewer` | `software-crafter`, `refactorer` | Checks practices and coverage against `coding.md`, `testing.md` and the language rules. Every source has one. |
| `security-reviewer` | `software-crafter`, `ci-cd-crafter` | Checks `security.md` across code and pipeline. Finster and Laforgia both keep security apart from the general code review, since it needs its own depth. |
| `acceptance-examiner` | the delivered software | Validates expectations: gathers evidence without seeing the builder's reasoning, and hands the verdicts to me. Finster's source-blind acceptance examiner; nWave's user examiner. Reuses `phil:edd-evidence-producer`. Shared with `phil:edd`. |
| `doc-reviewer` | every document | Checks each document against `writing.md`. Finster's tech writer; nWave's documentarist. |

### Not agents

- **The conductor is the `phil:code` skill, not an agent.** Finster keeps one orchestrator as the only
  thing that spans stages. In Claude Code that is the main session running the skill: it dispatches each
  agent and keeps their transcripts out of its context.
- **UX designer and UX reviewer, only for UI work.** Finster and nWave have both. `phil:ux-review` and
  `rules/ux.md` already cover the review; add the agents when a UI feature needs them.
- **Legacy safety net, inside `refactorer`.** Laforgia's legacy-code-analyzer writes characterization tests
  before touching untested code. Tidy-first needs the same, but as a step the refactorer takes, not a
  separate agent.
- **No troubleshooter yet.** nWave has one. Add it when a failing build or delivery outgrows the crafter's
  own debugging.

## Open questions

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

### The agents

following the examples from https://devteam.bryanfinster.com/ and nwave and https://github.com/andrealaforgia/claude-code-agents/tree/main , what agents are implied by the workflow I'm going for with phil-code?

make a list and explain your rationale briefly for each one in phil-code.md

I will definitely have a software-crafter and test-crafter . I'll have a code-reviewer. I'll have a ci-cd-crafter. I'll have an architect, context-gatherer, goal-clarifier. anything else?

### Is it documented?

is all that documented in phil-code.md?

### One entry point

I'm ok with your suggestion about that.

### Review loops

how does phil code handle iterating between doers and reviewers? is it one review and rework, or do we review the rework and the redo and then review again in a loop?

yes please

### Inside Build

does the phil:sofware-crafter and any test designer do one pass and one code review? or does the crafter implicitely red green refactor in a loop? if so, how does it know it has sufficiently refactored ?

yes please

### Which rules, and past the diff

do we want to check the diff just agains Beck's four rules or agains all coding rules in this repo? also there are cases where just looking at the diff might not be enough. sometimes adding new code makes us tidy up existing code in order to make our additions makes sense. for instance, we might add the 10th switch in switch case and decide at that point that the big switch case is a smell and we should refactor it using a fowler style refactoring of all the code that uses it - perhaps replacing it with polymorphism or something like that ...

yes

### Enforcement without DES

phil:code wont have a des like nwave does. is anything stopping agents from skipping tests or phases or reviews?

yes

### Bring the cards up to date

are all of those cards up to date in their explanations based on what we've discussed here?

update them all please
