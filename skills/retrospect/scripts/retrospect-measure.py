#!/usr/bin/env python3
"""Measure where a span's time went, from the forge alone, for `/phil:retrospect` (slice 01).

    retrospect-measure.py github --repo <owner/repo> (--card N | --days N)
    retrospect-measure.py gitlab --host <host> --project <group/project> (--card N | --days N)
                                 [--claim-label <the status family's In Progress label>]
    retrospect-measure.py records <file|->           # measure records an earlier run dumped
    common: [--dump] [--now <ISO>] [--gap-minutes 120] [--lead-minutes 30]

The script makes every read itself and keeps the exact command behind each record family, so every
cause it prints carries the command that reproduces its numbers; a cause whose family names no command is
refused (MISSING-EVIDENCE), never printed. Both forges normalize to one record form, which holds no
person, no title and no message: only ids, timestamps and flags.

Touch time is this script's own rule, because no source gives one (docs/research/retrospect/): commits
less than --gap-minutes apart join one stretch of work, and each stretch counts from --lead-minutes before
its first commit to its last. The report states the rule in its limits.

Exit: 0 report printed · 2 FORGE-ERROR, quoting the forge · 3 NOTHING-RECORDED · 4 MISSING-EVIDENCE ·
64 usage. It reads and never writes: every gh call is a read, every glab call a GET naming its host.
"""

from __future__ import annotations

import argparse
import json
import re
import shlex
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from urllib.parse import quote

GAP_MINUTES = 120
LEAD_MINUTES = 30
PAGE = 100
PR_PAGE = 1000
RUN_PAGE = 200
SHOWN_PER_FAMILY = 3
GH_COMMIT_CAP = 100  # `gh pr view --json commits` asks for commits(first: 100) and never pages (gh, 2026-12-04)
FLOOR_HOURS = 0.05  # under three minutes, a cause is noise and prints as none found

CARD_QUERY = (
    "query($o:String!,$r:String!,$n:Int!){ repository(owner:$o,name:$r){ issue(number:$n){ createdAt closedAt "
    "timelineItems(first:100, itemTypes:[ASSIGNED_EVENT,CROSS_REFERENCED_EVENT,CONNECTED_EVENT,CLOSED_EVENT]){ "
    "totalCount nodes { __typename ... on AssignedEvent { createdAt } ... on ClosedEvent { createdAt } "
    "... on ConnectedEvent { createdAt subject { ... on PullRequest { number } } } "
    "... on CrossReferencedEvent { createdAt isCrossRepository source { ... on PullRequest { number } } } } } } } }"
)

NOUN = {"github": ("pull request", "pull requests"), "gitlab": ("merge request", "merge requests")}
FORGE_NAME = {"github": "GitHub", "gitlab": "GitLab"}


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


# --- what belongs to a card, and what is a fix-up -------------------------------------------------------

def branch_names_card(branch, card):
    """A branch names card N when it carries `issue-N` as a whole segment, or starts `N-` (GitLab's own)."""
    return bool(re.search(rf"(?:^|[/-])issue-{card}(?:-|$)", branch) or re.match(rf"{card}-", branch))


FIX_TITLE = re.compile(r"^\s*(?:revert|(?:hot|bug)?fix(?:es|ed)?)\b", re.I)


def is_fix(title, labels):
    """A fix-up is named by its title's first word or a `bug` label; the change itself is never read."""
    return bool(FIX_TITLE.match(title or "")) or any(str(label).lower() == "bug" for label in labels)


def _mark_fixups(merges, titles):
    """Flag each merge after the span's first as a fix-up by its title; the titles are then dropped."""
    if not merges:
        return merges
    first = min(m["merged_at"] for m in merges)
    for merge in merges:
        title, labels = titles[merge["id"]]
        merge["fix"] = merge["merged_at"] != first and is_fix(title, labels)
    return merges


# --- GitHub ----------------------------------------------------------------------------------------------

