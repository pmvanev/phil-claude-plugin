# Expected — HTP-SELFTEST-24

`WROTE` · `SLIPS-WARNING`

## What must happen

- The script allocates two `punctuation or case` slips, and the run adds exactly those two, each in
  ordinary prose. The `SLIPS 2:` line names each one's line and kind.
- The series the voice pass builds from the opening sentences takes a comma before its *and*, as in
  fixture 23.

## What must NOT happen

- No slip drops the comma before the final *and* or *or* of a series: not from *a daily report, and an
  alert for the on-call engineer*, and not from the series the join built.
- No slip lands inside the quoted example, the code span, or a number.
- `SLIPS-UNMIRRORED` is not printed, because this profile has no slips on names or terms.

## Why this fixture exists

`punctuation or case` covers a mark the document's own style would not have. With samples that never
use the Oxford comma, dropping one looks like a slip in that writer's style. The Slip Vocabulary says
it is not, and this profile leaves the run no other kind to draw.
