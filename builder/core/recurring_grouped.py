"""Batch item 10 (Steven, Oct 16): grouped Recurring pages. Input: untouched Oct 11 pages in ../source/recurring-oct11-orig/.
Output: REPO/pages/2026-10-11-recurring-activities-by-{date,name,location}.html (same URLs).
Option B sticky 'Sort by' pills; Source + note tightened into the header strip; sort-name band above the data;
bold group headings with (n) counts; item lines regular weight."""
import re, sys
from pathlib import Path
REPO = Path(sys.argv[1]); ISSUE = sys.argv[2] if len(sys.argv) > 2 else "2026-10-11"  # STYLE-RULES R20: one set per issue
import os as _os; _os.environ["PHNEWS_ISSUE"] = ISSUE; sys.path.insert(0, str(Path(__file__).resolve().parent)); import issue_ctx as _ix; C = _ix.load(ISSUE)  # R71
_WK = Path(_os.environ.get("PHNEWS_WORK") or str(C.DEFAULT_WORK))
# recurring.py writes source/recurring-activities-<short>-orig; older work trees used source/recurring-<short>-orig
SRC = _WK / f"source/recurring-activities-{C.SHORT}-orig"
if not (SRC / f"{ISSUE}-recurring-activities-by-date.html").exists(): SRC = _WK / f"source/recurring-{C.SHORT}-orig"
F = ISSUE + "-recurring-activities-by-%s.html"
LAB = {"date": "By Date", "name": "By Name", "location": "By Location"}
CSS = """.sx-sticky{position:sticky;top:0;z-index:5;background:#e8f2e0;border-bottom:1px solid #c9dcbc;margin:12px -14px 0;padding:9px 14px;display:flex;align-items:center;gap:6px;flex-wrap:nowrap;font-family:Arial,sans-serif}
.sx-sticky b{font-size:14px;color:#2d5016;white-space:nowrap}
.sx-sticky a{padding:6px 10px;white-space:nowrap;border-radius:999px;border:2px solid #2d5016;color:#2d5016;background:#fff;font-size:14px;font-weight:bold;text-decoration:none}
.sx-sticky a[aria-current]{background:#2d5016;color:#fff}
.sx-note{margin:0 -14px 10px;padding:4px 14px 7px;background:#e8f2e0;border-bottom:2px solid #2d5016;font:13px/1.4 Arial,sans-serif;color:#555}
.sx-note a{color:#3a6b1a}
.sx-band{margin:0 0 4px;padding:7px 10px;background:#2d5016;color:#fff;font:bold 17px/1.3 Arial,sans-serif;text-align:center;letter-spacing:.3px;border-radius:4px}
.gx-h{margin:12px 0 0;padding:6px 8px;background:#e8f2e0;border-left:4px solid #2d5016;font:bold 16px/1.3 Arial,sans-serif;color:#2d5016}
.gx-h .n{font-weight:normal;font-size:13px;color:#555;margin-left:6px}
.ph-activities .ph-row .ph-row-title{font-weight:normal}"""
def far_future_block(items):
    """R163: Save the Date block(s) for far-future flyer events: heading, flyer text in source wording, the flyer image, linked Source."""
    from html import escape as e
    out = []
    for i, it in enumerate(items):
        src = (f'<div class="ph-row-src" style="font-size:13px;color:#666666;margin-top:6px;">Source: <a href="https://palmhillnews.vercel.app/pages/{e(it["source_page"])}" style="color:#3a6b1a;">{e(it["source_label"])}</a></div>')
        out.append(f'<div class="ph-row{" ph-alt" if i % 2 else ""}"><div class="ph-row-line"><div class="ph-row-title">{e(it["title"])}</div></div>'
                   f'<div class="ph-row-meta">{e(it["date_line"])}</div>'
                   + "".join(f'<div class="ph-detail">{e(x)}</div>' for x in it["lines"] + it["paragraphs"])
                   + f'<div class="ph-detail"><img src="{e(it["image"])}" alt="{e(it["image_alt"])}" style="max-width:100%;height:auto;display:block"></div>' + src + '</div>')
    return (f'<section class="ph-far-future" aria-label="Save the Date"><h2 class="gx-h">{e(items[0]["kicker"])}<span class="n">({len(items)})</span></h2>\n' + "\n".join(out) + '</section>\n') if items else ""
