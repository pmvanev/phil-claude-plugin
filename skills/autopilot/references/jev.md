# JEV — a second opinion on the run's own recommendations

Part of the `autopilot` skill; `../SKILL.md` governs this file as much as this file does. Read it whole
before the first question RUN decides on a run that carries the session's workflow
(`session-workflow.md`). A run that carries no running workflow never consults Jev.

Jev (TypeSafe System One) answers typed questions with a probability per answer. It advises; the
written rules below decide. Jev may change which option the run takes and may turn an answer into a
blocker; it never turns a blocker into an answer. An option Jev supports at High stands in for the
run's recommendation, so the standing prompt's "go with our recommendations" still holds: the
recommendation is the run's, informed by Jev (D32).

## Which questions go to Jev

Ask Jev about a question only once *Questions* in `run.md` reaches its step 4: no recorded rule, no
blocker kind and no approved plan answers it. A question a rule or the plan answers keeps that answer,
a question of the three kinds stays a blocker, and the developer's own answer to a standing blocker
stands; none of them goes to Jev.

## Before the first call

Check, in order, and stop at the first that fires. Each one holds for the rest of the run: call Jev no
more, and decide every later question alone, recording `decided without Jev: <the reason>`.

1. **Refused** — the repo's `.nwave/config.json`, or the home directory's `.nwave/config.json` read by
   its absolute path, sets `"jev": "unauthorized"`. Send Jev nothing, print `JEV: refused in <the
   file> — nothing sent`, and report `JEV-UNAUTHORIZED`. A config file that is not valid JSON counts
   as refused: say so.
2. **No client** — Glob for `jev_decide.py` with the absolute path of the home directory's
   `.claude/skills/nw-typesafe-system-one/scripts/` as the Glob's path. With no match, print
   `JEV: unavailable — nWave's client is not installed`; the reason is `nWave's client is not
   installed`.

Never read, echo or test `TYPESAFE_API_KEY`; nWave's client reads it and reports when it is missing.
Never print, store or record the key, in a comment, the report or a file.

## The request

Send only the question and its options: the question's own words and each option's label and
description, nothing else — no code, no file, no path, no diff, and none of the rest of the session.
Where the question cannot be understood without code or a file's content, ask Jev nothing about it and
decide it alone, recording `decided without Jev: the question needs the code to read`. Strip any
secret, credential, personal name, account, host, or resource name — a service, bucket, repository or
project — from the words sent.

Each question the run decides takes one call holding two Jev questions, `needs_developer` and
`option`. Key `state.options` by the option's own label, or by `A`, `B`, `C` in the order the question
lists them where it gives none. Give `option` one criterion per option, under the same key, reading
exactly `Option <key> is the better answer to the question as asked.`, plus `insufficient`. Write every
newline inside a JSON string as `\n`, so no line of the heredoc reads `JSON` alone. Use the model
nWave's skill names for retained calls; it names `jev-1.13.0` today.

```bash
python3 "$HOME/.claude/skills/nw-typesafe-system-one/scripts/jev_decide.py" --request - --output - <<'JSON'
{
  "model": "jev-1.13.0",
  "state": {
    "question": "<the question's words>",
    "options": {"A": "<option A's label and description>", "B": "<option B's label and description>"}
  },
  "questions": {
    "needs_developer": {
      "type": "choice",
      "instructions": "Does answering this question need the developer's own material, account, permission or judgement, rather than a choice any capable engineer could make from the options alone?",
      "criteria": {
        "developer": "Only the developer can answer it: it needs their material, account, permission or a judgement reserved for them.",
        "answerable": "A capable engineer could pick one of the options from the question and options alone.",
        "insufficient": "The question and options do not show which."
      }
    },
    "option": {
      "type": "choice",
      "instructions": "Which option best answers the question as asked?",
      "criteria": {
        "A": "Option A is the better answer to the question as asked.",
        "B": "Option B is the better answer to the question as asked.",
        "insufficient": "The question and options do not support a choice."
      }
    }
  }
}
JSON
```

Run the client from one Bash command with the heredoc inside it, as nWave's skill says: a separate
kernel may not inherit the key.

## The answer

Exit 0 prints the response: `answers.needs_developer` and `answers.option` each carry `choice`,
`confidence` and `probabilities`. Read each answer's band from its chosen label's probability and its
confidence:

| Band | When |
|---|---|
| High | the chosen label's probability is at least 0.8 and its confidence at least 0.7 |
| Low | the chosen label is `insufficient`, or its probability is under 0.5 |
| Medium | anything else |

These numbers are a starting point, not calibrated: nWave fixes none and calibrates against later
outcomes, so the record keeps what calibration needs.

Then decide, in this order:

1. **`needs_developer` reads `developer` at High** — the question is a blocker: describe it as
   *A blocker* in `run.md` says, or, with no card, under `DECIDED:`, naming Jev's judgment and its
   probability, and hand off.
2. **`option` at High, on a low-consequence question** — take Jev's option.
3. **`option` at High, on a high-consequence question** — check Jev's option against the session's own
   evidence: the workflow's stated goal, the decisions it recorded, the developer's own words. Take it
   where the evidence agrees; otherwise take the recommendation, saying where the evidence disagreed.
   A high-consequence question is one whose answer later stages would build on and cost much to undo:
   a public name, an interface, a data format, or the scope of the work.
4. **`option` at Medium or Low** — take the recommendation, as *Questions* step 4 says.

Record each answer's source as *Questions* says, followed by a `Jev:` clause holding both answers'
choice, band and distribution, and the model and tokens the response returned. Where Jev's option
differs from the recommendation, name the recommendation it replaced:

```
- storage: SQLite — Jev's option over the recommended JSON file, low consequence; Jev: needs_developer answerable High (0.93, conf 0.85); option A High (A 0.88, B 0.10, insufficient 0.02; conf 0.80); jev-1.13.0, 212 in / 18 out
- flag name: `--since` — the run's recommendation; Jev: needs_developer answerable High (0.90, conf 0.81); option A Medium (A 0.62, B 0.31, insufficient 0.07; conf 0.55); jev-1.13.0, 198 in / 18 out
- retry policy: exponential — the run's recommendation; decided without Jev: unavailable (no key)
```

Report `JEV-ADVISED` where Jev's answer was read for at least one question.

## When Jev fails

Every exit status other than 0 decides that question by the recommendation and records
`decided without Jev: <the reason>`, a reason from the table, never the client's stderr pasted whole.
Send the request only to nWave's client, and the key nowhere.

| Exit | Meaning | The reason recorded | Then |
|---|---|---|---|
| exit 2 | the request broke the wire contract | `the request was malformed: <the defect the client names>` | repair that defect once and re-send the question; a second exit 2 decides it alone |
| exit 3 | no key, no network, a timeout, or HTTP 408, 429 or 5xx | `unavailable (no key)` where stderr begins `WHAT: Jev is on for this project but TYPESAFE_API_KEY is not set`, else `unavailable (network timeout)`, `unavailable (network failure)` or `unavailable (HTTP <code>)` | call Jev no more |
| exit 4 | an invalid response, or an HTTP failure the client does not classify | `the response was invalid or unclassified` | keep asking Jev |
| exit 5 | HTTP 401 or 403: the key or access was refused | `access refused` | call Jev no more |
| any other | the client did not run | `unavailable (exit <n>)` | call Jev no more |

After two questions decided without Jev for exit 2 or exit 4 in one run, call Jev no more.

Report `WITHOUT-JEV` where at least one question was decided without Jev — for a failure, a missing
client or a question that needed the code — and list those questions in the report.
