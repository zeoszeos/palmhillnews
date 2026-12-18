"""R192: celebration themes replace both masthead side images and the gold-bar greeting."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

PALM = (
    '<img class="header-palm" alt="" src="https://palmhillnews.vercel.app/assets/images/phnews/v2/'
    'masthead-palm-hd-320x334-v1.png" width="80" height="84" '
    'style="display:block;width:80px;height:84px;border:0;margin:auto;">'
)
PALM_FLIP = PALM.replace('margin:auto;"', 'margin:auto;transform:scaleX(-1);"')
GOLD = (
    '<tr><td bgcolor="#8B6914" height="38" align="center" style="height:38px;background:#8B6914;'
    'padding:0 8px;color:#ffffff;text-align:center;"><span style="font:italic 13px/18px Georgia,serif;'
    'color:#ffffff;">' + sr.MASTHEAD_STANDARD_GREETING + '</span></td></tr>'
)
BANNER = (
    f'<table><tr><td class="header-palm-cell">{PALM}</td><td>title</td>'
    f'<td class="header-palm-cell">{PALM_FLIP}</td></tr></table>{GOLD}'
)


def test_dec20_uses_mirrored_poinsettias_and_holiday_greeting():
    assert sr.masthead_theme("2026-12-20")["id"] == "christmas-2026"
    assert sr.masthead_theme("2026-12-27")["greeting"] == "Merry Christmas and Happy Holidays"
    out = sr.apply_masthead_theme(BANNER, "2026-12-20")
    assert out.count(sr.MASTHEAD_POINSETTIA_LEFT) == 1
    assert out.count(sr.MASTHEAD_POINSETTIA_RIGHT) == 1
    assert "scaleX" not in out and "transform" not in out
    assert sr.MASTHEAD_PALM_FILE not in out
    assert "Merry Christmas and Happy Holidays" in out
    assert sr.MASTHEAD_STANDARD_GREETING not in out
    assert sr.masthead_theme_problems(out, "2026-12-20") == []
    assert sr.apply_masthead_theme(out, "2026-12-20") == out


def test_right_tag_is_the_mirror_file():
    out = sr.apply_masthead_theme(BANNER, "2026-12-20")
    imgs = sr._masthead_side_imgs(out)
    assert imgs[0].count(sr.MASTHEAD_POINSETTIA_LEFT) == 1
    assert sr.MASTHEAD_POINSETTIA_RIGHT in imgs[1]
    assert sr.MASTHEAD_POINSETTIA_LEFT not in imgs[1]


def test_dec13_and_after_the_range_keep_the_default():
    assert sr.masthead_theme("2026-12-13")["id"] == "default"
    assert sr.masthead_theme("2027-01-03")["id"] == "default"
    assert sr.apply_masthead_theme(BANNER, "2026-12-13") == BANNER
    assert sr.masthead_theme_problems(BANNER, "2026-12-13") == []
    swapped = sr.apply_masthead_theme(BANNER, "2026-12-20")
    problems = sr.masthead_theme_problems(swapped, "2026-12-13")
    assert problems and any("standard" in p or "palm" in p for p in problems)


def test_asset_pair_is_a_pixel_mirror_and_repo_pages_agree():
    assert sr.poinsettia_asset_problems(ROOT) == []
    left = ROOT / "public/assets/images/phnews/v2" / sr.MASTHEAD_POINSETTIA_LEFT
    right = ROOT / "public/assets/images/phnews/v2" / sr.MASTHEAD_POINSETTIA_RIGHT
    lw, lh, lc, lrows = sr._png_decode(left)
    rw, rh, rc, rrows = sr._png_decode(right)
    assert (lw, lh, lc) == (320, 334, rc) == (rw, rh, rc)
    assert sr._flip_png_rows(lrows, lc, lw) == rrows
    assert lrows != rrows
    assert (ROOT / "public/assets/images/phnews/v2" / sr.MASTHEAD_PALM_FILE).is_file()
    assert sr.masthead_theme_repo_problems(ROOT) == []


def test_sent_dec13_preview_still_has_palms_and_the_standard_tagline():
    html = (ROOT / "pages/previews/2026-12-13/PHNEWS-2026-12-13-preview.html").read_text(encoding="utf-8")
    assert sr.masthead_theme_problems(html, "2026-12-13") == []
    assert sr.MASTHEAD_PALM_FILE in html and "poinsettia" not in html
    assert sr.MASTHEAD_STANDARD_GREETING in html
    assert "Merry Christmas and Happy Holidays" not in html
    send = (ROOT / "pages/previews/2026-12-13/PHNEWS-2026-12-13-SEND.html").read_text(encoding="utf-8")
    assert sr.masthead_theme_problems(send, "2026-12-13") == []