def group_set(F, SRC, NOTE=None, EXTRA=""):
    """Option B grouping for one By Date/Name/Location set (R20 Recurring; R79 All Events, same shell + sorts)."""
    for k in LAB:
        s = (SRC / (F % k)).read_text(encoding="utf-8")
        rows = re.findall(r'ph-row-title">(.*?)</div><div class="ph-row-loc">(.*?)</div></div><div class="ph-row-meta">(.*?)</div>((?:<div class="ph-row-src"[^>]*>.*?</div>)?)</div>', s)
        groups = {}
        for t, l, m, sr in rows:
            d, tm = m.split(" • ")
            groups.setdefault({"date": d, "location": l, "name": t}[k], []).append((t, l, d, tm, sr))
        out = []
        for g, items in groups.items():
            out.append(f'<h2 class="gx-h">{g}<span class="n">({len(items)})</span></h2>')
            for i, (t, l, d, tm, sr) in enumerate(items):
                dd = d.replace(", 2026", "")
                L, R = {"date": (f"{tm} · {t}", l), "location": (t, f"{dd} • {tm}"), "name": (f"{dd} • {tm}", l)}[k]
                out.append(f'<div class="ph-row{" ph-alt" if i % 2 else ""}"><div class="ph-row-line"><div class="ph-row-title">{L}</div><div class="ph-row-loc">{R}</div></div>{sr}</div>')  # R80: row Source line (All Events only)
        nav = ('<nav class="sx-sticky" aria-label="Sort by"><b>Sort by:</b>'
               + "".join(f'<a href="{F % x}"{" aria-current=\"page\"" if x == k else ""}>{LAB[x][3:]}</a>' for x in LAB) + "</nav>\n"
               + (f'<p class="sx-note ph-all-events-note">{NOTE}</p>\n' if NOTE else '') + '<p class="sx-note">Source: <a href="https://www.palmhillcountryclub.net/calendar-1/">Calendar</a> · Times and rooms are subject to change. The club calendar may require sign-in.</p>\n'
               f'<p class="sx-band" role="heading" aria-level="2">{LAB[k]}</p>\n')
        a = s.index('<nav class="ph-links"'); b = s.index('<div class="ph-activities"')
        s = s[:a] + nav + s[b:]
        s = re.sub(r'(<div class="ph-activities"[^>]*>).*?(</div>\s*</main>)', lambda m: m.group(1) + "\n" + "\n".join(out) + "\n" + m.group(2), s, flags=re.S)
        if EXTRA: s = s.replace("</main>", EXTRA + "</main>", 1)  # R163 Save the Date block after the event rows (All Events only)
        s = s.replace("</head>", f"<style>{CSS}</style>\n</head>", 1)
        sys.path.insert(0, __import__("os").path.join(__import__("os").environ.get("PHNEWS_REPO") or str(C.DEFAULT_REPO), "scripts")); import style_rules as _sr
        s = _sr.enforce_title_months(s)
        s = re.sub(r'(ph-section-issuedate">)([A-Z][a-z]{2}) ', lambda m: m.group(1) + {k3[:3]: k3 for k3 in ("January","February","March","April","May","June","July","August","September","October","November","December")}[m.group(2)] + " ", s)
        sys.path.insert(0, str(REPO / "scripts")); import readability as _rd  # STYLE-RULES RD1-RD13 (recurring tables: 15px/1.5)
        (REPO / "pages" / (F % k)).write_text(_rd.apply(s, F % k)[0], encoding="utf-8")
        print(k, len(rows), "rows", len(groups), "groups")

group_set(F, SRC)
if getattr(C, "ALL_EVENTS_PAGE", False):  # R79 (Steven Oct 26 2026 11:28 AM): same sorts/shell; Steven's note on all three pages
    from html import escape as _e
    group_set(ISSUE + "-all-events-by-%s.html", SRC.parent / f"all-events-{C.SHORT}-orig", _e(C.ALL_EVENTS_NOTE), far_future_block(list(getattr(C, "FAR_FUTURE_EVENTS", None) or [])))
