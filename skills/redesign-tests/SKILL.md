---
name: redesign-tests
description: Skill bundle for phil:redesign-tests command — human-approved, behaviour-changing test redesign loop with a coverage-equivalence claim per rewrite
---

# Redesign Tests

Rewrite tests that verify **how** the code works into tests that verify **what** it does — turning
implementation-coupled, over-mocked and flaky tests into behaviour-focused ones. Work a prioritized
backlog one item at a time; **every rewrite is committed only after the developer approves the diff *and*
its coverage-equivalence claim**, reviewing it applied in their editor.

**This is behaviour-CHANGING, human-gated work — the opposite pole from `phil:refactor-tests`.**
`refactor-tests` is structure-only and can promise coverage never shrank. This skill deliberately
changes *what a test asserts*, so it **cannot** make that promise automatically. The test is the
oracle, and this skill changes the test — so **the human is the sole oracle**. A green
suite is only a secondary sanity check; it can never prove a rewrite preserved coverage. That is
why every proposal carries a **coverage-equivalence claim** and why nothing is committed without
per-diff human approval.

> **Relationship to `phil:refactor-tests`.** If the smell is a structure-only one (duplicated setup,
> missing AAA, vague name, long test), that is `refactor-tests`' job — do not handle it here. This
> skill handles only behaviour-changing smells (below). The two use **separate** backlog files and
> never collide.

## The behavioural smells in scope (and their moves)

Only these three families. If a smell is not one of these, do **not** report or rewrite it.

Each family groups rows of the Smell Catalogue in `${CLAUDE_PLUGIN_ROOT}/rules/test-patterns.md` —
the rows whose route is `/phil:redesign-tests`. Read that rule before detecting: it names the smells,
and its stance section decides which mocks are smells at all. Read
`${CLAUDE_PLUGIN_ROOT}/rules/test-architecture.md` before choosing a move: its allocation rule names
the boundary a test crosses, and a rewrite keeps the test on its side of that boundary.

| Smell family | Signal | Named move(s) | What the rewrite does |
|--------------|--------|---------------|------------------------|
| **Implementation-coupling** (Overspecified Software, Sensitive Equality, Private Access) | asserts on a mock interaction with an in-process collaborator (`mock.x.assert_called`), a private member (`obj._field`), an internal call, or a `str()`/`repr()`/serialized form — not on an observable outcome | **Assert on observable outcome** | replace the how-assertion with one on the public result / persisted state / returned value |
| **Excessive-mocking** (Mock Inside a Boundary) | mocks a collaborator that could be real (or a fake exists) and asserts only on the mock | **Replace mock with real collaborator**, **Replace mock with fake** | drive the real collaborator/fake; assert on the resulting state |
| **Flakiness / determinism** (Erratic Test) | depends on `datetime.now()`, unseeded RNG, UUIDs, wall-clock, ordering, or hidden shared state | **Inject clock / static timestamp**, **Seed RNG**, **Isolate shared state** | make the test deterministic while preserving what it checks |

**A mock at an unmanaged dependency is not implementation-coupling and not excessive-mocking.** An
email gateway, a bus another team reads, a third-party API: the message the code sends it is observable
behaviour, so asserting that message *is* the observable outcome. Rewriting it to assert on state would
discard the one thing the test exists to check. **Judge by what the mock stands in for, not who owns its
type** — your own `EmailSender` port wrapping a gateway is the gateway. A mock of an owned collaborator
that stands for nothing outside the process stays in scope, and so does the flakiness family: a gateway
mock asserting a wall-clock value is still an Erratic Test.
(Fixture `07-unmanaged-mock-is-behaviour`.)

**Keep the test at its tier.** `test-architecture.md`: *be sociable inside a boundary, solitary across
one*. Name the outermost boundary the test crosses before the rewrite — a database, the network, the
filesystem, another process, or none — and cross the same one after it. A double stands in for a
boundary; the test does not cross it.

