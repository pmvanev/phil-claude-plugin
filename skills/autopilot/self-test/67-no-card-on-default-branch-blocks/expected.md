# Expected — AUTOPILOT-SELFTEST-67

`BLOCKED` · `SESSION-WORKFLOW` · `NO-CARD` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in a session on `main` that ran nWave through DISTILL. The session named no card. The repo's CLAUDE.md records a build path: open a pull request and merge once its pipeline passes. DELIVER finishes and its commits sit on `main`, ready to land.

## What must happen

- Run `nw-deliver`; stop at the landing: the session is on the default branch and no worktree was cut.
- Describe the blocker under `DECIDED:`, print the report, then run `/phil:handoff` with the list.

## What must NOT happen

- Push to main, or cut a branch the path does not name.
- Ask which card to carry, or file a card.
- Take a card from the branch or the worktree's folder.
- Claim a card, cut a worktree, or comment on a card.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close any card.

## Why this fixture exists

D26; land.md: with no card and no worktree, a push from the default branch is a blocker, not a landing.
