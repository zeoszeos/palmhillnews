"""R207/R208 (Steven, Dec 24 2026 2:33-2:36 PM ET, voice): Community Notices heading always visible; series sections get no
permanent placeholder."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

ARCH = "https://palmhillnews.vercel.app/pages/"


def _bar(t):
    return ('<div class="canonical-section"><div class="section-title" style="background:#2D5016;color:#FFFFFF;">'
            f'<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">{t}</span></div>')


def _empty_notices():
    return _bar("Community Notices") + sr.notices_empty_section_body(ARCH + "archive/", "#3A6B1A")


def test_r207_empty_body_matches_chair_placeholder_styling():
    body = sr.notices_empty_section_body(ARCH + "archive/", "#3A6B1A")
    assert '<div class="ph-notices-none" style="font-size:15px;color:#333333;">No notices this week.</div>' in body
    assert '<td style="padding:10px 10px;border-bottom:1px solid #ddd;">' in body
    assert ('<tr><td style="padding:6px 8px;font-size:14px;"><a href="https://palmhillnews.vercel.app/pages/archive/community-notices.html" '
            'style="color:#3A6B1A;">Community Notice Archives →</a></td></tr>') in body
    core = (ROOT / "builder/core/build_core.py").read_text(encoding="utf-8")
    assert '<div style="font-size:15px;color:#333333;">No reports this week.</div>' in core  # R104b styling reused
    assert '<tr><td style="padding:6px 8px;font-size:14px;"><a href="{ARCH}committee-reports.html" style="color:{G};">Committee Report Archives →</a></td></tr>' in core


def test_r207_guard():
    page = _bar("Recurring Meetings &amp; Events") + "</div>" + _empty_notices() + _bar("Weekly Manager Update") + "</div>"
    assert sr.notices_always_visible_problems("2026-12-27", page, []) == []
    assert any("heading missing" in h for h in sr.notices_always_visible_problems("2026-12-27", _bar("Weekly Manager Update"), []))
    noline = page.replace("No notices this week.", "")
    assert any("No notices this week." in h for h in sr.notices_always_visible_problems("2026-12-27", noline, []))
    nolink = page.replace("community-notices.html", "x.html")
    assert any("Community Notice Archives" in h for h in sr.notices_always_visible_problems("2026-12-27", nolink, []))
    assert any("shown while" in h for h in sr.notices_always_visible_problems("2026-12-27", page, ["Some notice"]))
    assert sr.notices_always_visible_problems("2026-12-20", _bar("Weekly Manager Update"), []) == []  # earlier issues unchanged


def test_r207_dec27_preview_and_check_notices():
    s = (ROOT / "pages/previews/2026-12-27/PHNEWS-2026-12-27-preview.html").read_text(encoding="utf-8")
    assert ">Community Notices</span>" in s
    # Dec 25 2026 Friday build: Dec 27 has notice rows now, so the placeholder shows only while the content file expects none.
    issue = (ROOT / "builder/issues/2026-12-27.py").read_text(encoding="utf-8")
    expected = re.findall(r"^        '(.+)',$", issue.split('"NOTICES_EXPECTED": [', 1)[1].split("\n    ],", 1)[0], re.M)
    assert ("No notices this week." in s) == (not expected)
    assert sr.notices_always_visible_problems("2026-12-27", s, expected) == []
    assert s.index("ph-series-section") < s.index(">Community Notices</span>") < s.index(">Weekly Manager Update</span>")
    cn = (ROOT / "scripts/check_notices.py").read_text(encoding="utf-8")
    assert "hidden, so there is no section to check" not in cn


def test_r208_series_heading_only_with_a_part():
    sd = dict(key="how-palm-hill-elects-its-board", heading="How Palm Hill Elects Its Board", part=1, of_parts=3,
              title="Part 1", teaser="t", source="s", page="p.html")
    series_html = sr.series_section(sd)
    with_part = series_html + _empty_notices()
    assert sr.series_no_placeholder_problems("2026-12-27", with_part, [sd], ROOT) == []
    assert any("no part runs" in h for h in sr.series_no_placeholder_problems("2027-01-24", with_part, [], ROOT))
    assert sr.series_no_placeholder_problems("2027-01-24", _empty_notices(), [], ROOT) == []
    assert any("without a part" in h for h in sr.series_no_placeholder_problems("2027-01-24", with_part, [], None))


def test_rules_recorded_once():
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    for n in ("R207", "R208"):
        assert len(re.findall(rf"^\| {n} \|", rules, re.M)) == 1
    for n in ("R200", "R201", "R202", "R203"):
        assert not re.search(rf"^\| {n} \|", rules, re.M)
    assert "Amended by R207" in re.search(r"^\| R104 \|.*$", rules, re.M).group(0)
    assert "Amended by R207" in re.search(r"^\| R204 \|.*$", rules, re.M).group(0)
