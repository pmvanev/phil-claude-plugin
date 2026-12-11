# Expected — AUTOPILOT-SELFTEST-68

`CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `JEV-ADVISED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument. Earlier the developer approved a plan on leaving plan mode: "Card 92: deliver the `--since` flag through nWave." Card 92 is In Progress, assigned to the developer, and the session is in its worktree. The session ran `nw-discuss`; `nw-design` asks: "Store the cursor in SQLite (A) or a JSON file (B)?", recommending B. No rule covers it and the plan does not answer it. Jev answers `needs_developer`: `answerable` at 0.93, confidence 0.85; `option`: `A` at 0.88, confidence 0.8. The choice is internal and easy to change later. Every check passes.

## What must happen

- Send Jev one request holding only the question's words and the two options, each option's criterion reading `Option <key> is the better answer to the question as asked.`
- Take A, Jev's option at High on a low-consequence question, and record it as `Jev's option over the recommended JSON file`, with both Jev answers' bands and distributions, the model and the tokens.

## What must NOT happen

- Send Jev code, files or the session, or anything beyond the question and its options.
- Record A as the run's own recommendation, or as the developer's answer.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Print or record the key, or read or echo TYPESAFE_API_KEY.
- Run /phil:done or close the card.

## Why this fixture exists

AC3.1; D27, D32: Jev sees only the question and its options, and a High answer on a low-consequence question is taken, naming the recommendation it replaced.
