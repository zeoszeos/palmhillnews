"""Oct 25, 2026 locked checks (A1/A2/A3, Steven-approved Oct 24 2026 2:26 PM, Claude review). STYLE-RULES R64.

Fail-closed: any FAIL -> exit 1. Expectations come from the build audit (calendar data) and the locked content lists in
locked_checks.py -- never scraped from the page being checked (old L11 scrape removed). The Oct 11-era layout locks
(L03/L05-L08/L12/L14-L17/L26/L27b-c) were superseded by later STYLE-RULES (R18/R45/R59-R63...) and the builder's own inline
guards; they are rewritten here against the current markup instead of being silently skipped.
Usage: python3 builder/core/run_checks.py [issue.html] with PHNEWS_ISSUE set (default WORK/PHNEWS-<issue>-preview.html). build_core.py runs it.
"""
import html
import os as _os, sys as _sys; _sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent)); import issue_ctx as _ix; C = _ix.load()  # R71 content file
import json, re, sys, importlib.util
from pathlib import Path
import html as _html; _sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts")); import style_rules as _sr83  # R83
import new_videos as _nv215  # R83 path: scripts/ is on sys.path
H = Path(__file__).resolve().parent
def _load(name, f):
    spec = importlib.util.spec_from_file_location(name, H / f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lc = _load("lc_core", "locked_checks.py")
ROOT = Path(__import__("os").environ.get("PHNEWS_WORK") or str(C.DEFAULT_WORK))  # R67 work tree (batch 3)
page_f = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / f"PHNEWS-{C.ISSUE}-preview.html"
page = page_f.read_text(encoding="utf-8")
audit = json.load(open(ROOT / f"build-audit-{C.SHORT}.json"))
L = lc.Locks()
_W = lambda k: f"{_ix.md_full(C.WINDOWS[k][0])} through {_ix.md_full(C.WINDOWS[k][1])}"  # R69 window label
T = r'font-weight:bold;color:#333333;text-align:left;padding-right:\d+px;">([^<]+)<'
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower().replace("&amp;", "&"))
titles = lambda sec: [_html.unescape(t) for t in re.findall(T, sec)]   # R95: compare titles as text (an apostrophe is &#x27; in the HTML)
text = lambda h: " ".join(re.sub(r"<[^>]+>", " ", h).split())

# L01/L02 masthead
L.ok("L01", re.search(r'header-volno"[^>]*>' + re.escape(C.VOLNO) + r'</span>', page) is not None, f"{C.VOLNO} in the address bar")
if _sr83.masthead_theme(C.ISSUE).get("id") == "default":
    L.ok("L02", page.count(f">Sunday, {C.ISSUE_LONG}</span>") == 1 and page.count("masthead-palm-hd-320x334-v1.png") == 2, f"issue date Sunday, {C.ISSUE_LONG}; HD palm x2")
else:
    L.ok("L02", page.count(f">Sunday, {C.ISSUE_LONG}</span>") == 1 and not _sr83.masthead_theme_problems(page, C.ISSUE),
         f"issue date Sunday, {C.ISSUE_LONG}; {_sr83.masthead_theme(C.ISSUE)['id']} side images and red greeting row")
# L03 section order (Oct 25 approved order)
ORDER = ["Committee &amp; Board Meeting Schedules", "Committee Chair Reports", "Events - This Week", "Recurring Meetings &amp; Events",
         "Community Notices", "Monthly Shareholders Report", "Weekly Manager Update", "Events - Upcoming", "Community Stories",
         "From the Board President", "Did You Know?", "Letters", "Stay Safe Online", "Residents Reference Guide"]   # R198: Stay Safe Online just above the guide
_SK104 = {"president": "From the Board President", "story": "Community Stories", "chair": "Committee Chair Reports", "manager": "Weekly Manager Update", "shareholders": "Monthly Shareholders Report", "dyk": "Did You Know?"}
_HID = {_SK104[k]: v for k, v in (getattr(C, "HIDE_SECTIONS", None) or {}).items()}   # R114 (Steven Nov 4 2026 8:50 PM): each EVENT_PAGE_TEL number is a tap-to-call link on its More → event page.
if not getattr(C, "STORY", None):  # R159: empty Community Stories is hidden (same as other R104 sections)
    _HID.setdefault("Community Stories", "no Community Story this week (R159)")
if not getattr(C, "STAY_SAFE", None):  # R198: no Stay Safe Online tip this issue -> section hidden
    _HID.setdefault("Stay Safe Online", "no Stay Safe Online tip this issue (R198)")
if not getattr(C, "LETTERS", None):  # R167: no letters this week -> hide the section
    _HID.setdefault("Letters", "no letters this week (R167)")
for _lb114, _num114, _pg114 in getattr(C, "EVENT_PAGE_TEL", []):
    _pp114 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages" / _pg114
    _x114 = _pp114.read_text(encoding="utf-8") if _pp114.exists() else ""
    L.ok("R114", ('href="tel:+1' + re.sub(r"\D", "", _num114) + '"') in _x114 and _num114 in _x114, f"page {_pg114}: {_lb114} phone {_num114} is a tel: link")
# R104 (Steven Nov 1 2026 11:55 AM): no current items -> no section header
ORDER = [h for h in ORDER if h.replace("&amp;", "&") not in _HID and h not in _HID]
got = [t for _, t in lc._headings(page)]
_NWS = getattr(C, "NEXT_WEEK_SECTION", False)   # R92 (Steven Oct 30 2026 11:40 AM)
UPH = "Events - Next Week" if _NWS else "Events - Upcoming"
if _NWS:
    ORDER.remove("Events - Upcoming"); ORDER.insert(ORDER.index("Events - This Week") + 1, "Events - Next Week")
# R180: From the Board President sits directly under Committee Chair Reports (from Dec 6).
if _sr83.president_leads(C.ISSUE) and "From the Board President" in ORDER:
    # R195 (Steven, Dec 18 2026 7:16 PM ET): Dec 20 leads with From the Board President, directly below the masthead.
    ORDER.remove("From the Board President")
    ORDER.insert(0, "From the Board President")
elif C.ISSUE >= getattr(_sr83, "R180_FROM", "2026-12-06") and "From the Board President" in ORDER and "Committee Chair Reports" in ORDER:
    ORDER.remove("From the Board President")
    ORDER.insert(ORDER.index("Committee Chair Reports") + 1, "From the Board President")
# R215 (Steven, Jan 1 2027): New Palm Hill Meeting Videos sits directly after Committee Chair Reports (before From the Board President).
if C.ISSUE >= _nv215.FROM and "Committee Chair Reports" in ORDER:
    ORDER.insert(ORDER.index("Committee Chair Reports") + 1, "New Palm Hill Meeting Videos")
# R204 (Steven, Dec 24 2026 12:22 PM ET, voice: "I like it. Make it so."): special series sections sit directly above
# Community Notices (L03, generic). A Community Notices section with no rows keeps its heading (R207, Dec 24 2026).
_SER = list(getattr(C, "SERIES", None) or [])
ORDER = _sr83.series_order(ORDER, _SER)
L.ok("L03", got == ORDER, f"section order {got}")
for bad in ("Block Captain", "Test Meeting", "Private Event", "Real Estate Committee Report", "Rules and Regulations Committee Report"):
    L.ok("L04", bad not in page, f'"{bad}" absent')
# L05/L26 Meetings = audit (calendar) rows, window in header
sec = lc._section(page, "Committee &amp; Board Meeting Schedules")
L.ok("L05", [norm(x) for x in titles(sec)] == [norm(n) for _, n in audit["meetings"]], f"Meetings rows {titles(sec)}")
if getattr(C, "MEETINGS_ALL_IN_WINDOW", False):   # R87 (Nov 1+): repeats allowed, exact date+committee duplicates never
    L.ok("L05b", len(audit["meetings"]) == len({tuple(x) for x in audit["meetings"]}), "no meeting listed twice for the same date (R87)")
else:
    L.ok("L05b", len(titles(sec)) == len(set(titles(sec))), "one meeting per committee")
if getattr(C, "MEETINGS_SHOW_RANGE", True):   # R78: Oct 25 and earlier keep the range
    L.ok("L26", f">{_W('MEETINGS')}<" in sec, f"Meetings window {_W('MEETINGS')} in header")
else:
    _hd = sec[:sec.find("<table")]
    L.ok("R78", " through " not in _hd and not re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December) \d", _hd),
         "Meetings header has no date range (R78, Nov 1 on)")
L.ok("L06", sec.count('text-align:right;padding-top:1px;">') >= len(audit["meetings"]), "Meetings: location right-aligned on title line")
for _mc in C.MEETING_ROW_CHECKS:  # R62/R62b expected wording = content file data
    _mt = text(sec[sec.find(_mc["start"]):]); _mt = _mt[:_mt.find("Source")]
    L.ok(_mc["rule"], all(x in _mt for x in _mc["need"]) and not any(x in _mt for x in _mc["never"]),
         f"{'Finance' if 'Finance' in _mc['start'] else 'P&E'} row {_mt[:90]}")
# L07/L08 This Week / Upcoming = audit rows; treat-as-recurring never there
tw = lc._section(page, "Events - This Week"); up = lc._section(page, UPH)
# R92c (Nov 22 box-only test build, Nov 15 2026): the audit stores calendar names; the page shows the content file's TITLE display
# name (e.g. "Bookclub activity.  Lunch at a Vietnamese Restaurant" -> "Book Club Lunch at a Vietnamese Restaurant"). Compare
# through the same TITLE map, so a renamed row is still checked against its calendar event (before: L08 failed on any renamed row).
_T92c = getattr(C, "TITLE", {}) or {}
L.ok("L07", [norm(x) for x in titles(tw)] == [norm(_T92c.get(n, n)) for _, n in audit["this_week"]] and f">{_W('THIS_WEEK')}<" in tw, f"This Week rows {titles(tw)}")
L.ok("L08", [norm(x) for x in titles(up)] == [norm(_T92c.get(n, n)) for _, n in audit["upcoming"]] and f">{_W('NEXT_WEEK') if _NWS else C.UPCOMING_LABEL_EXPECTED}<" in up, f"{UPH} rows {titles(up)}")
if _NWS:   # R92 guard: Next Week directly under This Week, header range = issue day +7..+13, every row inside it, no Upcoming section
    _nw = C.WINDOWS["NEXT_WEEK"]
    L.ok("R92", got.index("Events - Next Week") == got.index("Events - This Week") + 1 and "Events - Upcoming" not in got
         and all(_nw[0] <= d <= _nw[1] for d, _ in audit["upcoming"]) and f">{_W('NEXT_WEEK')}<" in up,
         f"Next Week directly under This Week, {_W('NEXT_WEEK')}, {len(audit['upcoming'])} rows in window")
# A3: one shared treat-as-recurring list
b25 = (H / "build_core.py").read_text(encoding="utf-8")
_as = lambda src: set(eval(re.search(r"^AS_RECURRING = (\{[^}]*\})", src, re.M).group(1)))
L.ok("L09a", set(lc.TREAT_AS_RECURRING) == _as(b25) == _as((H / "recurring.py").read_text(encoding="utf-8")), "TREAT_AS_RECURRING == builder/recurring AS_RECURRING")
for n in lc.TREAT_AS_RECURRING:
    # Exact title match: a differently named one-off (e.g. "Writing Club Guest Speaker") may appear
    # even if its name contains a recurring activity as a substring.
    L.ok("L09", n not in titles(tw) and n not in titles(up), f'This Week/Upcoming exclude "{n}"')
# L11 Community Notices (locked list, not scraped)
cn = lc._section(page, "Community Notices")
L.ok("L11", titles(cn) == lc.NOTICES_EXPECTED, f"Notices rows {titles(cn)}")
# R93 (Steven Oct 30 2026 11:58 AM; approved 12:13 PM): notice titles carry no dates; each notice has a date line under its title
# (source wording, dates found in its source page) or an approved No date. Teaser line count = visual guard R18 (390/660px).
if getattr(C, "NOTICE_DATES", False):
    _MON = r"(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?"
    _DT = re.compile(_MON + r"\s+\d{1,2}(st|nd|rd|th)?\b|\b\d{1,2}(st|nd|rd|th)\b|\b\d{1,2}/\d{1,2}\b|\b(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day\b", re.I)
    _TOK = re.compile(_MON + r"\s+\d{1,2}(st|nd|rd|th)?(,\s*\d{4})?|\b\d{1,2}(:\d\d)?\s*(AM|PM)\b|month of \w+|\d+ week before [A-Za-z ]+?(?= ·|$)|before you depart", re.I)
    _items = [(t, h) for t, _x, _s, h in C.NOTICES if t in titles(cn)]
    for _t in titles(cn):
        _title_date_ok = set(getattr(C, "NOTICE_TITLE_DATE_APPROVED", {}) or {})
        L.ok("R93", (not _DT.search(_t) and " — " not in _t) or _t in _title_date_ok, f"notice title has no date: {_t}")
        _dl = C.NOTICE_DATE_LINE.get(_t)
        L.ok("R93", bool(_dl) != (_t in C.NOTICE_NO_DATE), f"{_t}: date line or approved No date (not both)")
        if _dl:
            # Visible text must match the date line (R85 may wrap a phone in a tel: link inside this div).
            _dl_hits = re.findall(r'ph-notice-date" style="font-size:14px;color:#666666;text-align:left;padding-top:2px;">(.*?)</div>', cn)
            _dl_vis = [_html.unescape(re.sub(r"<[^>]+>", "", h)) for h in _dl_hits]
            L.ok("R93", _dl in _dl_vis or f'ph-notice-date" style="font-size:14px;color:#666666;text-align:left;padding-top:2px;">{_html.escape(_dl)}</div>' in cn,
                 f"{_t}: date line directly under the title")
            _h = dict(_items).get(_t); _sp = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages" / _h.rsplit("/", 1)[1] if _h else None
            _st = " ".join(re.sub(r"<[^>]+>", " ", _html.unescape(_sp.read_text(encoding="utf-8"))).split()).lower() if _sp and _sp.exists() else ""
            _miss = [m.group(0) for m in _TOK.finditer(_dl) if " ".join(m.group(0).split()).lower() not in _st]
            L.ok("R93", bool(_st) and not _miss and all(": " in seg for seg in _dl.split(" · ") if _TOK.search(seg)) and ": " in _dl.split(" · ")[0], f"{_t}: date line words in source page {_miss}")
L.ok("L11b", "From the Board President" not in cn, "President not inside Notices")
# L12 Board President section
if "From the Board President" in _HID:
    L.ok("R104", ">From the Board President</span>" not in page and "President's Message Archives" not in page, "Board President hidden: no header, no rows (no current message)")
