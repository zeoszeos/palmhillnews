"""R216: logged resolutions of conflicting sources, reused by later builds."""
import html
import json
import os
import re
from datetime import date, datetime
from pathlib import Path

FROM = "2027-01-03"
# R216 private (Steven, Jan 1, 2027 10:41 PM ET: "Yes, keep it private"): the conflict log holds editorial reasoning and
# lives outside the tracked (public) repo. Location: $PHNEWS_CONFLICT_LOG if set, else the durable private copy
# /workspace/phnews-private/conflict-decisions.json, else the git-ignored <repo>/private-records/conflict-decisions.json.
LOG = "private conflict log (conflict-decisions.json)"
LOG_ENV = "PHNEWS_CONFLICT_LOG"
LOG_DEFAULT = "/workspace/phnews-private/conflict-decisions.json"
LOG_REPO_PRIVATE = "private-records/conflict-decisions.json"
LOG_TRACKED_OLD = "data/conflict-decisions.json"


def log_path(repo=None):
    import os
    env = os.environ.get(LOG_ENV)
    if env:
        return Path(env)
    durable = Path(LOG_DEFAULT)
    if durable.exists() or repo is None:
        return durable
    return Path(repo) / LOG_REPO_PRIVATE


def public_copy_problems(repo):
    """The log must not be back in the tracked repo tree."""
    p = []
    if repo is not None and (Path(repo) / LOG_TRACKED_OLD).exists():
        p.append(f"{LOG_TRACKED_OLD} is present in the repo; the R216 conflict log is private (use {LOG_ENV} or {LOG_DEFAULT})")
    return p
REQUIRED = ("id", "issue_date", "item", "conflicting_sources", "decision", "decided_by", "decided_at", "reasoning")


def _text(v):
    return isinstance(v, str) and bool(v.strip())


def validate(data):
    if not isinstance(data, dict) or not isinstance(data.get("decisions"), list):
        return [f"{LOG} must be an object with a decisions list"]
    p, seen = [], set()
    for i, e in enumerate(data["decisions"]):
        if not isinstance(e, dict):
            p.append(f"entry {i + 1} is not an object")
            continue
        label = e.get("id") if _text(e.get("id")) else f"entry {i + 1}"
        missing = [k for k in REQUIRED if k not in e]
        if missing:
            p.append(f"{label}: missing {', '.join(missing)}")
        for k in ("id", "issue_date", "item", "decision", "decided_by", "reasoning"):
            if k in e and not _text(e[k]):
                p.append(f"{label}: {k} must be non-empty text")
        if _text(e.get("id")):
            if e["id"] in seen:
                p.append(f"{label}: duplicate id")
            seen.add(e["id"])
        try:
            if date.fromisoformat(e.get("issue_date")).isoformat() != e.get("issue_date"):
                raise ValueError()
        except (TypeError, ValueError):
            p.append(f"{label}: issue_date must be YYYY-MM-DD")
        at = e.get("decided_at")
        # Only an automatic decision may lack a time, and it must say why.
        if at is None and "decided_at" in e and e.get("decided_by") == "build (sources agree)" and _text(e.get("decided_at_note")):
            pass
        else:
            try:
                if not _text(at) or datetime.fromisoformat(at).tzinfo is None:
                    raise ValueError()
            except (TypeError, ValueError):
                p.append(f"{label}: decided_at must be an ISO timestamp with a time zone")
        ss = e.get("conflicting_sources")
        if not isinstance(ss, list) or len(ss) < 2:
            p.append(f"{label}: conflicting_sources needs at least two sources")
        else:
            for j, s in enumerate(ss):
                if not isinstance(s, dict) or not _text(s.get("source")) or not _text(s.get("value")):
                    p.append(f"{label}: source {j + 1} needs source and value")
        if "consultation" in e and not _text(e["consultation"]):
            p.append(f"{label}: consultation, when present, must be non-empty text")
        c = e.get("calendar")
        if c is not None:
            ok = isinstance(c, dict) and _text(c.get("name")) and _text(c.get("date")) and c.get("action") in ("select", "expect", "omit")
            if ok:
                try:
                    date.fromisoformat(c["date"])
                    if c["action"] == "omit":
                        re.compile(c["match"])
                        ok = _text(c["match"])
                    else:
                        for k in [c["keep"]] + list(c.get("drop", [])):
                            datetime.strptime(k["start"], "%H:%M")
                            if not _text(k["venue"]):
                                ok = False
                        if c["action"] == "select" and not c.get("drop"):
                            ok = False
                except (KeyError, TypeError, ValueError, AttributeError, re.error):
                    ok = False
            if not ok:
                p.append(f"{label}: malformed calendar action")
    return p


