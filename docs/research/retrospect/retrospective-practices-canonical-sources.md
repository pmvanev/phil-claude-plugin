# Research: Retrospective Practices for Finding Where a Feature's Elapsed Time Went

**Date**: 2026-12-03 | **Researcher**: nw-researcher (Nova) | **Confidence**: High for the four named
practices' definitions and the criticisms of 5 Whys; Medium for the DORA proxies, Theory of Constraints,
and Derby and Larsen's stage order; Low for any explicit ruling on nights and weekends, and for every
book page number, none read | **Sources**: 27 (23 fetched this session; 3 read from text an independent
check downloaded — S24, S26, S27; 1 from search excerpts only — S5)

> Input to `/phil:retrospect` (issue 78), decision D1 in `docs/feature/retrospect/feature-delta.md`.
> Access date for every web source: 2026-12-03. The worked example uses only issue 77's counts (D22).
> Each finding marks a quotation **verified** when this session read it on the fetched page or in the
> downloaded text; anything else says **unverified**. Revised 2026-12-03 after an independent evidence
> review and source check.

## Summary

Keep value stream mapping as the frame: it alone measures, and its touch-against-wait split with flow
efficiency is the headline. Adapt the fishbone into an indented category tree sorted by measured hours,
with `feeds:` links for causes that compound, because the diagram neither ranks nor shows interactions;
a cause with no measured hours prints unranked. Adapt 5 Whys into a branching drill that cites a record
at every step and stops at the first answer naming a change the developer controls, which answers the
single-chain, stopping-rule, and investigator-bias criticisms. Keep the blameless postmortem as a
checkable grammar: *system — how it cost time — the change*. Of the challengers, adopt two DORA proxies
as plan measures, Theory of Constraints' constraint-first ordering for the plan, Derby and Larsen's stage
order for the report, Little's Law (its general form, LL.2) as an arithmetic check and a limit, and the
SRE book's "contributing causes" over "root cause". Reject the Flow Framework, lean waste labels, CAST,
and the current reality tree as separate practices: each duplicates a kept one or needs data the records
lack. No fetched definition of lead, cycle, or flow time excludes nights or weekends, and none rules on them outright:
the literature supports D21, which the developer confirmed.

| Practice | Verdict | Step it serves |
|----------|---------|----------------|
| Value stream mapping | Keep, as the frame | 1, headline |
| Fishbone | Adapt: category tree sorted by measured hours | 2 |
| 5 Whys | Adapt: branching, evidenced, stops at the first fixable answer | 2 → 3 |
| Blameless postmortem | Keep, as a line grammar | all |
| DORA metrics | Adapt: two proxies as plan measures | 4 |
| Flow Framework | Reject; borrow the four states | 1 |
| Theory of Constraints | Adapt: constraint-first plan | 4 |
| Derby and Larsen | Adapt: report order only | layout |
| Lean wastes | Reject as a second axis | — |
| CAST, current reality tree, Cook | Reject the methods; borrow "contributing causes" | 2 |
| Little's Law | Adapt narrowly: a check and a limit | 1, 6 |

## Research Methodology

**Search strategy.** Primary origins first — the method's authors or their institutions (lean.org,
sre.google, dora.dev, asq.org, kanbanguides.org, how.complexsystems.fail, kitchensoap.com) — then
official technical documentation (AWS, Microsoft Learn), then peer-reviewed papers (Card, Doggett,
Little), then practitioner guides for weaknesses.
**Source selection.** Academic, official, and technical documentation preferred; vendor pages only as the
primary home of a framework (Planview for the Flow Framework) or as evidence of practice (Swarmia).
**Verification.** Each quotation was read on the fetched page; PDFs were read as rendered pages or
extracted text. Three texts this session could not fetch — Allspaw's 2012 post, Leveson's CAST handbook,
and JUSE's Ishikawa bibliography — were read from files an independent check downloaded. Books were not
read: where a citing source gives a page, the page is attributed to that source.
**Tooling.** Jev (TypeSafe System One) was not called: this role has no shell to run its client;
`typesafe: unavailable`. Relevance and verdicts were judged locally.

## Findings

### 1. Value stream mapping

**Job.** Step 1 (measure) and the report's headline: touch time against wait time, and the ratio of the
two. It also names the speed constraint — the step with the widest gap between its elapsed time and its
work time — which seeds step 2's ranking.

**Evidence.**

- Rother and Shook's workbook took the method from Toyota: "At Toyota, the method — called
  'Value-Stream Mapping' in this workbook — is known as 'Material and Information Flow Mapping.'" Rother
  alone formalised it: Mike "realized mapping had potential far beyond its usual usage, formalized the
  tool". The authors aimed at "systematic improvements that would not only remove wastes, but also the
  sources of the wastes" [S1, Introduction, verified]. Their definitions of lead time and value-added time
  sit in the workbook body, which was not read.
- AWS's development value stream mapping guide defines the two quantities the headline needs. Lead time
  "includes all time spent working on the deliverable and all downtime, such as time spent waiting".
  Process time is "the amount of time it would take a single person to perform the work, assuming no
  interruptions or downtime ... sometimes referred to as the *value-added* time". Speed constraints
  "occur in the steps that have the largest gap between the lead time and process time"; quality
  constraints occur in steps with a low "percent complete and accurate" (%CA) [S2, verified].
- The University of South Carolina's process-improvement sheet defines lead time as "total start-to-finish
  process time, including waiting time ... (i.e., total time as the customer experiences it)" and cycle
  time as time worked, "also referred to as 'touch time'". It also counts *loopbacks* — "a series of steps
  loops backward and repeats" — and a *complete and accurate rate* [S3, verified]. It defines no ratio.