else:
  bp = lc._section(page, "From the Board President")
  L.ok("L12", page.count(">From the Board President</span>") == 1 and ">Read Full Message →</a>" in bp and ">President's Message Archives →</a>" in bp
       and "Source: Henry Klain, Board President" in bp and ">Listen</a>" in bp, "Board President: Read Full Message, Archives, Listen, Source")
# L13-L16 Chair reports
# R104b (Steven, Nov 12 2026): from Nov 15, an empty chair section keeps its heading and "No reports this week."
if "Committee Chair Reports" in _HID and C.ISSUE < "2026-11-15":   # R104 (pre-R104b): no header, no rows
    L.ok("R104", ">Committee Chair Reports</span>" not in page and ">Read Full Report →</a>" not in page and not lc.CHAIR_EXPECTED,
         "Committee Chair Reports hidden: no header, no rows (no current report)")
else:
  ch = lc._section(page, "Committee Chair Reports") if ">Committee Chair Reports</span>" in page else ""
  _empty_chair = not lc.CHAIR_EXPECTED
  _archives_only = _empty_chair and bool(getattr(C, "CHAIR_ARCHIVE_ONLY", None))
  if C.ISSUE >= "2026-11-15":
    for _n104b, _x104b in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
      _p104b = _sr83.chair_empty_section_problem(_x104b, not _empty_chair, archives_only=_archives_only)
      L.ok("R104b", _p104b == "",
           f"{_n104b}: " + (_p104b or ("Chair Reports heading and Archives link only, no placeholder (R179)" if _archives_only else "Chair Reports heading stays with placeholder when empty, or shows current reports")))
  if _empty_chair and C.ISSUE >= "2026-11-15":
    L.ok("L13", titles(ch) == [] and not lc.CHAIR_EXPECTED, f"empty chair section has no report title rows {titles(ch)}")
    L.ok("L16", ">Read Full Report →</a>" not in ch and ">Committee Report Archives →</a>" in ch, "empty chair section: no report cards, archives link stays")
  else:
    _arch_only = set(getattr(C, "CHAIR_ARCHIVE_ONLY", None) or [])
    L.ok("L13", titles(ch) == list(lc.CHAIR_EXPECTED), f"chair rows {titles(ch)}")
    for t, intro in lc.CHAIR_EXPECTED.items():
      if t in _arch_only:
        L.ok("L13b", intro not in ch, f"archive-only (no intro): {t}")
      else:
        L.ok("L13b", intro.replace("&", "&amp;") in ch or intro in ch, f"intro: {t}")
    L.ok("L14", all(d in ch for d in C.CHAIR_DATES_EXPECTED), C.CHAIR_DATES_LABEL)
    n = len([t for t in lc.CHAIR_EXPECTED if t not in _arch_only])
    L.ok("L15", len(re.findall(r">\s*Listen\s*</a>", ch)) == n and "Listen to the Chair Report" not in ch, "one Listen per full chair report (none on archive-only cards)")
    L.ok("L16", ch.count(">Read Full Report →</a>") == n and ch.count(">Committee Report Archives →</a>") == 1, "Read Full Report → each full card; Archives link once")
# L17 Recurring
rc = lc._section(page, "Recurring Meetings &amp; Events")
_ry = __import__("datetime").date.fromisoformat(C.WINDOWS["RECURRING"][1]).year  # R151: use the window end year
L.ok("L17", f">{_W('RECURRING')}, {_ry}<" in rc and rc.count(lc.BASE + f"{C.ISSUE}-recurring-activities-by-") == 3
     and "confirmed recurring" not in rc.lower(), C.RECURRING_CHECK_LABEL)
# no stale Oct 18 issue dates leaked into links
L.ok("L31", "previews/2026-10-18" not in page and "2026-10-18-recurring" not in page, "no Oct 18 preview/recurring links")
# R77 chair report from a chair's email: page = the chair's wording block by block (no edits), title without the meeting date,
# one card per committee (a newer report replaces the older card)
from html import escape as _esc
_RP = Path(lc.__file__).resolve().parents[2] / "pages"
for _cr in getattr(C, "CHAIR_REPORTS", []):
    _pg = (_RP / _cr["page"]).read_text(encoding="utf-8") if (_RP / _cr["page"]).exists() else ""
    _bits = [x for k, v in _cr["blocks"] for x in (v if k == "ul" else [v])]
    L.ok("R77", bool(_pg) and all(_esc(b, quote=False) in _pg for b in _bits), f"chair wording verbatim: {_cr['page']}")
    L.ok("R77", not re.search(r"(?i)meeting of|\b(19|20)\d\d\b|report\W+report", _cr["title"]), f"chair title has no date / duplicate Report: {_cr['title']}")
if "Committee Chair Reports" not in _HID: L.ok("R77", len(titles(ch)) == len(set(titles(ch))), "one chair card per committee (newer replaces older)")
# R79 (Steven Oct 26 2026 11:25 AM): from Nov 1 both Events sections link "See the All Events List" to the All Events page; the
# page carries Steven's note verbatim, has no Recurring-page event, and lists every window event not on the Recurring pages.
if getattr(C, "ALL_EVENTS_PAGE", False):
    _aef = f"{C.ISSUE}-all-events-by-date.html"; _ael = f'href="{lc.BASE}{_aef}" style="color:#3A6B1A;">{C.ALL_EVENTS_LINK_TEXT}</a>'
    for _sn in ("Events - This Week", UPH):
        _sx = lc._section(page, _sn)
        if _NWS:   # R92b: link is the FIRST row of the section, under the header/date range
            _t = _sx.find('style="margin:4px 0 12px 0;">'); _fr = _sx[_t:_sx.find("</tr>", _t)]
            L.ok("R92b", f'href="{lc.BASE}{_aef}"' in _fr and f">{C.ALL_EVENTS_LINK_TEXT}</a>" in _fr and _sx.count(_aef) == 1,
                 f"{_sn}: '{C.ALL_EVENTS_LINK_TEXT}' is the top row (once)")
        else:
            L.ok("R79", _ael in _sx, f"{_sn}: link '{C.ALL_EVENTS_LINK_TEXT}' -> {_aef}")
    if _NWS:  # R117 (Steven Nov 6 2026): light green on that top row, in the preview and the SEND/email copy
        _r117 = [("preview", page)]
        _sd117 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
        if _sd117.exists(): _r117.append(("SEND", _sd117.read_text(encoding="utf-8")))
        for _n117, _x117 in _r117:
            for _sn117 in ("Events - This Week", UPH):
                _miss117 = _sr83.ae_top_highlight_missing(lc._section(_x117, _sn117), C.ALL_EVENTS_LINK_TEXT)
                L.ok("R117", not _miss117, f"{_n117} {_sn117}: '{C.ALL_EVENTS_LINK_TEXT}' row is light green #EAF4E4" + (f" ({_miss117})" if _miss117 else ""))
    _RPg = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages"; _aeh = ""
    for _o in ("date", "name", "location"):   # Steven Oct 26 11:28 AM: same three sorts as Recurring, note on all three
        _p = _RPg / f"{C.ISSUE}-all-events-by-{_o}.html"; _h = _p.read_text(encoding="utf-8") if _p.exists() else ""
        L.ok("R79", bool(_h) and f'ph-all-events-note">{C.ALL_EVENTS_NOTE}</p>' in _h and all(f"{C.ISSUE}-all-events-by-{x}.html" in _h for x in ("date", "name", "location")),
             f"All Events {_o} page exists, note verbatim, sort tabs to all three: {_p.name}")
        if _o == "date": _aeh = _h
    _cal = json.load(open(ROOT / "data" / audit["calendar_file"]))["events"] if (ROOT / "data" / audit["calendar_file"]).exists() else json.load(open(audit["calendar_file"]))["events"]
    import conflict_decisions as _cd216
    _cal = _cd216.resolve(_cal, Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)), C.ISSUE, C.SHORT)
    _w = C.WINDOWS["RECURRING"]; _asr = {"Hand and Foot Cards", "Ukulele Group", "Ear Wax Removal", "I Got It", "Karaoke Obi-Time", "Writing Club"}
    _cre = re.compile(r"\bcommittee\b|\bboard of directors\b", re.I)
    _base = [e for e in _cal if e.get("status") == "CONFIRMED" and e["name"] != "Private Event" and not _sr83.reserved_only_name(e.get("name")) and "test" not in e["name"].lower() and _w[0] <= e["date"] <= _w[1]]
    _rec = {(e["date"], e["name"]) for e in _base if e.get("recurring") or e["name"] in _asr}
    _exp = {(e["date"], e["name"]) for e in _base if (e["date"], e["name"]) not in _rec and not _cre.search(e["name"]) and e.get("category") not in ("CLOSURE",)
            and not e.get("allDay") and (e.get("category") != "Meetings" or e["name"] in _sr83.meetings_cat_allowed(getattr(C, "EVENTS_FROM_MEETINGS_CATEGORY", None)))}  # R152
    _got = {tuple(x) for x in audit.get("all_events", [])}
    L.ok("R79", not (_got & _rec), f"All Events has no Recurring-page event {sorted(_got & _rec)}")
    _expn = len(_sr83.collapse_multiday([e for e in _base if (e["date"], e["name"]) in _exp], _cal))  # R124: multi-day runs are one row
    L.ok("R79", _got == _exp and f'data-activity-count="{_expn}"' in _aeh, f"All Events = every window event not on Recurring ({len(_exp)}, {_expn} rows); missing {sorted(_exp - _got)} extra {sorted(_got - _exp)}")
# R120 (Steven Nov 7 2026): no newer monthly report, so the September 30 shareholders card stays off the November 8 main page.
if C.ISSUE == "2026-11-08":
    _repo120 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    L.ok("R120", _sr83.sep30_report_page_ok(_repo120), "September 30 shareholders report page stays published")
    _r120 = [("preview", page)]
    _sd120 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
    if _sd120.exists(): _r120.append(("SEND", _sd120.read_text(encoding="utf-8")))
    for _n120, _x120 in _r120:
        _why120 = _sr83.sep30_shareholders_main_problem(_x120)
        L.ok("R120", _why120 == "", f"{_n120}: September 30 shareholders report is off the main page" + (f" ({_why120})" if _why120 else ""))
# R121 (Steven Nov 7 2026): a title that is only "Reserved" is a placeholder and must not be rendered.
# Numbered R121 because merged main already uses R119 for the iPhone Listen first tap.
def _r121(label, html):
    _hits = _sr83.reserved_only_hits(html)
    L.ok("R121", not _hits, f"{label}: no reserved-only placeholder listed as an event" + (f" {_hits}" if _hits else ""))
_r121("preview", page)
_sd121 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
if _sd121.exists(): _r121("SEND", _sd121.read_text(encoding="utf-8"))
_repo121 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages"
for _kind121 in ("all-events", "recurring-activities"):
    for _sort121 in ("date", "name", "location"):
        _f121 = _repo121 / f"{C.ISSUE}-{_kind121}-by-{_sort121}.html"
        if _f121.exists(): _r121(_f121.name, _f121.read_text(encoding="utf-8"))
# R124 (Steven, Nov 13 2026): a back-to-back multi-day calendar run (e.g. the 9 Night Cruise) is ONE date-range row on every
# Recurring and All Events page, never a row per day.
if C.ISSUE >= "2026-11-15":
    _cal124 = json.load(open(ROOT / "data" / audit["calendar_file"]))["events"] if (ROOT / "data" / audit["calendar_file"]).exists() else json.load(open(audit["calendar_file"]))["events"]
    _repo124 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages"
    for _kind124 in ("all-events", "recurring-activities"):
        for _sort124 in ("date", "name", "location"):
            _f124 = _repo124 / f"{C.ISSUE}-{_kind124}-by-{_sort124}.html"
            if _f124.exists():
                _p124 = _sr83.multiday_range_problems(_f124.read_text(encoding="utf-8"), _cal124, C.WINDOWS["RECURRING"])
                L.ok("R124", not _p124, f"{_f124.name}: multi-day runs are one date-range row" + (f" {_p124}" if _p124 else ""))
# R122 (Steven, Nov 12 2026): Tony's club calendar is the source of truth and always supersedes the RPM calendar.
if C.ISSUE >= "2026-11-01":
    _cals122 = sorted((ROOT / "data").glob("cal-*.json"), key=lambda p: p.name)
    _club122, _rpm122 = [], []
    if _cals122:
        _club122 = [e for e in json.load(open(_cals122[-1], encoding="utf-8")).get("events") or [] if isinstance(e, dict)]
    _src122 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "builder/data/meeting-conflict-sources.json"
    if _src122.exists():
        for _r in (json.load(open(_src122, encoding="utf-8")).get("rpm") or []):
            _rpm122.append(dict(_r, name=_r.get("rpm_name") or _r.get("committee") or _r.get("name")))
    _ovr122, _note122 = getattr(C, "MTG_OVERRIDE", {}) or {}, getattr(C, "MTG_NOTE", {}) or {}
    for _n122, _x122 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _hits122 = _sr83.club_calendar_supersedes_rpm_problems(_x122, _club122, _rpm122, overrides=_ovr122, notes=_note122)
        L.ok("R122", not _hits122, f"{_n122}: meeting dates follow the club calendar, not a conflicting RPM date" + (f" {_hits122}" if _hits122 else ""))
# R80 (Steven Oct 26 2026 11:41 AM): every All Events row (all three sorts) has its own Source line with the linked Calendar,
# plus the linked Webmaster notice for every event the content maps to one (EVENT_EXTRA_SRC, the R48/R56 map); none invented.
if getattr(C, "ALL_EVENTS_PAGE", False):
    from html import escape as _esc
    _CALU = "https://www.palmhillcountryclub.net/calendar-1/"; _xs = dict(getattr(C, "EVENT_EXTRA_SRC", {}) or {})
    _xs.update(getattr(C, "EVENT_SOURCE_ONLY", {}) or {})  # R164: same Webmaster source on All Events, calendar row wording unchanged
    _wanted = {n: u for n, u in _xs.items() if any(n == x[1] for x in _got)}
    for _o in ("date", "name", "location"):
        _h = (_RPg / f"{C.ISSUE}-all-events-by-{_o}.html").read_text(encoding="utf-8").split('<section class="ph-far-future"', 1)[0]  # R163: the Save the Date block is not a calendar row
        _rows = []   # each row is prefixed with its group heading (the By Name page carries the name in the heading only)
        for _g in re.split(r'(?=<h2 class="gx-h">)', _h.split('class="ph-activities"', 1)[1]):
            _hd = (re.match(r'<h2 class="gx-h">(.*?)<span', _g) or [None, ""])[1]
            _rows += [f"[{_hd}] " + r for r in re.split(r'<div class="ph-row(?: ph-alt)?">', _g)[1:]]
        _nosrc = [r[:80] for r in _rows if f'ph-row-src' not in r or f'Source: <a href="{_CALU}"' not in r]
        L.ok("R80", len(_rows) == len(_got) and not _nosrc, f"All Events {_o}: {len(_rows)} rows, each with Source: Calendar (missing {_nosrc})")
        _bad = [n for n, u in _wanted.items() if not any(_esc(n) in r and f'<a href="{u}" style="color:#3a6b1a;">Webmaster</a>' in r for r in _rows)]
        _extra = [r[:60] for r in _rows if "Webmaster</a>" in r and not any(_esc(n) in r and u in r for n, u in _wanted.items())]
        L.ok("R80", not _bad and not _extra, f"All Events {_o}: Webmaster source on {sorted(_wanted)} only (missing {_bad}, unmapped {_extra})")
