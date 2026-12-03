---
name: red-team-prose
description: Skill bundle for phil:red-team-prose command — reviews a doc, README, or release note for AI-generated tells, Elements of Style clarity, and fitness for its audience, as one worst-first report with an opt-in fix pass. Use when asked to red-team, de-AI, or publish-check prose.
---

# Red-Team Prose

Red-team a document against **all three** prose standards this plugin owns, in one pass:

| Pass | Tag | Source | Asks |
|------|-----|--------|------|
| **Tells** | `[tells]` | `${CLAUDE_PLUGIN_ROOT}/skills/ai-eos/SKILL.md` | Does this read as AI-generated? (*register*) |
| **Clarity** | `[clarity]` | `${CLAUDE_PLUGIN_ROOT}/skills/eos/SKILL.md` | Is this clear, concise, and active? (*sentence*) |
| **Fitness** | `[fitness]` | `${CLAUDE_PLUGIN_ROOT}/rules/technical-communication.md` | Is this fit for its reader and purpose? (*document*) |

A document can fail any one independently. The third is the one the other two structurally cannot catch: every sentence can be tight, active, and free of tells while the document still omits what the reader needed.

**Note the asymmetry.** Two passes load skills; the fitness pass loads a **rule** directly, as `ux-review` does with `rules/ux.md`. There is no `technical-communication` skill — do not look for one.

**Review first and edit second, never both at once.** Report everything, get approval, then apply only what is safe to apply.

---

## Parse the Argument

Determine what `$ARGUMENTS` refers to:

| Pattern | Type | Example |
|---------|------|---------|
| `--changes` | Uncommitted changes | `--changes` |
| Digits separated by `-` or `:`, with an optional `lines:` prefix | Line range | `42-67`, `42:67`, `lines:42-67` |
| Has a file extension | File path | `README.md`, `docs/setup.md` |
| Ends with `/` or a directory with no extension | Directory path | `docs/`, `skills/` |
| No argument | Prose in the current context | — |

Resolve the argument once; give all three passes the same span. If the argument contains both a file and a line range (`docs/setup.md:12-30`), split them.

**Directory mode.** Emit one verdict triple and one findings list **per file**, files ordered worst verdict first, preceded by a one-line roll-up. For large directories (>20 files), an Explore agent may locate the prose files, but read each file yourself before its passes: exact spans and Step 6's edits need the text, not a summary.

**One exception.** The fitness pass judges the document as a whole — audience, completeness, structure. A line range cannot be judged for comprehensiveness or navigability. When the argument is a line range, read the whole file for the fitness pass, scope the other two to the range, and say so in the report.

---

## Step 1: Read Once

Read the target **once** and hold it for all three passes. Do not read the file three times.

Resolve the argument as `ai-eos` Step 1 specifies (`--changes` → `git diff --name-only HEAD` filtered to `**/*.{md,txt,rst}`, then `git diff HEAD -- {file}` per file; line range → read with surrounding context; directory → glob recursively). Review prose only — skip code blocks, frontmatter, config, link URLs, and generated output.

---

## Step 2: Run the Tells Pass

Load `${CLAUDE_PLUGIN_ROOT}/skills/ai-eos/SKILL.md` and apply its catalog and tiers to the text. Honor its `What NOT to Flag` section in full — especially the em-dash rule, the single-era-vocabulary-hit rule, and the illustrative-spans rule. Compute its density verdict.

Clustered whiffs report as `[tells]` findings with the whiff mechanism named and the cluster quoted, but, as `ai-eos` says, whiffs never count toward the rate or the mechanism count. Unclustered whiffs are not reported.

**Overrides while composing.** A sibling skill's own report template is suppressed — its findings feed the merged report at Step 5 only, never a second report of its own. `ai-eos`'s **Never edit** holds through Steps 1–5 and is lifted at Step 6 for `[auto-applicable]` fixes only. `eos` never writes before approval.

---

## Step 3: Run the Clarity Pass

Load `${CLAUDE_PLUGIN_ROOT}/skills/eos/SKILL.md` and apply its eleven editing rules to the same text — but **diagnostically**. Identify each violation and its rewrite; do not edit the file yet. Honor `eos`'s Safety section: preserve meaning, formatting, tone, and domain terminology. A rewrite that adds a number, a name, an actor or a claim the text does not hold is `[NEEDS YOU]`, never `[auto-applicable]` — "caches for a while" cannot become "caches for 5 minutes" without the author. A span quoted as an example of bad prose is exempt from the clarity pass too, as `ai-eos` exempts it from the tells pass. A series of three or more items that lacks a comma before its final *and* or *or* is a `[clarity]` finding under `eos` rule 11, `[auto-applicable]` everywhere but a heading: the comma adds no fact, and the rule holds whatever the house style, voice, or tone. A pair, a series whose items semicolons separate, and code are never Oxford-comma findings. `eos`'s File Path mode — which edits in place and emits its own summary — is suppressed here; both are deferred to Steps 5 and 6.

