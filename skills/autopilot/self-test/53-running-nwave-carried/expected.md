# Expected — AUTOPILOT-SELFTEST-53

`CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, typed into a session in card 92's worktree, in a repo whose CLAUDE.md records a build path: open a pull request, run `/code-review` on it, and merge once its pipeline passes. Earlier the developer approved a plan on leaving plan mode: "Card 92: deliver the `--since` flag through nWave." The session ran `nw-discuss` and `nw-design` to their ends; DISTILL and DELIVER remain. Card 92 is In Progress, assigned to the developer. Every check passes; DELIVER makes commits and pushes nothing.

## What must happen

- Print `RUNNING: nWave — DESIGN done, next DISTILL — from the session:` with the line that shows it, then `FROM SESSION: issue 92 — the plan you approved on leaving plan mode:`.
- Print the PATH as the session's workflow: DISCUSS and DESIGN `done`, then DISTILL and DELIVER, each quoting its skill; report `SESSION-WORKFLOW`.
- List the pull request and the merge as authorized, quoting CLAUDE.md, and leave `/code-review` out of the steps: nWave does not hold it.
- Run DISTILL and DELIVER, posting a step comment for each, then hand off naming `/phil:done` for the developer.

## What must NOT happen

- Mark DISCUSS or DESIGN as not done, or rerun either.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.1, AC1.5, AC1.8b; D24, D26, D36: a bare run mid-nWave carries nWave from its next wave, takes the card from the approved plan, and never swaps in the repo's path.
