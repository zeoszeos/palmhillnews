"""R157: a flagged President's Message reprint shows the FULL archived text on the Dec 6 main page, with a small quiet italic Reprint note
that credits the December 2026 Palm Hill Link (absolute link), exempt from R18; the R156 teaser path still works when no flag is set."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

CFG = dict(page="2026-10-10-henry-klain-presidents-message-october.html",
           listen="2026-10-10-listen-henry-klain-presidents-message-october.html",
           archive="pages/archive/presidents-message.html", date_iso="2026-10-10",
           teaser_fragments=["On September 30th, the Board", "unanimously adopted the following motion to establish a Land Advisory Team"],
           reprint=dict(label="Reprint", link_text=sr.R157_LINK_TEXT, link_url=sr.R157_LINK_URL, approved="Steven, Dec 2 2026, voice"))
B = sr.R156_BASE


def _page(read=None, arch=None):
    return ('<div class="canonical-section"><div><span>' + sr.R156_SECTION + '</span></div><table><tr><td>'
            '<table><tr><td style="font-weight:bold">President&#x27;s Message</td><td>'
            f'<a href="{B + CFG["listen"]}?listen=1" style="x"><img src="https://palmhillnews.vercel.app/assets/images/phnews/2026-10-04/speaker-read-aloud-green-gold-512-v3.png" width="24">Listen</a></td></tr></table>'
            '<div style="font-size:14px;color:#666666;margin-top:2px;">Saturday, Oct 10, 2026</div>'
            '<div style="font-size:15px;color:#333333;margin-top:3px;">seed teaser</div>'
            f'<div><a href="{read or B + CFG["page"]}" style="x">Read Full Message \u2192</a> <a href="{arch or "https://palmhillnews.vercel.app/" + CFG["archive"]}" style="x">President\'s Message Archives \u2192</a></div>'
            '<div>Source: Henry Klain, Board President</div></td></tr></table></div><div class="canonical-section">next')


def _ok():
    return sr.apply_president_summary(_page(), CFG)


def _problems(h, cfg=CFG):
    return sr.dec6_president_summary_problems("2026-12-06", h, cfg, ROOT)


def test_reprint_page_passes_full_text_and_label():
    h = _ok()
    assert _problems(h) == [], _problems(h)
    assert sr.dec6_president_reprint_problems("2026-12-06", h, CFG, ROOT) == []
    assert 'class="ph-reprint-note"' in h and sr.LISTEN_ICON_URL in h and "512-v3" not in h
    assert len(sr._r156_norm(sr.r157_body_html(CFG, ROOT)).split()) == 561  # 555-word body + 6-word sign-off
    assert h.count("<li") == 9 and "Motion to Establish a Land Advisory Team" in h


def test_send_style_attr_sections_pass():
    h = _ok().replace('<div class="canonical-section">', '<div class="canonical-section" style="background-color:#FBFDF9;">')
    assert _problems(h) == []


def test_truncated_text_fails():
    h = _ok().replace("Let us give this initiative the attention it deserves", "Let us")
    assert any("word for word" in x for x in _problems(h))
    h = re.sub(r"<li[^>]*>.*?</li>", "", _ok(), count=1, flags=re.S)
    assert any("9 list items" in x or "word for word" in x for x in _problems(h))


def test_label_must_be_small_quiet_italic():
    h = _ok()
    for bad in (h.replace("font-size:14px;font-style:italic;color:#666666", "font-size:19px;font-style:italic;color:#666666"),
                h.replace("font-style:italic;", ""),
                h.replace("font-style:italic;color:#666666", "font-style:italic;color:#BBBBBB"),
                h.replace("font-style:italic;color:#666666", "font-style:italic;font-weight:bold;color:#666666"),
                h.replace("font-style:italic;color:#666666", "font-style:italic;background:#2D5016;color:#666666")):
        assert _problems(bad), bad[:0]
    heading = h.replace('<div class="ph-reprint-note" style="', '<h2 class="ph-reprint-note" style="').replace("</a></div><div", "</a></h2><div", 1)
    assert any("heading" in x or "Reprint note" in x for x in _problems(heading))


def test_label_must_sit_above_date_line_and_be_single():
    h = _ok()
    note = re.search(r'<div class="ph-reprint-note".*?</div>', h, re.S).group(0)
    moved = h.replace(note, "").replace("</div></td></tr></table></div><div class=\"canonical-section\">next", note + "</div></td></tr></table></div><div class=\"canonical-section\">next")
    assert any("order" in x or "Reprint note" in x for x in _problems(moved))
    assert any("exactly one Reprint note" in x for x in _problems(h.replace(note, note + note)))


def test_link_credit_must_be_absolute_december_link():
    h = _ok()
    assert any("absolute" in x for x in _problems(h.replace(sr.R157_LINK_URL, "link/Link-2026-12.pdf")))
    bad = dict(CFG, reprint=dict(CFG["reprint"], link_url="https://palmhillnews.vercel.app/pages/archive/link/Link-2026-11.pdf"))
    assert any("reprint link must be" in x for x in _problems(h, bad))


def test_flag_needs_approval_note():
    bad = dict(CFG, reprint=dict(CFG["reprint"], approved=""))
    assert any("approved" in x for x in _problems(_ok(), bad))


def test_without_flag_full_text_is_not_allowed_and_teaser_path_unchanged():
    cfg = {k: v for k, v in CFG.items() if k != "reprint"}
    h = sr.apply_president_summary(_page(), cfg)
    assert _problems(h, cfg) == [] and "ph-reprint" not in h
    full = _ok()  # full text on a page whose config has no reprint flag: the R156 teaser guard rejects it
    assert any("teaser" in x for x in _problems(full, cfg))


def test_archive_cross_link_is_builder_made():
    items = __import__("json").loads((ROOT / "archive/archive-items.json").read_text(encoding="utf-8"))["sections"]["presidents-message"]["items"]
    ent = [i for i in items if i["page"] == CFG["page"]][0]
    assert ent["source"] == "Email from Henry Klain, Oct 10, 2026" and ent["also_in"] == {"label": sr.R157_LINK_TEXT, "url": sr.R157_LINK_URL}
    t = (ROOT / CFG["archive"]).read_text(encoding="utf-8")
    assert re.search(r"Source: Email from Henry Klain, Oct 10, 2026(?:&nbsp;){2} Also published in the <a href=\"" + re.escape(sr.R157_LINK_URL), t)


def test_redirect_served_link_pdf_is_not_a_missing_page_target():
    import check_preview_send_stamp as cp
    ok = f'<a href="{sr.R157_LINK_URL}">x</a>'
    assert cp.missing_page_targets(ok, ROOT) == []
    assert cp.missing_page_targets('<a href="https://palmhillnews.vercel.app/pages/archive/link/Link-2099-01.pdf">x</a>', ROOT)


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f(); print("PASS", n)