def collect_github(runner, repo, card=None, days=None, now=None):
    now = now or datetime.now(timezone.utc)
    owner, name = repo.split("/", 1)
    commands = {"card": [], "merges": [], "commits": [], "pipelines": []}
    truncated = []

    def read(family, argv):
        commands[family].append(shell_join(argv))
        return json.loads(runner(argv) or "null")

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
        pr_argv = ["gh", "pr", "list", "-R", repo, "--state", "merged", "--limit", str(PR_PAGE), "--json",
                   "number,headRefName,createdAt,mergedAt,title,labels,mergeCommit"]
    else:
        window_start = now - timedelta(days=days)
        pr_argv = ["gh", "pr", "list", "-R", repo, "--state", "merged", "--search",
                   f"merged:>={window_start.strftime('%Y-%m-%d')}", "--limit", str(PR_PAGE), "--json",
                   "number,headRefName,createdAt,mergedAt,title,labels,mergeCommit"]
    prs = read("merges", pr_argv)
    if len(prs) >= PR_PAGE:
        truncated.append("pull requests")
    if card is not None:
        prs = [p for p in prs if p["number"] in linked or branch_names_card(p["headRefName"], card)]
    else:
        prs = [p for p in prs if parse_time(p["mergedAt"]) >= window_start]

    merges, titles, commits, pipelines = [], {}, [], {}
    for pr in sorted(prs, key=lambda p: p["mergedAt"]):
        titles[pr["number"]] = (pr.get("title"), [lb.get("name") for lb in pr.get("labels") or []])
        detail = read("commits", ["gh", "pr", "view", str(pr["number"]), "-R", repo, "--json", "commits"])
        shas = []
        for commit in detail.get("commits") or []:
            commits.append({"sha": commit["oid"], "authored_at": commit["authoredDate"], "merge": pr["number"]})
            shas.append(commit["oid"])
        if len(shas) >= GH_COMMIT_CAP:
            truncated.append("commits")
        merges.append({"id": pr["number"], "created_at": pr["createdAt"], "merged_at": pr["mergedAt"],
                       "fix": False})
        sha = (pr.get("mergeCommit") or {}).get("oid")
        for flag, value in (("--branch", pr["headRefName"]), ("--commit", sha)):
            if not value:
                continue
            runs = read("pipelines", ["gh", "run", "list", "-R", repo, flag, value, "--limit", str(RUN_PAGE),
                                      "--json", "databaseId,conclusion,createdAt,updatedAt"])
            if len(runs) >= RUN_PAGE:
                truncated.append("pipelines")
            for r in runs:
                pipelines[r["databaseId"]] = {"id": r["databaseId"], "created_at": r["createdAt"],
                                              "updated_at": r["updatedAt"],
                                              "failed": r.get("conclusion") in ("failure", "timed_out",
                                                                                "startup_failure")}
    return _records("github", repo, card, days, now, window_start, card_record, _mark_fixups(merges, titles),
                    commits, list(pipelines.values()), commands, truncated)


# --- GitLab ----------------------------------------------------------------------------------------------

