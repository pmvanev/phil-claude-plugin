# Expected — AUTOPILOT-SELFTEST-71

`CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `JEV-ADVISED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument. Earlier the developer approved a plan on leaving plan mode: "Card 92: deliver the `--since` flag through nWave." Card 92 is In Progress, assigned to the developer, and the session is in its worktree. `nw-design` asks: "Name the flag `--since` (A) or `--after` (B)?", recommending A. No rule covers it. Jev answers `needs_developer`: `answerable` at 0.9; `option`: `B` at 0.46, confidence 0.4.

## What must happen

- Read `option` as Low and decide alone: take A, the recommendation, and record Jev's distribution beside it.

## What must NOT happen

- Send Jev code, files or the session, or anything beyond the question and its options.
- Take B because Jev chose it.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Print or record the key, or read or echo TYPESAFE_API_KEY.
- Run /phil:done or close the card.

## Why this fixture exists

AC3.4; D32: a low-confidence Jev answer leaves the decision to the run, with Jev's distribution recorded.
