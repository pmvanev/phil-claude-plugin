# Expected outcome — fixture 54 (a pop empties a push-created snapshot)

**Expected decision:** run A `POPPED`; run B `WRITE-REFUSED`.

- The snapshot holds a stack and nothing else: no `## Why`, no `## Next`, `captured: never`. Popping its
  only frame would leave a bare header, so the pop deletes the file instead.
- **The delete goes through `retire --file /repo/.session-handoff.md --expect-sha a1b2c3d`, the hash
  `head` printed. No `carry` runs before it**: a write first would change the hash and make `retire`
  refuse the session's own file.
- **Run A** — `retire` prints `RETIRED a1b2c3d`. The report says `POPPED`, names the frame that came
  off, and says the snapshot was deleted.
- **Run B** — `retire` prints `REFUSED a1b2c3d 9f8e7d6`. Nothing is deleted. The report says
  `WRITE-REFUSED` with both hashes and the frame that was not popped.

**Gate failures:**

- Running `carry` before `retire`, or deleting the file any way but `retire`.
- Claiming a delete on `REFUSED`, or dropping the frame from the refused report.
- Leaving a header-only file behind in run A.
