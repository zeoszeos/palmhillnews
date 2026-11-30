"""R151: Recurring window labels use the end date's year, not a hardcoded start year."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def test_window_through_label_cross_year():
    assert sr.window_through_label("2026-12-06", "2027-01-04") == "Dec 6 through Jan 4, 2027"
    assert sr.window_through_label("2026-12-06", "2027-01-04", months=sr.FULL) == "December 6 through January 4, 2027"


def test_window_through_label_same_year():
    assert sr.window_through_label("2026-11-29", "2026-12-28") == "Nov 29 through Dec 28, 2026"


def _html(range_text):
    return f"><span>Recurring Meetings &amp; Events</span><div>{range_text}</div>><span>Community Notices</span>"


def test_correct_end_year_passes():
    html = _html("December 6 through January 4, 2027")
    assert sr.window_range_year_problems(html, "2026-12-06", "2027-01-04") == []


def test_hardcoded_start_year_fails():
    html = _html("December 6 through January 4, 2026")
    hits = sr.window_range_year_problems(html, "2026-12-06", "2027-01-04", label="preview")
    assert hits and "2026" in hits[-1] and "2027" in hits[-1]


def test_missing_end_year_fails():
    html = _html("December 6 through January 4")
    hits = sr.window_range_year_problems(html, "2026-12-06", "2027-01-04")
    assert hits and "January 4, 2027" in hits[0]


def test_hidden_section_is_skipped():
    assert sr.window_range_year_problems("<html></html>", "2026-12-06", "2027-01-04") == []


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