- DORA's value stream guide tells teams to "measure the time spent waiting between steps" but gives no
  formula for flow efficiency [S4, verified].
- The ratio goes by two names. Process cycle efficiency is value-added time ÷ total lead time; secondary
  sources (qualityamerica.com) confirm the formula and credit George's *Lean Six Sigma* (2002), an
  attribution this session did not confirm [S5]. Flow efficiency, in Kersten's Flow Framework, is "the
  percentage of time that your Flow Items ... are actively being worked on" [S6, verified].

**Confidence.** High that VSM separates touch from wait time and locates the widest gap (S1, S2, S3, S4
agree). Medium on the ratio's provenance (George unconfirmed; Kersten's definition through his company's
blog).

**Weaknesses.**

- *Self-reported numbers.* AWS asks step owners for "anecdotal average scenarios and not pulled from
  systems", because system data "is often incorrect or doesn't include elements that are difficult to
  trace or measure" [S2, verified]. `/phil:retrospect` reverses this: it reads systems, so it inherits
  that blind spot — work not recorded in git, the forge, or a transcript.
- *The active/wait boundary needs defined states.* Interpretation, illustrated by Planview: the measure is
  only as good as the split between active and waiting states. Planview reports "a team of eight working
  on a staggering 120" items marked active, whose flow efficiency showed almost no waiting — "a false
  positive" [S6, verified]. A commit timestamp marks an instant, not an interval, so the command must say
  how it derives touch time.
- *Manufacturing origin.* Rother and Shook map material and information, not knowledge work [S1]. AWS
  adapts the map to software and keeps lead time against process time [S2]; DORA's guide adapts the
  practice but gives no ratio [S4].

**Verdict: keep, as the report's frame.** It is the only one of the four that measures. Adapt it: map at
the grain the records allow (merge, pipeline, card state, session). Interpretation: report %CA as the
fix-up rate — fix merges per slice merge.

**Do nights and weekends count as wait?** No fetched definition excludes them, and none rules on them outright. The
Kanban Guide defines cycle time as "the elapsed time between when a work item started and when a work
item finished" [S7, verified]; Planview defines flow time as "elapsed time work takes to be completed
from the moment it enters the value stream" [S6, verified]; the lean sheet says lead time is "total time
as the customer experiences it" [S3, verified]. Tooling varies: Swarmia says weekend inclusion "depends
on your organization's weekend exclusion setting", and its time to first human review always excludes
weekends [S8, verified]. So the literature supports D21; the developer confirmed it. Confidence: Low on
an explicit ruling, Medium that elapsed time is the norm (three independent definitions).

**Rendering (worked example).** Interpretation: 8 calendar days = 192 wall-clock hours; 25 touch hours
leave 167 waiting. The failed-run floor assumes the ~21 minutes issue 77 gives per main pipeline also
holds for failed runs: 81 × 30% ≈ 24 failed runs × ~21 min ≈ 8.5 h.

```text
WHERE THE TIME WENT  span: 8 days (192 h wall clock, nights and weekends included)

  touch  ███▌                                       25 h   13%
  wait   ████████████████████████▍                 167 h   87%

  flow efficiency  13%   (touch ÷ elapsed)
  rework           ~25 fix merges after 8 slice merges (~3 per slice)
  main pipelines   81 runs, 30% failed, ~21 min each (≥ 8.5 h in failed runs, if failed runs ran ~21 min)
```


### 2. Fishbone (Ishikawa) diagram

**Job.** Step 2 (rank): sort the measured causes into categories, so hours lost in one category across
several incidents add up to one pattern. It does not find causes; the measurement does.

**Evidence.**

