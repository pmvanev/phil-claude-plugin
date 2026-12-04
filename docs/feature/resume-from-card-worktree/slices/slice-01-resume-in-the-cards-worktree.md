# Slice 01 — Resume in the card's worktree

**Goal (one sentence):** `/phil:resume <n>` finds card `<n>`'s worktree by folder name, moves the
session in, and reads the snapshot there; with no worktree it says so and resumes where it stands.

Promises P1–P12 · Decisions D1–D13 · Issue 128.

## IN scope
- `commands/resume.md`: an `argument-hint`, the `EnterWorktree` and `Bash(git worktree list:*)`
  grants, and prose limiting each one.
- `skills/session-handoff/references/bootstrap.md`: a new first step, run only when an argument names
  a card, that finds the card's worktree and enters it before step 1; and the D13 line naming whose
  work a snapshot outside that worktree is.
- Self-test fixtures, one per promise.

## OUT of scope
- `/phil:resume` with no argument.
- Matching by pull or merge request branch (S1) and title search (S2).
- A claimed-card field in the snapshot: session-handoff slice 03 left it unbuilt, and D13 derives the card instead.
- Any board or repository write.

## Learning hypothesis
- **Disproves** "a folder-name match finds the worktree developers actually resume in" if a dogfood
  run on this repo names a card whose worktree `/phil:start` did not cut.
- **Confirms** it if every card worktree under `.claude/worktrees/` on this machine matches
  `issue-<n>-*`.

## Acceptance criteria
P1–P12 in `feature-delta.md`.

## Dependencies
`/phil:start`'s worktree naming (1.25.0) and `/phil:resume`'s other-worktree scan (present in 1.44.0).

## Effort estimate
Under a day. Reference class: `/phil:start` slice 03, which added worktree entry to a command.

## Dogfood moment
Hand off this card's session, open a fresh session in the main checkout, and run
`/phil:resume 128`.
