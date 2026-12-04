# Performance

How to make anything faster, in any domain: what to speed up, what to measure, which fix to make first,
and when to stop. Domain rules cite this one for the method and keep what their domain adds:
`lambda-web-app-speed.md` for a web app on Lambda, `ci-pipelines.md` for a pipeline, and
`test-architecture.md` for a test suite. `modern-software-engineering.md`'s *Performance: Concurrency Is
Complexity* keeps Farley's claims about threads and clear code; `architecture.md` §9 keeps when to design.
House source: `docs/research/performance/performance-optimization-methodology.md`.

**No principle here yields a review finding.** A file shows the code, never the measurement. In a review,
ask the author for the measurement; never flag a change for being fast or slow on its face. A domain
rule's row that names a documented pitfall, as `lambda-web-app-speed.md`'s `LWS` rows do, flags a known
cost, which *An early choice needs a known cost* below allows.

## Choose what to speed up

### Rank by user value first

Decide what is worth speeding up before measuring which part of it is slow. Name the path a person waits
on — an action, a page, a pipeline run, or a test suite — and how often they wait on it. A query made twice
as fast on a screen nobody opens saves nothing; a tenth cut from something everyone waits on every day
may be worth more. Speed competes with every other feature for the same time, so
ask whether the people waiting would rather have it faster or have something else.

### Optimize a working system

Optimize only what runs, and measure it under the workload it serves. Until it runs, the bottleneck is a
guess: usage patterns, data volumes, and contention between parts appear only under use, and the profile
changes as the system grows. This is `architecture.md` §9's empirical design, applied to speed.

### Declare the target before you start

Before the first change, state what fast enough means for the path: a time at a percentile, drawn from
what the people waiting need. A target set before the work cannot drift to fit the result, and without
one nothing says when to stop. A performance-critical system declares a tighter target; the target, not
the team's taste, decides how far the work goes.

## Find the bottleneck

### Measure first

Change only what a measurement points at. Divide the path's time into its parts before changing anything,
and time one level inside the largest part when it has a size but no cause. Gregg names the two
alternatives: the Random Change anti-method, which changes settings until something improves; and the
Streetlight anti-method, which looks only where familiar tools shine.

Where no measurement can predict a fix's saving — a change to the machine rather than the work, such as
adding memory or moving work to another phase — treat the fix as an experiment: make it, measure it, and
keep it or revert it.

### Fix the bottleneck

Speeding up one part saves at most that part's share of the time (Amdahl). Where one part takes 80% of
the time and another 20%, making the 20% part infinitely fast saves a fifth; making the 80% part ten
times as fast saves nearly three quarters. Goldratt's principle, as it reaches us through secondary
sources: "an hour saved at a non-bottleneck is a mirage".

**Parallel gains stall.** Running a part on more workers helps only until the workers wait on something
they share: memory bandwidth, a disk, a database's connection pool, or a pool of runners. Once that resource
saturates, it is the bottleneck, and each added worker brings coordination cost and no speed. Measure the
shared resource before adding workers. Threads that share mutable state are
`modern-software-engineering.md`'s concern.

## Fix, then stop

### Rank by return, and measure again

Order the fixes by the time each saves against what it costs in effort, complexity, upkeep, and money,
largest return first. After each fix, measure again: the bottleneck moves, and the next fix belongs to
whatever now holds the time.

### Stop at the knee

Returns diminish. The first fixes buy the most; later ones buy less for more complexity; past some point,
more work makes the system harder to keep and no faster. Stop when the path meets its declared target,
when the next fix saves less than run-to-run noise, or when it costs more than the delay it removes.
Reinertsen's U-curve says the total cost has a minimum; the knee is where to find it.

### Premature optimization, whole

Knuth: "We should forget about small efficiencies, say about 97% of the time: premature optimization is
the root of all evil. Yet we should not pass up our opportunities in that critical 3%." Keep both halves:

- **No clever code without a measurement behind it.** Write clear code first; it is usually the fast
  code, as Farley found at LMAX.
- **No ignoring the hot path the measurement finds.** There, make the fix the measurement calls for,
  clever or not, and say in the code which measurement justified it.

**An early choice needs a known cost.** A performance choice made before anything runs needs two things: a
decision expensive to reverse, and a known cost. A known cost is a requirement stated up front, such as a
real-time deadline or a latency budget a contract sets, or a documented pitfall, such as an N+1 query or
a quadratic loop over input known to be large. The line runs between tuning a part without the system's
context, which waits for a measurement, and choosing an architecture that lets the system be fast. A
hunch never qualifies.

## Sources and Synthesis

Knuth's sentences come from "Structured Programming with go to Statements", *Computing Surveys* 6(4),
1974; Amdahl's argument from his AFIPS paper (1967), which states it in prose — the speedup formula is a
later formalization. Gregg's anti-methods come from "Thinking Methodically about Performance" (*ACM
Queue*, 2012), for Streetlight, and *Systems Performance* (2013), for Random Change. Goldratt's line
reaches this rule secondhand, as it reaches `ci-pipelines.md`. The U-curve is Reinertsen's, from *The
Principles of Product Development Flow* (2009); empirical design is Beck's, from *Tidy First?* (2023).

The house source, the methodology note, contributes four principles — rank by user value before
measured size, optimize only a working system, let requirements decide when to stop, and expect parallel
speed-ups to saturate — and the worked 80/20 example.

**This rule's own synthesis:** the order of the principles; the known-cost test for an early choice; the
widening of the note's memory-bandwidth case to any shared resource; and the experiment rule, taken from
`lambda-web-app-speed.md`'s ranking principle. Amdahl's paper, Reinertsen's book, and Goldratt's *The
Goal* were not opened for this rule; Knuth's passage was checked against quotations of the paper, not the
printed page.

---

## The Mantra

> **Speed up what people wait on, to a target set first: measure, fix the largest part, measure again, and
> stop at the knee.**
