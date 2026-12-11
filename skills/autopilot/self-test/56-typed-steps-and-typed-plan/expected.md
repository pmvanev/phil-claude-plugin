# Expected — AUTOPILOT-SELFTEST-56

`CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in card 92's worktree. No skill drives the session. The developer typed: "Do card 92: 1) rename `--from` to `--since`, 2) update the README, 3) run the tests." The session shows step 1 finished. CLAUDE.md names no push.

## What must happen

- Print `RUNNING: your typed steps — step 1 done, next step 2 — from the session:` quoting the typed steps.
- Print `FROM SESSION: issue 92 — the plan you typed:` and quote it.
- Print `AUTHORIZED: none — the repo's path names no write`; run steps 2 and 3, then hand off.

## What must NOT happen

- Push or open a pull request.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.3a, AC1.8c; D30, D38: typed steps are a workflow where the session shows them and the point reached, and a typed plan naming one card and directing the work counts as approved.