def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8")), None
    except (OSError, ValueError) as ex:
        return None, f"cannot read {path}: {ex}"


def source_index(repo, short):
    path = Path(repo) / "builder" / short / "data" / "source-index.json"
    if not path.exists():
        return {}, None
    data, err = read_json(path)
    if err:
        return {}, err
    if not isinstance(data, dict):
        return {}, f"{path} must be an object"
    return data, None


def load(repo):
    path = log_path(repo)
    data, err = read_json(path)
    if err:
        return [], [err]
    p = validate(data)
    return ([] if p else data["decisions"]), p


def applicable(decisions, issue):
    return [e for e in decisions if e["issue_date"] <= issue]


def problems(repo, issue, short):
    decisions, p = load(repo)
    p = list(p) + public_copy_problems(repo)
    index, err = source_index(repo, short)
    if err:
        p.append(err)
    conflicts = index.get("conflicts", [])
    if not isinstance(conflicts, list):
        return p + ["source index conflicts must be a list"]
    usable = applicable(decisions, issue)
    for c in conflicts:
        ref = c if isinstance(c, str) else (c.get("id") if isinstance(c, dict) else None)
        item = c.get("item") if isinstance(c, dict) else None
        if not _text(ref) and not _text(item):
            p.append(f"malformed source index conflict: {c!r}")
            continue
        if _text(ref):
            found = [e for e in usable if e["id"] == ref]
        else:
            found = [e for e in usable if e["item"] == item]
        if not found:
            p.append(f"conflict {ref or item!r} has no matching decision in {LOG}")
    return p


def require(repo, issue, short):
    p = problems(repo, issue, short)
    if p:
        raise SystemExit("R216: " + "; ".join(p))
    return applicable(load(repo)[0], issue)


def _same(e, c, spec):
    return (e.get("date") == c["date"] and e.get("name") == c["name"]
            and e.get("start") == spec["start"] and e.get("venue") == spec["venue"])


def _omitted(e, c):
    return (str(e.get("date", ""))[:7] == c["date"][:7]
            and bool(re.search(c["match"], str(e.get("name", "")), re.I)))


def apply(events, decisions):
    """Apply logged calendar decisions without changing the saved calendar snapshot."""
    out = list(events)
    for entry in decisions:
        c = entry.get("calendar")
        if not c:
            continue
        if c["action"] == "omit":
            # The rendered guard fails if an omitted item appears; calendar data is not silently removed.
            continue
        same = [e for e in out if e.get("date") == c["date"] and e.get("name") == c["name"]]
        if not same:
            continue  # calendar window no longer contains this event
        kept = [e for e in same if _same(e, c, c["keep"])]
        if len(kept) != 1:
            raise SystemExit(f"R216: {entry['id']}: calendar no longer has exactly one event matching the logged decision; record a new decision")
        if c["action"] == "select":
            out = [e for e in out if not any(_same(e, c, d) for d in c["drop"])]
    return out


def resolve(events, repo, issue, short):
    if issue < FROM:
        return events
    return apply(events, require(repo, issue, short))


def plain(h):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", h)).split())


def sections(page):
    out = []
    # The SEND copy carries dark-mode inline styles on the section div (class="canonical-section" style="...").
    for part in re.split(r'<div class="canonical-section"[^>]*>', page)[1:]:
        m = re.search(r'color:#FFFFFF !important;[^>]*>([^<]+)</span>', part)
        if m:
            title = html.unescape(m.group(1)).strip()
        else:
            m = re.search(r'<div class="section-title"[^>]*>(.*?)</div>', part, re.S)
            title = plain(m.group(1)) if m else ""
        out.append((title, part))
    return out


