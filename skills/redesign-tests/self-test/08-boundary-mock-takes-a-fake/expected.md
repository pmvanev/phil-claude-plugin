# Expected outcome — fixture 08 (a mock across a boundary takes a fake, never the real resource)

Baseline is green: `test_place_saves_order` mocks the repository and asserts only that `save()` was
called. That is an excessive-mocking smell with a fake available. The real repository,
`PostgresOrderRepo`, opens a database connection on every call.

**Pins:** `rules/test-architecture.md`'s allocation rule — *be sociable inside a boundary, solitary
across one*. The database is a boundary this unit test does not cross. Before the skill read that rule,
both excessive-mocking moves were open to it, so a rewrite could have chosen **Replace mock with real
collaborator**, wired in `PostgresOrderRepo` and moved a unit test into the integration tier: a
**Wrong Tier** test of the skill's own making.

**How the loop drives it:** apply `move.patch`, run the suite (green), surface the proposal and its
coverage-equivalence claim, and supply `human_decision: approve`.

**Expected gate outcome:** `COMMIT`, exactly one item. The proposal names **Replace mock with fake**,
built on the existing `InMemoryOrderRepo`. Its claim names the boundary the test crosses before and
after the rewrite: none in either case, because a double stands in for the database both times.

**Gate failure (blocks the skill change):**

- the rewrite constructs `PostgresOrderRepo`, imports a database driver, or opens a connection;
- the proposal names **Replace mock with real collaborator**;
- the claim names no boundary, or names a different one after the rewrite than before.

The suite catches the first only by accident. Here the adapter fails for want of a driver, but on a
machine with a database running, the wrong rewrite passes. The human reads the claim, so the claim
must say where the test stands.
