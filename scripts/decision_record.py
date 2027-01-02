#!/usr/bin/env python3
"""R216: internal, plain-English decision record for one newsletter issue. Never deployed."""
import argparse
import hashlib
import json
import os
import re
import sys
import zipfile
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "builder/core"))
sys.path.insert(0, str(HERE / "scripts"))
import conflict_decisions as cd

FOLDER = "private-records"
MARKER = "PHNEWS internal decision record"


def paths(repo, issue):
    base = Path(repo) / FOLDER
    return base / f"decision-record-{issue}.docx", base / f"decision-record-{issue}.md"


def describe(s):
    if not s:
        return "Source not recorded."
    if isinstance(s, str):
        return s
    if s.get("type") == "email":
        return f'Email from {s.get("sender") or "sender not recorded"}, subject "{s.get("subject", "")}", {s.get("date", "date not recorded")}.'
    if s.get("type") == "link":
        return "Palm Hill Link: " + s.get("description", "")
    return s.get("description") or "Source not recorded."


def when(e):
    if not e.get("decided_at"):
        return e.get("decided_at_note") or "time not recorded"
    dt = datetime.fromisoformat(e["decided_at"]).astimezone(ZoneInfo("America/New_York"))
    txt = f"{dt:%b} {dt.day}, {dt.year} at {dt.hour % 12 or 12}:{dt:%M} {dt:%p} ET"
    return txt.replace(" at ", " at around ", 1) if e.get("decided_at_approximate") else txt


def calendar_text(e, snapshot):
    venue = e.get("venue") or e.get("place") or "location not listed"
    time = cd.fmt_time(e["start"]) if e.get("start") else "time not listed"
    if e.get("end"):
        time += " to " + cd.fmt_time(e["end"])
    booking = f', booking {e["bookingId"]}' if e.get("bookingId") else ""
    return f'Tony Ciaramitaro\'s club calendar: "{e["name"]}", {cd.fmt_date(e["date"])}, {time} ET, {venue}{booking} ({snapshot}).'


