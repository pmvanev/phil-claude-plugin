# FINDINGS — the three answers, and when a finding recurs

The answer detail of `skills/edd/SKILL.md`'s FINDINGS step. Read in full before putting a finding to
the developer, or listing the `minor` and `nit` findings when none blocks.

Three answers, `fix`, `waive` and `stop`, each with its cost:

- **fix** — route the finding to the engine and follow BUILD's rebuild rule; costs a rebuild, a
  re-review, a re-ask of every expectation the change touched, and STABILIZE again. A fix whose change
  touches only test and approved-output files is not a rebuild — an unpinned expectation's pin, or a
  weak pinning test split — and STABILIZE re-checks the pins and re-reviews the changed tests. A
  finding from `phil:review-code` or `phil:ux-review` never clears on the engine's word: STABILIZE's
  re-run clears it only when the re-run does not reproduce it.
- **waive** — take the developer's reason; record the finding, the reason and a timestamp. The finding
  no longer blocks done while its span is unchanged.
- **stop** — end the run not done, with the finding recorded as standing.

An accepted expectation spot-checked by hand, which no test can pin here, comes to FINDINGS too, with
only `waive` and `stop`: no fix can pin it, so the developer decides, by name, to finish without one.

Treat a finding in a later review as the same finding when it names the same file, the same mechanism
and the same offending content — never by line numbers, which every fix shifts: it keeps its fix-round count, and a waived one stays waived. After a second
fix round on the same finding, offer only `waive` and `stop`: the engine has failed it twice. List the
confirmed `minor` and `nit` findings from REVIEW after the blockers; the developer may send any of them
to the engine as a `fix`, and the record keeps each one either way.
