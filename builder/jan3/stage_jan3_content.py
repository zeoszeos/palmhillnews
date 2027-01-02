"""Dec 27, 2026 content staging (R45/R83/R84).
Community Story (Steven, Jan 1, 2027 10:41 PM ET: 'Volunteers Are the Spirit of Palm Hill', Susan Kerr,
February 2026 Link p. 9, for the Jan 3 issue). Verbatim from builder/jan3/data/community-story-volunteers-are-the-spirit.json,
checked against pdftotext -layout of Link-2026-02.pdf (link-2026-02-p9-raw.txt). The page prints no story photo (no PDF image used); earlier text:
embedded image (public/assets/images/phnews/2026-04/), with the printed caption. Story + listen pages from the
Marge Taylor shell, same as Dec 6/Dec 13. Never invents content.
Usage: python3 builder/jan3/stage_jan3_content.py
"""
import json, re, html, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "builder/jan3/data"
sys.path.insert(0, str(ROOT / "scripts")); import style_rules as _sr
import page_listen as _pl

def norm(t):
    return re.sub(r"\s+", " ", t).strip()

def _photo_figures(story):
    parts = []
    for ph in story.get("photos") or []:
        cap = (ph.get("caption") or "").strip()
        cap_html = f'<figcaption>{html.escape(cap)}</figcaption>' if cap else ""
        parts.append(f'<figure><img src="{ph["src"]}" width="{ph["w"]}" height="{ph["h"]}" alt="{html.escape(ph["alt"])}">{cap_html}</figure>')
        _pf = ROOT / "public" / ph["src"].split("vercel.app/", 1)[1]
        assert ph["src"].startswith("https://palmhillnews.vercel.app/assets/") and ph["alt"].strip() and _pf.exists(), \
            "R84: story photo needs an absolute URL, alt text and the file in public/"
    return ("\n".join(parts) + "\n") if parts else ""

def stage_story():
    story = json.load(open(D / "community-story-volunteers-are-the-spirit.json", encoding="utf-8"))
    _raw = (D / "link-2026-02-p9-raw.txt").read_text(encoding="utf-8")
    
    SRC = norm(_raw)
    SRC_DROPCAP = norm(_raw).replace("T he open letter", "The open letter", 1).replace("up-to- date", "up-to-date", 1)  # drop cap T; line-end hyphen

    def verbatim(p):
        t = norm(p)
        return any(t in s for s in (SRC, SRC_DROPCAP)) or all(x in SRC or x in SRC_DROPCAP for x in re.split(r"(?<=[.!?][\u201d\"])\s+|(?<=[.!?])\s+", t) if x)

    for i, p in enumerate(story["paragraphs"]):
        assert verbatim(p), ("R83: story not verbatim", i, p[:80])
    assert story["title_print"] in _raw, "printed title missing from the Link text layer"
    assert norm(story["byline"]) in SRC, "byline not verbatim"
    for ph in story["photos"]:
        assert verbatim(ph.get("caption") or ""), "caption not verbatim"
    assert any(p.startswith(story["teaser_candidate"]) for p in story["paragraphs"]), "R18: teaser must open a story paragraph"
    assert story["credit_line"] == "First published in the Palm Hill Link, February 2026"
    LIVE, LST = story["live_page_planned"], story["listen_page"]

    def _page(T):
        h = html.escape(story["title"])
        _src = f'<p class="source">{html.escape(story["credit_line"])}</p>'
        main = ("<main>" + f'<p class="byline">{html.escape(story["byline"])}</p>\n' + _photo_figures(story) + "<article>\n"
                + "\n".join(f"<p>{html.escape(p, quote=False)}</p>" for p in story["paragraphs"])
                + f"\n</article>\n{_src}\n</main>")
        out = re.sub(r"<title>Listen: .*?</title>", f"<title>Listen: {h} — Palm Hill Community Stories</title>", T, count=1)
        out = re.sub(r"<title>(?!Listen: ).*?</title>", f"<title>{h} — Palm Hill Community Stories</title>", out, count=1)
        out = re.sub(r"<h1>.*?</h1>", f"<h1>{h}</h1>", out, count=1)
        out = re.sub(r"<main>[\s\S]*?</main>", lambda m: main, out, count=1)
        out = (out.replace("2026-09-listen-marge-taylor-story.html", LST)
                  .replace("2026-09-marge-taylor-love-of-the-game.html", LIVE)
                  .replace("Sep 1, 2026", story["date_line"])
                  .replace("September 1, 2026", story["date_long"]))
        assert "Marge" not in out and "<article>" in out
        assert not re.search(r"\b(test|review|dry run)\b", out.split("<main>")[1].split("</main>")[0], re.I), "R83: test/review text in story"
        _sr.assert_no_link_name(out, LIVE, credit_line=story["credit_line"])  # R52 + R83 credit-line exception
        assert out.count("<figure>") == len(story.get("photos") or [])
        return _pl.upgrade(_pl.add(out))  # R76/R85d: v2 Listen block

    for f, t in {LIVE: "pages/2026-09-marge-taylor-love-of-the-game.html",
                 LST: "pages/2026-09-listen-marge-taylor-story.html"}.items():
        (ROOT / "pages" / f).write_text(_page((ROOT / t).read_text(encoding="utf-8")), encoding="utf-8")
        print("wrote pages/" + f)

if __name__ == "__main__":
    stage_story()