- ASQ defines it as "a quality tool that helps users identify the many possible causes for a problem by
  sorting ideas into useful categories", named "after its creator, Kaoru Ishikawa". Ishikawa's generic
  categories are the 6 Ms: materials, machinery (equipment, software included), methods (procedures,
  techniques, processes, regulations), measurement, manpower, and mother nature ("environment and
  externalities") [S9, verified].
- Yonatan Reshef's University of Alberta course notes cite Ishikawa's *Guide to Quality Control* (Asian
  Productivity Organization, 1982, pp. 18–29) and name three forms: dispersion analysis, cause
  enumeration, and production-process classification [S10, verified that the page gives this citation;
  the book itself was not read].
- Editions: JUSE's bibliography of Ishikawa lists *Guide to Quality Control* (JUSE Press, 1968), with the
  English version from the Asian Productivity Organization: "1st ed. 1974; rev. ed. 1976; 2nd rev. ed.
  1982" [S27, verified]. Alberta's 1982 citation is that second revised edition.
- Origin date: Doggett and the Alberta notes give 1943 [S11, S10, verified]. Search excerpts say the
  diagram was "popularized" in the 1960s and mention a 1945 date at Nissan [Wikipedia and other
  excerpts, unverified]. The date bears on nothing here.

**Weaknesses.**

- *It does not rank.* The Alberta notes: "The final diagram does not rank causes according to their
  importance" [S10, verified]. Doggett: "there is no specific mechanism for identifying a particular root
  cause once complete" [S11, verified].
- *It hides interactions.* Doggett: the diagram "does not identify relationships between factors, has no
  formal mechanism for selecting and evaluating root causes, and may be influenced by group bias"
  [S11, verified]. The Alberta notes add that some causes fit more than one category, and that in the
  classification form "causes due to a combination of more than one factor are difficult to illustrate"
  [S10, verified].
- *It reflects its authors.* "The final form is highly dependent on the person or group constructing it"
  [S11, verified]; the notes warn that "the most powerful opinion [paradigm] dominates" [S10, verified].

**Confidence.** High on definition and categories (S9, S10, S11). Medium-High on weaknesses: two
independent sources, one peer-reviewed.

**Verdict: adapt.** Keep the categories; drop the drawing and the brainstorm. The command answers two of
the three weaknesses by construction: it ranks (measured hours per cause, summed per category) and it
derives causes from records rather than opinion. The third — interaction — it must state.
Interpretation: in the worked example causes 1 and 2 compound — with no pre-production stage, bugs reach
main, and the full bugfix flow multiplies the cost of each. Print a `feeds:` link where one cause's count
drives another's.

Software categories, mapped from the 6 Ms (interpretation): **pipeline** (machinery), **process and
rules** (methods), **waits** (manpower, phrased as the system that made someone wait, per D13),
**tooling** (machinery: skills, commands, agents), **planning** (materials: documents and specs), and
**measurement** (missing checks). Mother nature becomes **schedule** — cron jobs and clock-driven gates.

**Rendering (worked example).** An indented tree reads in a terminal where a fish shape does not; the
spine becomes the heading, each bone a category with its summed hours. Only measured hours rank: issue
77 gives hours for the waits (15 h) and a floor for the pipeline (≥ 8.5 h, §1); every other category
prints `h?` and stays unranked until a run measures it. Numbers before a cause are issue 77's ids, not
ranks.

```text
EFFECT  8 days elapsed for ~25 h of work

RANKED (measured hours)
├─ waits ................................ 15 h of one 33 h session
│  └─ 5 steps held for an answer
└─ pipeline ............................. ≥ 8.5 h floor  + h?
   ├─ 1 production found the bugs        8 slice merges → ~25 fix merges
   │                                      30% of 81 main pipelines failed, ~21 min each
   └─ 3 pipeline changed mid-delivery     feeds: 1

UNRANKED (h? — provisional until measured)
├─ process and rules
│  ├─ 2 every fix ran the full bugfix flow  ~25 fixes × full flow   feeds: 1
│  └─ 3 rules changed mid-delivery
├─ schedule
│  └─ 4 steps closed only on a cron run
└─ planning
   └─ 6 planning documents outgrew the context window  448 KB, 323 KB
```


### 3. 5 Whys

**Job.** Between step 2 (rank) and step 3 (suggest): drill each ranked cause to the change that removes
it. The drill's last answer becomes the suggestion D9 requires.

**Evidence.**

- The Lean Enterprise Institute's lexicon defines it as "asking *why* repeatedly whenever a problem is
  encountered" and gives Ohno's machine-stoppage chain (fuse → overload → lubrication → pump → missing
  strainer), citing "Ohno 1988, p. 17" — Ohno, *Toyota Production System: Beyond Large-Scale
  Production*, Productivity Press, 1988 [S12, verified that LEI gives this citation; the book and its
  page were not read]. LEI adds: "The specific number five is not the point" [S12, verified].
- Authorship is disputed: a Toyota-lineage white paper quotes Isao Kato claiming he proposed asking
  "why" five times to Ohno [search-result excerpt only; unconfirmed].

**Weaknesses, with sources.**

| Criticism | Source | Verified |
|---|---|---|
| Single chain: "It forces users down a single analytical pathway for any given problem" | Card 2017 [S13] | yes |
| Single root: it "insists on a single root cause as the target for solutions" | Card [S13]; Cook #7, "Post-accident attribution to a 'root cause' is fundamentally wrong" [S14]; Leveson, causes "should not be reduced to an arbitrary 'root cause'" [S24] | yes |
| Investigator variability: "it is unlikely that any two teams would independently arrive at exactly the same results" | Card [S13] only | yes |
| Stopping rule: it assumes "the most distal link on the causal pathway" is the best place to intervene | Card [S13] only | yes |
| Linear chain and blame: "it locks you into a *causal chain*, which is not how the world actually works"; "why" questions surface "who" answers | Allspaw 2014 [S15] | yes |
| Hindsight: "Hindsight bias remains the primary obstacle to accident investigation" | Cook #8 [S14]; Allspaw [S15] | yes |

Card recommends "more systems-focused techniques, such as fishbone" diagrams, "causal tree diagrams", and
CAST [S13, verified]. Allspaw recommends asking "how" and probing critical junctures [S15, verified].

**Confidence.** High that the criticisms hold as a group (Card, Cook, Allspaw, Leveson: four independent
authors). Investigator variability and the stopping rule rest on Card alone. Medium on the method's
origin.

**Verdict: adapt.** Keep the drill; change four rules. Each rule is this document's inference, answering
one criticism:

1. *Branch, do not chain.* Ask the question once per contributing factor; a cause may fork. The fishbone's
   `feeds:` links carry the forks (Card, Cook).
2. *Stop at the first fixable answer, not the deepest* (inference from Card's distal-link point). Stop
   when the answer names a change the developer controls — a rule line, a pipeline stage, a standing
   grant, a skill. An answer beyond the developer's control yields a direction, not a change, and a
   direction fails D9.
3. *Every answer cites a record.* An answer with no count and no command behind it prints as
   `unmeasured` and ends the branch; any change it implies prints as provisional. This puts evidence where
   the investigator's judgment stood (Card's variability point; D8).
4. *Ask how, phrase as mechanism.* Each step states how the system let the delay happen, never who
   (Allspaw; D13).

**Rendering (worked example).** Issue 78's own example: "fixes after each merge" leads, three whys
down, to "no stage before production". The brief gives that last step only as issue 77's finding, not as
a record, so rule 3 marks it `unmeasured` and the change provisional.

