# Slice 02 — The speed tools apply one method

**Goal.** The Lambda load-time command and `build-ci --speed` read the shared method, and each domain rule
keeps only what its domain adds.

**Story:** US-02 · **Jobs:** make-a-lambda-web-app-load-fast, shape-a-pipeline-to-the-change

## IN scope
- `rules/lambda-web-app-speed.md` Principles 1, 5, 6 and 7 cite the rule and keep Lambda's additions (D5).
- `rules/ci-pipelines.md`'s Speed paragraph cites the rule and keeps the pipeline's additions (D5).
- `skills/lambda-web-app-speed/SKILL.md` and `skills/build-ci/references/speed-pass.md` name the rule
  beside their domain rule.

## OUT scope
- How either tool measures, ranks, or reports.
- Lambda Principles 2–4 and 8–12, which hold no general method.

## Learning hypothesis
Disproves "a domain rule loses nothing when it cites the method" **if** a domain addition — Lambda's savings
arithmetic per kind of fix, CI's runner waits — reads wrong once the general sentence around it is gone.

## Acceptance criteria
See US-02 in `feature-delta.md`.

## Dependencies
- Slice 01.

## Effort / reference class
≤ half a day. Reference class: `ci-pipeline-standard`'s citations to `test-architecture.md`.

## Production data
Both skills' self-tests: `lambda-web-app-speed` 01–05, `build-ci` 03-speed.