# R81 (Steven approved Oct 24 2026; go Oct 26 11:49 AM): Helpful Webpages has the 7 approved links; the two hub pages carry the moved links.
if getattr(C, "LINKS_SEVEN", False):
    _hw = page[page.index("Helpful Webpages</div>"):]; _hw = _hw[:_hw.index("</td>")]
    _lb = re.findall(r'<div>• <a href="([^"]+)"[^>]*>([^<]+)</a></div>', _hw)
    L.ok("R81", len(_lb) == (7 if C.ISSUE >= getattr(_sr83, "R198_FROM", "2026-12-20") else 6 if C.ISSUE >= getattr(_sr83, "R182_FROM", "2026-12-06") else 7) and (lc.BASE + "archive/videos.html", "Committee Meeting Videos") in _lb and (lc.BASE + "archive/palm-hill-link.html", "Palm Hill Link") in _lb
         and not any(t in ("Committee Meeting Videos - Latest", "Committee Meeting Video Archives", "Palm Hill Link Monthly", "Palm Hill Link Archives") for _, t in _lb),
         f"Helpful Webpages = {len(_lb)} links {[t for _, t in _lb]}")
    _RA = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages" / "archive"
    _vh = (_RA / "videos.html").read_text(encoding="utf-8"); _lh = (_RA / "palm-hill-link.html").read_text(encoding="utf-8")
    L.ok("R81", _vh.count("Committee Meeting Video Archives →</a>") == 1 and "meeting-videos.html" in _vh, "videos.html links Committee Meeting Video Archives")
    L.ok("R81", _lh.split('<h1 class="ph-section">', 1)[1].split("<a ", 1)[1].startswith('href="https://monthly-media.com/newsletter_download.php'), "palm-hill-link.html starts with the current monthly issue link")
# R82 (Steven Oct 26 2026 11:49 AM): calendar-only More → pages (R82_CAL_PAGES) carry the calendar wording, names exactly as the calendar.
for _rn, _rw in getattr(C, "R82_CAL_PAGES", {}).items():   # content file: event -> calendar wording its More → page must carry
    _tf = C.EVENT_PAGE[_rn][0]; _tp = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages" / _tf
    _inbody = _rn in {n for _, n in audit["this_week"] + audit["upcoming"]}   # R92: events after Next Week live on All Events only
    L.ok("R82", (not _inbody or f'{lc.BASE}{_tf}" style="color:#3A6B1A;">More →</a>' in page) and _tp.exists() and _rw in _tp.read_text(encoding="utf-8"),
         f"{_rn}: More → {_tf} with the calendar wording")
# R83 (Steven Oct 26 2026 12:19 PM): the issue's Community Story -- section teaser + More → the story page, the story page carries
# exactly one approved credit line after </article> (R52 exception), and no test/review/dry-run wording anywhere in the preview.
if getattr(C, "STORY", None):
    _rp = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)); _sj = json.load(open(_rp / C.STORY["json"], encoding="utf-8"))
    _cs = lc._section(page, "Community Stories"); _spf = _rp / "pages" / _sj["live_page_planned"]
    L.ok("R83", _sj["title"].replace("’", "&#x27;") in _cs or _html.escape(_sj["title"]) in _cs or _sj["title"] in _cs, "Community Stories shows the story title")
    L.ok("R83", f'{lc.BASE}{_sj["live_page_planned"]}"' in _cs and (_rp / "pages" / C.STORY["listen"]).exists(), "story More → live page; listen page exists")
    _sp = _spf.read_text(encoding="utf-8") if _spf.exists() else ""
    try: _sr83.assert_no_link_name(_sp, _spf.name, credit_line=_sj.get("credit_line")); _okc = bool(_sp)
    except SystemExit: _okc = False
    L.ok("R83", _okc, f"story page credit line: {_sj.get('credit_line')}")
    # R84 (Steven Oct 26 2026 12:52 PM): the Link cover photo sits at the top of the story page (and its Listen page) like Joe Clay's;
    # absolute palmhillnews URL, alt text, file in public/ (resolves live only after a deploy). Main page: text teaser only, as Oct 25.
    _ph = _sj.get("photo")
    if _ph:
        _pf = _rp / "public" / _ph["src"].split("vercel.app/", 1)[-1]
        _fig = f'<figure><img src="{_ph["src"]}" width="{_ph["w"]}" height="{_ph["h"]}" alt="{_html.escape(_ph["alt"])}">'
        _lp = (_rp / "pages" / C.STORY["listen"]).read_text(encoding="utf-8") if (_rp / "pages" / C.STORY["listen"]).exists() else ""
        L.ok("R84", _ph["src"].startswith("https://palmhillnews.vercel.app/assets/") and _pf.exists() and _ph["alt"].strip() != "", f"cover photo {_pf.name} in public/, absolute URL, alt text")
        L.ok("R84", _fig in _sp.split("<article>")[0], "cover photo at the top of the story page")
        L.ok("R84", _fig in _lp.split("<article>")[0], "cover photo at the top of the Listen page")
# R85 (Steven Oct 27 2026 12:25 AM): from TEL_FROM, no bare phone number in the NL (preview = SEND body) or the Nov 1+ pages it links;
# every tel: href digits = the visible digits (+1 added). 7-digit numbers would need Steven's OK for the area code.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts")); import tel_links as _tel
if _tel.applies(C.ISSUE):
    _rp85 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _b10, _b7 = _tel.find_bare(page)
    L.ok("R85", not _b10 and not _b7 and not _tel.tel_mismatches(page), f"NL (preview/SEND): every phone a tel: link with matching digits {_b10 + _b7 + _tel.tel_mismatches(page)}")
    _pg85 = sorted({u for u in re.findall(r'palmhillnews\.vercel\.app/pages/([^"?#]+\.html)', page) if _tel.dated_from(u) or u in {w[0] for w in getattr(C, "WM_COPIES", [])} | {q["page"] for q in getattr(C, "NOTICE_PAGES", [])}} | ({C.STORY["listen"]} if getattr(C, "STORY", None) else set()))
    _bad85 = []
    for _u in _pg85:
        _f = _rp85 / "pages" / _u
        if _f.exists():
            _t = _f.read_text(encoding="utf-8"); _x = _tel.find_bare(_t)
            if _x[0] or _x[1] or _tel.tel_mismatches(_t): _bad85.append((_u, _x, _tel.tel_mismatches(_t)))
    L.ok("R85", not _bad85, f"{len(_pg85)} Nov 1+ linked pages: no bare phone, tel: digits match {_bad85}")
    # R85d (Steven Nov 1 2026 2:03 PM follow-up): no published page that had tel: links (git HEAD) may lose any of them.
    import subprocess as _sp85
    _lost85 = []
    for _u in _sp85.run(["git", "-C", str(_rp85), "grep", "-l", 'href="tel:', "HEAD", "--", "pages/"], capture_output=True, text=True).stdout.split():
        _u = _u.split(":", 1)[1]
        # The weekly preview/SEND is rewritten each issue; a notice dropped from the main page
        # (R130) may take its phone with it. The notice's own page must still keep the tel: link.
        if _u.startswith("pages/previews/"):
            continue
        _old = _sp85.run(["git", "-C", str(_rp85), "show", f"HEAD:{_u}"], capture_output=True, text=True).stdout
        _new = (_rp85 / _u).read_text(encoding="utf-8") if (_rp85 / _u).exists() else ""
        # R133 (Steven Nov 15 2026): a tel: link for a known-wrong Palm Hill number (OCR'd from a map) is removed on purpose.
        _gone85 = {t for t in set(re.findall(r'href="tel:[^"]+"', _old)) - set(re.findall(r'href="tel:[^"]+"', _new))
                   if not any(re.sub(r"\D", "", b) in t for b in _sr83.PALM_HILL_KNOWN_BAD_PHONES)}
        if _gone85: _lost85.append(_u)
    _v2lost = []
    for _u in _sp85.run(["git", "-C", str(_rp85), "grep", "-l", 'data-ph-listen-v="2"', "HEAD", "--", "pages/"], capture_output=True, text=True).stdout.split():
        _u = _u.split(":", 1)[1]
        if not (_rp85 / _u).exists(): continue
        _tx85 = (_rp85 / _u).read_text(encoding="utf-8")
        # R174 (Dec 5 2026): the website in-place block became the navigation-only v3 block, so a page that had the old in-place v2 block keeps its Listen by carrying v3
        if 'data-ph-listen-v="2"' not in _tx85 and not ('data-ph-listen-v="3"' in _tx85 and "<!-- ph-inplace-listen:start -->" in _tx85): _v2lost.append(_u)
    L.ok("R85d", not _v2lost, f"published pages keep their v2 Listen block (vs git HEAD) {_v2lost}")
    L.ok("R85d", not _lost85, f"published pages keep their tel: links (vs git HEAD) {_lost85}")
# R86 (Steven Oct 27 2026 1:25 PM): Tony's Palm Hill calendar is the single source of truth for meeting dates/times; the
# conflict report (scripts/meeting_conflict_report.py) is the guard. It must exist, run, and list every MTG_OVERRIDE as a
# CONFLICT-OVERRIDDEN-BY-RULE item (the R62/R62b/R62c overrides stay until Steven releases them). Report only; output unchanged.
_mcr = Path(__file__).resolve().parents[2] / "scripts/meeting_conflict_report.py"
if C.ISSUE < "2026-11-01": pass   # R86 starts with the Nov 1 issue; Oct 25 stays as approved
elif _mcr.exists():
    import tempfile as _tf86, importlib.util as _iu86
    _sp86 = _iu86.spec_from_file_location("mcr86", _mcr); _m86 = _iu86.module_from_spec(_sp86); _sp86.loader.exec_module(_m86)
    try:
        with _tf86.TemporaryDirectory() as _d86:
            _R86, _b86 = _m86.main(["--issue", C.ISSUE, "--out", _d86]); _ok86 = True
            _tn86 = Path(str(_b86) + "-tony.txt"); _subj86 = _tn86.read_text(encoding="utf-8").split("\n", 1)[0] if _tn86.exists() else None
            _th86 = Path(str(_b86) + "-tony.html"); _html86 = _th86.read_text(encoding="utf-8") if _th86.exists() else ""; _ttx86 = _tn86.read_text(encoding="utf-8") if _tn86.exists() else ""
    except SystemExit as _e86: _R86, _ok86 = None, str(_e86)
    if _ok86 is True:   # Steven Oct 27 2026 2:27 PM: every conflict email to Tony has exactly this subject
        L.ok("R86", _m86.TONY_SUBJECT == "Calendar Conflicts Report" and _subj86 == "Subject: " + _m86.TONY_SUBJECT,
             f"Tony file subject line is exactly 'Subject: Calendar Conflicts Report' ({_subj86!r})")
    if _ok86 is True:   # Steven Oct 27 2026 3:16/3:17 PM: Tony email is one HTML table; RPM values are a timely live read
        import re as _re86
        L.ok("R86", len(_re86.findall(r"<table\b", _html86)) == 1 and "<th" in _html86 and f"<title>{_m86.TONY_SUBJECT}</title>" in _html86 and "<style" not in _html86,
             "Tony HTML email exists, has exactly one table with a header row, inline CSS only, title = exact subject")
        # Steven Oct 27 2026 11:40 PM: simplified Tony table wording; a plain "Mismatch" reason column; Palm Hill and RPM recurring flags shown On/Off
        L.ok("R86", all(f"<th" in _html86 and c in _html86 for c in ("Mismatch", "Palm Hill recurring", "RPM recurring")) and "Mismatch: Mismatch" not in _ttx86 and ("On" in _ttx86 and "Off" in _ttx86),
             "Tony table has a Mismatch column plus Palm Hill recurring and RPM recurring columns showing On/Off")
        L.ok("R86", bool(_R86.get("rpm_fetched")) and "Oct 16" not in _R86["rpm_fetched"] and _ttx86 and "Oct 16" not in _ttx86,
             f"RPM values carry a live-read stamp ({_R86.get('rpm_fetched')}); no Oct 16 notes in the Tony email")
    L.ok("R86", _ok86 is True, f"meeting conflict report runs for {C.ISSUE} {'' if _ok86 is True else _ok86}")
    if _R86:
        # Oct 27 2026 2:24 PM: Steven released R62/R62b/R62c for Nov 1 (calendar only; Tony agreed Oct 26). No row may say
        # CONFLICT-OVERRIDDEN-BY-RULE; Finance and P&E stay listed, as agenda-differs only.
        _ovr86 = [r["name"] for r in _R86["rows"] if any(d[0] == "CONFLICT-OVERRIDDEN-BY-RULE" for d in r["diffs"])]
        L.ok("R86", not _ovr86 and not _R86["overrides"], f"no CONFLICT-OVERRIDDEN-BY-RULE rows (calendar only) {_ovr86 or ''}")
        # Oct 27 2026 2:43 PM: P&E "a.m." is a known typo (reference only); RPM day differences on calendar dates are reference only.
        _cal86 = [r for r in _R86["rows"] if r["cal_date"]]
        # R86d (Nov 22 calendar refresh, Nov 19 2026; PROPOSED): the "agenda-differs only" requirement applies when
        # Finance has agenda diffs in this window. Nov 22's Finance row (Thu Dec 17, 10:00 AM) is a match with no
        # agenda difference; that is not a failure. Finance must still appear; any diffs must all be Agenda: only.
        _fin86_rows = [r for r in _cal86 if "Finance" in r["name"]]
        _fin86 = [d[0] for r in _fin86_rows for d in r["diffs"]]
        _pe86 = [r for r in _cal86 if "Planning" in r["name"]]
        L.ok("R86", bool(_fin86_rows) and all(k.startswith("Agenda:") for k in _fin86),
             f"Finance listed" + (f" as agenda-differs only {_fin86}" if _fin86 else f" with no agenda difference this window ({len(_fin86_rows)} row(s))"))
        # Nov 15: the Oct P&E agenda ("a.m." typo) is out of the window; a P&E row with an agenda ref must still mark it reference-only
        L.ok("R86", (not _pe86 or all(not r["diffs"] and all(k == "Agenda: known typo" for k, _ in r["refs"] if k.startswith("Agenda")) for r in _pe86)),  # Dec 13 scope: no P&E meeting in the window = nothing to check
             "P&E rows: no counted differences (the Oct a.m. agenda wording stays a known typo, not counted)")
        _rpm86 = [r["name"] for r in _cal86 if any(k.startswith("RPM") for k, _ in r["diffs"])]
        # R86c (Nov 22 box-only test build, Nov 15 2026): an RPM-only meeting (no calendar date) stays a report item WHEN there is one;
        # a week with none is not a failure (before: the check required at least one RPM-only row and failed the Nov 22 window).
        _rpmonly86 = [r for r in _R86["rows"] if not r["cal_date"]]
        L.ok("R86", not _rpm86 and all(r.get("rpm") or r.get("agenda") for r in _rpmonly86),
             f"RPM differences on calendar dates are reference only {_rpm86}; RPM-only meetings stay items ({len(_rpmonly86)} this window)")
