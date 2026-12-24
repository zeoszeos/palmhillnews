"""R193 New Year 2027: Dec 27 uses Style 5W fireworks and 'Happy New Year 2027' (#8B6914); Dec 20 keeps Christmas."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr
from test_r193_masthead_poinsettia import BANNER

NY = "Happy New Year 2027"
RED = "Merry Christmas and Happy Holidays"
LIGHTS = "holidaylightcontest.com"


def test_dec27_theme_is_style_5w_new_year():
    t = sr.masthead_theme("2026-12-27")
    assert t["id"] == "new-year-2027"
    assert t["greeting"] == NY and t["greeting_color"] == "#8B6914"
    assert t["left"] == sr.MASTHEAD_FIREWORK_LEFT and t["right"] == sr.MASTHEAD_FIREWORK_RIGHT
    assert sr.masthead_theme("2026-12-20")["id"] == "christmas-2026"
    assert sr.masthead_theme("2027-01-03")["id"] == "default"


def test_dec27_render_has_fireworks_gold_greeting_and_no_egg_or_poinsettia():
    out = sr.apply_masthead_theme(BANNER, "2026-12-27")
    assert out.count(sr.MASTHEAD_FIREWORK_LEFT) == 1 and out.count(sr.MASTHEAD_FIREWORK_RIGHT) == 1
    assert "poinsettia" not in out and sr.MASTHEAD_PALM_FILE not in out
    assert f'color:#8B6914;letter-spacing:0.3px;white-space:nowrap;">{NY}' in out
    assert RED not in out and LIGHTS not in out and "scaleX" not in out
    assert sr.MASTHEAD_STANDARD_GREETING in out
    assert sr.masthead_theme_problems(out, "2026-12-27") == []
    assert sr.apply_masthead_theme(out, "2026-12-27") == out
    # a Dec 20 egg page re-themed for Dec 27 loses the lights links and the poinsettias
    egg = sr.apply_masthead_theme(BANNER, "2026-12-20")
    re27 = sr.apply_masthead_theme(egg, "2026-12-27")
    assert LIGHTS not in re27 and "poinsettia" not in re27 and NY in re27


def test_guard_rejects_christmas_skin_on_dec27():
    xmas = sr.apply_masthead_theme(BANNER, "2026-12-20")
    assert sr.masthead_theme_problems(xmas, "2026-12-27")


def test_firework_pair_is_a_pixel_mirror_320x334():
    folder = ROOT / "public/assets/images/phnews/v2"
    lw, lh, lc, lr = sr._png_decode(folder / sr.MASTHEAD_FIREWORK_LEFT)
    rw, rh, rc, rr = sr._png_decode(folder / sr.MASTHEAD_FIREWORK_RIGHT)
    assert (lw, lh) == (320, 334) == (rw, rh) and lc == rc
    assert sr._flip_png_rows(lr, lc, lw) == rr and lr != rr
    assert sr.poinsettia_asset_problems(ROOT) == []


def test_dec20_preview_and_sent_keep_christmas():
    for p in (ROOT / "pages/previews/2026-12-20/PHNEWS-2026-12-20-preview.html",
              ROOT / "archive/sent-final/2026-12-20/PHNEWS-2026-12-20-SEND.html"):
        html = p.read_text(encoding="utf-8")
        assert RED in html and NY not in html and "fw-willow" not in html
