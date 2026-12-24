"""R193: a celebration theme sets mirrored side images and a red greeting row under the volume row."""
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
VOL = (
    '<tr><td bgcolor="#EAF4E4" height="21" style="height:21px;background:#EAF4E4;padding:0;color:#3e513f;">'
    '<table></table></td></tr>'
)
BANNER = (
    f'<table><tr><td class="header-palm-cell">{PALM}</td><td>title</td>'
    f'<td class="header-palm-cell">{PALM_FLIP}</td></tr></table>{GOLD}\n  {VOL}\n'
    '  <tr><td style="padding:16px 20px;">Committee &amp; Board Meeting Schedules</td></tr></table>'
)
RED = "Merry Christmas and Happy Holidays"


def test_dec20_keeps_the_gold_bar_and_adds_a_red_greeting_row():
    assert sr.masthead_theme("2026-12-20")["id"] == "christmas-2026"
    assert sr.masthead_theme("2026-12-27")["greeting"] == "Happy New Year 2027"  # R193 New Year theme (Steven, Dec 18 2026)
    out = sr.apply_masthead_theme(BANNER, "2026-12-20")
    assert out.count(sr.MASTHEAD_POINSETTIA_LEFT) == 1
    assert out.count(sr.MASTHEAD_POINSETTIA_RIGHT) == 1
    assert "scaleX" not in out and "transform" not in out
    assert sr.MASTHEAD_PALM_FILE not in out
    assert sr.MASTHEAD_STANDARD_GREETING in out
    assert out.count(RED) == 1
    assert "color:#9B1B1B" in out
    assert 'font:italic 700 15px/20px Georgia,serif;color:#9B1B1B' in out
    vol_at = out.find('bgcolor="#EAF4E4" height="21"')
    greet_at = out.find(RED)
    assert vol_at < greet_at
    assert '<tr><td style="padding:0px 20px 16px 20px;">' in out
    assert sr.masthead_theme_problems(out, "2026-12-20") == []
    assert sr.apply_masthead_theme(out, "2026-12-20") == out
    assert out.count(RED) == 1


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
    assert problems and any("greeting row" in p or "palm" in p for p in problems)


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


def test_sent_dec13_preview_still_has_palms_and_no_greeting_row():
    html = (ROOT / "pages/previews/2026-12-13/PHNEWS-2026-12-13-preview.html").read_text(encoding="utf-8")
    assert sr.masthead_theme_problems(html, "2026-12-13") == []
    assert sr.MASTHEAD_PALM_FILE in html and "poinsettia" not in html
    assert sr.MASTHEAD_STANDARD_GREETING in html
    assert RED not in html and "#9B1B1B" not in html
    send = (ROOT / "pages/previews/2026-12-13/PHNEWS-2026-12-13-SEND.html").read_text(encoding="utf-8")
    assert sr.masthead_theme_problems(send, "2026-12-13") == []
