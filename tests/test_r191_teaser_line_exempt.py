"""R191: a named, Steven-approved teaser may exceed the 3-line cap for one issue + title only (max 4)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def test_exemption_is_named_and_capped():
    assert sr.r191_line_cap("2026-12-13", "2027 Election Candidates") == 4
    assert sr.r191_problems(ROOT) == []


def test_other_issues_and_titles_stay_at_three():
    assert sr.r191_line_cap("2026-12-20", "2027 Election Candidates") == 3
    assert sr.r191_line_cap("2026-12-13", "Golf Course Closed") == 3
    assert sr.r191_line_cap("", "2027 Election Candidates") == 3
