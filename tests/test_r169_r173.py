"""R169 chair typography, R171 Bender removed, R172 president lead paragraph, R173 trash schedule."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

def test_r169_15px_passes():
    html = (
        "Committee Chair Reports"
        '<div style="font-size:15px;color:#333333;margin-top:5px;">During winter play, use the cart path.</div>'
        'canonical-section'
    )
    assert sr.chair_report_type_problems("2026-12-06", html) == []

def test_r169_17px_fails():
    html = (
        "Committee Chair Reports"
        '<div style="font-size:17px;line-height:1.45;color:#333333;margin-top:5px;">During winter play, use the cart path.</div>'
        'canonical-section'
    )
    hits = sr.chair_report_type_problems("2026-12-06", html)
    assert hits and any("17px" in h for h in hits)

def test_r171_removed():
    html = "Community Notices" + '<td style="font-weight:bold;color:#333333;text-align:left;padding-right:10px;">Recycling</td>' + "Community Stories"
    assert sr.bender_reminder_removed_problems("2026-12-06", html, repo=str(ROOT)) == []
    bad = "Community Notices" + '<td style="font-weight:bold;color:#333333;text-align:left;padding-right:10px;">Christmas Greeting Reminder</td>' + "Community Stories"
    hits = sr.bender_reminder_removed_problems("2026-12-06", bad, repo=str(ROOT))
    assert hits and any("must not appear" in h for h in hits)

def test_r173_schedule():
    html = (
        "Residents Reference Guide"
        "<td>Trash, Recycling &amp; Sanitation</div>"
        "Starting December 1st: Trash Mondays and Thursdays, entire community"
        "<div>• Recycling Wednesdays, entire community (clear bags required)</div>"
        "<div>• Bags out by 8:00 a.m. on collection days</div>"
        "<div>• Debris/brush: call</div>"
        "<div>• Sanitation: Mon–Fri 9:00 AM – 3:00 PM</div>"
        "</td>"
    )
    hits = sr.reference_trash_problems(html, "2026-12-06")
    assert hits
    fixed = sr.apply_reference_trash(html, "2026-12-06")
    assert sr.reference_trash_problems(fixed, "2026-12-06") == []
    assert "New trash collection schedule" in fixed
    assert "Starting December 1st" not in fixed
    assert "Collection is from 8 to 4" in fixed
    assert "8 AM" in fixed
    assert "Sanitation:" not in fixed
    assert "Debris/brush" in fixed
    # pre-Dec 6 wording still applies when issue is omitted / earlier
    earlier = sr.apply_reference_trash(html)
    assert sr.reference_trash_problems(earlier) == []
    assert "Starting December 1st" in earlier

if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
