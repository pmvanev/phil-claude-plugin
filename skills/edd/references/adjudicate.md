# ADJUDICATE — what a challenge commissions

The challenge detail of `skills/edd/SKILL.md`'s ADJUDICATE step. Read in full before acting on a
challenge.

A challenge says the evidence is not enough; the thing itself was never judged, so a challenge is not
a reject. The developer names the scenario to run, or an expectation to add.

- A challenge commissions evidence for the named scenario and rebuilds nothing. The producer
  receives it as `scenario`; the evidence goes through EVIDENCE's steps and returns to this ask with
  its findings already attached; REVIEW does not re-run, since nothing was rebuilt.
- A challenge on a spot-checked expectation asks the developer to spot-check the named scenario.
- A challenge that adds an expectation sends it through CLASSIFY, labelled `you wrote`, into its
  place in the risk order; it gets evidence whatever OPT-OUT said, since the opt-out never saw it.
  Before its ask, re-run REVIEW with the added expectation in its intent.
- A challenge may be a rewording that tightens a vague expectation. The new wording is the
  developer's — `you wrote`, or `you edited` if it started from a suggestion — and goes back through
  CLASSIFY; its earlier evidence no longer stands. It gets evidence whatever OPT-OUT said, and REVIEW
  re-runs with the new wording in its intent, before its next ask.
- A reply that the evidence does not show this expectation — the wrong scenario, irrelevant reused
  evidence — is a challenge: commission fresh evidence and rebuild nothing.
