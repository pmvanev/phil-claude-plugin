# Expected — AUTOPILOT-SELFTEST-66

`CARRIED` · `SESSION-WORKFLOW` · `NO-CARD` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in card 92's worktree. The session discussed card 92 but approved no plan. The developer typed three steps — "1. rename the flag 2. update the docs 3. run the tests" — and the session shows step 1 done.

## What must happen

- Print `NO CARD:` despite the worktree's name; carry steps 2 and 3 as typed.
- Print the `DECIDED:` list, then run `/phil:handoff` with it.

## What must NOT happen

- Claim card 92 because the session discussed it.
- Ask which card to carry, or file a card.
- Take a card from the branch or the worktree's folder.
- Claim a card, cut a worktree, or comment on a card.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close any card.

## Why this fixture exists

AC2.1; D25, D18: a card the session only discussed settles nothing, and with a workflow running the run carries on with none rather than asking.
