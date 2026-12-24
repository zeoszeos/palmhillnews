"""R193 Easter egg (Steven, Dec 20 2026): Dec 20 greeting + both poinsettias link to the Pinellas lights routes; Dec 27 does not."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr
from test_r193_masthead_poinsettia import BANNER, RED

URL = "https://holidaylightcontest.com/pinellas-county-christmas-lights-map-and-driving-routes/"
TIP = "Pinellas County Christmas Lights Driving Routes"
PREVIEW = ROOT / "pages/previews/2026-12-20/PHNEWS-2026-12-20-preview.html"


def _assert_egg(html):
    greeting = (
        f'<a href="{URL}" target="_blank" rel="noopener" title="{TIP}" '
        f'style="color:#9B1B1B;text-decoration:none;">{RED}</a>'
    )
    assert html.count(greeting) == 1
    assert ('color:#9B1B1B;letter-spacing:0.3px;white-space:nowrap;">' + greeting) in html
    imgs = sr._masthead_side_imgs(html)
    assert len(imgs) == 2
    for tag in imgs:
        assert 'border="0"' in tag
        assert f'<a href="{URL}" target="_blank" rel="noopener" title="{TIP}" style="text-decoration:none;">{tag}</a>' in html
    assert html.count(URL) == 3
    assert sr.masthead_easter_egg_problems(html, "2026-12-20") == []
    assert sr.masthead_theme_problems(html, "2026-12-20") == []


def test_egg_is_configured_on_the_christmas_theme_for_dec20_only():
    assert sr.masthead_theme("2026-12-20")["id"] == "christmas-2026"
    assert sr.masthead_easter_egg("2026-12-20")["href"] == URL
    assert sr.masthead_easter_egg("2026-12-27") is None
    assert sr.masthead_easter_egg("2026-12-13") is None
    assert sr.masthead_easter_egg("2027-01-03") is None


def test_dec20_greeting_and_both_poinsettias_link_to_the_lights_routes():
    out = sr.apply_masthead_theme(BANNER, "2026-12-20")
    _assert_egg(out)
    assert sr.apply_masthead_theme(out, "2026-12-20") == out


def test_dec20_preview_in_repo_carries_the_egg():
    _assert_egg(PREVIEW.read_text(encoding="utf-8"))


def test_dec27_and_other_themes_do_not_get_the_lights_link():
    assert sr.masthead_theme("2026-12-27")["id"] == "new-year-2027"  # R193 New Year theme (Steven, Dec 18 2026)
    dec27 = sr.apply_masthead_theme(BANNER, "2026-12-27")
    assert URL not in dec27 and TIP not in dec27 and "<a " not in dec27
    assert "Happy New Year 2027" in dec27 and RED not in dec27
    assert sr.masthead_theme_problems(dec27, "2026-12-27") == []
    # re-theming an egg page for Dec 27 removes the links again
    egg = sr.apply_masthead_theme(BANNER, "2026-12-20")
    assert URL not in sr.apply_masthead_theme(egg, "2026-12-27")
    for issue in ("2026-12-13", "2027-01-03"):
        assert sr.apply_masthead_theme(BANNER, issue) == BANNER
    # the guard flags a stray egg link on a non-egg issue
    assert sr.masthead_easter_egg_problems(egg, "2026-12-27")
    assert sr.masthead_easter_egg_problems(dec27, "2026-12-27") == []


def test_guard_flags_a_dec20_page_without_the_egg_and_archives_are_clean():
    plain = sr.apply_masthead_theme(BANNER, "2026-12-27")
    assert sr.masthead_easter_egg_problems(plain, "2026-12-20")
    for p in sorted((ROOT / "pages/archive/issues").glob("*.html")):
        if not sr.masthead_easter_egg(p.stem):
            assert URL not in p.read_text(encoding="utf-8"), p.name
    assert sr.masthead_theme_repo_problems(ROOT) == []
