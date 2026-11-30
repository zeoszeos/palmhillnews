"""R152: allowlisted Meetings-category events appear in This Week / Next Week."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def test_meetings_cat_allowed_unions_extra():
    assert "Palm Hill MasterPlan Team" in sr.meetings_cat_allowed()
    assert sr.meetings_cat_allowed(["Ear Cleaning"]) == {"Palm Hill MasterPlan Team", "Ear Cleaning"}


def _row(title, loc, date_line):
    return (
        f'''<td valign="top" align="left" style="font-size:15px;font-weight:bold;color:#333333;text-align:left;padding-right:10px;">{title}</td>'''
        f'''<td valign="top" align="right" style="font-size:14px;color:#666666;text-align:right;padding-top:1px;">{loc}</td></tr>'''
        f'''<tr><td valign="top" align="left" colspan="2" style="font-size:14px;color:#666666;text-align:left;padding-top:2px;padding-right:10px;">{date_line}</td></tr>'''
    )


def _html(title="Ear Cleaning", loc="South Clubhouse Boardroom", date_line="Wednesday, Dec 16, 2026 • 8:30 AM"):
    return (
        "><span>Events - Next Week</span>"
        + _row(title, loc, date_line)
        + "><span>Community Notices</span>"
    )


EV = [{"name": "Ear Cleaning", "date": "2026-12-16", "venue": "Board Room South", "status": "CONFIRMED", "category": "Meetings"}]
TW = ("2026-12-06", "2026-12-12")
NW = ("2026-12-13", "2026-12-19")


def test_allowlisted_event_present_passes():
    assert sr.meetings_allowlist_problems(_html(), EV, ["Ear Cleaning"], this_week=TW, next_week=NW) == []


def test_allowlisted_event_missing_fails():
    html = "><span>Events - Next Week</span>><span>Community Notices</span>"
    hits = sr.meetings_allowlist_problems(html, EV, ["Ear Cleaning"], this_week=TW, next_week=NW, label="preview")
    assert hits and "Ear Cleaning" in hits[0] and "Events - Next Week" in hits[0]


def test_unlisted_meetings_item_is_not_required():
    ev = [{"name": "Mystery Meeting", "date": "2026-12-16", "status": "CONFIRMED", "category": "Meetings"}]
    html = "><span>Events - Next Week</span>><span>Community Notices</span>"
    assert sr.meetings_allowlist_problems(html, ev, ["Ear Cleaning"], this_week=TW, next_week=NW) == []


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
