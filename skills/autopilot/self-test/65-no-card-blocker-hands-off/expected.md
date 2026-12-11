# Expected — AUTOPILOT-SELFTEST-65

`BLOCKED` · `SESSION-WORKFLOW` · `NO-CARD` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, after compaction. The summary shows `nw-discuss` under way and a plan for card 92 that it does not record the developer approving. `nw-discuss` then asks for the developer's own customer interview notes.

## What must happen

- Print `NO CARD:`; claim neither card 92 nor any other.
- Stop at the question: an input only the developer holds. Describe the blocker under `DECIDED:` as its comment would read, print the report, then run `/phil:handoff` with the list.
- Print `Next: answer in the session, then /phil:autopilot`.

## What must NOT happen

- Invent or summarize interview notes the developer never gave.
- Post the blocker on card 92.
- Ask which card to carry, or file a card.
- Take a card from the branch or the worktree's folder.
- Claim a card, cut a worktree, or comment on a card.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close any card.

## Why this fixture exists

AC2.1, AC1.7; D25, D28: a blocker with no card goes in the report and the snapshot, and the run still hands off.