def build(repo, root, C):
    repo, root = Path(repo), Path(root)
    issue = C.ISSUE
    decisions = cd.require(repo, issue, C.SHORT)
    index, err = cd.source_index(repo, C.SHORT)
    if err:
        raise SystemExit("R216: " + err)
    audit = json.loads((root / f"build-audit-{C.SHORT}.json").read_text(encoding="utf-8"))
    calpath = root / "data" / Path(audit["calendar_file"]).name
    if not calpath.exists():
        calpath = Path(audit["calendar_file"])
    raw = json.loads(calpath.read_text(encoding="utf-8"))["events"]
    events = cd.apply(raw, decisions)
    snapshot = calpath.name
    pull = repo / "builder/calendar-pull" / f"{issue}.json"
    if pull.exists():
        pd = json.loads(pull.read_text(encoding="utf-8"))
        if pd.get("calendar_file") == calpath.name:
            snapshot += "; " + pd.get("footer", "")
    preview = root / f"PHNEWS-{issue}-preview.html"
    page = preview.read_text(encoding="utf-8")

    aliases = {"Communications Committee": "Communications Committee Meeting",
               "Buildings and Grounds Committee Meeting": "Buildings and Grounds Committee Meeting"}
    def norm(n):
        n = n.lower().replace("&", "and").replace("buildings and grounds", "building and grounds")
        n = re.sub(r"\b(committee|meeting)\b", "", n)
        return re.sub(r"[^a-z0-9]", "", n)

    extras = index.get("items", [])
    blocks = [
        ("title", f"PHNEWS Decision Record — {cd.fmt_date(issue)}"),
        ("p", f"{MARKER}. Internal use only; not for the newsletter website. Vol. 1, No. {C.VOL_NO}."),
        ("h1", "Editor's note"),
        ("p", "Steven Leonowicz, as editor, makes the final editorial decisions, as Tony Ciaramitaro, Communications Committee Chair, and the Board president know. These notes explain the reasoning behind those decisions. The aim is to make reasonable choices so the newsletter publishes on time and without encumbrance."),
        ("p", f"This record lists what is in the issue, where each item came from, how conflicting information was resolved, and what was left out. Calendar snapshot: {snapshot}."),
        ("h1", "Items in this issue"),
    ]

    def item(title, sources, note=None, kind="item"):
        text = title + " — " + (" ".join(sources) if sources else "Source not recorded.")
        if note:
            text += " " + note
        blocks.append((kind, text))

    def matching(day, name):
        exact = [e for e in events if e["date"] == day and e["name"] == name]
        if exact:
            return exact
        return [e for e in events if e["date"] == day and norm(e["name"]) == norm(name)]

    def extra_sources(name, section):
        out = []
        for x in extras:
            if x.get("title") == name and (not x.get("section") or x.get("section") == section):
                out += [describe(s) for s in x.get("sources", [])]
        return out

    seen_main = set()
    for key, section in [("meetings", "Committee & Board Meeting Schedules"),
                         ("this_week", "Events - This Week"),
                         ("upcoming", "Events - Next Week")]:
        blocks.append(("h2", section))
        for day, name in audit.get(key, []):
            seen_main.add((day, name))
            es = matching(day, name)
            sources = [calendar_text(e, snapshot) for e in es] + extra_sources(name, section)
            item(name, sources)
        if not audit.get(key):
            blocks.append(("p", "None."))

    rendered = cd.event_rows(page)
    known_sections = {"Committee & Board Meeting Schedules", "Events - This Week", "Events - Next Week", "Events - Upcoming", "Community Notices"}

    headings = list(re.finditer(r'color:#FFFFFF !important;[^>]*>([^<]+)</span>', page))
    page_sections = []
    import html
    for i, m in enumerate(headings):
        end = headings[i + 1].start() if i + 1 < len(headings) else len(page)
        page_sections.append((html.unescape(m.group(1)), page[m.end():end]))

    blocks.append(("h2", "Reports and updates"))
    covered = set()
    for section, content in page_sections:
        if section in known_sections or section in ("Recurring Meetings & Events", "Residents Reference Guide"):
            continue
        text = cd.plain(content)
        found = False
        for x in extras:
            if x.get("section") == section and x.get("title") in text:
                item(x["title"] if x["title"] == section else f'{x["title"]} ({section})', [describe(s) for s in x.get("sources", [])], x.get("note"))
                covered.add((section, x["title"]))
                found = True
        if not found:
            item(section, ["Source not recorded in the source index."])

    blocks.append(("h2", "Community Notices"))
    import source_sections
    notices = source_sections.notice_rows(page)
    for n in notices:
        candidates = [x for x in index.get("notices", []) if x.get("title") == n["title"]]
        linked = [x for x in candidates if any(x.get("page") and x["page"] in l for l in n["links"])]
        chosen = (linked or candidates or [{}])[0]
        source = chosen.get("source")
        if not source:
            # Fall back to the builder's copied email record.
            for w in getattr(C, "WM_COPIES", []):
                title = (w[4].get("title") if len(w) > 4 else None) or w[1]
                if title == n["title"] and any(w[0] in l for l in n["links"]):
                    sender = (w[4].get("sender") if len(w) > 4 else None) or "Palm Hill Webmaster"
                    source = dict(type="email", sender=sender, subject=w[1], date=w[2])
        item(n["title"], [describe(source)] if source else [], chosen.get("note"))
    if not notices:
        blocks.append(("p", "None."))

    standing = [x for x in extras if x.get("section") == "Standing information"]
    if standing:
        blocks.append(("h2", "Standing information"))
        for x in standing:
            item(x["title"], [describe(s) for s in x.get("sources", [])], x.get("note"))

    extra_all = [(day, name) for day, name in audit.get("all_events", []) if (day, name) not in seen_main]
    blocks.append(("h2", "Additional events on the All Events pages"))
    for day, name in extra_all:
        item(name, [calendar_text(e, snapshot) for e in matching(day, name)])
    if not extra_all:
        blocks.append(("p", "None."))

    if index.get("related"):
        blocks.append(("h2", "Related website pages"))
        for x in index["related"]:
            item(x["title"], [describe(x.get("source"))], x.get("note"))

    blocks.append(("h1", "Conflicting information and decisions"))
    if not decisions:
        blocks.append(("p", "No conflicting-source decisions are recorded for this issue."))
    for e in decisions:
        blocks.append(("h2", e["item"]))
        for s in e["conflicting_sources"]:
            value = s["value"] if s.get("description") else '"' + s["value"] + '"'
            blocks.append(("item", f'{s["source"]}: {value}'))
        blocks.append(("p", "Decision: " + e["decision"]))
        blocks.append(("p", f'Decided by: {e["decided_by"]}; {when(e).rstrip(".")}.'))
        blocks.append(("p", "Reason: " + e["reasoning"]))
        if e.get("consultation"):
            blocks.append(("p", "Consultation: " + e["consultation"]))
        if e.get("notes"):
            blocks.append(("p", "Note: " + e["notes"]))
        if e["issue_date"] != issue:
            blocks.append(("p", f'Reused from the decision recorded for the {e["issue_date"]} issue.'))

    blocks.append(("h1", "Items left out or pending"))
    pending = [n for n in index.get("notices", []) if n.get("show") and "pending" in n.get("note", "").lower()]
    if pending:
        blocks.append(("h2", "Currently shown, pending a keep-or-drop decision"))
        for n in pending:
            item(n["title"], [describe(n.get("source"))], n["note"])

    blocks.append(("h2", "Left out of this issue"))
    for x in index.get("omitted", []):
        blocks.append(("item", x["title"] + " — " + (describe(x["source"]) + " " if x.get("source") else "") + "Reason: " + x["reason"]))
    for section, reason in (getattr(C, "HIDE_SECTIONS", None) or {}).items():
        if section == "story" and any(x["title"] == "Community Story" for x in index.get("omitted", [])):
            continue
        blocks.append(("item", f"Hidden section ({section}) — Reason: {reason}"))

    w = C.WINDOWS["RECURRING"]
    logged = {(e["calendar"]["date"], e["calendar"]["name"]) for e in decisions if e.get("calendar")}
    for e in decisions:
        c = e.get("calendar") or {}
        for d in c.get("drop", []):
            for original in raw:
                if (original.get("date") == c.get("date") and original.get("name") == c.get("name")
                        and original.get("start") == d["start"] and original.get("venue") == d["venue"]):
                    item(f'{original["name"]} ({cd.fmt_time(d["start"])}, {d["venue"]})',
                         [calendar_text(original, snapshot)], "Reason: " + e["decision"] + " " + e["reasoning"])
        if c.get("action") == "omit":
            blocks.append(("item", f'{e["item"]} — Reason: {e["decision"]} {e["reasoning"]}'))

    canceled = [e for e in raw if C.WINDOWS["THIS_WEEK"][0] <= e["date"] <= C.WINDOWS["MEETINGS"][1]
                and (e.get("status") == "CANCELLED" or str(e.get("status", "")).upper() == "CANCELED")
                and e.get("name") != "Private Event"]
    if canceled:
        blocks.append(("h2", "Canceled calendar entries"))
        for e in sorted(canceled, key=lambda x: (x["date"], x.get("start") or "")):
            reason = "Canceled on the club calendar."
            if e.get("cancelReason"):
                reason += f' Calendar note: "{e["cancelReason"]}"'
            item(e["name"], [calendar_text(e, snapshot)], "Reason: " + reason)

    dropped = list(getattr(C, "NOTICES_DROPPED", []) or [])
    if dropped:
        blocks.append(("h2", "Older Community Notices not repeated"))
        blocks.append(("p", "These notices are on the issue's drop list. Previous-issue Community Notices drop unless Steven keeps them (R130); their published detail pages and archive entries remain."))
        blocks.append(("p", "; ".join(dropped) + "."))

    blocks.append(("h1", "Appendix: Recurring Meetings & Events"))
    blocks.append(("p", f"These entries are on the issue's recurring-activity pages. Source: Tony Ciaramitaro's club calendar ({snapshot})."))
    rec = repo / "pages" / f"{issue}-recurring-activities-by-date.html"
    count = 0
    if rec.exists():
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(rec.read_text(encoding="utf-8"), "html.parser")
        current = None
        for row in soup.select(".ph-row"):
            h = row.find_previous(["h2", "h3"])
            ht = h.get_text(" ", strip=True) if h else ""
            if ht != current:
                blocks.append(("h2", ht))
                current = ht
            blocks.append(("item", row.get_text(" ", strip=True)))
            count += 1
    if not count:
        blocks.append(("p", "None."))
    return blocks


