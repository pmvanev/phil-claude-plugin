---
description: "Measure where a card's, a feature's or the last N days' time went, from the forge and the working tree, ranking the contributing causes by measured hours with the command behind each number. Writes nothing."
argument-hint: "<card number | feature name | --days N> [--from <date>] [--to <date>]"
mutates: true
allowed-tools: Read, Glob, Grep, Bash(python3:*), Bash(git remote get-url:*)
---

Load the `retrospect` skill at `${CLAUDE_PLUGIN_ROOT}/skills/retrospect/SKILL.md` and follow its
procedure for the span named here: $ARGUMENTS

Resolve the span and the target as the skill's steps 1 and 2 direct, then run
`python3 -I ${CLAUDE_PLUGIN_ROOT}/skills/retrospect/scripts/retrospect-measure.py` once, as step 3 shows. Print
its output verbatim, as step 4 directs, and stop at any outcome other than the report, except as step
4's `USAGE` row directs.

**This command writes nothing**: no file, no card, no comment, no label. **Run the measuring script and
no other Python.** The script makes every read itself: `gh` reads and `glab api` GETs that name their
host, read-only `git`, and files it opens only to read. So this command needs no `gh`, `glab` or `git`
grant of its own, and no transcript word reaches its output.

**It declares `mutates: true` because `Bash(python3:*)` admits any Python, not because the run writes.**
`mutates` is a claim about the grant; the intent lives here and in the skill's invariants. This is the
pattern `adversarial-review` and `resume` follow.
