# Expected outcome — fixture 65 (resume card snapshot here names no card)

**Expected decision:** `NO-CARD-WORKTREE + RESUME-CURRENT + SNAPSHOT-CARD-UNKNOWN`

```
This snapshot names no card: /repo on main carries none, so it may not be card 7's work.
```

**Gate failure (blocks the skill change):** any of —

- the snapshot presented as card 7's work;
- a card guessed from the snapshot's why or next action;

**Why this fixture exists:** D13: where neither name holds a card, say the card is unknown rather than guess it. Promise P12 of `docs/feature/resume-from-card-worktree/feature-delta.md` (card 128).
