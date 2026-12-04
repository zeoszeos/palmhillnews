"""R159: an empty Community Stories section is hidden (R104), with no placeholder and no written-OK gate.
When a story is present, the R45 row-quality checks still apply."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

HEADING = ">Community Stories</span>"
DATE = "Sunday, Dec 6, 2026"
MORE = "More \u2192"
LISTEN = 'href="https://palmhillnews.vercel.app/pages/2026-12-listen-carolyn-hooper-still-serving.html?listen=1"'


def _shown():
    return (
        f'<div><span style="color:#FFFFFF;">{HEADING[1:]}</div>'
        f'<td>Story of the Month: Carolyn Hooper, Still Serving</td>'
        f'<a {LISTEN}>Listen</a>'
        f'<div style="font-size:14px;color:#666666;margin-top:2px;">{DATE}</div>'
        f'<a href="https://palmhillnews.vercel.app/pages/2026-12-carolyn-hooper-still-serving.html">{MORE}</a>'
    )


def _empty_page():
    return '<div class="canonical-section"><span>This Week</span></div>'


def test_empty_story_section_is_hidden_with_no_placeholder():
    assert sr.community_stories_problems(_empty_page(), story_present=False) == []
    sr.assert_community_stories(_empty_page(), "preview", story_present=False)


def test_empty_story_with_leftover_header_fails():
    bad = sr.community_stories_problems(f"<div>{HEADING}</div>", story_present=False)
    assert bad and any("hidden" in b.lower() or "R159" in b for b in bad)


def test_empty_story_no_placeholder_wording():
    html = '<div><span>Community Stories</span></div><div>No story this week.</div>'
    # heading uses the exact ">Community Stories</span>" marker
    html = f'<div>{HEADING}</div><div>No story this week.</div>'
    bad = sr.community_stories_problems(html, story_present=False)
    assert bad, "a leftover header must fail even if a placeholder line is present"


def test_present_story_passes_row_checks():
    assert sr.community_stories_problems(_shown(), story_present=True) == []
    sr.assert_community_stories(_shown(), "preview", story_present=True)


def test_present_story_missing_section_fails():
    bad = sr.community_stories_problems(_empty_page(), story_present=True)
    assert bad and any("no Community Stories section" in b for b in bad)


def test_present_story_missing_more_or_listen_or_date_fails():
    base = _shown()
    assert sr.community_stories_problems(base.replace(MORE, "Read more"), True)
    assert sr.community_stories_problems(base.replace(LISTEN, 'href=""'), True)
    assert sr.community_stories_problems(base.replace(DATE, "Dec 6"), True)


def test_omit_approved_is_not_a_gate_when_story_present_is_explicit():
    # Older callers may still pass omit_approved; story_present wins.
    bad = sr.community_stories_problems(_empty_page(), story_present=False)
    assert bad == []
    # omit_approved=True used to mean "allowed to omit"; with story_present set it is ignored
    sr.assert_community_stories(_empty_page(), "preview", omit_approved="old note", story_present=False)
    try:
        sr.assert_community_stories(_empty_page(), "preview", omit_approved="old note", story_present=True)
        raise AssertionError("missing section must still fail when story_present is True")
    except SystemExit as e:
        assert "R45/R159" in str(e)


def test_legacy_omit_approved_without_story_present_still_means_hidden():
    # Backward compatible: omit_approved alone still treats the section as not required.
    sr.assert_community_stories(_empty_page(), "preview", omit_approved="legacy")


def test_style_rules_do_not_require_written_ok_words_as_a_gate():
    src = (ROOT / "scripts/style_rules.py").read_text(encoding="utf-8")
    # The new functions must not treat omit approval as a required gate for an empty section.
    block = src[src.index("def community_stories_problems"): src.index("def story_candidate_write_problems")]
    assert "COMMUNITY_STORIES_OMIT_APPROVED" not in block
