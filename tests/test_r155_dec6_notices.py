"""R155: Dec 6 Community Notices are the approved keep-list; expired and volunteer notices stay off."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

KEEP = list(sr.R155_DEC6_NOTICES)
DROPPED = list(sr.R155_DEC6_DROPPED)


def _section(titles):
    # Markup shaped like r143_notices_from_html / the newsletter Community Notices rows.
    rows = []
    for title in titles:
        rows.append(
            f'<td style="font-weight:bold;color:#333333;text-align:left;padding-right:10px;">{title}</td>'
            f'<div class="ph-notice-date">No date</div>'
        )
    return "Community Notices" + "".join(rows) + "Community Stories"


def test_approved_keep_list_passes():
    assert sr.dec6_notices_keep_problems("2026-12-06", _section(KEEP)) == []


def test_wrong_order_fails():
    titles = list(KEEP)
    titles[0], titles[1] = titles[1], titles[0]
    hits = sr.dec6_notices_keep_problems("2026-12-06", _section(titles), label="preview")
    assert hits and "expected exactly" in hits[0]


def test_dropped_volunteer_notice_fails():
    hits = sr.dec6_notices_keep_problems("2026-12-06", _section(KEEP + ["2027 South Rec Club Seeking Officers"]))
    assert hits and any("2027 South Rec Club Seeking Officers" in h for h in hits)


def test_earlier_issue_is_skipped():
    assert sr.dec6_notices_keep_problems("2026-11-29", _section(DROPPED)) == []


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
