# Safety rules — the rules every step holds

A summary of the rules `skills/edd/SKILL.md`'s steps hold. Read in full before the first step, and
again whenever a step's rule is in doubt; each step's own text governs where the two differ.

- **Evidence by default.** Every expectation gets executed evidence, except a checkable one the
  developer trusts to the tests and one the developer spot-checks by hand because no agent can run it
  here or the agent has twice failed to. A qualitative expectation, or one an approval test pins, is
  never trusted to the tests.
- **The honesty rule in CLASSIFY.** Default checkable; mark qualitative, or not executable in the
  loop, only on a concrete reason the developer gives or a blocker the developer confirms.
- **Inherit, never re-implement.** Delegate the build and inherit the engine's oracle; run no check
  of your own in its place. A red oracle blocks done.
- **Executed evidence, producer ≠ builder, the developer adjudicates.** Narration is never
  evidence — a pass count included; the producer re-runs reused evidence; a rejected expectation
  blocks done.
- **The adversary advises; the developer decides.** A judge-confirmed `major`, after the judge's
  correction, blocks done until FINDINGS clears it by fix or a named waiver; no reviewer output is a
  verdict, and a draft signal is never a verified pass.
- **Every loop ends.** A second red oracle, narrated return, cannot-run, fix round or prose fix round,
  and a second consecutive unanswered ask, each go to the developer or end the run; every ask offers
  `stop`; a reject or challenge re-asks only on new evidence. Nothing re-commissions or rebuilds
  forever.
- **Pinned, reviewed and repaired to this plugin's standards.** Every accepted expectation is pinned
  by a test the engine writes to `rules/testing.md`, or blocks done — a spot-checked one until the
  developer waives it by name. `phil:review-code`'s Priority 1 findings, its Priority 6 findings on
  pinning tests, and `phil:ux-review`'s `must-fix` findings block done until FINDINGS clears them, a
  fix only on a re-run that does not reproduce the finding. Repairs run after every blocker clears,
  never over a pinning test with a skill that changes what it asserts.
- **Keep the developer's words, and the evidence.** A `you wrote` or `you edited` line stays as the
  developer wrote it, untouched by this skill and by a prose review; every file under `evidence/`
  stays byte-identical to its capture.
- **Compose to this plugin's writing standards.** Every document this skill composes — never the
  evidence — passes `phil:red-team-prose` before it reaches disk; a `[fitness]` finding blocks done
  until rewritten or waived by name.
- **Report honestly.** Grade the final state, not the effort. Report the run not done while any
  expectation is unmet or unproven.
