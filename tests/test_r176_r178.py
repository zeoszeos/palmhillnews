"""R176 president headline, R177 Fireside Chat at end of notices, R178 Story of the Month thumbnail."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

HEAD = sr.R176_HEADLINE
SEC = (
    '<div class="canonical-section"><div><span>From the Board President</span></div>'
    '<table><tr><td style="font-weight:bold">President&#x27;s Message</td></tr></table>'
    'BODY</td></tr></table></div><div class="canonical-section">next'
)
CFG = dict(reprint=dict(headline=HEAD, lead_only=True, approved="Steven, Dec 5 2026, voice",
                        label="Reprint", link_text=sr.R157_LINK_TEXT, link_url=sr.R157_LINK_URL))


def _pres(inner):
    return SEC.replace("BODY", inner)


def test_r176_headline_bold_passes():
    html = _pres(sr.r176_headline_html(CFG) + '<div class="ph-reprint-body">lead</div>')
    assert sr.dec6_president_headline_problems("2026-12-06", html, CFG) == []


def test_r176_not_bold_fails():
    bad = sr.r176_headline_html(CFG).replace("font-weight:bold", "font-weight:normal")
    hits = sr.dec6_president_headline_problems("2026-12-06", _pres(bad), CFG)
    assert hits and any("bold" in h for h in hits)


def test_r176_reprint_line_fails():
    inner = sr.r176_headline_html(CFG) + sr.r157_note_html(CFG)
    hits = sr.dec6_president_headline_problems("2026-12-06", _pres(inner), CFG)
    assert hits and any("Reprint" in h for h in hits)


def test_r176_wrong_text_fails():
    inner = sr.r176_headline_html(CFG).replace("Initiative", "Plan")
    hits = sr.dec6_president_headline_problems("2026-12-06", _pres(inner), CFG)
    assert hits


def _notices(*titles, letters=False, standalone=False):
    rows = []
    for t in titles:
        extra = ""
        if t == "Fireside Chat":
            extra = (
                f'<a href="{sr.R177_URL}?listen=1">Listen</a>'
                f'<a href="{sr.R177_URL}">More →</a>'
            )
        rows.append(
            f'<td style="font-weight:bold;color:#333333;text-align:left;padding-right:8px;">{t}</td>{extra}'
        )
    html = "Community Notices" + "".join(rows) + "Community Stories"
    if letters:
        html += '<span style="x">Letters</span>Fireside Chat'
    if standalone:
        html += '<div class="section-title"><span>Fireside Chat</span></div>'
    html += "Did You Know?"
    return html


def test_r177_last_notice_passes():
    html = _notices("Recycling", "Fireside Chat")
    assert sr.fireside_chat_notice_problems("2026-12-06", html) == []


def test_r177_not_last_fails():
    hits = sr.fireside_chat_notice_problems("2026-12-06", _notices("Fireside Chat", "Recycling"))
    assert hits and any("last" in h for h in hits)


def test_r177_letters_fails():
    hits = sr.fireside_chat_notice_problems("2026-12-06", _notices("Fireside Chat", letters=True))
    assert hits and any("Letters" in h for h in hits)


def test_r177_standalone_fails():
    hits = sr.fireside_chat_notice_problems("2026-12-06", _notices("Fireside Chat", standalone=True))
    assert hits and any("own section" in h for h in hits)


THUMB = dict(
    src=sr.R178_THUMB_SRC, w=168, h=259, display_w=100,
    alt="Carolyn Hooper standing beside a Wheel of Fortune backdrop in a yellow floral dress and a sash.",
)


def _story(card_img, page_imgs, width=100):
    card = (
        "Community Stories"
        f'<img src="{card_img}" width="{width}" height="154" alt="{THUMB["alt"]}">'
        "From the Board President"
    )
    page = "".join(f'<img src="{u}" width="144" height="259" alt="x">' for u in page_imgs)
    return card, page


def test_r178_thumbnail_passes():
    card, page = _story(sr.R178_THUMB_SRC, [sr.R178_BATON_SRC, sr.R178_THUMB_SRC], 100)
    assert sr.story_of_the_month_thumbnail_problems("2026-12-06", card, story_page_html=page, thumbnail=THUMB) == []


def test_r178_too_wide_fails():
    card, page = _story(sr.R178_THUMB_SRC, [sr.R178_BATON_SRC, sr.R178_THUMB_SRC], 280)
    hits = sr.story_of_the_month_thumbnail_problems("2026-12-06", card, story_page_html=page, thumbnail=THUMB)
    assert hits and any("width" in h for h in hits)


def test_r178_article_missing_photo_fails():
    card, page = _story(sr.R178_THUMB_SRC, [sr.R178_THUMB_SRC], 100)
    hits = sr.story_of_the_month_thumbnail_problems("2026-12-06", card, story_page_html=page, thumbnail=THUMB)
    assert hits and any("baton" in h for h in hits)


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
