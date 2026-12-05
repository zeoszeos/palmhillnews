"""R156: Dec 6 main page shows Henry Klain's Oct 10 President's Message as a summary linking the October 2026 archive entry."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

CFG = dict(page="2026-10-10-henry-klain-presidents-message-october.html",
           listen="2026-10-10-listen-henry-klain-presidents-message-october.html",
           archive="pages/archive/presidents-message.html", date_iso="2026-10-10",
           teaser_fragments=["On September 30th, the Board", "unanimously adopted the following motion to establish a Land Advisory Team"])
B = sr.R156_BASE


def _page(teaser=None, listen=None, read=None, arch=None, icon=None):
    teaser = teaser if teaser is not None else sr.r156_teaser(CFG)
    return ('<div class="canonical-section"><div><span>' + sr.R156_SECTION + '</span></div><table><tr><td>'
            '<table><tr><td style="font-weight:bold">President&#x27;s Message</td><td>'
            f'<a href="{listen or B + CFG["listen"] + "?listen=1"}" style="x"><img src="{icon or "https://palmhillnews.vercel.app/assets/images/phnews/2026-10-04/speaker-read-aloud-green-gold-512-v3.png"}" width="24">Listen</a></td></tr></table>'
            '<div style="font-size:14px;color:#666666;margin-top:2px;">Saturday, Oct 10, 2026</div>'
            f'<div style="font-size:15px;color:#333333;margin-top:3px;">{teaser}</div>'
            f'<div><a href="{read or B + CFG["page"]}" style="x">Read Full Message \u2192</a> <a href="{arch or "https://palmhillnews.vercel.app/" + CFG["archive"]}" style="x">President\'s Message Archives \u2192</a></div>'
            '<div>Source: Henry Klain, Board President</div></td></tr></table></div><div class="canonical-section">next')


def test_applied_page_passes():
    h = sr.apply_president_summary(_page(teaser="old teaser text here"), CFG)
    assert sr.LISTEN_ICON_URL in h and "512-v3" not in h
    assert sr.dec6_president_summary_problems("2026-12-06", h, CFG, ROOT) == []


def test_non_verbatim_teaser_fails():
    cfg = dict(CFG, teaser_fragments=["On September 30th, the Board", "formed a Land Advisory Team to study buying the land"])
    h = sr.apply_president_summary(_page(), cfg)
    hits = sr.dec6_president_summary_problems("2026-12-06", h, cfg, ROOT)
    assert any("not verbatim" in x for x in hits)


def test_wrong_or_relative_link_fails():
    h = sr.apply_president_summary(_page(read="pages/" + CFG["page"]), CFG)
    assert any("Read Full Message link" in x for x in sr.dec6_president_summary_problems("2026-12-06", h, CFG, ROOT))
    h = sr.apply_president_summary(_page(arch=B + "archive/shareholders-report.html"), CFG)
    assert any("Archives link" in x for x in sr.dec6_president_summary_problems("2026-12-06", h, CFG, ROOT))


def test_send_style_attr_sections_pass():
    h = sr.apply_president_summary(_page(), CFG).replace('<div class="canonical-section">', '<div class="canonical-section" style="background-color:#FBFDF9;">')
    assert sr.dec6_president_summary_problems("2026-12-06", h, CFG, ROOT) == []


def test_missing_section_fails_and_earlier_issue_skipped():
    assert sr.dec6_president_summary_problems("2026-12-06", "<html></html>", CFG, ROOT)
    assert sr.dec6_president_summary_problems("2026-11-29", "<html></html>", CFG, ROOT) == []


def test_teaser_too_long_fails():
    cfg = dict(CFG, teaser_fragments=["On September 30th, the Board accepted that advice and unanimously adopted the following motion to establish a Land Advisory Team"] )
    long_cfg = dict(CFG, teaser_fragments=cfg["teaser_fragments"] + ["to research and evaluate Palm Hill's potential purchase of the land currently leased from John S. Taylor Properties LLC"])
    h = sr.apply_president_summary(_page(), long_cfg)
    assert any("max 135" in x for x in sr.dec6_president_summary_problems("2026-12-06", h, long_cfg, ROOT))


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f(); print("PASS", n)
