"""Dec 13, 2026 Community Story staging (R45/R83/R84/R159).

Palm Hill Bandits, By Dawn's Early Light, by Susan Kerr, Palm Hill Link June 2026
(Issue 4, 50th Year), cover plus pages 2 and 4. Steven pick Dec 4, 2026, voice:
prepare this story for next week's (Dec 13) Community Stories section; do not
merge or publish.

Full length, verbatim from builder/dec13/data/community-story-palm-hill-bandits.json,
checked against pdftotext -layout of Link-2026-06.pdf
(link-2026-06-p2-p4-raw.txt). Cover photo from the PDF's embedded cover JPEG,
cropped and with print overlays removed (R84). A separate small
group photo is recorded in main_photo for the main-page card (R145;
Steven, Dec 4, 2026 11:17 AM ET, voice). Story + listen pages from the
Marge Taylor shell. Printed byline 'By Susan Kerr' and kicker 'Cover Photo'
follow the Katra Peck (Nov 1) pattern.

Usage: python3 builder/dec13/stage_dec13_content.py [--story-only]
"""
import json, re, html, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "builder/dec13/data"
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as _sr
import page_listen as _pl

def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def prepare_src(raw: str) -> str:
    # Keep a real hyphen when a word was broken after it at a line end (end-\nof-year).
    raw = re.sub(r"-\n\s*", "-", raw)
    raw = re.sub(r"PALM HILL LINK\s+JUNE, 2026\s+S", " ", raw)
    raw = re.sub(r"continued on page 4", " ", raw, flags=re.I)
    return norm(raw)


def stage_story():
    story = json.load(open(D / "community-story-palm-hill-bandits.json", encoding="utf-8"))
    _raw = (D / "link-2026-06-p2-p4-raw.txt").read_text(encoding="utf-8")
    SRC = prepare_src(_raw)

    def verbatim(p):
        t = norm(p)
        return t in SRC or t[1:] in SRC or all(
            x in SRC or x[1:] in SRC for x in re.split(r"(?<=[.!?])\s+", t) if x
        )

    for i, p in enumerate(story["paragraphs"]):
        assert verbatim(p), ("R83: story not verbatim", i, p[:80])
    # Printed title is split across two lines on page 2.
    assert "PALM HILL BANDITS, BY DAWN" in _raw and "EARLY LIGHT" in _raw, "printed title missing from the Link text layer"
    assert story["title_print"] in prepare_src(_raw), "printed title missing after line join"
    assert story["byline"] in _raw, "printed byline missing from the Link text layer"
    assert any(p.startswith(story["teaser_candidate"]) or story["teaser_candidate"] in p
               for p in story["paragraphs"]), "R18: teaser must come from a story paragraph"
    assert story["credit_line"] == "First published in the Palm Hill Link, June 2026"
    assert story["byline"] == "By Susan Kerr"
    assert story["kicker"] == "Cover Photo"
    assert story["date_iso"] == "2026-06-01", "R83: date line is the 1st of the Link issue month"
    assert story["teaser_candidate"].startswith("Since the early 1970s"), \
        "Steven 11:17 AM ET: email intro is the page-4 opening, not On the Cover"
    _mp = story.get("main_photo") or {}
    assert _mp.get("src") and _mp.get("alt") and _mp.get("by") and _mp.get("tile") \
        and int(_mp.get("w") or 0) > 0 and int(_mp.get("h") or 0) > 0, \
        "R145: main_photo must record src, w, h, alt, which tile, and who/when"
    assert _mp["src"].startswith("https://palmhillnews.vercel.app/assets/"), \
        "R145: main_photo src must be an absolute palmhillnews URL"
    assert _mp["src"] != story["photo"]["src"], \
        "R145: the main-page card must use the small crop, not the full cover"
    assert _mp["alt"] == story["title"], "R145: main-page alt text is the story headline"
    _mpf = ROOT / "public" / _mp["src"].split("vercel.app/", 1)[1]
    assert _mpf.exists(), f"R145: main_photo file is missing from public/: {_mpf.name}"
    LIVE, LST = story["live_page_planned"], story["listen_page"]
    _ph = story["photo"]

    def _page(T):
        h = html.escape(story["title"])
        _k = story.get("kicker")
        _by = story.get("byline")
        cap = (_ph.get("caption") or "").strip()
        cap_html = f"<figcaption>{html.escape(cap)}</figcaption>" if cap else ""
        _top = (
            f'<figure><img src="{_ph["src"]}" width="{_ph["w"]}" height="{_ph["h"]}" '
            f'alt="{html.escape(_ph["alt"])}">{cap_html}</figure>\n'
        )
        _pf = ROOT / "public" / _ph["src"].split("vercel.app/", 1)[1]
        assert _ph["src"].startswith("https://palmhillnews.vercel.app/assets/") and _ph["alt"].strip() and _pf.exists(), \
            "R84: story photo needs an absolute URL, alt text and the file in public/"
        byline_html = '<p class="byline">'
        if _k:
            byline_html += html.escape(_k) + "<br>"
        byline_html += html.escape(_by) + "</p>\n"
        _src = f'<p class="source">{html.escape(story["credit_line"])}</p>'
        main = (
            f"<main>{byline_html}{_top}<article>\n"
            + "\n".join(f"<p>{html.escape(p, quote=False)}</p>" for p in story["paragraphs"])
            + f"\n</article>\n{_src}\n</main>"
        )
        out = re.sub(r"<title>Listen: .*?</title>", f"<title>Listen: {h} — Palm Hill Community Stories</title>", T, count=1)
        out = re.sub(r"<title>(?!Listen: ).*?</title>", f"<title>{h} — Palm Hill Community Stories</title>", out, count=1)
        out = re.sub(r"<h1>.*?</h1>", f"<h1>{h}</h1>", out, count=1)
        out = re.sub(r"<main>[\s\S]*?</main>", lambda m: main, out, count=1)
        out = (out.replace("2026-09-listen-marge-taylor-story.html", LST)
                  .replace("2026-09-marge-taylor-love-of-the-game.html", LIVE)
                  .replace("Sep 1, 2026", story["date_line"])
                  .replace("September 1, 2026", story["date_long"]))
        assert "Marge" not in out and "<article>" in out
        assert not re.search(r"\b(test|review|dry run)\b", out.split("<main>")[1].split("</main>")[0], re.I), \
            "R83: test/review text in story"
        _sr.assert_no_link_name(out, LIVE, credit_line=story["credit_line"])  # R52 + R83 credit-line exception
        assert out.count("<figure>") == 1
        assert _top.split(">")[0] in out.split("<article>")[0], "R84: cover photo must sit above the article"
        return _pl.upgrade(_pl.add(out))  # R76/R85d: add/keep the v2 Listen block

    for f, t in {LIVE: "pages/2026-09-marge-taylor-love-of-the-game.html",
                 LST: "pages/2026-09-listen-marge-taylor-story.html"}.items():
        (ROOT / "pages" / f).write_text(_page((ROOT / t).read_text(encoding="utf-8")), encoding="utf-8")
        print("wrote pages/" + f)


if __name__ == "__main__" and (len(sys.argv) == 1 or "--story-only" in sys.argv):
    stage_story()