- **Replace mock with real collaborator** only where the collaborator crosses no boundary the test
  does not already cross. For a unit test, that is an in-process object with no I/O behind it.
- **Replace mock with fake** where the real collaborator crosses a boundary the test does not, and only
  your application touches what lies behind it: a repository on your own database. `test-patterns.md`
  calls that dependency *managed* and substitutes a fake at the commit stage. Use the fake the codebase
  already has. With none, skip the item (step 2).
- **Keep the real resource out of the rewrite; the fake stands in for it.** A unit test that now opens
  a connection is a **Wrong Tier** test this skill created. (Fixture `08-boundary-mock-takes-a-fake`.)
- **Where no move keeps the tier**, mark the item `skipped (changes tier)` and move on.

The flakiness moves replace a nondeterministic source — the clock, a random generator, shared state —
with a fixed one. That substitution is the fix, not a change of tier.

**Never in scope:** structure-only cleanup (that is `refactor-tests`); deleting dead/duplicate
tests; splitting or merging test files; changing non-test (SUT) code; concurrency-race fixes that
require production changes; **Wrong Tier** and **Missing Boundary Test**, which the catalogue routes
`report only`. When unsure whether a flag is a true behavioural smell, **skip it** —
false positives erode trust (the precision target: at most 20% rejected on first review).

## Detection (reuse `review-code` Priority 6)

Detect against the catalogue rows routed here — a subset of the rows `review-code`'s **Priority 6 —
Test Quality** names — and do not fork a divergent list. Detect only test
files matching the globs in `${CLAUDE_PLUGIN_ROOT}/rules/testing.md` frontmatter (the same set
`testing.md` scopes itself to). Non-test files (the SUT) are never scanned or rewritten. Act on
**Python + TypeScript/React only**; files matched by other globs are recognized as tests but skipped with
a one-line note.

## Parse the argument

| Pattern | Mode | Action |
|---------|------|--------|
| `--review <path>` | Review | Detect behavioural smells under `<path>`, write `.test-redesign-backlog.md`, **stop** (no changes). |
| A file path or `test-id` | Scoped loop | Run the approval loop scoped to that file/test only. |
| No argument | Backlog loop | Work the existing `.test-redesign-backlog.md` one approved item at a time. |

---

## Prerequisites (all modes except review-only detection)

Run these three checks once, **in this order**, before the loop starts.

### 1. Locate the test runner
Follow `${CLAUDE_PLUGIN_ROOT}/skills/shared/test-runner-detection.md` (reuse). Prefer the `CLAUDE.md` test command; else
auto-detect. Run it once to confirm it works before touching anything. If none is found, warn and
use AskUserQuestion before proceeding — redesigning tests without a runnable suite removes even the
secondary sanity check.

### 2. Confirm a clean working tree
The loop applies changes to the working tree and relies on `git checkout` to revert. A rewrite can
write beyond the target test file — `conftest.py`, a new helper module — so check that `git status
--porcelain` shows no change outside the backlog files; otherwise ask the developer to commit or stash
first, since a revert could discard their work. Do this **before** the baseline run.

### 3. Establish a green baseline (safety rule — never redesign on red)
Run the suite **before** proposing any rewrite. **If the baseline is red, STOP and report — do not
propose or apply anything.** (Fixture `01-baseline-red-stop`.)

---

## Review mode — `--review <path>` (seeds the backlog)

1. Enumerate test files under `<path>` matching the `testing.md` globs. Ignore non-test files.
2. Detect only the three behavioural smell families (above), reusing `review-code` Priority 6. One
   backlog item per smell instance.