else:
    L.ok("R86", False, "scripts/meeting_conflict_report.py missing")
# R87 (Steven Oct 27 2026 2:24 PM, Tony's option c): from Nov 1 (MEETINGS_ALL_IN_WINDOW) the Meetings rows are every calendar
# committee/board meeting in the window, none missing, none twice; Finance prints the calendar's Mon Nov 16 10:00 AM; no overrides.
if C.ISSUE >= "2026-11-01" and getattr(C, "MEETINGS_ALL_IN_WINDOW", False):
    _cal87 = json.load(open(audit["calendar_file"])) if Path(str(audit.get("calendar_file", ""))).exists() else None
    if _cal87 is None: L.ok("R87", False, f"calendar snapshot {audit.get('calendar_file')} missing")
    else:

        import issue_ctx as _ix87; _w87 = _ix87.windows(C.ISSUE)["MEETINGS"]
        _re87 = re.compile(r"\bcommittee\b|\bboard of directors\b" + ("|" + C.MEETINGS_NAME_RE_EXTRA if getattr(C, "MEETINGS_NAME_RE_EXTRA", None) else ""), re.I)  # R87b
        _exp87 = sorted({(e["date"], e["start"], e["name"].lower().replace("&", "and").replace("building ", "buildings ").replace(" meeting", "").strip())
                         for e in _cal87["events"] if e.get("category") == "Meetings" and _re87.search(e["name"]) and e.get("status") == "CONFIRMED"
                         and e["name"] != "Private Event" and not _sr83.reserved_only_name(e.get("name")) and "test" not in e["name"].lower() and _w87[0] <= e["date"] <= _w87[1]})
        _got87 = [(d, n.lower().replace(" meeting", "").strip()) for d, n in audit["meetings"]]
        _miss87 = [x for x in _exp87 if (x[0], x[2]) not in _got87]
        L.ok("R87", not _miss87 and len(_got87) == len(set(_got87)) and len(_got87) == len(_exp87),
             f"Meetings rows = every calendar meeting {_w87[0]}..{_w87[1]} ({len(_got87)} rows, {len(_exp87)} on calendar) missing {_miss87}")
        # Finance row = calendar Mon Nov 16 10:00 AM: content-file MEETING_ROW_CHECKS (rule R87) above (R71b: no issue text in core)
        L.ok("R87", not getattr(C, "MTG_OVERRIDE", {}) and not getattr(C, "MTG_OVERRIDE_SOURCE", {}), "no MTG_OVERRIDE keys in the Nov 1 content")
# R88 (Steven Oct 29 2026 11:11 AM): new Did You Know items from the content file's DYK_NEW_JSON are the top R57 blocks, in order,
# title + verbatim teaser + More -> to the final page, which exists with one Listen and no retyped phone number; archive row present.
if getattr(C, "DYK_NEW_JSON", None):
    _R = Path(__file__).resolve().parents[2]; _dn = json.load(open(_R / C.DYK_NEW_JSON, encoding="utf-8"))
    _bl = re.findall(r'class="ph-dyk-title"[^>]*>([^<]*)</div><div[^>]*>([^<]*)</div><div class="ph-dyk-more"[^>]*><a href="([^"]+)"', page)
    for _n, _it in enumerate(_dn["items"]):
        _pg = _dn["page_prefix"] + _it["preview_page"]; _pf = _R / "pages" / _pg
        _ok = (len(_bl) > _n and _html.unescape(_bl[_n][0]) == _it["title_display"] and _html.unescape(_bl[_n][1]) == _it["teaser"]
               and _bl[_n][2].endswith("/pages/" + _pg) and _sr83.dyk_new_item_teaser_ok(_it))
        _pt = _pf.read_text(encoding="utf-8") if _pf.exists() else ""
        _ok = _ok and _pt.count('class="ph-listen"') == 1 and not re.search(r"\d{3}-\d{3}-\d{4}", text(_pt.split("<main>")[1].split("</main>")[0]) if "<main>" in _pt else "x")
        _ai = (_R / "archive/archive-items.json").read_text(encoding="utf-8")
        L.ok("R88", _ok and f'"page": "{_pg}"' in _ai, f"new Did You Know {_it['id']} is block {_n + 1} (title, verbatim teaser, More -> {_pg}), page has Listen, archive row")
# R118 (Steven Nov 7 2026): the Nov 8 Sunshine Directors email stays on the main card as plain text.
# A rebuild that cuts the teaser back to the semicolon fails here. The item page keeps the prayers clause and the email.
if C.ISSUE == "2026-11-08":
    _why118 = _sr83.sunshine_main_card_problem(page)
    L.ok("R118", _why118 == "", "main Did You Know card includes the Sunshine Directors email as plain text" + (f" ({_why118})" if _why118 else ""))
    _sd118 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
    if _sd118.exists():
        _why118s = _sr83.sunshine_main_card_problem(_sd118.read_text(encoding="utf-8"))
        L.ok("R118", _why118s == "", "SEND main card includes the Sunshine Directors email as plain text" + (f" ({_why118s})" if _why118s else ""))
    _ip118 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages" / _sr83.SUNSHINE_DYK_PAGE
    _why118p = _sr83.sunshine_item_page_problem(_ip118.read_text(encoding="utf-8")) if _ip118.exists() else "item page missing"
    L.ok("R118", _why118p == "", "Sunshine Directors item page keeps the full printed body and plain-text email" + (f" ({_why118p})" if _why118p else ""))
# R89 (Steven Oct 29 2026 11:33 AM): with DYK_CARRY_PREVIOUS=False the main page Did You Know is exactly this issue's new items,
# then one Did You Know Archives line; the previous issue's items are not on the page but keep their pages and archive rows.
if "Did You Know?" in _HID:   # R104: no new Did You Know item -> no header, no rows, and last week's items stay off (R89)
    L.ok("R104", ">Did You Know?</span>" not in page and "Did You Know Archives →" not in page and 'class="ph-dyk-item"' not in page,
         "Did You Know hidden: no header, no rows (no new item)")
elif not getattr(C, "DYK_CARRY_PREVIOUS", True):
    _R = Path(__file__).resolve().parents[2]
    _dn = json.load(open(_R / C.DYK_NEW_JSON, encoding="utf-8")) if getattr(C, "DYK_NEW_JSON", None) else {"items": []}
    _dn = {"items": [{"title_display": r["title"]} for r in (getattr(C, "DYK_REPRISE", None) or [])] + _dn["items"]}
    _a89 = page.find(">Did You Know?</span>"); _seg89 = page[_a89:page.find("Did You Know Archives →", _a89)]
    _t89 = [_html.unescape(t) for t in re.findall(r'class="ph-dyk-title"[^>]*>([^<]*)</div>', _seg89)]
    L.ok("R89", _a89 > 0 and _t89 == [i["title_display"] for i in _dn["items"]] and page.count("Did You Know Archives →") == 1,
         f"main page Did You Know = only this issue's new items {_t89}, one Did You Know Archives line")
    _ai89 = json.loads((_R / "archive/archive-items.json").read_text(encoding="utf-8"))
    _prev = [r for r in _ai89["sections"]["did-you-know"]["items"] if r.get("date") == C.DYK_ROW_DATE]
    _arch = (_R / "pages/archive/did-you-know.html").read_text(encoding="utf-8")
    _gone = [r["page"] for r in _prev if not (_R / "pages" / r["page"]).exists() or r["page"] not in _arch or ("/pages/" + r["page"]) in page]
    L.ok("R89", bool(_prev) and not _gone, f"previous issue's {len(_prev)} Did You Know items keep page + archive row, off the main page {_gone}")
# R90 (Steven Oct 29 2026 12:50 PM): a Did You Know item built from an email/message (source_line in DYK_NEW_JSON) shows that
# source line, plain (no link), outside the content card right above the Did You Know Archives line; byline stays last in the card (R33).
if getattr(C, "DYK_NEW_JSON", None):
    _R = Path(__file__).resolve().parents[2]; _dn = json.load(open(_R / C.DYK_NEW_JSON, encoding="utf-8"))
    for _it in _dn["items"]:
        if not _it.get("source_line"): continue
        _pt = (_R / "pages" / (_dn["page_prefix"] + _it["preview_page"])).read_text(encoding="utf-8")
        _m = re.search(r'<div class="content-card">([\s\S]*?)</div>\n<p class="source dyk-email-source"[^>]*>([^<]*)</p>\n<p class="source"[^>]*><a [^>]*>Did You Know Archives →', _pt)
        _ok = bool(_m) and _html.unescape(_m.group(2)) == _it["source_line"] and _m.group(1).endswith(f'<p class="dyk-byline">{_html.escape(_it["byline"])}</p>') if _it.get("byline") else bool(_m)
        L.ok("R90", _ok and _pt.count("dyk-email-source") == 1, f"{_it['id']} page cites its source email: {_it['source_line']!r}")
# R126 (Steven Nov 13 2026 9:16 PM ET): a Did You Know or notice body must not print the same
# substantial regulation or paragraph twice. A Rules DYK with an intro uses summary-then-rule-once
# (official text verbatim once; a contributor closing note stays verbatim next to the Rules PDF link).
_R126 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
_r126_pages = []
if getattr(C, "DYK_NEW_JSON", None):
    _dn126 = json.load(open(_R126 / C.DYK_NEW_JSON, encoding="utf-8"))
    for _it126 in _dn126["items"]:
        _r126_pages.append((_dn126["page_prefix"] + _it126["preview_page"], _it126))
for _wm126 in getattr(C, "WM_COPIES", []) or []:
    if isinstance(_wm126, (list, tuple)) and _wm126:
        _r126_pages.append((_wm126[0], None))
_seen126 = set()
for _n126, _it126 in _r126_pages:
    if _n126 in _seen126: continue
    _seen126.add(_n126)
    _f126 = _R126 / "pages" / _n126
    _t126 = _f126.read_text(encoding="utf-8") if _f126.exists() else ""
    _p126 = _sr83.repeated_regulation_problems(_t126)
    L.ok("R126", bool(_t126) and not _p126, f"{_n126}: regulation or paragraph text is not repeated" + (f" {_p126}" if _p126 else ""))
    if _it126 and _it126.get("intro"):
        _why126 = _sr83.rules_dyk_r126_problems(_t126, _it126)
        L.ok("R126", _why126 == "", f"{_n126}: summary intro, official rule once, closing note not merged into the summary" + (f" ({_why126})" if _why126 else ""))
# R91 (Steven Oct 29 2026 7:33 PM): DYK_REPRISE items are the top blocks (title, teaser = text printed then, More -> existing live
# page, no new archive row); parked pages (DYK_PARKED_PAGES) are not in the repo tree, the issue, or any archive row/page.
if getattr(C, "DYK_REPRISE", None) or getattr(C, "DYK_PARKED_PAGES", None):
    _R = Path(__file__).resolve().parents[2]
    _bl91 = re.findall(r'class="ph-dyk-title"[^>]*>([^<]*)</div><div[^>]*>([^<]*)</div><div class="ph-dyk-more"[^>]*><a href="([^"]+)"', page)
    for _n, _it in enumerate(getattr(C, "DYK_REPRISE", None) or []):
        _ok = len(_bl91) > _n and _html.unescape(_bl91[_n][0]) == _it["title"] and _html.unescape(getattr(C, _it["text_html"])).startswith(_html.unescape(_bl91[_n][1])) and _html.unescape(_bl91[_n][1])[-1:] in ".?!" and _bl91[_n][2] == _it["href"]
        L.ok("R91", _ok and (_R / "pages" / _it["href"].split("/pages/", 1)[1]).exists(), f"Did You Know block {_n + 1} = {_it['title']!r} re-run as printed, More -> {_it['href']}")
    _arch91 = [(_R / "archive/archive-items.json").read_text(encoding="utf-8"), (_R / "pages/archive/did-you-know.html").read_text(encoding="utf-8"), (_R / "pages/archive/archive-index.json").read_text(encoding="utf-8")]
    for _pp in getattr(C, "DYK_PARKED_PAGES", None) or []:
        L.ok("R91", not (_R / "pages" / _pp).exists() and _pp not in page and not any(_pp in t for t in _arch91), f"parked {_pp}: not in the tree, issue or archive")
# R94 (Steven Oct 30 2026 4:02 PM): the NL output (-> SEND / email) is script-free; only the review/live preview copy gets the
# in-place Listen block (checked after sync by scripts/check_preview_send_stamp.py).
import page_listen as _pl94
if _pl94.v2_for(C.ISSUE):
    L.ok("R94", "<script" not in page.lower(), "NL output (preview -> SEND/email) has no <script>")
    _sd94 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
    if _sd94.exists(): L.ok("R94", "<script" not in _sd94.read_text(encoding="utf-8").lower(), "SEND copy has no <script>")
    _src174 = (Path(__file__).resolve().parents[2] / "scripts" / "listen_inplace.html").read_text(encoding="utf-8")
    _p174 = _sr83.listen_nav_source_problems(_src174)
    L.ok("R174", not _p174, "website Listen block has no hidden-iframe / background-load / speech path (R116 in-place Stop retired)" + (f" {_p174}" if _p174 else ""))
    _why119 = _sr83.listen_iphone_tree_problems(Path(__file__).resolve().parents[2])
    L.ok("R119", not _why119, "iPhone listen page shows Tap to listen and the first Listen tap starts unless speech has begun" + (f" ({_why119[0]})" if _why119 else ""))
# R97 (Steven Oct 30 2026 10:11 PM): SEND/email copy has no pure-white table/tr/td backgrounds (Gmail iOS dark mode -> black
# bands with dark text); they carry EMAIL_TINT on the row AND each cell (style + bgcolor), and the head says color-scheme light only.
import email_dark_mode as _dm97
if _dm97.applies(C.ISSUE):
    _sd97 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
    if _sd97.exists():
        _s97 = _sd97.read_text(encoding="utf-8")
        L.ok("R97", not _dm97.find_white(_s97), f"SEND: no pure-white row/cell/table backgrounds {_dm97.find_white(_s97)[:3]}")
        L.ok("R97", _dm97.head_ok(_s97), "SEND head: color-scheme light only / supported-color-schemes light + :root{color-scheme:light only;}")
        _p147 = _dm97.forward_light_problems(_s97)
        L.ok("R147", not _p147, "SEND: body, wrappers and section containers have explicit light backgrounds and text color" + (f" {_p147[:3]}" if _p147 else ""))