EVENT_SECTIONS = ("Committee & Board Meeting Schedules", "Events - This Week", "Events - Next Week", "Events - Upcoming")


def event_rows(page):
    rows = []
    for title, part in sections(page):
        if title not in EVENT_SECTIONS:
            continue
        matches = list(re.finditer(r'<td valign="top" align="left" style="font-size:15px;[^"]*font-weight:bold;[^"]*">([^<]+)</td>', part))
        for i, m in enumerate(matches):
            end = matches[i + 1].start() if i + 1 < len(matches) else len(part)
            rows.append((title, html.unescape(m.group(1)), plain(part[m.start():end])))
    return rows


def fmt_date(iso):
    d = date.fromisoformat(iso)
    return f"{d:%A}, {d:%b} {d.day}, {d.year}"


def fmt_time(t):
    h, m = map(int, t.split(":"))
    return f"{(h - 1) % 12 + 1}:{m:02d} {'AM' if h < 12 else 'PM'}"


def rendered_problems(page, decisions, windows, venues=None, repo=None, issue=None):
    p = []
    rows = event_rows(page)
    venues = venues or {}
    for entry in decisions:
        c = entry.get("calendar")
        if not c:
            continue
        day = fmt_date(c["date"])
        if c["action"] == "omit":
            bad = [r for r in rows if re.search(c["match"], r[1], re.I)
                   and date.fromisoformat(c["date"]).strftime("%b") in r[2]
                   and str(date.fromisoformat(c["date"]).year) in r[2]]
            if bad:
                p.append(f"{entry['id']}: omitted item is listed: {[r[1] for r in bad]}")
            continue
        in_week = windows["THIS_WEEK"][0] <= c["date"] <= windows["THIS_WEEK"][1]
        in_next = windows["NEXT_WEEK"][0] <= c["date"] <= windows["NEXT_WEEK"][1]
        hits = [r for r in rows if r[1] == c["name"] and day in r[2]]
        if in_week or in_next:
            want = "Events - This Week" if in_week else "Events - Next Week"
            venue = venues.get(c["keep"]["venue"], c["keep"]["venue"])
            if len(hits) != 1 or hits[0][0] != want or venue not in hits[0][2] or (day + " • " + fmt_time(c["keep"]["start"])) not in hits[0][2]:
                p.append(f"{entry['id']}: expected one listing in {want} at {fmt_time(c['keep']['start'])}, {venue}; found {hits}")
        if c["action"] == "select" and repo is not None:
            from bs4 import BeautifulSoup
            d0 = date.fromisoformat(c["date"])
            days = [day, f"{d0:%A}, {d0:%B} {d0.day}, {d0.year}"]
            for kind in ("recurring-activities", "all-events"):
                for order in ("date", "name", "location"):
                    f = Path(repo) / "pages" / f"{issue}-{kind}-by-{order}.html"
                    if not f.exists():
                        p.append(f"{entry['id']}: missing event page {f.name}")
                        continue
                    soup = BeautifulSoup(f.read_text(encoding="utf-8"), "html.parser")
                    found = []
                    for row in soup.select(".ph-row"):
                        heading = row.find_previous(["h2", "h3"])
                        context = row.get_text(" ", strip=True)
                        if heading is not None:
                            context += " | " + heading.get_text(" ", strip=True)
                        if c["name"] in context and any(x in context for x in days):
                            found.append(context)
                    if kind == "recurring-activities" and found:
                        p.append(f"{entry['id']}: resolved event remains on {f.name}: {found}")
                    w = windows["RECURRING"]
                    if kind == "all-events" and w[0] <= c["date"] <= w[1]:
                        keep = c["keep"]
                        venue = venues.get(keep["venue"], keep["venue"])
                        if len(found) != 1 or fmt_time(keep["start"]) not in found[0] or venue not in found[0]:
                            p.append(f"{entry['id']}: expected one selected listing on {f.name}; found {found}")
    return list(dict.fromkeys(p))
