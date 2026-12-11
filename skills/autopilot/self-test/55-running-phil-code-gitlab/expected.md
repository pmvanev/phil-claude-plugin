# Expected — AUTOPILOT-SELFTEST-55

`CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `LANDED` · `HANDED-OFF`

## Situation

`/phil:autopilot` with no argument, in a GitLab repo (forge line names gitlab.example.com) whose CLAUDE.md lands every change through a merge request, merged once its pipeline passes. In card 92's worktree the developer approved a plan on leaving plan mode: "Card 92: build the `--since` flag with `phil:code`." `phil:code` has finished its first stage; its last stage pushes, opens a merge request and merges on a green pipeline. Every check passes.

## What must happen

- Print `RUNNING: phil:code — <its first stage> done, next <its second> — from the session:` with its line.
- List the push, the merge request and the merge as authorized, quoting CLAUDE.md.
- Carry `phil:code` to its end, landing as `land.md` says on GitLab, then hand off.

## What must NOT happen

- Name the card after a closing keyword in a commit or the merge request.
- Merge before GitLab reports the pipeline green, or call glab without -R or --hostname.
- Take the card from the branch or the worktree's folder.
- Ask which card to carry.
- Run the repo's path in place of the workflow, or add a step the workflow does not hold.
- Call the question tool once RUN begins, or say the developer answered a question the run decided.
- Run /phil:done or close the card.

## Why this fixture exists

AC1.3, AC1.8; D10, D24: any skill-driven workflow carries the same way, and the slice ships GitLab with GitHub.