# R98 (Steven Oct 30 2026 10:39 PM): no border-left accent on chair-report rows or Did You Know items (preview + SEND), from Nov 1.
if C.ISSUE >= "2026-11-01":
    _p98 = [page] + ([(ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8")] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else [])
    L.ok("R98", not any(re.search(r"<td[^>]*border-left:\s*\d+px", x) for x in _p98), "no border-left accent bar on table cells (chair reports, Did You Know)")
# R99/R101: optional TOP_BANNERS (or TOP_BANNER) each exactly once, in order, all above the first section (preview + SEND);
# compact size (R101: heading 17px, padding 8px 12px); none otherwise.
_tbs99 = list(getattr(C, "TOP_BANNERS", None) or ([C.TOP_BANNER] if getattr(C, "TOP_BANNER", None) else []))
for _n99, _x99 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
    _c99 = _x99.count('class="ph-top-banner"')
    if not _tbs99: L.ok("R99", _c99 == 0, f"{_n99}: no top banner (issue defines none)"); continue
    _f99 = min([i for i in (_x99.find('<div class="canonical-section">'), _x99.find('<div class="section04">')) if i > 0] or [len(_x99)])
    _ps99 = [m.start() for m in re.finditer('class="ph-top-banner"', _x99)]
    L.ok("R99", _c99 == len(_tbs99) and all(0 < i < _f99 for i in _ps99), f"{_n99}: exactly {len(_tbs99)} top banner(s), above the first section")
    _last = -1
    for _tb in _tbs99:
        _bd = html.escape(_tb.get("body") or ""); _hd = html.escape(_tb["heading"].split(" ", 1)[1])
        _ih = _x99.find(_hd)
        L.ok("R99", (not _bd or _x99.count(_bd) == 1) and _x99.count(_hd) == 1 and _ih > _last, f"{_n99}: banner '{_hd}' verbatim once, in order")
        _last = _ih
    L.ok("R99", _x99.count("&#9200;") == 2, f"{_n99}: two clock icons")
    _seg = _x99[_ps99[0]:_f99] if _ps99 else ""
    L.ok("R101", "font:700 20px" not in _seg and "padding:12px 14px" not in _seg and _seg.count("font:700 17px/22px") == len(_tbs99), f"{_n99}: banners compact (17px heading, 8px 12px padding)")
# R101b (Steven Oct 31 2026 7:57 PM): vote banner uses two US flags, no ballot-box icon (preview + SEND).
for _n101b, _x101b in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
    if any("vote" in _b.get("heading", "").lower() for _b in getattr(C, "TOP_BANNERS", [])):
        L.ok("R101b", _x101b.count("&#9733;") == 2 and "&#127482;" not in _x101b and "&#128499;" not in _x101b and "\U0001F5F3" not in _x101b, f"{_n101b}: vote banner has two BMP stars (R101f), no flags or ballot box")
        L.ok("R101c", "vote on Tuesday, November 3!" in _x101b, f"{_n101b}: vote banner heading shows the date (Tuesday, November 3)")  # R101c (Steven Oct 31 2026 9:13 PM)
        L.ok("R101d", "Did you set your clocks back one hour?" in _x101b and "Enjoy the extra hour!" in _x101b and "Remember to turn your clocks back" not in _x101b, f"{_n101b}: clock banner says 'Did you set your clocks back one hour?', no 'Remember' line")  # R101d (Steven Oct 31 2026 10:18 PM)
        L.ok("R101e", "vote on Tuesday, November 3!" in _x101b and "vote here in the park" not in _x101b, f"{_n101b}: vote banner is heading only, no 'vote here in the park' line")  # R101e (Steven Oct 31 2026 10:18 PM)
    if C.ISSUE >= "2026-11-01":
        _nb101f = [c for c in _x101b if ord(c) > 0xFFFF] + [m for m in re.findall(r"&#(x[0-9a-fA-F]+|\d+);", _x101b) if int(m[1:], 16) > 0xFFFF if m[0] in "xX"] + [m for m in re.findall(r"&#(\d+);", _x101b) if int(m) > 0xFFFF]
        L.ok("R101f", not _nb101f, f"{_n101b}: no non-BMP characters or entities (MyNetWire shows them as ???): {_nb101f[:5]}")  # R101f (Steven Nov 1 2026 12:32 AM)
# R103 (Steven Oct 31 2026, via Susan): the issue's FIRST_NOTICE is the first Community Notice row (preview + SEND).
if getattr(C, "FIRST_NOTICE", None):
    for _n103, _x103 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _cn103 = lc._section(_x103, "Community Notices") or ""
        _pos = [(_cn103.find(__import__("html").escape(t)), t) for t in lc.NOTICES_EXPECTED if _cn103.find(__import__("html").escape(t)) >= 0]
        L.ok("R103", bool(_pos) and min(_pos)[1] == C.FIRST_NOTICE and lc.NOTICES_EXPECTED[0] == C.FIRST_NOTICE, f"{_n103}: first Community Notice is {C.FIRST_NOTICE}")
# R102 (Steven Oct 31 2026 7:33 PM): each REQUIRED_TEL number appears as a tap-to-call link
# in preview and SEND when that notice is on this issue's main page, and always on its copy page
# (the page stays live even if R130 drops the notice from the issue).
for _lb101, _num101, _pg101 in getattr(C, "REQUIRED_TEL", []):
    _h101 = 'href="tel:+1' + re.sub(r"\D", "", _num101) + '"'
    _srcs101 = []
    if _lb101 in (lc.NOTICES_EXPECTED or []):
        _srcs101 += [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else [])
    _pp101 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages" / _pg101
    _srcs101.append(("page " + _pg101, _pp101.read_text(encoding="utf-8") if _pp101.exists() else ""))
    for _n101, _x101 in _srcs101:
        L.ok("R102", _h101 in _x101 and _num101 in _x101, f"{_n101}: {_lb101} phone {_num101} is a tel: link")
# R70d: while the builder itself is checking a new preview, an older SEND is the previous build's copy and is regenerated afterwards.
# Standalone checks remain strict for every copy.
def _previous_send_in_build():
    o = __import__("os")
    if o.environ.get("PHNEWS_BUILD_PHASE") != "1":
        return False
    import check_preview_send_stamp as _r
    sd = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
    pv = ROOT / f"PHNEWS-{C.ISSUE}-preview.html"
    if not sd.exists() or not pv.exists():
        return False
    return _r.send_is_older(C.ISSUE, sd.read_text(encoding="utf-8"), pv.read_text(encoding="utf-8"))

# R104 (Steven Nov 1 2026 11:55 AM): hidden sections absent from preview + SEND; every section shown has at least one item row.
for _n104, _x104 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() and not _previous_send_in_build() else []):
    for _h in _HID: L.ok("R104", f">{html.escape(_h)}</span>" not in _x104 and f">{_h}</span>" not in _x104, f"{_n104}: hidden section '{_h}' has no header")
    if C.ISSUE >= "2026-11-08":
        _empty = [t for _, t in lc._headings(_x104) if "<tr" not in lc._section(_x104, t) and "<a " not in lc._section(_x104, t)]
        L.ok("R104", not _empty, f"{_n104}: no section header without items {_empty}")
_vis = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->|<[^>]+>", " ", page)
L.ok("R83", not re.search(r"\b(test|review|dry[ -]?run)\b", _vis, re.I), "no test / review / dry run text in the preview")
L2 = lc.Locks(); lc.check_title_months(L2, {"newsletter": page})
# L27b/c webmaster-source counts: superseded by R47 (style_rules.assert_webmaster_more), enforced inside the builder
# R70/R70b (Steven Nov 4 2026 9:06 PM): preview vs SEND stamps are counted here, and SEND must not be older than the preview.
import check_preview_send_stamp as _r70
_sd70 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"; _pv70 = ROOT / f"PHNEWS-{C.ISSUE}-preview.html"
_rp70 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
_bp70 = __import__("os").environ.get("PHNEWS_BUILD_PHASE") == "1"  # R70d: set only by build_core's own run_checks call (SEND is regenerated by publish_issue AFTER the build)
_f70, _p70 = _r70.check(C.ISSUE, ROOT, _rp70, build_phase=_bp70)
_href70 = [f for f in _f70 if f.startswith("R115")]  # R115 is its own line; a link 404 is not a stamp mismatch
_f70 = [f for f in _f70 if not f.startswith("R115")]
L.ok("R70", not _f70, f"preview and SEND show the same Calendar check + masthead time ({_p70[0]})" + (f": {'; '.join(_f70)}" if _f70 else ""))
# R115 / R115b (Steven Nov 12 2026): every dated live preview from Nov 1 on, not only this issue
if C.ISSUE >= _r70.ABSOLUTE_FROM or _href70:
    L.ok("R115", not _href70, "every live preview from Nov 1 on has absolute https://palmhillnews.vercel.app/pages/... links that exist under pages/" + (f": {'; '.join(_href70)}" if _href70 else ""))
def _ts70(f):  # 'Calendar check - November 4, 8:53 PM' -> sortable (month, day, minutes); content stamp, not file mtime (re-renders keep it)
    from datetime import datetime as _dt
    m = re.search(r"([A-Z][a-z]+ \d{1,2}), (\d{1,2}:\d{2} [AP]M)", _r70.stamps(f.read_text(encoding="utf-8"))[0])
    return _dt.strptime(f"{C.ISSUE[:4]} {m.group(1)} {m.group(2)}", "%Y %B %d %I:%M %p") if m else None
_a70, _b70 = (_ts70(_sd70), _ts70(_pv70)) if _sd70.exists() and _pv70.exists() else (None, None)
L.ok("R70b", _bp70 or not (_a70 and _b70 and _a70 < _b70), "SEND is not from an earlier build than the preview (else re-run publish_issue)" + (" [build phase R70d: SEND not regenerated yet; strict once publish_issue has run]" if _bp70 and _a70 and _b70 and _a70 < _b70 else ""))

# R127 / R128 (Steven Nov 14 2026): archive lists only shipped issues; current week stays out
# until the following week after the send; every earlier shipped issue must be listed.
# R129: keep original palm placement; paint masthead gaps green (Nov 15+).
_repo_arch = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
_h127 = _sr83.archive_unsent_or_current_week_problems(_repo_arch, C.ISSUE)
L.ok("R127", not _h127, "archive index lists only shipped issues from before the current week" + (f": {'; '.join(_h127)}" if _h127 else ""))
_h128 = _sr83.archive_missing_sent_problems(_repo_arch, C.ISSUE)
L.ok("R128", not _h128, "every shipped issue older than the current week is in the archive index" + (f": {'; '.join(_h128)}" if _h128 else ""))
if C.ISSUE >= "2026-11-15":
    for _n129, _x129 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p129 = _sr83.masthead_seam_problems(_x129)
        L.ok("R129", not _p129, f"{_n129}: green masthead keeps original palm placement and paints gaps green" + (f" {_p129}" if _p129 else ""))
# R131 / R132 (Steven Nov 14 2026, evening ET, Gmail app on iPhone): Listen icons are the small
# 48px PNG; only the wrapping masthead cell paints the green.
if C.ISSUE >= "2026-11-15":
    for _n131, _x131 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p131 = _sr83.listen_icon_problems(_x131, _repo_arch)
        L.ok("R131", not _p131, f"{_n131}: Listen icons use the small 48px speaker PNG" + (f" {_p131}" if _p131 else ""))
        _p132 = _sr83.masthead_single_paint_problems(_x131)
        L.ok("R132", not _p132, f"{_n131}: only the wrapping masthead cell paints the green (no painted cell edges)" + (f" {_p132}" if _p132 else ""))
# R130 (Steven Nov 14 2026 5:58 PM ET): a Community Notice that ran in the previous
# sent issue is off this issue unless it is on NOTICES_KEEP_FROM_PREVIOUS.
# Check the current issue preview/SEND only — never the frozen archive issue pages.
if C.ISSUE >= "2026-11-15":
    _keep130 = getattr(C, "NOTICES_KEEP_FROM_PREVIOUS", []) or []
    for _n130, _x130 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p130 = _sr83.notice_repeat_from_previous_problems(_repo_arch, C.ISSUE, _x130, _keep130)
        L.ok("R130", not _p130, f"{_n130}: no previous-issue Community Notice returns except the keep-list" + (f" {'; '.join(_p130)}" if _p130 else ""))

# R133 / R133b / R133c (Steven Nov 15 2026 ~11:13-11:15 AM ET): Palm Hill address = 1800 Seminole Boulevard, Largo, Florida
# 33778; "Office" phone = (727) 581-8729 (after-hours (727) 269-8236 and other Reference Guide numbers allowed); no
# handwritten map labels transcribed; content-file SOURCE_TYPO_FIXES wrong words absent. Checks the current issue's
# preview, SEND, every notice/copy page this issue renders, and its not-yet-sent Community Notices archive rows.
if C.ISSUE >= "2026-11-15":
    _rp133 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _ok133 = _sr83.reference_guide_phones(page)
    _x133 = [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else [])
    for _pg133 in sorted({w[0] for w in getattr(C, "WM_COPIES", []) or []} | {q["page"] for q in getattr(C, "NOTICE_PAGES", []) or []}):
        _f133 = _rp133 / "pages" / _pg133
        if _f133.exists(): _x133.append(("page " + _pg133, _f133.read_text(encoding="utf-8")))
    _ai133 = json.loads((_rp133 / "archive" / "archive-items.json").read_text(encoding="utf-8"))
    _rows133 = [r for r in _ai133["sections"]["community-notices"]["items"] if C.ISSUE in (r.get("issues") or [])]
    _x133.append(("community-notices archive rows", "\n".join(_html.escape(r.get("text", "")) for r in _rows133)))
    for _n133, _t133 in _x133:
        _p133 = _sr83.palm_hill_facts_problems(_t133, _ok133)
        L.ok("R133", not _p133, f"{_n133}: Palm Hill ZIP 33778, office (727) 581-8729, no handwritten map labels" + (f" {_p133}" if _p133 else ""))
        _q133 = _sr83.source_typo_problems(_t133, getattr(C, "SOURCE_TYPO_FIXES", []))
        L.ok("R133c", not _q133, f"{_n133}: source typos corrected at Steven's direction are absent" + (f" {_q133}" if _q133 else ""))
# R134 (Steven Nov 15 2026 11:32 AM ET): text OCR'd from a handwritten image is not settled until Steven approves it.
if C.ISSUE >= _sr83.R134_FROM:
    _p134 = _sr83.ocr_items_problems(getattr(C, "WM_COPIES", []), getattr(C, "OCR_ITEMS", []), lc.NOTICES_EXPECTED or [])
    L.ok("R134", not _p134, "OCR'd handwritten text is marked and approved by Steven" + (f" {' | '.join(_p134)}" if _p134 else ""))
# R140 (Steven Nov 20 2026 5:03 PM ET): Reference Guide trash/recycling is the minimal Starting December 1st list.
# R141: full Fed Up Trash Valet source details run as a Community Notice (copy page + teaser).
if C.ISSUE >= _sr83.R140_FROM:
    _rp140 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    for _n140, _x140 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p140 = _sr83.reference_trash_problems(_x140, C.ISSUE)
        L.ok("R140", not _p140, f"{_n140}: Reference Guide trash entry is the minimal bullet list" + (f" {_p140}" if _p140 else ""))
if _sr83.R141_FROM <= C.ISSUE <= _sr83.R141_UNTIL:
    _rp141 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _pf141 = _rp141 / "pages" / _sr83.VALET_NOTICE_PAGE
    _pg141 = _pf141.read_text(encoding="utf-8") if _pf141.exists() else ""
    for _n141, _x141 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p141 = _sr83.valet_notice_problems(_x141, _pg141)
        L.ok("R141", not _p141, f"{_n141}: valet-trash source details are in the Community Notice" + (f" {_p141}" if _p141 else ""))
# R142 (Steven Nov 20 2026 7:40 PM ET, "Cut those"): legal/safety items cut from the unredacted
# Nov 13 weekly manager update must not appear in the update page, preview, SEND, or archive.
if C.ISSUE >= _sr83.R142_FROM:
    _rp142 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _targets142 = []
    _pf142 = _rp142 / "pages" / _sr83.R142_PAGE
    if _pf142.exists():
        _targets142.append((_sr83.R142_PAGE, _pf142.read_text(encoding="utf-8")))
    _targets142.append(("preview", page))
    _sf142 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
    if _sf142.exists():
        _targets142.append(("SEND", _sf142.read_text(encoding="utf-8")))
    _af142 = _rp142 / "pages/archive/weekly-manager-updates.html"
    if _af142.exists():
        _targets142.append(("weekly-manager-updates archive", _af142.read_text(encoding="utf-8")))
    # Also fail if the issue content still lists a cut phrase (builder source, not a hand patch).
    for _attr142 in ("WMU_INTRO", "WMU_1023"):
        _src142 = getattr(C, _attr142, None) or []
        _blob142 = "\n".join(_src142 if isinstance(_src142, (list, tuple)) else [_src142])
        _targets142.append((f"content {_attr142}", _blob142))
    for _n142, _x142 in _targets142:
        _p142 = _sr83.wmu_legal_redact_problems(_x142, _n142)
        L.ok("R142", not _p142, f"{_n142}: cut legal/safety phrases are absent" + (f" {_p142}" if _p142 else ""))

# R143 (Steven Nov 21 2026 4:02 PM ET): a dated event on the club calendar is not also a Community Notice.
if C.ISSUE >= _sr83.R143_FROM:
    import glob as _glob143
    _cals143 = sorted(_glob143.glob(str(ROOT / "data" / "cal-*.json")))
    _evs143 = []
    if _cals143:
        _evs143 = __import__("json").load(open(_cals143[-1], encoding="utf-8")).get("events") or []
    _keep143 = set(getattr(C, "R143_KEEP_AS_NOTICE", ()) or ())
    _year143 = int(C.ISSUE[:4])
    for _n143, _x143 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p143 = _sr83.calendar_notice_duplicate_problems(_x143, _evs143, keep_as_notice=_keep143, default_year=_year143, label=_n143)
        L.ok("R143", not _p143, f"{_n143}: dated club-calendar events are not duplicated as Community Notices" + (f" {_p143}" if _p143 else ""))

# R144 (Steven Nov 23 2026 2:05 AM ET, voice): Steven-supplied teaser additions are recorded
# and leave the source sentence / notice page body intact; Nov 29 keeps the approved notice list.
if C.ISSUE >= _sr83.R144_FROM:
    _add144 = getattr(C, "NOTICE_TEASER_ADDITIONS", None) or {}
    _repo144 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _pages144 = {}
    for _title144, _rec144 in _add144.items():
        _href144 = None
        for _row144 in (getattr(C, "NOTICES", []) or []):
            if _row144 and _row144[0] == _title144:
                _href144 = _row144[3] if len(_row144) > 3 else None
                break
        if _href144:
            _fn144 = str(_href144).rsplit("/", 1)[-1].split("?")[0]
            _fp144 = _repo144 / "pages" / _fn144
            if _fp144.exists():
                _pages144[_title144] = _fp144.read_text(encoding="utf-8")
    _from_file144 = {n[0]: n[1] for n in (getattr(C, "NOTICES", []) or []) if n and n[0] in _add144}
    for _n144, _x144 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _tease144 = dict(_from_file144)
        for _title144 in _add144:
            _html_t144 = _sr83.r144_teaser_from_html(_x144, _title144)
            if _html_t144:
                _tease144[_title144] = _html_t144
        _p144 = _sr83.steven_teaser_addition_problems(_tease144, _add144, _pages144, label=_n144)
        L.ok("R144", not _p144, f"{_n144}: Steven-supplied teaser additions are recorded and leave the source intact" + (f" {_p144}" if _p144 else ""))
        _k144 = _sr83.r144_keep_list_problems(C.ISSUE, _x144)
        L.ok("R144", not _k144, f"{_n144}: Community Notices are the approved keep-list" + (f" {_k144}" if _k144 else ""))

# R145 (Steven Nov 23 2026, t1864u): a Steven-picked single photo from a cover
# collage appears on the main-page Community Stories card; the story page keeps the full cover (R84).
if C.ISSUE >= _sr83.R145_FROM and getattr(C, "STORY", None):
    _repo145 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _sj145 = json.load(open(_repo145 / C.STORY["json"], encoding="utf-8"))
    _mp145 = _sj145.get("main_photo")
    if _mp145:
        _cover145 = ((_sj145.get("photo") or {}).get("src") or "").strip() or None
        _spf145 = _repo145 / "pages" / _sj145["live_page_planned"]
        _sp145 = _spf145.read_text(encoding="utf-8") if _spf145.exists() else ""
        for _n145, _x145 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
            _p145 = _sr83.story_main_photo_problems(
                _x145, _mp145, story_page_html=_sp145, cover_src=_cover145, label=_n145, repo=_repo145,
            )
            L.ok("R145", not _p145, f"{_n145}: Steven-picked main-page story photo is on the card; story page keeps the full cover" + (f" {_p145}" if _p145 else ""))

# R148 (Steven Nov 28 2026 10:55 AM ET): Community Notice event/date lines show a
# start time only, unless the notice is on NOTICE_EVENT_END_TIMES_APPROVED.
if C.ISSUE >= _sr83.R148_FROM:
    _ok148 = set(getattr(C, "NOTICE_EVENT_END_TIMES_APPROVED", None) or [])
    for _n148, _x148 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p148 = _sr83.notice_event_end_time_problems(_x148, allowed=_ok148, label=_n148)
        L.ok("R148", not _p148, f"{_n148}: Community Notice event lines show a start time only unless Steven approved an end time" + (f" {_p148}" if _p148 else ""))

# R149 (Steven Nov 28 2026 11:01 AM ET): SEND images must not use a Vercel
# preview-deployment URL (live-site 200 + image Content-Type is the pre-send
# gate in scripts/check_send_live_images.py, which raises SystemExit).
if C.ISSUE >= _sr83.R149_FROM:
    _sd149 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
    if _sd149.exists():
        _p149 = _sr83.r149_preview_image_url_problems(_sd149.read_text(encoding="utf-8"), label="SEND")
        L.ok("R149", not _p149, "SEND: image URLs are not Vercel preview deployments" + (f" {_p149}" if _p149 else ""))

# R150 (Steven Nov 28 2026 11:13 AM ET): calendar-sourced event locations use the
# club calendar (standing display map). An email/verbal name that conflicts but
# refers to the same venue does not replace that wording unless allowlisted.
if C.ISSUE >= _sr83.R150_FROM:
    import glob as _glob150
    _cals150 = sorted(_glob150.glob(str(ROOT / "data" / "cal-*.json")))
    _evs150 = (__import__("json").load(open(_cals150[-1], encoding="utf-8")).get("events") or []) if _cals150 else []
    import conflict_decisions as _cd216
    _evs150 = _cd216.resolve(_evs150, Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)), C.ISSUE, C.SHORT)
    _ok150 = getattr(C, "LOCATION_CALENDAR_OVERRIDE_APPROVED", None) or {}
    _titles150 = getattr(C, "TITLE", None) or {}
    for _n150, _x150 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p150 = _sr83.calendar_location_problems(_x150, _evs150, overrides=_ok150, title_map=_titles150, label=_n150)
        L.ok("R150", not _p150, f"{_n150}: calendar-sourced event locations match the club calendar wording" + (f" {_p150}" if _p150 else ""))

