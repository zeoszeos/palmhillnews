"""R163: far-future flyer events go on the All Events List pages (text + image), never on the main page."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import style_rules as sr

ITEM = dict(title="Golf Fore the Cause 2027", date="2027-02-27", lines=["Benefiting Clothes To Kids"], paragraphs=["All Palm Hill residents are invited!"],
            image="https://x/y.png", source_page="2026-12-02-golf-fore-the-cause-notice.html")
LIST = ('<h2>Save the Date</h2><div>Golf Fore the Cause 2027</div><div>Benefiting Clothes To Kids</div><div>All Palm Hill residents are invited!</div>'
        '<img src="https://x/y.png"><a href="https://palmhillnews.vercel.app/pages/2026-12-02-golf-fore-the-cause-notice.html">Webmaster</a>')
END = "2027-01-05"

def test_ok():
    assert sr.far_future_problems("2026-12-06", [ITEM], {"preview": "<p>Community Notices</p>"}, {"date": LIST}, END) == []

def test_on_main_page_fails():
    assert any("main page" in h for h in sr.far_future_problems("2026-12-06", [ITEM], {"preview": "<p>Golf Fore the Cause 2027</p>"}, {"date": LIST}, END))

def test_missing_text_image_or_source_fails():
    bad = dict(ITEM, lines=[], paragraphs=[], image="")
    assert len(sr.far_future_problems("2026-12-06", [bad], {}, {"date": LIST}, END)) >= 2
    assert any("lacks flyer text" in h for h in sr.far_future_problems("2026-12-06", [ITEM], {}, {"date": "<div>Golf Fore the Cause 2027</div>"}, END))

def test_inside_window_fails():
    assert any("inside the publish window" in h for h in sr.far_future_problems("2026-12-06", [dict(ITEM, date="2026-12-20")], {}, {"date": LIST}, END))