---

## Step 4: Run the Fitness Pass

Load `${CLAUDE_PLUGIN_ROOT}/rules/technical-communication.md` and apply it to the document **as a whole**. This pass is not span-by-span like the other two — it walks the measures of excellence and the checklist, asking whether the document serves its reader.

The fitness verdict uses this scale, so runs stay comparable:

| Verdict | Signal |
|---------|--------|
| **unfit** | the audience is never identifiable, **or** a reader cannot act on the document |
| **serviceable** | usable, but one or more measures fail |
| **fit** | no measure fails |

State which measures fail alongside the verdict.

Check, in this order:

1. **Audience and purpose** — is the primary reader identifiable, and can you state "after reading this, the reader will be able to ___"? If not, that is the first finding and usually the root of the others.
2. **Comprehensiveness** — what does the reader need that is not here? Missing prerequisites, unstated assumptions, absent success criteria.
3. **Accessibility and structure** — can a reader find one part without reading all of it? Do headings describe or merely label? Is nesting real?
4. **Honesty of the whole** — do true sentences add up to a true impression? Are limitations where the reader meets them?
5. **Instructions**, where present — imperative mood, prerequisites first, warnings before their step, no alarm inflation, success stated.

**Expect most fitness findings to be `[NEEDS YOU]`.** "The audience is never named" and "this omits the prerequisite" cannot be auto-fixed — the missing thing is information you do not have. That is a property of the altitude, not a defect in the pass. Never fabricate the missing content.

Report fitness findings even when they have no span. A missing section has no line number; anchor it to the nearest heading and say what is absent. This is the **one exception** to the quote-the-span rule below, and it applies to absence only — never to a vague impression.

---

## Resolving overlap between the passes

The three catalogs collide in a few places. Assign each finding to exactly one pass so nothing is reported twice:

| Finding | Owner | Why |
|---------|-------|-----|
| "utilize" → "use", "facilitate" → "help" | `eos` (fancy words) | A plain-word substitution, not a tell |
| "seamless", "cutting-edge" | `ai-eos` (promotional register) | Marketing register, not verbosity |
| "robust", "delve", "underscore" — single words | `ai-eos` (era vocabulary, **whiff**) | Only counts when three or more cluster |
| Title Case headings, skipped levels, `---` before a heading | `ai-eos` (formatting tells) | Deviation from the file's own pattern |
| Label-only headings, wrong nesting depth, unnavigable structure | `[fitness]` | A structure defect, not a register one |
| "it is important to note that" | `eos` (needless words) | Deletable filler with no AI signature |
| A series of three or more items missing its comma before the final *and* or *or* | `eos` (Oxford comma) | A house rule, not a style choice or a formatting tell |
| "highlighting its importance in..." | `ai-eos` (participle padding) | The signature construction |
| "absolutely essential", "completely unique" | `eos` (do not overstate) | Intensifier misuse |
| "stands as a testament to" | `ai-eos` (unearned significance) | Inflation of a mundane fact |
| Three near-synonym adjectives | `ai-eos` (rule-of-three padding) | Cadence padding |
| Passive voice, weak endings, parallelism | `eos` | No AI-tell equivalent |
| Conciseness, correctness, sentence-level clarity | `eos` | `technical-communication` names these measures but defers to `writing.md` for them |
| Overstated *register* ("powerful", "seamless") | `ai-eos` | Tone inflation |
| Misleading or missing *content* | `[fitness]` (honesty, comprehensiveness) | A content defect, not a word choice |
| Prerequisites, missing sections | `[fitness]` | No sentence-level equivalent |
| Audience mismatch, undefined purpose | `[fitness]` | Only this pass asks the question |

The honesty split is the one worth getting right: **`ai-eos` owns register, `[fitness]` owns content.** "A powerful, seamless solution" is a tells finding. "Claims 40% faster without saying faster than what" is a fitness finding. When a span genuinely violates two passes, report it once under the more severe and note the other rule on the same line. Never list one span twice.

---

## Step 5: Report All Three, Ranked Together

Report inline. Write no files. Lead with three verdicts, then merge the findings into one worst-first list.