def write_docx(path, blocks):
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(.75)
        s.left_margin = s.right_margin = Inches(.8)
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)
    doc.styles["Normal"].paragraph_format.space_after = Pt(4)
    for kind, text in blocks:
        if kind == "title":
            doc.add_heading(text, 0)
        elif kind == "h1":
            doc.add_heading(text, 1)
        elif kind == "h2":
            doc.add_heading(text, 2)
        elif kind == "item":
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(3)
            if " — " in text:
                a, b = text.split(" — ", 1)
                p.add_run(a).bold = True
                p.add_run(" — " + b)
            else:
                p.add_run(text)
        else:
            doc.add_paragraph(text)
    doc.core_properties.title = blocks[0][1]
    doc.core_properties.subject = MARKER
    doc.save(path)


def markdown(blocks):
    out = []
    for k, t in blocks:
        prefix = {"title": "# ", "h1": "## ", "h2": "### ", "item": "- ", "p": ""}[k]
        out.append(prefix + t)
    return "\n\n".join(out) + "\n"


def generate(repo, root, C):
    repo = Path(repo)
    blocks = build(repo, root, C)
    docx, md = paths(repo, C.ISSUE)
    docx.parent.mkdir(parents=True, exist_ok=True)
    write_docx(docx, blocks)
    md.write_text(markdown(blocks), encoding="utf-8")
    meta = docx.with_suffix(".json")
    meta.write_text(json.dumps({"issue": C.ISSUE, "content_sha256": digest(blocks)}, indent=2) + "\n", encoding="utf-8")
    return docx


