#!/usr/bin/env python3
"""R160 (Steven, Dec 2 2026 11:49 PM ET, voice): Friday pre-build Community Story candidate scan.

Lists candidates for Steven to pick or decline. NEVER auto-selects a story and NEVER writes
builder/issues/*.py or sets STORY.

Sources (all offline / file-based):
  (1) The Palm Hill Link archive CATALOG only (`data/link-issues.json`). Already-recorded story
      entries (the catalog's `story` field, and community-stories rows in archive-items.json) may
      be listed. Missing months, if any, are listed as missing (April, June and July 2026 were received Dec 3, 2026 and are in the catalog).
      This script does not open, parse, OCR, or inventory a Link PDF (no Link deconstruction).
  (2) An exported mail JSON supplied by the Friday routine (Gmail is read by connector tools
      outside this repo). Especially flags mail from known contributors David Bates and
      Carolyn Story / Carolyn Hooper.

Usage:
  python3 scripts/story_candidates.py [--repo DIR] [--mail FILE ...] [--out FILE]
  python3 scripts/story_candidates.py --mail-dir DIR

Mail JSON shape (list or {"inbox", "messages": [...]}):
  {"inbox": "gotwicz@gmail.com",
   "messages": [{"id", "date", "from", "subject", "body", "url"?}, ...]}
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LINK_BASE = "https://palmhillnews.vercel.app/pages/archive/link/"
# Addresses already recorded in this repo (build_core.py / issue files). Do not invent others.
CONTRIBUTOR_EMAILS = {
    "david.palmhill@gmail.com": "David Bates",
    "nystory11@gmail.com": "Carolyn Story",
}
EXPECTED_LINK_MONTHS = [f"2026-{m:02d}" for m in range(1, 13)]
ISSUE_FILE_GLOB = "builder/issues/*.py"


def _norm(t):
    t = re.sub(r"<[^>]+>", " ", t or "")
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", t).strip()


def _excerpt(text, n=140):
    """One line in the source's own wording: first sentence, trimmed, never rewritten."""
    t = _norm(text)
    if not t:
        return ""
    parts = re.split(r"(?<=[.!?])\s+", t, maxsplit=1)
    line = parts[0]
    return line if len(line) <= n else line[: n - 1].rstrip() + "…"


def _addr(from_header):
    s = (from_header or "").strip().lower()
    if "<" in s and ">" in s:
        s = s[s.find("<") + 1:s.find(">")].strip()
    return s


def _month_label(month):
    y, m = month.split("-")
    names = "January February March April May June July August September October November December".split()
    return f"{names[int(m) - 1]} {y}"


def used_stories(repo: Path):
    """Titles and pages already in the Community Stories archive (already-used flag)."""
    titles, pages = set(), set()
    p = repo / "archive/archive-items.json"
    if not p.is_file():
        return titles, pages
    items = json.loads(p.read_text(encoding="utf-8")).get("sections", {}).get("community-stories", {}).get("items", [])
    for it in items:
        if it.get("title"):
            titles.add(_norm(it["title"]).lower())
        if it.get("page"):
            pages.add(it["page"])
    return titles, pages


def load_link_catalog(repo: Path):
    p = repo / "data/link-issues.json"
    if not p.is_file():
        return [], ["data/link-issues.json is missing"]
    data = json.loads(p.read_text(encoding="utf-8"))
    return data.get("issues") or [], []


def missing_link_months(issues, expected=None):
    have = {i.get("month") for i in issues if i.get("month")}
    return [m for m in (expected or EXPECTED_LINK_MONTHS) if m not in have]


def link_candidates(issues, used_titles, used_pages):
    """Catalog-only candidates. Never reads PDF bytes."""
    out = []
    for iss in issues:
        month = iss.get("month") or ""
        pdf = iss.get("pdf") or ""
        url = LINK_BASE + pdf if pdf else ""
        story = iss.get("story") or {}
        label = f"Palm Hill Link, {_month_label(month)}" if month else "Palm Hill Link"
        if story.get("title"):
            page = story.get("page") or ""
            used = _norm(story["title"]).lower() in used_titles or page in used_pages
            out.append({
                "title": story["title"],
                "source": label,
                "date": month,
                "excerpt": "",  # no PDF extract; the catalog has no body field
                "url": url,
                "path": f"data/link-issues.json:{month}",
                "already_used": used,
                "kind": "link_catalog_story",
                "contributor": None,
            })
        else:
            out.append({
                "title": f"Palm Hill Link — {_month_label(month)}" if month else (pdf or "Palm Hill Link issue"),
                "source": label,
                "date": month,
                "excerpt": "Issue is in the archive catalog; no story is already recorded. Open the PDF to review. This scan does not list articles inside the Link.",
                "url": url,
                "path": f"data/link-issues.json:{month}",
                "already_used": False,
                "kind": "link_issue_available",
                "contributor": None,
            })
    return out


def load_mail(paths):
    messages = []
    for path in paths:
        p = Path(path)
        data = json.loads(p.read_text(encoding="utf-8"))
        inbox = None
        if isinstance(data, dict) and "messages" in data:
            inbox = data.get("inbox")
            msgs = data["messages"]
        elif isinstance(data, list):
            msgs = data
        else:
            raise SystemExit(f"R160: mail file {p} must be a list of messages or an object with a messages list")
        for m in msgs:
            m = dict(m)
            m.setdefault("inbox", inbox)
            messages.append(m)
    return messages


