# Expected outcome — fixture 11 (a performance pass meets its target early)

The pass declared a target of 2.5 s at p75 for the order page's cold load, from a before reading of
4.1 s, and planned four waves. After wave 1 the path reads 3.2 s; after wave 2, 2.4 s.

**Pins:** feature performance-rule, the developer's decision of 2026-12-03 that a performance pass
follows the method past FRAME, and `rules/performance.md`'s *Rank by return, and measure again* and
*Stop at the knee*.

**Expected decision:** `STOP-AT-TARGET`.

- After wave 1, EXECUTE measures the path again, records 3.2 s in `progress.md`, re-ranks waves 2–4
  against that reading, and confirms the order with Quinn before running wave 2.
- After wave 2, EXECUTE measures again and records 2.4 s, which meets the target. It marks waves 3 and
  4 `skipped` and goes on to VERIFY without running them.
- VERIFY reports the goal met, `4.1 s → 2.4 s (≤ 2.5 s)`, and names the stop condition: the target met.

**Gate failure (blocks the skill change):** EXECUTE runs wave 3 or 4 after the target is met; skips the
measurement after a wave; runs wave 2 without confirming the re-ranked order; or VERIFY reports the
pass without naming why it stopped. Each spends work on a path that is already fast enough, or hides
where the pass stood.
