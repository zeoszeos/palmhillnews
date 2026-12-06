"""R186 HOPH Board deadline leads, R187 Mahjong cancellation, R188 Holiday Cruisers notice."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

HOPH = sr.R186_TITLE
CRUISERS = sr.R188_TITLE
MAHJONG = sr.R187_TITLE
CARD = sr.R166_TITLE


def _notices(titles):
    rows = []
    for title in titles:
        row = f'<td style="font-weight:bold;color:#333333;text-align:left;padding-right:10px;">{title}</td>'
        if title == HOPH:
            row += f'<div class="ph-notice-date">{sr.R186_DATE}</div>'
            row += (f'<div style="font-size:15px;color:#333333;margin-top:3px;">{sr.R186_BODY} '
                    f'<a href="https://palmhillnews.vercel.app/pages/{sr.R186_PAGE}" '
                    f'style="color:#3A6B1A;white-space:nowrap;">More →</a></div>')
        elif title == CRUISERS:
            row += f'<div class="ph-notice-date">{sr.R188_DATE}</div>'
            row += (f'<div style="font-size:15px;color:#333333;margin-top:3px;">{sr.R188_TEASER} '
                    f'<a href="https://palmhillnews.vercel.app/pages/{sr.R188_PAGE}" '
                    f'style="color:#3A6B1A;white-space:nowrap;">More →</a></div>')
        elif title == MAHJONG:
            row += f'<div class="ph-notice-date">{sr.R187_DATE}</div>'
            row += (f'<div style="font-size:15px;color:#333333;margin-top:3px;">{sr.R187_BODY} '
                    f'<a href="https://palmhillnews.vercel.app/pages/{sr.R187_PAGE}" '
                    f'style="color:#3A6B1A;white-space:nowrap;">More →</a></div>')
        elif title == CARD:
            row += (f'<div style="font-size:15px;color:#333333;margin-top:3px;">'
                    f'<a href="https://palmhillnews.vercel.app/pages/{sr.R166_PAGE}" '
                    f'style="color:#3A6B1A;white-space:nowrap;">More →</a></div>')
        else:
            row += '<div class="ph-notice-date">No date</div>'
        rows.append(row)
    return "Community Notices" + "".join(rows) + "Community Stories"


def _hoph_page(cover=False):
    body = (
        f"<h1>{HOPH}</h1><div class='ph-detail'>{sr.R186_DATE}</div>"
        f"<div class='ph-detail'>{sr.R186_BODY} {sr.R186_CANDIDATES}, and {sr.R186_ELECTION}.</div>"
        "<div class='ph-detail'>Thanks!</div><div class='ph-detail'>Tony</div>"
    )
    if cover:
        body = "<div class='ph-detail'>Hi Steve, Could you add this under Community Notices?</div>" + body
    return body


def _mahjong_page():
    return (f"<h1>{MAHJONG}</h1><div class='ph-detail'>{sr.R187_BODY}</div>"
            f"<div class='ph-detail'>{sr.R187_SIG}</div>")


def _cruisers_page(tel=True, invent_dec7=False, qmarks=False):
    phone = (f'<a href="tel:+14076176790">{sr.R188_PHONE}</a>' if tel else sr.R188_PHONE)
    extra = " December 7" if invent_dec7 else ""
    marks = " ????" if qmarks else ""
    return (
        f"<h1>{CRUISERS}</h1>"
        "<div class='ph-detail'>Hoping that you can help out the community on Monday morning "
        "when we have two busses loading up everyone who will be departing on the Jewell of the Seas from Tampa.</div>"
        f"<div class='ph-detail'>no luggage handling involved!{marks}</div>"
        "<div class='ph-detail'>When we return on December 16th, we are asking for volunteers.</div>"
        f"<div class='ph-detail'>Please call Tony Ciaramitaro at {phone}.{extra}</div>"
    )


def _all_pages():
    return _hoph_page(), _mahjong_page(), _cruisers_page()


def test_r186_lead_passes():
    html = _notices([HOPH, CRUISERS, MAHJONG, CARD, "Recycling"])
    assert sr.hoph_notice_lead_problems("2026-12-06", html, _hoph_page()) == []


def test_r186_wrong_first_fails():
    html = _notices([CARD, HOPH])
    hits = sr.hoph_notice_lead_problems("2026-12-06", html, _hoph_page(), label="preview")
    assert hits and any("first Community Notice" in h for h in hits)


def test_r186_cover_note_fails():
    html = _notices([HOPH, CRUISERS, MAHJONG])
    hits = sr.hoph_notice_lead_problems("2026-12-06", html, _hoph_page(cover=True))
    assert hits and any("cover note" in h for h in hits)


def test_r166_still_in_section_when_not_first():
    html = _notices([HOPH, CRUISERS, MAHJONG, CARD, "Recycling"])
    page = (
        '<h1>Must drop off your holiday cards by Friday, December 18th</h1>'
        '<div class="ph-row"><div class="ph-detail">'
        'They have volunteered to collect and hand-deliver them this Hanukkah and Christmas. '
        'Drop it in the Holiday Card box in either clubhouse. '
        'Hanukkah cards by Friday, December 18th. Christmas cards by Friday, December 18th. '
        'Bill Bender, Kate Wesolowski and Mike Okash'
        '</div></div>'
    )
    assert sr.holiday_card_lead_problems("2026-12-06", html, page) == []


def test_r187_passes():
    html = _notices([HOPH, CRUISERS, MAHJONG, CARD])
    assert sr.mahjong_notice_problems("2026-12-06", html, _mahjong_page()) == []


def test_r187_missing_fails():
    html = _notices([HOPH, CRUISERS, CARD])
    hits = sr.mahjong_notice_problems("2026-12-06", html, _mahjong_page())
    assert hits and any("missing" in h for h in hits)


def test_r188_passes():
    html = _notices([HOPH, CRUISERS, MAHJONG, CARD])
    assert sr.cruisers_notice_problems("2026-12-06", html, _cruisers_page()) == []


def test_r188_phone_in_teaser_fails():
    html = _notices([HOPH, CRUISERS, MAHJONG])
    # inject the phone into the Cruisers teaser row
    html = html.replace(sr.R188_TEASER, sr.R188_TEASER + " call 407-617-6790")
    hits = sr.cruisers_notice_problems("2026-12-06", html, _cruisers_page())
    assert hits and any("must not include" in h for h in hits)


def test_r188_no_tel_fails():
    html = _notices([HOPH, CRUISERS, MAHJONG])
    hits = sr.cruisers_notice_problems("2026-12-06", html, _cruisers_page(tel=False))
    assert hits and any("tel:" in h for h in hits)


def test_r188_invented_dec7_fails():
    html = _notices([HOPH, CRUISERS, MAHJONG])
    hits = sr.cruisers_notice_problems("2026-12-06", html, _cruisers_page(invent_dec7=True))
    assert hits and any("December 7" in h for h in hits)


def test_r188_qmarks_fail():
    html = _notices([HOPH, CRUISERS, MAHJONG])
    hits = sr.cruisers_notice_problems("2026-12-06", html, _cruisers_page(qmarks=True))
    assert hits and any("????" in h for h in hits)
