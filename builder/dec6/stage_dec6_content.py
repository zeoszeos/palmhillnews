"""Dec 6, 2026 content staging (R73/R88/R126/R45/R83/R84).
1) Did You Know: Holiday decorations, official Rules & Regulations September 30, 2026, Section XI.H.2,
   verbatim from builder/dec6/data/rules-2026-09-30-section-xi-h2.txt (pdftotext of the club PDF).
   Steven pick Nov 30, 2026 7:20 AM ET, chat: "1 is great timing thx".
   Same R126 shape as Nov 15/Nov 22 (summary intro, highlights, official regulation once, Rules PDF link).
   No contributor closing note (this pick is from the official PDF, not a Dave Bates email).
   Byline is the issuing body on the PDF cover: Home Owners of Palm Hill, Inc.
2) Community Story (R45/R83/R84; Steven Nov 30, 2026 7:28 AM ET, chat: "Yes please"):
   'Story of the Month: Carolyn Hooper, Still Serving', Palm Hill Link December 2026, page 13,
   written by Brenda Sagitis as told by Carolyn Hooper. Full length, verbatim from
   builder/dec6/data/community-story-carolyn-hooper.json, checked against pdftotext -layout of
   Link-2026-12.pdf (link-2026-12-p13-raw.txt) and the page image. The two portrait photos are
   the JPEGs embedded on that page. Story + listen pages from the Marge Taylor shell (R84 photos
   at the top; the printed 'Written by…' line is the last paragraph, not an invented byline).
   This pick replaces the earlier Nov 30 6:58 AM ET story omit.
3) Runs builder/core/stage_check.py for 2026-12-06 (FOUND / MISSING / STALE) unless --story-only
   or --dyk-only. Never invents content.
Usage: python3 builder/dec6/stage_dec6_content.py [--story-only] [--dyk-only]
"""
import json, re, html, pathlib, runpy, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "builder/dec6/data"
sys.path.insert(0, str(ROOT / "scripts")); import style_rules as _sr
import page_listen as _pl

def norm(t):
    return re.sub(r"\s+", " ", t).strip()

def fix_lig(t):
    # PDF text layer encodes the ffi ligature in "office" as of + U+00CF + ce
    return t.replace("ofÏce", "office").replace("OfÏce", "Office")

def stage_dyk():
    DN = json.load(open(D / "dyk-holiday-decorations.json", encoding="utf-8"))
    RULES = norm((D / "rules-2026-09-30-section-xi-h2.txt").read_text(encoding="utf-8"))
    _TPL = (ROOT / "pages/2026-10-25-did-you-know-assessments-due-to-the-corporation.html").read_text(encoding="utf-8")
    for it in DN["items"]:
        assert _sr.dyk_new_item_teaser_ok(it), ("R39: main teaser must be verbatim body sentences", it["id"])
        for _l, _t in it["rule_items"]:
            assert norm(_t) in RULES, ("R39: rule text not verbatim from the Rules PDF", _l)
        assert not it.get("closing_note"), "this DYK has no contributor closing note"
        ps, _note = _sr.rules_dyk_r126_parts(it)
        t = "Did You Know? " + it["title_display"]
        out = re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(t)} — Palm Hill Country Club</title>", _TPL, count=1)
        out = re.sub(r'(<h1 class="ph-section" style="margin:0">).*?(</h1>)', lambda m: m.group(1) + html.escape(t) + m.group(2), out, count=1)
        out = re.sub(r'<div class="content-card">[\s\S]*?</div>\n', lambda m: f'<div class="content-card">{ps}</div>\n', out, count=1)
        if it.get("rule_pdf_label"):
            out = re.sub(
                r'(<p class="dyk-rules-link"[^>]*><a href="[^"]+"[^>]*>)[^<]*(</a></p>)',
                lambda m, lab=it["rule_pdf_label"]: m.group(1) + html.escape(lab) + m.group(2),
                out,
                count=1,
            )
        _why = _sr.rules_dyk_r126_problems(out, it)
        assert not _why, "R126: " + _why
        assert "Assessments" not in out and "ASSESSMENTS" not in out and out.count('class="ph-listen"') == 1
        out = _pl.upgrade(out)
        f = DN["page_prefix"] + it["preview_page"]
        _sr.assert_no_link_name(out, f)
        assert _sr.dyk_byline_ok(out, it["byline"]), "R33: byline is the last paragraph of the card"
        assert _sr.dyk_rule_link_ok(out), "R34: official Rules and Regulations PDF is linked after the card and from the rule heading"
        (ROOT / "pages" / f).write_text(out, encoding="utf-8"); print("wrote pages/" + f)