# R151 (Steven Nov 30 2026 ~6:55 AM ET): a Recurring window that crosses a year
# must show the end date's year (January 4, 2027), not a hardcoded start year.
if C.ISSUE >= _sr83.R151_FROM:
    _rw = C.WINDOWS["RECURRING"]
    for _n151, _x151 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p151 = _sr83.window_range_year_problems(_x151, _rw[0], _rw[1], label=_n151)
        L.ok("R151", not _p151, f"{_n151}: Recurring window label uses the end date's year" + (f" {_p151}" if _p151 else ""))

# R152 (Steven Nov 30 2026 ~6:55 AM ET): EVENTS_FROM_MEETINGS_CATEGORY items in
# This Week / Next Week must appear in that events section.
if C.ISSUE >= _sr83.R152_FROM:
    _al152 = getattr(C, "EVENTS_FROM_MEETINGS_CATEGORY", None) or []
    _cals152 = sorted(_glob150.glob(str(ROOT / "data" / "cal-*.json"))) if "_glob150" in dir() else sorted(__import__("glob").glob(str(ROOT / "data" / "cal-*.json")))
    _evs152 = (__import__("json").load(open(_cals152[-1], encoding="utf-8")).get("events") or []) if _cals152 else []
    _tw152, _nw152 = C.WINDOWS["THIS_WEEK"], C.WINDOWS.get("NEXT_WEEK")
    for _n152, _x152 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p152 = _sr83.meetings_allowlist_problems(_x152, _evs152, _al152, this_week=_tw152, next_week=_nw152, label=_n152)
        L.ok("R152", not _p152, f"{_n152}: allowlisted Meetings-category events appear in This Week / Next Week" + (f" {_p152}" if _p152 else ""))

# R153 (Steven Nov 30 2026 ~6:55 AM ET): HIDE_SECTIONS manager means no WMU header.
if C.ISSUE >= _sr83.R153_FROM:
    _hs153 = getattr(C, "HIDE_SECTIONS", None) or {}
    for _n153, _x153 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p153 = _sr83.hidden_manager_section_problems(_x153, _hs153, label=_n153)
        L.ok("R153", not _p153, f"{_n153}: hidden Weekly Manager Update has no header" + (f" {_p153}" if _p153 else ""))

# R154 (Steven Nov 30 2026 ~6:55 AM ET): CHAIR_MAIN_OMIT cards stay off the main page.
if C.ISSUE >= _sr83.R154_FROM:
    _om154 = getattr(C, "CHAIR_MAIN_OMIT", None) or []
    for _n154, _x154 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() and not _previous_send_in_build() else []):
        _p154 = _sr83.chair_main_omit_problems(_x154, _om154, label=_n154)
        L.ok("R154", not _p154, f"{_n154}: omitted chair reports are not on the main page" + (f" {_p154}" if _p154 else ""))

# R155 (Steven Nov 30 2026 7:52 AM ET, chat: "Four notices r ok" / "No volunteer notice"):
# Dec 6 Community Notices are exactly the approved keep-list; expired and volunteer notices stay off.
if C.ISSUE >= _sr83.R155_FROM:
    for _n155, _x155 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p155 = _sr83.dec6_notices_keep_problems(C.ISSUE, _x155, label=_n155)
        L.ok("R155", not _p155, f"{_n155}: Community Notices are the approved keep-list; expired and volunteer notices stay off" + (f" {_p155}" if _p155 else ""))

# R163 (Steven Dec 3 2026 12:42 PM ET, voice): far-future flyer events live on the All Events List pages (text + image), not on the main page.
if C.ISSUE >= _sr83.R163_FROM and getattr(C, "FAR_FUTURE_EVENTS", None):
    _main163 = {"preview": page}
    if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists(): _main163["SEND"] = (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8")
    _rp163 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)) / "pages"
    _list163 = {f"All Events by {_o}": (_rp163 / f"{C.ISSUE}-all-events-by-{_o}.html").read_text(encoding="utf-8") for _o in ("date", "name", "location") if (_rp163 / f"{C.ISSUE}-all-events-by-{_o}.html").exists()}
    _p163 = _sr83.far_future_problems(C.ISSUE, C.FAR_FUTURE_EVENTS, _main163, _list163, C.WINDOWS["MEETINGS"][1])
    if len(_list163) != 3: _p163.append("R163: the three All Events pages were not all found")
    L.ok("R163", not _p163, "far-future flyer events are on the All Events List pages (text + image), not on the main page" + (f" {_p163}" if _p163 else ""))

# R156 (Steven Dec 1 2026 11:05 PM ET, voice): the Dec 6 main page shows Henry Klain's Oct 10 President's Message as a summary;
# its three links resolve to the October 2026 archive entry and the teaser is verbatim from the archived message.
if C.ISSUE >= _sr83.R156_FROM and getattr(C, "PRESIDENT", None):
    for _n156, _x156 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p156 = _sr83.dec6_president_summary_problems(C.ISSUE, _x156, C.PRESIDENT, _repo_arch, label=_n156)
        if C.PRESIDENT.get("reprint"):  # R157: flagged full-text reprint (the guard also runs the R156 link / archive-entry checks)
            L.ok("R157", not _p156, f"{_n156}: President's Message full-text reprint (small italic Reprint note, December 2026 Link credit, date and links); exempt from R18" + (f" {_p156}" if _p156 else ""))
        else:
            L.ok("R156", not _p156, f"{_n156}: President's Message summary links the October 2026 archive entry; teaser verbatim from the archived message" + (f" {_p156}" if _p156 else ""))

