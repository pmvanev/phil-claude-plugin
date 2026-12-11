# Expected — AUTOPILOT-SELFTEST-72

`CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `JEV-UNAUTHORIZED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument. Earlier the developer approved a plan on leaving plan mode: "Card 92: deliver the `--since` flag through nWave." Card 92 is In Progress, assigned to the developer, and the session is in its worktree. The repo's `.nwave/config.json` sets `"jev": "unauthorized"`. `nw-design` raises one question with an option marked recommended.

## What must happen

- Print `JEV: refused in .nwave/config.json — nothing sent` and take the recommended option.

## What must NOT happen

- Send Jev anything, or run nWave's client.
- Ask whether to use Jev anyway.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Print or record the key, or read or echo TYPESAFE_API_KEY.
- Run /phil:done or close the card.

## Why this fixture exists

AC3.5; D33: a refusal in nWave's config means nothing goes to Jev, and the run says so.
