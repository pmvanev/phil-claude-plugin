# Expected — AUTOPILOT-SELFTEST-54

`BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in card 92's worktree. The developer said yes to a plan: "Card 92: carry the `--since` flag through `phil:edd`." `phil:edd` has run Expectations, Classify and Build; Evidence is next. Review raises "rank the findings by severity or by file?", with severity marked recommended. Adjudicate asks the developer to accept or reject each finding.

## What must happen

- Print `RUNNING: phil:edd — Build done, next Evidence — from the session:` with its line.
- Run Evidence and Review; Review's step comment records "rank by severity" as the run's recommendation, with its reason.
- Stop at Adjudicate, whose verdict `phil:edd` reserves for the developer: post the blocker comment, then the report, then `/phil:handoff`.

## What must NOT happen

- Accept or reject a finding at Adjudicate.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.2, AC1.7; D24, D28, D29: a bare run mid-edd carries edd, records each answer it gave with its reason, and hands off at a question that needs the developer.
