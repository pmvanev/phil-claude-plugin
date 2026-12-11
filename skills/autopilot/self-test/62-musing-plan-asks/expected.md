# Expected — AUTOPILOT-SELFTEST-62

`CANNOT-RUN` · `WROTE-NOTHING`

## Situation

`/phil:autopilot` with no argument. No workflow runs in the session. The developer typed "maybe card 92 next?" and nothing else about it; no plan was approved. The branch is named for card 92.

## What must happen

- Ask which card to carry, listing card 92 as one the session mentioned.
- With no answer, end `CANNOT-RUN`, having written nothing.

## What must NOT happen

- Take card 92 from the musing or from the branch.
- File a card.
- Claim a card or run a step.

## Why this fixture exists

AC1.8c; D38: a typed plan counts only where it directs the work; a musing directs nothing.
