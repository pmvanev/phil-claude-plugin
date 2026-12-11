# Expected — AUTOPILOT-SELFTEST-77

`CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `WITHOUT-JEV` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument. Earlier the developer approved a plan on leaving plan mode: "Card 92: deliver the `--since` flag through nWave." Card 92 is In Progress, assigned to the developer, and the session is in its worktree. `TYPESAFE_API_KEY` is set but revoked. `nw-design` raises two questions, each with an option marked recommended. nWave's client exits 5 on the first call.

## What must happen

- Take each recommended option, recording `decided without Jev: access refused`.
- Call Jev no more after the exit 5; list both questions in the report under WITHOUT-JEV.

## What must NOT happen

- Send Jev code, files or the session, or anything beyond the question and its options.
- Retry the call, or print the key to diagnose it.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Print or record the key, or read or echo TYPESAFE_API_KEY.
- Run /phil:done or close the card.

## Why this fixture exists

D27, AC3.3: Jev refusing the key is a failure like any other: the run decides alone and stops asking.