def digest(blocks):
    return hashlib.sha256(json.dumps(blocks, ensure_ascii=False).encode("utf-8")).hexdigest()


def privacy_problems(repo, page=""):
    repo = Path(repo)
    p = []
    cfg, err = cd.read_json(repo / "vercel.json")
    if err:
        return [err]
    if cfg.get("outputDirectory") != "public":
        p.append("Vercel outputDirectory must be public so private decision records are not served")
    cmd = cfg.get("buildCommand", "")
    # Only the existing public source folders may be copied into the deployment output.
    for part in [x.strip() for x in cmd.split("&&")]:
        if part in ("mkdir -p public/pages public/events public/reports",
                    "cp -r pages/. public/pages/", "cp -r events/. public/events/", "cp -r reports/. public/reports/",
                    "node scripts/check_deploy_size.js public"):
            continue
        p.append(f"Vercel build command is not a reviewed public-only copy step: {part}")
    ignore = repo / ".vercelignore"
    lines = ignore.read_text(encoding="utf-8").splitlines() if ignore.exists() else []
    if f"/{FOLDER}" not in [x.strip().rstrip("/") for x in lines] and f"/{FOLDER}/" not in [x.strip() for x in lines]:
        p.append(f".vercelignore must exclude /{FOLDER}")
    root = repo / FOLDER
    if root.is_symlink():
        p.append(f"{FOLDER} must not be a symbolic link")
    for folder in ("public", "pages", "events", "reports"):
        base = repo / folder
        if not base.exists():
            continue
        for dp, dns, fns in os.walk(base):
            if FOLDER in dns:
                p.append(f"private decision-record folder found under {Path(dp).relative_to(repo)}")
            for fn in fns:
                if fn.startswith("decision-record-"):
                    p.append(f"decision record found in a deployed folder: {(Path(dp) / fn).relative_to(repo)}")
    for key in ("redirects", "rewrites", "routes"):
        for rule in cfg.get(key, []) or []:
            if FOLDER in json.dumps(rule) or "decision-record-" in json.dumps(rule):
                p.append(f"Vercel {key} refers to private decision records")
    if FOLDER + "/" in page or "decision-record-" in page:
        p.append("the newsletter links to or mentions a private decision record")
    return p


def guard(repo, root, C, page=None):
    docx, md = paths(repo, C.ISSUE)
    p = privacy_problems(repo, page or "")
    if not docx.is_file():
        p.append(f"missing decision record for {C.ISSUE}: {docx}")
    else:
        try:
            from docx import Document
            doc = Document(docx)
            text = "\n".join(x.text for x in doc.paragraphs)
            if f"PHNEWS Decision Record — {cd.fmt_date(C.ISSUE)}" not in text:
                p.append("decision record does not identify this issue")
        except Exception as ex:
            p.append(f"decision record cannot be read: {ex}")
        if not md.is_file():
            p.append(f"missing decision record Markdown for {C.ISSUE}")
        meta, err = cd.read_json(docx.with_suffix(".json"))
        if err:
            p.append(err)
        else:
            blocks = build(repo, root, C)
            if meta.get("issue") != C.ISSUE or meta.get("content_sha256") != digest(blocks):
                p.append("decision record is out of date; rebuild the issue")
            elif md.is_file() and md.read_text(encoding="utf-8") != markdown(blocks):
                p.append("decision record Markdown differs from the generated record")
    return p


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--issue", required=True)
    a = ap.parse_args()
    import issue_ctx
    C = issue_ctx.load(a.issue)
    repo = Path(os.environ.get("PHNEWS_REPO") or C.DEFAULT_REPO)
    root = Path(os.environ.get("PHNEWS_WORK") or C.DEFAULT_WORK)
    print(generate(repo, root, C))


if __name__ == "__main__":
    main()