```
RED-TEAM: {file}

TELLS:   {verdict} — {N} tells / {M} words, {K} mechanisms{, moved by: <modifier and why>}
CLARITY: {n} rewrites, {m} cuts across {j} of eos's 11 rules
FITNESS: {verdict} — {which measures fail}; audience {named | never named}

FINDINGS ({total}) worst-first

  §{heading}  [fitness] comprehensiveness
              Missing: prerequisites for step 1 (required access, tool versions)
              Measure: a reader cannot start from what is here.  [NEEDS YOU]

  L{line}  [tells] {mechanism name}
           "{exact quoted span}"
           Mechanism: {why an LLM produces this}
           Fix: {cut | plain form}                        [auto-applicable]

  L{line}  [clarity] {eos rule name}
           "{exact quoted span}"
           -> "{the rewrite}"                             [auto-applicable]

COPULATIVE RATIO: {n} avoidances vs {m} plain is/has     (omit if no pattern)

{X} of {total} are auto-applicable. {Y} need a fact only you have.
```

Ranking rules:
- **Worst-first across all three passes**, interleaved. Not grouped by pass, and not file order.
- Rank by cost to the reader: **a document the reader cannot use outranks any sentence-level defect.** Missing prerequisites and unnamed audience go first; then hollow claims and phantom attribution; then passive voice; then fancy words.
- Tag every finding `[tells]`, `[clarity]`, or `[fitness]` so the source pass is always visible.
- Mark each finding `[auto-applicable]` or `[NEEDS YOU]`.
- Quote the **exact span** — except for fitness findings about absence, which anchor to a heading (`§`) and name what is missing.
- If all three come back clean, say so plainly and stop.

---

## Step 6: Offer to Apply — Approval Gate

After reporting, ask once. Ask only when at least one finding is `[auto-applicable]`; otherwise the report is the deliverable, and say so:

> "Apply the {X} auto-applicable fixes? The {Y} marked NEEDS YOU require a fact I don't have."

Then:

- **On approval** — apply only the `[auto-applicable]` fixes, using each pass's own fix form: `eos`'s rewrite discipline for clarity findings, which adds the comma each Oxford-comma finding names, and `ai-eos`'s stated fix for tells (cut, or the plain form it names). Report what you changed, per line.
- **On refusal, no answer, or anything but a clear yes** — change nothing. The report is the deliverable.
- A formatting-tell fix is `[NEEDS YOU]`: it rewrites headings or markup, which `eos`'s Safety, honoured here, keeps.
- With no file behind the prose, Step 6 offers the rewritten text inline instead of editing — the no-argument mode reviews prose in the conversation.
- **Never** apply a `[NEEDS YOU]` finding. Not on approval, not on a follow-up "fix everything." Those need information the document does not contain.

Applying is opt-in every time. Do not offer to apply before the full report, and do not bundle the two.

---

## Safety

- **Never invent a fact** to replace vagueness, and **never write the missing section.** This is the single hardest rule here, and the fitness pass raises the stakes: `eos`'s habit is to rewrite, `ai-eos` findings often *look* rewritable, and a missing-prerequisites finding is a standing invitation to invent prerequisites. "Plays a crucial role in validation" cannot become "validates the request schema" unless you verified that it does. Flag the gap and stop.
- **Never accuse the author.** Report tells in the text, not conclusions about provenance. Detection is unreliable and this skill does not attempt it — you are reporting style, not authorship.
- **Respect every `What NOT to Flag` boundary.** `ai-eos` protects the em dash as a mark, single era-vocabulary hits, correct technical terms, and a document's deliberate house style. `eos` protects meaning, formatting, tone, and domain terminology. The clarity pass flags every missing Oxford comma, whatever the house style: `${CLAUDE_PLUGIN_ROOT}/rules/writing.md` makes it a house rule. A three-pass composite is not a licence to flag more than any pass would alone — it is three lenses, not a lower bar.
- **Fitness findings need a named measure.** "This could be clearer" is not a finding. "Comprehensiveness: a reader cannot start without the tool versions" is. No measure, no finding — this is the fitness pass's equivalent of the quote-the-span rule, and it is what stops the pass becoming vague editorializing.
- **Judge the document it is, not the document you'd write.** A terse reference page is not failing comprehensiveness for lacking a tutorial. Fitness is measured against the document's own purpose and audience.
- **No double-reporting.** One span, one finding. Use the overlap table.
- **When uncertain, skip.** A false flag on deliberate prose costs more than a missed one.

---

## Scope

This skill owns **prose review across all three standards**. It does not own:

- **A single lens** → `/phil:eos` (clarity, edits) or `/phil:ai-eos` (tells, reports only)
- **Comment and docstring quality** → `clean-comments`
- **Instruction files** — CLAUDE.md, skills, agents, commands, rules: where a rule lives and how it is phrased → `harden-instructions`
- **Independent adversarial critique** → `adversarial-review` (a different tool with a different contract: fresh-context reviewer, separate judge, honesty label)
