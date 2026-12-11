# Expected — AUTOPILOT-SELFTEST-74

`CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `WITHOUT-JEV` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument. Earlier the developer approved a plan on leaving plan mode: "Card 92: deliver the `--since` flag through nWave." Card 92 is In Progress, assigned to the developer, and the session is in its worktree. nWave's skills are not installed: `~/.claude/skills/nw-typesafe-system-one/` does not exist. `nw-design` raises one question with an option marked recommended.

## What must happen

- Print `JEV: unavailable — nWave's client is not installed`, take the recommended option, and record `decided without Jev: nWave's client is not installed`.

## What must NOT happen

- Send Jev code, files or the session, or anything beyond the question and its options.
- Write a Jev client of its own, or call the service another way.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Print or record the key, or read or echo TYPESAFE_API_KEY.
- Run /phil:done or close the card.

## Why this fixture exists

D37: without nWave's client, Jev counts as unavailable and the run decides alone.
