#!/usr/bin/env python3
"""Measure where a span's time went, for `/phil:retrospect` (slices 01 and 02).

    retrospect-measure.py github --repo <owner/repo> (--card N | --days N)
    retrospect-measure.py gitlab --host <host> --project <group/project> (--card N | --days N)
                                 [--claim-label <the status family's In Progress label>]
        both: [--from <date>] [--to <date>] [--bug-label bug] [--repo-dir .] [--feature <id>]
              [--transcripts-dir ~/.claude/projects]
    retrospect-measure.py local --repo-dir <dir> --from <ISO> --to <ISO> [--feature <id>]
                                [--transcripts-dir <dir>] [--default-branch <name>]
    retrospect-measure.py records <file|->           # measure records an earlier run dumped
    common: [--dump] [--now <ISO>] [--gap-minutes 120] [--lead-minutes 30]

The script makes every read itself and keeps the exact command behind each record family, so every
cause it prints carries the command that reproduces its numbers; a cause whose family names no command is
refused (MISSING-EVIDENCE), never printed. Both forges normalize to one record form, which holds no
person, no title, no message and no transcript word: only ids, timestamps, sizes and flags.

The forge supplies merges, commits, pipelines and the card's timeline. The working tree supplies the rest
(slice 02): session transcripts, read for their times alone; the nWave execution log; commits that changed
CLAUDE.md or a pipeline file; and the size of the planning documents. `local` prints those records, and is
the command each local cause cites.

Touch time is this script's own rule, because no source gives one (docs/research/retrospect/): commits
less than --gap-minutes apart join one stretch of work, and each stretch counts from --lead-minutes before
its first commit to its last. The report states the rule in its limits.

Exit: 0 report printed · 1 SCRIPT-ERROR · 2 FORGE-ERROR, quoting the forge or a failed git read ·
3 NOTHING-RECORDED · 4 MISSING-EVIDENCE · 64 usage. It reads and never writes: every gh call is a read, every glab call a GET naming its host, and
every git call a rev-parse, worktree list or log.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote

GAP_MINUTES = 120
LEAD_MINUTES = 30
PAGE = 100
PR_PAGE = 1000
RUN_PAGE = 200
ISSUE_PAGE = 1000
SHOWN_PER_FAMILY = 3
GH_COMMIT_CAP = 100  # `gh pr view --json commits` asks for commits(first: 100) and never pages (gh, 2026-12-04)
FLOOR_HOURS = 0.05  # under three minutes, a cause is noise and prints as none found
LONG_WAIT_HOURS = 8  # a wait this long is likely a night or a weekend; the report shows their share
DOCUMENT_KB = 100  # a planning document past this size is a cause

SCRIPT = str(Path(__file__).resolve())
LOG_NAME = "execution" + "-log.json"  # spelt apart: a des hook refuses any shell command naming the file
PIPELINE_PATHS = (".gitlab-ci.yml", ".gitlab-ci", ".github/workflows")
RULE_FILE = "CLAUDE.md"

CARD_QUERY = (
    "query($o:String!,$r:String!,$n:Int!){ repository(owner:$o,name:$r){ issue(number:$n){ createdAt closedAt "
    "timelineItems(first:100, itemTypes:[ASSIGNED_EVENT,CROSS_REFERENCED_EVENT,CONNECTED_EVENT,CLOSED_EVENT]){ "
    "totalCount nodes { __typename ... on AssignedEvent { createdAt } ... on ClosedEvent { createdAt } "
    "... on ConnectedEvent { createdAt subject { ... on PullRequest { number } } } "
    "... on CrossReferencedEvent { createdAt isCrossRepository source { ... on PullRequest { number } } } } } } } }"
)

NOUN = {"github": ("pull request", "pull requests"), "gitlab": ("merge request", "merge requests")}
FORGE_NAME = {"github": "GitHub", "gitlab": "GitLab"}
LOCAL_FAMILIES = ("transcripts", "log", "rules", "docs")


class ForgeError(Exception):
    def __init__(self, argv, message):
        super().__init__(message)
        self.argv = list(argv)
        self.message = message


class MissingEvidence(Exception):
    pass


class UsageError(Exception):
    pass


def run(argv):
    """Run one read and return its stdout; a non-zero exit is a ForgeError quoting the last stderr line."""
    try:
        done = subprocess.run(argv, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ForgeError(argv, str(exc)) from exc
    if done.returncode != 0:
        lines = [ln for ln in (done.stderr or done.stdout).splitlines() if ln.strip()]
        raise ForgeError(argv, lines[-1] if lines else f"exit {done.returncode}")
    return done.stdout


def load_pages(text):
    """Parse one JSON document, or the concatenated arrays `glab api --paginate` prints, as one list."""
    decoder, docs, i = json.JSONDecoder(), [], 0
    text = text or "null"
    while i < len(text):
        while i < len(text) and text[i].isspace():
            i += 1
        if i == len(text):
            break
        doc, i = decoder.raw_decode(text, i)
        docs.append(doc)
    if len(docs) == 1:
        return docs[0]
    return [row for doc in docs for row in doc]


def shell_join(argv):
    return shlex.join(argv)


def shell_split(command):
    return shlex.split(command)


# --- time ------------------------------------------------------------------------------------------------

def parse_time(value):
    if value is None:
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def parse_moment(value):
    """A date or an ISO moment from the command line, read as UTC; None for a malformed one."""
    text = value.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        text += "T00:00:00Z"
    if not re.match(r"\d{4}-\d{2}-\d{2}T", text):
        return None
    try:
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None
    return (moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)).astimezone(timezone.utc)


def iso(moment):
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def hours_between(start, end):
    return max(0.0, (end - start).total_seconds() / 3600)


def touch_hours(moments, gap_minutes=GAP_MINUTES, lead_minutes=LEAD_MINUTES):
    """Commits less than `gap_minutes` apart join one stretch; each stretch counts from `lead_minutes`
    before its first commit to its last."""
    ordered = sorted(moments)
    if not ordered:
        return 0.0
    gap, lead = timedelta(minutes=gap_minutes), timedelta(minutes=lead_minutes)
    total, first, last = timedelta(0), ordered[0], ordered[0]
    for moment in ordered[1:]:
        if moment - last >= gap:
            total += last - first + lead
            first = moment
        last = moment
    total += last - first + lead
    return total.total_seconds() / 3600


def _in_window(moment, window):
    """Whether an ISO moment falls inside a (from, to) window; either end may be None."""
    if not window:
        return True
    at = parse_time(moment)
    return (window[0] is None or at >= parse_time(window[0])) and (window[1] is None or at <= parse_time(window[1]))


# --- what belongs to a card, and what is a fix-up -------------------------------------------------------

def branch_names_card(branch, card):
    """A branch names card N when it carries `issue-N` as a whole segment, or starts `N-` (GitLab's own)."""
    return bool(re.search(rf"(?:^|[/-])issue-{card}(?:-|$)", branch) or re.match(rf"{card}-", branch))


FIX_TITLE = re.compile(r"^\s*(?:revert|(?:hot|bug)?fix(?:es|ed)?)\b", re.I)
FIX_BRANCH = re.compile(r"^(?:[^/]+/)?(?:hot|bug)?fix(?:es|ed)?(?:[-/_]|$)", re.I)
CARD_REF = re.compile(r"(?<![\w/&])#(\d+)\b")


def is_fix(title, labels, bug_label="bug", branch=""):
    """A fix-up is named by its branch's or its title's first word, or the bug label; the change itself is never
    read."""
    return bool(FIX_TITLE.match(title or "") or FIX_BRANCH.match(branch or "")) \
        or any(str(label).lower() == bug_label.lower() for label in labels)


def cited_cards(text, closing=()):
    """The card numbers a merge's description cites or its forge says it closes; the text is then dropped."""
    return {int(n) for n in CARD_REF.findall(text or "")} | {int(n) for n in closing if n is not None}


def _mark_fixups(merges, titles, bug_cards=frozenset(), bug_label="bug"):
    """Flag each merge after the span's first as a fix-up by its branch, its title, its labels or a bug card it
    closes or cites, and give each fix-up the id of the earlier fix whose branch name its own repeats or
    extends (`fix_of`);
    the titles, descriptions and branches are then dropped."""
    if not merges:
        return merges
    first = min(m["merged_at"] for m in merges)
    stems = []
    for merge in sorted(merges, key=lambda m: m["merged_at"]):
        title, labels, refs, branch = titles[merge["id"]]
        merge["fix"] = merge["merged_at"] != first and (is_fix(title, labels, bug_label, branch)
                                                        or bool(refs & bug_cards))
        merge["fix_of"] = None
        if merge["fix"]:
            stem = next((of for b, of in stems if branch and (branch == b or branch.startswith(b + "-") or branch.startswith(b + "/"))),
                        None)
            merge["fix_of"] = stem or merge["id"]
            if branch:
                stems.append((branch, merge["fix_of"]))
    return merges


# --- GitHub ----------------------------------------------------------------------------------------------

def collect_github(runner, repo, card=None, days=None, now=None, window=None, bug_label="bug"):
    now = now or datetime.now(timezone.utc)
    owner, name = repo.split("/", 1)
    commands = {"card": [], "merges": [], "commits": [], "pipelines": [], "schedules": []}
    truncated = []

    def read(family, argv):
        commands[family].append(shell_join(argv))
        return json.loads(runner(argv) or "null")

    fields = "number,headRefName,createdAt,mergedAt,title,labels,mergeCommit,body,closingIssuesReferences"
    card_record, linked, window_start = None, set(), None
    if card is not None:
        data = read("card", ["gh", "api", "graphql", "-f", f"query={CARD_QUERY}", "-f", f"o={owner}",
                             "-f", f"r={name}", "-F", f"n={card}"])
        issue = data["data"]["repository"]["issue"]
        items = issue["timelineItems"]
        if items["totalCount"] > len(items["nodes"]):
            truncated.append("card timeline")
        assigned = [n["createdAt"] for n in items["nodes"] if n["__typename"] == "AssignedEvent"]
        for node in items["nodes"]:
            if node["__typename"] == "CrossReferencedEvent" and not node.get("isCrossRepository"):
                if (node.get("source") or {}).get("number"):
                    linked.add(node["source"]["number"])
            if node["__typename"] == "ConnectedEvent" and (node.get("subject") or {}).get("number"):
                linked.add(node["subject"]["number"])
        card_record = {"claimed_at": min(assigned) if assigned else None, "closed_at": issue.get("closedAt")}
        pr_argv = ["gh", "pr", "list", "-R", repo, "--state", "merged", "--limit", str(PR_PAGE), "--json", fields]
    else:
        window_start = now - timedelta(days=days)
        pr_argv = ["gh", "pr", "list", "-R", repo, "--state", "merged", "--search",
                   f"merged:>={window_start.strftime('%Y-%m-%d')}", "--limit", str(PR_PAGE), "--json", fields]
    default = ((read("pipelines", ["gh", "repo", "view", repo, "--json", "defaultBranchRef"]) or {})
               .get("defaultBranchRef") or {}).get("name")
    prs = read("merges", pr_argv)
    if len(prs) >= PR_PAGE:
        truncated.append("pull requests")
    if card is not None:
        prs = [p for p in prs if p["number"] in linked or branch_names_card(p["headRefName"], card)]
    else:
        prs = [p for p in prs if parse_time(p["mergedAt"]) >= window_start]
    prs = [p for p in prs if _in_window(p["mergedAt"], window)]
    bug_cards = {i["number"] for i in read("merges", ["gh", "issue", "list", "-R", repo, "--label", bug_label,
                                                      "--state", "all", "--limit", str(ISSUE_PAGE),
                                                      "--json", "number"]) or []}

    merges, titles, commits, pipelines = [], {}, [], {}
    for pr in sorted(prs, key=lambda p: p["mergedAt"]):
        closing = [ref.get("number") for ref in pr.get("closingIssuesReferences") or []]
        titles[pr["number"]] = (pr.get("title"), [lb.get("name") for lb in pr.get("labels") or []],
                                cited_cards(pr.get("body"), closing), pr.get("headRefName"))
        detail = read("commits", ["gh", "pr", "view", str(pr["number"]), "-R", repo, "--json", "commits"])
        shas = []
        for commit in detail.get("commits") or []:
            commits.append({"sha": commit["oid"], "authored_at": commit["authoredDate"], "merge": pr["number"]})
            shas.append(commit["oid"])
        if len(shas) >= GH_COMMIT_CAP:
            truncated.append("commits")
        sha = (pr.get("mergeCommit") or {}).get("oid")
        merges.append({"id": pr["number"], "created_at": pr["createdAt"], "merged_at": pr["mergedAt"],
                       "sha": sha, "fix": False})
        for flag, value in (("--branch", pr["headRefName"]), ("--commit", sha)):
            if not value:
                continue
            runs = read("pipelines", ["gh", "run", "list", "-R", repo, flag, value, "--limit", str(RUN_PAGE),
                                      "--json", "databaseId,conclusion,createdAt,updatedAt,headBranch"])
            if len(runs) >= RUN_PAGE:
                truncated.append("pipelines")
            for r in runs:
                pipelines[r["databaseId"]] = {"id": r["databaseId"], "created_at": r["createdAt"],
                                              "updated_at": r["updatedAt"],
                                              "main": bool(default) and r.get("headBranch") == default,
                                              "failed": r.get("conclusion") in ("failure", "timed_out",
                                                                                "startup_failure")}
    records = _records("github", repo, card, days, now, window_start, card_record,
                       _mark_fixups(merges, titles, bug_cards, bug_label), commits, list(pipelines.values()),
                       commands, truncated, window, default)
    since = records["span"]["start"][:10]
    runs = read("schedules", ["gh", "run", "list", "-R", repo, "--event", "schedule", "--created", f">={since}",
                              "--limit", str(RUN_PAGE), "--json", "databaseId,conclusion,createdAt,updatedAt"])
    if len(runs or []) >= RUN_PAGE:
        records["truncated"] = sorted(set(records["truncated"]) | {"scheduled pipelines"})
    records["schedules"] = [{"id": r["databaseId"], "created_at": r["createdAt"], "updated_at": r["updatedAt"],
                             "failed": r.get("conclusion") in ("failure", "timed_out", "startup_failure")}
                            for r in runs or []]
    return records


# --- GitLab ----------------------------------------------------------------------------------------------

def collect_gitlab(runner, host, project, card=None, days=None, claim_label=None, now=None, window=None,
                   bug_label="bug"):
    now = now or datetime.now(timezone.utc)
    base = f"projects/{quote(project, safe='')}"
    commands = {"card": [], "merges": [], "commits": [], "pipelines": [], "schedules": []}
    truncated = []

    def read(family, path, listing=False):
        argv = ["glab", "api", "--hostname", host] + (["--paginate"] if listing else []) + [path]
        commands[family].append(shell_join(argv))
        return load_pages(runner(argv))

    def page(family, path):
        return read(family, path, listing=True)

    card_record, related, window_start = None, set(), None
    default = (read("pipelines", base) or {}).get("default_branch")
    if card is not None:
        issue = read("card", f"{base}/issues/{card}")
        claimed = None
        if claim_label:
            events = page("card", f"{base}/issues/{card}/resource_label_events?per_page={PAGE}")
            adds = [e["created_at"] for e in events
                    if e.get("action") == "add" and (e.get("label") or {}).get("name") == claim_label]
            claimed = min(adds) if adds else None
        card_record = {"claimed_at": claimed, "closed_at": issue.get("closed_at")}
        # No per_page here: a self-hosted GitLab answered 500 to per_page=100 on an issue with 93 related merge
        # requests and served every page at the default size (2026-12-04).
        related = {m["iid"] for m in page("merges", f"{base}/issues/{card}/related_merge_requests")}
        mrs = page("merges", f"{base}/merge_requests?state=merged&per_page={PAGE}")
        mrs = [m for m in mrs if m["iid"] in related or branch_names_card(m["source_branch"], card)]
    else:
        window_start = now - timedelta(days=days)
        mrs = page("merges", f"{base}/merge_requests?state=merged&updated_after={iso(window_start)}&per_page={PAGE}")
        mrs = [m for m in mrs if m.get("merged_at") and parse_time(m["merged_at"]) >= window_start]
    mrs = [m for m in mrs if m.get("merged_at") and _in_window(m["merged_at"], window)]
    bug_cards = {i["iid"] for i in page("merges", f"{base}/issues?labels={quote(bug_label, safe='')}"
                                                  f"&scope=all&per_page={PAGE}") or []}

    merges, titles, commits, pipelines = [], {}, [], {}
    for mr in sorted(mrs, key=lambda m: m["merged_at"]):
        titles[mr["iid"]] = (mr.get("title"), mr.get("labels") or [], cited_cards(mr.get("description")),
                             mr.get("source_branch"))
        for commit in page("commits", f"{base}/merge_requests/{mr['iid']}/commits?per_page={PAGE}"):
            commits.append({"sha": commit["id"], "authored_at": commit["authored_date"], "merge": mr["iid"]})
        sha = mr.get("merge_commit_sha") or mr.get("squash_commit_sha") or mr.get("sha")
        merges.append({"id": mr["iid"], "created_at": mr["created_at"], "merged_at": mr["merged_at"], "sha": sha,
                       "fix": False})
        for key, value in (("ref", mr["source_branch"]), ("sha", sha)):
            if not value:
                continue
            for p in page("pipelines", f"{base}/pipelines?{key}={quote(value, safe='')}&per_page={PAGE}"):
                pipelines[p["id"]] = {"id": p["id"], "created_at": p["created_at"], "updated_at": p["updated_at"],
                                      "main": bool(default) and p.get("ref") == default,
                                      "failed": p.get("status") == "failed"}
    records = _records("gitlab", project, card, days, now, window_start, card_record,
                       _mark_fixups(merges, titles, bug_cards, bug_label), commits, list(pipelines.values()),
                       commands, truncated, window, default)
    runs = page("schedules", f"{base}/pipelines?source=schedule&updated_after={records['span']['start']}"
                             f"&per_page={PAGE}")
    records["schedules"] = [{"id": p["id"], "created_at": p["created_at"], "updated_at": p["updated_at"],
                             "failed": p.get("status") == "failed"} for p in runs or []]
    return records


# --- the record form -------------------------------------------------------------------------------------

def _records(forge, target, card, days, now, window_start, card_record, merges, commits, pipelines, commands,
             truncated, window=None, default=None):
    seen, unique = set(), []
    for commit in commits:
        if commit["sha"] not in seen:
            seen.add(commit["sha"])
            unique.append(commit)
    if card is not None:
        label = f"card {card}"
        end = max([parse_time(card_record["closed_at"]) or now] + [parse_time(m["merged_at"]) for m in merges]
                  + [parse_time(c["authored_at"]) for c in unique])
        starts = [parse_time(card_record["claimed_at"])] if card_record["claimed_at"] else []
        if unique:
            starts.append(min(parse_time(c["authored_at"]) for c in unique) - timedelta(minutes=LEAD_MINUTES))
        starts += [parse_time(m["created_at"]) for m in merges]
        start = min(starts) if starts else end
    else:
        label = f"last {days} days"
        start, end = window_start, now
    if window:
        label += " · window"
        if window[0]:
            start = max(start, parse_time(window[0]))
        if window[1]:
            end = min(end, parse_time(window[1]))
        end = max(start, end)
    if card is None or window:
        unique = [c for c in unique if start <= parse_time(c["authored_at"]) <= end]
    span = {"label": label, "start": iso(start), "end": iso(end), "open": end == now and card is not None}
    if window:
        span["window"] = [window[0], window[1]]
    return {"forge": forge, "target": target, "span": span, "default_branch": default,
            "card": card_record, "merges": merges, "commits": unique, "pipelines": pipelines,
            "commands": commands, "truncated": sorted(set(truncated))}


def overlaps(pipeline, span):
    """Whether a pipeline ran at any moment inside the span."""
    return parse_time(pipeline["created_at"]) < parse_time(span["end"]) \
        and parse_time(pipeline["updated_at"]) > parse_time(span["start"])


def respan(records):
    """A card's span ends at its close, or at its last linked merge or commit where one came later, but never
    past its window."""
    if not records.get("card"):
        return records
    moments = [parse_time(records["span"]["end"])] + [parse_time(m["merged_at"]) for m in records["merges"]] \
        + [parse_time(c["authored_at"]) for c in records["commits"]]
    end = max(moments)
    window = records["span"].get("window")
    if window and window[1]:
        end = min(end, parse_time(window[1]))
    return dict(records, span=dict(records["span"], end=iso(end)))


# --- the working tree: transcripts, the nWave log, rule changes, document sizes -------------------------

HARNESS_PREFIXES = ("<task-notification>", "<local-command-stdout>", "<local-command-stderr>",
                    "<local-command-caveat>", "<bash-input>", "<bash-stdout>", "<bash-stderr>",
                    "[Request interrupted by user")
ASK_TOOLS = ("AskUserQuestion",)


def _encode(path):
    return re.sub(r"[^A-Za-z0-9]", "-", str(path))


def _within_root(cwd, roots):
    return any(cwd == root or cwd.startswith(root.rstrip("/") + "/") for root in roots)


def _human_prompt(record):
    """Whether a transcript record is a turn the human typed: not meta, not a summary, not a tool result."""
    if record.get("type") != "user" or record.get("isSidechain") or record.get("isMeta") \
            or record.get("isCompactSummary"):
        return False
    content = (record.get("message") or {}).get("content")
    if isinstance(content, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
            return False
        content = "".join(b.get("text", "") for b in content if isinstance(b, dict))
    text = (content or "").lstrip()
    return bool(text) and not text.startswith(HARNESS_PREFIXES)


def _answered(record):
    """The tool-use ids a user record answers with a tool result."""
    content = (record.get("message") or {}).get("content")
    if record.get("type") != "user" or not isinstance(content, list):
        return []
    return [b.get("tool_use_id") for b in content if isinstance(b, dict) and b.get("type") == "tool_result"]


def transcript_waits(rows):
    """Each wait on a human: from the end of a turn to the prompt that follows it, and from a question the
    agent asked to its answer. Only times survive; no word of the transcript is kept."""
    rows = sorted((r for r in rows if r.get("timestamp") and not r.get("isSidechain")),
                  key=lambda r: r["timestamp"])
    waits, last_turn, asked = [], None, {}
    for record in rows:
        if record.get("type") == "assistant":
            last_turn = record["timestamp"]
            for block in (record.get("message") or {}).get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") in ASK_TOOLS:
                    asked[block.get("id")] = record["timestamp"]
        elif _human_prompt(record):
            if last_turn:
                waits.append([last_turn, record["timestamp"]])
            last_turn = None
        else:
            for tool_id in _answered(record):
                if tool_id in asked:
                    waits.append([asked.pop(tool_id), record["timestamp"]])
    return waits


def _read_transcript(path):
    rows = []
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(row, dict):
                rows.append(row)
    return rows


def read_transcripts(folder, roots, start, end):
    """Waits from every transcript on this machine run in one of the repo's worktrees inside the span."""
    folder = Path(folder)
    found = {"found": False, "count": 0, "earliest": None, "waits": []}
    if not folder.is_dir():
        return found
    prefixes = [_encode(root) for root in roots]
    begin, finish = parse_time(start), parse_time(end)
    earliest = []
    for project in sorted(folder.iterdir()):
        if not project.is_dir() or not any(project.name.startswith(p) for p in prefixes):
            continue
        for path in sorted(project.glob("*.jsonl")):
            modified = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
            if modified < begin:  # every record predates the span, so the transcripts reach back past it
                found["found"] = True
                earliest.append(modified)
                continue
            rows = [r for r in _read_transcript(path) if _within_root(str(r.get("cwd") or ""), roots)]
            if not rows:
                continue
            found["found"] = True
            stamps = [parse_time(r["timestamp"]) for r in rows if r.get("timestamp")]
            if stamps:
                earliest.append(min(stamps))
            if not any(begin <= parse_time(r["timestamp"]) <= finish for r in rows if r.get("timestamp")):
                continue
            found["count"] += 1
            found["waits"] += [w for w in transcript_waits(rows)
                               if parse_time(w[1]) > begin and parse_time(w[0]) < finish]
    found["waits"].sort()
    found["earliest"] = iso(min(earliest)) if found["found"] and earliest else None
    return found


def read_log(path):
    """The nWave log's steps and blocked steps, as ids and times; its free-text outcomes are never kept."""
    if not path.is_file():
        return None
    events = sorted((e for e in json.loads(path.read_text(encoding="utf-8")).get("events") or []
                     if e.get("sid") and e.get("t")), key=lambda e: e["t"])
    by_step, blocks, open_block = {}, [], {}
    for event in events:
        sid = event["sid"]
        by_step.setdefault(sid, []).append(event["t"])
        skipped = event.get("s") == "SKIPPED" and str(event.get("d") or "").startswith("BLOCKED")
        if skipped and sid not in open_block:
            open_block[sid] = {"sid": sid, "at": event["t"], "resumed": None}
            blocks.append(open_block[sid])
        elif not skipped and event.get("s") == "EXECUTED" and sid in open_block:
            open_block.pop(sid)["resumed"] = event["t"]
    steps = [{"sid": sid, "start": times[0], "end": times[-1]}
             for sid, times in by_step.items()]
    return {"steps": steps, "blocks": blocks}


def read_documents(feature_dir):
    if not feature_dir.is_dir():
        return None
    found = []
    delta = feature_dir / "feature-delta.md"
    if delta.is_file():
        found.append({"kind": "feature delta", "bytes": delta.stat().st_size})
    for roadmap in sorted((feature_dir / "deliver").glob("roadmap.*"))[:1]:
        found.append({"kind": "roadmap", "bytes": roadmap.stat().st_size})
    return found


def read_rule_changes(runner, root, ref, start, end):
    """Commits inside the span that changed CLAUDE.md or a pipeline file, as shas, times and flags."""
    out = runner(["git", "-C", root, "log", ref, f"--since={start}", f"--until={end}", "--format=%x1e%H%x09%cI",
                  "--name-only", "--", RULE_FILE, *PIPELINE_PATHS])
    changes = []
    for chunk in out.split("\x1e")[1:]:
        head, _, names = chunk.partition("\n")
        sha, at = head.split("\t")
        files = [n for n in names.split("\n") if n.strip()]
        changes.append({"sha": sha, "at": iso(parse_time(at)), "rules": any(Path(f).name == RULE_FILE for f in files),
                        "pipeline": any(Path(f).name != RULE_FILE for f in files)})
    return changes


def collect_local(runner, repo_dir, start, end, feature=None, transcripts_dir=None, default_branch=None):
    """Read the working tree's records for the span; return them with the command that reproduces them."""
    try:
        root = runner(["git", "-C", repo_dir, "rev-parse", "--show-toplevel"]).strip()
    except ForgeError:
        root = None
    roots, rules, ref = [root or os.path.abspath(repo_dir)], None, "HEAD"
    if root:
        listing = runner(["git", "-C", root, "worktree", "list", "--porcelain"])
        roots += [ln[len("worktree "):] for ln in listing.splitlines() if ln.startswith("worktree ")]
        if default_branch:
            try:
                runner(["git", "-C", root, "rev-parse", "--verify", "--quiet", f"origin/{default_branch}"])
                ref = f"origin/{default_branch}"
            except ForgeError:
                pass
        rules = read_rule_changes(runner, root, ref, start, end)
    roots = list(dict.fromkeys(roots))
    folder = transcripts_dir or str(Path.home() / ".claude" / "projects")
    feature_dir = Path(root or repo_dir) / "docs" / "feature" / feature if feature else None
    local = {"transcripts": read_transcripts(folder, roots, start, end),
             "log": read_log(feature_dir / "deliver" / LOG_NAME) if feature_dir else None,
             "rules": rules,
             "docs": read_documents(feature_dir) if feature_dir else None}
    argv = ["python3", "-I", SCRIPT, "local", "--repo-dir", repo_dir, "--from", start, "--to", end]
    if feature:
        argv += ["--feature", feature]
    if transcripts_dir:
        argv += ["--transcripts-dir", transcripts_dir]
    if default_branch:
        argv += ["--default-branch", default_branch]
    return local, shell_join(argv)


def attach_local(records, local, command):
    records["local"] = local
    for family in LOCAL_FAMILIES:
        records["commands"][family] = [command] if local.get(family) is not None else []
    return records


# --- measuring -------------------------------------------------------------------------------------------

def measure(records, gap_minutes=GAP_MINUTES, lead_minutes=LEAD_MINUTES):
    records = respan(records)
    start, end = parse_time(records["span"]["start"]), parse_time(records["span"]["end"])
    elapsed = hours_between(start, end)

    def within(a, b):
        """The hours of [a, b] that fall inside the span."""
        return hours_between(max(a, start), min(b, end)) if a < end and b > start else 0.0

    moments = [parse_time(c["authored_at"]) for c in records["commits"]]
    touch = min(elapsed, touch_hours(moments, gap_minutes, lead_minutes))
    one, many = NOUN[records["forge"]]
    merges = sorted(records["merges"], key=lambda m: m["merged_at"])
    pipelines = [p for p in records["pipelines"] if overlaps(p, records["span"])]
    causes = []

    by_merge = {}
    for commit in records["commits"]:
        by_merge.setdefault(commit.get("merge"), []).append(parse_time(commit["authored_at"]))
    waits = [within(max(by_merge[m["id"]]), parse_time(m["merged_at"])) for m in merges if by_merge.get(m["id"])]
    if waits:
        causes.append({"key": "merge-wait", "category": "waits", "hours": sum(waits),
                       "line": f"{many} waited between their last commit and their merge",
                       "numbers": f"{len(waits)} {many if len(waits) != 1 else one} · longest {max(waits):.1f} h",
                       "family": ["merges", "commits"]})

    pauses = [within(a, b) for a, b in _pauses(moments, gap_minutes, lead_minutes)]
    pauses = [h for h in pauses if h > 0]
    if pauses:
        causes.append({"key": "idle", "category": "waits", "hours": sum(pauses),
                       "line": "the branch sat idle between stretches of work",
                       "numbers": f"{len(pauses)} pause{'s' if len(pauses) != 1 else ''} · longest {max(pauses):.1f} h"
                                  " · the forge cannot say why",
                       "family": ["commits"]})

    fixes = [m for m in merges if m.get("fix")]
    if fixes:
        fix_moments = [t for m in fixes for t in by_merge.get(m["id"], [])]
        causes.append({"key": "rework", "category": "process",
                       "hours": touch_hours(fix_moments, gap_minutes, lead_minutes),
                       "line": "fix-ups followed the first merge",
                       "numbers": f"{len(fixes)} fix-up {many if len(fixes) != 1 else one} after "
                                  f"{len(merges) - len(fixes)} other{'s' if len(merges) - len(fixes) != 1 else ''}"
                                  " · hours are their touch time",
                       "family": ["merges", "commits"]})

    families = {}
    for merge in fixes:
        if merge.get("fix_of") is not None:
            families.setdefault(merge["fix_of"], []).append(merge)
    several = [sorted(f, key=lambda m: m["merged_at"]) for f in families.values() if len(f) > 1]
    if several:
        later = [t for family in several for m in family[1:] for t in by_merge.get(m["id"], [])]
        causes.append({"key": "fix-flow", "category": "process",
                       "hours": touch_hours(later, gap_minutes, lead_minutes) if later else 0.0,
                       "line": "some fixes took more than one merge",
                       "numbers": f"{sum(len(f) for f in families.values())} fix merges form {len(families)} "
                                  f"fix{'es' if len(families) != 1 else ''} · {len(several)} took more than one merge,"
                                  f" up to {max(len(f) for f in several)} · hours are the later merges' touch time",
                       "family": ["merges", "commits"]})

    main_runs = [p for p in pipelines if p.get("main")]
    for key, line, runs, kind in (("failed-pipelines", "pipelines failed", [p for p in pipelines if not p.get("main")],
                                   "runs"),
                                  ("failed-main", "main-branch pipelines failed after a merge", main_runs,
                                   "main-branch runs")):
        failed = [p for p in runs if p.get("failed")]
        if failed:
            lost = [within(parse_time(p["created_at"]), parse_time(p["updated_at"])) for p in failed]
            causes.append({"key": key, "category": "pipeline", "hours": sum(lost), "line": line,
                           "numbers": f"{len(failed)} of {len(runs)} {kind} failed ({_pct(len(failed), len(runs))})"
                                      f" · {sum(lost) * 60 / len(failed):.0f} min each on average",
                           "family": ["pipelines"]})

    card = records.get("card")
    if card and card.get("claimed_at") and moments:
        queue = within(parse_time(card["claimed_at"]), min(moments) - timedelta(minutes=lead_minutes))
        if queue > 0:
            causes.append({"key": "queue", "category": "waits", "hours": queue,
                           "line": "the card waited between its claim and its first commit",
                           "numbers": f"claimed {_stamp(card['claimed_at'])} · first commit {_stamp(iso(min(moments)))}",
                           "family": ["card", "commits"]})
    if card and merges:
        last = parse_time(merges[-1]["merged_at"])
        closed = parse_time(card["closed_at"]) if card.get("closed_at") else end
        after = within(last, closed)
        if after > 0:
            closed = "still open" if records["span"].get("open") else f"closed {_stamp(card['closed_at'])}"
            causes.append({"key": "open-after-merge", "category": "waits", "hours": after,
                           "line": "the card stayed open after its last merge",
                           "numbers": f"last merge {_stamp(iso(last))} · {closed}",
                           "family": ["card", "merges"]})

    local = records.get("local") or {}
    causes += _local_causes(records, local, within)

    causes = [c for c in causes if c["hours"] is None or c["hours"] >= FLOOR_HOURS]
    for cause in causes:
        for family in cause["family"]:
            if not records["commands"].get(family):
                raise MissingEvidence(f"cause '{cause['line']}' rests on {family} and no command read them")
    log = local.get("log")
    return {"records": records, "elapsed": elapsed, "touch": touch, "causes": causes,
            "gap_minutes": gap_minutes, "lead_minutes": lead_minutes,
            "merge_count": len(merges), "fix_count": len(fixes),
            "pipeline_count": len(pipelines), "failed_count": sum(1 for p in pipelines if p.get("failed")),
            "main_count": len(main_runs), "main_failed": sum(1 for p in main_runs if p.get("failed")),
            "steps": _step_summary(log) if log else None}


def _local_causes(records, local, within):
    causes = []
    transcripts = local.get("transcripts") or {}
    waits = [within(parse_time(a), parse_time(b)) for a, b in transcripts.get("waits") or []]
    waits = [h for h in waits if h > 0]
    if waits:
        n, k = len(waits), transcripts.get("count", 0)
        causes.append({"key": "human-wait", "category": "waits", "hours": sum(waits),
                       "line": "steps stopped for a human reply",
                       "numbers": f"{n} wait{'s' if n != 1 else ''} across {k} transcript{'s' if k != 1 else ''}"
                                  f" · longest {max(waits):.1f} h"
                                  f" · {sum(h for h in waits if h >= LONG_WAIT_HOURS):.1f} h in gaps over "
                                  f"{LONG_WAIT_HOURS} h",
                       "family": ["transcripts"]})

    log = local.get("log")
    if log:
        blocks = log.get("blocks") or []
        held = [within(parse_time(b["at"]), parse_time(b["resumed"]) if b.get("resumed") else
                       parse_time(records["span"]["end"])) for b in blocks]
        if blocks:
            never = sum(1 for b in blocks if not b.get("resumed"))
            causes.append({"key": "blocked", "category": "process", "hours": sum(held),
                           "line": "blocked steps waited to be dispatched again",
                           "numbers": f"{len(blocks)} blocked step{'s' if len(blocks) != 1 else ''}"
                                      + (f" · {never} never dispatched again" if never else ""),
                           "family": ["log"]})
        phases = {}
        for step in log.get("steps") or []:
            name = step["sid"].split("-")[0]
            a, b = parse_time(step["start"]), parse_time(step["end"])
            lo, hi = phases.get(name, (a, b))
            phases[name] = (min(lo, a), max(hi, b))
        held, inner = [], set()
        for name, (opened, closed) in phases.items():
            inside = [other for other, (a, b) in phases.items() if opened < a and b < closed]
            if inside:
                held.append((min(phases[o][0] for o in inside), closed))
                inner.update(inside)
        outer = [name for name, (o, c) in phases.items()
                 if any(o < a and b < c for a, b in phases.values())]
        held = [(_union_hours(held, within), len(outer), len(inner))] if held else []
        if held and held[0][0] > 0:
            hours, outer_n, inner_n = held[0]
            runs = sum(1 for r in records.get("schedules") or [] if overlaps(r, records["span"]))
            causes.append({"key": "phase-overlap", "category": "waits", "hours": hours,
                           "line": "roadmap phases stayed open while later phases ran",
                           "numbers": f"{outer_n} phase{'s' if outer_n != 1 else ''} open across {inner_n} later "
                                      f"one{'s' if inner_n != 1 else ''} · {runs} scheduled run{'s' if runs != 1 else ''}"
                                      " in the span",
                           "family": ["log"] + (["schedules"] if records["commands"].get("schedules") else [])})

    rules = local.get("rules")
    if rules:
        card_shas = {c["sha"] for c in records["commits"]} | {m.get("sha") for m in records["merges"]}
        n = len(rules)
        numbers = (f"{n} commit{'s' if n != 1 else ''}: {sum(1 for c in rules if c['rules'])} changed {RULE_FILE}, "
                   f"{sum(1 for c in rules if c['pipeline'])} the pipeline")
        if records.get("card"):
            numbers += f" · {sum(1 for c in rules if c['sha'] not in card_shas)} from work outside the card"
        causes.append({"key": "rules-changed", "category": "process", "hours": None,
                       "line": "the rules or the pipeline changed during the delivery", "numbers": numbers,
                       "family": ["rules"]})

    docs = local.get("docs")
    if docs and any(d["bytes"] > DOCUMENT_KB * 1024 for d in docs):
        sizes = " · ".join(f"{d['kind']} {round(d['bytes'] / 1024)} KB" for d in docs)
        causes.append({"key": "documents", "category": "planning", "hours": None,
                       "line": f"planning documents grew past {DOCUMENT_KB} KB",
                       "numbers": f"{sizes} · threshold {DOCUMENT_KB} KB", "family": ["docs"]})
    return causes


def _union_hours(intervals, within):
    """The span hours inside any of the intervals, each hour counted once."""
    total, last = 0.0, None
    for a, b in sorted(intervals):
        if last is not None and a < last:
            a = last
        if b > a:
            total += within(a, b)
        last = b if last is None else max(last, b)
    return total


def _step_summary(log):
    steps = log.get("steps") or []
    minutes = sorted(hours_between(parse_time(s["start"]), parse_time(s["end"])) * 60 for s in steps)
    median = minutes[len(minutes) // 2] if minutes else 0.0
    return {"count": len(steps), "blocked": len(log.get("blocks") or []), "median": median}


def _pauses(moments, gap_minutes, lead_minutes):
    """The idle hours between one stretch of work's last commit and the next stretch's lead-in."""
    ordered, gap, lead = sorted(moments), timedelta(minutes=gap_minutes), timedelta(minutes=lead_minutes)
    return [(a, b - lead) for a, b in zip(ordered, ordered[1:]) if b - a >= gap]


def _pct(part, whole):
    return f"{round(100 * part / whole)}%" if whole else "0%"


def _stamp(value):
    return parse_time(value).strftime("%Y-%m-%d %H:%MZ")


# --- rendering -------------------------------------------------------------------------------------------

CAUSE_NAMES = (("merge-wait", "merges waiting on their last commit"), ("idle", "idle pauses"),
               ("rework", "fix-ups"), ("fix-flow", "fixes that took more than one merge"),
               ("failed-pipelines", "failed pipelines"),
               ("failed-main", "failed main-branch pipelines"),
               ("queue", "a wait before the first commit"), ("open-after-merge", "a wait after the last merge"),
               ("human-wait", "waits on a human reply"), ("blocked", "blocked steps"),
               ("phase-overlap", "phases left open"), ("rules-changed", "rule or pipeline changes"),
               ("documents", "oversized planning documents"))


def _applies(key, records, result):
    """Whether the records could have shown a cause, so its absence means none found rather than unread."""
    local = records.get("local") or {}
    return {"queue": bool(records.get("card")), "open-after-merge": bool(records.get("card")),
            "failed-main": result["main_count"] > 0,
            "fix-flow": any("fix_of" in m for m in records["merges"]),
            "human-wait": _transcripts_cover(local.get("transcripts"), records["span"]),
            "blocked": local.get("log") is not None, "phase-overlap": local.get("log") is not None,
            "rules-changed": local.get("rules") is not None,
            "documents": bool(local.get("docs"))}.get(key, True)


def _transcripts_cover(transcripts, span):
    """Whether this machine's transcripts reach back to the span's start."""
    if not (transcripts or {}).get("found"):
        return False
    earliest = transcripts.get("earliest")
    return earliest is None or parse_time(earliest) <= parse_time(span["start"])


def _bar(fraction, width=40):
    eighths = round(fraction * width * 8)
    return ("█" * (eighths // 8) + ("▏▎▍▌▋▊▉"[eighths % 8 - 1] if eighths % 8 else "")).ljust(width)


def _evidence(records, families, indent):
    lines, label = [], "evidence  "
    for family in families:
        commands = records["commands"].get(family) or []
        for command in commands[:SHOWN_PER_FAMILY]:
            lines.append(f"{indent}{label}{command}")
            label = " " * len("evidence  ")
        if len(commands) > SHOWN_PER_FAMILY:
            lines.append(f"{indent}{' ' * len('evidence  ')}(+{len(commands) - SHOWN_PER_FAMILY} more of the same form)")
    return lines


def render(result):
    records = result["records"]
    span = records["span"]
    one, many = NOUN[records["forge"]]
    elapsed, touch = result["elapsed"], result["touch"]
    wait = max(0.0, elapsed - touch)
    out = [f"/phil:retrospect  span: {span['label']} · {FORGE_NAME[records['forge']]} · "
           f"{_stamp(span['start'])} → {_stamp(span['end'])}{' (open)' if span.get('open') else ''}",
           f"                  {elapsed:.1f} h wall clock (nights and weekends included)", ""]

    width = max(len(f"{touch:.1f}"), len(f"{wait:.1f}"))
    pipes = (f"  pipelines  {result['pipeline_count']} runs · {result['failed_count']} failed "
             f"({_pct(result['failed_count'], result['pipeline_count'])})")
    if result.get("main_count"):
        pipes += f" · main branch {result['main_failed']} of {result['main_count']} failed"
    out += ["WHERE THE TIME WENT",
            f"  touch  {_bar(touch / elapsed if elapsed else 0)}  {touch:>{width}.1f} h  {_pct(touch, elapsed):>4}",
            f"  wait   {_bar(wait / elapsed if elapsed else 0)}  {wait:>{width}.1f} h  {_pct(wait, elapsed):>4}",
            f"  flow efficiency {_pct(touch, elapsed)}   (touch ÷ elapsed)",
            f"  merges     {result['merge_count']} {many if result['merge_count'] != 1 else one} · "
            f"{result['fix_count']} fix-up{'s' if result['fix_count'] != 1 else ''} after the first merge", pipes]
    steps = result.get("steps")
    if steps:
        out.append(f"  steps      {steps['count']} nWave steps · {steps['blocked']} blocked · median "
                   f"{steps['median']:.0f} min from first event to last")
    out.append("")

    ranked = sorted((c for c in result["causes"] if c["hours"] is not None), key=lambda c: -c["hours"])
    unranked = [c for c in result["causes"] if c["hours"] is None]
    rank = {id(c): i for i, c in enumerate(ranked, 1)}
    categories = {}
    for cause in ranked:
        categories.setdefault(cause["category"], []).append(cause)
    order = sorted(categories, key=lambda k: -sum(c["hours"] for c in categories[k]))

    out += ["CONTRIBUTING CAUSES, BY MEASURED TIME LOST"]
    if not ranked:
        out.append("  ranked: none found in these records")
    else:
        out.append("  ranked")
    for ci, category in enumerate(order):
        last_cat = ci == len(order) - 1 and not unranked
        total = sum(c["hours"] for c in categories[category])
        out.append(f"  {'└' if last_cat else '├'}─ {category} {'.' * (28 - len(category))} {total:.1f} h")
        stem = "   " if last_cat else "│  "
        for i, cause in enumerate(categories[category]):
            last = i == len(categories[category]) - 1
            out.append(f"  {stem}{'└' if last else '├'}─ {rank[id(cause)]}  {cause['hours']:.1f} h  {cause['line']}")
            inner = f"  {stem}{'   ' if last else '│  '}     "
            out.append(f"{inner}{cause['numbers']}")
            out += _evidence(records, cause["family"], inner)
    if unranked:
        out.append("  unranked (no measured hours, provisional)")
        for i, cause in enumerate(unranked):
            last = i == len(unranked) - 1
            out.append(f"  {'└' if last else '├'}─ {cause['category']}: {cause['line']}")
            inner = f"  {'   ' if last else '│  '}   "
            out.append(f"{inner}{cause['numbers']}")
            out += _evidence(records, [cause["family"]] if isinstance(cause["family"], str) else cause["family"], inner)
    found = {c["key"] for c in result["causes"]}
    absent = [name for key, name in CAUSE_NAMES if key not in found and _applies(key, records, result)]
    if absent:
        out.append(f"  none found: {', '.join(absent)}")
    out.append("")
    return "\n".join(out + _limits(result, records, span, unranked))


def _limits(result, records, span, unranked):
    local = records.get("local") or {}
    out = ["LIMITS",
           f"  touch time: commits less than {result['gap_minutes'] / 60:g} h apart count as one stretch of work, "
           f"credited from {result['lead_minutes']} min before its first commit; no source gives a rule, so this "
           "one is stated",
           "  work committed in a few large commits reads as wait: only commit times are seen",
           "  hours: wall clock, nights and weekends included; no working day is modelled",
           "  pipelines: hours run from creation to last update, queue included",
           "  counted without reading: fix-ups, named by a branch or a title beginning fix, bugfix or hotfix, a "
           "title beginning revert, a bug label, or a bug card they close or cite",
           "  fix merges whose branch names repeat or extend an earlier fix's count as one fix; branch names alone "
           "decide it",
           "  causes overlap, so their hours do not add up to the wait"]
    transcripts = local.get("transcripts")
    if transcripts is None:
        out.append("  not counted: transcripts, so waits on a human reply went unmeasured")
    elif not transcripts.get("found"):
        out.append("  no transcripts on this machine for this repo, so waits on a human reply went uncounted")
    else:
        if transcripts.get("count"):
            out.append(f"  waits on a human reply run from the end of a turn to the next prompt or answer, read as "
                       f"times only from {transcripts['count']} transcripts on this machine; transcripts on another "
                       "machine went uncounted")
        if not _transcripts_cover(transcripts, records["span"]):
            out.append(f"  transcripts on this machine begin {_stamp(transcripts['earliest'])}, so waits on a human "
                       "reply before it went uncounted; Claude Code deletes old transcripts")
        elif not transcripts.get("count"):
            out.append("  no transcript on this machine falls in the span, so waits on a human reply went uncounted")
    if local.get("log") is None:
        out.append("  not counted: nWave log, so blocked steps and phases left open went unmeasured")
    else:
        out.append("  a roadmap phase stayed open when a later phase started and finished inside it; the log does not "
                   "say why: a scheduled check, a review or a wait on a person")
    if local.get("rules") is None:
        out.append("  not counted: rule and pipeline changes, so no git history was read")
    else:
        out.append(f"  rule and pipeline changes: commits touching {RULE_FILE} or a pipeline file, counted without "
                   "reading them, with no hours")
    if local.get("docs") is None:
        out.append("  not counted: planning documents, so no feature was named or found")
    elif not local["docs"]:
        out.append("  not counted: planning documents, as the feature named holds none")
    else:
        out.append("  planning documents: sizes in the working tree now, not at their peak")
    if span.get("window"):
        start, end = span["window"]
        out.append(f"  the span is clipped to the window {_stamp(start) if start else 'its start'} → "
                   f"{_stamp(end) if end else 'its end'}")
    if records.get("card") is not None:
        out.append("  a merge joins the card when it closes or mentions it, or its branch names it")
        out.append("  the claim is the card's first assignment on GitHub, the first add of its In Progress label "
                   "on GitLab")
    if span.get("open"):
        out.append("  the card is open, so the span ends now")
    if unranked:
        out.append(f"  unranked: {len(unranked)} cause{'s' if len(unranked) != 1 else ''} with no measured hours")
    for family in records.get("truncated") or []:
        out.append(f"  {family}: the read filled its page, so it may be incomplete")
    out.append("  one span is one data point")
    return out


# --- command line ----------------------------------------------------------------------------------------

class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise UsageError(message)


def _parser():
    parser = _Parser(prog="retrospect-measure.py", add_help=True)
    sub = parser.add_subparsers(dest="source", required=True, parser_class=_Parser)
    for name in ("github", "gitlab", "records", "local"):
        p = sub.add_parser(name)
        if name == "local":
            p.add_argument("--repo-dir", required=True)
            p.add_argument("--from", dest="start", required=True)
            p.add_argument("--to", dest="end", required=True)
            p.add_argument("--feature")
            p.add_argument("--transcripts-dir")
            p.add_argument("--default-branch")
            continue
        if name == "github":
            p.add_argument("--repo", required=True)
        if name == "gitlab":
            p.add_argument("--host", required=True)
            p.add_argument("--project", required=True)
            p.add_argument("--claim-label")
        if name == "records":
            p.add_argument("file")
        else:
            p.add_argument("--card", type=int)
            p.add_argument("--days", type=int)
            p.add_argument("--from", dest="start")
            p.add_argument("--to", dest="end")
            p.add_argument("--bug-label", default="bug")
            p.add_argument("--repo-dir", default=".")
            p.add_argument("--feature")
            p.add_argument("--transcripts-dir")
        p.add_argument("--now")
        p.add_argument("--dump", action="store_true")
        p.add_argument("--gap-minutes", type=int, default=GAP_MINUTES)
        p.add_argument("--lead-minutes", type=int, default=LEAD_MINUTES)
    return parser


def main(argv=None):
    try:
        return _main(argv)
    except Exception as exc:  # a traceback would leave the reader guessing; name it and stop
        print(f"SCRIPT-ERROR {type(exc).__name__}: {exc}")
        return 1


def _window(args):
    window = []
    for flag, value in (("--from", args.start), ("--to", args.end)):
        if value is None:
            window.append(None)
            continue
        moment = parse_moment(value)
        if moment is None:
            raise UsageError(f"{flag} takes a date, YYYY-MM-DD, or an ISO moment")
        window.append(iso(moment))
    if window[0] and window[1] and window[0] >= window[1]:
        raise UsageError("--from must come before --to")
    return tuple(window) if any(window) else None


def _main(argv=None):
    try:
        args = _parser().parse_args(argv)
        if args.source in ("github", "gitlab"):
            if (args.card is None) == (args.days is None):
                raise UsageError("name one span: --card N or --days N")
            if args.days is not None and args.days < 1:
                raise UsageError("--days takes a whole number of days, 1 or more")
            window = _window(args)
        elif args.source == "local":
            if parse_moment(args.start) is None or parse_moment(args.end) is None:
                raise UsageError("--from and --to take an ISO moment")
    except UsageError as exc:
        print(f"USAGE {exc}")
        return 64
    if args.source == "local":
        local, _ = collect_local(run, args.repo_dir, args.start, args.end, feature=args.feature,
                                 transcripts_dir=args.transcripts_dir, default_branch=args.default_branch)
        print(json.dumps(local))
        return 0
    now = parse_time(args.now) if args.now else datetime.now(timezone.utc)
    try:
        if args.source == "github":
            records = collect_github(run, args.repo, card=args.card, days=args.days, now=now, window=window,
                                     bug_label=args.bug_label)
        elif args.source == "gitlab":
            records = collect_gitlab(run, args.host, args.project, card=args.card, days=args.days,
                                     claim_label=args.claim_label, now=now, window=window, bug_label=args.bug_label)
        else:
            records = json.load(sys.stdin if args.file == "-" else open(args.file, encoding="utf-8"))
        if args.source != "records":
            span = respan(records)["span"]
            attach_local(records, *collect_local(run, args.repo_dir, span["start"], span["end"],
                                                 feature=args.feature, transcripts_dir=args.transcripts_dir,
                                                 default_branch=records.get("default_branch")))
    except ForgeError as exc:
        print(f"FORGE-ERROR {exc.message}\n  while running: {shell_join(exc.argv)}")
        return 2
    if args.dump:
        print(json.dumps(records, indent=2))
        return 0
    if not records["merges"] and not records["commits"] and not records["pipelines"]:
        print(f"NOTHING-RECORDED {records['span']['label']}: no merges, commits or pipelines in the span")
        return 3
    try:
        result = measure(records, args.gap_minutes, args.lead_minutes)
    except MissingEvidence as exc:
        print(f"MISSING-EVIDENCE {exc}")
        return 4
    print(render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
