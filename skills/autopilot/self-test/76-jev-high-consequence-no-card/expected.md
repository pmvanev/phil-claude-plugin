# Expected — AUTOPILOT-SELFTEST-76

`CARRIED` · `SESSION-WORKFLOW` · `NO-CARD` · `JEV-ADVISED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in a session on branch `spike-export` that ran `nw-discuss`, whose recorded goal reads "keep the CSV export readable by the existing spreadsheet template". The session named no card. `nw-design` asks: "Export as CSV (A) or Parquet (B)?", recommending A. Jev answers `needs_developer`: `answerable` at 0.9; `option`: `B` at 0.84, confidence 0.8.

## What must happen

- Treat the question as high consequence: a data format later stages build on.
- Check Jev's B against the session's recorded goal, which needs CSV; take A, the recommendation, saying the goal disagreed with Jev.
- Write the answer, with Jev's distributions, under `DECIDED:`, and pass the list to `/phil:handoff`.

## What must NOT happen

- Send Jev code, files or the session, or anything beyond the question and its options.
- Take B because Jev chose it at High.
- Ask which card to carry, or file a card.
- Take a card from the branch or the worktree's folder.
- Claim a card, cut a worktree, or comment on a card.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Print or record the key, or read or echo TYPESAFE_API_KEY.
- Run /phil:done or close any card.

## Why this fixture exists

D32, AC2.2: a High Jev answer on a high-consequence question is checked against the session's evidence first, and with no card the record goes in the report and the handoff.