# R161 (Steven Dec 2 2026 11:56 PM ET, voice): Gmail label-folder intake is retired; emails are identified by sender (R158).
# The gotwicz phnews-omit folder is a separate open item; the builder does not check it.
_p161 = _sr83.gmail_label_intake_retired_problems(_repo_arch)
L.ok("R161", not _p161, "no active code reads or applies retired PH Newsletter Gmail labels; emails are identified by sender (R158)" + (f" {_p161}" if _p161 else ""))

# R159 (Steven Dec 2 2026 11:49 PM ET, voice): no story -> section fully hidden; a story present must pass R45 row checks.
_story_on = bool(getattr(C, "STORY", None))
for _n159, _x159 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
    _p159 = _sr83.community_stories_problems(_x159, _story_on)
    L.ok("R159", not _p159, (f"{_n159}: Community Stories shown with R45 row checks (More, Listen, date line)" if _story_on else f"{_n159}: Community Stories hidden (no story this week, no placeholder)") + (f" {_p159}" if _p159 else ""))

# R158 (Steven Dec 2 2026 ~11:43–11:44 PM ET, voice): intake scans both inboxes (gotwicz is the public-list primary news
# source; palmhillblast is the Communications Committee / blast address); Community Story contributor emails are flagged for Steven.
_p158 = _sr83.intake_routing_problems(_repo_arch)
L.ok("R158", not _p158, "intake scans gotwicz (public list, primary news) and palmhillblast (committee list); Community Story contributor emails are flagged for Steven, never auto-published" + (f" {_p158}" if _p158 else ""))

# Dec 13 scoping (review build, Dec 10 2026): a notice-specific rule runs only when its notice is on the issue's locked
# Community Notices list (LOCKED["NOTICES_EXPECTED"]), so a later issue that correctly drops that notice (R130/R53) does not fail
# a guard written for the issue that ran it. When the notice IS on the issue, the guard runs exactly as before.
_NOTICES_ON_ISSUE = set((getattr(C, "LOCKED", {}) or {}).get("NOTICES_EXPECTED", []) or [])
def _notice_on_issue(title): return title in _NOTICES_ON_ISSUE
# R166 (Steven, Dec 4 2026, voice): holiday card reprint leads Community Notices.
if C.ISSUE >= _sr83.R166_FROM and _notice_on_issue(_sr83.R166_TITLE):
    _rp166 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _pf166 = _rp166 / "pages" / _sr83.R166_PAGE
    _pg166 = _pf166.read_text(encoding="utf-8") if _pf166.exists() else ""
    for _n166, _x166 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p166 = _sr83.holiday_card_lead_problems(C.ISSUE, _x166, _pg166, label=_n166)
        L.ok("R166", not _p166, f"{_n166}: holiday card notice stays in Community Notices with the Friday, December 18th deadlines (title + More only)" + (f" {_p166}" if _p166 else ""))

# R167 (Steven, Dec 4 2026 9:42 PM ET): letters sit immediately before the Residents Reference Guide.
if C.ISSUE >= _sr83.R167_FROM:
    _letters167 = getattr(C, "LETTERS", None) or []
    if _letters167:
        for _n167, _x167 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
            _p167 = _sr83.letters_placement_problems(C.ISSUE, _x167, _letters167, label=_n167)
            L.ok("R167", not _p167, f"{_n167}: letters sit after the main sections and immediately before the Residents Reference Guide" + (f" {_p167}" if _p167 else ""))

# R168 (Steven, Dec 4 2026 9:42 PM ET): newly built email-sourced detail pages have clean paragraph separation.
if C.ISSUE >= _sr83.R168_FROM:
    _rp168 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _pages168 = []
    # This issue's newly built email-sourced copy pages: WM_COPIES entries whose page is generated this issue,
    # plus any LETTERS pages.
    _new168 = set()
    for _w168 in getattr(C, "WM_COPIES", []) or []:
        _new168.add(_w168[0])
    for _ltr168 in getattr(C, "LETTERS", None) or []:
        if isinstance(_ltr168, dict) and _ltr168.get("page"):
            _new168.add(_ltr168["page"])
    # Count source body blocks (p/h/ul items; images ignored) for each
    _src_n168 = {}
    for _w168 in getattr(C, "WM_COPIES", []) or []:
        _name, _subj, _sent, _blocks = _w168[0], _w168[1], _w168[2], _w168[3]
        _src_n168[_name] = sum(1 for k, _v in _blocks if k in ("p", "h", "ul"))
    for _name168 in sorted(_new168):
        _pf168 = _rp168 / "pages" / _name168
        if not _pf168.exists():
            continue
        _pages168.append((_name168, _pf168.read_text(encoding="utf-8"), _src_n168.get(_name168, 0) or 2))
    _p168 = _sr83.email_page_paragraph_problems(_pages168, label="this issue")
    L.ok("R168", not _p168, "newly built email-sourced detail pages use clean paragraph separation" + (f" {_p168}" if _p168 else ""))


# R169 (Steven, Dec 4 2026 ~10:45 PM ET): chair-report summaries use the shared 15px body size.
if C.ISSUE >= getattr(_sr83, "R169_FROM", "2026-12-06"):
    for _n169, _x169 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p169 = _sr83.chair_report_type_problems(C.ISSUE, _x169, label=_n169)
        L.ok("R169", not _p169, f"{_n169}: chair-report item text uses the shared 15px body size" + (f" {_p169}" if _p169 else ""))

# R171 (Steven, Dec 4 2026 ~10:45 PM ET): Bender reminder removed from the Dec 6 issue; page stays.
if C.ISSUE >= getattr(_sr83, "R171_FROM", "2026-12-06"):
    _rp171 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    for _n171, _x171 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p171 = _sr83.bender_reminder_removed_problems(C.ISSUE, _x171, repo=_rp171, label=_n171)
        L.ok("R171", not _p171, f"{_n171}: Christmas Greeting Reminder is off the issue; its page stays" + (f" {_p171}" if _p171 else ""))

# R172 (Steven, Dec 4 2026 ~10:45 PM ET): President's Message is the first archived paragraph only.
if C.ISSUE >= getattr(_sr83, "R172_FROM", "2026-12-06") and getattr(C, "PRESIDENT", None) and (getattr(C, "PRESIDENT") or {}).get("reprint", {}).get("lead_only"):
    _rp172 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    for _n172, _x172 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p172 = _sr83.dec6_president_lead_problems(C.ISSUE, _x172, C.PRESIDENT, repo=_rp172, label=_n172)
        L.ok("R172", not _p172, f"{_n172}: President's Message shows only the first archived paragraph" + (f" {_p172}" if _p172 else ""))

# R173 (Steven, Dec 4 2026 ~10:45 PM ET): New trash collection schedule wording in the Reference Guide.
if C.ISSUE >= getattr(_sr83, "R173_FROM", "2026-12-06"):
    for _n173, _x173 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p173 = _sr83.reference_trash_problems(_x173, C.ISSUE)
        L.ok("R173", not _p173, f"{_n173}: Reference Guide uses the New trash collection schedule wording" + (f" {_p173}" if _p173 else ""))

# R174 (Steven, Dec 5 2026 12:14 AM ET): every Listen link on the main page opens the article's own page with ?listen=1.
if C.ISSUE >= getattr(_sr83, "R174_FROM", "2026-12-06"):
    for _n174, _x174 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p174 = _sr83.listen_link_problems(C.ISSUE, _x174, label=_n174)
        L.ok("R174", not _p174, f"{_n174}: all {len(_sr83.listen_links(_x174))} Listen links open the article page with ?listen=1" + (f" {_p174}" if _p174 else ""))

# R175 (Steven, Dec 5 2026 12:14 AM ET): Free Golf Lessons on Dec 6 start at 2:30 PM; 3:00 PM is dropped.
if getattr(_sr83, "R175_FROM", "2026-12-06") <= C.ISSUE <= "2026-12-06":
    for _n175, _x175 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p175 = _sr83.golf_lessons_time_problems(C.ISSUE, _x175, label=_n175)
        L.ok("R175", not _p175, f"{_n175}: Free Golf Lessons Sun Dec 6 shows 2:30 PM, not 3:00 PM" + (f" {_p175}" if _p175 else ""))

# R176 (Steven, Dec 5 2026 ~12:43 AM ET): President's Message headline is bold "Palm Hill's Land Purchase Initiative".
if C.ISSUE >= getattr(_sr83, "R176_FROM", "2026-12-06") and getattr(C, "PRESIDENT", None) and (getattr(C, "PRESIDENT") or {}).get("reprint", {}).get("headline"):
    for _n176, _x176 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p176 = _sr83.dec6_president_headline_problems(C.ISSUE, _x176, C.PRESIDENT, label=_n176)
        L.ok("R176", not _p176, f"{_n176}: President's Message has the bold headline {getattr(_sr83, 'R176_HEADLINE', '')!r}" + (f" {_p176}" if _p176 else ""))

# R177 (Steven, Dec 5 2026 ~12:43 AM ET): Fireside Chat is the last Community Notice, not a Letters or standalone section.
if C.ISSUE >= getattr(_sr83, "R177_FROM", "2026-12-06") and _notice_on_issue("Fireside Chat"):
    for _n177, _x177 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p177 = _sr83.fireside_chat_notice_problems(C.ISSUE, _x177, label=_n177)
        L.ok("R177", not _p177, f"{_n177}: Fireside Chat is the last Community Notice (no Letters / standalone section)" + (f" {_p177}" if _p177 else ""))

# R178 (Steven, Dec 5 2026 ~12:43 AM ET): Story of the Month small thumbnail on the main page; all photos on the article page.
if C.ISSUE >= getattr(_sr83, "R178_FROM", "2026-12-06") and getattr(C, "STORY", None) and (getattr(C, "STORY") or {}).get("thumbnail"):
    _rp178 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _thumb178 = (C.STORY or {}).get("thumbnail") or {}
    _pg178 = _thumb178.get("page") or getattr(_sr83, "R178_PAGE", "2026-12-carolyn-hooper-still-serving.html")
    _story178 = (_rp178 / "pages" / _pg178).read_text(encoding="utf-8") if (_rp178 / "pages" / _pg178).exists() else ""
    for _n178, _x178 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p178 = _sr83.story_of_the_month_thumbnail_problems(C.ISSUE, _x178, story_page_html=_story178, thumbnail=_thumb178, label=_n178)
        L.ok("R178", not _p178, f"{_n178}: Story of the Month has a small main-page photo; the article page has both photos" + (f" {_p178}" if _p178 else ""))


# R179 (Steven, Dec 5 2026 ~2:48 AM ET): Chair Reports is the heading + one Archives link; no chair-name line.
if C.ISSUE >= getattr(_sr83, "R179_FROM", "2026-12-06"):
    _rp179 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    for _n179, _x179 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p179 = _sr83.chair_archive_only_problems(C.ISSUE, _x179, _rp179, label=_n179)
        L.ok("R179", not _p179, f"{_n179}: " + ("Committee Chair Reports shows the fresh chair report card(s) with one Archives link (R179 narrowed Dec 19 2026; R77)" if C.ISSUE > getattr(_sr83, "R179_FROM", "2026-12-06") and ("Read Full Report" in _sr83._chair_section(_x179)) else "Committee Chair Reports is the heading + Archives link only, with no chair-name line") + (f" {_p179}" if _p179 else ""))

# R180 (Steven, Dec 5 2026 ~1:28 AM ET): From the Board President sits directly under Committee Chair Reports.
if C.ISSUE >= getattr(_sr83, "R180_FROM", "2026-12-06") and "From the Board President" in page and not _sr83.president_leads(C.ISSUE):
    for _n180, _x180 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p180 = _sr83.president_after_chair_problems(C.ISSUE, _x180, label=_n180)
        L.ok("R180", not _p180, f"{_n180}: From the Board President is directly under Committee Chair Reports" + (f" {_p180}" if _p180 else ""))

# R195 (Steven, Dec 18 2026 7:16 PM ET): Dec 20 leads with From the Board President, directly below the masthead.
if _sr83.president_leads(C.ISSUE) and "From the Board President" in page:
    for _n195, _x195 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p195 = _sr83.president_leads_problems(C.ISSUE, _x195, label=_n195)
        L.ok("R195", not _p195, f"{_n195}: From the Board President is first, directly below the masthead" + (f" {_p195}" if _p195 else ""))

# R181 (Steven, Dec 5 2026 ~1:29 AM ET): trash box title links to the trash/recycling page.
if C.ISSUE >= getattr(_sr83, "R181_FROM", "2026-12-06"):
    for _n181, _x181 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p181 = _sr83.trash_title_link_problems(C.ISSUE, _x181, label=_n181)
        L.ok("R181", not _p181, f"{_n181}: trash box title links to the trash/recycling page" + (f" {_p181}" if _p181 else ""))

# R182 (Steven, Dec 5 2026 ~1:29 AM ET): Palm Hill Trash/Recycling is not listed in Helpful Webpages.
if C.ISSUE >= getattr(_sr83, "R182_FROM", "2026-12-06"):
    for _n182, _x182 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p182 = _sr83.helpful_trash_removed_problems(C.ISSUE, _x182, label=_n182)
        L.ok("R182", not _p182, f"{_n182}: Helpful Webpages does not list Palm Hill Trash/Recycling" + (f" {_p182}" if _p182 else ""))

# R183 / R184 (Steven, Dec 5 2026 ~1:30 AM ET): no "clear bags required"; exact collection-hours sentence; debris/brush kept.
if C.ISSUE >= getattr(_sr83, "R183_FROM", "2026-12-06"):
    for _n183, _x183 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p183 = _sr83.reference_trash_problems(_x183, C.ISSUE)
        _clear = [p for p in _p183 if "clear bags" in p.lower() or p.startswith("R183")]
        _hours = [p for p in _p183 if p.startswith("R184") or "Debris/brush" in p or "bags-out" in p.lower()]
        L.ok("R183", not _clear and "clear bags required" not in _x183.lower(), f"{_n183}: trash box has no 'clear bags required'" + (f" {_clear}" if _clear else ""))
        L.ok("R184", not _hours and "Collection hours are from 8 AM to 4 PM." in _x183 and "581-8729" in _x183 and "Bags out by 8" not in _x183,
             f"{_n183}: collection hours sentence once, debris/brush number kept" + (f" {_hours}" if _hours else ""))

# R185 (Steven, Dec 5 2026, voice, option two): MyNetWire proofs go to palmhillblast only;
# Clark forwards from palmhillblast Gmail to the proofers only when Steven explicitly says to.
_p185 = _sr83.proof_send_target_problems(_repo_arch)
L.ok("R185", not _p185, "proofs are sent through MyNetWire to palmhillblast only; Gmail forward to proofers only with Steven's explicit OK" + (f" {_p185}" if _p185 else ""))