def _photo_figures(story):
    photos = list(story.get("photos") or [])
    if story.get("photo"):
        photos = [story["photo"]] + photos
    parts = []
    for ph in photos:
        cap = (ph.get("caption") or "").strip()
        cap_html = f'<figcaption>{html.escape(cap)}</figcaption>' if cap else ""
        parts.append(
            f'<figure><img src="{ph["src"]}" width="{ph["w"]}" height="{ph["h"]}" '
            f'alt="{html.escape(ph["alt"])}">{cap_html}</figure>'
        )
        _pf = ROOT / "public" / ph["src"].split("vercel.app/", 1)[1]
        assert ph["src"].startswith("https://palmhillnews.vercel.app/assets/") and ph["alt"].strip() and _pf.exists(), \
            "R84: story photo needs an absolute URL, alt text and the file in public/"
    return ("\n".join(parts) + "\n") if parts else ""

def stage_story():
    story = json.load(open(D / "community-story-carolyn-hooper.json", encoding="utf-8"))
    _raw = (D / "link-2026-12-p13-raw.txt").read_text(encoding="utf-8")
    _raw = re.sub(r"PALM HILL LINK\s+DECEMBER, 2026\s+S", " ", _raw)
    SRC = norm(fix_lig(_raw))

    def verbatim(p):
        t = norm(p)
        return t in SRC or t[1:] in SRC or all(
            x in SRC or x[1:] in SRC for x in re.split(r"(?<=[.!?])\s+", t) if x
        )

    for i, p in enumerate(story["paragraphs"]):
        assert verbatim(p), ("R83: story not verbatim", i, p[:80])
    assert story["title_print"] in _raw, "printed title missing from the Link text layer"
    assert any(p.startswith(story["teaser_candidate"]) for p in story["paragraphs"]), "R18: teaser must open a story paragraph"
    assert story["credit_line"] == "First published in the Palm Hill Link, December 2026"
    assert story["byline"] is None, "do not invent a byline; the printed Written-by line is the last paragraph"
    LIVE, LST = story["live_page_planned"], story["listen_page"]

    def _page(T):
        h = html.escape(story["title"])
        _k = story.get("kicker")
        _top = _photo_figures(story)
        _by = f'<p class="byline">{html.escape(_k)}</p>\n' if _k else ""
        assert story.get("byline") in (None, ""), "do not print an invented author"
        # R83: the credit line must be exactly <p class="source">{credit_line}</p> (no nested link).
        # The December 2026 Link PDF is linked from the Link archive (data/link-issues.json) and the issue card.
        _src = f'<p class="source">{html.escape(story["credit_line"])}</p>'
        main = (
            f"<main>{_by}{_top}<article>\n"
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
        assert out.count("<figure>") == len(story.get("photos") or ([story["photo"]] if story.get("photo") else []))
        return _pl.upgrade(_pl.add(out))  # R76/R85d: add/keep the v2 Listen block

    for f, t in {LIVE: "pages/2026-09-marge-taylor-love-of-the-game.html",
                 LST: "pages/2026-09-listen-marge-taylor-story.html"}.items():
        (ROOT / "pages" / f).write_text(_page((ROOT / t).read_text(encoding="utf-8")), encoding="utf-8")
        print("wrote pages/" + f)

if "--story-only" in sys.argv:
    stage_story()
elif "--dyk-only" in sys.argv:
    stage_dyk()
else:
    stage_dyk()
    stage_story()
    CORE = ROOT / "builder/core"
    sys.argv = [str(CORE / "stage_check.py"), "--issue", "2026-12-06"]
    runpy.run_path(str(CORE / "stage_check.py"), run_name="__main__")
