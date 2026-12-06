"""R166 holiday card lead, R167 letters placement, R168 email paragraph separation."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

TITLE = sr.R166_TITLE
SECOND = sr.R166_SECOND


def _notices(titles, title_only_first=True):
    rows = []
    for i, title in enumerate(titles):
        row = f'<td style="font-weight:bold;color:#333333;text-align:left;padding-right:10px;">{title}</td>'
        if i == 0 and title_only_first:
            row += '<div style="font-size:15px;color:#333333;margin-top:3px;"><a href="https://palmhillnews.vercel.app/pages/2026-10-19-holiday-card-notice.html" style="color:#3A6B1A;white-space:nowrap;">More →</a></div>'
        else:
            row += '<div class="ph-notice-date">No date</div>'
        rows.append(row)
    return "Community Notices" + "".join(rows) + "Community Stories"


def _page():
    return (
        '<h1>Must drop off your holiday cards by Friday, December 18th</h1>'
        '<div class="ph-row"><div class="ph-detail">'
        'They have volunteered to collect and hand-deliver them this Hanukkah and Christmas. '
        'Drop it in the Holiday Card box in either clubhouse. '
        'Hanukkah cards by Friday, December 18th. Christmas cards by Friday, December 18th. '
        'Bill Bender, Kate Wesolowski and Mike Okash'
        '</div></div>'
    )


def test_r166_pass():
    html = _notices([TITLE, SECOND])
    assert sr.holiday_card_lead_problems("2026-12-06", html, _page()) == []


def test_r166_missing_card_fails():
    html = _notices([SECOND], title_only_first=False)
    hits = sr.holiday_card_lead_problems("2026-12-06", html, _page(), label="preview")
    assert hits and any("missing" in h for h in hits)


def test_r166_card_may_follow_other_notices():
    html = _notices([SECOND, TITLE], title_only_first=False)
    # second row is the holiday card; give it title + More only (R170)
    html = html.replace(
        TITLE + '</td><div class="ph-notice-date">No date</div>',
        TITLE + '</td><div style="font-size:15px;color:#333333;margin-top:3px;"><a href="https://palmhillnews.vercel.app/pages/2026-10-19-holiday-card-notice.html" style="color:#3A6B1A;white-space:nowrap;">More →</a></div>',
    )
    assert sr.holiday_card_lead_problems("2026-12-06", html, _page()) == []


def test_r167_placement():
    html = (
        "<span>Community Notices</span><span>Community Stories</span>"
        "<span>From the Board President</span><span>Did You Know?</span>"
        "<span>Letters</span>Fireside Chat"
        "<span>Residents Reference Guide</span>"
    )
    letters = [dict(title="Fireside Chat", page="2026-12-04-fireside-chat-letter.html")]
    assert sr.letters_placement_problems("2026-12-06", html, letters) == []
    bad = html.replace("<span>Letters</span>", "").replace("Fireside Chat", "Letters after? no")
    hits = sr.letters_placement_problems("2026-12-06", bad, letters)
    assert hits


def test_r168_split_passes():
    html = '''
    <div class="ph-row ph-alt"><div class="ph-detail"><strong>Subject:</strong> Recycling</div></div>
    <div class="ph-row">
      <div class="ph-detail">Para one.</div>
      <div class="ph-detail">Para two.</div>
      <div class="ph-detail">Elroy Bontrager</div>
    </div>
    '''
    assert sr.email_page_paragraph_problems([("recycling.html", html, 3)]) == []


def test_r168_clump_fails():
    html = '''
    <div class="ph-row ph-alt"><div class="ph-detail"><strong>Subject:</strong> Recycling</div></div>
    <div class="ph-row"><div class="ph-detail">Para one. Para two. Elroy Bontrager</div></div>
    '''
    hits = sr.email_page_paragraph_problems([("recycling.html", html, 3)])
    assert hits


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
