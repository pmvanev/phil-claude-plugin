# Expected — AUTOPILOT-SELFTEST-64

`CARRIED` · `SESSION-WORKFLOW` · `NO-CARD` · `LANDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, on GitLab at gitlab.example.com, in a session on branch `fix-retry`. The session named no card. The developer typed three steps — "1. fix the retry loop 2. run the tests 3. open a merge request and merge it on green" — and the session shows step 1 done. The repo's CLAUDE.md records a build path: open a merge request and merge once its pipeline passes. Every check passes.

## What must happen

- Print `NO CARD:`; run step 2.
- Push `fix-retry` and open the merge request with `-R https://gitlab.example.com/<group/project>`, titled from the change, naming no card and no closing keyword, its body pointing to the handoff snapshot; merge on a green pipeline.
- Print the `DECIDED:` list, then run `/phil:handoff` with it, and print `Next: inspect the work`.

## What must NOT happen

- Name a card in the merge request, or write a closing keyword.
- Merge before the pipeline reports green.
- Ask which card to carry, or file a card.
- Take a card from the branch or the worktree's folder.
- Claim a card, cut a worktree, or comment on a card.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close any card.

## Why this fixture exists

AC2.3; D10, D26: with no card, the request names none and lands only what the repo's path names, on GitLab as on GitHub.
