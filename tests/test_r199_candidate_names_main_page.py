"""R199 (Steven, Dec 19 2026 8:32 PM ET): all six 2027 candidate names on the Dec 20 main page."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

NAMES = ["Philip Bloom", "Carmen Foti", "Theresa MacGilvray", "Lisa McClure", "Gordon Sanford", "Charles Silcox"]


def _entry(names):
    return ('<td>2027 Candidate Information Sheets</td><div style="font-size:15px;color:#333333;margin-top:3px;">'
            'Here are your Candidate Information Sheets. Get to know them! ' + ", ".join(names) + '. '
            '<a href="https://palmhillnews.vercel.app/pages/2026-12-19-candidate-information-sheets-2027-notice.html" '
            'style="color:#3A6B1A;white-space:nowrap;">More →</a></div>')


def test_names_come_from_notice_page():
    assert sr.r199_candidate_names(ROOT) == NAMES


def test_all_six_pass_and_missing_fail():
    assert sr.r199_problems(ROOT, _entry(NAMES)) == []
    bad = sr.r199_problems(ROOT, _entry(NAMES[:4]))
    assert any("Gordon Sanford" in b for b in bad) and any("Charles Silcox" in b for b in bad)


def test_line_cap_exemption_is_this_issue_and_title_only():
    assert sr.r191_line_cap("2026-12-20", "2027 Candidate Information Sheets") == 4
    assert sr.r191_line_cap("2026-12-27", "2027 Candidate Information Sheets") == 3
    assert sr.r191_line_cap("2026-12-20", "2027 Election Candidates") == 3


def test_dec20_preview_lists_all_six():
    pv = ROOT / "pages/previews/2026-12-20/PHNEWS-2026-12-20-preview.html"
    assert sr.r199_problems(ROOT, pv.read_text(encoding="utf-8")) == []
