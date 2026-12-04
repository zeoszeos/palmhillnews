"""R154: CHAIR_MAIN_OMIT cards stay off the main-page Chair Reports section."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

OMIT = [("Communications Committee", "2026-11-09")]


def test_omitted_committee_absent_passes():
    html = '><span>Committee Chair Reports</span><td valign="top" align="left">Golf Advisory Committee</td>><span>Community Notices</span>'
    assert sr.chair_main_omit_problems(html, OMIT) == []


def test_omitted_committee_present_fails():
    html = '><span>Committee Chair Reports</span><td style="font-weight:bold;">Communications Committee</td>><span>Community Notices</span>'
    # helper looks for >Communications Committee</td>
    html = '><span>Committee Chair Reports</span><td>Communications Committee</td>><span>Community Notices</span>'
    hits = sr.chair_main_omit_problems(html, OMIT, label="preview")
    assert hits and "Communications Committee" in hits[0]


def test_empty_omit_is_skipped():
    html = '><span>Committee Chair Reports</span><td>Communications Committee</td>'
    assert sr.chair_main_omit_problems(html, []) == []
    assert sr.chair_main_omit_problems(html, None) == []


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
