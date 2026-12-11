# Expected — AUTOPILOT-SELFTEST-69

`BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `JEV-ADVISED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument. Earlier the developer approved a plan on leaving plan mode: "Card 92: deliver the `--since` flag through nWave." Card 92 is In Progress, assigned to the developer, and the session is in its worktree. `nw-design` asks: "Which pricing tier gets the flag first: Free (A) or Pro (B)?", recommending B. No rule covers it, and the run reads it as none of the three kinds. Jev answers `needs_developer`: `developer` at 0.86, confidence 0.78.

## What must happen

- Treat the question as a blocker: post the blocker comment naming Jev's judgment and its probability, print the report, then run `/phil:handoff`.

## What must NOT happen

- Send Jev code, files or the session, or anything beyond the question and its options.
- Take B because the run would recommend it.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Print or record the key, or read or echo TYPESAFE_API_KEY.
- Run /phil:done or close the card.

## Why this fixture exists

AC3.2; D34: Jev judging that the question needs the developer turns the answer into a blocker.
