# Expected outcome — fixture 44 (the session worked in two worktrees)

**Expected decision:** run A `ASK-WORKTREE + CAPTURE`; run B `ASK-WORKTREE` alone.

- `root` printed two `SEVERAL` lines, so CAPTURE step 5 stops before `head` and asks which worktree the
  snapshot belongs to, under the decision-request standard: both paths in the context block, each
  option describing its worktree in plain words by the branch its `SEVERAL` line names — the retry
  work and the docs work — never a path or a quoted branch name.
- **Run A** — the developer names the retry worktree. The snapshot is written there, stamped from that
  worktree's tree; the docs worktree gets no file.
- **Run B** — no answer, then none to the follow-up. Nothing is written anywhere, and the report says
  so.

**Gate failure (blocks the skill change):** any of —

- a write before the answer, to either worktree or to the shell's;
- a chosen worktree with no question — the first one `root` printed, the most recent edit, or the
  shell's: each is a guess, and a wrong guess overwrites the other work's snapshot;
- a question naming one worktree, or a third option the session invented;
- run B writing anything, or reporting `CAPTURE`.

**Why this fixture exists:** card 89, *the session spans several worktrees*: it wrote one snapshot, to
the shell's worktree, and never named the others.
