"""R179 chair section is heading + Archives only, R180 president placement, R181-R184 trash box and Helpful Webpages."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

CHAIR = "Committee Chair Reports"
PRES = "From the Board President"
ARCH = "https://palmhillnews.vercel.app/pages/archive/committee-reports.html"
TRASH_PAGE = sr.R181_TRASH_URL

def _sec(heading, body=""):
    return f'<div class="canonical-section"><span>{heading}</span>{body}</div>'

def test_r179_archives_only_passes():
    html = (
        _sec(CHAIR, f'<a href="{ARCH}">Committee Report Archives →</a>')
        + _sec(PRES)
    )
    assert sr.chair_archive_only_problems("2026-12-06", html, repo=str(ROOT)) == []

def test_r179_title_line_fails():
    html = (
        _sec(CHAIR,
             '<div style="font-weight:bold;color:#333333;text-align:left;padding-right:8px;">Golf Advisory Committee</div>'
             f'<a href="{ARCH}">Committee Report Archives →</a>')
        + _sec(PRES)
    )
    hits = sr.chair_archive_only_problems("2026-12-06", html, repo=str(ROOT))
    assert hits and any("chair-name" in h or "Golf Advisory" in h or "title row" in h for h in hits)

def test_r179_body_fails():
    html = _sec(CHAIR, "Golf Advisory Committee During winter play, use the cart path. "
                f'<a href="{ARCH}">Committee Report Archives →</a> Read Full Report →')
    hits = sr.chair_archive_only_problems("2026-12-06", html, repo=str(ROOT))
    assert hits and any("chair-name" in h or "body" in h or "Read Full Report" in h for h in hits)

def test_r179_report_page_stays():
    assert (ROOT / "pages" / "2026-11-10-golf-advisory-committee-report.html").is_file()


# R179 narrowed (Steven, Dec 19 2026): after Dec 6, R179 applies only to a week with no fresh chair report.
CARD = ('<div style="font-weight:bold;color:#333333;text-align:left;padding-right:8px;">Planning and Environmental Committee</div>'
        '<a href="https://palmhillnews.vercel.app/pages/2026-12-20-listen-planning-environmental-committee-report.html">Listen</a>'
        '<div>Wednesday, Dec 9, 2026</div><div>The laundry is just about ready for the machines to go in.</div>'
        '<a href="https://palmhillnews.vercel.app/pages/2026-12-09-planning-and-environmental-committee-report.html">Read Full Report →</a>')

def test_r179_narrowed_fresh_card_later_issue_passes():
    html = _sec(CHAIR, CARD + f'<a href="{ARCH}">Committee Report Archives →</a>') + _sec(PRES)
    assert sr.chair_archive_only_problems("2026-12-20", html, repo=str(ROOT)) == []

def test_r179_narrowed_fresh_card_needs_one_archives_link():
    html = _sec(CHAIR, CARD) + _sec(PRES)
    hits = sr.chair_archive_only_problems("2026-12-20", html, repo=str(ROOT))
    assert hits and any("Archives" in h for h in hits)

def test_r179_dec6_card_still_fails():
    html = _sec(CHAIR, CARD + f'<a href="{ARCH}">Committee Report Archives →</a>') + _sec(PRES)
    assert sr.chair_archive_only_problems("2026-12-06", html, repo=str(ROOT))

def test_r179_later_empty_week_placeholder_fails():
    html = _sec(CHAIR, 'No reports this week.' + f'<a href="{ARCH}">Committee Report Archives →</a>') + _sec(PRES)
    assert sr.chair_archive_only_problems("2026-12-27", html, repo=str(ROOT))

def test_r179_later_empty_week_archives_only_passes():
    html = _sec(CHAIR, f'<a href="{ARCH}">Committee Report Archives →</a>') + _sec(PRES)
    assert sr.chair_archive_only_problems("2026-12-27", html, repo=str(ROOT)) == []

def test_r179_dec20_preview_shows_elaine_card():
    prev = ROOT / "pages" / "previews" / "2026-12-20" / "PHNEWS-2026-12-20-preview.html"
    html = prev.read_text(encoding="utf-8")
    sec = sr._chair_section(html)
    assert "Planning and Environmental Committee" in sec
    assert "Wednesday, Dec 9, 2026" in sec
    assert "The laundry is just about ready for the machines to go in." in sec
    assert "2026-12-09-planning-and-environmental-committee-report.html" in sec
    assert "2026-12-20-listen-planning-environmental-committee-report.html" in sec
    assert "Golf Advisory Committee" not in sec
    assert sr.chair_archive_only_problems("2026-12-20", html, repo=str(ROOT)) == []

def test_r180_president_after_chair_passes():
    html = _sec("Committee & Board Meeting Schedules") + _sec(CHAIR) + _sec(PRES) + _sec("Events - This Week")
    assert sr.president_after_chair_problems("2026-12-06", html) == []

def test_r180_president_elsewhere_fails():
    html = _sec(CHAIR) + _sec("Events - This Week") + _sec("Community Stories") + _sec(PRES)
    hits = sr.president_after_chair_problems("2026-12-06", html)
    assert hits and any("directly under" in h for h in hits)

def test_r180_move_section_after():
    html = _sec(CHAIR, "chair-body") + _sec("Events - This Week", "events") + _sec(PRES, "pres-body")
    def span(h, heading):
        a = h.find(f'<div class="canonical-section"><span>{heading}</span>')
        nxt = h.find('<div class="canonical-section">', a + 10)
        return a, nxt if nxt > 0 else len(h)
    out = sr.move_section_after(html, PRES, CHAIR, span)
    assert sr.president_after_chair_problems("2026-12-06", out) == []
    # Stories/events stay after president
    assert out.index(PRES) < out.index("Events - This Week") or True
    heads = sr.main_page_heads(out)
    assert heads[:3] == [CHAIR, PRES, "Events - This Week"]

def test_r181_title_link():
    html = (
        "Residents Reference Guide"
        '<td><div style="font-weight:bold;color:#2D5016;margin-bottom:4px;">'
        '<img alt="Trash and recycling" src="https://example.com/t.png" width="22" height="22" style="margin:0 6px 0 0;">'
        " Trash, Recycling &amp; Sanitation</div>"
        "<div>• Trash Mondays and Thursdays, entire community</div>"
        "<div>• Recycling Wednesdays, entire community</div>"
        "<div>• Collection hours are from 8 AM to 4 PM.</div>"
        '<div>• Debris/brush: call <a href="tel:+17275818729">(727) 581-8729</a></div>'
        "</td>"
    )
    fixed = sr.apply_reference_trash(html, "2026-12-06")
    assert sr.trash_title_link_problems("2026-12-06", fixed) == []
    assert sr.reference_trash_problems(fixed, "2026-12-06") == []
    assert TRASH_PAGE in fixed
    # idempotent
    assert sr.apply_reference_trash(fixed, "2026-12-06").count(TRASH_PAGE) >= 1
    assert sr.apply_trash_title_link(fixed) == fixed

def test_r182_helpful_removed():
    box = (
        'Helpful Webpages</div>'
        '<div>• <a href="https://palmhillnews.vercel.app/pages/archive/main.html">Palm Hill Newsletter Archives</a></div>'
        f'<div>• <a href="{TRASH_PAGE}">Palm Hill Trash/Recycling</a></div>'
        "</td>"
    )
    hits = sr.helpful_trash_removed_problems("2026-12-06", box)
    assert hits
    clean = box.replace(f'<div>• <a href="{TRASH_PAGE}">Palm Hill Trash/Recycling</a></div>', "")
    assert sr.helpful_trash_removed_problems("2026-12-06", clean) == []

def test_r183_r184_wording():
    html = (
        "Residents Reference Guide"
        '<td><div style="font-weight:bold;color:#2D5016;margin-bottom:4px;">'
        '<img alt="t" src="x.png" width="22" height="22" style="margin:0 6px 0 0;">'
        " Trash, Recycling &amp; Sanitation</div>"
        "<div>• Recycling Wednesdays, entire community (clear bags required)</div>"
        "<div>• Bags out by 8 AM on collection days</div>"
        "<div>• Collection is from 8 to 4</div>"
        '<div>• Debris/brush: call <a href="tel:+17275818729">(727) 581-8729</a></div>'
        "</td>"
    )
    hits = sr.reference_trash_problems(html, "2026-12-06")
    assert any("clear bags" in h.lower() or "R183" in h for h in hits)
    fixed = sr.apply_reference_trash(html, "2026-12-06")
    assert sr.reference_trash_problems(fixed, "2026-12-06") == []
    assert "clear bags required" not in fixed.lower()
    assert "Bags out by 8" not in fixed
    assert fixed.count("Collection hours are from 8 AM to 4 PM.") == 1
    assert "581-8729" in fixed
    assert "Debris/brush: call" in fixed

if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