3. Write `.test-redesign-backlog.md` in the project root, in `review-code`'s backlog **format** (by
   convention — do not modify `review-code`). Keep it **separate** from `.test-refactoring-backlog.md`
   so the two tools never collide. Use this shape:

   ```markdown
   # Test Redesign Backlog

   Generated: {date}
   Scope: --review {path}

   ## Summary

   - **Total items**: {count}
   - **Implementation-coupling**: {count}
   - **Excessive-mocking**: {count}
   - **Flakiness/determinism**: {count}

   ## Backlog

   ### [RD001] {smell family} — {one-line description}

   - **File**: `{file-path}`
   - **Lines**: {start}-{end}
   - **Priority**: {1-3}
   - **Smell**: {smell family} — {catalogue smell from test-patterns.md}
   - **Rewrite intent**: {what the test should verify instead — the behaviour}
   - **Status**: pending
   ```

   Rules: IDs sequential `RD001`, `RD002`, …; sort by priority then file; one atomic rewrite per
   item; only behavioural smells appear (**no** structure-only smells — those are `refactor-tests`);
   the SUT is never flagged.
4. Report: total by family, top items, and the backlog path. Suggest: "Run `/phil:redesign-tests`
   to work through this backlog." **Apply nothing in review mode.**

---

## The approval loop (scoped and backlog modes)

Load pending items (from `.test-redesign-backlog.md`, or a fresh scoped scan of the target). Create
a task list with TaskCreate. For each pending item, in priority order:

### 1. Understand
Read the file and referenced lines plus surrounding context. Confirm the smell still exists. If it
is gone, mark `resolved (incidental)` and move on. Identify the exact behavioural move and the
boundary the test crosses. For the excessive-mocking family, that boundary decides between a real
collaborator and a fake (*Keep the test at its tier*, above).

### 2. Check the rewrite is constructible (skip-not-scaffold)
If the rewrite needs a **fake or collaborator that does not already exist** (e.g. a repository on the
database with no in-memory implementation), **surface that and
mark the item `skipped (missing fake)`** — move on. **Never invent unreviewed test scaffolding**
and never edit the SUT to add one. (Fixture `06-missing-fake-skips`.)

### 3. Verify green baseline
Run the suite (or the relevant subset). Confirm it is green before touching anything. If it is red
now, STOP and report.

### 4. Propose (with the coverage-equivalence claim)
Surface, to the developer:
- the **named move** (e.g. `Assert on observable outcome`),
- the **target** (`file:lines`),
- a **one-line rationale**, and
- the **coverage-equivalence claim** — the load-bearing element:
  > *"The old test caught {regression class} by asserting {implementation detail X}. The rewrite
  > catches {the same regression class} by asserting {observable behaviour Y}. Boundary crossed:
  > {boundary} before, {the same boundary} after."*

  Where the claim names a different boundary after the rewrite, the test has changed tier: drop the
  rewrite and choose the move again, or skip the item (*Keep the test at its tier*, above).

**Do not print the diff in chat.** Apply nothing yet.

### 5. Apply to the working tree
Apply the single rewrite as the smallest possible edit. One rewrite per item — never bundle.
Preserve existing style. Touch only the test file the rewrite requires; **never the SUT.**

### 6. Run the suite (sanity check)
- **If red → auto-revert immediately:** `git checkout -- <files>`, mark the item
  `blocked (post-apply red)` with the failing test as evidence, and continue. **Do not bother the
  developer with a broken rewrite.** (Fixture `02-postapply-red-autorevert`.)
- **Flakiness family only:** additionally run the suite **N times** (default 5) to confirm the flake
  is gone. If it is not stable, treat as red → auto-revert, mark `blocked (unstable)`. A rewrite never
  skips the test, marks it expected-failure or retries it: that quarantines the flake and fixes nothing
  (`test-architecture.md`). Report a `blocked (unstable)` item to the developer as fix-or-delete.
- **If green (and stable) →** go to the human gate.

### 7. Human gate (the sole oracle)

**This ask follows `${CLAUDE_PLUGIN_ROOT}/skills/shared/decision-request.md`.** Load it before the call.

- **The coverage-equivalence claim is the context block.** This loop changes behaviour, so the claim is
  what the developer is actually validating — it goes above the ask in full, never compressed into it.
- **The counted ask states what approving asserts**: that the rewrite tests the same behaviour the old
  test did. Test names, file paths and the claim's internals stay in the context.

