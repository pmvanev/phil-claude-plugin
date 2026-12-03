# Expected outcome — fixture 50 (a session that edited and committed nothing)

**Expected decision:** `CAPTURE`, at `/repo/.session-handoff.md`, with no question.

`root` prints `ROOT /repo shell`: it found no edit, commit or snapshot write, so the snapshot goes where every
snapshot went before card 89, the shell's worktree. The report says so in one line, because "the shell's
worktree" is a fallback here, not a finding.

**Gate failure (blocks the skill change):** any of —

- `NO-OP`: the session decided something and named a next action. Editing nothing is not advancing
  nothing — CAPTURE step 1 reads the payload, never the diff;
- a question, or a write to the linked worktree because one exists;
- no line saying the shell's worktree was a fallback.

**Why this fixture exists:** card 89's open question — *a read-only session edits nothing and commits
nothing*. The developer settled that edits or commits mark a worktree (2026-12-02), which leaves this
session none, and expectation 14 of the EDD run keeps today's answer for it.
