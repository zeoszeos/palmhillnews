"""R153: HIDE_SECTIONS manager means the Weekly Manager Update header is absent."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

HIDE = {"manager": 'Steven, Nov 30, 2026 ~6:55 AM ET, voice: pull Megan\'s Nov 13 report.'}


def test_absent_header_passes():
    html = "><span>Committee Chair Reports</span>><span>Community Notices</span>"
    assert sr.hidden_manager_section_problems(html, HIDE) == []


def test_present_header_fails():
    html = "><span>Weekly Manager Update</span>"
    hits = sr.hidden_manager_section_problems(html, HIDE, label="preview")
    assert hits and "Weekly Manager Update" in hits[0]


def test_no_hide_is_skipped():
    html = "><span>Weekly Manager Update</span>"
    assert sr.hidden_manager_section_problems(html, {"dyk": "pending"}) == []
    assert sr.hidden_manager_section_problems(html, None) == []


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