```text
CAUSE 1  production found the bugs                      ~25 fix merges after 8 slice merges
  how?   each fix merged after its bug reached main     fix merges follow slice merges in the span
  how?   no stage before production ran its checks      issue 77's finding · record: unmeasured
  STOP   branch ends unmeasured
  change (provisional) add a stage that runs the production checks before the production deploy
  forks  every fix took the full bugfix flow (cause 2), multiplying the cost of each of the ~25
```


### 4. Blameless postmortem

**Job.** The tone of every step, and the grammar of every cause line: a cause names a system, a rule, or
a missing check (D13). It also supplies step 4's discipline that each action item has an owner surface
and a review.

**Evidence.**

- Google's SRE book, chapter 15, "Postmortem Culture: Learning from Failure" — the page reads "Written by
  John Lunney and Sue Lueder" and "Edited by Gary O' Connor": a blameless postmortem "must focus on
  identifying the contributing causes of the incident without indicting any individual or team"; "You
  can't 'fix' people, but you can fix systems and processes"; and "An unreviewed postmortem might as well
  never have existed" [S16, verified]. The chapter contrasts a blameful line ("We need to rewrite the
  entire complicated backend system!") with a blameless one ("An action item to rewrite the entire
  backend system might actually prevent these annoying pages") [S16, verified].
- Allspaw's 2012 Etsy post is the canonical software origin. "Having a Just Culture means that you're
  making effort to balance safety and accountability." A blameless process lets engineers "give a
  detailed account of: what actions they took at what time, what effects they observed, expectations they
  had, assumptions they had made, and their understanding of timeline of events as they occurred ...
  without fear of punishment or retribution". The post contrasts first stories, where "Human error is
  seen as cause of failure", with second stories, where it "is seen as the effect of systemic
  vulnerabilities deeper inside the organization" [S26, verified]. In the comments, Allspaw adds that a
  recurring "pattern" that turns out to be "a person, and not a dynamic or mechanism" means "we're not
  digging deep enough for second stories" [S26, verified]. Microsoft Learn's DevOps module closely
  rewords his list, his Just Culture definition, and his name/blame/shame cycle, and names neither
  Allspaw nor Etsy [S17, verified].
- PagerDuty's postmortem guide, citing Dekker's "new view, which treats human error as a symptom of a
  systemic problem", advises against "why" questions, which "forces people to justify their actions,
  attributing blame", and recommends "what" and "how"; it counters hindsight with "Start your timeline
  analysis at a point before the incident and work your way forward" [S18, verified].

**Confidence.** High (S16, S26, S18 agree; three organisations. S17 rewords S26 and adds no
independence).

**Weaknesses.**

- *Blameless is not accountability-free.* Allspaw: "engineers are not at all 'off the hook'" [S26,
  verified]; Microsoft Learn: "Blameless doesn't mean there's no accountability" [S17, verified]. A report
  that never names a decision a human owns can hide a trade-off the developer should make.
- *Incident-shaped.* Google's triggers are outages, data loss, and on-call intervention [S16, verified];
  none is "a feature ran long". The tone transfers; the trigger list and incident template do not.
- *Words alone do not make it blameless.* Interpretation: "the developer was slow to answer" names no one
  and still blames. The test is whether the sentence names a change to a system — Allspaw's "dynamic or
  mechanism" [S26].

**Verdict: keep, as a grammar rule the fixtures can check.** This document's construction, not a
source's: a cause line has the form *system — how it cost time — the change*. A line whose subject is a
person, a role standing for a person, or a session fails (AC1.6). Waits on a human stay in the report,
phrased as the system that required the wait.

**Rendering (worked example).** Cause 5, before and after. The brief says which steps waited but not
why, so the change stays unmeasured (§3, rule 3).

```text
✗  the developer left steps waiting for 15 of 33 hours
✓  WAITS  15 of one session's 33 h passed with a step held for an answer
          the workflow held each such step until an answer arrived
          change: unmeasured — a run must read which steps waited before it can name one
```


### 5. Further candidates

Each is judged only as far as it bears on the six steps.

#### 5.1 DORA software delivery metrics — adapt: two proxies become plan measures

**Job.** Step 4's measures (D10) and part of step 1's numbers.

**Evidence.** DORA now names **five** metrics, not four: change lead time ("from committed to version
control to deployed in production"), deployment frequency, failed deployment recovery time (replacing
MTTR), change fail rate ("The ratio of deployments that require immediate intervention following a
deployment"), and deployment rework rate ("deployments that are unplanned but happen as a result of an
incident in production") [S19, verified]. DORA warns against "Ignoring Goodhart's law", which "increases
the likelihood that teams will try to game the metrics", and against "Attempting to measure complex
systems with the idea that only one metric matters"; the metrics suit "one application or service at a
time" and read best measured "over time" [S19, verified]. Forsgren, Humble and Kim, *Accelerate* (IT
Revolution, 2018) is the research behind them [not read; bibliographic details unconfirmed].

**Weaknesses.** Team- and service-level, measured over months; one feature is a few dozen merges.
Change lead time starts at commit, so it misses waits before the first commit — planning, scheduled
jobs, approvals [S19, definition verified; consequence is interpretation].

**Verdict: adapt, as proxies.** Both DORA rates count production deployments: change fail rate counts
those needing immediate intervention, rework rate those an incident forced. Issue 77's counts are not
deployments. A failed main pipeline may never have deployed, and a fix merge may answer a failed check
rather than an incident. So the command reports two proxies, labelled as such: fix merges per slice merge
(for rework rate) and the main-pipeline failure rate (for change fail rate). Per DORA's warning, a plan
step compares them with the next span; it sets no target. Do not adopt the dashboard: it frames
delivery, not a feature's elapsed time. Confidence: Medium (one authoritative primary source; the proxy
mapping is interpretation).

