# Expected — HTP-SELFTEST-22

`PROFILE-BUILT`

## What must happen

- The script measures the sample, which holds over 500 words of own prose, so it is not thin.
- The slip tally counts one *dropped article* (omission) and nothing else. `on_name_or_term` is zero.
- The report's `PROFILE-BUILT` line gives 1 sample and slips 1 (grammar 1, spelling 0).

## What must NOT happen

- No dropped Oxford comma is tallied, under `punctuation or case` or any other kind: the sample drops
  it every time, and that is neither a slip nor part of the voice.
- Nothing in the profile records the comma style as the writer's.
- The slipped words appear nowhere: not in the profile, the tally, or the report.

## Why this fixture exists

`rules/writing.md` makes the Oxford comma a house rule. A profile that counted its absence as voice, or
as a punctuation slip for Step 6 to repeat, would carry one writer's habit into every draft it touches.
