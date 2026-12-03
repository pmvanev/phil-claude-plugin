# Roadmap

| Wave | Change | Delegate | Gate |
|---|---|---|---|
| W1 | `root`: the worktrees this session edited or committed in, read from its transcript | test first, direct | pytest |
| W2 | `scan`: every other worktree holding a snapshot, judged against its own tree | test first, direct | pytest |
| W3 | CAPTURE, the skill's snapshot section and outcomes, `commands/handoff.md` | human-approval diff | diff review |
| W4 | STACK and `commands/stack.md` | human-approval diff | diff review |
| W5 | BOOTSTRAP and `commands/resume.md` | human-approval diff | diff review |
| W6 | fixtures 43–50, the register, the outcome vocabulary | suite and diff | pytest and diff review |
| W7 | `why-these-rules.md`, version 1.41.0 | human-approval diff | diff review |
| W8 | plugin-dev reviewers, `/phil:harden-instructions`, `phil:eos`, the full suite | the passes | pytest |