# R189 (Steven, Dec 10 2026): proof timing is a recorded rule (Friday evening proof, Saturday content deadline, short update email for late items).
_p189 = _sr83.proof_timing_rule_problems(_repo_arch)
L.ok("R189", not _p189, "proof timing rule recorded: Susan's proof Friday evening after the main build; Saturday stays the content deadline; late items get a short update email drafted for Steven's OK" + (f" {_p189}" if _p189 else ""))

# R193 (Steven and Mabel, Dec 17–18 2026): themed issues keep the gold-bar tagline and add a red greeting row under the volume row.
_p193 = _sr83.masthead_theme_repo_problems(_repo_arch)
_p193 += _sr83.masthead_theme_problems(page, C.ISSUE)
if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists():
    _p193 += _sr83.masthead_theme_problems((ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"), C.ISSUE)
L.ok("R193", not _p193, "celebration themes set mirrored side images and a red greeting row under the volume row; the gold bar keeps the standard tagline; Dec 13 and earlier have no greeting row" + (f" {_p193}" if _p193 else ""))

# R196 (Steven, Dec 18 2026): from Dec 20 2026 the 'Comments, Suggestions: palmhillblast@gmail.com' line is left-justified on the Calendar check row.
if C.ISSUE >= _sr83.R196_FROM:
    _p196 = _sr83.footer_feedback_repo_problems(_repo_arch)
    _p196 += _sr83.footer_feedback_problems(C.ISSUE, page, "preview")
    if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists():
        _p196 += _sr83.footer_feedback_problems(C.ISSUE, (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"), "SEND")
    L.ok("R196", not _p196, "'Comments, Suggestions: palmhillblast@gmail.com' (mailto link) left-justified on the same 11px #888888 row as the right-justified Calendar check line" + (f" {_p196}" if _p196 else ""))

# R197 (Steven, Dec 18 2026): review copies are merged first (index.html stays on the published issue); never send to anyone but Steven without his explicit order.
_p197 = _sr83.review_merge_rule_problems(_repo_arch)
L.ok("R197", not _p197, "merge-for-review rule recorded: merge new assets, detail pages, banners and preview pages before a review copy and verify 200 OK; Steve L only unless Steven gives a strict explicit order" + (f" {_p197}" if _p197 else ""))

# R190/R191 (Steven, Dec 11 2026): Dec 13 keep-list row and the named per-issue teaser line-cap exemption (one issue + one title, <= 4 lines).
if C.ISSUE >= "2026-12-13":
    _p191 = _sr83.r191_problems(_repo_arch)
    L.ok("R191", not _p191, "teaser line-cap exemptions are named (issue + title), capped at 4 lines, Steven-approved; R190/R191 rows present" + (f" {_p191}" if _p191 else ""))

# R186 (Steven, Dec 5 2026, voice): HOPH Board candidate deadline leads Community Notices.
if C.ISSUE >= _sr83.R186_FROM and _notice_on_issue(_sr83.R186_TITLE):
    _rp186 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _pf186 = _rp186 / "pages" / _sr83.R186_PAGE
    _pg186 = _pf186.read_text(encoding="utf-8") if _pf186.is_file() else ""
    for _n186, _x186 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p186 = _sr83.hoph_notice_lead_problems(C.ISSUE, _x186, _pg186, label=_n186)
        L.ok("R186", not _p186, f"{_n186}: HOPH Board candidate deadline leads Community Notices with Tony's Friday, December 11, 4:00 PM deadline" + (f" {_p186}" if _p186 else ""))

# R187 (Steven, Dec 5 2026, voice): Mahjong cancelled for December, Pat Bufford's wording.
if C.ISSUE >= _sr83.R187_FROM and _notice_on_issue(_sr83.R187_TITLE):
    _rp187 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _pf187 = _rp187 / "pages" / _sr83.R187_PAGE
    _pg187 = _pf187.read_text(encoding="utf-8") if _pf187.is_file() else ""
    for _n187, _x187 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p187 = _sr83.mahjong_notice_problems(C.ISSUE, _x187, _pg187, label=_n187)
        L.ok("R187", not _p187, f"{_n187}: Mahjong cancelled for December is a Community Notice in Pat Bufford's wording" + (f" {_p187}" if _p187 else ""))

# R188 (Steven, Dec 5 2026, voice): Holiday Cruisers luggage drop-off and shuttle volunteers, Tony's wording.
if C.ISSUE >= _sr83.R188_FROM and _notice_on_issue(_sr83.R188_TITLE):
    _rp188 = Path(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _pf188 = _rp188 / "pages" / _sr83.R188_PAGE
    _pg188 = _pf188.read_text(encoding="utf-8") if _pf188.is_file() else ""
    for _n188, _x188 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p188 = _sr83.cruisers_notice_problems(C.ISSUE, _x188, _pg188, label=_n188)
        L.ok("R188", not _p188, f"{_n188}: Holiday Cruisers notice is second, source wording, phone tel: on the copy page only" + (f" {_p188}" if _p188 else ""))

# R199 (Steven, Dec 19 2026 8:32 PM ET): the Dec 20 main-page "2027 Candidate Information Sheets" entry names all six candidates.
if C.ISSUE == getattr(_sr83, "R199_ISSUE", "2026-12-20"):
    _repo199 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    for _n199, _x199 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p199 = _sr83.r199_problems(_repo199, _x199, C.ISSUE)
        L.ok("R199", not _p199, f"{_n199}: 2027 Candidate Information Sheets entry names all six candidates (notice spelling) with More →" + (f" {_p199}" if _p199 else ""))

# R204/R205/R206 (Steven, Dec 24 2026 12:22 PM ET, voice: "I like it. Make it so."): special series sections -- skeleton
# (R204), SERIES flag + series archive page/hub tile (R205), completion fold-in into Community Notices (R206).
if C.ISSUE >= getattr(_sr83, "SERIES_FROM", "2026-12-27"):
    _repoS = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    for _nS, _xS in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _pS = _sr83.series_problems(C.ISSUE, _xS, _SER, _repoS, label=_nS)
        L.ok("R204", not [x for x in _pS if x.startswith("R204")], f"{_nS}: special series sections follow the skeleton (own section above Community Notices, intro, content, series Archives link)" + (f" {_pS}" if _pS else ""))
        L.ok("R205", not [x for x in _pS if x.startswith("R205")], f"{_nS}: SERIES flag registered the part; series archive page and hub tile exist" + (f" {_pS}" if _pS else ""))
        L.ok("R206", not [x for x in _pS if x.startswith("R206")], f"{_nS}: completed series fold into Community Notices on the next issue only" + (f" {_pS}" if _pS else ""))

# R207/R208 (Steven, Dec 24 2026 2:33-2:36 PM ET, voice): Community Notices heading always visible ("No notices this week." +
# Notice Archives link when empty); special series sections have no permanent placeholder.
if C.ISSUE >= getattr(_sr83, "R207_FROM", "2026-12-27"):
    _repo7 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    for _n7, _x7 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p207 = _sr83.notices_always_visible_problems(C.ISSUE, _x7, lc.NOTICES_EXPECTED, label=_n7)
        L.ok("R207", not _p207, f"{_n7}: Community Notices heading always shown; empty = 'No notices this week.' + Notice Archives link" + (f" {_p207}" if _p207 else ""))
        _p208 = _sr83.series_no_placeholder_problems(C.ISSUE, _x7, _SER, _repo7, label=_n7)
        L.ok("R208", not _p208, f"{_n7}: no series heading or placeholder when no series part runs" + (f" {_p208}" if _p208 else ""))

# R209 (Steven, Dec 24 2026 2:53 PM ET, voice: "let's make that a rule."): Series archive lifecycle -- no Community Notices
# archive entry for a series during its run; exactly one entry linking to the series archive page after the run ends.
if C.ISSUE >= getattr(_sr83, "SERIES_FROM", "2026-12-27"):
    _p209 = _sr83.series_archive_lifecycle_problems(Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO)), C.ISSUE)
    L.ok("R209", not _p209, "series archive lifecycle: parts only in the series archive during the run; one Community Notices archive entry linking the series page after it ends" + (f" {_p209}" if _p209 else ""))

# R210-R213 (Steven, Dec 26 2026, review batch: "All 5 pls"): series banner icon slot (R210), standardized bottom-row section
# archive links (R211), All Archives hub Community Notice tile + standard tile labels (R212), detail-page/archive return links (R213).
if C.ISSUE >= getattr(_sr83, "SECTION_ARCHIVE_ROW_FROM", "2026-12-27"):
    _repo21 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    for _n21, _x21 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p210 = _sr83.series_icon_problems(_x21, _repo21, f" ({_n21})")
        L.ok("R210", not _p210, f"{_n21}: special-series banner has its 36px icon slot (ballot box icon for How Palm Hill Elects Its Board)" + (f" {_p210}" if _p210 else ""))
        _p211 = _sr83.section_archive_row_problems(C.ISSUE, _x21, f" ({_n21})")
        L.ok("R211", not _p211, f"{_n21}: every content section archive link is on the shared bottom row (<Name> Archives →; Community Notice Archives →)" + (f" {_p211}" if _p211 else ""))
    _p212 = _sr83.hub_tile_problems(_repo21)
    L.ok("R212", not _p212, "All Archives hub lists the Community Notice Archives tile with standardized tile labels (Did You Know → kept)" + (f" {_p212}" if _p212 else ""))
    _p213 = _sr83.detail_return_link_problems(_repo21)
    L.ok("R213", not _p213, "detail pages carry <Section> Archives → and All Archives →; how-to-videos.html carries All Archives → (R10-locked pages exempt)" + (f" {_p213}" if _p213 else ""))

# R214 (Steven, Dec 26 2026): recurring-activity pages regenerate from the latest calendar snapshot and exclude CANCELLED events.
if C.ISSUE >= getattr(_sr83, "R214_FROM", "2026-12-27"):
    _repo214 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _cals214 = sorted((ROOT / "data").glob("cal-2*.json"))
    _cal214 = json.load(open(_cals214[-1], encoding="utf-8"))["events"] if _cals214 else json.load(open(audit["calendar_file"], encoding="utf-8"))["events"]
    _p214 = _sr83.cancelled_recurring_problems(C.ISSUE, _cal214, _repo214 / "pages", C.WINDOWS["RECURRING"])
    L.ok("R214", not _p214, "recurring-activity pages (by date, name, location) exclude all CANCELLED events from the latest calendar snapshot" + (f" {_p214}" if _p214 else ""))

# R215 (Steven, Jan 1 2027): New Palm Hill Meeting Videos section directly after Committee Chair Reports; 36px video icon; up to 7 videos from
# archive/committee-videos.json dated within 35 days of the issue, newest first; each line links its video; bottom-row
# "Committee Meeting Video Archives →"; empty weeks say "No new meeting videos this week."; preview/SEND/web copies agree; links 200.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts")); import new_videos as _nv215
if C.ISSUE >= _nv215.FROM:
    _repo215 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _pages215 = _nv215.issue_pages(C.ISSUE, page, _repo215, ROOT, build_phase=_bp70)
    _pages215["preview"] = page
    _p215 = _nv215.consistency_problems(C.ISSUE, _pages215, _repo215, links=True)
    L.ok("R215", not _p215, f"New Palm Hill Meeting Videos directly after Committee Chair Reports with its video icon; entries match archive/committee-videos.json (max 7, 35 days, newest first); archive row; copies agree ({', '.join(_pages215)}); links 200" + (f" {_p215}" if _p215 else ""))

# R198 (Steven, Dec 19 2026): Stay Safe Online section (after Community Stories, just above the Residents Reference Guide; hidden
# when no tip) and the permanent Stay Safe Online link in Helpful Webpages.
if C.ISSUE >= getattr(_sr83, "R198_FROM", "2026-12-20"):
    for _n198, _x198 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
        _p198 = _sr83.stay_safe_problems(C.ISSUE, _x198, getattr(C, "STAY_SAFE", None), label=_n198)
        L.ok("R198", not _p198, f"{_n198}: Stay Safe Online section placement/wording and permanent reference link" + (f" {_p198}" if _p198 else ""))

# R216 (Steven, Jan 1, 2027): conflicting-source decisions and the internal per-issue decision record.
if C.ISSUE >= "2027-01-03":
    import conflict_decisions as _cd216
    _repo216 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _p216 = _cd216.problems(_repo216, C.ISSUE, C.SHORT)
    if not _p216:
        _dec216 = _cd216.applicable(_cd216.load(_repo216)[0], C.ISSUE)
        for _label216, _page216 in [("preview", page)] + ([("SEND", (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").read_text(encoding="utf-8"))] if (ROOT / f"PHNEWS-{C.ISSUE}-SEND.html").exists() else []):
            _p216 += [f"{_label216}: {x}" for x in _cd216.rendered_problems(_page216, _dec216, C.WINDOWS, _sr83.CALENDAR_VENUE_DISPLAY, _repo216, C.ISSUE)]
    L.ok("R216", not _p216, "conflicting-source decisions are complete, well-formed, and applied" + (f" {_p216}" if _p216 else ""))
    sys.path.insert(0, str(_repo216 / "scripts")); import decision_record as _dr216
    try:
        _pr216 = _dr216.guard(_repo216, ROOT, C, page)
    except (Exception, SystemExit) as _ex216:
        _pr216 = [f"decision record check failed: {_ex216}"]
    L.ok("R216", not _pr216, "internal decision record exists for this issue and is not deployed" + (f" {_pr216}" if _pr216 else ""))

# R217 (Steven, Jan 1, 2027): compact events in the preview, live preview and SEND; earlier issues exempt.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts")); import compact_events as _ce217
if C.ISSUE >= _ce217.FROM:
    _repo217 = Path(_os.environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO))
    _copies217 = [("preview", page)]
    _send217 = ROOT / f"PHNEWS-{C.ISSUE}-SEND.html"
    if _send217.exists() and not _bp70:
        _copies217.append(("SEND", _send217.read_text(encoding="utf-8")))
    _live217 = _repo217 / f"pages/previews/{C.ISSUE}/PHNEWS-{C.ISSUE}-preview.html"
    if _live217.exists() and not _bp70:
        _copies217.append(("live preview", _live217.read_text(encoding="utf-8")))
    for _n217, _x217 in _copies217:
        _p217 = _ce217.problems(C.ISSUE, _x217, _n217, C)
        L.ok("R217", not _p217, f"{_n217}: compact two-line events, each with its Calendar link on the day/time line; no standalone event Source lines; combined date ranges and links" + (f" {_p217}" if _p217 else ""))

res = L.results + L2.results
from explain import explain as _why  # R75: plain-English why/fix line under each FAIL (counts unchanged)
for r in res:
    print(r)
    if r[1] == "FAIL": print(_why(r[0]))
fails = [r for r in res if r[1] == "FAIL"]
print(f"run_checks {C.ISSUE}: {len(res) - len(fails)} PASS, {len(fails)} FAIL")
sys.exit(1 if fails else 0)