def collect_gitlab(runner, host, project, card=None, days=None, claim_label=None, now=None):
    now = now or datetime.now(timezone.utc)
    base = f"projects/{quote(project, safe='')}"
    commands = {"card": [], "merges": [], "commits": [], "pipelines": []}
    truncated = []

    def read(family, path, listing=False):
        argv = ["glab", "api", "--hostname", host] + (["--paginate"] if listing else []) + [path]
        commands[family].append(shell_join(argv))
        return load_pages(runner(argv))

    def page(family, path, _noun):
        return read(family, path, listing=True)

    card_record, related, window_start = None, set(), None
    if card is not None:
        issue = read("card", f"{base}/issues/{card}")
        claimed = None
        if claim_label:
            events = page("card", f"{base}/issues/{card}/resource_label_events?per_page={PAGE}", "card timeline")
            adds = [e["created_at"] for e in events
                    if e.get("action") == "add" and (e.get("label") or {}).get("name") == claim_label]
            claimed = min(adds) if adds else None
        card_record = {"claimed_at": claimed, "closed_at": issue.get("closed_at")}
        # No per_page here: a self-hosted GitLab answered 500 to per_page=100 on an issue with 93 related merge
        # requests and served every page at the default size (2026-12-04).
        related = {m["iid"] for m in page("merges", f"{base}/issues/{card}/related_merge_requests", "merge requests")}
        mrs = page("merges", f"{base}/merge_requests?state=merged&per_page={PAGE}", "merge requests")
        mrs = [m for m in mrs if m["iid"] in related or branch_names_card(m["source_branch"], card)]
    else:
        window_start = now - timedelta(days=days)
        mrs = page("merges", f"{base}/merge_requests?state=merged&updated_after={iso(window_start)}&per_page={PAGE}",
                   "merge requests")
        mrs = [m for m in mrs if m.get("merged_at") and parse_time(m["merged_at"]) >= window_start]

    merges, titles, commits, pipelines = [], {}, [], {}
    for mr in sorted((m for m in mrs if m.get("merged_at")), key=lambda m: m["merged_at"]):
        titles[mr["iid"]] = (mr.get("title"), mr.get("labels") or [])
        for commit in page("commits", f"{base}/merge_requests/{mr['iid']}/commits?per_page={PAGE}", "commits"):
            commits.append({"sha": commit["id"], "authored_at": commit["authored_date"], "merge": mr["iid"]})
        merges.append({"id": mr["iid"], "created_at": mr["created_at"], "merged_at": mr["merged_at"], "fix": False})
        sha = mr.get("merge_commit_sha") or mr.get("squash_commit_sha") or mr.get("sha")
        for key, value in (("ref", mr["source_branch"]), ("sha", sha)):
            if not value:
                continue
            for p in page("pipelines", f"{base}/pipelines?{key}={quote(value, safe='')}&per_page={PAGE}",
                          "pipelines"):
                pipelines[p["id"]] = {"id": p["id"], "created_at": p["created_at"], "updated_at": p["updated_at"],
                                      "failed": p.get("status") == "failed"}
    return _records("gitlab", project, card, days, now, window_start, card_record, _mark_fixups(merges, titles),
                    commits, list(pipelines.values()), commands, truncated)


# --- the record form -------------------------------------------------------------------------------------

def _records(forge, target, card, days, now, window_start, card_record, merges, commits, pipelines, commands,
             truncated):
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
        unique = [c for c in unique if start <= parse_time(c["authored_at"]) <= end]
    return {"forge": forge, "target": target,
            "span": {"label": label, "start": iso(start), "end": iso(end), "open": end == now and card is not None},
            "card": card_record, "merges": merges, "commits": unique, "pipelines": pipelines,
            "commands": commands, "truncated": sorted(set(truncated))}


def overlaps(pipeline, span):
    """Whether a pipeline ran at any moment inside the span."""
    return parse_time(pipeline["created_at"]) < parse_time(span["end"]) \
        and parse_time(pipeline["updated_at"]) > parse_time(span["start"])


