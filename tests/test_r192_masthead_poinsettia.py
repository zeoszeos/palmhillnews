"""R192: Dec 13+ masthead sides are one poinsettia and a pixel-exact horizontal mirror PNG."""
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
BANNER = f'<table><tr><td class="header-palm-cell">{PALM}</td><td>title</td><td class="header-palm-cell">{PALM_FLIP}</td></tr></table>'


def test_apply_uses_two_files_and_drops_css_flip():
    out = sr.apply_masthead_poinsettias(BANNER)
    assert out.count(sr.MASTHEAD_POINSETTIA_LEFT) == 1
    assert out.count(sr.MASTHEAD_POINSETTIA_RIGHT) == 1
    assert "scaleX" not in out and "transform" not in out
    assert sr.MASTHEAD_PALM_FILE not in out
    assert sr.masthead_poinsettia_problems(out, "2026-12-13") == []
    assert sr.apply_masthead_poinsettias(out) == out


def test_right_tag_is_the_mirror_file():
    out = sr.apply_masthead_poinsettias(BANNER)
    imgs = sr._masthead_side_imgs(out)
    assert imgs[0].count(sr.MASTHEAD_POINSETTIA_LEFT) == 1
    assert sr.MASTHEAD_POINSETTIA_RIGHT in imgs[1]
    assert sr.MASTHEAD_POINSETTIA_LEFT not in imgs[1]


def test_earlier_issue_keeps_palms():
    assert sr.masthead_poinsettia_problems(BANNER, "2026-12-06") == []
    swapped = sr.apply_masthead_poinsettias(BANNER)
    problems = sr.masthead_poinsettia_problems(swapped, "2026-12-06")
    assert problems and any("before Dec 13" in p for p in problems)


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
    assert sr.masthead_poinsettia_repo_problems(ROOT) == []


def test_archived_dec6_preview_still_has_palms():
    html = (ROOT / "pages/previews/2026-12-06/PHNEWS-2026-12-06-preview.html").read_text(encoding="utf-8")
    assert sr.masthead_poinsettia_problems(html, "2026-12-06") == []
    assert sr.MASTHEAD_PALM_FILE in html and "poinsettia" not in html