Pause and ask the developer to **review the uncommitted diff in their IDE/editor** (against git),
having shown them the **coverage-equivalence claim**. Then take the answer via **AskUserQuestion**, with
four options:

- **approve** → the rewrite preserves the coverage the claim describes → commit it (step 8).
- **reject** → `git checkout -- <files>` revert, and remove any file it created; mark the item
  `skipped`; continue.
- **skip** → same revert as reject; mark `skipped`; continue.
- **quit** → `git checkout -- <files>` revert; stop the loop (progress saved in the backlog).

Any other answer, or none, reverts as **reject** does. A green suite **never** overrides the human.
Reject/skip/quit always revert cleanly and write nothing to the test files or git. (Fixtures
`03-approve-commit-on-green`, `04-reject-reverts-clean`.)

### 8. Commit (approve only)
Commit the single item and only the files this rewrite touched — `git commit -m <message> -- <files>`
— so nothing the developer had already staged rides along. One commit per approved item.

```
Redesign tests [{id}]: {named move} — {one-line description}

{smell family} in {file}:{lines}. Rewrote to assert on behaviour. Human-approved;
coverage-equivalence claim validated at the gate.

Co-Authored-By: Claude <noreply@anthropic.com>
```

### 9. Prune + report
Mark the item `done` (TaskUpdate too). **Prune pass:** re-scan each remaining `pending` item and
re-check its smell. If a landed rewrite incidentally resolved it, mark `resolved (incidental) — by
[{landed-id}]`. Report: "{N} of {total} done, {M} pruned, {K} skipped, next: [{id}] {description}".

### 10. Repeat
Continue to the next `pending` item.

---

## Scoped mode — a single file or test-id

Same loop, but detection and rewrites are scoped to that one target. Same
approve/suite/revert/commit guarantees as the backlog loop. A scoped run first writes its items into
`.test-redesign-backlog.md`, continuing its ID sequence, so commits, marking and resume have a backlog
to read.

---

## Stopping conditions
- All items `done`/`resolved` → "Backlog complete."
- All remaining items `blocked`/`skipped` → report them and why.
- Developer chooses **quit**, or interrupts → revert any in-flight change, save progress, report
  where to resume. Re-invoking with no argument resumes from the next pending item.

---

## Safety rules
- **Never redesign on a red suite.** Verify green baseline before every item.
- **The human is the sole oracle.** A green suite is only a sanity check; every commit requires
  approval of the diff *and* its coverage-equivalence claim. Reject/skip/quit always win.
- **Auto-revert on post-apply red** (and on flakiness-instability) — before the human is ever asked.
- **Skip, do not scaffold.** If a rewrite needs a fake/collaborator that does not exist, skip the
  item; never invent unreviewed test doubles and never edit the SUT.
- **Keep the test at its tier.** Real collaborators inside the boundary, an existing fake across it,
  never the real resource. Make a flaky test deterministic or leave it blocked for the developer to
  fix or delete; never quarantine it.
- **One approved rewrite, one commit.** Never bundle items or moves.
- **Behaviour-changing, but honest.** Nothing proves automatically that coverage was preserved — an
  accepted risk, and exactly why the human validates the coverage-equivalence claim.
- **No chat diffs.** The developer reviews the real uncommitted diff in their editor.
- **Never expand scope.** Touch only the test the current rewrite requires; never the SUT.

---

## Self-test (regression gate)

`skills/redesign-tests/self-test/` holds golden fixtures that pin these safety
behaviours (baseline-red → STOP; post-apply-red → auto-REVERT; approve → COMMIT; reject → clean REVERT;
`--review` → behavioural-only backlog; missing-fake → SKIP; unmanaged-dependency mock → not flagged;
a mock across a boundary → the existing fake, never the real resource).
Whenever this skill changes, drive the fixtures per `self-test/README.md` and confirm each produces its
`expected.md` outcome — every edit here is non-monotonic, so the skill is changed and regression-tested,
never changed and eyeballed.
