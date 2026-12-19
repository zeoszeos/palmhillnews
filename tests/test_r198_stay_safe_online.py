"""R198: Stay Safe Online section (Dec 20 launch), placement, intro, wording, permanent reference link, link block on copy pages."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr
import notice_page as np

CFG = dict(
    intro=sr.R198_INTRO_DEC20,
    heading="Stay Safe Online, Tip #1: Lock down your mobile phone number.",
    body="A scammer can ask your phone company to move your number to a phone they hold.",
    link_before="Members: every tip, with each carrier's instructions, is at ",
    link_text="palmhillcountryclub.net/stay-safe-online",
    link_after=" (sign in first).",
    url=sr.R198_URL,
)

def _bar(t):
    return ('<div class="canonical-section"><div class="section-title" style="background:#2D5016;color:#FFFFFF;">'
            f'<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">{t}</span></div></div>')

def _page(with_section=True, cfg=CFG):
    ref = ('<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 0 0;"><tr><td>'
           '<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">Residents Reference Guide</span>'
           'Helpful Webpages</div>' + sr.R198_REF_ANCHOR + "\n          " + sr.R198_REF_LINK + "</td></tr></table>")
    return _bar("Community Stories") + (sr.stay_safe_section(cfg) if with_section else "") + ref

def test_section_ok_on_dec20():
    assert sr.stay_safe_problems("2026-12-20", _page(), CFG) == []

def test_hidden_when_no_tip():
    assert sr.stay_safe_problems("2027-01-03", _page(with_section=False), None) == []
    assert sr.stay_safe_problems("2027-01-03", _page(), None)

def test_intro_not_after_launch_and_no_chuck():
    p = _page()
    assert any("launch intro" in h for h in sr.stay_safe_problems("2027-01-03", p, CFG))
    bad = dict(CFG, intro="Thanks to Chuck. " + CFG["intro"])
    assert any("Chuck" in h for h in sr.stay_safe_problems("2026-12-20", _page(cfg=bad), bad))

def test_reference_link_required_and_idempotent():
    p = _page().replace(sr.R198_REF_LINK, "")
    assert any("reference link" in h or "Helpful Webpages" in h for h in sr.stay_safe_problems("2026-12-20", p, CFG))
    once = sr.add_stay_safe_reference_link("<td>Helpful Webpages</div>" + sr.R198_REF_ANCHOR + "</td>")
    assert once.count(sr.R198_REF_LINK) == 1 and sr.add_stay_safe_reference_link(once) == once

def test_before_dec20_not_checked():
    assert sr.stay_safe_problems("2026-12-13", "", None) == []

def test_link_block_renders_clickable():
    html = np.render("S", "Sent", [("a", ("https://example.com/x.pdf", "Click to view"))])
    assert '<a href="https://example.com/x.pdf" style="color:#3A6B1A;">Click to view</a>' in html
