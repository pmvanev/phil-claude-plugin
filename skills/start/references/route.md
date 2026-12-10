# ROUTE — a discussion the developer closes

Part of the `start` skill; `../SKILL.md` governs this step as much as this file does. Read this file
whole before naming a route.

ROUTE weighs the routes that fit the card, recommends one, names the runner-up, and launches only the
route the developer names. The four rules below pick the recommendation; the developer picks the route.

## The rules

1. **The repo's recorded build path.** Read the root's `CLAUDE.md` and `AGENTS.md`, where present, for a
   rule that names a command or skill to run for a kind of work — this plugin's own reads `Run nw-discuss
   before authoring a new feature, skill or command`. A principle that names no command, such as "test
   first", is no build path. Where the card's work is that kind, the rule decides: quote the rule and
   name its file, and report `BUILD-PATH`. Where the step the rule names has already run — for
   `nw-discuss`, a `feature-delta.md` in the `docs/feature/<feature>/` directory the card links — name
   the rule's next step instead; where it names none, go on to rule 2.
2. **The card's wave.** A `wave: <name>` label routes to that wave's command in the *Work this with*
   table of `${CLAUDE_PLUGIN_ROOT}/skills/nwave-issue-board/SKILL.md`; read the table there, and never
   restate it. Where a row names a wave command and a step command, route to the wave command and name
   the step command in the reason. A label the table has no row for goes on to rule 3, and the report
   says the table does not cover it.
3. **Who would see the change.** A change a user would see — a command, an output, a page, a behaviour
   — routes to `phil:edd`. A change nobody would see — a refactor, a migration, a cleanup, performance or
   a dependency — routes to `phil:work`.
4. **Whether it fits one sitting.** A card whose DONE WHEN holds exactly one item the card states, and
   whose OPEN names nothing, goes inline instead of rule 3's route: the session works it directly, under
   the repo's own rules. A `NO-DONE-WHEN` card never goes inline: nothing says when the work would stop.

Rules 1 and 2 decide wherever they apply, in that order. Otherwise rule 3 picks the route, and rule 4
overrides it for a card that fits one sitting.

`phil:autopilot` reads rules 2 and 3 as decisions when its repo records no build path. This skill reads
all four as inputs: where a rule "decides" or "routes", it sets the recommendation, and the developer
still names the route.

## The candidates

Five families can work a card:

- **`phil:edd`** — expectations, executed evidence, an adversarial review.
- **`phil:work`** — an invisible change carried with behaviour provably preserved.
- **An nWave entry point** — `nw-express`, `nw-discuss` → `nw-deliver`, `nw-bugfix`, or what `nw-auto`
  sizes.
- **A superpowers skill** — `superpowers:brainstorming`, `superpowers:writing-plans`,
  `superpowers:test-driven-development`.
- **Inline** — ad hoc in the worktree, test-first with one review before it lands, under the repo's own
  rules.

**Offer only candidates whose skill is installed**: the session's skill list names it. `phil:edd`,
`phil:work` and inline ship with this plugin, so at least three candidates always remain. Where no nWave
or no superpowers skill is listed, name every missing family in one line, and offer none of its skills.
Where rule 1 or 2 picks a route that is not installed, name the rule and its route in the context block,
say it cannot launch, and take the recommendation from the next rule that picks an installed route.

Weigh each candidate against what tips it, read from the card and the repo: prior art to port, a decision
to record, a safety-critical path, the card's size, and whether a user would see the change. Rule 3's
test is one of these factors; rule 4's test weighs toward inline.

## The discussion

**Weigh at least two candidates** that fit the card, each with its cost and its payoff for this card —
not in general. Name the evidence behind each: "the card ports an existing guard" tips toward inline; "a
user reads the new report" tips toward `phil:edd`. Recommend the one the rules pick, give its reason in a
clause, and name the runner-up with its reason: the candidate the tipping factors favour most among the
rest. Where they favour the runner-up over the recommendation, say so. State a stack (below) as a
candidate's cost here, before the ask: `phil:edd` stacks wherever nWave is installed, because it hands a
user-facing build to nWave.

Put the weighing in the context block above the ask, as
`${CLAUDE_PLUGIN_ROOT}/skills/shared/decision-request.md` directs: its 200-word ceiling holds the
question, not the weighing. The options carry the recommendation, the runner-up, at most one more
candidate, and **not now**, each naming its cost. Name each candidate's skill in the context block, and
describe it in plain words in its option. The developer types any other route under Other.

**Launch nothing until the developer names a route.** Picking an option names it, and so does a route
typed under Other.

- **A question or pushback is no unanswered ask.** Answer it from the card and the repo, then put the
  question again. The developer may ask for a route the weighing left out: answer, and weigh it. A
  combination launches its outer route with the other in the brief, and passes the stack check below.
- **A route typed under Other that is not installed** — say so, and put the question again.
- **An ambiguous reply** — "ok", "sure" — is unanswered. After the second, launch nothing:
  `NOT-LAUNCHED`.
- **Not now** — `NOT-LAUNCHED`, leaving the claim and the worktree as the report states them.
- **Unanswered, too:** Other naming no route is unanswered.

**Flag a stack.** Before launching a named route that would run two review loops over one change, say
so, name both loops, and ask which loop to keep. A route stacks two loops when it hands its build to
another route with its own independent review. The known stacks are `phil:edd` handing its BUILD to
nWave — its full delivery route (`nw-deliver`, or what `nw-auto` sizes) or `nw-express` — or to
`superpowers:subagent-driven-development`, a handoff target rather than a candidate. Name any other
pairing found that way, and never assume one. On the answer, launch the route and put the developer's
choice in the route's brief, for example "skip the second review". Say that nothing checks the launched
route honours the brief. An answer to keep both launches the route with no choice in its brief, saying
both loops run; an ambiguous answer counts toward the same two-ask cap as the route question.

## The launch

- **The recommendation named** — `LAUNCHED`.
- **Another route named** — launch it: `LAUNCHED` with `ROUTE-OVERRIDDEN`. Quote the developer's reason
  where they gave one: an override is the evidence that the card and `CLAUDE.md` did not choose the
  route. A build-path recommendation overridden reports `BUILD-PATH` and `ROUTE-OVERRIDDEN` both.

**Print the outcome tokens, then launch.** A launched route runs on past this skill, so nothing is
reported after it. Invoke a skill or command route through the `Skill` tool, by its name without the
leading slash (`nw-design`). An inline route has no skill: this skill ends, and the session works the
card test-first under the repo's own rules, with one review before it lands, outside this command's grant, so its writes ask permission.

## The route line

The ROUTE line names the recommendation and its reason, then the runner-up and its reason:

```
ROUTE: nw-discuss — CLAUDE.md: "Run `nw-discuss` before authoring a new feature, skill or command." · runner-up: phil:edd — a user would see the command
ROUTE: /nw-design — the card carries `wave: design` · runner-up: phil:work — the card renames one module
ROUTE: phil:edd — a user would see the change: a new flag on /phil:done · runner-up: inline — the flag ports an existing one
ROUTE: phil:work — nobody would see the change: the hook moves to a shared module · runner-up: inline — one file moves
ROUTE: inline — one done-when item, nothing open: fix a broken link in the README · runner-up: phil:edd — a user follows the link
```

Where a family is missing, add one line after it: `NOT INSTALLED: nWave, superpowers — not offered`.
