"""R174 Listen opens the article's own page with ?listen=1 (no background load); R175 Free Golf Lessons 2:30 PM."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

IMG = '<img src="https://palmhillnews.vercel.app/assets/x.png" width="24" height="24" alt="">'
P = "https://palmhillnews.vercel.app/pages/"

def _a(href): return f'<a href="{href}" style="color:#3A6B1A;">{IMG}Listen</a>'

def test_listen_href():
    assert sr.listen_href(P + "a.html") == P + "a.html?listen=1"
    assert sr.listen_href(P + "a.html?listen=1") == P + "a.html?listen=1"
    assert sr.listen_href(P + "a.html?x=1") == P + "a.html?x=1&listen=1"
    assert sr.listen_href(P + "a.html#top") == P + "a.html?listen=1#top"

def test_apply_and_guard():
    html = "<p>" + _a(P + "2026-11-29-listen-golf-advisory-committee-report.html") + _a(P + "n.html?listen=1") + "</p>"
    assert sr.listen_link_problems("2026-12-06", html)
    fixed, n = sr.apply_listen_links(html)
    assert n == 1 and sr.listen_link_problems("2026-12-06", fixed) == []
    assert sr.listen_link_problems("2026-11-29", html) == []   # earlier issues are not re-judged
    assert sr.listen_link_problems("2026-12-06", "<p>no links</p>")

def test_block_has_no_background_load():
    src = (ROOT / "scripts" / "listen_inplace.html").read_text(encoding="utf-8")
    assert sr.listen_nav_source_problems(src) == []
    old = src.replace("</script>", "const f=document.createElement('iframe'); speechSynthesis.speak(1);</script>")
    hits = sr.listen_nav_source_problems(old)
    assert hits and "iframe" in hits[0]
    block = "<!-- ph-inplace-listen:start -->" + old + "<!-- ph-inplace-listen:end -->"
    assert sr.listen_link_problems("2026-12-06", _a(P + "a.html?listen=1") + block)

def test_r175_golf_time():
    ok = "<table><tr><td>x>Free Golf Lessons</td><td>Pro Shop</td></tr><tr><td>Sunday, Dec 6, 2026<span> • 2:30 PM</span></td></tr></table>"
    bad = ok.replace("2:30 PM", "3:00 PM")
    assert sr.golf_lessons_time_problems("2026-12-06", ok) == []
    hits = sr.golf_lessons_time_problems("2026-12-06", bad)
    assert hits and any("3:00 PM" in h for h in hits)
    assert sr.golf_lessons_time_problems("2026-12-13", bad) == []

if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f(); print("PASS", n)
