# SESSION WORKFLOW — carry the workflow the session is running

Part of the `autopilot` skill; `../SKILL.md` governs this file as much as this file does. Read it whole
on every bare run, before the session's plan.

A developer types `/phil:autopilot` into a session already partway down a workflow, to step away. The
run then answers for the session: the workflow runs as it would, and the run takes the developer's
place at its questions. It adds no step of its own.

## Find the running workflow

Find the workflow and its stage in the session's own context alone — after compaction, in its
summary — never on disk, in the branch, the worktree's folder or `.session-handoff.md`. Where a read
the run makes anyway — CLAIM's, or PATH's `CLAUDE.md` — shows a different stage, take the session's
and say so. The workflow's own file supplies only the stage list PATH quotes.

- **A workflow** is a skill or command the session launched that works in stages — nWave's waves,
  `phil:edd`'s stages, `phil:work`, `phil:code` once it ships, or any other — or a sequence of steps the developer
  typed into the session. Typed steps count where the session shows each step and the point reached.
- **A workflow nested in another** — such as `phil:edd`'s Build delegating to nWave — carries from
  the outside: name the outermost workflow still running, which owns the one inside it.
- **The stage** is the last one the session shows finished, and the next one after it.
- **No workflow running** — a session that launched none, or whose workflow ended: skip this file. The
  bare run reads the session's plan as `../SKILL.md`'s *Inputs* say.

**Ask once, rather than guess, where the session does not show the workflow or its stage.** Put the
ask before CLAIM, while the developer is still at the keyboard, as `../SKILL.md`'s *Asking* says: name
what the session showed and what it did not, offer the readings it supports, and recommend one. No
answer is `CANNOT-RUN`.

Print, before the CARD line:

```
RUNNING: nWave — DESIGN done, next DISTILL — from the session: "<the line that shows it>"
```

## The card

The session's plan names the card, as `../SKILL.md`'s *Inputs* read a settled plan; the running
workflow names the steps. Where a workflow runs but no plan settled a card, ask which card, as
*Inputs* say. Then CLAIM as `../SKILL.md` says.

## PATH — the workflow's stages

The running workflow replaces PATH's reading of the steps. Report `SESSION-WORKFLOW`, never
`DECLARED-PATH` or `FALLBACK-PATH`.

- **The steps** are the workflow's stages, in its own order, each beside the line that names it: the
  skill's own stage list, quoted from its `SKILL.md` with the file and heading, or the developer's
  typed step, quoted from the session. Mark `done` every stage the session shows finished.
- **Add no step the workflow does not hold.** A step the repo's path records and the workflow skips,
  such as a review pass, stays out.
- **The writes** still come from the repo. Read `CLAUDE.md` and `AGENTS.md` as PATH says, but only for
  the writes that leave the machine: list each one the repo's path names — a push, a pull or merge
  request, a merge once its pipeline passes — beside its quoted line. Where the repo's path names
  none, print `AUTHORIZED: none — the repo's path names no write`.
- **Done stays the developer's.** A stage that closes the card or calls it done prints `(yours)`.

Print the reading as PATH prints any path, under this heading:

```
PATH (the session's workflow — nWave, from the session):
  1. nw-discuss (done) — ~/.claude/skills/nw-discuss/SKILL.md: "<its first line>"
  2. nw-design (done) — …
  3. nw-distill — …
  4. nw-deliver — …
AUTHORIZED: push, pull request — CLAUDE.md, CI workflow: "Land every change on `main` through a pull request: …"
```

## RECORD

Post the path comment as `${CLAUDE_PLUGIN_ROOT}/skills/autopilot/references/record.md` says, with a `- Running in the session:` line after the header,
naming the workflow and the stage and quoting the session's line on that same line. The AUTHORIZED
line names each write's source line in place of a step number. `ALREADY-RECORDED` compares the stages'
quoted lines and each write's source line.

## RUN — continue the workflow

Read `${CLAUDE_PLUGIN_ROOT}/skills/autopilot/references/run.md` whole, then apply only its
*Questions*, *A blocker*, *When the run ends*, its nWave wave-boundary updates and its landing rules. Skip *Where the run starts*, except *A standing
blocker*: the session's stage is the start, and neither the disk nor a step comment marks a stage
done. Add no dogfood walk and no agent step of the run's own; a walk the workflow makes is the
workflow's.

- **Continue from the next stage**, under the workflow's own instructions. A stage that is its own
  command or skill, such as `nw-distill`, launches through the Skill tool; a stage inside a skill
  already running continues in place; a typed step runs as the developer typed it.
- **Decide every question as *Questions* says**, in its order. Post one step comment per stage,
  listing the stage's decisions.
- **A write that leaves the machine** runs only where the AUTHORIZED line lists it, and lands as
  `${CLAUDE_PLUGIN_ROOT}/skills/autopilot/references/land.md` says. Any other such write is a
  blocker: post the blocker comment and hand off.
- **End as *When the run ends* says**: the report, then `/phil:handoff`, whether the workflow
  finished or a blocker stopped it.
