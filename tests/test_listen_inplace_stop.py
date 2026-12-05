#!/usr/bin/env python3
"""R116 / R117 (Steven, Nov 6 2026), no browser.

R116: Stop on a dedicated listen-*.html chair link (no ?listen=1, no ph-listen class) stays on the
newsletter. The first tap still reads in place. Speech missing, file://, or a failed load still
opens the listen page. The harness runs scripts/listen_inplace.html.

R117: both Events sections' "See the All Events List" row on the November 8 live preview and the
SEND copy carries the newsletter light green #EAF4E4. SEND stays script-free.
"""
import os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import page_listen as pl
import style_rules as sr

WHITE = '-webkit-text-fill-color:#FFFFFF;">'
LINK = "See the All Events List"
ISSUE = ROOT / "pages/previews/2026-11-08"
CHAIR = (
    "https://palmhillnews.vercel.app/pages/2026-10-25-listen-planning-environmental-committee-report.html",
    "https://palmhillnews.vercel.app/pages/2026-10-18-listen-golf-advisory-committee-report.html",
)

def section(page, title):
    hs = [(m.start(), m.group(1)) for m in re.finditer(re.escape(WHITE) + r"([^<]+)</span>", page)]
    for i, (pos, t) in enumerate(hs):
        if t == title:
            end = hs[i + 1][0] if i + 1 < len(hs) else len(page)
            return page[pos:end]
    return ""

def test_highlight():
    bare = '<td align="center" class="ph-ae-top" style="padding:6px 8px 8px 8px;text-align:center;"><a href="x">' + LINK + "</a></td>"
    assert sr.ae_top_highlight_missing(bare)  # the row Steven saw, before the highlight
    good = bare.replace('class="ph-ae-top" style="', 'bgcolor="#EAF4E4" class="ph-ae-top" style="background:#EAF4E4;')
    assert sr.ae_top_highlight_missing(good) == ""
    assert sr.ae_top_highlight_missing(good.replace(LINK, "See the All Events List →"))
    for name in ("PHNEWS-2026-11-08-preview.html", "PHNEWS-2026-11-08-SEND.html"):
        html = (ISSUE / name).read_text(encoding="utf-8")
        for title in ("Events - This Week", "Events - Next Week"):
            miss = sr.ae_top_highlight_missing(section(html, title), LINK)
            assert miss == "", f"{name} {title}: {miss}"
        assert html.count('class="ph-ae-top"') == 2
        assert html.count(">See the All Events List</a>") == 2
        assert "See the All Events List →" not in html
        assert "https://www.palmhillcountryclub.net/calendar-1/" in html
    send = (ISSUE / "PHNEWS-2026-11-08-SEND.html").read_text(encoding="utf-8")
    preview = (ISSUE / "PHNEWS-2026-11-08-preview.html").read_text(encoding="utf-8")
    assert "<script" not in send.lower()
    assert preview.count("<!-- ph-inplace-listen:start -->") == 1
    assert "<script" not in pl.strip_inplace(preview).lower()
    oct25 = (ROOT / "pages/previews/2026-10-25/PHNEWS-2026-10-25-preview.html").read_text(encoding="utf-8")
    assert "ph-ae-top" not in oct25 and "See the All Events List" not in oct25

def test_stop():
    """R116 retired by R174 (Dec 5 2026): the website in-place reader (hidden iframe + speak) is gone, so there is no in-place Stop.
    The shared block is navigation-only; the guard lives in style_rules.listen_nav_source_problems (tests/test_r174_r175.py)."""
    src = (ROOT / "scripts" / "listen_inplace.html").read_text(encoding="utf-8")
    assert sr.listen_nav_source_problems(src) == []
    assert "iframe" not in src.lower() and "speechSynthesis" not in src

if __name__ == "__main__":
    test_stop()
    test_highlight()
    print("R116/R117 tests OK")