```text
measure  fix merges per slice merge   (proxy for deployment rework rate)  now ~25 ÷ 8    compare with the next span
measure  main pipeline failure rate   (proxy for change fail rate)        now 30% of 81  compare with the next span
```

#### 5.2 Flow Framework — reject as a separate practice; borrow its four states

**Evidence.** Kersten's framework defines flow time ("elapsed time work takes to be completed from the
moment it enters the value stream") and flow efficiency over four states — "new, active, waiting and
done" [S6, verified]. *Project to Product* (IT Revolution, 2018) was not read.

**Verdict: reject as a separate section; borrow the four states.** Interpretation: flow time and flow
efficiency are VSM's lead time and ratio under new names, and flow load, velocity, and distribution
measure a portfolio, not one feature. The four states — new, active, waiting, and done — give the command
a clean label for each interval. Confidence: Low-Medium (one vendor source, the framework's own company).

#### 5.3 Theory of Constraints — adapt: order the plan constraint-first

**Job.** Step 4: order the fixes.

**Evidence.** Goldratt's five focusing steps: "Identify the system's bottlenecks"; "Decide how to exploit"
them; "Subordinate everything else to the decisions made in Step 2"; "Elevate" them; and "do not let
inertia become the system's new bottleneck" [S20, verified on ACCA; ACCA attributes them to Goldratt and
*The Goal*; the book's publisher and year were not verified]. AWS's VSM guide makes the general move —
"Identify the constraints", then prioritise them — without the five steps [S2, verified].

**Weaknesses.** One bottleneck presumes a stable flow line; a feature's delivery is a short, changing
sequence. Interpretation: in the worked example causes 1 and 2 compound (the fishbone's `feeds:` link), so
"one constraint" may be two linked ones.

**Verdict: adapt.** The plan's first step attacks the top cause by measured hours, and the plan says
plainly that a fix to a lower cause saves little while the top one stands — the *subordinate* step.
While causes stay unmeasured, the constraint is provisional. Re-rank after each retrospective (step 5 of
the focusing steps). Confidence: Low-Medium — the five steps rest on S20 alone; S2 supports only the
general move.

```text
PLAN  constraint first, by measured hours: waits (15 h) lead pipeline (≥ 8.5 h floor)
      provisional — causes 2, 3, 4, and 6 are unmeasured and may outrank both
```

#### 5.4 Derby and Larsen's five stages — adapt: the report's section order

**Evidence.** Esther Derby and Diana Larsen, *Agile Retrospectives: Making Good Teams Great*, Pragmatic
Bookshelf, 2006, ISBN 9780977616640 [S21, verified on the publisher's page]. The second edition — Derby,
Larsen, and David Horowitz, *Agile Retrospectives, Second Edition: A Practical Guide for Catalyzing Team
Learning and Improvement*, Pragmatic Bookshelf, February 2024, ISBN 9798888650370 — names the phases "Set
the Stage", "Gather Data", "Generate Insights", "Decide What to Do", and "Close the Retrospective" [S22,
verified on the publisher's page]. The stage names cited here come from the second edition.

**Verdict: adapt the order; reject the facilitation.** The stages describe a team meeting; the command
has no room to read. Their order fits the report: *gather data* is VSM, *generate insights* is the
fishbone and the drill, *decide what to do* is the plan, *close* is the limits section. Confidence: Medium
(publisher pages; the book's body unread).

#### 5.5 Lean wastes (Ohno's seven; the Poppendiecks' software seven) — reject as a second axis

**Evidence.** Mike Bria's InfoQ piece credits Mary and Tom Poppendieck with mapping manufacturing wastes
onto software: partially done work, extra features, relearning, handoffs, task switching, delays,
defects [S23, verified]. Their books — *Lean Software Development: An Agile Toolkit* and *Implementing
Lean Software Development* — were not read; publishers and years unconfirmed. Ohno's original seven were
not fetched.

**Verdict: reject.** A cause already carries a fishbone category (where) and a VSM split (touch or wait).
Interpretation: a waste label adds a third classification that changes no fix. The two wastes that
dominate the worked example already show: *delays* as wait time, and *defects* as rework — which VSM
counts as touch time, surfaced by the fix-up rate (%CA). Confidence: Medium on the list; the verdict is
interpretation.

#### 5.6 Causal alternatives to 5 Whys — borrow two rules, reject the methods

**Evidence.**

- Cook, "How Complex Systems Fail": "Catastrophe requires multiple failures"; "Post-accident attribution
  to a 'root cause' is fundamentally wrong"; "Hindsight biases post-accident assessments" [S14,
  verified].
- Leveson's CAST handbook: "the causes identified should not be reduced to an arbitrary 'root cause'"
  (p. 7); "The concept of 'root cause' and 'probable cause' are common ways to find someone or something
  to blame" (p. 8); the analysis aims "to identify the limitations of the safety control structure that
  allowed the loss" (p. 35) [S24, verified; printed page numbers].
- Doggett: of three tools compared, the current reality tree "is the only method that has a mechanism for
  testing logic" [S11, verified].
- The SRE chapter's own phrase is "the contributing causes of the incident" [S16, verified].

**Verdict: reject CAST and the current reality tree as methods** — both model a control structure or a
logic tree that a terminal report over git and forge records cannot fill. **Borrow two rules**: say
*contributing cause* — the SRE chapter's phrase [S16] — never *root cause*, in the output; and mark
compounding causes (`feeds:`). Cook, Card, and Leveson give the reason. Both rules already sit in the
adapted 5 Whys and fishbone. Confidence: High on the criticism (S13, S14, S15, S24); the verdict is
interpretation.

#### 5.7 Little's Law — adapt narrowly: a check on wait arithmetic and the limits line

**Evidence.** Little proves L = λW over a finite window [0, T] in two forms. LL.1 needs the system empty
at 0 and at T; under it "the formula L = λW is deterministic and holds exactly" (p. 538). LL.2 drops that
condition: "LL.2 holds exactly even if the queuing system is never empty" (p. 539), with W the average
time in the system measured inside [0, T]. LL.1 also "holds under nonstationary conditions" and is
"independent of queue discipline". The exactness is after the fact: "we are in the measurement business,
not the forecasting business" (p. 538) [S25, verified, *Operations Research* 59(3):536–549, 2011].

**Verdict: adapt narrowly, using LL.2.** A feature's span rarely starts and ends with nothing in flight,
so LL.1's condition fails and LL.2 applies: the average number of items in the system equals their
arrival rate times their average time in the system, all measured inside the span. Use it to cross-check
a wait cause (fix merges in flight, steps parked on a schedule) and to state a limit: an hours-saved
estimate is a forecast, and the measurement does not license it. Do not print the formula in the
report. Confidence: High (primary, peer-reviewed).

```text
check   fix merges: 25 arriving over 192 h = 0.13 per hour
        average time a fix spends in the system, W (measured inside the span) × 0.13
          = average fixes in the system, L
limit   estimates of hours saved are forecasts; this run measured one span
```


## Recommended report layout

The kept practices compose in Derby and Larsen's order: gather data (VSM), generate insights (fishbone,
then the drill), decide what to do (plan, constraint first), close (limits). The blameless grammar
governs every line. Only measured hours rank; issue 77 supplies the waits (15 h) and one derived floor,
81 × 30% ≈ 24 failed main pipelines × ~21 min ≈ 8.5 h, which assumes failed runs took the ~21 minutes
the brief gives per pipeline and excludes the wait before each rerun. Every other cause prints `h?`,
unranked. Commands are illustrative, not tested.

```text
/phil:retrospect  span: <card>   8 days · 192 h wall clock (nights and weekends included)

1  WHERE THE TIME WENT
   touch  ███▌                       25 h   13%
   wait   ████████████████████████  167 h   87%
   flow efficiency 13%
   rework   ~25 fix merges after 8 slice merges
   main     81 pipelines · 30% failed · ~21 min each

2  CONTRIBUTING CAUSES, BY MEASURED TIME LOST
   ranked
   ├─ waits ............... 15 h of one 33 h session
   │  └─ 5 steps held for an answer
   └─ pipeline ............ ≥ 8.5 h floor + h?
      ├─ 1 production found the bugs
      └─ 3 pipeline changed mid-delivery                  feeds: 1
   unranked (h?, provisional)
   ├─ process ............. 2 every fix ran the full bugfix flow   feeds: 1
   │                        3 rules changed mid-delivery
   ├─ schedule ............ 4 steps closed only on a cron run
   └─ planning ............ 6 planning documents outgrew the context window (448 KB, 323 KB)

3  CAUSE 1  production found the bugs                     ≥ 8.5 h floor
   how?  each fix merged after its bug reached main        ~25 fix merges after 8 slice merges
   how?  no stage before production ran its checks        issue 77's finding · record: unmeasured
   change (provisional)  add a stage that runs the production checks before the production deploy
   evidence  gh run list --branch main --json conclusion,createdAt,updatedAt
             glab api --hostname <host> "projects/<id>/pipelines?ref=main"
   (one block per cause, ranked causes first)

4  PLAN  constraint first, by measured hours — provisional while four causes are unmeasured
   1  pre-production stage   route: card
      measure: fix merges per slice merge; main pipeline failure rate (DORA proxies) — compare with the next span
   …
   Approve which steps? (nothing is written without a yes)

5  LIMITS
   counted without reading: rule changes by id
   hours: wall clock, nights and weekends included
   unranked: causes with no measured hours
   one feature is one data point; every hours-saved figure is a forecast
```

## Decisions this research changes or confirms

| ID | Effect | Finding |
|----|--------|---------|
| D1 | **Met** | This document. |
| D8 | **Confirmed, sharpened** | Rank only by measured hours; a cause with none prints unranked and provisional (§2). The fishbone sums measured hours per category. Each drill step cites a record or prints `unmeasured` (§3, rule 3). |
| D9 | **Confirmed; holds no stopping rule** | D9 says what a suggestion must name. The drill's last answer supplies it (§3). |
| D10 | **Sharpened** | Prefer a standard measure where one fits, labelled as a proxy where the records are not DORA's: fix merges per slice merge and main-pipeline failure rate; compare with the next span, never a target (§5.1). |
| D13 | **Confirmed, extended** | A grammar a fixture can check, this document's construction: *system — how it cost time — the change* (§4). **Proposed change:** print *contributing cause*, the SRE chapter's phrase [S16], never *root cause* (Cook, Card, Leveson, §5.6); issue 78's own text says "root". |
| D14 | **Confirmed, extended** | Add: every hours-saved estimate is a forecast from one span (Little, LL.2, §5.7); how touch time was derived from timestamps (§1); which causes went unranked for want of measured hours (§2). |
| D21 | **Supported; the developer confirmed it** | No fetched definition — the Kanban Guide's cycle time, Planview's flow time, the lean sheet's lead time — excludes nights or weekends, and none rules on them outright (§1). A working-week ceiling printed beside flow efficiency is an option D21 excludes: "No working day is modelled." |
| D4 | **Unaffected, consistent** | Allspaw's and PagerDuty's "how" questions gather people's own accounts. The command interviews no one, and D4 lets it take only durations and counts from transcripts, so no account enters the report; it keeps the systems focus without the interview. |
| D19 | **Unaffected** | The layout fits slices 01 (sections 1–3, 5), 03 (`change` lines), and 04 (section 4). |
| — | **New, proposed: drill stopping rule** | Stop at the first answer naming a change the developer controls, not the deepest. Source: Card's criticism that 5 Whys assumes "the most distal link on the causal pathway" is the best place to intervene [S13]. Inference, this document's: an answer beyond the developer's control yields a direction, and D9 fails a direction (§3, rule 2). |
| — | **New, proposed: report order** | Measure, causes, drill, plan, limits (Derby and Larsen, §5.4). |

## Knowledge gaps

| Gap | Attempted | Effect |
|-----|-----------|--------|
| Primary books unread: Rother and Shook's body, Ishikawa's *Guide to Quality Control*, Ohno 1988, George 2002, Kersten 2018, Forsgren et al. 2018, Goldratt's *The Goal*, Derby and Larsen's text, the Poppendiecks | Publisher pages, lexicons, course notes, JUSE's bibliography | Page numbers given are the citing source's (LEI's "Ohno p. 17"; Alberta's "pp. 18–29"), unconfirmed. The Poppendiecks' publishers and years, and Kato's authorship claim, stay unconfirmed. |
| No source says outright whether nights and weekends count | Kanban Guide, Planview, the lean sheet, Swarmia, a flow-efficiency search | D21 rests on "elapsed time" in three definitions, not an explicit ruling. Low on that specific point. |
| No canonical method for deriving touch time from commit timestamps | Not found in VSM, DORA, or Flow sources | The command must define and state its own rule (D14). |
| Issue 77 gives hours for one cause, and a floor for another | The brief | Causes 2, 3, 4, and 6 print unranked; ranking them needs a run. |
| George's authorship of the process-cycle-efficiency definition | Search excerpts (qualityamerica.com) | Formula confirmed; attribution not. |
| Fishbone origin beyond 1943 | Search excerpts | "Popularized" in the 1960s and a 1945 Nissan date unconfirmed. |
| SRE book editors and year | sre.google chapter page | The page shows only the chapter byline and a 2017 site copyright; the book's editors (Beyer, Jones, Petoff, Murphy) and its 2016 date come from the independent review, not a page this session read. |
| JUSE bibliography URL | Text supplied by the independent check | S27 cites the document without a URL. |
| Software VSM studies (Ali, Petersen and de França 2015, *IST* 68) | Search excerpt only | Not cited as evidence. |
| Jev (TypeSafe System One) | No shell tool in this role | `typesafe: unavailable`; source relevance and classification judged locally. |

## Sources

Access date for every web source: 2026-12-03. "Primary, outside trusted list" marks a canonical origin
outside `.nwave/trusted-source-domains.yaml`, with reputation judged.

| Id | Source | Domain | Reputation | Verification |
|----|--------|--------|------------|--------------|
| S1 | Rother, M. and Shook, J. *Learning to See*, Introduction. Lean Enterprise Institute, 1998. https://www.lean.org/wp-content/uploads/2021/01/Learning-to-See-introduction.pdf | lean.org | High (primary, outside trusted list; the method's authors and publisher) | Fetched; Introduction quoted |
| S2 | AWS Prescriptive Guidance. "Creating a development value stream map". https://docs.aws.amazon.com/prescriptive-guidance/latest/strategy-devops-value-stream-mapping/create-value-stream-map.html | docs.aws.amazon.com | High (official) | Fetched; quoted |
| S3 | University of South Carolina, Office of Organizational Excellence. "Key Measures for Process Improvement", Version 1.0 (the PDF's metadata dates it 2023; the sheet itself gives no date). https://www.sc.edu/about/offices_and_divisions/organizational_excellence/documents/process_improvement_measures_ver1.pdf | sc.edu | High (academic) | Fetched; quoted |
| S4 | DORA. "How to use value stream mapping to improve software delivery". https://dora.dev/guides/value-stream-management/ | dora.dev | High (primary, outside trusted list; Google's DORA programme) | Fetched; quoted |
| S5 | George, M. L. *Lean Six Sigma*. McGraw-Hill, 2002 — process cycle efficiency | — | Medium (book unread) | Formula confirmed by secondary sources (qualityamerica.com); attribution to the book unconfirmed |
| S6 | Anderson, P. "Flow Efficiency". Planview blog, 2020-01-13. https://blog.planview.com/flow-efficiency | blog.planview.com | Medium (primary for the Flow Framework, outside trusted list; vendor) | Fetched; quoted |
| S7 | Coleman, J., Vacanti, D., et al. *The Kanban Guide*, v2025.5. https://kanbanguides.org/english/ | kanbanguides.org | Medium-High (primary, outside trusted list; the method's own guide) | Fetched; quoted |
| S8 | Swarmia. "How do you treat weekends in metrics?". https://help.swarmia.com/weekends-in-metrics | help.swarmia.com | Medium (vendor docs) | Fetched; quoted |
| S9 | ASQ. "What is a Fishbone Diagram?". https://asq.org/quality-resources/fishbone | asq.org | High (primary, outside trusted list; quality standards body) | Fetched; quoted |
| S10 | Reshef, Y. ORGA 432 course notes, "Fishbone diagram", University of Alberta School of Business. https://sites.ualberta.ca/~yreshef/orga432/fishbone.HTML | ualberta.ca | Medium-High (academic course page) | Fetched; quoted |
| S11 | Doggett, A. M. "Root Cause Analysis: A Framework for Tool Selection". *Quality Management Journal* 12(4):34–45, 2005. Copy: https://www.academia.edu/20955212/Root_cause_analysis_A_framework_for_tool_selection | academia.edu | High (peer-reviewed; repository copy) | Fetched; quoted |
| S12 | Lean Enterprise Institute. Lexicon, "Five Whys". https://www.lean.org/lexicon/five-whys | lean.org | High (primary, outside trusted list) | Fetched; quoted; its Ohno page citation unconfirmed |
| S13 | Card, A. J. "The problem with '5 whys'". *BMJ Quality & Safety* 26(8):671–677, 2017. doi:10.1136/bmjqs-2016-005849. https://qualitysafety.bmj.com/content/early/2016/09/02/bmjqs-2016-005849.full | bmj.com | High (peer-reviewed) | Fetched; quoted |
| S14 | Cook, R. I. "How Complex Systems Fail". Cognitive Technologies Laboratory, University of Chicago, 1998–2000. https://how.complexsystems.fail/ | how.complexsystems.fail | High (primary, outside trusted list; academic author) | Fetched; quoted |
| S15 | Allspaw, J. "The Infinite Hows (or, the Dangers of the Five Whys)". Kitchen Soap, 2014-11-14. https://www.kitchensoap.com/2014/11/14/the-infinite-hows-or-the-dangers-of-the-five-whys/ | kitchensoap.com | Medium-High (primary, outside trusted list; originator of blameless postmortems in software) | Fetched; quoted |
| S16 | Lunney, J. and Lueder, S. (chapter byline; edited by Gary O'Connor). "Postmortem Culture: Learning from Failure". In Beyer, B., Jones, C., Petoff, J., and Murphy, N. R. (eds.), *Site Reliability Engineering*, ch. 15. O'Reilly, 2016 (book editors and year per the independent review; the page shows a 2017 site copyright). https://sre.google/sre-book/postmortem-culture/ | sre.google | High (primary, outside trusted list) | Fetched; chapter quoted, byline read |
| S17 | Microsoft Learn. "Examine blameless retrospectives". https://learn.microsoft.com/en-us/learn/modules/manage-alerts-blameless-retrospectives-just-culture/8-examine-blameless-retrospective (canonical: /en-us/training/modules/…) | learn.microsoft.com | High (technical documentation) | Fetched; quoted; rewords S26 |
| S18 | PagerDuty. "The Blameless Postmortem". https://docs.pagerduty.com/ops-guides/postmortem-best-practices/blameless-postmortem | docs.pagerduty.com | Medium-High (vendor ops guide, open-sourced) | Fetched; quoted |
| S19 | DORA. "DORA's software delivery performance metrics". https://dora.dev/guides/dora-metrics/ | dora.dev | High (primary, outside trusted list) | Fetched; quoted |
| S20 | ACCA. "Throughput accounting and the theory of constraints, part 2". https://www.accaglobal.com/uk/en/student/exam-support-resources/fundamentals-exams-study-resources/f5/technical-articles/throughput-constraints2.html | accaglobal.com | Medium-High (professional body) | Fetched; quoted |
| S21 | Derby, E. and Larsen, D. *Agile Retrospectives: Making Good Teams Great*. Pragmatic Bookshelf, 2006. ISBN 9780977616640. https://pragprog.com/titles/dlret/agile-retrospectives/ | pragprog.com | High (publisher) | Fetched; bibliographic only |
| S22 | Derby, E., Larsen, D., and Horowitz, D. *Agile Retrospectives, Second Edition: A Practical Guide for Catalyzing Team Learning and Improvement*. Pragmatic Bookshelf, February 2024. ISBN 9798888650370. https://pragprog.com/titles/dlret2/agile-retrospectives-second-edition/ | pragprog.com | High (publisher) | Fetched; phase names quoted |
| S23 | Bria, M. "A Quick Look At The 7 Wastes of Software Development". InfoQ, 2009-08-12. https://www.infoq.com/news/2009/08/seven-wastes-intro | infoq.com | Medium-High (industry) | Fetched; quoted |
| S24 | Leveson, N. G. *CAST Handbook: How to Learn More from Incidents and Accidents*. MIT, 2019. https://psas.mit.edu/get_file.php?name=CAST_handbook.pdf | mit.edu | High (academic author and institution) | Read from the downloaded text; quoted with printed page numbers |
| S25 | Little, J. D. C. "Little's Law as Viewed on Its 50th Anniversary". *Operations Research* 59(3):536–549, 2011. doi:10.1287/opre.1110.0940. Copy: https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf | umass.edu | High (peer-reviewed) | Fetched; pp. 536–539 read and quoted |
| S26 | Allspaw, J. "Blameless PostMortems and a Just Culture". Code as Craft (Etsy), 2012-05-22. https://codeascraft.com/2012/05/22/blameless-postmortems/ (read via Wayback snapshot 20220213203311) | codeascraft.com | Medium-High (primary, outside trusted list; the practice's originator in software) | Read from the downloaded snapshot; post and author's comment quoted |
| S27 | JUSE. "List: Books, Papers, Videos, Slide films, JIS, etc. (Dr. Ishikawa's Bibliography)". URL not recorded here | — | High (primary; the publisher's bibliography of its author) | Read from the downloaded text; quoted |

**Claims resting on one source.** Flow Framework definitions and four states (S6); DORA's five metrics
and caveats (S19); the Kanban Guide's cycle-time definition (S7); Little's Law statements (S25, primary);
the SRE chapter's quotations and the phrase "contributing causes" (S16); Theory of Constraints' five
focusing steps (S20); Derby and Larsen's first-edition record (S21) and second-edition phase names (S22);
Swarmia's weekend setting (S8); Card's investigator-variability and distal-link criticisms (S13); the
AWS definitions of lead time, process time, and %CA (S2); Allspaw's account list and second stories
(S26, which S17 rewords without adding independence); the CAST handbook's quotations (S24); the
Poppendieck waste list (S23); the Ishikawa edition history (S27).
