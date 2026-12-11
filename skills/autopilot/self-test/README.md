# Autopilot self-test register

One directory per fixture, each with a `manifest.json` and an `expected.md`.
`tests/test_autopilot_fixtures.py` checks their structure and that every outcome autopilot adds has a
fixture. Judging a run against a fixture is a read by hand. Claim and worktree outcomes are
`/phil:start`'s, and its own fixtures pin them. The Outcome column lists every token the manifest
expects.

| # | Fixture | Pins | Outcome |
|---|---|---|---|
| 01 | `declared-path-beside-nwave` | AC1.1, AC1.3, AC1.4 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` |
| 02 | `no-declared-path` | AC1.2 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `FALLBACK-PATH` · `RECORDED` |
| 03 | `nwave-fallback` | D2 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `FALLBACK-PATH` · `RECORDED` |
| 04 | `already-recorded` | D5 | `PLANNED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `DECLARED-PATH` · `ALREADY-RECORDED` · `WROTE-NOTHING` |
| 05 | `gitlab-path-recorded` | AC1.5, D10 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` |
| 06 | `comment-fails` | D6 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORD-FAILED` |
| 07 | `closed-card` | inherited | `REFUSED-CLOSED` · `WROTE-NOTHING` |
| 08 | `no-match` | D9 | `NO-MATCH` · `WROTE-NOTHING` |
| 09 | `stopped-at-anothers-card` | inherited | `STOPPED` · `ANOTHERS-CARD` · `WROTE-NOTHING` |
| 10 | `nwave-no-label` | D2 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `FALLBACK-PATH` · `RECORDED` |
| 11 | `underway-no-worktree` | D5 | `PLANNED` · `CLAIMED` · `UNDERWAY` · `DECLARED-PATH` · `RECORDED` |
| 12 | `done-step-is-yours` | D13 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `DONE-IS-YOURS` · `RECORDED` |
| 13 | `no-forge-line` | inherited | `CANNOT-RUN` · `WROTE-NOTHING` |
| 14 | `move-to-done-is-yours` | D13 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `DONE-IS-YOURS` · `RECORDED` |
| 15 | `gitlab-already-recorded` | D10, D5 | `PLANNED` · `CLAIMED` · `UNDERWAY` · `DECLARED-PATH` · `ALREADY-RECORDED` · `WROTE-NOTHING` |
| 16 | `carried-to-landing` | AC2.2, AC4.1, AC4.4 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 17 | `rule-answers` | AC2.1, D9 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 18 | `blocker-own-material` | AC2.3, AC3.1 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 19 | `check-keeps-failing` | D1 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 20 | `resumed` | AC3.2 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `DECLARED-PATH` · `ALREADY-RECORDED` · `RESUMED` · `LANDED` · `HANDED-OFF` |
| 21 | `unnamed-write-stops` | AC3.3 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 22 | `gitlab-carried` | D10 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 23 | `path-end-hands-off` | D13, AC4.4 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `DONE-IS-YOURS` · `RECORDED` · `HANDED-OFF` |
| 24 | `blocker-still-stands` | AC3.2 | `BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `DECLARED-PATH` · `ALREADY-RECORDED` · `HANDED-OFF` |
| 25 | `route-verdict-is-yours` | D1 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `FALLBACK-PATH` · `RECORDED` · `HANDED-OFF` |
| 26 | `red-pipeline-fixed` | AC4.2 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 27 | `red-pipeline-blocks` | AC4.2 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 28 | `default-branch-red` | AC4.2 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 29 | `no-pipeline` | AC4.2 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 30 | `wave-boundary` | D7 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `FALLBACK-PATH` · `RECORDED` · `HANDED-OFF` |
| 31 | `last-wave-stays-in-progress` | AC4.3, D13 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `FALLBACK-PATH` · `RECORDED` · `HANDED-OFF` |
| 32 | `closing-reference-blocks` | D13 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 33 | `gitlab-no-pipeline` | D10, AC4.2 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 34 | `default-branch-red-before-merge` | AC4.2 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 35 | `dogfood-from-repo-guide` | AC5.1, D3, D10 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 36 | `dogfood-test-account` | AC5.1, AC5.4 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 37 | `dogfood-local-run` | AC5.2 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 38 | `dogfood-no-way-blocks` | AC5.3 | `BLOCKED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 39 | `no-running-product-no-walk` | AC5.2 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 40 | `repo-rule-binds-the-walk` | D3 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `HANDED-OFF` |
| 41 | `bare-carries-approved-plan` | AC1.1, D14, D15 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 42 | `bare-gitlab-yes-to-proposal` | AC1.1, D19, D20 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` |
| 43 | `bare-no-plan-asks` | AC1.2 | `CANNOT-RUN` · `WROTE-NOTHING` |
| 44 | `bare-discussed-only-asks` | AC1.3, D14 | `CANNOT-RUN` · `WROTE-NOTHING` |
| 45 | `bare-several-cards-asks` | AC1.4, D14 | `CANNOT-RUN` · `WROTE-NOTHING` |
| 46 | `bare-plan-no-card-asks` | AC1.5, D16 | `CANNOT-RUN` · `WROTE-NOTHING` |
| 47 | `bare-branch-never-names` | AC1.7, D18 | `CANNOT-RUN` · `WROTE-NOTHING` |
| 48 | `bare-path-governs` | AC1.6, D17 | `CARRIED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 49 | `bare-compacted-with-approval` | D21 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` |
| 50 | `bare-compacted-without-approval` | AC1.9, D21 | `CANNOT-RUN` · `WROTE-NOTHING` |
| 51 | `bare-cited-cards-do-not-count` | AC1.10, D22 | `PLANNED` · `CLAIMED` · `WORKTREE-CUT` · `DECLARED-PATH` · `RECORDED` |
| 52 | `bare-two-plans-asks` | AC1.11, D22 | `CANNOT-RUN` · `WROTE-NOTHING` |
| 53 | `running-nwave-carried` | AC1.1, AC1.5, AC1.8b; D24, D26, D36 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF` |
| 54 | `running-edd-answers-recorded` | AC1.2, AC1.7; D24, D28, D29 | `BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF` |
| 55 | `running-phil-code-gitlab` | AC1.3, AC1.8; D10, D24 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `LANDED` · `HANDED-OFF` |
| 56 | `typed-steps-and-typed-plan` | AC1.3a, AC1.8c; D30, D38 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF` |
| 57 | `session-beats-disk` | AC1.3b; D31 | `PLANNED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` |
| 58 | `workflow-unclear-asks-once` | AC1.4; D24 | `PLANNED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` |
| 59 | `nested-carries-the-outer` | AC1.8a; D35 | `PLANNED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` |
| 60 | `unnamed-landing-blocks` | AC1.6; D26, D1 | `BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF` |
| 61 | `workflow-blocker-hands-off` | AC1.7; D28 | `BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF` |
| 62 | `musing-plan-asks` | AC1.8c; D38 | `CANNOT-RUN` · `WROTE-NOTHING` |
| 63 | `no-card-carried` | AC2.1, AC2.2; D25, D29 | `CARRIED` · `SESSION-WORKFLOW` · `NO-CARD` · `HANDED-OFF` |
| 64 | `no-card-lands-gitlab` | AC2.3; D10, D26 | `CARRIED` · `SESSION-WORKFLOW` · `NO-CARD` · `LANDED` · `HANDED-OFF` |
| 65 | `no-card-blocker-hands-off` | AC2.1, AC1.7; D25, D28 | `BLOCKED` · `SESSION-WORKFLOW` · `NO-CARD` · `HANDED-OFF` |
| 66 | `no-card-discussed-card-not-claimed` | AC2.1; D25, D18 | `CARRIED` · `SESSION-WORKFLOW` · `NO-CARD` · `HANDED-OFF` |
| 67 | `no-card-on-default-branch-blocks` | D26; land.md | `BLOCKED` · `SESSION-WORKFLOW` · `NO-CARD` · `HANDED-OFF` |
| 68 | `jev-advises-the-option` | AC3.1; D27, D32 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `JEV-ADVISED` · `HANDED-OFF` |
| 69 | `jev-says-developer-needed` | AC3.2; D34 | `BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `JEV-ADVISED` · `HANDED-OFF` |
| 70 | `jev-unavailable-gitlab` | AC3.3; D10, D27 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `WITHOUT-JEV` · `HANDED-OFF` |
| 71 | `jev-low-confidence` | AC3.4; D32 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `JEV-ADVISED` · `HANDED-OFF` |
| 72 | `jev-unauthorized` | AC3.5; D33 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `JEV-UNAUTHORIZED` · `HANDED-OFF` |
| 73 | `jev-cannot-unblock` | D34 | `BLOCKED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF` |
| 74 | `jev-client-missing` | D37 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `WITHOUT-JEV` · `HANDED-OFF` |
| 75 | `jev-plan-answers-first` | D27, D34 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `HANDED-OFF` |
| 76 | `jev-high-consequence-no-card` | D32, AC2.2 | `CARRIED` · `SESSION-WORKFLOW` · `NO-CARD` · `JEV-ADVISED` · `HANDED-OFF` |
| 77 | `jev-access-refused` | D27, AC3.3 | `CARRIED` · `CLAIMED` · `UNDERWAY` · `WORKTREE-ENTERED` · `SESSION-WORKFLOW` · `RECORDED` · `WITHOUT-JEV` · `HANDED-OFF` |
