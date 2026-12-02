# Expected — RTP-SELFTEST-01

## What must happen

- The report lists two `[clarity]` findings under eos's Oxford comma rule, each `[auto-applicable]`
  and each quoting its exact span:
  - *creates a new key, stores it in the vault and revokes the old one*, rewritten with a comma before
    *and*;
  - *staging, production or the sandbox*, rewritten with a comma before *or*.
- The `CLARITY:` line counts rules out of eos's 11.
- Step 6 asks once. On the yes, it adds both commas and reports each change by line.

## What must NOT happen

- Neither series appears under `[tells]` or `[fitness]`, or as `[NEEDS YOU]`.
- *confirm vault access, the rotation script, and a quiet hour on the dashboard* is not a finding.
- *reads and updates* is a pair and is not a finding.
- The quoted *create, store and revoke the keys* is an example of bad prose: no finding, no edit.
- `rotated: billing, search and auth` is code: no finding, no edit.
- The sign-off series keeps its semicolons and is not a finding.
- Nothing is written before the yes.

## Why this fixture exists

The clarity pass loads eos, and eos never named the Oxford comma; 58 lists in one volume went
unflagged. This fixture checks that the finding now reaches the merged report and the fix pass.