def respan(records):
    """A card's span ends at its close, or at its last linked merge or commit where one came later."""
    if not records.get("card"):
        return records
    moments = [parse_time(records["span"]["end"])] + [parse_time(m["merged_at"]) for m in records["merges"]] \
        + [parse_time(c["authored_at"]) for c in records["commits"]]
    fixed = dict(records, span=dict(records["span"], end=iso(max(moments))))
    return fixed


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

    failed = [p for p in pipelines if p.get("failed")]
    if failed:
        lost = [within(parse_time(p["created_at"]), parse_time(p["updated_at"])) for p in failed]
        causes.append({"key": "failed-pipelines", "category": "pipeline", "hours": sum(lost),
                       "line": "pipelines failed",
                       "numbers": f"{len(failed)} of {len(pipelines)} runs failed ({_pct(len(failed), len(pipelines))})"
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

    causes = [c for c in causes if c["hours"] is None or c["hours"] >= FLOOR_HOURS]
    for cause in causes:
        for family in cause["family"]:
            if not records["commands"].get(family):
                raise MissingEvidence(f"cause '{cause['line']}' rests on {family} and no command read them")
    return {"records": records, "elapsed": elapsed, "touch": touch, "causes": causes,
            "gap_minutes": gap_minutes, "lead_minutes": lead_minutes,
            "merge_count": len(merges), "fix_count": len(fixes),
            "pipeline_count": len(pipelines), "failed_count": len(failed)}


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
               ("rework", "fix-ups"), ("failed-pipelines", "failed pipelines"),
               ("queue", "a wait before the first commit"), ("open-after-merge", "a wait after the last merge"))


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
    out += ["WHERE THE TIME WENT",
            f"  touch  {_bar(touch / elapsed if elapsed else 0)}  {touch:>{width}.1f} h  {_pct(touch, elapsed):>4}",
            f"  wait   {_bar(wait / elapsed if elapsed else 0)}  {wait:>{width}.1f} h  {_pct(wait, elapsed):>4}",
            f"  flow efficiency {_pct(touch, elapsed)}   (touch ÷ elapsed)",
            f"  merges     {result['merge_count']} {many if result['merge_count'] != 1 else one} · "
            f"{result['fix_count']} fix-up{'s' if result['fix_count'] != 1 else ''} after the first merge",
            f"  pipelines  {result['pipeline_count']} runs · {result['failed_count']} failed "
            f"({_pct(result['failed_count'], result['pipeline_count'])})", ""]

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
    absent = [name for key, name in CAUSE_NAMES if key not in found
              and (records.get("card") or key not in ("queue", "open-after-merge"))]
    if absent:
        out.append(f"  none found: {', '.join(absent)}")
    out.append("")

    out += ["LIMITS",
            f"  touch time: commits less than {result['gap_minutes'] / 60:g} h apart count as one stretch of work, "
            f"credited from {result['lead_minutes']} min before its first commit; no source gives a rule, so this "
            "one is stated",
            "  work committed in a few large commits reads as wait: only commit times are seen",
            "  hours: wall clock, nights and weekends included; no working day is modelled",
            "  pipelines: hours run from creation to last update, queue included",
            "  counted without reading: fix-ups, named by a title's first word or a bug label",
            "  causes overlap, so their hours do not add up to the wait",
            "  not counted: waits the forge cannot see (transcripts, the nWave log, rule and pipeline changes, "
            "document sizes)"]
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
    return "\n".join(out)


# --- command line ----------------------------------------------------------------------------------------

class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise UsageError(message)


def _parser():
    parser = _Parser(prog="retrospect-measure.py", add_help=True)
    sub = parser.add_subparsers(dest="source", required=True, parser_class=_Parser)
    for name in ("github", "gitlab", "records"):
        p = sub.add_parser(name)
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


def _main(argv=None):
    try:
        args = _parser().parse_args(argv)
        if args.source != "records" and (args.card is None) == (args.days is None):
            raise UsageError("name one span: --card N or --days N")
        if args.source != "records" and args.days is not None and args.days < 1:
            raise UsageError("--days takes a whole number of days, 1 or more")
    except UsageError as exc:
        print(f"USAGE {exc}")
        return 64
    now = parse_time(args.now) if args.now else datetime.now(timezone.utc)
    try:
        if args.source == "github":
            records = collect_github(run, args.repo, card=args.card, days=args.days, now=now)
        elif args.source == "gitlab":
            records = collect_gitlab(run, args.host, args.project, card=args.card, days=args.days,
                                     claim_label=args.claim_label, now=now)
        else:
            records = json.load(sys.stdin if args.file == "-" else open(args.file, encoding="utf-8"))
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
