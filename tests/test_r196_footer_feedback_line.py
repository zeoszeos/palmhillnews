"""R196: from Dec 20 2026, 'Comments, Suggestions: palmhillblast@gmail.com' is left-justified on the same
11px #888888 row as the right-justified Calendar check line."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

PREVIEW = ROOT / "pages/previews/2026-12-20/PHNEWS-2026-12-20-preview.html"
OLD_P = '<p class="ph-cal-check" style="font-size:11px;color:#888888;text-align:right;margin:12px 0 0 0;">Calendar check - December 18, 7:28 PM</p>'
ROW = (
    '<table class="ph-footer-meta" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:12px 0 0 0;">'
    '<tr><td align="left" style="font-size:11px;color:#888888;text-align:left;">Comments, Suggestions: '
    '<a href="mailto:palmhillblast@gmail.com?subject=Comments%20-%20Suggestions" style="color:#888888;text-decoration:underline;">palmhillblast@gmail.com</a></td>'
    '<td align="right" style="text-align:right;white-space:nowrap;">'
    '<p class="ph-cal-check" style="font-size:11px;color:#888888;text-align:right;margin:0;">Calendar check - December 18, 7:28 PM</p>'
    "</td></tr></table>"
)


def test_row_html_is_exact():
    assert sr.footer_feedback_row(OLD_P) == ROW


def test_apply_from_dec20_and_idempotent():
    html = "<div>" + OLD_P + "</div>"
    out = sr.apply_footer_feedback(html, "2026-12-20")
    assert out == "<div>" + ROW + "</div>"
    assert sr.apply_footer_feedback(out, "2026-12-20") == out
    assert sr.apply_footer_feedback(html, "2026-12-27") == out
    assert sr.footer_feedback_problems("2026-12-20", out) == []


def test_earlier_issues_unchanged_and_not_checked():
    for issue in ("2026-12-13", "2026-12-06"):
        for name in ("SEND", "preview"):
            p = ROOT / f"pages/previews/{issue}/PHNEWS-{issue}-{name}.html"
            html = p.read_text(encoding="utf-8")
            assert sr.apply_footer_feedback(html, issue) == html
            assert sr.footer_feedback_problems(issue, html) == []
            assert "ph-footer-meta" not in html
            assert "Comments, Suggestions" not in html


# The Calendar check stamp changes with every calendar re-pull, so the preview is checked against the
# footer layout with a "Calendar check - <Month> <Day>, <Time>" pattern, not a hardcoded stamp.
STAMP = r"Calendar check - (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{1,2}:\d{2} [AP]M"
ROW_RX = re.compile(re.escape(ROW).replace(re.escape("Calendar check - December 18, 7:28 PM"), "(" + STAMP + ")"))


def _preview_row(html):
    m = ROW_RX.search(html)
    assert m, "R196 footer row layout not found in the Dec 20 preview"
    return m


def test_dec20_preview_has_same_line_footer():
    html = PREVIEW.read_text(encoding="utf-8")
    assert sr.footer_feedback_problems("2026-12-20", html, PREVIEW.name) == []
    _preview_row(html)
    assert len(ROW_RX.findall(html)) == 1
    assert html.count('<table class="ph-footer-meta"') == 1
    assert sr.footer_feedback_repo_problems(ROOT) == []


def test_guard_catches_missing_or_wrong_footer():
    old = "<div>" + OLD_P + "</div>"
    assert sr.footer_feedback_problems("2026-12-20", old)
    no_link = ROW.replace('href="mailto:palmhillblast@gmail.com?subject=Comments%20-%20Suggestions"', 'href="#"')
    assert sr.footer_feedback_problems("2026-12-20", no_link)
    no_subject = ROW.replace("?subject=Comments%20-%20Suggestions", "")
    assert sr.footer_feedback_problems("2026-12-20", no_subject)
    wrong_subject = ROW.replace("Comments%20-%20Suggestions", "Comments")
    assert sr.footer_feedback_problems("2026-12-20", wrong_subject)
    centered = ROW.replace('<td align="left" style="font-size:11px;color:#888888;text-align:left;">',
                           '<td align="center" style="font-size:11px;color:#888888;text-align:center;">')
    assert sr.footer_feedback_problems("2026-12-20", centered)
    twice = ROW + ROW
    assert sr.footer_feedback_problems("2026-12-20", twice)


def test_calendar_check_regexes_still_match():
    html = PREVIEW.read_text(encoding="utf-8")
    stamp_src = (ROOT / "scripts/check_preview_send_stamp.py").read_text(encoding="utf-8")
    vr_src = (ROOT / "scripts/visual_regression.py").read_text(encoding="utf-8")
    stamp_rx = re.search(r'CAL = re\.compile\(r\'([^\']+)\'\)', stamp_src).group(1)
    stamp = re.findall(stamp_rx, html)
    assert len(stamp) == 1 and re.fullmatch(STAMP, stamp[0]), stamp
    vr_rxs = re.findall(r"re\.findall\(r'(<p class=\"ph-cal-check\"[^']*)'", vr_src)
    assert len(vr_rxs) == 2
    fl = re.findall(vr_rxs[0], html)
    assert fl == stamp
    assert _preview_row(html).group(1) == stamp[0]
    cs = re.findall(vr_rxs[1], html)
    assert len(cs) == 1 and "text-align:right" in cs[0]


def test_rules_row_and_builder_wiring():
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^\| R196 \|", rules, re.M)) == 1
    core = (ROOT / "builder/core/build_core.py").read_text(encoding="utf-8")
    assert "apply_footer_feedback(s, ISSUE)" in core
    pub = (ROOT / "scripts/publish_issue.py").read_text(encoding="utf-8")
    assert "apply_footer_feedback(s, I)" in pub
    checks = (ROOT / "builder/core/run_checks.py").read_text(encoding="utf-8")
    assert 'L.ok("R196"' in checks


def test_mailto_prefills_subject():
    assert sr.R196_MAILTO == "mailto:palmhillblast@gmail.com?subject=Comments%20-%20Suggestions"
    assert sr.R196_SUBJECT == "Comments - Suggestions"
    html = PREVIEW.read_text(encoding="utf-8")
    assert 'href="mailto:palmhillblast@gmail.com?subject=Comments%20-%20Suggestions"' in html
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    row = re.search(r"^\| R196 \|.*$", rules, re.M).group(0)
    assert "mailto:palmhillblast@gmail.com?subject=Comments%20-%20Suggestions" in row


def test_visual_guard_measures_same_line_row():
    src = (ROOT / "scripts/visual_regression.py").read_text(encoding="utf-8")
    assert "table.ph-footer-meta" in src
