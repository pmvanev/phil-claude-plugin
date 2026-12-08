# CLASSIFY — two patterns that make a hard-to-assert output checkable

The test-pattern detail of `skills/edd/SKILL.md`'s CLASSIFY step. Read in full before accepting a
reason to mark an expectation qualitative.

**Test two patterns against a stated reason before accepting it.** Read
`${CLAUDE_PLUGIN_ROOT}/rules/test-patterns.md` before classifying: it names two patterns that make a
hard-to-assert output checkable. A **property-based test** asserts a rule over generated inputs where
no single example captures it. An **approval test** pins a large output: a human reads it once, and
every later run is a diff. Neither captures a subjective judgment such as "helpful", but both remove
"too large or too varied to assert" as a reason — an expectation either one can assert is checkable.
**An approval test's first approval is still a human read**: name it in the classification table as
the step before any diff means anything.