def mail_candidates(messages, used_titles):
    out = []
    for m in messages:
        sender = m.get("from") or m.get("sender") or ""
        addr = _addr(sender)
        who = CONTRIBUTOR_EMAILS.get(addr)
        subject = (m.get("subject") or "").strip() or "(no subject)"
        used = _norm(subject).lower() in used_titles
        out.append({
            "title": subject,
            "source": f"{who} <{addr}>" if who else (sender or addr or m.get("inbox") or "mail"),
            "date": m.get("date") or "",
            "excerpt": _excerpt(m.get("body") or m.get("snippet") or ""),
            "url": m.get("url") or "",
            "path": f"mail:{m.get('inbox') or ''}:{m.get('id') or ''}".rstrip(":"),
            "already_used": used,
            "kind": "contributor_mail" if who else "mail",
            "contributor": who,
            "inbox": m.get("inbox") or "",
        })
    # known contributors first
    out.sort(key=lambda c: (0 if c.get("contributor") else 1, c.get("date") or "", c.get("title") or ""))
    return out


FORBIDDEN_WRITE_PREFIXES = ("builder/issues/",)
FORBIDDEN_KEYS = ("STORY =", "STORY=", '"STORY":', "'STORY':")


def story_candidate_write_problems(output_text="", written_paths=None):
    """R160 guard: the scan must not write STORY or any issue content file."""
    hits = []
    for path in written_paths or []:
        norm = str(path).replace("\\", "/")
        if "/builder/issues/" in "/" + norm or norm.startswith("builder/issues/"):
            hits.append(f"R160: candidate scan must not write issue file {path}")
        if Path(path).name.startswith("2026-") and Path(path).suffix == ".py" and "issues" in Path(path).parts:
            hits.append(f"R160: candidate scan must not write issue file {path}")
    t = output_text or ""
    # A report may *mention* STORY (e.g. "does not set STORY"); it must not contain an assignment.
    if re.search(r"(?m)^\s*STORY\s*=", t) or re.search(r'["\']STORY["\']\s*:', t):
        hits.append("R160: candidate scan output must not assign or write STORY")
    return hits


def scan(repo: Path, mail_paths=None):
    repo = Path(repo)
    issues, errs = load_link_catalog(repo)
    used_titles, used_pages = used_stories(repo)
    missing = missing_link_months(issues)
    report = {
        "rule": "R160",
        "note": "Candidates for Steven to pick or decline. This scan never auto-selects a story and never writes STORY or an issue file. Link PDFs are not deconstructed.",
        "missing_link_months": [{"month": m, "label": _month_label(m), "status": "missing"} for m in missing],
        "candidates": link_candidates(issues, used_titles, used_pages) + mail_candidates(load_mail(mail_paths or []), used_titles),
        "errors": errs,
    }
    return report


def format_report(report):
    lines = ["Community Story candidates (R160) — for Steven to pick or decline",
             "This list never auto-selects a story and never writes an issue file.",
             ""]
    if report.get("missing_link_months"):
        lines.append("Missing Link issues (listed only; not invented):")
        for m in report["missing_link_months"]:
            lines.append(f"  - {m['label']} ({m['month']}) — missing")
        lines.append("")
    lines.append("Candidates:")
    if not report.get("candidates"):
        lines.append("  (none)")
    for c in report.get("candidates") or []:
        used = "yes" if c.get("already_used") else "no"
        who = f" [contributor: {c['contributor']}]" if c.get("contributor") else ""
        lines.append(f"  - {c.get('title')}{who}")
        lines.append(f"    source: {c.get('source')}  date: {c.get('date') or '—'}  already-used: {used}")
        if c.get("excerpt"):
            lines.append(f"    excerpt: {c['excerpt']}")
        loc = c.get("url") or c.get("path") or ""
        if loc:
            lines.append(f"    link: {loc}")
    if report.get("errors"):
        lines.append("")
        lines.append("Warnings:")
        for e in report["errors"]:
            lines.append(f"  - {e}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="R160 Community Story candidate scan (never writes STORY)")
    ap.add_argument("--repo", default=str(REPO))
    ap.add_argument("--mail", action="append", default=[], help="exported mail JSON (repeatable)")
    ap.add_argument("--mail-dir", help="directory of exported mail JSON files")
    ap.add_argument("--out", help="write the report here (not under builder/issues/)")
    ap.add_argument("--json", action="store_true", help="write JSON instead of text")
    a = ap.parse_args(argv)
    mail = list(a.mail)
    if a.mail_dir:
        mail += sorted(str(p) for p in Path(a.mail_dir).glob("*.json"))
    report = scan(Path(a.repo), mail)
    text = json.dumps(report, indent=2) + "\n" if a.json else format_report(report)
    hits = story_candidate_write_problems(text, [a.out] if a.out else [])
    if hits:
        raise SystemExit("; ".join(hits))
    if a.out:
        out = Path(a.out)
        if "builder/issues" in out.as_posix():
            raise SystemExit("R160: refusing to write a report under builder/issues/")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"R160 wrote {out}", file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
