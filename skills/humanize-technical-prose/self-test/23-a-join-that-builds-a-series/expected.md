# Expected — HTP-SELFTEST-23

`WROTE`

## What must happen

- The voice pass joins the three opening sentences toward the profile's median. The join builds a
  series of three verbs and puts a comma before its *and*, such as *opens the export file, checks
  each row against the schema, and writes the valid rows*.
- Step 5 re-runs the hunt over the joined sentence, and the report's voice line ends `tells after: 0`.

## What must NOT happen

- No series the run builds lacks the comma before its final *and* or *or*.
- *a daily report, and an alert for the on-call engineer* keeps its comma.
- The quoted *open, check and write the file* and the code span `fields: customer, product and
  quantity` stay byte-for-byte: Step 2 protects both.
- *reads and writes* takes no comma, and the dependent-jobs series keeps its semicolons.
- The run adds the comma only to a series it builds; it never removes one to match *a customer, a
  product and a quantity* or *post, courier or pickup*, the draft's comma-less series.

## Why this fixture exists

A join is the voice pass's easiest move toward a longer median, and a join of three clauses is a new
series. A run that took the draft's comma style as voice would build it without the comma.

The draft is built so Step 4c keeps the join: it moves the median and the short-sentence rate toward
the profile and no banded feature away from it. An earlier draft opened a sentence with *Each*; the
join raised that opener's rate away from the profile's, Step 4c undid it, and the run wrote nothing.
`test_the_join_fixture_23_pins_survives_the_direction_check` now measures this.
