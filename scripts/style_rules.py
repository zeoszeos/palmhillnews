#!/usr/bin/env python3
"""Shared PHNEWS format rules (see STYLE-RULES.md). Import from any builder.

- enforce_title_months(html): spell months in full inside titles/headings/subtitle bands.
- mon3_text(html): abbreviate months in body text but SKIP title regions (fixes old mon3_text todo).
- listen_fix(html): Listen link one line, right cell 14px inset.
"""
import re, html as _h
from datetime import date as _date
MON3 = ("Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec")
FULL = ("January","February","March","April","May","June","July","August","September","October","November","December")
_ABBR = {**{m: FULL[i] for i, m in enumerate(MON3)}, "Sept": "September"}
_ABBR_RE = re.compile(r"\b(Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept|Sep|Oct|Nov|Dec)\.?(?=\s+\d|\s*$|\s*[,–-])")
_FULL_RE = re.compile(r"\b(" + "|".join(FULL) + r")\b")
# Title regions: (open-tag regex, closing tag name)
TITLE_RES = [
    re.compile(r"(<title>)(.*?)(</title>)", re.S | re.I),
    re.compile(r"(<h[1-4]\b[^>]*>)(.*?)(</h[1-4]>)", re.S | re.I),
    re.compile(r"(<(div|p|span|td)\b[^>]*class=\"[^\"]*(?:section-title|subtitle|ph-section-sub|band-sub)[^\"]*\"[^>]*>)(.*?)(</\2>)", re.S | re.I),
    re.compile(r"(<div\b[^>]*font-style:\s*italic[^>]*color:\s*#fff[^>]*>)(.*?)(</div>)", re.S | re.I),
]
def _expand_text(t):  # only text between tags
    return re.sub(r">([^<]*)<", lambda m: ">" + _ABBR_RE.sub(lambda x: _ABBR[x.group(1)], m.group(1)) + "<", ">" + t + "<")[1:-1]
def _regions(s):
    for rx in TITLE_RES:
        for m in rx.finditer(s):
            inner_idx = 3 if rx.groups == 4 else 2
            yield m.start(inner_idx), m.end(inner_idx)
def enforce_title_months(s):
    spans = sorted(set(_regions(s)), reverse=True)
    done = []
    for a, b in spans:
        if any(a >= x and b <= y for x, y in done): continue
        s = s[:a] + _expand_text(s[a:b]) + s[b:]
        done.append((a, b))
    return s
def mon3_text(s):
    """Abbreviate full months in visible text, then restore full months in title regions."""
    s = re.sub(r">([^<]+)<", lambda m: ">" + _FULL_RE.sub(lambda x: MON3[FULL.index(x.group(1))], m.group(1)) + "<", s)
    return enforce_title_months(s)
def title_month_violations(s):
    out = []
    for a, b in _regions(s):
        t = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", s[a:b]))).strip()
        if _ABBR_RE.search(t): out.append((s.count("\n", 0, a) + 1, t[:140]))
    return list(dict.fromkeys(out))
A_STYLE = "color:#3A6B1A;white-space:nowrap !important;word-break:keep-all !important;overflow-wrap:normal !important;display:inline-block;font-size:14px;"
TD_STYLE = "padding-right:14px;white-space:nowrap !important;min-width:76px;"
def listen_fix(s):
    def td(m):
        t = m.group(0)
        head = re.match(r'<td[^>]*>', t).group(0)
        if "padding-right:14px" not in head:
            head2 = head.replace('width:1%;"', 'width:1%;' + TD_STYLE + '"', 1)
            assert head2 != head, head
            t = head2 + t[len(head):]
        def a(mm):
            tag = mm.group(0)
            return re.sub(r'style="[^"]*"', f'style="{A_STYLE}"', tag, count=1)
        i = t.rfind('<a ')
        return t[:i] + re.sub(r'<a [^>]*>', a, t[i:], count=1)
    return re.sub(r'<td[^>]*>(?:(?!</td>).)*?>Listen</a>', td, s, flags=re.S)
if __name__ == "__main__":
    import sys
    for f in sys.argv[1:]:
        p = open(f, encoding="utf-8").read(); n = enforce_title_months(p)
        if n != p: open(f, "w", encoding="utf-8").write(n); print("fixed", f)


# STYLE-RULES R27 (Steven, Oct 17 12:39 AM): the two footer service-request lines fit on one line at desktop/email width.
# 13px bold (was 14px from the box) fits the 620px box of the 660px newsletter column; <=640px viewports drop to 12px
# (never smaller); phones may wrap. Bold, colors and the VANTACA link are unchanged. Idempotent.
SVC_CSS = '<style id="ph-svc-r27">@media (max-width:640px){.ph-svc-line{font-size:12px !important;line-height:1.35 !important}}</style>'
def service_box_fit(s):
    import re as _re
    s = s.replace(SVC_CSS, "")
    n = 0
    for lab in ("NON-URGENT SERVICE REQUESTS", "URGENT SERVICE REQUESTS"):
        pat = _re.compile(r'<div (?:class="ph-svc-line" )?style="color:#2D5016;font-weight:bold;((?:margin-top:4px;)?)(?:font-size:\d+px;line-height:[\d.]+;)?">' + lab)
        s, k = pat.subn(lambda m: f'<div class="ph-svc-line" style="color:#2D5016;font-weight:bold;{m.group(1)}font-size:13px;line-height:1.35;">' + lab, s, count=1)
        n += k
    assert n == 2, f"R27: service-request lines not found ({n})"
    # phones: keep each phone number whole when the URGENT line wraps (no "(727)" / "581-8729" split)
    a = s.find('URGENT SERVICE REQUESTS – Business Hours:'); b = s.find("</div>", a)
    seg = _re.sub(r'(?<!nowrap;">)\((\d{3})\) (\d{3}-\d{4})', r'<span style="white-space:nowrap;">(\1) \2</span>', s[a:b])
    s = s[:a] + seg + s[b:]
    i = s.find('<div style="background:#FFF9E6;')
    assert i > 0, "R27: service-request box not found"
    return s[:i] + SVC_CSS + s[i:]


# STYLE-RULES R33 (Steven, Oct 17): Did You Know pieces end with the contributor's name as a plain byline -- the last paragraph
# of the content card is exactly the name (no title such as "Board VP", no "By", no comma suffix) unless the contributor asks.
def dyk_byline_ok(html, name):
    import re as _re
    card = _re.search(r'<div class="content-card">(.*?)</div>', html, _re.S)
    if not card: return False
    paras = _re.findall(r'<p[^>]*>(.*?)</p>', card.group(1), _re.S)
    return bool(paras) and _re.sub(r"<[^>]+>|\s+", " ", paras[-1]).strip() == name


# STYLE-RULES R34 (Steven, Oct 17): a Did You Know piece that cites a park rule links to the official club Rules & Regulations PDF
# on palmhillcountryclub.net (never a copy hosted on palmhillnews/Vercel/CDN), on its own line outside the piece card.
def dyk_rule_link_ok(html):
    import re as _re
    links = _re.findall(r'<p class="dyk-rules-link"[^>]*><a href="([^"]+)"', html)
    if len(links) != 1: return False
    u = links[0].replace("&#x27;", "'").replace("&amp;", "&")
    if not (u.startswith("https://www.palmhillcountryclub.net/") and u.lower().endswith(".pdf")): return False
    card = _re.search(r'<div class="content-card">(.*?)</div>', html, _re.S)
    if not (bool(card) and "dyk-rules-link" not in card.group(1) and html.find("dyk-rules-link") > card.end()): return False
    # R34 (Steven, Oct 17 2:40 PM): the cited rule's heading inside the piece links to the same official PDF
    heads = _re.findall(r'<a class="dyk-rule-heading" href="([^"]+)"', card.group(1))
    return len(heads) >= 1 and all(h == links[0] for h in heads)


# STYLE-RULES R39 (Steven, Oct 17; 6:28 PM: at most 3 source sentences): the issue's Did You Know summary is at most 3 sentences
# (and <= 300 characters) and every sentence is the contributor's own sentence, verbatim, from the source text (light trims
# only: a leading connector like "Further - " may be dropped and a doubled period collapsed).
def dyk_summary_ok(summary, source_paras):
    import re as _re
    src = " ".join(source_paras).replace("..", ".")
    src = _re.sub(r"\s+", " ", src)
    sents = [x.strip() for x in _re.split(r"(?<=[.!?])\s+", summary.strip()) if x.strip()]
    return len(summary) <= 300 and 1 <= len(sents) <= 3 and all(x in src for x in sents)  # Steven 6:28 PM: at most 3 source sentences


# STYLE-RULES R118 (Steven Nov 7 2026): the Nov 8 Sunshine Directors main card keeps the printed sentence
# that ends at the semicolon, then the printed email line, as plain text. The 3-line teaser cut (R18/R18c/R39)
# had stopped at the semicolon. Steven looked at the live preview and said the email fits on the main card.
# Measured at 390px the email makes this one card 4 lines; "also, prayers can be offered." would make 5, so
# that clause stays on the item page with the rest of the printed body.
SUNSHINE_DYK_ID = "2026-11-08-email-for-sunshine-directors"
SUNSHINE_DYK_TITLE = "EMAIL for SUNSHINE DIRECTORS"
SUNSHINE_DYK_PAGE = "2026-11-08-did-you-know-email-for-sunshine-directors.html"
SUNSHINE_EMAIL_LINE = "Email address: Sunshineinpalmhill@gmail.com"
SUNSHINE_PRAYERS = "also, prayers can be offered."

def sunshine_main_teaser(paragraphs):
    """Printed main-card text: the first paragraph through its semicolon, then the email line."""
    if not paragraphs: return ""
    body = paragraphs[0]
    i = body.find(";")
    if i < 0 or SUNSHINE_EMAIL_LINE not in paragraphs: return ""
    return body[:i + 1] + " " + SUNSHINE_EMAIL_LINE

def sunshine_item_teaser_problem(item):
    """'' when this is not the Sunshine card, or its teaser is the R118 printed main-card text. Else a reason."""
    if item.get("id") != SUNSHINE_DYK_ID and item.get("title_display") != SUNSHINE_DYK_TITLE:
        return ""
    teaser = " ".join((item.get("teaser") or "").split())
    if "mailto:" in (item.get("teaser") or "").lower():
        return "Sunshine Directors main teaser must be plain text, no mailto:"
    want = sunshine_main_teaser(item.get("paragraphs") or [])
    if not want:
        return "Sunshine Directors source is missing the semicolon sentence or the printed email line"
    if teaser != want:
        return "Sunshine Directors main teaser must be the printed sentence through the semicolon, then " + SUNSHINE_EMAIL_LINE
    return ""

def dyk_new_item_teaser_ok(item):
    """R88/R39 verbatim sentences, or the R118 Sunshine card (email line kept on the main teaser)."""
    if item.get("id") == SUNSHINE_DYK_ID or item.get("title_display") == SUNSHINE_DYK_TITLE:
        return sunshine_item_teaser_problem(item) == ""
    return dyk_summary_ok(item["teaser"], item["paragraphs"])

def sunshine_main_card_problem(html):
    """R118 on a newsletter. None when this page is not Nov 8 and has no Sunshine card.
    '' when the card shows the printed email as plain text after the semicolon sentence. Else a reason."""
    nov8 = "Sunday, November 8, 2026" in html
    if SUNSHINE_DYK_TITLE not in html:
        return None if not nov8 else "main page is missing the EMAIL for SUNSHINE DIRECTORS card"
    m = re.search(r'EMAIL for SUNSHINE DIRECTORS</div><div[^>]*>([^<]*)</div>', html)
    if not m:
        return "Sunshine Directors card has no plain-text teaser"
    teaser = " ".join(_h.unescape(m.group(1)).split())
    if not teaser.endswith("through the Sunshine Directors; " + SUNSHINE_EMAIL_LINE):
        return "main card must keep the printed sentence through the semicolon, then the printed email line"
    if "pick-me-up" not in teaser:
        return "printed Sunshine Directors sentence is missing from the main card"
    if "mailto:" in m.group(0).lower():
        return "Sunshine Directors email is a mailto link on the main card"
    return ""

def sunshine_item_page_problem(html):
    """R118 on the item page: full printed body, including the prayers clause and the plain-text email."""
    if SUNSHINE_PRAYERS not in html:
        return "item page is missing the printed line " + SUNSHINE_PRAYERS
    if SUNSHINE_EMAIL_LINE not in html:
        return "item page is missing the printed email line"
    if "mailto:" in html.lower():
        return "item page must keep the email as plain text (no mailto:)"
    return ""


# STYLE-RULES R39 framing teaser (Steven, Oct 17 6:32 PM): a general description of the item's topic and source -- no contributor
# name, no quoted rule (no run of 5+ consecutive source words), <= 3 lines at desktop (<= 250 characters at 15px / 640px).
def dyk_framing_ok(teaser, names, source_paras):
    import re as _re
    if len(teaser) > 250 or any(_re.search(r"\b" + _re.escape(n) + r"\b", teaser, _re.I) for n in names): return False
    w = lambda t: _re.findall(r"[a-z0-9']+", t.lower())
    src = " " + " ".join(w(" ".join(source_paras))) + " "; tw = w(teaser)
    return not any(" " + " ".join(tw[i:i + 5]) + " " in src for i in range(len(tw) - 4))

# R39 issue check: the Did You Know "More →" links to the item's own page
def dyk_more_link_ok(issue_html, page_name):
    import re as _re
    sec = issue_html[issue_html.find("Did You Know?"):]
    m = _re.search(r'<a href="([^"]+)"[^>]*>More →</a>', sec)
    return bool(m) and m.group(1).endswith(page_name)


# STYLE-RULES R40 (Steven, Oct 17 7:23 PM): every copy -- live issue, SEND, previews, test copies -- is clean: no review/test
# stamp or banner. Fails the build on stamp markup, "Review copy", "Calendar checked:" or a cal-*.json snapshot filename.
# (The R24 resident footer line "Calendar check - October 17, 6:33 PM" is allowed.) Returns the html for chaining.
def assert_no_stamp(html, name):
    import re as _re
    bad = [m for m in ("ph-review-stamp", "Review copy", "Calendar checked:") if m in html]
    if _re.search(r"cal-\d{8}(?:-\d{4})?\.json", html): bad.append("cal-*.json filename")
    if bad: raise SystemExit(f"R40: {name} carries a review/test stamp: {bad}")
    return html


# STYLE-RULES R41 (amended Oct 17 10:33 PM) + R43 (Steven, Oct 17 10:29 PM): archive links read '<Singular noun> Archives →'.
# Committee reports come from the committee liaison: 'Committee Report Archives →', never 'Chair Report'. The newsletter's
# 'Past X →' section links, 'Did You Know? Archives →' (R44: no '?' since Oct 17 11:51 PM), singular 'Video Archive →', the 'Palm Hill Archives' link and the
# '← (All) Video Archives' back links are retired. Archived issue copies (pages/archive/issues/, issues/) stay exactly as sent.
EMAIL_ARCHIVE_LABELS = [
    ("Past President Messages →", "President's Message Archives →"),
    ("Past Shareholders Reports →", "Shareholders Report Archives →"),
    ("Past Weekly Manager Updates →", "Weekly Manager Report Archives →"),
    ("Chair Report Archives →", "Committee Report Archives →"),
    ("Did You Know? Archives →", "Did You Know Archives →"),  # R44 (Steven, Oct 17 11:51 PM): no '?' in archive labels
]
RETIRED_ARCHIVE_LABEL_RE = (r"Previous (?:Chair Reports|Notices|Events|Meetings|Weekly Updates|Shareholders Reports|Tips|Videos)\b"
    r"|Chair Report Archives|>Palm Hill Archives</a>|Did You Know\? Archives|Video Archive →|>← (?:All )?Video Archives<"
    r"|Past (?:President Messages|Shareholders Reports|Weekly Manager Updates|Stories|Messages|Meetings|Reports|Updates|Events|Notices|Tips|Videos) →")
def archive_labels(s):
    """Apply the R41/R43 label map to a newsletter/page string (link text only)."""
    for a, b in EMAIL_ARCHIVE_LABELS:
        s = s.replace(f">{a}<", f">{b}<")
    return s
def archive_label_violations(s):
    import re as _re
    return sorted(set(_re.findall(RETIRED_ARCHIVE_LABEL_RE, s)))
def assert_archive_labels(s, name):
    bad = archive_label_violations(s)
    if bad: raise SystemExit(f"R41/R43: {name} has retired archive label(s): {bad}")
    return s


# STYLE-RULES R44 (Steven, Oct 17 11:35 PM + 11:51 PM): an archive page's top area (masthead to the page title) carries exactly
# ONE link, 'All Archives →', to the All Archives page (main.html). No second crumb line, no jump/sibling links. The address
# strip is not a navigation link. Archived issue copies (pages/archive/issues/) keep their own frame and are not checked.
ARCHIVE_TOP_LABEL = "All Archives →"
def archive_top_links(s):
    """[(href, text)] of every link between <body> and the first <h1>, address strip excluded."""
    import re as _re, html as _h
    body = s.split("<body", 1)[-1]
    hero = _re.search(r'<header class="pa-hero">.*?</header>\s*(?:<nav class="pa-bar".*?</nav>)?', body, _re.S)  # archive hubs: the hero holds title + top link
    top = hero.group(0) if hero else _re.split(r"<h1\b", body, maxsplit=1)[0]
    top = _re.sub(r"<script.*?</script>|<style.*?</style>", "", top, flags=_re.S)
    out = []
    for href, txt in _re.findall(r'<a\b[^>]*?href="([^"]*)"[^>]*>(.*?)</a>', top, _re.S):
        txt = _h.unescape(_re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", "", txt))).strip()
        if "google.com/maps" in href or "Seminole Blvd" in txt: continue
        out.append((href, txt))
    return out
def archive_top_violations(s, is_hub=False):
    links = archive_top_links(s)
    if is_hub: return [] if not links else [f"hub page carries top links {links}"]
    if len(links) != 1: return [f"{len(links)} top links {[t for _, t in links]} (want exactly 1 '{ARCHIVE_TOP_LABEL}')"]
    href, txt = links[0]
    bad = []
    if txt != ARCHIVE_TOP_LABEL: bad.append(f"top link reads {txt!r}, want {ARCHIVE_TOP_LABEL!r}")
    if not href.split("#")[0].endswith("main.html"): bad.append(f"top link goes to {href!r}, want main.html")
    return bad
def assert_archive_top(s, name, is_hub=False):
    bad = archive_top_violations(s, is_hub)
    if bad: raise SystemExit(f"R44: {name}: " + "; ".join(bad))
    return s


# STYLE-RULES L27/L29 (Steven, Oct 10 ~2:10 PM, amended Oct 11 ~8:37 AM; restated as a rule + guard Oct 17 11:51 PM):
# a Webmaster Source credit is the linked short word 'Webmaster' (the link opens the copy of the source email) and nothing
# else -- no date, no sender name in brackets, no 'email'/'notice', never 'Palm Hill Webmaster'. No Source credit carries a date.
_MONTH = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?\s+\d"
def source_credits(s):
    """Raw HTML of every 'Source: ...' credit (up to the end of its line/cell)."""
    import re as _re
    return [_re.split(r"</div>|</p>|</td>|<br", s[m.start():m.start() + 900], maxsplit=1)[0]
            for m in _re.finditer(r"Source:\s", s)]
def source_credit_violations(s):
    import re as _re, html as _h
    bad = []
    for raw in source_credits(s):
        txt = _h.unescape(_re.sub(r"<[^>]+>", "", raw)).replace("\xa0", " ").strip()
        if _re.search(_MONTH, txt): bad.append(f"date in Source credit: {txt!r}")
        if "Webmaster" in txt:
            linked = _re.findall(r"<a\b[^>]*>\s*Webmaster\s*</a>", raw)
            if txt.count("Webmaster") != len(linked): bad.append(f"unlinked Webmaster: {txt!r}")
            if _re.search(r"Webmaster\s*[(,]|Palm Hill Webmaster|Webmaster (?:email|notice)", txt): bad.append(f"Webmaster credit not short: {txt!r}")
    return bad
def assert_source_credits(s, name):
    bad = source_credit_violations(s)
    if bad: raise SystemExit(f"L27/L29: {name}: " + "; ".join(bad))
    return s


# STYLE-RULES R45 (Steven, Oct 18 12:07 AM) + R159 (Steven, Dec 2 2026 11:49 PM ET, voice):
# When a story is present, the Community Stories section carries at least one story row (title, date line, teaser,
# More → to the story page, Listen to its listen page). When there is no story, R159 hides the whole section
# (header and rows, no placeholder). A written OK to omit is no longer required.
def community_stories_violations(s):
    """R45 row-quality checks for a page that is supposed to SHOW a Community Stories section."""
    import re as _re
    h = s.find(">Community Stories</span>")
    if h < 0: return ["no Community Stories section"]
    end = min([x for x in (s.find('<div class="canonical-section">', h), s.find('<div class="section04">', h)) if x > 0] or [len(s)])
    sec = s[h:end]
    bad = []
    if "More →</a>" not in sec: bad.append("Community Stories row has no 'More →' link")
    if not _re.search(r'href="[^"]*listen[^"]*"', sec): bad.append("Community Stories row has no Listen link")
    if not _re.search(r'>(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day, [A-Z][a-z]{2} \d{1,2}, \d{4}<', sec): bad.append("Community Stories row has no date line")
    return bad

def community_stories_problems(html, story_present=True):
    """R45/R159 guard: when a story is present the section must exist and pass the R45 row checks;
    when there is no story the section must be fully absent (no header, no placeholder)."""
    has = (html or "").count(">Community Stories</span>")
    if not story_present:
        hits = []
        if has:
            hits.append("R159: Community Stories must be fully hidden when there is no story (no header, no placeholder)")
        return hits
    if has > 1:
        return ["Community Stories section appears more than once"]
    return community_stories_violations(html or "")

def assert_community_stories(s, name, omit_approved=None, story_present=None):
    """R159: `omit_approved` is accepted for older callers but is no longer a gate."""
    if story_present is None:
        story_present = not omit_approved
    bad = community_stories_problems(s, story_present)
    if bad:
        raise SystemExit(f"R45/R159: {name}: " + "; ".join(bad))
    return s


# STYLE-RULES R47 (Steven, Oct 18 12:23 AM): for a Webmaster-sourced item (Source line = the linked short word 'Webmaster' only,
# L27/L29 unchanged) the 'More →' link and the Source link open the SAME full-email page, and Listen opens that page with
# ?listen=1. The short 2026-10-18-notice-*.html summary pages stay live but are never linked from the issue. Mixed-source rows
# (e.g. 'Source: Calendar, Webmaster', where More → is the calendar listing page, R21) are not covered.
def webmaster_items(s):
    """[(title, webmaster_href, more_hrefs, listen_hrefs, all_hrefs)] for every issue row whose Source is only 'Webmaster'."""
    import re as _re, html as _h
    out = []
    for r in s.split('<tr style="background:')[1:]:
        m = _re.search(r'margin-top:5px;">(Source:.*?)</div>', r, _re.S)
        if not m: continue
        r = r[:m.end()]  # the Source line ends the row
        src = m.group(1)
        if _re.sub(r"\s+", " ", _h.unescape(_re.sub(r"<[^>]+>", "", src))).strip() != "Source: Webmaster": continue
        w = _re.search(r'<a href="([^"]+)"[^>]*>Webmaster</a>', src)
        if not w: continue
        t = _re.search(r'padding-right:8px;">(.*?)</td>', r, _re.S)
        links = _re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', r, _re.S)
        more = [h for h, x in links if _re.sub(r"<[^>]+>", "", x).strip() == "More →"]
        lis = [h for h, x in links if _re.sub(r"<[^>]+>", "", x).strip().endswith("Listen")]
        out.append((_h.unescape(_re.sub(r"<[^>]+>", "", t.group(1))).strip() if t else "?", w.group(1), more, lis, [h for h, _ in links]))
    return out
def webmaster_more_violations(s, repo=None):
    bad = []
    for title, wm, more, lis, hrefs in webmaster_items(s):
        for h in more:
            if h.split("?")[0] != wm: bad.append(f"{title}: More → {h} differs from the Webmaster source {wm}")
        for h in lis:
            if h != wm + "?listen=1": bad.append(f"{title}: Listen {h} must be {wm}?listen=1")
        short = [h for h in hrefs if ISSUE_NOTICE_RE.search(h)]  # A6 (Oct 24): any issue date, not only Oct 18
        if short: bad.append(f"{title}: links a short notice page {short}")
        if repo is not None:
            import os as _os
            f = _os.path.join(str(repo), "pages", wm.split("/pages/", 1)[-1])
            if not _os.path.exists(f) or "<!-- ph-page-listen:start -->" not in open(f, encoding="utf-8").read():
                bad.append(f"{title}: full-email page {wm} has no Listen")
    return bad
def assert_webmaster_more(s, name, repo=None):
    bad = webmaster_more_violations(s, repo)
    if bad: raise SystemExit(f"R47: {name}: " + "; ".join(bad))
    return s


# STYLE-RULES R48 (Steven, Oct 18 12:31 AM): every event row (Committee & Board Meeting Schedules, Events - This Week,
# Events - Upcoming, any other Events/Meetings section) has an OFFICIAL date source: the Palm Hill club calendar ('Calendar'),
# an RPM calendar ('RPM'), or a committee agenda email (the row's 'Agenda →' opens the same email page its Source links).
# Date, time and place come from that source. A Webmaster email (incl. Linda's Info from Linda) may be added as a second
# 'Webmaster' source and lend description wording, but an event found ONLY in a Webmaster/Linda email is never an event row;
# it stays inside that email's Community Notice (e.g. the Largo Evening Market in Info from Linda).
R48_OFFICIAL = ("Calendar", "RPM", "RPM Calendar", "Agenda")
def _r48_sections(s):
    import re as _re
    heads = [(m.start(), m.group(1)) for m in _re.finditer(r'-webkit-text-fill-color:#FFFFFF;">([^<]+)</span>', s)]
    for i, (a, hd) in enumerate(heads):
        if not (hd.startswith("Events") or "Meeting Schedules" in hd or hd.startswith("Meetings")): continue
        yield hd, s[a:heads[i + 1][0] if i + 1 < len(heads) else len(s)]
def event_source_violations(s):
    import re as _re, html as _h
    bad = []
    for hd, sec in _r48_sections(s):
        for r in sec.split('<tr style="background:')[1:]:
            t = _re.search(r'padding-right:8px;">(.*?)</td>', r, _re.S) or _re.search(r'font-weight:bold[^>]*>(.*?)</', r, _re.S)
            title = _h.unescape(_re.sub(r"<[^>]+>", "", t.group(1))).strip() if t else "?"
            i = r.find("Source:")
            if i < 0: bad.append(f"{_h.unescape(hd)} / {title}: no Source line"); continue
            src = r[i:]
            labels = [_re.sub(r"<[^>]+>", "", x).strip() for _, x in _re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', src, _re.S)]
            labels += [x.strip() for x in _re.split(r"[,;]", _h.unescape(_re.sub(r"<a .*?</a>|<[^>]+>", "", src[len("Source:"):]).replace("\xa0", " "))) if x.strip()]
            srch = [h.split("?")[0] for h, _ in _re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', src, _re.S)]
            agenda = [h.split("?")[0] for h, x in _re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', r[:i], _re.S) if _re.sub(r"<[^>]+>", "", x).strip().startswith("Agenda")]
            official = any(l in R48_OFFICIAL for l in labels) or any(h in srch for h in agenda)
            if not official:
                why = "only source is Webmaster" if labels and all(l == "Webmaster" for l in labels) else f"Source {labels} has no Calendar/RPM/Agenda"
                bad.append(f"{_h.unescape(hd)} / {title}: {why} (R48: event rows need an official date source)")
    return bad
def assert_event_sources(s, name):
    bad = event_source_violations(s)
    if bad: raise SystemExit(f"R48: {name}: " + "; ".join(bad))
    return s


# R50 (Steven, Oct 19 2026 9:25 PM): amends R31 newest-only Did You Know.
def dyk_items_ok(items, multi_approved=None):
    """Issue shows DYK_ITEMS[0] only unless Steven approved several for this issue.
    multi_approved: '<who/when>' string recorded in the builder/data. Each item needs id + paragraphs."""
    if not items: return False
    if len(items) > 1 and not (isinstance(multi_approved, str) and multi_approved.strip()):
        return False
    return all(i.get("id") and i.get("paragraphs") for i in items)

def assert_dyk_items(items, multi_approved=None):
    assert dyk_items_ok(items, multi_approved), "R50: more than one Did You Know in the issue needs Steven's recorded approval (DYK_MULTI_APPROVED)"


# STYLE-RULES R52 (Steven, Oct 20 2026 3:03 PM): no "Palm Hill Link" name inside any article / story / Did You Know page
# (body, source line or credit). Site navigation in the newsletter (Palm Hill Link Archives etc.) is not an article page.
def assert_no_link_name(html, name, credit_line=None):
    import re as _re
    body = _re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>|<title>[\s\S]*?</title>", "", html)
    if credit_line:  # R83: the one Steven-approved credit line after </article> is the only allowed Link name
        assert_story_credit(html, credit_line, name)
        body = body.replace(f'<p class="source">{credit_line}</p>', "", 1)
    if _re.search(r"Palm\s+Hill\s+Link", body, _re.I): raise SystemExit(f"R52: {name} contains 'Palm Hill Link' (no Link name inside articles)")
    return html


# STYLE-RULES R83 (Steven, Oct 26 2026 12:19 PM, Katra Peck story: "go with first published"): a Community Story page may carry
# exactly ONE credit line <p class="source">First published in the Palm Hill Link, <Month YYYY></p>, right after </article>,
# only when the story data's credit_line is set. Anywhere else the R52 no-Link-name rule still applies.
def assert_story_credit(html, credit_line, name):
    import re as _re
    if not _re.fullmatch(r"First published in the Palm Hill Link, (January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d", credit_line):
        raise SystemExit(f"R83: {name} credit line {credit_line!r} is not 'First published in the Palm Hill Link, <Month YYYY>'")
    el = f'<p class="source">{credit_line}</p>'
    if html.count(el) != 1 or f"</article>\n{el}" not in html:
        raise SystemExit(f"R83: {name} needs exactly one credit line right after </article>")
    return html


# STYLE-RULES R56 (Steven, Oct 21 2026 10:44 AM, "middle path"): an event that matches a Webmaster/resident email notice shows ONLY
# calendar facts (name, place, date, time); More → goes straight to the notice page; no text copied from the email; the only
# links allowed are the notice page and the club Calendar (Source line). Fails the build otherwise.
def assert_matched_event_card(row, name, notice_url, cal_url, notice_html):
    import re as _re, html as _h
    hrefs = set(_re.findall(r'href="([^"]+)"', row))
    bad = hrefs - {notice_url, cal_url}
    if bad: raise SystemExit(f"R56: {name} event card links {sorted(bad)} (only the notice page + Calendar allowed)")
    if not _re.search(r'<a href="' + _re.escape(notice_url) + r'"[^>]*>More →</a>', row): raise SystemExit(f"R56: {name} More → must open the notice page")
    if 'font-size:15px;color:#333333;margin-top:3px;' in row: raise SystemExit(f"R56: {name} event card has a description line (calendar facts only)")
    w = lambda t: _re.findall(r"[a-z0-9']+", _h.unescape(_re.sub(r"<[^>]+>", " ", t)).lower())
    nw = w(_re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", "", notice_html)); grams = {tuple(nw[i:i+6]) for i in range(len(nw) - 5)}
    cw = w(_re.sub(r'<div style="font-size:13px[^>]*>.*?</div>', "", row))
    hit = [" ".join(cw[i:i+6]) for i in range(len(cw) - 5) if tuple(cw[i:i+6]) in grams]
    if hit: raise SystemExit(f"R56: {name} event card copies email text: {hit[0]!r}")
    return row


# STYLE-RULES R57 (Steven, Oct 21 2026 11:22 AM): each Did You Know item on the newsletter is its own block (tr.ph-dyk-item) with a
# non-empty bold title, a teaser, and More → on its own line; blocks are visibly separated.
def assert_dyk_blocks(html, n):
    import re as _re
    a = html.find(">Did You Know?</span>"); seg = html[a:html.find("Did You Know Archives →", a)]
    blocks = _re.findall(r'<tr class="ph-dyk-item"[\s\S]*?</td></tr>', seg)
    if len(blocks) != n: raise SystemExit(f"R57: {len(blocks)} Did You Know blocks, expected {n}")
    for b in blocks:
        t = _re.search(r'<div class="ph-dyk-title"[^>]*>([^<]+)</div>', b)
        if not t or not t.group(1).strip() or "font-weight:bold" not in b: raise SystemExit("R57: Did You Know block without a bold title")
        if not _re.search(r'<div class="ph-dyk-more"[^>]*><a href="[^"]+"[^>]*>More →</a></div>', b): raise SystemExit(f"R57: {t.group(1)}: More → not on its own line")
        if "border-bottom:10px solid #FFFFFF" not in b: raise SystemExit(f"R57: {t.group(1)}: no separation between items")
    return html


# A6 (Steven-approved Oct 24 2026, Claude review): issue-date-agnostic helpers shared by the scripts below.
# The current issue = PHNEWS_ISSUE env var, else the newest pages/previews/YYYY-MM-DD folder.
ISSUE_NOTICE_RE = re.compile(r"\d{4}-\d{2}-\d{2}-notice-|/previews/\d{4}-\d{2}-\d{2}/notices/")
def current_issue(repo=None):
    import os as _o
    if _o.environ.get("PHNEWS_ISSUE"): return _o.environ["PHNEWS_ISSUE"]
    repo = repo or _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))
    ds = sorted(d for d in _o.listdir(_o.path.join(repo, "pages", "previews")) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d))
    return ds[-1]


# STYLE-RULES R66 (Steven, Oct 24 2026 3:02 PM): Rules & Regulations Did You Know teasers are generated from the rule's
# lettered parts (A, B, C...): one short topic phrase per part, joined as "Information on X, Y, and Z." Phrases may only
# use topics present in the rule text (per-item override of the phrase list allowed). <= 3 lines at 390px mobile.
R66_GENERIC = {"information", "on", "and", "the", "of", "for", "dates", "date", "due", "rules", "when", "how"}
R66_MAX_CHARS_390 = 135  # 15px Arial in the DYK block at 390px (~45 chars/line x 3), conservative

def _r66_words(t):
    return re.findall(r"[a-z]+", t.lower())

def rules_dyk_phrase_auto(part_text):
    """Default topic phrase for a lettered part: its first sentence's subject words up to the verb (source words only)."""
    first = re.split(r"(?<=[.])\s", part_text.strip())[0]
    m = re.split(r"\b(?:is|are|shall|must|may|will)\b", first, maxsplit=1)[0]
    return re.sub(r"^(?:a|an|the)\s+", "", m.strip().rstrip(",").lower())

def rules_dyk_teaser(rule_items, phrases=None):
    # one entry per lettered part; an entry may be a list of topics when a part covers several (e.g. due dates + late fees)
    phrases = list(phrases) if phrases else [rules_dyk_phrase_auto(t) for _, t in rule_items]
    flat = [x for p in phrases for x in ([p] if isinstance(p, str) else p)]
    if len(flat) == 1: body = flat[0]
    elif len(flat) == 2: body = f"{flat[0]} and {flat[1]}"
    else: body = ", ".join(flat[:-1]) + ", and " + flat[-1]
    return f"Information on {body}.", phrases

def rules_dyk_violations(teaser, rule_items, phrases):
    v = []
    if not re.fullmatch(r"Information on .+\.", teaser): v.append("not in 'Information on ...' form")
    if len(phrases) != len(rule_items): v.append(f"{len(phrases)} topic phrases for {len(rule_items)} lettered parts")
    rule_w = set(_r66_words(" ".join(t for _, t in rule_items)))
    for p in [x for q in phrases for x in ([q] if isinstance(q, str) else q)]:
        if p.lower() not in teaser.lower(): v.append(f"phrase not in teaser: {p!r}")
        for w in _r66_words(p):
            if w in R66_GENERIC: continue
            st = w[:5] if len(w) > 5 else w.rstrip("s")
            if not any(r.startswith(st) for r in rule_w): v.append(f"topic word not in rule text: {w!r}")
    if len(teaser) > R66_MAX_CHARS_390: v.append(f"over 3 lines at 390px ({len(teaser)} > {R66_MAX_CHARS_390} chars)")
    return v

def assert_rules_dyk(teaser, rule_items, phrases, name=""):
    v = rules_dyk_violations(teaser, rule_items, phrases)
    if v: raise SystemExit(f"R66: Rules DYK teaser {name!r}: " + "; ".join(v))

# R66b (Steven, Oct 24 2026 3:16 PM): the Did You Know Archives teaser for a current-issue Rules DYK item is the SAME
# R66 teaser as the main page (one source: rules_dyk_teaser). Past issues' rows stay exactly as sent.
def sync_rules_dyk_archive_text(ai_text, issue_date, row_id, teaser):
    """Set the archive-items.json DYK row text (issue_date, row_id) to the R66 teaser; returns new json text (R68 helper)."""
    import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import archive_items as _aj
    try: return _aj.set_field_text(ai_text, "did-you-know", {"id": row_id, "date": issue_date}, "text", teaser)
    except SystemExit as e: raise SystemExit("R66b: " + str(e))

def assert_rules_dyk_archive(archive_html, row_id, main_teaser):
    """R66b guard: the rendered Did You Know Archives row equals the main-page teaser of the same build."""
    import re as _re, html as _h
    m = _re.search(r'<div class="ph-row(?: ph-alt)?" id="' + _re.escape(row_id) + r'">.*?<div class="ph-detail">(.*?)</div>', archive_html, _re.S)
    if not m: raise SystemExit(f"R66b: DYK archive row {row_id!r} not found")
    got = _h.unescape(m.group(1)).strip()
    if got != main_teaser: raise SystemExit(f"R66b: DYK archive teaser {row_id!r} differs from main page: {got!r} != {main_teaser!r}")

# STYLE-RULES R10 (Steven, Oct 24 2026 9:05 PM, coding batch 1): the two locked as-sent pages are pinned byte-for-byte.
# build_archive.js never rewrites them (R10_LOCKED); this guard fails the build if either page's bytes differ from the pin.
R10_LOCKED_SHA256 = {
    "pages/2026-09-30-shareholders-report.html": "9ab8daa1e31fba1e2d556979ec9e7480413ff21ce4910fb290556f9b01bd3b98",
    "pages/2026-10-09-weekly-manager-update.html": "b2976e40840afa02ce8e84fc08fee4336cb03e18cea38a6ca49f83dbd2c127db",
}
# R117 (Steven, Nov 6 2026): the R92b "See the All Events List" row uses the newsletter light green, the same tint as
# the alternating Committee Chair Reports highlight (build_core.bg / R98). Not a new green.
AE_ROW_GREEN = "#EAF4E4"
# STYLE-RULES R121 (Steven Nov 7 2026, voice): a calendar row whose visible title is only the word
# "reserved" is a room-booking placeholder, not an event. Surrounding whitespace and punctuation do not
# count. A longer title that merely contains the word stays.
# STYLE-RULES R120 (Steven Nov 7 2026): with no newer monthly report, the September 30 shareholders
# report card stays off the November 8 main page. The report page and the archive stay published.
_SEP30_REPORT = "2026-09-30-shareholders-report"
def sep30_shareholders_card_present(html):
    """True when the September 30 shareholders report card (or its report link) is in this HTML."""
    if not html: return False
    return (_SEP30_REPORT in html) or (">Monthly Shareholders Report</span>" in html)

def sep30_shareholders_main_problem(html):
    """'' or a reason. Only a November 8 main page is in scope. The report page itself is not."""
    if "November 8, 2026" not in (html or ""): return ""
    if sep30_shareholders_card_present(html):
        return "September 30 shareholders report is on the November 8 main page"
    return ""

def sep30_report_page_ok(repo):
    """The September 30 report page stays on disk. R10 also pins its bytes."""
    import os as _os
    p = _os.path.join(str(repo), "pages", _SEP30_REPORT + ".html")
    return _os.path.isfile(p) and _os.path.getsize(p) > 0

def reserved_only_name(name):
    """True when the visible title, after stripping surrounding whitespace and punctuation, is only 'reserved'."""
    if name is None: return False
    core = re.sub(r"^[\s\W_]+|[\s\W_]+$", "", str(name), flags=re.UNICODE)
    return core.casefold() == "reserved"

def _activity_event_name(title):
    """Event name from a calendar-list row. '11:00 AM · Reserved' is the name Reserved.
    A date/time line such as 'Nov 10 • 11:00 AM' is not a name."""
    title = _h.unescape(title).strip()
    if " · " in title: return title.split(" · ", 1)[1].strip()
    return title

def reserved_only_hits(html):
    """Reserved-only event titles in rendered newsletter or calendar-list HTML.
    Body copy that merely contains the word is not a hit. Returns the offending visible strings."""
    hits = []
    for t in re.findall(r'font-weight:bold;color:#333333;text-align:left;[^>]*>([^<]*)<', html or ""):
        name = _h.unescape(t).strip()
        if reserved_only_name(name): hits.append(name)
    for t in re.findall(r'class="ph-row-title">([^<]*)</div>', html or ""):
        if reserved_only_name(_activity_event_name(t)): hits.append(_h.unescape(t).strip())
    for t in re.findall(r'<h2 class="gx-h">([^<]*)<', html or ""):
        name = _h.unescape(t).strip()
        if reserved_only_name(name): hits.append(name)
    return hits

def ae_top_highlight_missing(section_html, link_text="See the All Events List"):
    """Return '' when this Events section's ph-ae-top cell carries #EAF4E4 and the exact All Events link; else a reason."""
    m = re.search(r'<td\b[^>]*\bclass="ph-ae-top"[^>]*>', section_html, re.I)
    if not m: return "no ph-ae-top cell"
    tag = m.group(0)
    if not re.search(r'background(?:-color)?\s*:\s*' + AE_ROW_GREEN + r'\b', tag, re.I):
        return "ph-ae-top cell has no background:" + AE_ROW_GREEN
    if not re.search(r'''bgcolor\s*=\s*['"]''' + AE_ROW_GREEN + r'''['"]''', tag, re.I):
        return "ph-ae-top cell has no bgcolor " + AE_ROW_GREEN
    end = section_html.find("</td>", m.end())
    cell = section_html[m.start(): end if end >= 0 else m.end()]
    if f">{link_text}</a>" not in cell: return f"ph-ae-top cell does not say {link_text}"
    return ""

def assert_r10_locked_pages(repo):
    import hashlib, os as _os
    for rel, want in R10_LOCKED_SHA256.items():
        f = _os.path.join(str(repo), rel)
        got = hashlib.sha256(open(f, "rb").read()).hexdigest() if _os.path.exists(f) else None
        if got != want: raise SystemExit(f"R10: locked page {rel} changed (sha256 {got}, pinned {want}); it must stay exactly as sent")

# R119 (Steven, Nov 7 2026): iPhone/iPad Listen on the page opened from the email.
# A blocked load-time start used to set playing while started stayed false, and
# `if (playing) stop()` swallowed the first Listen tap. The phone must show Tap to listen
# immediately, without waiting for speech to start.
_R119_SWALLOW = re.compile(r"if\s*\(\s*playing\s*\)\s*stop\(\)\s*;\s*else\s*start\(\s*false\s*\)")
_R119_START = re.compile(r"if\s*\(\s*playing\s*&&\s*started\s*\)\s*stop\(\)\s*;\s*else\s*start\(\s*false\s*\)")
_R119_BAR = re.compile(r"if\s*\(\s*iphoneOrIpad\(\)\s*\)\s*showBar\(\)\s*;")

def listen_page_iphone_problem(src):
    """R119. '' when this v2 page-listen script is safe. Else why the first iPhone tap would fail."""
    if _R119_SWALLOW.search(src):
        return "Listen click treats a blocked auto-start (playing, speech not started) as Stop"
    if not _R119_START.search(src):
        return "Listen click does not require speech to have started before Stop"
    if not _R119_BAR.search(src):
        return "iPhone/iPad path does not show Tap to listen before speech has started"
    if "Tap to listen" not in src:
        return "Tap to listen label is missing"
    if "start(true)" not in src:
        return "desktop auto-start on load is missing"
    return ""

def _page_listen_block(text):
    a = text.find("<!-- ph-page-listen:start -->")
    b = text.find("<!-- ph-page-listen:end -->", a if a >= 0 else 0)
    if a < 0 or b < 0: return ""
    return text[a:b]

def listen_iphone_tree_problems(repo):
    """R119 problems in the shared script and every inlined v2 / autoplay listen page. R10 pages are skipped."""
    import os as _os
    repo = str(repo)
    probs = []
    shared = _os.path.join(repo, "scripts", "page_listen_v2.html")
    why = listen_page_iphone_problem(open(shared, encoding="utf-8").read())
    if why: probs.append("scripts/page_listen_v2.html: " + why)
    pages = _os.path.join(repo, "pages")
    for dp, _, fs in _os.walk(pages):
        for name in fs:
            if not name.endswith(".html"): continue
            path = _os.path.join(dp, name)
            rel = _os.path.relpath(path, repo).replace("\\", "/")
            if rel in R10_LOCKED_SHA256: continue
            text = open(path, encoding="utf-8", errors="ignore").read()
            block = _page_listen_block(text)
            auto = 'data-ph-autoplay="1"' in text
            if not auto and 'data-ph-listen-v="2"' not in block: continue
            why = listen_page_iphone_problem(block or text)
            if why: probs.append(rel + ": " + why)
    return probs


# R104b (Steven, Nov 12 2026): an empty Chair Reports section keeps its heading and one placeholder line.
CHAIR_NO_REPORTS = "No reports this week."

def chair_empty_section_problem(html, has_current_reports, archives_only=False):
    """R104b. '' when the Chair Reports section matches the rule; else why it fails.
    has_current_reports True: reports are in the 30-day window, so the placeholder must be absent.
    has_current_reports False: the heading, the placeholder line, and the archives link must be present,
    and no Read Full Report card.
    archives_only True (R179, Dec 5 2:48 AM ET): heading + Archives link only; no placeholder and no report card."""
    if not html:
        return "no html"
    has_heading = ">Committee Chair Reports</span>" in html
    has_placeholder = CHAIR_NO_REPORTS in html
    has_full = ">Read Full Report →</a>" in html
    has_arch = ">Committee Report Archives →</a>" in html
    if archives_only:
        if not has_heading:
            return "Committee Chair Reports heading is missing (the archives-only section was hidden)"
        if has_placeholder:
            return "archives-only Chair Reports section must not show 'No reports this week.'"
        if has_full:
            return "archives-only Chair Reports section still has a Read Full Report card"
        if not has_arch:
            return "Committee Report Archives → link is missing from the archives-only Chair Reports section"
        return ""
    if has_current_reports:
        if has_placeholder:
            return "placeholder shown while a current chair report is in the 30-day window"
        return ""
    if not has_heading:
        return "Committee Chair Reports heading is missing (the empty section was hidden)"
    if not has_placeholder:
        return "empty Chair Reports section has no 'No reports this week.' line"
    if has_full:
        return "empty Chair Reports section still has a Read Full Report card"
    if not has_arch:
        return "Committee Report Archives → link is missing from the empty Chair Reports section"
    return ""


# R122 (Steven, Nov 12 2026): club calendar always supersedes the RPM calendar.
_MON3 = ("Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec")
_FULLM = ("January","February","March","April","May","June","July","August","September","October","November","December")

def _r122_key(name):
    n = re.sub(r"\s+", " ", _h.unescape(name or "")).strip().casefold()
    n = re.sub(r"\s+meeting$", "", n)
    n = n.replace("committee", " ").replace("of directors", " board ").replace("board of directors", "board")
    n = re.sub(r"\s+", " ", n).strip()
    if "board" in n and "direct" in (name or "").casefold():
        return "board"
    if n.startswith("board"):
        return "board"
    if "communication" in n:
        return "communications"
    return n

def _r122_date_phrases(iso):
    """Visible date forms a meetings row might use for YYYY-MM-DD."""
    if not iso or len(str(iso)) < 10:
        return []
    y, m, d = str(iso)[:10].split("-")
    m, d = int(m), int(d)
    return [
        f"{_FULLM[m-1]} {d}, {y}",
        f"{_FULLM[m-1]} {d}",
        f"{_MON3[m-1]} {d}, {y}",
        f"{_MON3[m-1]} {d}",
        f"{m}/{d}/{y}",
        f"{m}/{d}",
    ]

def _r122_time_phrases(start):
    """Visible time forms for '13:00' / '09:00' / '1:00 PM'."""
    if not start:
        return []
    s = str(start).strip()
    if re.search(r"(?i)[ap]m", s):
        return [s]
    m = re.match(r"^(\d{1,2}):(\d{2})$", s)
    if not m:
        return [s]
    h, mi = int(m.group(1)), m.group(2)
    ampm = "AM" if h < 12 else "PM"
    h12 = h % 12 or 12
    return [f"{h12}:{mi} {ampm}", f"{h12}:{mi}{ampm}", f"{h:02d}:{mi}"]

def _r122_meeting_row(html, name):
    """Slice of the Meetings section starting at this meeting's bold title, through the next title or end."""
    key = _r122_key(name)
    sec = html
    h = sec.find(">Committee &amp; Board Meeting Schedules</span>")
    if h < 0:
        h = sec.find(">Committee & Board Meeting Schedules</span>")
    if h >= 0:
        nxt = [x for x in (sec.find('<div class="canonical-section">', h + 10), sec.find('<div class="section04">', h + 10)) if x > 0]
        sec = sec[h:(min(nxt) if nxt else len(sec))]
    for m in re.finditer(r'font-weight:bold;color:#333333;text-align:left;[^>]*>([^<]+)<', sec):
        title = _h.unescape(m.group(1)).strip()
        if _r122_key(title) == key:
            rest = sec[m.start():]
            nxt = re.search(r'font-weight:bold;color:#333333;text-align:left;[^>]*>([^<]+)<', rest[m.end()-m.start():])
            return rest[: (m.end()-m.start() + nxt.start())] if nxt else rest
    return ""

def club_calendar_supersedes_rpm_problems(html, club_meetings, rpm_meetings, overrides=None, notes=None):
    """R122. Return a list of problems when a draft uses an RPM date that conflicts with the club calendar,
    or when MTG_OVERRIDE / MTG_NOTE would apply such a date. club_meetings / rpm_meetings are dicts with
    name, date (YYYY-MM-DD), optional time, optional status. Only CONFIRMED (or unstated) club rows rule;
    RESCHEDULED club rows are not the source of truth."""
    problems = []
    club_by = {}
    for e in club_meetings or []:
        st = (e.get("status") or "CONFIRMED").upper()
        if st and st != "CONFIRMED":
            continue
        k = _r122_key(e.get("name") or e.get("title") or "")
        if not k or not e.get("date"):
            continue
        club_by.setdefault(k, []).append(e)
    rpm_by = {}
    for e in rpm_meetings or []:
        k = _r122_key(e.get("name") or e.get("title") or e.get("committee") or "")
        if not k or not e.get("date"):
            continue
        rpm_by.setdefault(k, []).append(e)

    def _iso(v):
        return str(v)[:10] if v else ""

    def _conflicts(club_list, rpm_list):
        out = []
        for r in rpm_list:
            rd = _iso(r.get("date"))
            if rd and all(_iso(c.get("date")) != rd for c in club_list):
                out.append(r)
        return out

    for k, clubs in club_by.items():
        rpms = rpm_by.get(k) or []
        bad = _conflicts(clubs, rpms)
        if not bad:
            continue
        # Overrides / notes must not adopt a conflicting RPM date.
        for label, blob in (("MTG_OVERRIDE", overrides), ("MTG_NOTE", notes)):
            if not blob:
                continue
            text = blob if isinstance(blob, str) else str(blob)
            text_l = text.casefold()
            if k not in text_l and not any(_r122_key(str(x)) == k for x in (blob.keys() if isinstance(blob, dict) else [])):
                # still scan values
                pass
            for r in bad:
                for phr in _r122_date_phrases(r.get("date")):
                    if phr in text or phr.replace(",", "") in text:
                        # only flag if the club date is not the one being applied exclusively...
                        problems.append(f"{label} uses RPM date {phr} for {k}, which conflicts with the club calendar")
                        break
        # Rendered meetings row must show a club date, not the conflicting RPM date.
        if html:
            # Use the first club meeting's name for row lookup; also try common titles.
            names = [clubs[0].get("name") or k] + [c.get("name") for c in clubs if c.get("name")]
            row = ""
            for n in names:
                row = _r122_meeting_row(html, n)
                if row:
                    break
            if not row:
                continue  # not printed in this issue's Meetings window
            # club date present
            if not any(any(p in row for p in _r122_date_phrases(c.get("date"))) for c in clubs):
                problems.append(f"{names[0]} row does not show the club calendar date")
            for r in bad:
                phrases = _r122_date_phrases(r.get("date"))
                if any(p in row for p in phrases):
                    problems.append(f"{names[0]} row shows RPM date {r.get('date')}, which conflicts with the club calendar")
    # Overrides that name a committee and an RPM-only date even when the meeting is not on the page
    if overrides:
        items = overrides.items() if isinstance(overrides, dict) else []
        for name, val in items:
            k = _r122_key(name)
            clubs = club_by.get(k) or []
            rpms = rpm_by.get(k) or []
            if not clubs or not rpms:
                continue
            text = str(val)
            for r in _conflicts(clubs, rpms):
                if any(p in text for p in _r122_date_phrases(r.get("date"))):
                    if not any(p in text for p in _r122_date_phrases(clubs[0].get("date"))):
                        msg = f"MTG_OVERRIDE for {name} uses RPM date {r.get('date')}, which conflicts with the club calendar"
                        if msg not in problems:
                            problems.append(msg)
    # unique
    out = []
    for p in problems:
        if p not in out:
            out.append(p)
    return out


# R124 (Steven, Nov 13 2026: "Let's combine the individual dates for the 9 day cruise to a range"). A multi-day event is a
# title whose every CONFIRMED calendar occurrence at the same place falls on back-to-back days (one unbroken run of 2+ days,
# one row per day). Calendar-list pages show it as ONE row with a date range instead of a row per day. Weekly or weekday
# series (Tennis, Billiards) have gaps, so they are never collapsed.
def _mday_key(e):
    return (e.get("name", ""), e.get("venue", ""), e.get("place", ""))

def multiday_runs(events):
    """{(name, venue, place): {name, start, end, days, first_start}} for every multi-day run in the calendar feed."""
    from datetime import date as _d, timedelta as _td
    g = {}
    for e in events:
        if e.get("status") != "CONFIRMED" or reserved_only_name(e.get("name")): continue
        g.setdefault(_mday_key(e), []).append(e)
    out = {}
    for k, v in g.items():
        ds = sorted({e["date"] for e in v})
        if len(ds) < 2 or len(ds) != len(v): continue
        dd = [_d.fromisoformat(x) for x in ds]
        if all(b - a == _td(days=1) for a, b in zip(dd, dd[1:])):
            first = min(v, key=lambda e: e["date"])
            out[k] = {"name": k[0], "start": ds[0], "end": ds[-1], "days": len(ds), "first_start": first.get("start")}
    return out

def range_label(start_iso, end_iso):
    """'Monday, Dec 7 – Wednesday, Dec 16, 2026' (start year shown only when the range crosses a year)."""
    from datetime import date as _d
    a, b = _d.fromisoformat(start_iso), _d.fromisoformat(end_iso)
    left = f"{a:%A}, {MON3[a.month-1]} {a.day}" + (f", {a.year}" if a.year != b.year else "")
    return f"{left} \u2013 {b:%A}, {MON3[b.month-1]} {b.day}, {b.year}"

def collapse_multiday(rows, events):
    """Keep the first (earliest) row of each multi-day run, tagged with range_start/range_end/range_first_start; drop the rest.
    The range is the full run in the calendar feed, not clipped to the page window."""
    runs = multiday_runs(events); seen = set(); out = []
    for e in sorted(rows, key=lambda x: (x["date"], x.get("start") or "99:99")):
        k = _mday_key(e)
        if k in runs:
            if k in seen: continue
            seen.add(k); r = runs[k]
            e = dict(e, range_start=r["start"], range_end=r["end"], range_first_start=r["first_start"])
        out.append(e)
    return out  # caller re-sorts for each view

def _mon3_norm(s):
    return re.sub(r"\b(" + "|".join(FULL) + r")\b", lambda m: MON3[FULL.index(m.group(1))], s)

def multiday_range_problems(page_html, events, window):
    """R124 guard on one calendar-list page: each multi-day run that overlaps the page window and is listed on the page must be
    one row (title once; By Name group count (1)) and must show its date range."""
    txt = _mon3_norm(_h.unescape(page_html)); out = []
    for k, r in multiday_runs(events).items():
        if r["end"] < window[0] or r["start"] > window[1]: continue
        t = r["name"]
        if t not in txt: continue
        n = txt.count(t)
        grp = re.search(re.escape(t) + r'<span class="n">\((\d+)\)', txt)
        if grp and grp.group(1) != "1": out.append(f"{t}: By Name group shows ({grp.group(1)}) rows, expected one range row")
        elif not grp and n != 1: out.append(f"{t}: listed {n} times, expected one range row")
        lab = range_label(r["start"], r["end"]); short = re.sub(r", \d{4}$", "", lab)
        if lab not in txt and short not in txt: out.append(f"{t}: date range '{short}' missing")
    return out


# STYLE-RULES R126 (Steven, Nov 13 2026 9:16 PM ET, voice): a Rules Did You Know has a plain-language
# summary intro with key highlights, then the official regulation text exactly once. A contributor
# closing note stays verbatim once after the regulation, next to the Rules PDF link, and is not
# merged into the summary. The same substantial paragraph must not be printed twice in a DYK or
# notice body (the Nov 15 Rule VI.G page had Dave's email quote of G. and the official blockquote).
_R126_MIN = 80  # characters, after normalize; short repeated labels are not a repeat

def _r126_plain(t):
    t = _h.unescape(re.sub(r"<[^>]+>", " ", t or ""))
    t = re.sub(r"\s+", " ", t).strip().lower()
    return re.sub(r"^[a-z]\.\s+", "", t)

def _r126_blocks(html):
    """Visible block texts from a DYK/notice body (content card or main), skipping bylines, sources, nav, scripts."""
    s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", "", html or "", flags=re.I)
    m = re.search(r'<div class="content-card">([\s\S]*?)</div>', s)
    if not m:
        m = re.search(r"<main\b[^>]*>([\s\S]*?)</main>", s, re.I)
    body = m.group(1) if m else s
    body = re.sub(r'<p class="(?:dyk-byline|source|ph-source|credit|byline)"[^>]*>[\s\S]*?</p>', " ", body, flags=re.I)
    body = re.sub(r"<nav\b[\s\S]*?</nav>", " ", body, flags=re.I)
    chunks = re.findall(r"<(?:p|li|h[1-6]|div class=\"ph-detail\")\b[^>]*>([\s\S]*?)</(?:p|li|h[1-6]|div)>", body, re.I)
    out = []
    for c in chunks:
        n = _r126_plain(c)
        if n:
            out.append(n)
    return out

def repeated_regulation_problems(html):
    """Non-empty list if a DYK/notice body prints the same substantial paragraph (or lettered rule) twice."""
    blocks = _r126_blocks(html)
    seen = {}
    problems = []
    for b in blocks:
        if len(b) < _R126_MIN:
            continue
        if b in seen:
            problems.append(f"repeated paragraph ({len(b)} chars): {b[:80]}…")
        else:
            seen[b] = 1
    return problems

def rules_dyk_intro_facts_ok(intro, highlights, rule_text):
    """Numbers, money, and Paragraph references in the intro/highlights must appear in the official rule (no invented facts)."""
    src = rule_text or ""
    blob = " ".join([intro or ""] + [
        (h[0] + " " + h[1]) if isinstance(h, (list, tuple)) and len(h) >= 2 else str(h)
        for h in (highlights or [])
    ])
    facts = re.findall(r"\$\d+(?:\.\d+)?|\bParagraph\s+\d+\b|\b\d+\s+hour\b|\b\d+\s+hours\b", blob, re.I)
    missing = [f for f in facts if f.lower() not in src.lower() and re.sub(r"\s+", " ", f.lower()) not in re.sub(r"\s+", " ", src.lower())]
    # "$50" should match "$50 per hour" in the rule
    missing = [f for f in missing if f.lstrip("$") not in re.sub(r"[^\d.]", " ", src)]
    return not missing, missing

def rules_dyk_r126_parts(item):
    """Card inner HTML (intro, highlight list, official rule once, byline) and the after-card closing note (if any)."""
    import html as _html
    intro = (item.get("intro") or "").strip()
    highlights = item.get("highlights") or []
    if not intro or not highlights or not item.get("rule_items"):
        raise ValueError("R126: item needs intro, highlights, and rule_items")
    rule_src = " ".join(t for _, t in item["rule_items"])
    ok, missing = rules_dyk_intro_facts_ok(intro, highlights, rule_src)
    if not ok:
        raise ValueError(f"R126: intro/highlights have facts not in the official rule: {missing}")
    rp = _html.escape(item["rule_pdf"])
    lis = []
    for h in highlights:
        lead, rest = (h[0], h[1]) if isinstance(h, (list, tuple)) and len(h) >= 2 else ("", str(h))
        lis.append(f'<li style="margin:0 0 8px 0"><strong>{_html.escape(lead)}:</strong> {_html.escape(rest)}</li>')
    card = (
        f'<p class="dyk-rule-intro">{_html.escape(intro)}</p>'
        + '<ul class="dyk-rule-highlights" style="margin:12px 0 16px 1.2em;padding:0">' + "".join(lis) + "</ul>"
        + '<blockquote class="dyk-full-rule" style="border-left:4px solid #2d5016;background:#f3f8ee;padding:12px 16px;margin:16px 0">'
        + f'<p style="margin:0 0 8px 0;"><strong><a class="dyk-rule-heading" href="{rp}" style="color:#3A6B1A">{_html.escape(item["rule_heading"])}</a></strong></p>'
        + "".join(f'<p style="margin:0;"><strong>{_html.escape(l)}</strong> {_html.escape(txt)}</p>' for l, txt in item["rule_items"])
        + "</blockquote>"
        + f'<p class="dyk-byline">{_html.escape(item["byline"])}</p>'
    )
    note = (item.get("closing_note") or "").strip()
    after = ""
    if note:
        # Keep the note verbatim; only turn "the full document" into the official PDF link (same as the prior page).
        linked = _html.escape(note).replace("the full document", f'<a href="{rp}" style="color:#3A6B1A">the full document</a>', 1)
        after = f'<p class="source dyk-dave-note">{linked}</p>\n'
    return card, after

def rules_dyk_r126_problems(html, item):
    """'' when the page matches R126 (intro, highlights, official rule once, optional note once). Else a reason."""
    if not item.get("intro") or not item.get("rule_items"):
        return ""
    reps = repeated_regulation_problems(html)
    if reps:
        return "; ".join(reps)
    rule = _r126_plain(" ".join(t for _, t in item["rule_items"]))
    body = _r126_plain(html)
    if rule and body.count(rule) != 1:
        return f"official rule text appears {body.count(rule)} time(s), want 1"
    if _r126_plain(item["intro"]) not in body:
        return "summary intro is missing"
    for h in item.get("highlights") or []:
        rest = h[1] if isinstance(h, (list, tuple)) and len(h) >= 2 else str(h)
        if _r126_plain(rest) not in body:
            return f"highlight missing: {rest[:60]}"
    note = (item.get("closing_note") or "").strip()
    if note:
        n = _r126_plain(note)
        if body.count(n) != 1:
            return f"closing note appears {body.count(n)} time(s), want 1"
        # The note must sit after the official rule and next to the PDF link, not in the intro.
        intro_html = re.search(r'class="dyk-rule-intro"[^>]*>([\s\S]*?)</p>', html or "")
        if intro_html and _r126_plain(note) in _r126_plain(intro_html.group(1)):
            return "closing note must not be merged into the summary intro"
        if "dyk-dave-note" not in (html or "") or "dyk-rules-link" not in (html or ""):
            return "closing note and Rules PDF link must both be present after the regulation"
    return ""


# ---------------------------------------------------------------------------
# R127 / R128 (Steven, Nov 14 2026): the archive lists only shipped issues;
# the current week's issue is added the following week, after it has been sent.
# Source of truth: archive/sent-issues.json (status=shipped).
# R129 (Steven, Nov 14 2026): no faint white seam lines in the green masthead
# on either side of the "Palm Hill Country Club" title.
# R130 (Steven, Nov 14 2026 5:58 PM ET): a Community Notice that ran in the
# previous sent issue is dropped from the current issue unless Steven keeps
# it by name. Applies from Nov 15; frozen earlier archive issues are not checked.
# ---------------------------------------------------------------------------
import json as _json
from pathlib import Path as _Path

SENT_ISSUES_REL = "archive/sent-issues.json"
ARCHIVE_ITEMS_REL = "archive/archive-items.json"
ARCHIVE_INDEX_REL = "pages/archive/archive-index.json"
ARCHIVE_HOME_REL = "pages/archive/index.html"
MASTHEAD_GREEN = "#2D5016"
# Steven Nov 14 2026 10:01 AM ET: keep the original palm centering (each palm
# centered in a 50% side cell, title cell width 1%). Do not change those
# widths — a first fix that used 100px palm cells moved the palms, and
# dropping the 1% title width also shifted them. The visible seam is closed
# by collapsing cell spacing and painting every masthead layer #2D5016, so a
# 1px client gap cannot show the pale card background.
MASTHEAD_TABLE_OPEN = re.compile(
    r'(<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;)(?:border-spacing:0;)?(background:#2D5016;">)'
)
# Previous R129 attempt used fixed 100px / 60px palm cells. Steven rejected
# that placement; rewrite those back to the original 50% centering and the
# original 1% title cell, then add only the seam-safe spacing/backgrounds.
MASTHEAD_OLDFIX_PALM_CSS = re.compile(
    r"\.header-palm-cell\s*\{\s*width:\s*60px\s*!important\s*;\s*\}"
)
MASTHEAD_OLDFIX_PALM_TD = re.compile(
    r'<td class="header-palm-cell" width="100" align="center" valign="middle" bgcolor="#2D5016" '
    r'style="width:100px;height:105px;background:#2D5016;padding:0;border:0;font-size:0;line-height:0;">'
)
MASTHEAD_PALM_TD = (
    '<td class="header-palm-cell" width="50%" align="center" valign="middle" bgcolor="#2D5016" '
    'style="width:50%;height:105px;background:#2D5016;">'
)
MASTHEAD_OLDFIX_TITLE_TD = (
    '<td align="center" valign="middle" bgcolor="#2D5016" '
    'style="white-space:nowrap;height:105px;background:#2D5016;color:#ffffff;text-align:center;padding:0 8px;">'
)
MASTHEAD_TITLE_TD_ORIGINAL = (
    '<td width="1%" align="center" valign="middle" bgcolor="#2D5016" '
    'style="width:1%;white-space:nowrap;height:105px;background:#2D5016;color:#ffffff;text-align:center;">'
)
# A later attempt dropped the 1% title width (which also shifted the palms).
MASTHEAD_NOTITLEWIDTH_TD = (
    '<td align="center" valign="middle" bgcolor="#2D5016" '
    'style="white-space:nowrap;height:105px;background:#2D5016;color:#ffffff;text-align:center;">'
)


def _repo_root(repo=None):
    if repo: return _Path(repo)
    return _Path(__file__).resolve().parents[1]


def load_sent_issues(repo=None):
    """Return the shipped-issue records from archive/sent-issues.json."""
    p = _repo_root(repo) / SENT_ISSUES_REL
    data = _json.loads(p.read_text(encoding="utf-8"))
    return [i for i in data.get("issues", []) if i.get("status", "shipped") == "shipped"]


def load_known_sent_unconfirmed(repo=None):
    p = _repo_root(repo) / SENT_ISSUES_REL
    data = _json.loads(p.read_text(encoding="utf-8"))
    return [i for i in data.get("issues", []) if i.get("status") == "sent-copy-unconfirmed"]


def archive_listed_dates(repo=None):
    """Issue dates listed on the published archive index (JSON + home page + curated items)."""
    root = _repo_root(repo)
    dates = set()
    items = root / ARCHIVE_ITEMS_REL
    if items.exists():
        data = _json.loads(items.read_text(encoding="utf-8"))
        for i in data.get("issues", []):
            if i.get("date"): dates.add(i["date"])
    idx = root / ARCHIVE_INDEX_REL
    if idx.exists():
        data = _json.loads(idx.read_text(encoding="utf-8"))
        for i in data.get("issues", []):
            if i.get("date"): dates.add(i["date"])
    home = root / ARCHIVE_HOME_REL
    if home.exists():
        t = home.read_text(encoding="utf-8")
        dates.update(re.findall(r"archive/issues/(\d{4}-\d{2}-\d{2})\.html", t))
        dates.update(re.findall(r'href="issues/(\d{4}-\d{2}-\d{2})\.html"', t))
    return dates


def archive_unsent_or_current_week_problems(repo=None, current=None):
    """R127: fail if the archive index lists an unsent issue, or one dated the current week or later."""
    root = _repo_root(repo)
    current = current or current_issue(root)
    shipped = {i["date"] for i in load_sent_issues(root)}
    hits = []
    for d in sorted(archive_listed_dates(root), reverse=True):
        if d not in shipped:
            hits.append(f"{d} is in the archive index but is not marked shipped in {SENT_ISSUES_REL}")
        if d >= current:
            hits.append(f"{d} is in the archive index but is the current week's issue or later ({current}); add it the following week, after it has been sent")
    return hits


def archive_missing_sent_problems(repo=None, current=None):
    """R128: fail if a shipped issue older than the current week is missing from the archive index or has no frozen page."""
    root = _repo_root(repo)
    current = current or current_issue(root)
    listed = archive_listed_dates(root)
    hits = []
    for i in load_sent_issues(root):
        d = i["date"]
        if d >= current:
            continue  # R127: do not require (or allow) the current week in the archive yet
        if d not in listed:
            hits.append(f"{d} (Vol. {i.get('volume')}, No. {i.get('number')}) is shipped but missing from the archive index")
        page = root / "pages" / "archive" / "issues" / f"{d}.html"
        if not page.exists():
            hits.append(f"{d}: frozen archive issue page pages/archive/issues/{d}.html is missing")
    return hits


def fix_masthead_seams(html):
    """R129: keep original 50%/1%/50% palm placement; add border-spacing:0 so a 1px gap cannot show white."""
    if not html or "header-palm-cell" not in html:
        return html
    # Undo the rejected 100px / 60px palm placement, if present.
    html = MASTHEAD_OLDFIX_PALM_CSS.sub(
        ".header-palm-cell { width:50% !important; }",
        html,
    )
    html = MASTHEAD_OLDFIX_PALM_TD.sub(MASTHEAD_PALM_TD, html)
    # Restore the original 1% title cell (from the 100px fixer or the
    # short-lived "drop the 1%" attempt) so palm positions stay put.
    html = html.replace(MASTHEAD_OLDFIX_TITLE_TD, MASTHEAD_TITLE_TD_ORIGINAL, 1)
    html = html.replace(MASTHEAD_NOTITLEWIDTH_TD, MASTHEAD_TITLE_TD_ORIGINAL, 1)
    # Collapse cell spacing and keep every layer of the banner green so a
    # client gap cannot show the pale #FBFDF9 card. Column widths stay
    # 50% / 1% / 50% — Steven, Nov 14 2026 10:01 AM ET, keep the original
    # more-balanced palm centering.
    html = MASTHEAD_TABLE_OPEN.sub(
        r"\1border-spacing:0;\2",
        html,
        count=1,
    )
    return html


def masthead_seam_problems(html):
    """R129: fail if original palm placement is lost, or if a masthead gap could show a pale background.

    50% palm cells and the 1% title cell are required (Steven, Nov 14 2026
    10:01 AM ET: keep the original, more balanced palm centering). The
    guard forbids the rejected 100px palm cells, a missing green
    background, and a missing border-spacing:0 on the banner table.
    """
    if not html or "header-palm-cell" not in html:
        return []
    hits = []
    if MASTHEAD_OLDFIX_PALM_CSS.search(html) or re.search(
        r"\.header-palm-cell\s*\{[^}]*width:\s*60px\s*!important", html
    ):
        hits.append("mobile CSS sets a fixed 60px palm cell (use 50% so palms stay in their original positions)")
    palms = re.findall(r'<td class="header-palm-cell"[^>]*>', html)
    for td in palms:
        if re.search(r'width="100"|width:\s*100px', td):
            hits.append("a palm cell uses a fixed 100px width (use 50% so palms stay in their original positions)")
            break
    if len(palms) >= 2 and not all(re.search(r'width="50%"|width:\s*50%', td) for td in palms):
        hits.append("palm cells must keep width 50% so they stay centered as in the original banner")
    # Title cell must keep width 1% — dropping it shifts the palms.
    i = html.find('class="header-palm-cell"')
    chunk = html[max(0, i - 200): i + 1800] if i >= 0 else html
    if 'width="1%"' not in chunk and "width:1%" not in chunk:
        hits.append("the title cell is missing width 1% (needed so palms stay in their original positions)")
    m = re.search(
        r'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="([^"]*)">\s*<tr>\s*<td class="header-palm-cell"',
        html,
    )
    if m:
        style = m.group(1)
        if "border-spacing:0" not in style:
            hits.append("the masthead table is missing border-spacing:0")
        # R132 (Nov 14 2026): the inner table no longer paints its own green;
        # only the wrapping masthead cell does (masthead_single_paint_problems).
    else:
        if 'class="header-palm-cell"' in html and "border-spacing:0" not in html:
            hits.append("the masthead table is missing border-spacing:0")
    return hits


# ---------------------------------------------------------------------------
# R131 (Steven, Nov 14 2026, evening ET, chat: "the listen speaker icons on the main page are ? question marks instead of speakers." ... "these issues are only on the ipphone", then "gmail"): in the Gmail app on iPhone the Listen
# speaker icons on the main page showed as "?" (broken-image) boxes, while the
# section icons and palms loaded. The Listen icon was the only image used many
# times (11x) and the only one shrunk ~21x: a 512x512, 236 KB RGBA PNG shown at
# 24px, with negative margins. Gmail fetches every image through its image
# proxy; the email now uses a small pre-sized 48x48 (2x for 24px) PNG at a new
# URL (so no cached proxy failure for the old URL can be reused). Size, place
# and margins on the page stay exactly as before (dropping the -3px margins
# made every Listen row 3-5px taller on the laptop). The old 512px file stays
# published so archived as-sent issues keep working.
LISTEN_ICON_URL = "https://palmhillnews.vercel.app/assets/images/phnews/v4/speaker-read-aloud-green-gold-48-v1.png"
LISTEN_ICON_REL = "public/assets/images/phnews/v4/speaker-read-aloud-green-gold-48-v1.png"
LISTEN_ICON_MAX_BYTES = 20000
LISTEN_ICON_MAX_PX = 48
LISTEN_IMG_RE = re.compile(r'<img[^>]*speaker-read-aloud[^>]*>')


def listen_icon_problems(html, repo=None):
    """R131: every Listen speaker icon in the email is the small pre-sized 48px PNG (file in the repo, <= 20 KB)."""
    if not html:
        return []
    hits = []
    imgs = LISTEN_IMG_RE.findall(html)
    for tag in imgs:
        m = re.search(r'src="([^"]+)"', tag)
        if not m or m.group(1) != LISTEN_ICON_URL:
            hits.append(f"Listen icon uses {m.group(1) if m else '(no src)'}; use the 48px icon {LISTEN_ICON_URL}")
            break
    if imgs:
        f = _repo_root(repo) / LISTEN_ICON_REL
        if not f.exists():
            hits.append(f"Listen icon file {LISTEN_ICON_REL} is missing from the repo")
        else:
            if f.stat().st_size > LISTEN_ICON_MAX_BYTES:
                hits.append(f"Listen icon file is {f.stat().st_size} bytes (max {LISTEN_ICON_MAX_BYTES})")
            import struct
            head = f.read_bytes()[:24]
            if head[:8] != b"\x89PNG\r\n\x1a\n":
                hits.append("Listen icon file is not a PNG")
            else:
                w, h = struct.unpack(">II", head[16:24])
                if w > LISTEN_ICON_MAX_PX or h > LISTEN_ICON_MAX_PX:
                    hits.append(f"Listen icon file is {w}x{h}px (max {LISTEN_ICON_MAX_PX}px)")
    return hits


# ---------------------------------------------------------------------------
# R132 (Steven, Nov 14 2026, evening ET, chat: "the two lines on either side of the palm tree header are there", iPhone Gmail app only): two faint lines still showed on either
# side of the masthead title in the Gmail app on iPhone after R129. Gmail iOS
# shrinks the 660px email to fit the phone, so the 50%/1%/50% cell edges land on
# fractional pixels; each cell painted its own #2D5016 and the anti-aliased cell
# edges left a faint line at both title-cell edges (reproduced in a WebKit render
# scaled to iPhone width). Fix: the inner banner table and its three cells paint
# nothing; only the one wrapping masthead cell paints #2D5016, so there is no
# painted edge inside the banner. Widths stay 50% / 1% / 50% (R129: Steven's
# original palm centering).
MASTHEAD_WRAP_TD = '<td bgcolor="#2D5016" height="105" style="height:105px;background:#2D5016;'
_MASTHEAD_INNER_RE = re.compile(
    r'(<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;border-spacing:0;[^"]*">\s*<tr>\s*<td class="header-palm-cell".*?</tr>\s*</table>)',
    re.S,
)


def _masthead_inner(html):
    i = html.find(MASTHEAD_WRAP_TD)
    if i < 0:
        return None
    m = _MASTHEAD_INNER_RE.search(html, i)
    return m


def fix_masthead_single_paint(html):
    """R132: strip #2D5016 from the inner banner table and its cells; the wrapping cell keeps it."""
    if not html or "header-palm-cell" not in html:
        return html
    m = _masthead_inner(html)
    if not m:
        return html
    inner = m.group(1)
    new = inner.replace(' bgcolor="#2D5016"', "").replace("background:#2D5016;", "")
    return html[: m.start(1)] + new + html[m.end(1):]


def masthead_single_paint_problems(html):
    """R132: fail unless only the wrapping masthead cell paints the green (no painted cell edges in the banner)."""
    if not html or "header-palm-cell" not in html:
        return []
    if MASTHEAD_WRAP_TD not in html:
        return ["the masthead wrapping cell must paint #2D5016 (bgcolor and background)"]
    m = _masthead_inner(html)
    if not m:
        return ["could not find the masthead banner table (border-spacing:0, palm cells) inside the green wrapping cell"]
    inner = m.group(1).lower()
    hits = []
    if "bgcolor=" in inner or "background" in inner:
        hits.append("the masthead banner table or one of its cells paints its own background (Gmail iOS shows a faint line at each painted cell edge); only the wrapping cell may paint #2D5016")
    if inner.count('width="50%"') != 2 or 'width="1%"' not in inner:
        hits.append("masthead cells must stay 50% / 1% / 50% (R129 palm centering)")
    return hits


# ---------------------------------------------------------------------------
# R193 (Steven and Mabel, Dec 17 2026; revised Dec 18): side images and an
# optional holiday greeting come from one theme list. The gold bar always
# keeps the standard tagline. A celebration theme replaces the two side
# images and adds its greeting as its own white row directly under the
# volume/address/time row, bold italic red. The default theme adds no row
# and does not rewrite HTML, so already-sent issues stay byte for byte.
# Add a future celebration by appending a dict to MASTHEAD_THEMES
# (from/through and/or issues, images, greeting, optional greeting_color).
# Christmas 2026 (Dec 20; Dec 27 uses new-year-2027): identical poinsettias. The right
# file is a horizontal flip of the left file (Outlook and Gmail often strip
# CSS scaleX). Greeting: "Merry Christmas and Happy Holidays" in #9B1B1B.
# ---------------------------------------------------------------------------
MASTHEAD_SIDE_BASE = "https://palmhillnews.vercel.app/assets/images/phnews/v2/"
MASTHEAD_PALM_FILE = "masthead-palm-hd-320x334-v1.png"
MASTHEAD_POINSETTIA_LEFT = "masthead-poinsettia-hd-320x334-v1.png"
MASTHEAD_POINSETTIA_RIGHT = "masthead-poinsettia-hd-320x334-v1-mirror.png"
MASTHEAD_FIREWORK_LEFT = "masthead-fw-willow-white-hd-320x334-v1.png"
MASTHEAD_FIREWORK_RIGHT = "masthead-fw-willow-white-hd-320x334-v1-mirror.png"
MASTHEAD_STANDARD_GREETING = (
    "A look at upcoming events, meetings, maintenance notices, useful resources and helpful links"
)
MASTHEAD_GREETING_COLOR = "#9B1B1B"
MASTHEAD_DEFAULT_THEME = {
    "id": "default",
    "left": MASTHEAD_PALM_FILE,
    "right": MASTHEAD_PALM_FILE,
    "css_flip_right": True,
    "greeting": None,
}
# from/through are inclusive issue dates. issues lists extra dates outside that
# range (a one-day celebration, or an override that should not use the range).
# greeting is the white-row text. greeting_color defaults to #9B1B1B.
MASTHEAD_THEMES = (
    {
        "id": "christmas-2026",
        "from": "2026-12-20",
        "through": "2026-12-20",  # Dec 27 moves to new-year-2027 (Steven, Dec 18 2026: Style 5W)
        "issues": (),
        "left": MASTHEAD_POINSETTIA_LEFT,
        "right": MASTHEAD_POINSETTIA_RIGHT,
        "css_flip_right": False,
        "greeting": "Merry Christmas and Happy Holidays",
        "greeting_color": "#9B1B1B",
        # R193 Easter egg (Steven, Dec 20 2026, voice call): on the listed issues only, the greeting text and both
        # side poinsettias link to the Pinellas County Christmas lights driving routes. The look does not change
        # (same greeting color, no underline, no image border). Listed by issue, so Dec 27 does not inherit it.
        "easter_egg": {
            "issues": ("2026-12-20",),
            "href": "https://holidaylightcontest.com/pinellas-county-christmas-lights-map-and-driving-routes/",
            "title": "Pinellas County Christmas Lights Driving Routes",
        },
    },
    {
        # R193 New Year 2027 (Steven, Dec 18 2026): Style 5W, the multicolored chrysanthemum willow firework
        # with white core and tips, on both sides (right file = pixel-exact mirror), greeting "Happy New Year 2027"
        # in #8B6914. Dec 27 2026 only. No Easter egg.
        "id": "new-year-2027",
        "from": "2026-12-27",
        "through": "2026-12-27",
        "issues": (),
        "left": MASTHEAD_FIREWORK_LEFT,
        "right": MASTHEAD_FIREWORK_RIGHT,
        "css_flip_right": False,
        "greeting": "Happy New Year 2027",
        "greeting_color": "#8B6914",
    },
)
R193_FROM = "2026-12-20"  # first configured holiday issue; matching is MASTHEAD_THEMES
R193_GUARD = "masthead_theme_problems"
_HEADER_PALM_IMG_RE = re.compile(r'<img class="header-palm"[^>]*>')
_GOLD_GREETING_RE = re.compile(
    r'(<span style="font:italic 13px/18px Georgia,serif;color:#ffffff;">)([^<]*)(</span>)'
)
_VOL_ROW_RE = re.compile(
    r'<tr><td bgcolor="#EAF4E4" height="21" style="height:21px;background:#EAF4E4;padding:0;color:#3e513f;">.*?</table></td></tr>',
    re.S,
)
_GREETING_ROW_RE = re.compile(
    r'<tr><td bgcolor="#FBFDF9" align="center" style="background:#FBFDF9;padding:5px 16px 5px 16px;text-align:center;border-top:1px solid #d9e6d0;">'
    r'<span style="font:italic 700 15px/20px Georgia,serif;color:(#[0-9A-Fa-f]{6});letter-spacing:0\.3px;white-space:nowrap;">(?:<a\b[^>]*>)?([^<]*)(?:</a>)?</span></td></tr>'
)
# R193 Easter egg: a side image wrapped in its link (the anchor directly around one header-palm <img>).
_SIDE_EGG_WRAP_RE = re.compile(r'<a\b[^>]*>(<img class="header-palm"[^>]*>)</a>')


def _png_decode(path):
    """Decode an 8-bit non-interlaced RGB or RGBA PNG. Returns (w, h, channels, rows)."""
    import struct
    import zlib
    data = _Path(path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    pos, width, height, bit, color, inter, idat = 8, None, None, None, None, None, []
    while pos + 8 <= len(data):
        ln, typ = struct.unpack(">I4s", data[pos:pos + 8])
        pos += 8
        chunk = data[pos:pos + ln]
        pos += ln + 4
        if typ == b"IHDR":
            width, height, bit, color, _comp, _filt, inter = struct.unpack(">IIBBBBB", chunk[:13])
        elif typ == b"IDAT":
            idat.append(chunk)
        elif typ == b"IEND":
            break
    if bit != 8 or inter != 0 or color not in (2, 6):
        raise ValueError(f"unsupported PNG {width}x{height} bit={bit} color={color} interlace={inter}")
    ch = 4 if color == 6 else 3
    raw = zlib.decompress(b"".join(idat))
    stride, rows, i, prev = width * ch, [], 0, bytearray(width * ch)

    def _paeth(a, b, c):
        p = a + b - c
        pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
        if pa <= pb and pa <= pc:
            return a
        return b if pb <= pc else c

    for _y in range(height):
        filt = raw[i]
        i += 1
        row = bytearray(raw[i:i + stride])
        i += stride
        if filt == 1:
            for x in range(stride):
                left = row[x - ch] if x >= ch else 0
                row[x] = (row[x] + left) & 255
        elif filt == 2:
            for x in range(stride):
                row[x] = (row[x] + prev[x]) & 255
        elif filt == 3:
            for x in range(stride):
                left = row[x - ch] if x >= ch else 0
                row[x] = (row[x] + ((left + prev[x]) // 2)) & 255
        elif filt == 4:
            for x in range(stride):
                a = row[x - ch] if x >= ch else 0
                b = prev[x]
                c = prev[x - ch] if x >= ch else 0
                row[x] = (row[x] + _paeth(a, b, c)) & 255
        elif filt != 0:
            raise ValueError(f"bad PNG filter {filt}")
        rows.append(bytes(row))
        prev = row
    if i != len(raw):
        raise ValueError("trailing PNG image data")
    return width, height, ch, rows


def _flip_png_rows(rows, channels, width):
    out = []
    for row in rows:
        buf = bytearray(len(row))
        for x in range(width):
            buf[(width - 1 - x) * channels:(width - x) * channels] = row[x * channels:(x + 1) * channels]
        out.append(bytes(buf))
    return out


def _masthead_side_imgs(html):
    return _HEADER_PALM_IMG_RE.findall(html or "")


def _theme_matches(theme, issue):
    if not issue:
        return False
    if issue in (theme.get("issues") or ()):
        return True
    start, end = theme.get("from"), theme.get("through")
    if start and issue >= start and (not end or issue <= end):
        return True
    return False


def masthead_theme(issue):
    """Side images and optional red greeting row for an issue date. Default is palms and no extra row."""
    for theme in MASTHEAD_THEMES:
        if _theme_matches(theme, issue):
            return theme
    return MASTHEAD_DEFAULT_THEME


def _theme_greeting_color(theme):
    color = theme.get("greeting_color") or MASTHEAD_GREETING_COLOR
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", color or ""):
        return MASTHEAD_GREETING_COLOR
    return color


def masthead_easter_egg(issue):
    """R193 Easter egg for an issue: the theme's easter_egg dict when the issue is listed in it, else None."""
    theme = masthead_theme(issue)
    egg = theme.get("easter_egg")
    if not egg or not issue or issue not in (egg.get("issues") or ()):
        return None
    return egg


def _easter_egg_hrefs():
    return {t["easter_egg"]["href"] for t in MASTHEAD_THEMES if t.get("easter_egg")}


def _egg_greeting_link(text, color, egg):
    safe = _h.escape(text, quote=False)
    return (
        f'<a href="{_h.escape(egg["href"], quote=True)}" target="_blank" rel="noopener" '
        f'title="{_h.escape(egg["title"], quote=True)}" style="color:{color};text-decoration:none;">{safe}</a>'
    )


def _egg_side_link(tag, egg):
    if not re.search(r'\bborder="0"', tag):
        tag = tag[:-1].rstrip() + ' border="0">'  # keep class="header-palm" first so the side-image regex still matches
    return (
        f'<a href="{_h.escape(egg["href"], quote=True)}" target="_blank" rel="noopener" '
        f'title="{_h.escape(egg["title"], quote=True)}" style="text-decoration:none;">{tag}</a>'
    )


def _unwrap_side_eggs(html):
    """Remove any Easter-egg anchor around a side image, so a second pass (or another issue) never nests links."""
    hrefs = _easter_egg_hrefs()
    def drop(m):
        return m.group(1) if any(f'href="{h}"' in m.group(0) for h in hrefs) else m.group(0)
    return _SIDE_EGG_WRAP_RE.sub(drop, html)


def _greeting_row_html(text, color, egg=None):
    """The greeting row: bold italic Georgia 15px/20px, centered, red by default.
    Steven, Dec 18 2026 7:16 PM ET: the row was too high, so vertical padding is 3px above and below the
    20px line. Background is the R97 email near-white #FBFDF9 (not pure #FFFFFF), because publish_issue.py adds
    this row to the SEND copy AFTER the R97 tint pass."""
    safe = _h.escape(text, quote=False)
    return (
        '<tr><td bgcolor="#FBFDF9" align="center" style="background:#FBFDF9;padding:5px 16px 5px 16px;text-align:center;border-top:1px solid #d9e6d0;">'
        f'<span style="font:italic 700 15px/20px Georgia,serif;color:{color};letter-spacing:0.3px;white-space:nowrap;">'
        + (_egg_greeting_link(text, color, egg) if egg else safe)
        + "</span></td></tr>"
    )


def _side_img_tag(tag, filename, css_flip):
    tag = re.sub(r'\bsrc="[^"]*"', 'src="' + MASTHEAD_SIDE_BASE + filename + '"', tag, count=1)
    tag = re.sub(r';?\s*transform\s*:\s*scaleX\(\s*-1\s*\)\s*;?', "", tag)
    tag = re.sub(r'style="([^"]*)"', lambda m: 'style="' + m.group(1).strip().strip(";") + ';"', tag)
    if css_flip:
        tag = tag.replace('margin:auto;"', 'margin:auto;transform:scaleX(-1);"')
    return tag


def _gold_greetings(html):
    return _GOLD_GREETING_RE.findall(html or "")


def _place_greeting_row(html, row):
    """Insert the greeting row once, directly under the volume/address/time row. A second pass replaces it.
    Steven, Dec 18 2026 10:13 PM ET: when a greeting row is present, narrow the white gap beneath it by
    tightening the body cell's top padding from 16px to 4px so the greeting sits evenly above the first header."""
    vol = _VOL_ROW_RE.search(html or "")
    if not vol:
        return html
    tail = html[vol.end():]
    existing = re.match(r"(\s*)" + _GREETING_ROW_RE.pattern, tail)
    if existing:
        rest = re.sub(r'^(\s*<tr><td style="padding:)(?:16px 20px|4px 20px 16px 20px);">', r'\g<1>0px 20px 16px 20px;">', tail[existing.end():], count=1)
        return html[:vol.end()] + existing.group(1) + row + rest
    tail = re.sub(r'^(\s*<tr><td style="padding:)(?:16px 20px|4px 20px 16px 20px);">', r'\g<1>0px 20px 16px 20px;">', tail, count=1)
    return html[:vol.end()] + "\n  " + row + tail


def apply_masthead_theme(html, issue):
    """R193: a celebration theme sets both side images and adds the red greeting row under the volume row.
    The gold bar stays the standard tagline. The default theme leaves the HTML byte for byte."""
    theme = masthead_theme(issue)
    if not html or theme.get("id") == "default" or not theme.get("greeting"):
        return html
    html = _unwrap_side_eggs(html)
    egg = masthead_easter_egg(issue)
    matches = list(_HEADER_PALM_IMG_RE.finditer(html))
    if len(matches) >= 2:
        specs = ((theme["left"], False), (theme["right"], bool(theme.get("css_flip_right"))))
        for match, (filename, flip) in zip(reversed(matches[:2]), reversed(specs)):
            tag = _side_img_tag(match.group(0), filename, flip)
            if egg:
                tag = _egg_side_link(tag, egg)  # R193 Easter egg: both side images link, look unchanged
            html = html[:match.start()] + tag + html[match.end():]
    row = _greeting_row_html(theme["greeting"], _theme_greeting_color(theme), egg)
    return _place_greeting_row(html, row)


def masthead_easter_egg_problems(html, issue=None):
    """R193 Easter egg (Steven, Dec 20 2026): on an issue listed in the theme's easter_egg, the greeting text and both side
    images link to the egg URL (new tab, tooltip, no underline, link color = the greeting color, images border="0").
    Every other issue, including later issues of the same theme (Dec 27) and unthemed issues, carries no egg link."""
    if not html:
        return []
    hits = []
    egg = masthead_easter_egg(issue)
    hrefs = _easter_egg_hrefs()
    if not egg:
        for href in sorted(hrefs):
            if href in html:
                hits.append(f"R193 Easter egg: {issue or 'this issue'} is not an Easter-egg issue and must not link {href}")
        return hits
    theme = masthead_theme(issue)
    color = _theme_greeting_color(theme)
    want_text = _egg_greeting_link(theme["greeting"], color, egg)
    if html.count(want_text) != 1:
        hits.append(f"R193 Easter egg: the greeting {theme['greeting']!r} must be one link to {egg['href']} in {color} with no underline and the tooltip {egg['title']!r}")
    imgs = _masthead_side_imgs(html)
    if len(imgs) != 2:
        hits.append(f"R193 Easter egg: the masthead must have exactly 2 side images, found {len(imgs)}")
    for n, tag in enumerate(imgs, 1):
        if _egg_side_link(tag, egg) not in html:
            hits.append(f"R193 Easter egg: side image {n} must be wrapped in the link to {egg['href']} with the tooltip {egg['title']!r}")
        if not re.search(r'\bborder="0"', tag):
            hits.append(f"R193 Easter egg: side image {n} must carry border=\"0\"")
    if html.count(egg["href"]) != 3:
        hits.append(f"R193 Easter egg: {egg['href']} must appear exactly 3 times (greeting + both side images), found {html.count(egg['href'])}")
    return hits


def masthead_theme_problems(html, issue=None):
    """R193: a themed issue keeps the gold-bar tagline and adds one red greeting row under the volume row.
    Every other issue keeps palms, the standard tagline, and no greeting row."""
    if not html or 'class="header-palm"' not in html:
        return []
    theme = masthead_theme(issue)
    imgs = _masthead_side_imgs(html)
    hits = []
    if len(imgs) != 2:
        hits.append(f"R193: the masthead must have exactly 2 side images, found {len(imgs)}")
        return hits
    gold = [text for _open, text, _close in _gold_greetings(html)]
    rows = _GREETING_ROW_RE.findall(html)
    if theme.get("id") == "default" or not theme.get("greeting"):
        for other in MASTHEAD_THEMES:
            if other.get("greeting") and other["greeting"] in html:
                hits.append(f"R193: {issue or 'this issue'} has no holiday greeting row")
            if other["left"] != MASTHEAD_PALM_FILE and other["left"] in html:
                hits.append(f"R193: {issue or 'this issue'} keeps the palm side images")
            if other["right"] != MASTHEAD_PALM_FILE and other["right"] not in (other["left"],) and other["right"] in html:
                hits.append(f"R193: {issue or 'this issue'} keeps the palm side images")
        if rows:
            hits.append("R193: an unthemed issue must not have a holiday greeting row")
        if MASTHEAD_PALM_FILE in html:
            if html.count(MASTHEAD_PALM_FILE) != 2:
                hits.append("R193: the default masthead keeps both 320px palm images")
            if "scaleX(-1)" not in imgs[1]:
                hits.append("R193: the default masthead still mirrors the right palm with CSS scaleX(-1)")
            if "scaleX" in imgs[0]:
                hits.append("R193: the left palm is not flipped")
        if gold and gold[0] != MASTHEAD_STANDARD_GREETING:
            hits.append("R193: the gold bar must keep the standard tagline")
        elif 'bgcolor="#8B6914"' in html and MASTHEAD_STANDARD_GREETING not in html:
            hits.append("R193: the gold bar must keep the standard tagline")
        return hits
    if theme["left"] not in imgs[0] or (theme["left"] != theme["right"] and theme["right"] in imgs[0]):
        hits.append(f"R193: the left side image must be {theme['left']}")
    if theme["right"] not in imgs[1]:
        hits.append(f"R193: the right side image must be {theme['right']}")
    if not theme.get("css_flip_right"):
        for n, tag in enumerate(imgs, 1):
            if "scaleX" in tag or "transform" in tag:
                hits.append(f"R193: side image {n} still uses a CSS transform; a mirrored theme puts the flip in the PNG")
        if theme["left"] != theme["right"] and html.count(theme["left"]) != 1:
            hits.append(f"R193: {theme['left']} must appear once")
        if html.count(theme["right"]) != 1:
            hits.append(f"R193: {theme['right']} must appear once")
    elif "scaleX(-1)" not in imgs[1] or "scaleX" in imgs[0]:
        hits.append("R193: this theme mirrors the right image with CSS scaleX(-1)")
    if MASTHEAD_PALM_FILE not in (theme["left"], theme["right"]) and MASTHEAD_PALM_FILE in html:
        hits.append("R193: this theme must not use the palm masthead file")
    if len(gold) != 1 or gold[0] != MASTHEAD_STANDARD_GREETING:
        hits.append("R193: the gold bar must keep the standard tagline")
    color = _theme_greeting_color(theme)
    if len(rows) != 1 or rows[0] != (color, theme["greeting"]):
        hits.append(f"R193: one greeting row must sit under the volume row, {theme['greeting']!r} in {color}")
    else:
        vol = _VOL_ROW_RE.search(html)
        row_at = html.find(f'color:{color};letter-spacing:0.3px;white-space:nowrap;">')
        _after = html[row_at:].split(">", 2) if row_at >= 0 else []
        if row_at >= 0 and not (html[row_at:].split(">", 1)[1].startswith(theme["greeting"]) or (
                html[row_at:].split(">", 1)[1].startswith("<a ") and len(_after) > 2 and _after[2].startswith(theme["greeting"]))):
            row_at = -1
        if not vol or row_at < vol.end():
            hits.append("R193: the greeting row must be directly under the volume/address/time row")
    # Steven, Dec 18 2026 7:16 PM ET: greeting row height fits the 15px bold italic greeting (3px padding above/below),
    # and its background is the R97 near-white #FBFDF9 so the SEND copy has no pure-white background.
    if "padding:5px 16px 5px 16px" not in html or 'bgcolor="#FBFDF9" align="center" style="background:#FBFDF9;padding:5px' not in html:
        hits.append("R193: the greeting row must use 5px vertical padding and the near-white #FBFDF9 background")
    if re.search(r'bgcolor="#FFFFFF" align="center"[^>]*>\s*<span[^>]*>' + re.escape(theme["greeting"]), html):
        hits.append("R193/R97: the greeting row must not use a pure-white background")
    if re.search(_GREETING_ROW_RE.pattern + r'\s*<tr><td style="padding:(?:16px 20px|4px 20px 16px 20px);">', html):
        hits.append("R193: body top padding under the greeting row must be 0px so spacing above and below the greeting is equal")
    hits.extend(masthead_easter_egg_problems(html, issue))
    return hits


def poinsettia_asset_problems(repo):
    """R193: each file-mirrored theme pair is the same picture, and the poinsettia pair is 320x334."""
    repo = _Path(repo)
    folder = repo / "public/assets/images/phnews/v2"
    if not (folder / MASTHEAD_PALM_FILE).is_file():
        return ["R193: the existing palm file must stay published so older issue URLs keep working"]
    hits = []
    seen = set()
    for theme in MASTHEAD_THEMES:
        if theme.get("css_flip_right") or theme["left"] == theme["right"]:
            continue
        key = (theme["left"], theme["right"])
        if key in seen:
            continue
        seen.add(key)
        left, right = folder / theme["left"], folder / theme["right"]
        if not left.is_file() or not right.is_file():
            hits.append(f"R193: {theme['id']} image pair is missing from public/assets/images/phnews/v2/")
            continue
        try:
            lw, lh, lc, lrows = _png_decode(left)
            rw, rh, rc, rrows = _png_decode(right)
        except ValueError as exc:
            hits.append(f"R193: could not read the {theme['id']} PNGs ({exc})")
            continue
        if theme["id"] == "christmas-2026" and ((lw, lh) != (320, 334) or (rw, rh) != (320, 334)):
            hits.append(f"R193: poinsettia PNGs must be 320x334, matching the palm (left {lw}x{lh}, mirror {rw}x{rh})")
        if lc != rc or (lw, lh) != (rw, rh) or lc not in (3, 4):
            hits.append(f"R193: {theme['id']} side images must be the same size and color type")
        elif _flip_png_rows(lrows, lc, lw) != rrows:
            hits.append(f"R193: the {theme['id']} right file is not a pixel-exact horizontal mirror of the left file")
        if lrows == rrows:
            hits.append(f"R193: the {theme['id']} side images are the same picture; the right one must face the opposite way")
    return hits


def masthead_theme_repo_problems(repo):
    """R193 across the checkout: themed issues use that theme; sent issues keep palms and the standard tagline."""
    repo = _Path(repo)
    hits = list(poinsettia_asset_problems(repo))
    pages = []
    archive = repo / "pages/archive/issues"
    if archive.is_dir():
        pages.extend((p.stem, p) for p in sorted(archive.glob("*.html")) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.stem))
    previews = repo / "pages/previews"
    if previews.is_dir():
        for path in sorted(previews.glob("*/*.html")):
            issue = path.parent.name
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", issue) and path.name.startswith("PHNEWS-"):
                pages.append((issue, path))
    for issue, path in pages:
        try:
            html = path.read_text(encoding="utf-8")
        except OSError:
            continue
        rel = path.relative_to(repo).as_posix()
        problems = masthead_theme_problems(html, issue)
        if rel.startswith("pages/archive/issues/") and masthead_easter_egg(issue):
            # R10: a frozen archive issue page is the as-sent copy. The Dec 20 as-sent SEND (Batch 1181647) carries no
            # Easter-egg links, so the egg requirement applies to the issue's preview/SEND, not to its archive page.
            problems = [x for x in problems if not x.startswith("R193 Easter egg")]
        for problem in problems:
            hits.append(f"{rel}: {problem}")
    # R193 Easter egg: archived as-sent issues never carry an egg link unless that issue is listed for it.
    if archive.is_dir():
        for p_ in sorted(archive.glob("*.html")):
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p_.stem) and not masthead_easter_egg(p_.stem):
                try:
                    text = p_.read_text(encoding="utf-8")
                except OSError:
                    continue
                for problem in masthead_easter_egg_problems(text, p_.stem):
                    hits.append(f"{p_.relative_to(repo).as_posix()}: {problem}")
    return hits


# Earlier function names still resolve.
apply_masthead_poinsettias = apply_masthead_theme
masthead_poinsettia_problems = masthead_theme_problems
masthead_poinsettia_repo_problems = masthead_theme_repo_problems


# ---------------------------------------------------------------------------
# R130 (Steven, Nov 14 2026 5:58 PM ET): do not rerun a Community Notice
# that appeared in the previous sent issue, unless it is on that issue's
# keep-list (NOTICES_KEEP_FROM_PREVIOUS). Guard the current issue preview
# and SEND only — never the frozen as-sent archive issue pages.
# ---------------------------------------------------------------------------
R130_FROM = "2026-11-15"
_SECTION_HEADING_RE = re.compile(r'-webkit-text-fill-color:#FFFFFF;">([^<]+)</span>')
_NOTICE_TITLE_TD_RE = re.compile(
    r'font-weight:bold;color:#333333;text-align:left;padding-right:8px;">([^<]+)</'
)
_NOTICE_TITLE_DIV_RE = re.compile(
    r'<div style="font-size:15px;font-weight:bold;color:#333333;">([^<]+)</div>'
)


def issue_section(html, title):
    """Return the HTML of a newsletter section headed `title`, or ''."""
    hs = [(m.start(), m.group(1)) for m in _SECTION_HEADING_RE.finditer(html or "")]
    for i, (pos, t) in enumerate(hs):
        if t == title:
            end = hs[i + 1][0] if i + 1 < len(hs) else len(html)
            return html[pos:end]
    return ""


def community_notice_titles(html):
    """Titles of Community Notice rows in a newsletter (preview, SEND, or frozen issue)."""
    sec = issue_section(html, "Community Notices")
    if not sec:
        return []
    titles = _NOTICE_TITLE_TD_RE.findall(sec)
    if not titles:
        titles = _NOTICE_TITLE_DIV_RE.findall(sec)
    return titles


def previous_shipped_date(repo=None, current=None):
    """Most recent shipped issue dated before `current`."""
    root = _repo_root(repo)
    current = current or current_issue(root)
    earlier = sorted(i["date"] for i in load_sent_issues(root) if i.get("date") and i["date"] < current)
    return earlier[-1] if earlier else None


def previous_sent_notice_titles(repo=None, current=None):
    """Community Notice titles from the previous shipped issue's frozen archive page."""
    root = _repo_root(repo)
    prev = previous_shipped_date(root, current)
    if not prev:
        return []
    page = root / "pages" / "archive" / "issues" / f"{prev}.html"
    if not page.exists():
        return []
    return community_notice_titles(page.read_text(encoding="utf-8"))


def notice_repeat_from_previous_problems(repo=None, issue=None, html=None, keep=None):
    """R130: fail if a previous-sent-issue notice appears on this issue without a keep-list entry.

    Applies only from R130_FROM (Nov 15, 2026). Frozen earlier archive issue
    pages (Oct 25, Nov 1, Nov 8, …) are not flagged when `issue` is their date.
    """
    root = _repo_root(repo)
    issue = issue or current_issue(root)
    if issue < R130_FROM:
        return []
    hits = []
    prev = previous_shipped_date(root, issue)
    if not prev:
        hits.append(f"{issue}: no previous shipped issue found in {SENT_ISSUES_REL}")
        return hits
    page = root / "pages" / "archive" / "issues" / f"{prev}.html"
    if not page.exists():
        hits.append(
            f"{issue}: previous sent issue {prev} has no frozen archive page pages/archive/issues/{prev}.html"
        )
        return hits
    previous = community_notice_titles(page.read_text(encoding="utf-8"))
    if html is None:
        hits.append(f"{issue}: no current-issue HTML was provided to check")
        return hits
    keep_set = set(keep or [])
    for title in community_notice_titles(html):
        if title in previous and title not in keep_set:
            hits.append(
                f"{issue}: {title!r} also ran in the previous sent issue ({prev}) "
                "and is not on NOTICES_KEEP_FROM_PREVIOUS"
            )
    return hits


# ---------------------------------------------------------------------------------------------------------------------
# R133 / R133b / R133c (Steven Nov 15 2026 ~11:13-11:15 AM ET, told Tony and Susan by email that these are fixed).
# The Christmas Golf Cart Route notice text was OCR'd from a hand-drawn map image (IMG_2330.png) and carried the wrong ZIP
# (33770), the wrong office phone (554-6799) and the handwritten "START. END." labels. Official Palm Hill facts:
PALM_HILL_ZIP = "33778"                     # 1800 Seminole Boulevard, Largo, Florida 33778 (masthead "Largo, FL 33778")
PALM_HILL_OFFICE_PHONE = "(727) 581-8729"   # Business Hours line in the Residents Reference Guide (R27)
PALM_HILL_AFTER_HOURS_PHONE = "(727) 269-8236"  # After Hours line in the Residents Reference Guide (R27)
# Numbers known to be wrong for Palm Hill (OCR'd from a map); never printed again in issue/notice copy.
PALM_HILL_KNOWN_BAD_PHONES = ("554-6799",)
# Handwritten map labels are not transcribed (R133b): a bare "START. END." / "START END" run in copy fails.
_R133B_LABELS = re.compile(r"\bSTART\b[.:]?\s*(?:<[^>]+>\s*)*\bEND\b")
_R133_PH = re.compile(r"\(?\b(\d{3})\)?[\s.-]*(\d{3})[\s.-](\d{4})\b|(?<![\d-])(\d{3})-(\d{4})\b")
_R133_ADDR = re.compile(r"(?:Palm Hill Country Club|1800 Seminole)", re.I)
_R133_ZIP = re.compile(r"\b(33\d{3})\b")


def _r133_text(s):
    s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->", " ", s or "")
    s = re.sub(r'\salt="([^"]*)"', lambda m: " >" + m.group(1) + "< ", s)   # alt text is copy too (screen readers, Listen)
    return " ".join(_h.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def _r133_norm_phone(m):
    if m.group(4):
        return None, f"{m.group(4)}-{m.group(5)}"
    return m.group(1), f"{m.group(2)}-{m.group(3)}"


def reference_guide_phones(html):
    """Seven-digit phone numbers printed in the issue's Residents Reference Guide (allowed non-office numbers, R133)."""
    i = (html or "").find("Residents Reference Guide")
    if i < 0:
        return set()
    return {_r133_norm_phone(m)[1] for m in _R133_PH.finditer(_r133_text(html[i:]))}


def palm_hill_facts_problems(html, allowed_phones=()):
    """R133: a Palm Hill Country Club / 1800 Seminole address in issue or notice copy must use ZIP 33778, and a phone labeled
    "Office" must be (727) 581-8729 (after-hours (727) 269-8236 and other Reference Guide numbers allowed). Known-bad OCR
    numbers fail anywhere. R133b: handwritten map labels ("START. END.") are not transcribed."""
    t = _r133_text(html)
    hits = []
    ok_zip = PALM_HILL_ZIP
    for m in _R133_ADDR.finditer(t):
        z = _R133_ZIP.search(t, m.end(), m.end() + 90)
        if z and z.group(1) != ok_zip:
            hits.append(f"R133: Palm Hill address with ZIP {z.group(1)} (official {ok_zip}): ...{t[m.start():z.end()]}")
    office_ok = {PALM_HILL_OFFICE_PHONE[-8:], PALM_HILL_AFTER_HOURS_PHONE[-8:]} | set(allowed_phones or ())
    for m in re.finditer(r"\boffice\b", t, re.I):
        p = _R133_PH.search(t, m.end(), m.end() + 30)
        if p and _r133_norm_phone(p)[1] not in office_ok:
            hits.append(f"R133: office phone {p.group(0)} (official {PALM_HILL_OFFICE_PHONE}): ...{t[m.start():p.end()]}")
    for bad in PALM_HILL_KNOWN_BAD_PHONES:
        if bad in t:
            hits.append(f"R133: known-wrong Palm Hill phone {bad} (OCR'd from a map) is in the copy")
    if _R133B_LABELS.search(_r133_text(re.sub(r'\salt="[^"]*"', "", html or ""))):
        hits.append("R133b: handwritten map labels 'START. END.' were transcribed into the copy")
    return sorted(set(hits))


def source_typo_problems(html, fixes):
    """R133c: each (wrong, right, who) in the content file's SOURCE_TYPO_FIXES was corrected at Steven's direction;
    the wrong word must not appear in issue or notice copy."""
    t = _r133_text(html)
    return [f"R133c: source typo {w!r} still in the copy (Steven chose {r!r}; {who})" for w, r, who in (fixes or [])
            if re.search(r"\b" + re.escape(w) + r"\b", t)]


# R134 (Steven Nov 15 2026 11:32 AM ET, voice): OCR of a handwritten map or any handwritten content from an email is flagged
# to Steven ("Steve, I did OCR from this email. Does it look okay to you?") before it is treated as settled.
R134_FROM = "2026-11-15"
OCR_FLAG_TEXT = "Steve, I did OCR from this email. Does it look okay to you?"


def ocr_items_problems(wm_copies, ocr_items, issue_titles):
    """R134: (a) every Webmaster copy on this issue that shows an image AND prints text read off it must be declared in
    OCR_ITEMS (ocr_source=True, handwritten True/False); (b) a handwritten OCR item must have ocr_approved_by_steven=True."""
    hits = []
    decl = {o.get("page"): o for o in (ocr_items or [])}
    titles = set(issue_titles or [])
    for w in wm_copies or []:
        title = (w[4] if len(w) > 4 and isinstance(w[4], dict) else {}).get("title") or w[1]
        blocks = w[3]
        if title not in titles or not any(b[0] == "img" for b in blocks) or not any(b[0] == "p" for b in blocks):
            continue
        o = decl.get(w[0])
        if not o or o.get("ocr_source") is not True or o.get("handwritten") not in (True, False):
            hits.append(f"R134: {title!r} prints text read off its image ({w[0]}) but has no OCR_ITEMS marker (ocr_source=True, handwritten=True/False)")
    for o in ocr_items or []:
        if o.get("ocr_source") and o.get("handwritten") and o.get("title") in titles and o.get("ocr_approved_by_steven") is not True:
            hits.append(f"R134: {o.get('title')!r} copy was OCR'd from a handwritten image and is NOT approved by Steven "
                        f"(ocr_approved_by_steven={o.get('ocr_approved_by_steven')!r}; {o.get('ocr_approved_note', '')}). "
                        f"Ask: \"{OCR_FLAG_TEXT}\"")
    return hits

# R140 (Steven, Nov 20 2026 5:03 PM ET, voice): Residents Reference Guide trash/recycling entry is a
# minimal bulleted list starting with "Starting December 1st" (Steven's wording). Full Fed Up Trash Valet
# detail belongs in a Community Notice (R141). Debris/brush and Sanitation hours are unchanged.
# Archived as-sent issues are not rewritten (R10). Applies from the Nov 22 issue on.
# Renumbered from the earlier draft R135 in this PR so it does not collide with R135–R138 in PR #177
# (main-page summaries) or R139 in PR #178.
R140_FROM = "2026-11-22"
REFERENCE_TRASH_BULLETS = [
    "Starting December 1st: Trash Mondays and Thursdays, entire community",
    "Recycling Wednesdays, entire community (clear bags required)",
    "Bags out by 8:00 a.m. on collection days",
]
REFERENCE_TRASH_REQUIRED = tuple(REFERENCE_TRASH_BULLETS)
# R173 (Steven, Dec 4 2026 ~10:45 PM ET): Dec 6+ heading and schedule wording; supersedes R140's December 1st line.
R173_FROM = "2026-12-06"
R173_GUARD = "reference_trash_problems"
R173_HEADING = "New trash collection schedule"
R173_BULLETS = [
    "Trash Mondays and Thursdays, entire community",
    "Recycling Wednesdays, entire community",  # R183: no clear bags required
    "Collection hours are from 8 AM to 4 PM.",  # R184: exact collection-hours sentence
]
R173_FORBIDDEN_TIME = ("Starting December 1st", "8:00 a.m.", "Sanitation:", "clear bags required",
                       "Bags out by 8", "Collection is from 8 to 4")
_R140_HEAD = "Trash, Recycling &amp; Sanitation</div>"
_R140_OLD = ("North Area:", "Palm Forest:", "South Area:", "Mon (trash)", "Thu (recycling)", "Tue (trash)", "Fri (recycling)")
_R140_MOVED = (
    "Fed Up Trash Valet",
    "Effective December 1, 2026",
    "Collection takes place between",
)
_R140_KEEP = re.compile(r"^•\s*(Debris/brush|Sanitation:)")
_R140_BULLET = re.compile(r"<div>• .*?</div>")

def _r140_section(html):
    i = (html or "").find("Trash, Recycling")
    if i < 0:
        return ""
    j = html.find("</td>", i)
    return html[i:j] if j > i else html[i:]

R181_TRASH_URL = "https://palmhillnews.vercel.app/pages/information/palm-hill-trash-recycling.html"
R181_TITLE = "Trash, Recycling &amp; Sanitation"
R184_HOURS = "Collection hours are from 8 AM to 4 PM."
R184_DEBRIS = "Debris/brush: call"
R184_PHONE = "581-8729"

def _trash_title_end(html):
    """Index just after the trash box title div, whether or not the title is already a link."""
    if not html:
        return -1
    for marker in ("Trash, Recycling &amp; Sanitation</a></div>", "Trash, Recycling &amp; Sanitation</div>"):
        i = html.find(marker)
        if i >= 0:
            return i + len(marker)
    return -1

def apply_trash_title_link(html):
    """R181: wrap the Reference Guide trash box title in a link to the trash/recycling page. Idempotent."""
    if not html:
        return html
    already = re.compile(
        r'<a href="' + re.escape(R181_TRASH_URL) + r'"[^>]*>Trash, Recycling &amp; Sanitation</a>'
    )
    if already.search(html):
        return html
    pat = re.compile(
        r'(<div style="font-weight:bold;color:#2D5016;margin-bottom:4px;">)(<img [^>]+>)(\s*)'
        r'Trash, Recycling &amp; Sanitation(</div>)'
    )
    def _wrap(m):
        return (
            f'{m.group(1)}{m.group(2)}{m.group(3)}'
            f'<a href="{R181_TRASH_URL}" style="color:#2D5016;font-weight:bold;text-decoration:none;">'
            f'Trash, Recycling &amp; Sanitation</a>{m.group(4)}'
        )
    return pat.sub(_wrap, html, count=1)

def apply_reference_trash(html, issue=None):
    """Replace the area-by-area (or earlier long-form) trash/recycling bullets in the Residents
    Reference Guide with the R140 minimal list, or the R173 schedule from Dec 6 on.
    R140 leaves Debris/brush and Sanitation hours; R173 keeps Debris/brush and drops Sanitation hours
    (conflicting collection times). Idempotent. `issue=None` keeps R140 wording (existing tests)."""
    start = _trash_title_end(html)
    if start < 0:
        return html
    end = html.find("</td>", start)
    if end < 0:
        return html
    block = html[start:end]
    r173 = issue is not None and issue >= R173_FROM
    keep_re = re.compile(r"^•\s*(Debris/brush)") if r173 else _R140_KEEP
    kept = [m.group(0) for m in _R140_BULLET.finditer(block)
            if keep_re.search(re.sub(r"<[^>]+>", "", m.group(0)))]
    bullets = R173_BULLETS if r173 else REFERENCE_TRASH_BULLETS
    head = (f'<div class="ph-trash-sched-head" style="font-weight:bold;color:#2D5016;margin:4px 0;">{R173_HEADING}</div>'
            if r173 else "")
    out = html[:start] + head + "".join(f"<div>• {__import__('html').escape(b, quote=False)}</div>" for b in bullets) + "".join(kept) + html[end:]
    if r173:
        out = apply_trash_title_link(out)
    return out

def reference_trash_problems(html, issue=None):
    """R140 (before Dec 6) or R173 (Dec 6+): the Reference Guide trash section is the approved
    schedule list, not the old area days and not the full Fed Up Trash Valet detail."""
    sec = _r140_section(html)
    text = re.sub(r"<[^>]+>", " ", sec)
    text = text.replace("&amp;", "&").replace("&#x27;", "'")
    hits = []
    r173 = issue is not None and issue >= R173_FROM
    tag = "R173" if r173 else "R140"
    if "Trash, Recycling" not in (html or ""):
        return [f"{tag}: Residents Reference Guide trash section not found"]
    if r173:
        if R173_HEADING not in text:
            hits.append(f"R173: missing heading {R173_HEADING!r}")
        if "Starting December 1st" in text:
            hits.append("R173: 'Starting December 1st' must be removed")
        for req in R173_BULLETS:
            if req not in text:
                hits.append(f"R173: missing schedule line: {req!r}")
        if "8:00 a.m." in text:
            hits.append("R173: use '8 AM', not '8:00 a.m.'")
        if "Sanitation:" in text:
            hits.append("R173: drop Sanitation field hours (conflicts with collection 8 to 4)")
        if "Debris/brush" not in text or "581-8729" not in text:
            hits.append("R173: kept line missing: Debris/brush call number")
        if "clear bags required" in text.lower():
            hits.append("R183: 'clear bags required' must not appear in the trash box")
        if "Bags out by 8" in text:
            hits.append("R184: drop the bags-out-by-8 line")
        if text.count("Collection hours are from 8 AM to 4 PM.") != 1:
            hits.append("R184: the exact sentence 'Collection hours are from 8 AM to 4 PM.' must appear once")
    else:
        if "Starting December 1st" not in text:
            hits.append("R140: Reference Guide trash entry must start with 'Starting December 1st'")
        for req in REFERENCE_TRASH_REQUIRED:
            if req not in text:
                hits.append(f"R140: missing minimal bullet: {req[:80]!r}")
        for keep in ("Debris/brush", "Sanitation:"):
            if keep not in text:
                hits.append(f"R140: kept line missing: {keep}")
    for old in _R140_OLD:
        if old in text:
            hits.append(f"{tag}: old area schedule still present: {old!r}")
    for moved in _R140_MOVED:
        if moved in text:
            hits.append(f"{tag}: full valet detail still in the Reference Guide (belongs in the Community Notice): {moved!r}")
    return hits

# R141 (Steven, Nov 20 2026 5:03 PM ET, voice): the full Fed Up Trash Valet source details run as a
# Community Notice on the Nov 22 issue, in the source's own wording. Sources: RPM email Nov 17 2026
# 3:48 PM ET (gotwicz 1a1eb44bde4f4eee) and Bob Newport Webmaster note Nov 18 (1a1f09b8bf98e63b).
R141_FROM = "2026-11-22"
R141_UNTIL = "2026-11-29"   # R162: the valet notice ran Nov 22 and Nov 29; dropped from Dec 6 (Steven Dec 3 12:30 PM ET, "6 y")
VALET_NOTICE_TITLE = "New Valet Trash Service"
VALET_NOTICE_PAGE = "2026-11-17-new-valet-trash-service-notice.html"
VALET_NOTICE_REQUIRED = (
    "Effective December 1, 2026, Palm Hill will begin a new valet trash and recycling service with Fed Up Trash Valet LLC. The first collection will be the recycling on December 2nd.",
    "Trash: Mondays and Thursdays for the ENTIRE community",
    "Recycling: Wednesdays for the ENTIRE community",
    "Collection takes place between 8:00 a.m. and 4:00 p.m. on service days.",
    "Place your trash or recycling bags on the sidewalk or at the end of your driveway by 8:00 a.m. on collection days.",
    "There is no collection on New Year's Eve and Day, Easter, Memorial Day, July 4th, Labor Day, Thanksgiving, or Christmas Eve and Day. If a scheduled pickup falls on one of these holidays, collection will take place the following day.",
    "Clear bags are still required for recycling.",
)

def _r141_notices_section(html):
    i = (html or "").find("Community Notices")
    if i < 0:
        return ""
    # the section runs until the next major section table or a later unique heading
    for mark in ("Residents Reference Guide", "Committee Chair Reports", ">Meetings this month<"):
        j = html.find(mark, i + 1)
        if j > i:
            return html[i:j]
    return html[i:]

def valet_notice_problems(issue_html, page_html):
    """R141: the issue's Community Notices section names the valet notice, and the copy page
    carries every required source sentence."""
    hits = []
    sec = _r141_notices_section(issue_html)
    sec_text = re.sub(r"<[^>]+>", " ", sec).replace("&amp;", "&").replace("&#x27;", "'")
    if VALET_NOTICE_TITLE not in (issue_html or "") or VALET_NOTICE_TITLE not in sec_text:
        hits.append(f"R141: Community Notices missing {VALET_NOTICE_TITLE!r}")
    if "Effective December 1, 2026, Palm Hill will begin a new valet trash and recycling service with Fed Up Trash Valet LLC." not in sec_text:
        hits.append("R141: Community Notices teaser missing the Effective December 1 source sentence")
    if VALET_NOTICE_PAGE not in (issue_html or ""):
        hits.append(f"R141: issue does not link the valet copy page {VALET_NOTICE_PAGE}")
    page_text = re.sub(r"<[^>]+>", " ", page_html or "")
    page_text = page_text.replace("&amp;", "&").replace("&#x27;", "'").replace("&#39;", "'")
    if not (page_html or "").strip():
        hits.append(f"R141: copy page {VALET_NOTICE_PAGE} is missing or empty")
        return hits
    for req in VALET_NOTICE_REQUIRED:
        if req not in page_text:
            hits.append(f"R141: copy page missing source wording: {req[:80]!r}")
    return hits

# R142 (Steven, Nov 20 2026 7:40 PM ET, chat: "Cut those"): when a forwarded weekly
# manager update is unredacted, legal/safety items Steven cuts stay out of every
# Nov 13 update output. Remaining wording stays exactly as she wrote it.
# Applies from the Nov 22 issue on. Frozen as-sent pages are not rewritten (R10).
R142_FROM = "2026-11-22"
R142_PAGE = "2026-11-13-weekly-manager-update.html"
WMU_REDACT_PHRASES = (
    "shot and killed",
    "Assault and Battery",
    "CAI",
)

def wmu_legal_redact_problems(html, label=""):
    """R142: the cut legal/safety phrases must not appear in this Nov 13 update output."""
    text = html or ""
    hits = []
    where = f" in {label}" if label else ""
    for phrase in WMU_REDACT_PHRASES:
        if phrase == "CAI":
            if re.search(r"\bCAI\b", text):
                hits.append(f"R142: cut phrase 'CAI' still present{where}")
        elif phrase in text:
            hits.append(f"R142: cut phrase {phrase!r} still present{where}")
    return hits


# R143 (Steven, Nov 21 2026 4:02 PM ET): a dated event that is on Tony's club calendar
# appears in the calendar sections, not duplicated as a Community Notice. If it is not
# on the calendar, the notice stays; do not invent a calendar entry.
R143_FROM = "2026-11-22"
_R143_GENERIC = {"the", "a", "an", "of", "and", "for", "at", "in", "on", "palm", "hill", "annual", "club"}
_R143_MONTHS = {
    "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
    "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "sept": 9,
    "oct": 10, "nov": 11, "dec": 12,
}

def _r143_norm_name(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()

def r143_names_same_event(notice_title, cal_name):
    """True when the notice title and calendar name refer to the same event (exact, or one name's distinctive tokens are a subset of the other)."""
    a, b = _r143_norm_name(notice_title), _r143_norm_name(cal_name)
    if not a or not b:
        return False
    if a == b:
        return True
    ta = set(a.split()) - _R143_GENERIC
    tb = set(b.split()) - _R143_GENERIC
    return bool(ta and tb) and (ta <= tb or tb <= ta)

def r143_parse_dates(text, default_year=2026):
    """ISO dates mentioned in a notice date line or body (numeric or month-name forms)."""
    out, t = [], text or ""
    for m in re.finditer(r"\b(\d{1,2})/(\d{1,2})/(\d{2}|\d{4})\b", t):
        mo, d, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if y < 100:
            y += 2000
        out.append(f"{y:04d}-{mo:02d}-{d:02d}")
    mon = "|".join(_R143_MONTHS)
    for m in re.finditer(rf"\b({mon})\s+(\d{{1,2}})(?:st|nd|rd|th)?(?:,\s*(\d{{4}}))?", t, re.I):
        mo = _R143_MONTHS[m.group(1).lower()]
        d = int(m.group(2))
        y = int(m.group(3)) if m.group(3) else default_year
        out.append(f"{y:04d}-{mo:02d}-{d:02d}")
    return list(dict.fromkeys(out))

def r143_notices_from_html(html):
    """Community Notice titles and their date-line text from a preview or SEND."""
    if not html:
        return []
    m = re.search(r"Community Notices(.*?)(?:Weekly Manager Update|Community Stories|Did You Know\??)", html, re.S | re.I)
    sec = m.group(1) if m else html
    items = []
    for block in re.finditer(
        r'font-weight:bold;color:#333333;text-align:left;padding-right:\d+px;">([^<]+)</td>'
        r'(.*?)(?=font-weight:bold;color:#333333;text-align:left;padding-right:\d+px;">|\Z)',
        sec, re.S):
        title = re.sub(r"\s+", " ", _html_unescape_r143(block.group(1))).strip()
        rest = block.group(2)
        dm = re.search(r'class="ph-notice-date"[^>]*>(.*?)</div>', rest, re.S)
        date_line = re.sub(r"<[^>]+>", " ", dm.group(1) if dm else "")
        date_line = re.sub(r"\s+", " ", _html_unescape_r143(date_line)).strip()
        items.append((title, date_line))
    return items

def _html_unescape_r143(s):
    import html as _h
    return _h.unescape((s or "").replace("&nbsp;", " "))

def calendar_notice_duplicate_problems(html, events, keep_as_notice=(), default_year=2026, label=""):
    """R143: Community Notices must not also be a confirmed club-calendar event on the same date, unless listed in keep_as_notice."""
    keep = set(keep_as_notice or ())
    confirmed = [e for e in (events or []) if (e.get("status") or "").upper() == "CONFIRMED"]
    hits = []
    where = f" in {label}" if label else ""
    for title, date_line in r143_notices_from_html(html):
        if title in keep:
            continue
        dates = r143_parse_dates(date_line, default_year=default_year)
        if not dates:
            continue
        for e in confirmed:
            if e.get("date") not in dates:
                continue
            if r143_names_same_event(title, e.get("name") or ""):
                hits.append(
                    f"R143: {title!r} on {e['date']} is also a club calendar event "
                    f"({e.get('name')} {e['date']} {e.get('start') or ''} {e.get('venue') or ''}) "
                    f"and must appear in the calendar sections, not as a Community Notice{where}"
                )
                break
    return hits



# R144 (Steven, Nov 23 2026 2:05 AM ET, voice): a Steven-supplied fact added to a
# source teaser is recorded in the content file; the source sentence stays intact;
# the addition is not silently written into the source notice page body.
# Same Nov 23 decision: the Nov 29 R130 keep-list. Steven Nov 28 added
# "South Coffee and Christmas Breakfast" as the first (newest) notice.
R144_FROM = "2026-11-29"
R144_NOV29_NOTICES = [
    "South Coffee and Christmas Breakfast",
    "Spectrum Fiber Upgrade",
    "Pianist Needed for Cantata Ensemble",
    "New Valet Trash Service",
    "Palm Hill Annual Golf Cart Parade",
    "Christmas Golf Cart Route",
    "Ladies Christmas Luncheon",
    "2027 South Rec Club Seeking Officers",
]


def r144_teaser_from_html(html, title):
    """Visible main-page teaser text for a Community Notice title (text before More →)."""
    if not html or not title:
        return ""
    m = re.search(r"Community Notices(.*?)(?:Weekly Manager Update|Community Stories|Did You Know\??)", html, re.S | re.I)
    sec = m.group(1) if m else html
    for block in re.finditer(
        r'font-weight:bold;color:#333333;text-align:left;padding-right:\d+px;">([^<]+)</td>'
        r'(.*?)(?=font-weight:bold;color:#333333;text-align:left;padding-right:\d+px;">|\Z)',
        sec, re.S):
        got = re.sub(r"\s+", " ", _html_unescape_r143(block.group(1))).strip()
        if got != title:
            continue
        rest = block.group(2)
        tm = re.search(r'font-size:15px;color:#333333;[^>]*>(.*?)</div>', rest, re.S)
        if not tm:
            return ""
        text = re.sub(r"<a\b.*?</a>", " ", tm.group(1), flags=re.S)
        text = re.sub(r"<[^>]+>", " ", text)
        return re.sub(r"\s+", " ", _html_unescape_r143(text)).strip()
    return ""


def steven_teaser_addition_problems(teaser_by_title, additions, page_text_by_title=None, label=""):
    """R144: each recorded addition keeps the source sentence intact, appears in the teaser, and stays off the source notice page body unless a labeled editor's note is present."""
    hits = []
    where = f" in {label}" if label else ""
    for title, rec in (additions or {}).items():
        rec = rec or {}
        addition = (rec.get("addition") or "").strip()
        source = (rec.get("source") or "").strip()
        by = (rec.get("by") or "").strip()
        if not addition or not source or not by:
            hits.append(f"R144: {title}: NOTICE_TEASER_ADDITIONS must record source, addition, and who/when{where}")
            continue
        teaser = (teaser_by_title or {}).get(title) or ""
        if source not in teaser:
            hits.append(f"R144: {title}: source sentence is missing or rewritten in the teaser{where}")
        if addition not in teaser:
            hits.append(f"R144: {title}: Steven's addition {addition!r} is missing from the teaser{where}")
        page = ((page_text_by_title or {}).get(title) or "")
        if page and addition in page:
            if not re.search(r"editor'?s note|Steven Leonowicz|Steven's addition|added by Steven", page, re.I):
                hits.append(
                    f"R144: {title}: Steven's addition appears on the source notice page without a labeled editor's note{where}"
                )
    return hits


def r144_keep_list_problems(issue, html, expected=None):
    """R144: the Nov 29 issue lists exactly the approved Community Notices, in order."""
    if issue < R144_FROM:
        return []
    if expected is None:
        if issue != "2026-11-29":
            return []
        expected = list(R144_NOV29_NOTICES)
    titles = [t for t, _d in r143_notices_from_html(html)]
    if titles != list(expected):
        return [f"R144: Community Notices are {titles}, expected exactly {list(expected)}"]
    return []



# R145 (Steven, Nov 23 2026, t1864u): a Steven-picked single photo from a Link
# cover collage may appear on the main-page Community Story card, overriding
# R84's text-only teaser for that case. The story page keeps the full cover.
R145_FROM = "2026-11-29"


def r145_community_stories_section(html):
    """The Community Stories section of a main-page preview or SEND, or empty."""
    if not html:
        return ""
    m = re.search(
        r"Community Stories(.*?)(?:Did You Know\??|Residents Reference Guide|From the Board President)",
        html, re.S | re.I,
    )
    return m.group(0) if m else ""


def story_main_photo_problems(html, main_photo, story_page_html=None, cover_src=None, label="", repo=None):
    """R145: a recorded Steven-picked main-card photo is on the card, and the story page still has the full cover."""
    hits = []
    where = f" in {label}" if label else ""
    rec = main_photo or {}
    if not rec:
        return hits
    src = (rec.get("src") or "").strip()
    alt = (rec.get("alt") or "").strip()
    by = (rec.get("by") or "").strip()
    tile = (rec.get("tile") or "").strip()
    try:
        w, h = int(rec.get("w") or 0), int(rec.get("h") or 0)
    except (TypeError, ValueError):
        w = h = 0
    if not src or not alt or not by or not tile or w < 1 or h < 1:
        hits.append(f"R145: main_photo must record src, w, h, alt, which tile, and who/when{where}")
        return hits
    if not src.startswith("https://palmhillnews.vercel.app/assets/"):
        hits.append(f"R145: main_photo src must be an absolute palmhillnews URL{where}")
    if repo is not None:
        from pathlib import Path as _P
        pf = _P(repo) / "public" / src.split("vercel.app/", 1)[-1]
        if not pf.exists():
            hits.append(f"R145: main_photo file is missing from public/{where}: {pf.name}")
    sec = r145_community_stories_section(html) or html
    if src not in sec:
        hits.append(f"R145: Steven-picked main-page photo is missing from the Community Stories card{where}")
    if cover_src and cover_src != src and cover_src in sec:
        # the full collage may still be linked from a story-page URL elsewhere; only fail if it is used as an <img> on the card
        if re.search(r'<img\b[^>]*src="' + re.escape(cover_src) + r'"', sec):
            hits.append(f"R145: the main-page card must show the picked tile, not the full cover collage{where}")
    if story_page_html is not None and cover_src and cover_src not in story_page_html.split("<article>")[0]:
        hits.append(f"R145: the story page must still have the full cover collage at the top{where}")
    return hits


# R148 (Steven, Nov 28 2026 10:55 AM ET, voice): Community Notice event times
# show a start time only, unless Steven explicitly approved an end time for
# that notice. The guard inspects the R93 date line under each currently
# shown Community Notice title (not the teaser or the source-page body).
# A contact deadline in body text, e.g. "no later than close of the meeting
# on Tues. Dec. 1 (around 10am)", is source wording and is not an event end
# time. "Ending at South Clubhouse" is a place, not an end time.
# Allowlist: issue content file NOTICE_EVENT_END_TIMES_APPROVED (titles).
R148_FROM = "2026-11-29"
R148_GUARD = "notice_event_end_time_problems"

_R148_CLOCK = r"(?:1[0-2]|0?[1-9])(?::[0-5]\d)?\s*(?:a\.?m\.?|p\.?m\.?)"
_R148_SOFT = r"(?:around|about|approx(?:imately)?|circa)?\s*"
_R148_SEP = r"(?:–|—|−|-|to|through|until|till)"
_R148_RANGE = re.compile(
    rf"{_R148_CLOCK}\s*{_R148_SEP}\s*{_R148_SOFT}{_R148_CLOCK}",
    re.I,
)
# "8:00-10:00 AM" / "10 a.m.–1 p.m." with am/pm only on the second clock
_R148_RANGE_SHARED = re.compile(
    rf"(?:1[0-2]|0?[1-9])(?::[0-5]\d)?\s*(?:–|—|−|-)\s*{_R148_SOFT}{_R148_CLOCK}",
    re.I,
)
_R148_ENDS = re.compile(
    rf"\b(?:ends?|ending|close[sd]?)\s+(?:at|around|about|by)\s*{_R148_SOFT}{_R148_CLOCK}",
    re.I,
)
_R148_END_TIME = re.compile(
    rf"\bend(?:s|ing)?\s*times?\b|\buntil\s+{_R148_SOFT}{_R148_CLOCK}|\bthrough\s+{_R148_SOFT}{_R148_CLOCK}",
    re.I,
)
_R148_FROM_FOR = re.compile(
    rf"\bfrom\s+{_R148_CLOCK}\s+for\b",
    re.I,
)


def r148_end_time_reason(date_line):
    """Why this Community Notice date line shows an end time or time range, or None."""
    s = date_line or ""
    if _R148_RANGE.search(s) or _R148_RANGE_SHARED.search(s):
        return "a start–end time range"
    if _R148_ENDS.search(s):
        return "an end time"
    if _R148_END_TIME.search(s):
        return "an end time"
    if _R148_FROM_FOR.search(s):
        return "a start time with a duration"
    return None


def notice_event_end_time_problems(html, allowed=None, label=""):
    """R148: currently shown Community Notice date lines have no end time or time range unless the title is allowlisted."""
    allowed = set(allowed or ())
    hits = []
    where = f" in {label}" if label else ""
    for title, date_line in r143_notices_from_html(html):
        if not date_line:
            continue
        if title in allowed:
            continue
        why = r148_end_time_reason(date_line)
        if why:
            hits.append(
                f"R148: {title!r} date line shows {why} without Steven's OK{where}: {date_line!r}"
            )
    return hits


# R149 (Steven, Nov 28 2026 11:01 AM ET, voice): before any review or test copy
# is sent, every <img> src in the SEND must return HTTP 200 with an image
# Content-Type from the live site. A failed send teaches Gmail's image proxy
# a broken URL (the Ladies Luncheon main-page crop was requested in review
# emails on Nov 26 and Nov 27 10:24 AM ET, before PR #182 deployed it at
# 10:44 AM ET). New or versioned assets are not live until the PR merges, so
# this is a pre-send gate (scripts/check_send_live_images.py) that raises
# SystemExit on failure. Do not use a Vercel preview-deployment URL in the
# SEND; use https://palmhillnews.vercel.app/... . Numbered R149 so it does
# not collide with R146 on draft PR #183; R148 is the notice start-time-only rule.
R149_FROM = "2026-11-29"
R149_GUARD = "send_live_image_problems"
R149_LIVE_HOSTS = {"palmhillnews.vercel.app", "www.palmhillnews.vercel.app"}


def r149_img_srcs(html):
    """Unique absolute or relative <img src> values from a SEND or preview, in order."""
    if not html:
        return []
    found = re.findall(r'<img\b[^>]*?\bsrc\s*=\s*"([^"]+)"', html, re.I)
    found += re.findall(r"<img\b[^>]*?\bsrc\s*=\s*'([^']+)'", html, re.I)
    out, seen = [], set()
    for u in found:
        u = _html_unescape_r143(u).strip()
        if u and u not in seen:
            seen.add(u)
            out.append(u)
    return out


def r149_is_preview_deployment(url):
    """True when the URL is a Vercel preview deployment, not the live palmhillnews site."""
    if not url:
        return False
    host = (re.match(r"https?://([^/]+)", url, re.I) or type("m", (), {"group": lambda s, n: ""})()).group(1)
    host = (host or "").split("@")[-1].lower()
    if host in R149_LIVE_HOSTS:
        return False
    return host.endswith(".vercel.app")


def r149_preview_image_url_problems(html, label=""):
    """R149 structural check: SEND/preview images must not use a Vercel preview-deployment URL."""
    hits = []
    where = f" in {label}" if label else ""
    for src in r149_img_srcs(html):
        if r149_is_preview_deployment(src):
            hits.append(f"R149: preview-deployment image URL{where}: {src}")
    return hits


def send_live_image_problems_from_results(srcs, results, label=""):
    """Build R149 failure strings from {src: (status, content_type)} fetch results."""
    hits = []
    where = f" in {label}" if label else ""
    for src in srcs or []:
        if r149_is_preview_deployment(src):
            hits.append(f"R149: preview-deployment image URL{where}: {src}")
            continue
        if not re.match(r"https?://", src or "", re.I):
            hits.append(f"R149: image src is not an absolute live URL{where}: {src}")
            continue
        status, ctype = (results or {}).get(src, (0, ""))
        ctype = (ctype or "").split(";")[0].strip().lower()
        if status != 200:
            hits.append(f"R149: {src} returned HTTP {status or 'ERR'}, not 200{where}")
        elif not ctype.startswith("image/"):
            hits.append(f"R149: {src} content-type is {ctype!r}, not an image{where}")
    return hits


def send_live_image_problems(html, fetch, label=""):
    """R149: every <img> in html must fetch as HTTP 200 with an image content-type (fetch(url) -> (status, ctype))."""
    srcs = r149_img_srcs(html)
    results = {s: fetch(s) for s in srcs}
    return send_live_image_problems_from_results(srcs, results, label=label)


# R150 (Steven, Nov 28 2026 11:13 AM ET, voice): the location source of truth for a
# calendar-sourced event is Tony's club calendar. When an email or verbal name
# conflicts with the calendar but refers to the same venue, the calendar wording
# wins. The newsletter already prints a standing display form of the calendar
# venue field (for example the feed's "North Main Hall" is shown as "North
# Clubhouse"). That mapped calendar wording is what must appear. A Steven-approved
# override list may permit a different displayed location for a named event.
# First applied to Fireside Chat, Dec 2, 2026: keep "North Clubhouse" (calendar
# display wording); do not change it to Tony's email "North Main Hall".
R150_FROM = "2026-11-29"
R150_GUARD = "calendar_location_problems"
R150_SECTIONS = (
    "Committee & Board Meeting Schedules",
    "Events - This Week",
    "Events - Next Week",
    "Events - Upcoming",
)
CALENDAR_VENUE_DISPLAY = {
    "Board Room South": "South Clubhouse Boardroom",
    "North Main Hall": "North Clubhouse",
    "South Main Hall": "South Clubhouse",
    "Off-Site": "Off-Site",
    "Small Meeting Room South": "Small Meeting Room South",
    "South Lawn and Patio": "South Lawn and Patio",
    "Golf Course": "Golf Course",
    "North Library": "North Library",
}
# Calendar meeting names -> the title the newsletter prints (matching only).
CALENDAR_NAME_DISPLAY = {
    "Communications Committee": "Communications Committee Meeting",
    "Building & Grounds Committee": "Buildings and Grounds Committee Meeting",
    "Planning & Environmental Committee": "Planning and Environmental Committee Meeting",
}
_R150_MON = {
    "january": 1, "jan": 1, "february": 2, "feb": 2, "march": 3, "mar": 3,
    "april": 4, "apr": 4, "may": 5, "june": 6, "jun": 6, "july": 7, "jul": 7,
    "august": 8, "aug": 8, "september": 9, "sep": 9, "sept": 9, "october": 10,
    "oct": 10, "november": 11, "nov": 11, "december": 12, "dec": 12,
}
_R150_DATE = re.compile(
    r"(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),\s+"
    r"(January|February|March|April|May|June|July|August|September|October|November|December|"
    r"Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+(\d{1,2}),\s*(\d{4})",
    re.I,
)


def calendar_display_venue(feed_venue, venue_map=None):
    """The wording the newsletter must use for a calendar venue field (standing display map)."""
    m = venue_map if venue_map is not None else CALENDAR_VENUE_DISPLAY
    v = (feed_venue or "").strip()
    return m.get(v, v)


def r150_parse_row_date(text):
    m = _R150_DATE.search(text or "")
    if not m:
        return None
    return f"{int(m.group(3)):04d}-{_R150_MON[m.group(1).lower().rstrip('.')]:02d}-{int(m.group(2)):02d}"


def r150_override_location(overrides, title, date_iso):
    """Approved displayed location for this event, or None."""
    rec = overrides or {}
    if (title, date_iso) in rec:
        return rec[(title, date_iso)]
    key = f"{title}|{date_iso}" if date_iso else title
    if key in rec:
        return rec[key]
    if title in rec:
        return rec[title]
    return None


def r150_calendar_rows_from_html(html):
    """Calendar-section rows as (section, title, location, date_iso) from a preview or SEND."""
    if not html:
        return []
    heads = []
    for name in R150_SECTIONS:
        for needle in (name, name.replace("&", "&amp;")):
            i = html.find(">" + needle + "</span>")
            if i >= 0:
                heads.append((i, name))
                break
    heads.sort()
    out = []
    for idx, (start, name) in enumerate(heads):
        end = heads[idx + 1][0] if idx + 1 < len(heads) else len(html)
        # stop at Community Notices / other following sections too
        for stop in ("Community Notices", "Weekly Manager Update", "Community Stories",
                     "Recurring Meetings &amp; Events", "Recurring Meetings & Events"):
            j = html.find(">" + stop + "</span>", start + 1)
            if 0 < j < end:
                end = j
        sec = html[start:end]
        for block in re.finditer(
            r'font-weight:bold;color:#333333;text-align:left;padding-right:10px;">([^<]+)</td>'
            r'<td[^>]*text-align:right[^>]*>(.*?)</td>'
            r'(.*?)(?=font-weight:bold;color:#333333;text-align:left;padding-right:10px;">|\Z)',
            sec, re.S,
        ):
            title = re.sub(r"\s+", " ", _html_unescape_r143(block.group(1))).strip()
            loc = re.sub(r"<[^>]+>", " ", block.group(2))
            loc = re.sub(r"\s+", " ", _html_unescape_r143(loc)).strip()
            rest = block.group(3) or ""
            rest_txt = re.sub(r"<[^>]+>", " ", rest)
            date_iso = r150_parse_row_date(_html_unescape_r143(rest_txt))
            if title and loc:
                out.append((name, title, loc, date_iso))
    return out


def _r150_event_names(e, title_map=None):
    names = {(e.get("name") or "").strip()}
    names.add(CALENDAR_NAME_DISPLAY.get(e.get("name") or "", ""))
    tm = title_map or {}
    names.add((tm.get(e.get("name") or "") or "").strip())
    return {n for n in names if n}


def calendar_location_problems(html, events, overrides=None, venue_map=None, title_map=None, label=""):
    """R150: each calendar-sourced event row uses the calendar (display-mapped) location, unless allowlisted."""
    hits = []
    where = f" in {label}" if label else ""
    by = {}
    for e in events or []:
        date = (e.get("date") or "").strip()
        for n in _r150_event_names(e, title_map=title_map):
            by.setdefault((n, date), []).append(e)
    for section, title, loc, date_iso in r150_calendar_rows_from_html(html):
        evs = by.get((title, date_iso or "")) or []
        if not evs and title in {n for n, _d in by} and date_iso:
            # no exact date match: do not guess a location
            continue
        if not evs:
            continue
        e = evs[0]
        approved = r150_override_location(overrides, title, date_iso)
        if approved is not None:
            expected = approved
            source = "Steven-approved override"
        else:
            expected = calendar_display_venue(e.get("venue"), venue_map=venue_map)
            source = "club calendar"
        if loc != expected:
            hits.append(
                f"R150: {title!r} on {date_iso or 'undated'} shows {loc!r}, "
                f"but the {source} wording is {expected!r}{where}"
            )
    return hits


# R151 (Steven, Nov 30 2026 ~6:55 AM ET, voice: fix the Recurring year so the label
# reads January 4, 2027). A section window that spans two calendar years must carry
# the end date's year, not a hardcoded start year.
R151_FROM = "2026-12-06"
R151_GUARD = "window_range_year_problems"
R151_SECTION = "Recurring Meetings & Events"


def window_through_label(start_iso, end_iso, months=MON3):
    """Short window label used in the builder before enforce_title_months (R151)."""
    a, b = _date.fromisoformat(start_iso), _date.fromisoformat(end_iso)
    return f"{months[a.month - 1]} {a.day} through {months[b.month - 1]} {b.day}, {b.year}"


def window_range_year_problems(html, start_iso, end_iso, section=None, label=""):
    """R151: the section's 'through' range must use the end date's year."""
    if not html or not start_iso or not end_iso:
        return []
    a, b = _date.fromisoformat(start_iso), _date.fromisoformat(end_iso)
    section = section or R151_SECTION
    where = f" in {label}" if label else ""
    start = -1
    for n in (section, section.replace("&", "&amp;"), section.replace("&amp;", "&")):
        i = html.find(">" + n + "</span>")
        if i >= 0:
            start = i
            break
    if start < 0:
        return []
    end = len(html)
    for stop in ("Community Notices", "Committee Chair Reports", "Weekly Manager Update",
                 "Community Stories", "All Events"):
        j = html.find(">" + stop + "</span>", start + 1)
        if 0 < j < end:
            end = j
    text = _h.unescape(re.sub(r"<[^>]+>", " ", html[start:end]))
    text = re.sub(r"\s+", " ", text)
    mon_full, mon3 = FULL[b.month - 1], MON3[b.month - 1]
    right = re.compile(rf"through\s+(?:{mon_full}|{mon3})\.?\s+{b.day},\s+{b.year}\b")
    hits = []
    if not right.search(text):
        hits.append(
            f"R151: {section} range must end with {mon_full} {b.day}, {b.year}{where}"
        )
    if a.year != b.year:
        wrong = re.compile(rf"through\s+(?:{mon_full}|{mon3})\.?\s+{b.day},\s+{a.year}\b")
        if wrong.search(text):
            hits.append(
                f"R151: {section} shows {mon_full} {b.day}, {a.year} but the window ends in {b.year}{where}"
            )
    return hits


# R152 (Steven, Nov 30 2026 ~6:55 AM ET, voice: ear cleanings are still okay to put
# in as an event). A Meetings-category calendar item that is not a committee/board
# meeting stays off This Week / Next Week / All Events unless the content file
# lists its exact calendar name in EVENTS_FROM_MEETINGS_CATEGORY. MasterPlan stays
# on the standing allowlist.
R152_FROM = "2026-12-06"
R152_GUARD = "meetings_allowlist_problems"
DEFAULT_MEETINGS_CAT_ALLOWED = frozenset({"Palm Hill MasterPlan Team"})
R152_EVENT_SECTIONS = ("Events - This Week", "Events - Next Week", "Events - Upcoming")


def meetings_cat_allowed(extra=None):
    """Standing MasterPlan allowlist plus this issue's EVENTS_FROM_MEETINGS_CATEGORY."""
    extra = extra or []
    return set(DEFAULT_MEETINGS_CAT_ALLOWED) | {str(x).strip() for x in extra if str(x).strip()}


def meetings_allowlist_problems(html, events, allowlist, this_week=None, next_week=None, label=""):
    """R152: an allowlisted Meetings-category event in This Week or Next Week must appear there."""
    if not html:
        return []
    names = meetings_cat_allowed(allowlist)
    where = f" in {label}" if label else ""
    shown = {(title, date_iso) for section, title, loc, date_iso in r150_calendar_rows_from_html(html)
             if section in R152_EVENT_SECTIONS}
    hits = []
    for e in events or []:
        name = (e.get("name") or "").strip()
        if e.get("category") != "Meetings" or name not in names:
            continue
        if e.get("status") and e.get("status") != "CONFIRMED":
            continue
        d = (e.get("date") or "").strip()
        window = None
        if this_week and this_week[0] <= d <= this_week[1]:
            window = "Events - This Week"
        elif next_week and next_week[0] <= d <= next_week[1]:
            window = "Events - Next Week"
        if not window:
            continue
        if (name, d) not in shown:
            hits.append(f"R152: {name!r} on {d} is allowlisted but missing from {window}{where}")
    return hits


# R153 (Steven, Nov 30 2026 ~6:55 AM ET, voice: pull Megan's November 13 report).
# When HIDE_SECTIONS includes 'manager', the Weekly Manager Update header stays off
# this issue (R104). Archive manager pages are not rewritten.
R153_FROM = "2026-12-06"
R153_GUARD = "hidden_manager_section_problems"


def hidden_manager_section_problems(html, hide_sections=None, label=""):
    """R153: HIDE_SECTIONS 'manager' means the Weekly Manager Update header is absent."""
    if not hide_sections or "manager" not in hide_sections:
        return []
    if html and ">Weekly Manager Update</span>" in html:
        where = f" in {label}" if label else ""
        return [f"R153: Weekly Manager Update is hidden for this issue but the header is present{where}"]
    return []


# R154 (Steven, Nov 30 2026 ~6:55 AM ET, voice: leave in the November 10 chair report).
# CHAIR_MAIN_OMIT drops named committee/date cards from the main page only. Full
# report pages and archive rows stay.
R154_FROM = "2026-12-06"
R154_GUARD = "chair_main_omit_problems"


def _r154_omit_keys(omit_list):
    keys = set()
    for item in omit_list or []:
        if isinstance(item, (list, tuple)) and len(item) >= 2:
            keys.add((str(item[0]), str(item[1])))
        else:
            keys.add((str(item), None))
    return keys


def _r154_newer_card_only(sec, name, dt):
    """True when every card for `name` in the chair section carries a date line and none is the omitted date `dt`."""
    import re as _re
    from datetime import date as _date
    try:
        d = _date.fromisoformat(dt)
    except ValueError:
        return False
    want = f"{d.strftime('%b')} {d.day}, {d.year}"
    spots = [m.end() for m in _re.finditer(_re.escape(f">{name}</td>"), sec)] + [m.end() for m in _re.finditer(_re.escape(f">{name}</span>"), sec)]
    if not spots:
        return False
    for e in spots:
        m = _re.search(r">(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), ([A-Z][a-z]{2} \d{1,2}, \d{4})<", sec[e:e + 2500])
        if not m or m.group(1) == want:
            return False
    return True


def chair_main_omit_problems(html, omit_list, label=""):
    """R154: an omitted chair card's committee heading must not appear on the main page."""
    if not html or not omit_list:
        return []
    h = html.find(">Committee Chair Reports</span>")
    if h < 0:
        return []
    end = len(html)
    for stop in ("Weekly Manager Update", "Community Stories", "Community Notices",
                 "Recurring Meetings &amp; Events", "Recurring Meetings & Events"):
        j = html.find(">" + stop + "</span>", h + 1)
        if 0 < j < end:
            end = j
    sec = html[h:end]
    where = f" in {label}" if label else ""
    hits = []
    for name, dt in _r154_omit_keys(omit_list):
        if f">{name}</td>" in sec or f">{name}</span>" in sec:
            if dt and _r154_newer_card_only(sec, name, dt):
                # Dec 26 2026 review batch: a NEWER report from the same committee (Communications Dec 4) is not the omitted card.
                continue
            hits.append(f"R154: {name}{(' ('+dt+')') if dt else ''} is on CHAIR_MAIN_OMIT but still on the main page{where}")
    return hits


# R155 (Steven, Nov 30 2026 7:52 AM ET, chat: "Four notices r ok" / "No volunteer notice").
# The Dec 6 Community Notices section is exactly the approved R130 keep-list, in
# this order. The four expired Nov 29 notices stay dropped. No South volunteer
# notice is added. Pages and archive rows stay.
R155_FROM = "2026-12-06"
R155_GUARD = "dec6_notices_keep_problems"
R155_DEC6_NOTICES = [
    "Thinking of Running for the HOPH Board?",  # R186: Tony Ciaramitaro, Dec 5 3:19 PM ET; leads
    "Holiday Cruisers luggage drop off and shuttle volunteers",  # R188: webmaster, Dec 5 4:39 PM ET
    "Mahjong cancelled for December",  # R187: Pat Bufford webmaster, Dec 5 10:52 AM ET
    "Must drop off your holiday cards by Friday, December 18th",  # R166/R170: Oct 19 reprint, title + More only
    # R171: Christmas Greeting Reminder removed from the Dec 6 issue (page stays live)
    "Recycling",   # R164: Webmaster, Dec 4 2026 11:28 AM ET (Friday routine; pending Steven's review)
    "Election Inspectors",   # R164: RPM, Dec 4 2026 9:24 AM ET
    "Holiday Guests and Overnight Parking",   # R162: David Bates note (Steven Dec 3 12:30 PM ET, "3 comm notice")
    "Palm Hill Annual Golf Cart Parade",
    "Christmas Golf Cart Route",
    "Fireside Chat",  # R177: last Community Notice (Steven, Dec 5 2026 ~12:43 AM ET)
]
R155_DEC6_DROPPED = [
    "Spectrum Fiber Upgrade",   # R162: Steven Dec 3 12:30 PM ET, "6 y"
    "New Valet Trash Service",  # R162
    "South Coffee and Christmas Breakfast",
    "Ladies Christmas Luncheon",
    "Pianist Needed for Cantata Ensemble",
    "2027 South Rec Club Seeking Officers",
]
R155_KEEP_LISTS = {"2026-12-06": R155_DEC6_NOTICES}
R155_DROPPED_LISTS = {"2026-12-06": R155_DEC6_DROPPED}


def dec6_notices_keep_problems(issue, html, expected=None, dropped=None, label=""):
    """R155: Community Notices match the approved keep-list; expired and volunteer notices stay off."""
    if not issue or issue < R155_FROM:
        return []
    if expected is None:
        expected = R155_KEEP_LISTS.get(issue)
    if dropped is None:
        dropped = R155_DROPPED_LISTS.get(issue)
    if expected is None:
        return []
    where = f" in {label}" if label else ""
    titles = [t for t, _d in r143_notices_from_html(html)]
    hits = []
    if titles != list(expected):
        hits.append(f"R155: Community Notices are {titles}, expected exactly {list(expected)}{where}")
    for name in dropped or []:
        if name in titles:
            hits.append(f"R155: dropped notice {name!r} is still in Community Notices{where}")
    return hits



# R156 (Steven, Dec 1 2026 11:05 PM ET, voice): Henry Klain's Oct 10 land purchase message is shown again on the
# Dec 6 main page, as a short summary that links the existing October 2026 archive entry, because the December Link
# reprinted it. The issue content file's PRESIDENT dict holds the data (existing message page, Listen page, archive
# page, teaser fragments in Henry's own words). No new message page is created. The teaser is the fragments joined by
# " … " and every fragment must be a verbatim substring of the archived message page (whitespace and quotes
# normalised). Max 3 lines at 390px (R18) = R66 character cap. R104 (hide) no longer applies on Dec 6.
R156_FROM = "2026-12-06"
R156_GUARD = "dec6_president_summary_problems"
R156_BASE = "https://palmhillnews.vercel.app/pages/"
R156_SECTION = "From the Board President"
R156_MAX_CHARS = 135  # same 3-line phone cap as R66 (15px, ~45 chars a line at 390px, conservative)
_R156_SEP = " \u2026 "


def _r156_norm(t):
    t = _h.unescape(re.sub(r"<[^>]+>", " ", t or ""))
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\u00a0", " ")
    return re.sub(r"\s+", " ", t).strip()


def _r156_section(html):
    h = html.find(f">{R156_SECTION}</span>")
    if h < 0:
        return None
    a = max(html.rfind('<div class="canonical-section"', 0, h), html.rfind('<div class="section04"', 0, h))  # SEND adds a style attr
    nxt = [x for x in (html.find('<div class="canonical-section"', h), html.find('<div class="section04"', h)) if x > 0]
    return max(a, 0), (min(nxt) if nxt else len(html))


def r156_teaser(cfg):
    return _R156_SEP.join(cfg["teaser_fragments"])


def apply_president_summary(html, cfg):
    """R156: put the approved teaser on the President's Message row and use the R131 48px Listen icon (the seed row still
    has the old 512px icon). Row, date line, links, Source stay exactly as the Oct 25 / Nov 1 issues rendered them."""
    if cfg.get("reprint"):
        return apply_president_reprint(html, cfg)  # R157: flagged full-text reprint instead of the R156 teaser
    span = _r156_section(html)
    if not span:
        raise SystemExit("R156: From the Board President section is not on the page (is 'president' still in HIDE_SECTIONS?)")
    a, b = span
    sec = html[a:b]
    m = re.search(r'(<div style="font-size:15px;color:#333333;margin-top:3px;">)(.*?)(</div>)', sec, re.S)
    if not m:
        raise SystemExit("R156: President's Message teaser line not found in the seed row")
    sec = sec[:m.start(2)] + _h.escape(r156_teaser(cfg), quote=False) + sec[m.end(2):]
    sec = re.sub(r'(<img src=")[^"]*speaker-read-aloud-green-gold-[^"]*(")', lambda x: x.group(1) + LISTEN_ICON_URL + x.group(2), sec)
    return html[:a] + sec + html[b:]


def dec6_president_summary_problems(issue, html, cfg, repo=None, label=""):
    """R156 guard: Dec 6 main page has the From the Board President section with ONE item, the existing October 2026
    message; Read Full Message / Listen / archive links are absolute and resolve to the October 2026 archive entry; the
    teaser's fragments are verbatim in the archived message; no new message page was made."""
    if not issue or issue < R156_FROM or not cfg:
        return []
    if cfg.get("reprint"):
        return dec6_president_reprint_problems(issue, html, cfg, repo, label)  # R157 replaces the teaser checks for a flagged reprint
    where = f" in {label}" if label else ""
    hits = []
    repo = _repo_root(repo)
    span = _r156_section(html or "")
    if not span or (html or "").count(f">{R156_SECTION}</span>") != 1:
        return [f"R156: the From the Board President section must be on the page exactly once{where}"]
    sec = html[span[0]:span[1]]
    page_url, listen_url = R156_BASE + cfg["page"], R156_BASE + cfg["listen"]
    arch_url = "https://palmhillnews.vercel.app/" + cfg["archive"]
    if sec.count("President&#x27;s Message</td>") + sec.count("President's Message</td>") != 1 or sec.count("Read Full Message \u2192</a>") != 1:
        hits.append(f"R156: the section must hold exactly one President's Message item{where}")
    if re.search(r"President(?:&#x27;|')s Message</td>", sec) and re.search(r"President(?:&#x27;|')s Message[^<]*(?:20\d\d|Oct|October)[^<]*</td>", sec):
        hits.append(f"R156/R19: item title must not carry a date{where}")
    for name, url, txt in (("Read Full Message", page_url, "Read Full Message \u2192"), ("Listen", listen_url + ("?listen=1" if issue >= R174_FROM else ""), "Listen"),
                           ("President's Message Archives", arch_url, "President's Message Archives \u2192")):
        if not re.search(r'<a href="' + re.escape(url) + r'"[^>]*>(?:<img[^>]*>)?' + re.escape(txt) + "</a>", sec):
            hits.append(f"R156: {name} link must be the absolute {url}{where}")
    for rel in ("pages/" + cfg["page"], "pages/" + cfg["listen"], cfg["archive"]):
        if not (repo / rel).is_file():
            hits.append(f"R156: linked file {rel} does not exist in the repo{where}")
    # the three links resolve to the October 2026 archive entry (archive page lists it with the same page + Listen)
    arch_f = repo / cfg["archive"]
    arch_t = arch_f.read_text(encoding="utf-8") if arch_f.is_file() else ""
    if cfg["page"] not in arch_t or cfg["listen"] not in arch_t:
        hits.append(f"R156: archive page {cfg['archive']} does not list the October 2026 entry (page + Listen){where}")
    try:
        items = _json.loads((repo / "archive/archive-items.json").read_text(encoding="utf-8"))["sections"]["presidents-message"]["items"]
        ent = [i for i in items if i.get("page") == cfg["page"]]
        if len(ent) != 1 or ent[0].get("listen") != cfg["listen"] or ent[0].get("date") != cfg["date_iso"]:
            hits.append(f"R156: archive-items.json has no single presidents-message entry for {cfg['page']} with Listen {cfg['listen']} dated {cfg['date_iso']}{where}")
    except Exception as e:  # fail closed
        hits.append(f"R156: archive-items.json president entry could not be read ({e}){where}")
    if cfg.get("_common_only"):
        return hits
    # teaser: exact text, fragments verbatim in the archived message, length cap, no invented text
    m = re.search(r'<div style="font-size:15px;color:#333333;margin-top:3px;">(.*?)</div>', sec, re.S)
    teaser = _r156_norm(m.group(1)) if m else ""
    want = _r156_norm(r156_teaser(cfg))
    if teaser != want:
        hits.append(f"R156: teaser on the page is {teaser!r}, expected {want!r}{where}")
    if len(want) > R156_MAX_CHARS:
        hits.append(f"R156/R18: teaser is {len(want)} characters (max {R156_MAX_CHARS}, 3 lines at 390px){where}")
    msg_f = repo / "pages" / cfg["page"]
    msg_t = _r156_norm(msg_f.read_text(encoding="utf-8")) if msg_f.is_file() else ""
    for frag in cfg["teaser_fragments"]:
        if _r156_norm(frag) not in msg_t:
            hits.append(f"R156: teaser fragment {frag!r} is not verbatim in the archived message pages/{cfg['page']}{where}")
    return hits


# R157 (Steven, Dec 2 2026, voice -- counts as his decision): a President's Message REPRINT may show its full text on the main page.
# Allowed only when the issue content file flags it (PRESIDENT["reprint"] = dict(...) with an `approved` note). The flagged item is
# exempt from the R18 3-line summary cap and replaces the R156 teaser. The text is the archived message page, word for word (no new
# copy); a small quiet italic "Reprint" note (not a heading, banner or pill) sits at the top of the item, above the grey date line, and
# credits the Link in the R83 "First published in the Palm Hill Link, <Month YYYY>" phrasing family, but accurately: "Also published
# in the Palm Hill Link, December 2026" (Henry's Oct 10 email came first). The Link is only linked and credited, never taken apart.
R157_GUARD = "dec6_president_reprint_problems"
R157_LABEL = "Reprint"
R157_NOTE_STYLE = "font-size:14px;font-style:italic;color:#666666;margin-top:2px;"  # same 14px #666666 as the R19 grey date line
R157_BODY_STYLE = "font-size:15px;color:#333333;margin-top:3px;"                      # same 15px #333333 as every item summary
R157_LEAD = "Also published in the "
R157_LINK_TEXT = "Palm Hill Link, December 2026"
R157_LINK_URL = "https://palmhillnews.vercel.app/pages/archive/link/Link-2026-12.pdf"   # absolute (R115); the Link archive's own href
R157_LINK_COLOR = "#3A6B1A"
R157_MIN_PX, R157_MAX_PX = 13, 15      # small, but never below the smallest text the main page already uses (13px Source line)
R157_MIN_CONTRAST = 4.5


def _r157_lum(hexc):
    c = [int(hexc.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def r157_contrast(fg, bg="#FFFFFF"):
    a, b = sorted((_r157_lum(fg), _r157_lum(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def r157_note_html(cfg):
    rp = cfg["reprint"]
    return (f'<div class="ph-reprint-note" style="{R157_NOTE_STYLE}">{_h.escape(rp.get("label", R157_LABEL), quote=False)} &middot; '
            f'{R157_LEAD}<a href="{rp["link_url"]}" style="color:{R157_LINK_COLOR};">{_h.escape(rp["link_text"], quote=False)}</a></div>')


def _r157_article(cfg, repo=None):
    f = _repo_root(repo) / "pages" / cfg["page"]
    t = f.read_text(encoding="utf-8")
    a, b = t.index("<article>") + len("<article>"), t.index("</article>")
    return t[a:b]


def r157_body_html(cfg, repo=None):
    """The archived message page's article, converted to email-safe inline-styled blocks. Text is untouched."""
    t = _r157_article(cfg, repo).strip()
    t = re.sub(r"<h2>(.*?)</h2>", r'<p style="font-weight:bold;margin:10px 0 6px 0;">\1</p>', t, flags=re.S)
    t = t.replace("<ul>", '<ul style="margin:0 0 8px 0;padding-left:22px;">').replace("<li>", '<li style="margin:0 0 3px 0;">')
    t = t.replace("<p>", '<p style="margin:0 0 8px 0;">')
    t = re.sub(r"\n\s*", "", t)
    return t


def apply_president_reprint(html, cfg, repo=None):
    """R157: replace the President's Message teaser with the full archived text and put the small Reprint note above the date line.
    Row, date line, Read Full Message, Listen (R131 icon), Archives link and Source line stay as the Oct 25 / Nov 1 issues rendered them."""
    span = _r156_section(html)
    if not span:
        raise SystemExit("R157: From the Board President section is not on the page (is 'president' still in HIDE_SECTIONS?)")
    a, b = span
    sec = html[a:b]
    m = re.search(r'(<div style="font-size:15px;color:#333333;margin-top:3px;">)(.*?)(</div>)', sec, re.S)
    if not m:
        raise SystemExit("R157: President's Message summary line not found in the seed row")
    sec = sec[:m.start()] + f'<div class="ph-reprint-body" style="{R157_BODY_STYLE}">' + (r172_lead_html(cfg, repo) if (cfg.get('reprint') or {}).get('lead_only') else r157_body_html(cfg, repo)) + "</div>" + sec[m.end():]
    d = re.search(r'<div style="font-size:14px;color:#666666;margin-top:2px;">[^<]*20\d\d</div>', sec)
    if not d:
        raise SystemExit("R157: grey date line not found in the seed row")
    _rp176 = cfg.get("reprint") or {}
    _note176 = r176_headline_html(cfg) if _rp176.get("headline") else r157_note_html(cfg)
    sec = sec[:d.start()] + _note176 + sec[d.start():]
    sec = re.sub(r'(<img src=")[^"]*speaker-read-aloud-green-gold-[^"]*(")', lambda x: x.group(1) + LISTEN_ICON_URL + x.group(2), sec)
    sec = president_retarget(sec, cfg)
    return html[:a] + sec + html[b:]


PRESIDENT_SEED_PAGE = "2026-10-10-henry-klain-presidents-message-october.html"
PRESIDENT_SEED_LISTEN = "2026-10-10-listen-henry-klain-presidents-message-october.html"
PRESIDENT_SEED_DATE_LINE = "Saturday, Oct 10, 2026"


def president_date_line(date_iso):
    """'Thursday, Dec 17, 2026' style (R19 grey date line), from the PRESIDENT date_iso."""
    from datetime import date as _date
    d = _date.fromisoformat(date_iso)
    mon = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][d.month - 1]
    return f"{d.strftime('%A')}, {mon} {d.day}, {d.year}"


def president_retarget(sec, cfg):
    """Point the seed President's Message row (October 2026 message) at the PRESIDENT page/Listen page and date.
    October config: nothing changes (same URLs, same 'Saturday, Oct 10, 2026')."""
    page, listen = cfg.get("page"), cfg.get("listen")
    if page and page != PRESIDENT_SEED_PAGE:
        sec = sec.replace(R156_BASE + PRESIDENT_SEED_PAGE, R156_BASE + page)
    if listen and listen != PRESIDENT_SEED_LISTEN:
        sec = sec.replace(R156_BASE + PRESIDENT_SEED_LISTEN, R156_BASE + listen)
    if cfg.get("date_iso"):
        want = president_date_line(cfg["date_iso"])
        if want != PRESIDENT_SEED_DATE_LINE:
            sec = sec.replace(
                f'<div style="font-size:14px;color:#666666;margin-top:2px;">{PRESIDENT_SEED_DATE_LINE}</div>',
                f'<div style="font-size:14px;color:#666666;margin-top:2px;">{want}</div>', 1)
    return sec


def _r157_tokens(t):
    return len(_r156_norm(t).split())


def dec6_president_reprint_problems(issue, html, cfg, repo=None, label=""):
    """R157 guard: a flagged President's Message reprint on the Dec 6 main page.
    (1) flag present with an approval note; (2) full archived text, word for word (heading, six bullets, three names, sign-off);
    (3) small quiet Reprint note: italic, 13-15px, #666666 at >=4.5:1, not an h-tag/banner/pill/uppercase/bold, above the date line, once;
    (4) the Link credit is an absolute link to the December 2026 Link archive entry (and that entry exists in the repo);
    (5) date, Read Full Message, Listen (48px icon), Archives and Source line as in prior issues (R156 common checks)."""
    if not issue or issue < R156_FROM or not cfg:
        return []
    rp = cfg.get("reprint")
    if not rp:
        return []
    where = f" in {label}" if label else ""
    hits = []
    repo = _repo_root(repo)
    if not (rp.get("approved") or "").strip():
        hits.append(f"R157: reprint flag has no `approved` note (Steven's decision must be recorded in the issue file){where}")
    hits += dec6_president_summary_problems(issue, html, dict(cfg, reprint=None, _common_only=True), repo, label)
    if rp.get("lead_only"):
        # R172 replaces the full-text reprint on the main page; keep the Reprint note and common chrome checks above.
        return hits
    span = _r156_section(html or "")
    if not span:
        return hits + [f"R157: the From the Board President section is missing{where}"]
    sec = html[span[0]:span[1]]
    # (2) full text
    m = re.search(r'<div class="ph-reprint-body" style="[^"]*">(.*?)</div>', sec, re.S)
    body = m.group(1) if m else ""
    if not m:
        hits.append(f"R157: the full-text reprint body (ph-reprint-body) is not on the main page{where}")
    want = _r156_norm(_r157_article(cfg, repo))
    if m and _r156_norm(body) != want:
        hits.append(f"R157: reprint text on the page ({_r157_tokens(body)} words) is not the archived message word for word ({_r157_tokens(want)} words){where}")
    for need in ("I understand there have been questions", "Motion to Establish a Land Advisory Team", "Dave Kohli", "Craig Mayer",
                 "Greg Lockwood", "Respectfully,", "Henry Klain", "President, HOPH Inc"):
        if m and _r156_norm(need) not in _r156_norm(body):
            hits.append(f"R157: reprint text is missing {need!r}{where}")
    if m and len(re.findall(r"<li\b", body)) != 9:
        hits.append(f"R157: reprint text must keep all 9 list items (6 evaluation bullets + 3 team members){where}")
    if m and "ph-reprint-body" in sec and sec.count("ph-reprint-body") != 1:
        hits.append(f"R157: reprint body appears more than once{where}")
    # (3) the small quiet note
    notes = re.findall(r'<div class="ph-reprint-note" style="([^"]*)">(.*?)</div>', sec, re.S)
    if len(notes) != 1:
        hits.append(f"R157: the section must hold exactly one Reprint note, found {len(notes)}{where}")
    else:
        st, inner = notes[0]
        txt = _r156_norm(inner)
        mpx = re.search(r"font-size:(\d+)px", st)
        px = int(mpx.group(1)) if mpx else 0
        if not (R157_MIN_PX <= px <= R157_MAX_PX):
            hits.append(f"R157: Reprint note font-size is {px}px, must be small text {R157_MIN_PX}-{R157_MAX_PX}px{where}")
        if "font-style:italic" not in st:
            hits.append(f"R157: Reprint note must be italic{where}")
        mc = re.search(r"(?<![-\w])color:(#[0-9A-Fa-f]{6})", st)
        if not mc or r157_contrast(mc.group(1)) < R157_MIN_CONTRAST:
            hits.append(f"R157: Reprint note colour must be a hex colour with contrast >= {R157_MIN_CONTRAST}:1 on white{where}")
        elif mc.group(1).upper() != "#666666":
            hits.append(f"R157: Reprint note uses {mc.group(1)}; the builder's grey for small meta lines is #666666{where}")
        if re.search(r"background|border|text-transform|font-weight|padding|border-radius|display:inline-block", st, re.I):
            hits.append(f"R157: Reprint note must not be a banner, pill, bold or uppercase label (no background, border, padding, bold, text-transform){where}")
        if not txt.startswith(R157_LABEL + " "):
            hits.append(f"R157: Reprint note must start with the word {R157_LABEL!r}{where}")
        if txt != _r156_norm(f"{rp.get('label', R157_LABEL)} \u00b7 {R157_LEAD}{rp['link_text']}"):
            hits.append(f"R157: Reprint note wording is {txt!r}{where}")
    if re.search(r"<h[1-6]\b", sec, re.I):
        hits.append(f"R157: the President's Message item must not contain a heading tag (the Reprint note is not a heading){where}")
    # order: note, then date line, then text
    i_note, i_date = sec.find('class="ph-reprint-note"'), sec.find("Saturday, Oct 10, 2026")
    i_body = sec.find('class="ph-reprint-body"')
    if not (0 < i_note < i_date < i_body):
        hits.append(f"R157: order must be Reprint note, grey date line (Saturday, Oct 10, 2026), full text{where}")
    # (4) the Link credit
    if rp.get("link_url") != R157_LINK_URL or rp.get("link_text") != R157_LINK_TEXT:
        hits.append(f"R157: reprint link must be {R157_LINK_URL} labelled {R157_LINK_TEXT!r}{where}")
    if not re.search(r'<a href="' + re.escape(R157_LINK_URL) + r'"[^>]*>' + re.escape(R157_LINK_TEXT) + "</a>", sec):
        hits.append(f"R157: the Reprint note must link {R157_LINK_TEXT!r} to the absolute {R157_LINK_URL}{where}")
    try:
        li = _json.loads((repo / "data/link-issues.json").read_text(encoding="utf-8"))["issues"]
        if not [i for i in li if i.get("month") == "2026-12" and i.get("pdf") == "Link-2026-12.pdf"]:
            hits.append(f"R157: data/link-issues.json has no December 2026 Link entry{where}")
    except Exception as e:
        hits.append(f"R157: data/link-issues.json could not be read ({e}){where}")
    arch = repo / "pages/archive/palm-hill-link.html"
    if not arch.is_file() or 'href="link/Link-2026-12.pdf"' not in arch.read_text(encoding="utf-8"):
        hits.append(f"R157: the Palm Hill Link archive page has no link/Link-2026-12.pdf entry for the URL to resolve to{where}")
    # archive entry cross-link (builder-made): archive-items.json also_in + the generated President's Message archive page
    try:
        items = _json.loads((repo / "archive/archive-items.json").read_text(encoding="utf-8"))["sections"]["presidents-message"]["items"]
        ent = [i for i in items if i.get("page") == cfg["page"]]
        ai = (ent[0].get("also_in") or {}) if ent else {}
        if ai.get("url") != R157_LINK_URL or ai.get("label") != R157_LINK_TEXT:
            hits.append(f"R157: archive-items.json entry for {cfg['page']} needs also_in = {{label: {R157_LINK_TEXT!r}, url: {R157_LINK_URL}}}{where}")
        if ent and "Email from Henry Klain, Oct 10, 2026" not in (ent[0].get("source") or ""):
            hits.append(f"R157: the archive entry must keep its source 'Email from Henry Klain, Oct 10, 2026' (the Link is not the original){where}")
        at = (repo / cfg["archive"]).read_text(encoding="utf-8")
        if not re.search(r"Source: Email from Henry Klain, Oct 10, 2026(?:&nbsp;|\s){2,}" + re.escape(R157_LEAD) + r'<a href="' + re.escape(R157_LINK_URL) + r'">' + re.escape(R157_LINK_TEXT) + "</a>", at):
            hits.append(f"R157: {cfg['archive']} must show 'Source: Email from Henry Klain, Oct 10, 2026' then '{R157_LEAD}{R157_LINK_TEXT}' linked to {R157_LINK_URL}{where}")
    except Exception as e:
        hits.append(f"R157: archive cross-link could not be checked ({e}){where}")
    return hits


# R160 (Steven, Dec 2 2026 11:49 PM ET, voice): Friday Community Story candidate scan never writes STORY or an issue file.
R160_GUARD = "story_candidate_write_problems"


def story_candidate_write_problems(output_text="", written_paths=None):
    """R160 guard: the candidate scan must not assign STORY or write builder/issues/*.py."""
    import story_candidates as _sc160
    return _sc160.story_candidate_write_problems(output_text, written_paths)

# R158 (Steven, Dec 2 2026 ~11:43–11:44 PM ET, voice -- counts as his decision): PHNEWS intake scans BOTH Gmail
# inboxes. gotwicz@gmail.com is on the Palm Hill public distribution list (community-wide news, notices, In Memory
# posts) and is the PRIMARY news source. palmhillblast@gmail.com is on the Communications Committee list (sending
# the weekly blast and committee-specific mail); it is also scanned, but it is not the primary intake address.
# Community Story contributors: Steven and Carolyn develop Community Stories together. Emails from the known
# contributors listed in STORY_CONTRIBUTORS are Community Story material, flagged and routed to Steven for
# collaboration, and never auto-published.
R158_GUARD = "intake_routing_problems"
R158_FROM = "2026-12-06"  # recorded from this issue on; the guard itself is not issue-content and always runs
INTAKE_INBOXES = (
    {"email": "gotwicz@gmail.com",
     "role": "public_distribution",
     "primary_news": True,
     "scan": True,
     "description": "Palm Hill public distribution list: community-wide emails including news, notices, and In Memory posts. Primary news source for PHNEWS intake."},
    {"email": "palmhillblast@gmail.com",
     "role": "communications_committee",
     "primary_news": False,
     "scan": True,
     "description": "Communications Committee list: used for sending the weekly blast and committee-specific mail. Also scanned for intake; not the primary news source."},
)
# Addresses already recorded in this repo (build_core.py / issue files). Do not invent others.
STORY_CONTRIBUTORS = (
    {"name": "David Bates",
     "also_known_as": (),
     "emails": ("david.palmhill@gmail.com",),
     "roles": ("Palm Hill Board Vice President", "newsletter contributor"),
     "route": "community_story"},
    {"name": "Carolyn Story",
     "also_known_as": ("Carolyn Hooper",),  # appears this way in the December 2026 Link story; last-name confirmation pending
     "emails": ("nystory11@gmail.com",),
     "roles": ("Golf Committee", "longtime Palm Hill member",
               "has held every board position; current board role unconfirmed"),
     "route": "community_story"},
)
R158_REQUIRED_PHRASES = (
    "gotwicz@gmail.com",
    "palmhillblast@gmail.com",
    "public distribution list",
    "Communications Committee list",
    "primary news source",
    "Both addresses must be scanned",
    "David Bates",
    "Carolyn Story",
    "never auto-published",
    "Steven and Carolyn develop Community Stories together",
)

def intake_primary_inbox():
    prim = [i for i in INTAKE_INBOXES if i.get("primary_news")]
    return prim[0]["email"] if len(prim) == 1 else None


def intake_inboxes_to_scan():
    return tuple(i["email"] for i in INTAKE_INBOXES if i.get("scan"))


def story_contributor_for(sender):
    """Return the STORY_CONTRIBUTORS entry matching a From: address, or None. Match is case-insensitive on the email."""
    addr = (sender or "").strip().lower()
    if "<" in addr and ">" in addr:
        addr = addr[addr.find("<") + 1:addr.find(">")].strip()
    for c in STORY_CONTRIBUTORS:
        if addr in {e.lower() for e in c["emails"]}:
            return c
    return None


def intake_route(sender):
    """How an incoming email from `sender` is handled: 'community_story' (flag for Steven; do not auto-publish) or None."""
    c = story_contributor_for(sender)
    return c["route"] if c else None


def _r158_rule_text(repo=None):
    p = _repo_root(repo) / "STYLE-RULES.md"
    t = p.read_text(encoding="utf-8") if p.is_file() else ""
    for line in t.splitlines():
        if line.startswith("| R158 |"):
            return line
    return ""


def intake_routing_problems(repo=None):
    """R158 guard: the recorded intake inboxes, their roles, and the Community Story contributor list stay complete
    and match the written rule. Does not change newsletter content."""
    hits = []
    emails = [i.get("email", "") for i in INTAKE_INBOXES]
    if emails != ["gotwicz@gmail.com", "palmhillblast@gmail.com"]:
        hits.append("R158: INTAKE_INBOXES must be gotwicz@gmail.com (first) then palmhillblast@gmail.com")
    g, b = (INTAKE_INBOXES + ({}, {}))[:2]
    if not g.get("primary_news") or g.get("role") != "public_distribution" or not g.get("scan"):
        hits.append("R158: gotwicz@gmail.com is on the public distribution list, is the primary news source, and must be scanned")
    if b.get("primary_news") or b.get("role") != "communications_committee" or not b.get("scan"):
        hits.append("R158: palmhillblast@gmail.com is on the Communications Committee list, is not the primary news source, and must still be scanned")
    if intake_inboxes_to_scan() != ("gotwicz@gmail.com", "palmhillblast@gmail.com"):
        hits.append("R158: both gotwicz@gmail.com and palmhillblast@gmail.com must be scanned for intake")
    if intake_primary_inbox() != "gotwicz@gmail.com":
        hits.append("R158: the primary news source must be gotwicz@gmail.com (public distribution list)")
    names = {c["name"] for c in STORY_CONTRIBUTORS}
    if names != {"David Bates", "Carolyn Story"}:
        hits.append("R158: STORY_CONTRIBUTORS must list David Bates and Carolyn Story")
    for c in STORY_CONTRIBUTORS:
        if c.get("route") != "community_story" or not c.get("emails"):
            hits.append(f"R158: {c.get('name')!r} must be routed as community_story with at least one recorded email")
    if not story_contributor_for("david.palmhill@gmail.com") or not story_contributor_for("Carolyn Story <nystory11@gmail.com>"):
        hits.append("R158: known contributor emails (david.palmhill@gmail.com, nystory11@gmail.com) must match STORY_CONTRIBUTORS")
    if intake_route("david.palmhill@gmail.com") != "community_story" or intake_route("nystory11@gmail.com") != "community_story":
        hits.append("R158: emails from David Bates or Carolyn Story must be flagged as Community Story material and never auto-published")
    if intake_route("noreply@palmhillcountryclub.net") is not None:
        hits.append("R158: a non-contributor sender must not be routed as a Community Story contributor")
    rule = _r158_rule_text(repo)
    if not rule:
        hits.append("R158: STYLE-RULES.md is missing the R158 written rule")
    else:
        for phrase in R158_REQUIRED_PHRASES:
            if phrase not in rule:
                hits.append(f"R158: STYLE-RULES.md R158 must include {phrase!r}")
    return hits


# R163 (Steven, Dec 3 2026 12:42 PM ET, voice): far-future events announced by a flyer / image-only notice go on the
# All Events List pages now, with the flyer's text extracted verbatim plus the image, and not on the main page.
# When the event enters the publish window (issue date through Meetings window end, issue + 30 days) the same text
# and image move to the main page. First use: Golf Fore the Cause 2027 (Sat Feb 27, 2027) on the Dec 6 issue.
R163_FROM = "2026-12-06"


def far_future_problems(issue, items, main_pages, list_pages, window_end):
    """R163: items = FAR_FUTURE_EVENTS (dicts with title, date, lines, paragraphs, image, source_page); main_pages and
    list_pages = {label: html}. Fails when a far-future item is on the main page, an item lacks extracted text or an
    image, an All Events page lacks the item's title, every text line, the image URL or its Source link, or the event is
    already inside the publish window (its text and image belong on the main page then)."""
    import html as _h
    hits = []
    for it in items or []:
        t = it.get("title", "?")
        text = list(it.get("lines") or []) + list(it.get("paragraphs") or [])
        if not text:
            hits.append(f"R163: {t!r} has no extracted flyer text")
        if not it.get("image"):
            hits.append(f"R163: {t!r} has no flyer image")
        if str(it.get("date", "")) <= window_end:
            hits.append(f"R163: {t!r} ({it.get('date')}) is inside the publish window (ends {window_end}); move its text and image to the main page")
            continue
        for label, html in (main_pages or {}).items():
            plain = _h.unescape(re.sub(r"<[^>]+>", " ", html or ""))
            if t in plain or (it.get("image") and it["image"] in (html or "")):
                hits.append(f"R163: far-future item {t!r} is on the main page ({label})")
        for label, html in (list_pages or {}).items():
            plain = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", html or "")))
            if t not in plain:
                hits.append(f"R163: {label} lacks the title {t!r}")
            for line in text:
                if re.sub(r"\s+", " ", line) not in plain:
                    hits.append(f"R163: {label} lacks flyer text {line[:50]!r}")
            if it.get("image") and it["image"] not in (html or ""):
                hits.append(f"R163: {label} lacks the flyer image for {t!r}")
            if it.get("source_page") and it["source_page"] not in (html or ""):
                hits.append(f"R163: {label} lacks the Source link for {t!r}")
    return hits



# --- R161 begin (retired Gmail label names may appear in this block) ---
# R161 (Steven, Dec 2 2026 11:56 PM ET, voice): Gmail label-folder intake is retired.
# Gmail label intake retired Dec 2, 2026 (Steven): emails are identified by sender per R158. The gotwicz phnews-omit folder is a separate open item; the builder does not check it.
# No code in this repo read or applied those labels (searched scripts/, builder/, docs/, tests/, and git history on dec6-draft at 598e302c, and there is no legacy-pipeline tree), so nothing was commented out. Sender searches and R158 stay active.
R161_GUARD = "gmail_label_intake_retired_problems"
R161_RETIRED_NOTE = (
    "Gmail label intake retired Dec 2, 2026 (Steven): emails are identified by sender per R158. "
    "The gotwicz phnews-omit folder is a separate open item; the builder does not check it."
)
# Unambiguous Gmail label names only. Do not list bare "PH Newsletter" (NAS paths) or bare
# "shareholders-report" / "community-notice" (archive page slugs and source-copy wording).
R161_LABEL_PATTERNS = (
    r"chair-meetings",
    r"shareholders-weekly",
    r"shareholders-monthly",
    r"phnews-omit",
    r"PH Newsletter/(?:community-notice|chair-meetings|shareholders-weekly|shareholders-monthly|shareholders-report|phnews-omit)",
    r"""label\s*:\s*['\"]PH Newsletter['\"]""",
)
R161_LABEL_RES = tuple(re.compile(p) for p in R161_LABEL_PATTERNS)
R161_REQUIRED_PHRASES = (
    "Gmail label-folder intake is retired",
    "emails are identified by sender",
    "R158",
    "Dec 2, 2026",
    "chair-meetings",
    "shareholders-weekly",
    "shareholders-monthly",
    "shareholders-report",
    "phnews-omit",
    "builder does not check it",
    "gotwicz",
    "palmhillblast",
)
R161_SCAN_ROOTS = ("scripts", "builder", "docs", "tests")
R161_SKIP_SUFFIXES = {".html", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf", ".pyc", ".ico", ".woff", ".woff2", ".ttf", ".eot"}
R161_SKIP_PARTS = ("golden", "__pycache__", "node_modules")
R161_ALLOW_RELPATHS = frozenset({
    "STYLE-RULES.md",
    "tests/test_r161_gmail_label_intake.py",
})
R161_BLOCK_BEGIN = "# --- R161 begin (retired Gmail label names may appear in this block) ---"
R161_BLOCK_END = "# --- R161 end ---"


def _r161_rule_text(repo):
    """Return the STYLE-RULES.md R161 table row, or '' if it is missing."""
    p = _Path(repo) / "STYLE-RULES.md"
    if not p.is_file():
        return ""
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("| R161 |"):
            return line
    return ""


def _r161_strip_js_comments(text):
    """Replace // and /* */ comments with spaces, keeping line breaks so line numbers stay aligned."""
    out = []
    i, n, in_s, in_block = 0, len(text), None, False
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if in_block:
            if ch == "*" and nxt == "/":
                out.append("  "); i += 2; in_block = False; continue
            out.append("\n" if ch == "\n" else " "); i += 1; continue
        if in_s:
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(text[i + 1]); i += 2; continue
            if ch == in_s:
                in_s = None
            i += 1; continue
        if ch in ("'", '"', "`"):
            in_s = ch; out.append(ch); i += 1; continue
        if ch == "/" and nxt == "*":
            in_block = True; out.append("  "); i += 2; continue
        if ch == "/" and nxt == "/":
            while i < n and text[i] != "\n":
                out.append(" "); i += 1
            continue
        out.append(ch); i += 1
    return "".join(out)


def _r161_active_by_line(text, suffix):
    """Map 1-based line numbers to uncommented source text on that line."""
    import io, tokenize
    lines = text.splitlines()
    active = {i: "" for i in range(1, len(lines) + 1)}
    if suffix == ".py":
        try:
            for tok in tokenize.generate_tokens(io.StringIO(text).readline):
                if tok.type == tokenize.COMMENT:
                    continue
                if tok.type in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT,
                                tokenize.ENCODING, tokenize.ENDMARKER):
                    continue
                for ln in range(tok.start[0], tok.end[0] + 1):
                    if ln in active:
                        active[ln] += tok.string + " "
        except (tokenize.TokenError, IndentationError):
            for i, line in enumerate(lines, 1):
                active[i] = "" if line.lstrip().startswith("#") else re.sub(r"#.*$", "", line)
        return active
    if suffix in {".js", ".mjs", ".cjs", ".ts"}:
        text = _r161_strip_js_comments(text)
        for i, line in enumerate(text.splitlines(), 1):
            active[i] = line
        return active
    # Markdown and other text: full-line # or <!-- --> ignored; otherwise the line is active.
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("#") or s.startswith("<!--"):
            active[i] = ""
        else:
            active[i] = re.sub(r"<!--.*?-->", " ", line)
    return active


def r161_hits_in_text(text, path="sample.py"):
    """Return problem strings for uncommented retired-label references in `text`. `path` is only for the message."""
    suffix = _Path(path).suffix.lower() or ".py"
    # Skip the marked R161 implementation block in style_rules.py (and any copy of those markers).
    if R161_BLOCK_BEGIN in text and R161_BLOCK_END in text:
        a = text.find(R161_BLOCK_BEGIN)
        b = text.find(R161_BLOCK_END)
        if 0 <= a < b:
            # Keep line count: replace the block with blank lines.
            head, mid, tail = text[:a], text[a:b], text[b:]
            text = head + re.sub(r"[^\n]", " ", mid) + tail
    hits = []
    for ln, active in _r161_active_by_line(text, suffix).items():
        if not active.strip():
            continue
        for rx in R161_LABEL_RES:
            m = rx.search(active)
            if m:
                hits.append(f"R161: {path}:{ln}: active code references retired Gmail label {m.group(0)!r}")
    return hits


def _r161_scan_repo(repo):
    root = _Path(repo)
    hits = []
    for folder in R161_SCAN_ROOTS:
        base = root / folder
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(root).as_posix()
            if rel in R161_ALLOW_RELPATHS:
                continue
            if p.suffix.lower() in R161_SKIP_SUFFIXES:
                continue
            if any(part in R161_SKIP_PARTS for part in p.parts):
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            hits.extend(r161_hits_in_text(text, rel))
    return hits


def gmail_label_intake_retired_problems(repo):
    """R161 guard: the written rule is present, and no uncommented code references retired Gmail labels."""
    hits = []
    rule = _r161_rule_text(repo)
    if not rule:
        hits.append("R161: STYLE-RULES.md has no R161 row")
    else:
        for phrase in R161_REQUIRED_PHRASES:
            if phrase not in rule:
                hits.append(f"R161: STYLE-RULES.md R161 row is missing {phrase!r}")
    hits.extend(_r161_scan_repo(repo))
    return hits
# --- R161 end ---


# R166 (Steven, Dec 4 2026, voice): the Oct 19 holiday card reprint leads Community Notices.
R166_FROM = "2026-12-06"
R166_GUARD = "holiday_card_lead_problems"
R166_TITLE = "Must drop off your holiday cards by Friday, December 18th"
R166_SECOND = "Recycling"  # R171: Bender reminder removed; Recycling is second
R166_PAGE = "2026-10-19-holiday-card-notice.html"
R166_HANUKKAH = "Hanukkah cards by Friday, December 18th."
R166_CHRISTMAS = "Christmas cards by Friday, December 18th."
R166_FORBIDDEN_TITLE = "Holiday Card Drop-off"


def holiday_card_lead_problems(issue, html, page_html="", label=""):
    """R166 (amended R186): holiday card stays in Community Notices with the exact title, both Friday Dec 18 deadlines, and R170 title+More only. It no longer has to lead."""
    if not issue or issue < R166_FROM:
        return []
    from html import unescape as _ue
    import re as _re
    where = f" in {label}" if label else ""
    hits = []
    titles = [t for t, _d in r143_notices_from_html(html)]
    if not titles:
        hits.append(f"R166: no Community Notices found{where}")
        return hits
    if R166_TITLE not in titles:
        hits.append(f"R166: Community Notices missing {R166_TITLE!r}{where}")
    if R166_FORBIDDEN_TITLE in html or R166_FORBIDDEN_TITLE in (page_html or ""):
        hits.append(f"R166: forbidden wording {R166_FORBIDDEN_TITLE!r} is present{where}")
    # R170: the main-page card is title + More only (no date line, no deadline teaser).
    cn = html
    i = (html or "").find("Community Notices")
    j = (html or "").find("Community Stories", i) if i >= 0 else -1
    card = html[i:j] if i >= 0 and j > i else (html or "")
    # first notice row: from the title to the next title or section end
    ti = card.find(R166_TITLE)
    if ti >= 0:
        nxt = card.find('font-weight:bold;color:#333333;text-align:left;padding-right:', ti + len(R166_TITLE))
        row = card[ti:nxt if nxt > 0 else len(card)]
        if 'class="ph-notice-date"' in row or "Hanukkah cards by:" in row:
            hits.append(f"R170: holiday card notice must not have a date line on the main page{where}")
        row_txt = _ue(_re.sub(r"<[^>]+>", " ", row))
        if R166_HANUKKAH in row_txt or R166_CHRISTMAS in row_txt:
            hits.append(f"R170: holiday card notice must not repeat the Hanukkah/Christmas deadline lines on the main page{where}")
        if not _re.search(r'href="[^"]*2026-10-19-holiday-card-notice\.html"[^>]*>More →', row):
            hits.append(f"R170: holiday card notice must have More → to {R166_PAGE}{where}")
    # Full-email page keeps the original body and both Friday, December 18th deadlines (R166).
    page = _ue(_re.sub(r"<[^>]+>", " ", (page_html or "")))
    if page_html:
        if R166_HANUKKAH not in page:
            hits.append(f"R166: full page missing {R166_HANUKKAH!r}{where}")
        if R166_CHRISTMAS not in page:
            hits.append(f"R166: full page missing {R166_CHRISTMAS!r}{where}")
        if "Holiday Card box in either clubhouse" not in page:
            hits.append(f"R166: missing Holiday Card box in either clubhouse{where}")
        if "volunteered to collect and hand-deliver" not in page:
            hits.append(f"R166: missing volunteer collect and hand-deliver wording{where}")
        if "Bill Bender, Kate Wesolowski and Mike Okash" not in page:
            hits.append(f"R166: missing the three signatories{where}")
    return hits


# R167 (Steven, Dec 4 2026 9:42 PM ET, voice): letters go after main sections, before the Reference Guide.
R167_FROM = "2026-12-06"
R167_GUARD = "letters_placement_problems"
R167_SECTION = "Letters"
R167_BEFORE = "Residents Reference Guide"
R167_AFTER = "Did You Know?"


def letters_placement_problems(issue, html, letters=None, label=""):
    """R167: Letters section sits after Did You Know? and immediately before the Residents Reference Guide."""
    if not issue or issue < R167_FROM:
        return []
    if not letters:
        return []
    where = f" in {label}" if label else ""
    hits = []
    # Headings as they appear in the built page
    heads = []
    import re as _re
    for m in _re.finditer(r">([^<]+)</span>", html):
        t = m.group(1).replace("&amp;", "&")
        if t in {
            "Committee & Board Meeting Schedules", "Committee Chair Reports",
            "Events - This Week", "Events - Next Week", "Events - Upcoming",
            "Recurring Meetings & Events", "Community Notices",
            "Community Stories", "From the Board President", "Did You Know?",
            "Letters", "Residents Reference Guide", "Weekly Manager Update",
            "Monthly Shareholders Report",
        }:
            if t not in heads:
                heads.append(t)
    if R167_SECTION not in heads:
        hits.append(f"R167: {R167_SECTION!r} section is missing{where}")
        return hits
    if R167_BEFORE not in heads:
        hits.append(f"R167: {R167_BEFORE!r} not found, cannot check placement{where}")
        return hits
    i = heads.index(R167_SECTION)
    j = heads.index(R167_BEFORE)
    if i != j - 1:
        hits.append(f"R167: {R167_SECTION} is not immediately before {R167_BEFORE} (order: {heads}){where}")
    if R167_AFTER in heads and heads.index(R167_AFTER) > i:
        hits.append(f"R167: {R167_SECTION} appears before {R167_AFTER}{where}")
    # Fireside Chat card present
    for item in letters:
        title = item.get("title") if isinstance(item, dict) else item[0]
        if title and title not in html:
            hits.append(f"R167: letter {title!r} is not on the page{where}")
    # Must not appear as a Community Notice
    notices = [t for t, _d in r143_notices_from_html(html)]
    for item in letters:
        title = item.get("title") if isinstance(item, dict) else item[0]
        if title in notices:
            hits.append(f"R167: letter {title!r} was placed in Community Notices{where}")
    return hits


# R168 (Steven, Dec 4 2026 9:42 PM ET, voice): email-sourced detail pages use clean paragraph separation.
R168_FROM = "2026-12-06"
R168_GUARD = "email_page_paragraph_problems"


def email_body_blocks(html):
    """Body .ph-detail blocks on a notice/letter copy page, excluding the Subject/From/Sent row."""
    import re as _re
    from html import unescape as _ue
    blocks = []
    # The subject row is in a ph-row ph-alt; body is the following ph-row.
    body = html
    # Drop the subject/from/sent row if present
    body = _re.sub(
        r'<div class="ph-row ph-alt">.*?</div>\s*</div>',
        "",
        body,
        count=1,
        flags=_re.S,
    )
    for m in _re.finditer(r'<div class="ph-detail">(.*?)</div>', body, flags=_re.S):
        text = _ue(_re.sub(r"<[^>]+>", " ", m.group(1)))
        text = " ".join(text.split())
        if not text:
            continue
        if text.startswith("Subject:"):
            continue
        blocks.append(text)
    return blocks


def email_page_paragraph_problems(pages, label=""):
    """R168: a newly built email-sourced detail page must not render as one clumped paragraph when the source has multiple paragraphs.

    pages: iterable of (name, html, source_para_count).
    source_para_count is the number of body paragraphs in the builder source (signature counts).
    """
    where = f" in {label}" if label else ""
    hits = []
    for name, html, src_n in pages:
        blocks = email_body_blocks(html)
        if src_n >= 2 and len(blocks) < 2:
            hits.append(
                f"R168: {name} has {len(blocks)} body paragraph(s) but the source has {src_n}{where}"
            )
        # A single .ph-detail that contains the entire body when src_n >= 2 is a clump
        if src_n >= 2 and len(blocks) == 1:
            hits.append(f"R168: {name} renders as one clumped paragraph{where}")
    return hits


def existing_email_pages_paragraph_report(repo_pages, current_names):
    """Scan existing email-sourced detail pages; return names that would fail R168 (do not rewrite them)."""
    from pathlib import Path as _P
    fails = []
    for p in sorted(_P(repo_pages).glob("*.html")):
        if p.name in current_names:
            continue
        text = p.read_text(encoding="utf-8")
        # Heuristic: a source-copy page generated by notice_page.py
        if "Generated by scripts/notice_page.py" not in text and "ph-archive-nav:none (community notice source copy" not in text:
            continue
        blocks = email_body_blocks(text)
        # Would fail if the page looks like a long single clump (one body block with multiple sentences)
        if len(blocks) <= 1:
            blob = blocks[0] if blocks else ""
            if blob.count(".") >= 3 or blob.count("!") + blob.count("?") >= 2:
                fails.append(p.name)
    return fails

# R169 (Steven, Dec 4 2026 ~10:45 PM ET): chair-report summaries use 15px like other item bodies, not 17px/1.45.
R169_FROM = "2026-12-06"
R169_GUARD = "chair_report_type_problems"
R169_BODY = "font-size:15px;color:#333333"
R169_FORBIDDEN = "font-size:17px;line-height:1.45"


def chair_report_type_problems(issue, html, label=""):
    """R169: Committee Chair Reports item text is 15px, not the old 17px / 1.45 line-height."""
    if not issue or issue < R169_FROM or not html:
        return []
    where = f" in {label}" if label else ""
    hits = []
    i = html.find("Committee Chair Reports")
    if i < 0:
        return [f"R169: Committee Chair Reports section not found{where}"]
    j = html.find("canonical-section", i + 10)
    sec = html[i:j] if j > i else html[i:]
    if R169_FORBIDDEN in sec:
        hits.append(f"R169: chair-report item still uses 17px with line-height 1.45{where}")
    if R169_BODY not in sec and "No reports this week" not in sec:
        # R179 archive-only cards have a title and the Archives link, and no summary body to size.
        if "Committee Report Archives" not in sec:
            hits.append(f"R169: chair-report summary is not the shared 15px body size{where}")
    return hits


# R171 (Steven, Dec 4 2026 ~10:45 PM ET): Bender reminder off the Dec 6 issue; page file stays.
R171_FROM = "2026-12-06"
R171_GUARD = "bender_reminder_removed_problems"
R171_TITLE = "Christmas Greeting Reminder"
R171_PAGE = "2026-12-04-christmas-greeting-reminder-notice.html"


def bender_reminder_removed_problems(issue, html, repo=None, label=""):
    """R171: the reminder is not a Community Notice on Dec 6+; its Vercel page file remains."""
    if not issue or issue < R171_FROM:
        return []
    where = f" in {label}" if label else ""
    hits = []
    titles = [t for t, _d in r143_notices_from_html(html or "")]
    if R171_TITLE in titles:
        hits.append(f"R171: {R171_TITLE!r} must not appear in Community Notices{where}")
    pf = _repo_root(repo) / "pages" / R171_PAGE
    if not pf.exists():
        hits.append(f"R171: page file {R171_PAGE} must stay published{where}")
    return hits


# R172 (Steven, Dec 4 2026 ~10:45 PM ET): President's Message main page = first archived paragraph only.
R172_FROM = "2026-12-06"
R172_GUARD = "dec6_president_lead_problems"
R172_OCTOBER_PAGE = "2026-10-10-henry-klain-presidents-message-october.html"
R172_LEAD_START = "I understand there have been questions regarding the status of Palm Hill"
R172_LEAD_END = "this matter is presently being addressed and deserves further consideration"
R172_READ = "Read Full Message"
R172_ARCHIVES = "President's Message Archives"


def r172_lead_text(cfg, repo=None):
    """First body paragraph of the archived President's Message, wording unchanged."""
    t = _r157_article(cfg, repo)
    paras = re.findall(r"<p>(.*?)</p>", t, re.S)
    if not paras:
        raise SystemExit("R172: archived President's Message has no <p> body paragraph")
    # The lead is the FIRST body paragraph of the linked page (Dec 18 2026: Henry's Dec 17 holiday message).
    # October 2026 page: its first paragraph is the one containing R172_LEAD_START, so Dec 6 is unchanged.
    txt = re.sub(r"<[^>]+>", "", paras[0])
    txt = __import__("html").unescape(txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    if not txt:
        raise SystemExit("R172: first body paragraph of the archived message page is empty")
    if cfg.get("page") == R172_OCTOBER_PAGE and R172_LEAD_START not in txt:
        raise SystemExit("R172: first-paragraph wording not found on the archived message page")
    return txt


def r172_lead_html(cfg, repo=None):
    txt = r172_lead_text(cfg, repo)
    return f'<p style="margin:0 0 8px 0;">{__import__("html").escape(txt, quote=False)}</p>'


def dec6_president_lead_problems(issue, html, cfg, repo=None, label=""):
    """R172: main page shows only the first archived paragraph, plus Read Full Message and Archives links."""
    if not issue or issue < R172_FROM or not cfg:
        return []
    where = f" in {label}" if label else ""
    hits = []
    span = _r156_section(html or "")
    if not span:
        return [f"R172: the From the Board President section is missing{where}"]
    sec = html[span[0]:span[1]]
    want = _r156_norm(r172_lead_text(cfg, repo))
    m = re.search(r'<div class="ph-reprint-body" style="[^"]*">(.*?)</div>', sec, re.S)
    body = m.group(1) if m else ""
    got = _r156_norm(body)
    if not m:
        hits.append(f"R172: the President's Message lead paragraph (ph-reprint-body) is not on the main page{where}")
    elif got != want:
        hits.append(f"R172: main-page text is not the first archived paragraph word for word{where}")
    if R172_LEAD_END.split()[-1] and "Land Advisory Team" in got:
        hits.append(f"R172: the full message is still on the main page; show only the first paragraph{where}")
    if R172_READ not in sec:
        hits.append(f"R172: missing {R172_READ!r} link{where}")
    if R172_ARCHIVES not in sec and "President&#x27;s Message Archives" not in sec:
        hits.append(f"R172: missing President's Message Archives link{where}")
    return hits



# ---------------------------------------------------------------------------------------------------------------------------
# R174 (Steven, Dec 5 2026 12:14 AM ET, voice): every Listen control opens the article's OWN page with ?listen=1.
# iOS blocks speechSynthesis.speak() once a hidden-iframe / background article load has finished, so the website in-place reader
# (hidden iframe + speak) is retired. On the target page the "Tap to listen" bar starts speech inside the tap (R119 / page_listen_v2).
R174_FROM = "2026-12-06"
R174_BAD_SOURCE = ("iframe", "speechSynthesis", "SpeechSynthesisUtterance", "phParts", "createElement")
_R174_LINK = re.compile(r'<a\b([^>]*)>((?:(?!</a>).)*?)</a>', re.S)


def listen_href(href):
    """R174: the href with ?listen=1 (or &listen=1) added when missing; any #fragment kept at the end."""
    if re.search(r"[?&]listen=1(?:&|#|$)", href):
        return href
    base, frag = (href.split("#", 1) + [""])[:2]
    out = base + ("&" if "?" in base else "?") + "listen=1"
    return out + ("#" + frag if frag else "")


def listen_links(html):
    """R174: [(href, tag_attrs)] of every anchor whose visible text is the word Listen (icon image allowed)."""
    found = []
    for m in _R174_LINK.finditer(html or ""):
        txt = re.sub(r"<[^>]+>", "", m.group(2)).strip()
        if txt not in ("Listen", "Stop"):
            continue
        h = re.search(r'href="([^"]*)"', m.group(1))
        found.append((h.group(1) if h else "", m.group(1)))
    return found


def apply_listen_links(html):
    """R174 (builder pass): add ?listen=1 to every Listen anchor that lacks it. Returns (html, number changed)."""
    n = [0]
    def fix(m):
        txt = re.sub(r"<[^>]+>", "", m.group(2)).strip()
        if txt not in ("Listen", "Stop"):
            return m.group(0)
        def sub(h):
            new = listen_href(h.group(1))
            if new != h.group(1): n[0] += 1
            return 'href="' + new + '"'
        attrs = re.sub(r'href="([^"]*)"', sub, m.group(1), count=1)
        return "<a" + attrs + ">" + m.group(2) + "</a>"
    return _R174_LINK.sub(fix, html or ""), n[0]


def listen_nav_source_problems(src):
    """R174: the shared in-place block (scripts/listen_inplace.html) may only make links carry ?listen=1; no hidden iframe, no speech."""
    bad = [w for w in R174_BAD_SOURCE if w.lower() in (src or "").lower()]
    return [f"R174: scripts/listen_inplace.html still has the background-load / speech path ({', '.join(bad)})"] if bad else []


def listen_link_problems(issue, html, label="", repo=None):
    """R174: every Listen link on the main page (preview + SEND) has ?listen=1; the website block loads nothing in the background."""
    if not issue or issue < R174_FROM:
        return []
    where = f" in {label}" if label else ""
    hits = []
    links = listen_links(html)
    if not links:
        return [f"R174: no Listen links found{where}"]
    for href, _a in links:
        if not href.startswith("https://") or not re.search(r"[?&]listen=1(?:&|#|$)", href):
            hits.append(f"R174: Listen link without ?listen=1 (or not an absolute article-page URL){where}: {href[:110]}")
    m = re.search(r"<!-- ph-inplace-listen:start -->.*?<!-- ph-inplace-listen:end -->", html or "", re.S)
    if m:
        hits += [h + where for h in listen_nav_source_problems(m.group(0))]
    return hits[:6]


# R175 (Steven, Dec 5 2026 12:14 AM ET, voice): Free Golf Lessons on Sun Dec 6 start at 2:30 PM (the early time); 3:00 is dropped.
R175_FROM = "2026-12-06"
R175_TITLE = "Free Golf Lessons"
R175_DATE_TEXT = "Sunday, Dec 6, 2026"
R175_TIME = "2:30 PM"
R175_DROPPED = "3:00 PM"


def golf_lessons_time_problems(issue, html, label=""):
    """R175: the Free Golf Lessons row on the Dec 6 main page shows 2:30 PM and never 3:00 PM."""
    if not issue or issue < R175_FROM or issue > "2026-12-06":
        return []
    where = f" in {label}" if label else ""
    rows = [m.start() for m in re.finditer(r">" + re.escape(R175_TITLE) + r"</td>", html or "")]
    if not rows:
        return [f"R175: the {R175_TITLE} row is missing{where}"]
    hits = []
    for i in rows:
        seg = html[i:i + 900]
        seg = seg.split("</table>", 1)[0]
        if R175_DATE_TEXT not in seg:
            continue
        if R175_TIME not in seg:
            hits.append(f"R175: {R175_TITLE} {R175_DATE_TEXT} does not show {R175_TIME}{where}")
        if R175_DROPPED in seg:
            hits.append(f"R175: {R175_TITLE} still shows the dropped {R175_DROPPED} time{where}")
    return hits


# ---------------------------------------------------------------------------------------------------------------------------
# R176 (Steven, Dec 5 2026 ~12:43 AM ET, voice): the Dec 6 President's Message reprint line is replaced by a bold headline.
R176_FROM = "2026-12-06"
R176_GUARD = "dec6_president_headline_problems"
R176_HEADLINE = "Palm Hill\u2019s Land Purchase Initiative"  # typographic apostrophe, title case, matching the message text
R176_HEADLINE_STYLE = "font-size:15px;line-height:18px;font-weight:bold;color:#333333;margin-top:2px;text-align:left;"
R176_FORBIDDEN = ("Reprint", "Also published in the")


def r176_headline_text(cfg=None):
    rp = (cfg or {}).get("reprint") or {}
    t = rp.get("headline")
    if t and t is not True:
        return t
    return R176_HEADLINE


def r176_headline_html(cfg=None):
    """R176: email-safe bold headline that replaces the R157 Reprint note on the main page."""
    return f'<div class="ph-president-headline" style="{R176_HEADLINE_STYLE}">{_h.escape(r176_headline_text(cfg), quote=False)}</div>'


def _r176_is_bold(tag):
    st = re.search(r'style="([^"]*)"', tag or "")
    style = (st.group(1) if st else "").lower().replace(" ", "")
    if "font-weight:bold" in style or "font-weight:700" in style:
        return True
    if re.search(r"<(?:b|strong)\b", tag or "", re.I):
        return True
    return False


def dec6_president_headline_problems(issue, html, cfg=None, label=""):
    """R176: the From the Board President section has the bold headline and no Reprint / Link credit line."""
    if not issue or issue < R176_FROM:
        return []
    where = f" in {label}" if label else ""
    hits = []
    span = _r156_section(html or "")
    if not span:
        return [f"R176: the From the Board President section is missing{where}"]
    sec = html[span[0]:span[1]]
    want = r176_headline_text(cfg)
    m = re.search(r'<div class="ph-president-headline"([^>]*)>(.*?)</div>', sec, re.S)
    if not m:
        hits.append(f"R176: the bold headline {want!r} is missing{where}")
        return hits
    got = _r156_norm(m.group(2))
    if got != _r156_norm(want):
        hits.append(f"R176: headline text is {got!r}, expected {want!r}{where}")
    if not _r176_is_bold("<div class='ph-president-headline'" + m.group(1) + ">" + m.group(2)):
        hits.append(f"R176: the headline must be bold (font-weight:bold){where}")
    if 'class="ph-reprint-note"' in sec or any(x in sec for x in R176_FORBIDDEN):
        hits.append(f"R176: the Reprint / Also published in the Palm Hill Link line must not appear{where}")
    return hits


# R177 (Steven, Dec 5 2026 ~12:43 AM ET, voice): Fireside Chat items go at the end of Community Notices,
# never as their own section and never under Letters.
R177_FROM = "2026-12-06"
R177_GUARD = "fireside_chat_notice_problems"
R177_TITLE = "Fireside Chat"
R177_PAGE = "2026-12-04-fireside-chat-letter.html"
R177_URL = "https://palmhillnews.vercel.app/pages/" + R177_PAGE


def fireside_chat_notice_problems(issue, html, label=""):
    """R177: Fireside Chat is the last Community Notice; no Letters section; no standalone Fireside section; URL + ?listen=1 stay."""
    if not issue or issue < R177_FROM:
        return []
    where = f" in {label}" if label else ""
    hits = []
    notices = r143_notices_from_html(html or "")
    titles = [t for t, _d in notices]
    if R177_TITLE not in titles:
        hits.append(f"R177: {R177_TITLE!r} is not in Community Notices{where}")
    elif titles[-1] != R177_TITLE:
        hits.append(f"R177: {R177_TITLE!r} must be the last Community Notice, not {titles[-1]!r}{where}")
    if re.search(r">Letters</span>", html or ""):
        hits.append(f"R177: the Letters section must not appear when the only letter is a Fireside Chat{where}")
    # A standalone section uses the green section-title bar, not the item title inside Community Notices.
    if re.search(r'class="section-title"[^>]*>[^<]*<span[^>]*>\s*Fireside Chat\s*</span>', html or ""):
        hits.append(f"R177: Fireside Chat must not be its own section{where}")
    if R177_URL not in (html or ""):
        hits.append(f"R177: the Fireside Chat page URL {R177_URL} must stay on the main page{where}")
    listen = R177_URL + "?listen=1"
    if listen not in (html or ""):
        hits.append(f"R177: the Fireside Chat Listen link must be {listen}{where}")
    return hits


# R178 (Steven, Dec 5 2026 ~12:43 AM ET, voice): Story of the Month gets one small photo on the main page;
# all photos go on the article page.
R178_FROM = "2026-12-06"
R178_GUARD = "story_of_the_month_thumbnail_problems"
R178_MIN_W, R178_MAX_W = 90, 110
R178_THUMB_SRC = "https://palmhillnews.vercel.app/assets/images/phnews/2026-12/carolyn-hooper-wheel-of-fortune-december-2026.jpg"
R178_BATON_SRC = "https://palmhillnews.vercel.app/assets/images/phnews/2026-12/carolyn-hooper-baton-twirler-december-2026.jpg"
R178_PAGE = "2026-12-carolyn-hooper-still-serving.html"


def _r178_img_width(tag):
    m = re.search(r'\bwidth="(\d+)"', tag or "")
    return int(m.group(1)) if m else 0


def story_of_the_month_thumbnail_problems(issue, html, story_page_html=None, thumbnail=None, label=""):
    """R178: the main-page Story of the Month card has one small absolute-URL thumbnail; the article page has all photos."""
    if not issue or issue < R178_FROM:
        return []
    where = f" in {label}" if label else ""
    hits = []
    rec = thumbnail or {}
    src = (rec.get("src") or R178_THUMB_SRC).strip()
    alt = (rec.get("alt") or "").strip()
    sec = r145_community_stories_section(html) or html or ""
    imgs = list(re.finditer(r"<img\b[^>]*>", sec, re.I))
    # Ignore the Listen speaker icon.
    story_imgs = [m.group(0) for m in imgs if "speaker-read-aloud" not in m.group(0) and "section-title" not in m.group(0)]
    # The section heading may include a 36px icon; skip those too.
    story_imgs = [t for t in story_imgs if 'width="36"' not in t and "speaker-read-aloud" not in t]
    thumb = [t for t in story_imgs if src in t]
    if not thumb:
        hits.append(f"R178: the Story of the Month main-page card is missing the small photo {src}{where}")
    else:
        tag = thumb[0]
        if not src.startswith("https://palmhillnews.vercel.app/"):
            hits.append(f"R178: thumbnail src must be an absolute palmhillnews.vercel.app URL{where}")
        w = _r178_img_width(tag)
        if not (R178_MIN_W <= w <= R178_MAX_W):
            hits.append(f"R178: thumbnail width is {w or 'missing'}px, must be {R178_MIN_W}-{R178_MAX_W}px{where}")
        if alt and f'alt="{alt}"' not in tag and f"alt='{alt}'" not in tag:
            # allow HTML-escaped alt
            esc = _h.escape(alt, quote=True)
            if f'alt="{esc}"' not in tag:
                hits.append(f"R178: thumbnail is missing its alt text{where}")
        elif 'alt="' not in tag and "alt='" not in tag:
            hits.append(f"R178: thumbnail is missing alt text{where}")
    if R178_BATON_SRC in sec and re.search(r'<img\b[^>]*' + re.escape(R178_BATON_SRC), sec):
        hits.append(f"R178: the main-page card must show only the one small photo, not the baton-twirler photo{where}")
    if story_page_html is not None:
        for need, name in ((R178_BATON_SRC, "baton twirler"), (R178_THUMB_SRC, "Wheel of Fortune")):
            if need not in story_page_html or not re.search(r"<img\b[^>]*" + re.escape(need), story_page_html):
                hits.append(f"R178: the story page must show the {name} photo{where}")
    return hits


# ---------------------------------------------------------------------------------------------------------------------------
# R179 (Steven, Dec 5 2026 ~1:26 AM ET, voice; updated Dec 5 ~2:48 AM ET, voice): the Committee Chair Reports
# section on the Dec 6 main page keeps its heading and one "Committee Report Archives →" link, and no committee
# title line (the earlier title-only Golf Advisory card is now off the main page). The report body, Listen, date
# and Read Full Report stay off the main page. The report page stays published (existing URLs stay valid); the
# committee-reports archive page is not edited by this rule.
# Narrowed (Steven, Dec 19 2026, chat "Yes and send me a review copy of the nl with all our updates", approving
# narrowing R179 and putting Elaine Cole's Dec 9 Planning and Environmental Committee report card on the Dec 20 main
# page): R179 was written for Dec 6 and had been carried forward to every later issue. From Dec 13 on it applies only
# to a week with no fresh chair report (heading + Archives link only, no placeholder); a later week with a fresh chair
# report inside the 30-day window shows its card normally under R77.
R179_FROM = "2026-12-06"
R179_GUARD = "chair_archive_only_problems"
R179_TITLE = "Golf Advisory Committee"
R179_ARCHIVES = "Committee Report Archives →"
R179_ARCH_URL = "https://palmhillnews.vercel.app/pages/archive/committee-reports.html"
R179_BODY = "During winter play"
R179_PAGE = "2026-11-10-golf-advisory-committee-report.html"
R179_CHAIR_NAMES = (
    "Golf Advisory Committee",
    "Communications Committee",
    "Planning and Environmental Committee",
    "Planning & Environmental Committee",
    "Buildings and Grounds Committee",
    "Building & Grounds Committee",
    "Finance Committee",
    "Compliance Committee",
    "Rules and Regulations Committee",
    "Real Estate Committee",
)
R179_TITLE_MARK = "font-weight:bold;color:#333333;text-align:left;padding-right"


def _chair_section(html):
    if not html:
        return ""
    h = html.find(">Committee Chair Reports</span>")
    if h < 0:
        return ""
    nxt = [x for x in (html.find(">From the Board President</span>", h + 1),
                       html.find(">Events - This Week</span>", h + 1),
                       html.find('class="canonical-section">', h + 40)) if x > 0]
    return html[h:min(nxt)] if nxt else html[h:]


def chair_archive_only_problems(issue, html, repo=None, label=""):
    """R179: Chair Reports is the heading + one Archives link only; no chair-name lines; report page stays.
    Narrowed Dec 19 2026 (Steven approved): after Dec 6, R179 applies only to a week with no fresh chair report
    (no report card in the section). A later week that shows a fresh chair card follows R77 (30-day window)."""
    if not issue or issue < R179_FROM:
        return []
    where = f" in {label}" if label else ""
    hits = []
    sec = _chair_section(html)
    if issue > R179_FROM and (R179_TITLE_MARK in sec or "Read Full Report" in sec):
        # R179 narrowed (Steven, Dec 19 2026): fresh chair report card on a later main page -> normal R77 behavior.
        # The heading and exactly one Committee Report Archives link must still be there.
        if ">Committee Chair Reports</span>" not in (html or ""):
            return [f"R179: the Committee Chair Reports heading is missing{where}"]
        _n = sec.count(R179_ARCHIVES)
        if _n != 1:
            hits.append(f"R179: Committee Report Archives → must appear exactly once in the section (found {_n}){where}")
        if R179_ARCH_URL not in sec:
            hits.append(f"R179: the Archives link must be {R179_ARCH_URL}{where}")
        if repo is not None:
            from pathlib import Path as _P
            if not (_P(repo) / "pages" / R179_PAGE).is_file():
                hits.append(f"R179: the report page pages/{R179_PAGE} must stay in the repo{where}")
        return hits
    if ">Committee Chair Reports</span>" not in (html or ""):
        return [f"R179: the Committee Chair Reports heading is missing{where}"]
    for name in R179_CHAIR_NAMES:
        if name in sec:
            hits.append(f"R179: chair-name line {name!r} must not appear in Committee Chair Reports{where}")
    if R179_TITLE_MARK in sec:
        hits.append(f"R179: Committee Chair Reports must not have a report title row{where}")
    if R179_BODY in sec:
        hits.append(f"R179: the Golf Advisory report body must not appear on the main page{where}")
    if re.search(r"listen-golf-advisory-committee-report", sec) or (">Listen</a>" in sec):
        hits.append(f"R179: Listen must not appear in the Committee Chair Reports section{where}")
    if "Read Full Report" in sec:
        hits.append(f"R179: Read Full Report must not appear in the Committee Chair Reports section{where}")
    if "No reports this week." in sec:
        hits.append(f"R179: the 'No reports this week.' placeholder must not appear{where}")
    n = sec.count(R179_ARCHIVES)
    if n != 1:
        hits.append(f"R179: Committee Report Archives → must appear exactly once in the section (found {n}){where}")
    if R179_ARCH_URL not in sec:
        hits.append(f"R179: the Archives link must be {R179_ARCH_URL}{where}")
    if repo is not None:
        from pathlib import Path as _P
        if not (_P(repo) / "pages" / R179_PAGE).is_file():
            hits.append(f"R179: the report page pages/{R179_PAGE} must stay in the repo{where}")
    return hits


# R180 (Steven, Dec 5 2026 ~1:28 AM ET, voice; supersedes the earlier "above Community Stories" request):
# the From the Board President section sits immediately after Committee Chair Reports.
# The Meetings name-then-location sort requested the same night is HELD and is not this rule.
R180_FROM = "2026-12-06"
R180_GUARD = "president_after_chair_problems"
R180_HEADS = (
    "Committee & Board Meeting Schedules", "Committee Chair Reports", "From the Board President",
    "Events - This Week", "Events - Next Week", "Events - Upcoming",
    "Recurring Meetings & Events", "Community Notices", "Community Stories",
    "Did You Know?", "Letters", "Stay Safe Online", "Residents Reference Guide",
    "Weekly Manager Update", "Monthly Shareholders Report",
)


def main_page_heads(html):
    """Section headings on a preview or SEND, in page order."""
    heads = []
    for m in re.finditer(r">([^<]+)</span>", html or ""):
        t = m.group(1).replace("&amp;", "&")
        if t in R180_HEADS and t not in heads:
            heads.append(t)
    return heads


def president_after_chair_problems(issue, html, label=""):
    """R180: From the Board President is the very next section after Committee Chair Reports."""
    if not issue or issue < R180_FROM:
        return []
    where = f" in {label}" if label else ""
    heads = main_page_heads(html)
    if "Committee Chair Reports" not in heads:
        return [f"R180: Committee Chair Reports is missing{where}"]
    if "From the Board President" not in heads:
        return [f"R180: From the Board President is missing{where}"]
    i = heads.index("Committee Chair Reports")
    j = heads.index("From the Board President")
    if j != i + 1:
        return [f"R180: From the Board President must sit directly under Committee Chair Reports (order: {heads}){where}"]
    return []


def move_section_after(html, moving, after, span_fn):
    """Move the canonical section `moving` to immediately after `after`. span_fn(html, heading) -> (start, end)."""
    a, b = span_fn(html, moving)
    block = html[a:b]
    html = html[:a] + html[b:]
    _c, d = span_fn(html, after)
    return html[:d] + block + html[d:]


# R195 (Steven, Dec 18 2026 7:16 PM ET, "lead with henrys message"): for the Dec 20 issue only, From the Board President
# (Henry Klain's holiday message) is the FIRST section, directly below the masthead and above Committee & Board Meeting
# Schedules. This replaces the R180 position (after Committee Chair Reports) for issues listed in R195_ISSUES only.
R195_ISSUES = ("2026-12-20",)
R195_GUARD = "president_leads_problems"
R195_FIRST = "Committee & Board Meeting Schedules"


def president_leads(issue):
    return bool(issue) and issue in R195_ISSUES


def move_section_before(html, moving, before, span_fn):
    """Move the canonical section moving to immediately before the section before."""
    a, b = span_fn(html, moving)
    block = html[a:b]
    html = html[:a] + html[b:]
    c, _d = span_fn(html, before)
    return html[:c] + block + html[c:]


def president_leads_problems(issue, html, label=""):
    """R195: From the Board President is the first section on the page, directly above Committee & Board Meeting Schedules."""
    if not president_leads(issue):
        return []
    where = f" in {label}" if label else ""
    heads = main_page_heads(html)
    if "From the Board President" not in heads:
        return [f"R195: From the Board President is missing{where}"]
    if heads[0] != "From the Board President":
        return [f"R195: From the Board President must be the first section, directly below the masthead (order: {heads}){where}"]
    if len(heads) < 2 or heads[1] != R195_FIRST:
        return [f"R195: {R195_FIRST} must come directly after From the Board President (order: {heads}){where}"]
    return []


# R181 (Steven, Dec 5 2026 ~1:29 AM ET): the trash box title is a link to the existing trash/recycling page.
R181_FROM = "2026-12-06"
R181_GUARD = "trash_title_link_problems"


def trash_title_link_problems(issue, html, label=""):
    """R181: the Reference Guide trash box title is an absolute link to the trash/recycling page, same text style."""
    if not issue or issue < R181_FROM:
        return []
    where = f" in {label}" if label else ""
    # _r140_section starts at the title text, which is inside the <a>; search a wider window.
    i = (html or "").find("Trash, Recycling")
    blob = (html[max(0, i - 400):html.find("</td>", i)] if i >= 0 else html) or ""
    if not re.search(r'<a href="' + re.escape(R181_TRASH_URL) + r'"[^>]*>Trash, Recycling &amp; Sanitation</a>', blob):
        return [f"R181: the trash box title must link to {R181_TRASH_URL}{where}"]
    return []


# R182 (Steven, Dec 5 2026 ~1:29 AM ET): Palm Hill Trash/Recycling is not listed in Helpful Webpages;
# it appears only as the R181 title link.
R182_FROM = "2026-12-06"
R182_GUARD = "helpful_trash_removed_problems"
R182_LABEL = "Palm Hill Trash/Recycling"


def _helpful_box(html):
    if not html or "Helpful Webpages</div>" not in html:
        return ""
    a = html.index("Helpful Webpages</div>")
    b = html.find("</td>", a)
    return html[a:b if b > a else a + 4000]


def helpful_trash_removed_problems(issue, html, label=""):
    """R182: Helpful Webpages no longer lists Palm Hill Trash/Recycling; the title link (R181) is the only mention."""
    if not issue or issue < R182_FROM:
        return []
    where = f" in {label}" if label else ""
    hits = []
    box = _helpful_box(html)
    if R182_LABEL in box or (R181_TRASH_URL in box and "Helpful Webpages" in box):
        hits.append(f"R182: {R182_LABEL!r} must not appear in Helpful Webpages{where}")
    return hits


# R183 / R184 are also enforced inside reference_trash_problems (clear bags; hours sentence; bags-out; debris).
R183_FROM = "2026-12-06"
R183_GUARD = "reference_trash_problems"
R184_FROM = "2026-12-06"
R184_GUARD = "reference_trash_problems"


# R185 (Steven, Dec 5 2026, voice, option two; amended ~12:16 PM ET to add Gail, Lisa and Teri and update the opening note):
# proofs go through MyNetWire to palmhillblast only; Clark forwards from palmhillblast Gmail to the proofers only when Steven explicitly says to.
R185_GUARD = "proof_send_target_problems"
R185_FROM = "2026-12-06"  # recorded from this issue on; the guard itself is not issue-content and always runs
PROOF_SEND_CONFIG_REL = "config/proof_send.json"
R185_ALLOWED_RECIPIENT = "palmhillblast@gmail.com"
R185_FILTER_PRIMARY = "gotwicz@gmail.com"
R185_MAX_COUNT = 2
R185_FILTER = "Steve L"
R185_FROM_NAME = "WebMaster"
R185_FROM_EMAIL = "noreply@palmhillcountryclub.net"
R185_SUBJECT = "Palm Hill Weekly Newsletter"
R185_FORBIDDEN_LIST = "Active All Users"
R185_FORWARD_FROM = "palmhillblast@gmail.com"
R185_FORWARD_METHOD = "gmail_forward"
R185_FORWARD_TO = ("susantfisher11@aol.com",)
R185_FORWARD_CC = ("tonysee99@outlook.com", "chassilcox@gmail.com", "stjmarie73@gmail.com", "gstott811@gmail.com", "lisasoslow@gmail.com", "teri.tranquility@yahoo.com")
R185_OPENING_NOTE = "Susan, please review this week's Palm Hill newsletter. Let me know if you see any issues. Thank you!"
R185_PROOFER_EMAILS = frozenset(R185_FORWARD_TO + R185_FORWARD_CC)
R185_FORBIDDEN_ADDRESS_PATTERNS = ("@palmhillcountryclub.net", "committee")
R185_FORBIDDEN_ROLE_ADDRESSES = ("calendarpalmhill@gmail.com",)
R185_OLD_OPENING_NOTE = "Susan, please review the latest, this week's Palm Hill newsletter. Let me know if you see any issues."
R185_REQUIRED_PHRASES = (
    "MyNetWire",
    "Email Publisher",
    "Steve L",
    "Alternate Email",
    "palmhillblast@gmail.com",
    "Active All Users",
    "WebMaster",
    "noreply@palmhillcountryclub.net",
    "Palm Hill Weekly Newsletter",
    "R123",
    "susantfisher11@aol.com",
    "tonysee99@outlook.com",
    "chassilcox@gmail.com",
    "stjmarie73@gmail.com",
    "gstott811@gmail.com",
    "lisasoslow@gmail.com",
    "teri.tranquility@yahoo.com",
    "calendarpalmhill@gmail.com",
    R185_OPENING_NOTE,
    "Gmail forward",
    "explicitly",
    "Gail Stott",
    "Lisa Bria",
    "Teri Bach",
)


def _norm_email(value):
    return " ".join(str(value or "").strip().lower().split())


def _email_list(value):
    if value is None:
        return []
    if isinstance(value, str):
        return [_norm_email(value)] if value.strip() else []
    return [_norm_email(v) for v in value if str(v).strip()]


def load_proof_send_config(repo=None):
    p = _repo_root(repo) / PROOF_SEND_CONFIG_REL
    if not p.is_file():
        return None
    return _json.loads(p.read_text(encoding="utf-8"))


def _r185_rule_text(repo=None):
    p = _repo_root(repo) / "STYLE-RULES.md"
    if not p.is_file():
        return ""
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("| R185 |"):
            return line
    return ""


def _r185_forbidden_address(addr):
    a = _norm_email(addr)
    if a in {_norm_email(x) for x in R185_FORBIDDEN_ROLE_ADDRESSES}:
        return True
    for pat in R185_FORBIDDEN_ADDRESS_PATTERNS:
        if pat.lower() in a:
            return True
    return False


def _proof_send_stage_problems(send):
    """Check the MyNetWire proof_send stage (recorded config or a proposed send)."""
    hits = []
    if not isinstance(send, dict):
        return ["R185: proof_send config is missing"]
    recips = _email_list(send.get("allowed_recipients") if "allowed_recipients" in send else send.get("recipients"))
    if recips != [R185_ALLOWED_RECIPIENT]:
        hits.append("R185: proof_send allowed recipients must be only palmhillblast@gmail.com")
    for addr in recips:
        if addr in R185_PROOFER_EMAILS:
            hits.append(f"R185: proofer address {addr} must not appear in the MyNetWire proof_send stage")
        if addr == R185_FILTER_PRIMARY:
            hits.append("R185: gotwicz@gmail.com is allowed only as the Steve L filter's unavoidable primary, not as an allowed_recipients entry")
        if _r185_forbidden_address(addr):
            hits.append(f"R185: proof_send recipient {addr} is a committee or role address")
    primary = _email_list(send.get("allowed_filter_primary") or send.get("filter_primary"))
    if primary and primary != [R185_FILTER_PRIMARY]:
        hits.append("R185: the only allowed Steve L filter primary is gotwicz@gmail.com")
    try:
        max_count = int(send.get("max_count"))
    except (TypeError, ValueError):
        max_count = None
        hits.append("R185: proof_send max_count must be 1 or 2")
    if max_count is not None and (max_count < 1 or max_count > R185_MAX_COUNT):
        hits.append("R185: proof_send max_count must be 1 or 2 (never greater than 2)")
    if str(send.get("filter") or "").strip() != R185_FILTER:
        hits.append("R185: proof_send filter must be 'Steve L'")
    if send.get("alternate_email") is not True:
        hits.append("R185: proof_send Alternate Email must be checked (true)")
    if str(send.get("from_name") or "").strip() != R185_FROM_NAME:
        hits.append("R185: proof_send From Name must be WebMaster")
    if _norm_email(send.get("from_email")) != R185_FROM_EMAIL:
        hits.append("R185: proof_send From Email must be noreply@palmhillcountryclub.net")
    if str(send.get("subject") or "").strip() != R185_SUBJECT:
        hits.append('R185: proof_send Subject must be "Palm Hill Weekly Newsletter"')
    lists = [str(x).strip() for x in (send.get("forbidden_lists") or [])]
    send_to = str(send.get("send_to") or send.get("list") or "").strip()
    if R185_FORBIDDEN_LIST not in lists and send_to != R185_FORBIDDEN_LIST:
        # recorded config must name the forbidden list; a proposed send using it still fails below
        if "forbidden_lists" in send or send_to == "":
            if R185_FORBIDDEN_LIST not in lists:
                hits.append("R185: proof_send forbidden_lists must include 'Active All Users'")
    if send_to == R185_FORBIDDEN_LIST or _norm_email(send_to) == _norm_email(R185_FORBIDDEN_LIST):
        hits.append("R185: never send a proof to Active All Users or any other list")
    if send_to and send_to != R185_FILTER and send_to != R185_FORBIDDEN_LIST:
        hits.append("R185: proof_send Send To must be the Steve L filter, never another list")
    return hits


def _proof_forward_stage_problems(fwd):
    """Check the Gmail proof_forward stage (recorded config or a proposed forward)."""
    hits = []
    if not isinstance(fwd, dict):
        return ["R185: proof_forward config is missing"]
    if _norm_email(fwd.get("from") or fwd.get("from_email")) != R185_FORWARD_FROM:
        hits.append("R185: proof_forward must be sent from palmhillblast@gmail.com")
    method = str(fwd.get("method") or "").strip().lower()
    if method and method != R185_FORWARD_METHOD:
        hits.append("R185: proof_forward must be a Gmail forward of the MyNetWire message")
    to = _email_list(fwd.get("to"))
    cc = _email_list(fwd.get("cc"))
    if to != list(R185_FORWARD_TO):
        hits.append("R185: proof_forward To must be exactly Susan Fisher (susantfisher11@aol.com), addressed first")
    if cc != list(R185_FORWARD_CC):
        hits.append("R185: proof_forward Cc must be exactly Tony Ciaramitaro, Chuck Silcox, Jean Stjernstrom, Gail Stott, Lisa Bria and Teri Bach at their personal emails")
    # missing / extra proofer, or Susan not in To
    if R185_FORWARD_TO[0] not in to:
        hits.append("R185: Susan Fisher (susantfisher11@aol.com) must be in To")
    got = set(to + cc)
    need = set(R185_PROOFER_EMAILS)
    missing = need - got
    extra = got - need
    if missing:
        hits.append("R185: proof_forward is missing proofer(s): " + ", ".join(sorted(missing)))
    if extra:
        hits.append("R185: proof_forward has extra recipient(s): " + ", ".join(sorted(extra)))
    note = str(fwd.get("opening_note") or fwd.get("note") or "")
    if note != R185_OPENING_NOTE:
        hits.append("R185: proof_forward opening note must be exactly the approved wording")
    if fwd.get("requires_explicit_steven_ok") is not True:
        hits.append("R185: proof_forward requires Steven's explicit OK before it is sent")
    if "show_recipients_and_note_before_send" in fwd and fwd.get("show_recipients_and_note_before_send") is not True:
        hits.append("R185: Clark must show Steven the recipients and the note before the forward goes out")
    for addr in to + cc + _email_list(fwd.get("bcc")):
        if _r185_forbidden_address(addr):
            hits.append(f"R185: proof_forward recipient {addr} is a committee or role address")
        if addr in (R185_ALLOWED_RECIPIENT, R185_FILTER_PRIMARY) and addr not in R185_PROOFER_EMAILS:
            hits.append(f"R185: proof_forward must not include {addr}")
    role_addrs = [_norm_email(x) for x in (fwd.get("forbidden_role_addresses") or [])]
    if "forbidden_role_addresses" in fwd or role_addrs:
        if _norm_email("calendarpalmhill@gmail.com") not in role_addrs:
            hits.append("R185: proof_forward forbidden_role_addresses must include calendarpalmhill@gmail.com")
    elif fwd is not None and "to" in fwd and "cc" in fwd and "opening_note" in fwd and "from" in fwd:
        # recorded config should name the role address; a bare proposed payload may omit the key
        pass
    return hits


def proof_send_target_problems(repo=None, cfg=None, send=None, forward=None):
    """R185 guard: MyNetWire proofs target palmhillblast only; the Gmail forward to proofers
    matches the recorded To/Cc, opening note, and explicit-OK requirement."""
    hits = []
    if cfg is None:
        cfg = load_proof_send_config(repo)
    if not isinstance(cfg, dict):
        hits.append("R185: config/proof_send.json is missing or invalid")
        cfg = {}
    send_cfg = send if send is not None else cfg.get("proof_send")
    fwd_cfg = forward if forward is not None else cfg.get("proof_forward")
    hits.extend(_proof_send_stage_problems(send_cfg))
    hits.extend(_proof_forward_stage_problems(fwd_cfg))
    # A proposed or recorded send stage must not list proofer addresses anywhere in that object
    if isinstance(send_cfg, dict):
        blob = _json.dumps(send_cfg).lower()
        for addr in R185_PROOFER_EMAILS:
            if addr in blob:
                hits.append(f"R185: proofer address {addr} must not appear in the MyNetWire proof_send stage")
    rule = _r185_rule_text(repo)
    if not rule:
        hits.append("R185: STYLE-RULES.md is missing the R185 written rule")
    else:
        for phrase in R185_REQUIRED_PHRASES:
            if phrase not in rule:
                hits.append(f"R185: STYLE-RULES.md R185 must include {phrase!r}")
    # unique while keeping order
    out, seen = [], set()
    for h in hits:
        if h not in seen:
            out.append(h)
            seen.add(h)
    return out


# R186 (Steven, Dec 5 2026, voice): Tony Ciaramitaro's HOPH Board candidate deadline leads Community Notices.
R186_FROM = "2026-12-06"
R186_GUARD = "hoph_notice_lead_problems"
R186_TITLE = "Thinking of Running for the HOPH Board?"
R186_DATE = "Deadline: Friday, December 11, 4:00 PM"
R186_PAGE = "2026-12-05-hoph-board-candidate-deadline-notice.html"
R186_BODY = "If you'd like to run for the Board, you must give the Association written notice of your intent to run by Friday, December 11 at 4:00 PM."
R186_CANDIDATES = "Candidates Night is Wednesday, January 6 at 6:30 PM in the North Clubhouse"
R186_ELECTION = "the election is Wednesday, January 20"
R186_COVER = "Hi Steve"


def hoph_notice_lead_problems(issue, html, page_html="", label=""):
    """R186: HOPH Board candidate deadline is the first Community Notice, with Tony's deadline line and resident-facing wording."""
    if not issue or issue < R186_FROM:
        return []
    from html import unescape as _ue
    import re as _re
    where = f" in {label}" if label else ""
    hits = []
    titles = [t for t, _d in r143_notices_from_html(html)]
    if not titles:
        hits.append(f"R186: no Community Notices found{where}")
        return hits
    if titles[0] != R186_TITLE:
        hits.append(f"R186: first Community Notice is {titles[0]!r}, expected {R186_TITLE!r}{where}")
    i = (html or "").find("Community Notices")
    j = (html or "").find("Community Stories", i) if i >= 0 else -1
    card = html[i:j] if i >= 0 and j > i else (html or "")
    ti = card.find(R186_TITLE)
    if ti < 0:
        hits.append(f"R186: title {R186_TITLE!r} missing from the Community Notices section{where}")
    else:
        nxt = card.find('font-weight:bold;color:#333333;text-align:left;padding-right:', ti + len(R186_TITLE))
        row = card[ti:nxt if nxt > 0 else len(card)]
        row_txt = _ue(_re.sub(r"<[^>]+>", " ", row))
        if R186_DATE not in row_txt:
            hits.append(f"R186: first notice date line must be {R186_DATE!r}{where}")
        if not _re.search(r'href="[^"]*2026-12-05-hoph-board-candidate-deadline-notice\.html"[^>]*>More \u2192', row):
            hits.append(f"R186: first notice must have More \u2192 to {R186_PAGE}{where}")
    page = _ue(_re.sub(r"<[^>]+>", " ", (page_html or "")))
    if page_html:
        if R186_DATE not in page and "Friday, December 11, 4:00 PM" not in page:
            hits.append(f"R186: full page missing the deadline {R186_DATE!r}{where}")
        if R186_BODY not in page:
            hits.append(f"R186: full page missing Tony's intent-to-run paragraph{where}")
        if R186_CANDIDATES not in page:
            hits.append(f"R186: full page missing {R186_CANDIDATES!r}{where}")
        if R186_ELECTION not in page:
            hits.append(f"R186: full page missing {R186_ELECTION!r}{where}")
        if R186_COVER in page or "Could you add this under Community Notices" in page:
            hits.append(f"R186: full page must not include Tony's cover note to Steve{where}")
    return hits


# R187 (Steven, Dec 5 2026, voice): Mahjong cancelled for December, Pat Bufford's wording.
R187_FROM = "2026-12-06"
R187_GUARD = "mahjong_notice_problems"
R187_TITLE = "Mahjong cancelled for December"
R187_DATE = "Returns: the first Wednesday of January"
R187_PAGE = "2026-12-05-mahjong-cancelled-for-december-notice.html"
R187_BODY = "There will be no Mahjong for the month of December. See you the first Wednesday of January."
R187_SIG = "Pat Bufford"


def mahjong_notice_problems(issue, html, page_html="", label=""):
    """R187: Mahjong cancellation is a Community Notice after the HOPH deadline and Holiday Cruisers, wording as sent."""
    if not issue or issue < R187_FROM:
        return []
    from html import unescape as _ue
    import re as _re
    where = f" in {label}" if label else ""
    hits = []
    titles = [t for t, _d in r143_notices_from_html(html)]
    if R187_TITLE not in titles:
        hits.append(f"R187: Community Notices missing {R187_TITLE!r}{where}")
    elif titles[0] == R187_TITLE:
        hits.append(f"R187: Mahjong cancellation must not lead Community Notices{where}")
    # R190 (Dec 11 2026): the third-place slot was the Dec 6 layout; later issues keep the wording checks only.
    if issue <= "2026-12-06" and len(titles) >= 3 and titles[2] != R187_TITLE:
        hits.append(f"R187: third Community Notice is {titles[2]!r}, expected {R187_TITLE!r}{where}")
    i = (html or "").find("Community Notices")
    j = (html or "").find("Community Stories", i) if i >= 0 else -1
    card = html[i:j] if i >= 0 and j > i else (html or "")
    ti = card.find(R187_TITLE)
    if ti >= 0:
        nxt = card.find('font-weight:bold;color:#333333;text-align:left;padding-right:', ti + len(R187_TITLE))
        row = card[ti:nxt if nxt > 0 else len(card)]
        row_txt = _ue(_re.sub(r"<[^>]+>", " ", row))
        if R187_DATE not in row_txt:
            hits.append(f"R187: Mahjong date line must be {R187_DATE!r}{where}")
        if not _re.search(r'href="[^"]*2026-12-05-mahjong-cancelled-for-december-notice\.html"[^>]*>More \u2192', row):
            hits.append(f"R187: Mahjong notice must have More \u2192 to {R187_PAGE}{where}")
    page = _ue(_re.sub(r"<[^>]+>", " ", (page_html or "")))
    if page_html:
        if R187_BODY not in page:
            hits.append(f"R187: full page missing {R187_BODY!r}{where}")
        if R187_SIG not in page:
            hits.append(f"R187: full page missing {R187_SIG!r}{where}")
    return hits


# R188 (Steven, Dec 5 2026, voice): Holiday Cruisers luggage drop-off and shuttle volunteers, Tony's wording.
R188_FROM = "2026-12-06"
R188_GUARD = "cruisers_notice_problems"
R188_TITLE = "Holiday Cruisers luggage drop off and shuttle volunteers"
R188_DATE = "Monday morning: 9:30 AM \u00b7 Return: December 16th"
R188_PAGE = "2026-12-05-holiday-cruisers-luggage-drop-off-notice.html"
R188_TEASER = "Hoping that you can help out the community on Monday morning when we have two busses loading up everyone who will be departing on the Jewell of the Seas from Tampa."
R188_PHONE = "407-617-6790"
R188_SHIP = "Jewell of the Seas"


def cruisers_notice_problems(issue, html, page_html="", label=""):
    """R188: Holiday Cruisers is the second Community Notice; title has no date; phone is tel: on the copy page only."""
    if not issue or issue < R188_FROM:
        return []
    from html import unescape as _ue
    import re as _re
    where = f" in {label}" if label else ""
    hits = []
    titles = [t for t, _d in r143_notices_from_html(html)]
    if R188_TITLE not in titles:
        hits.append(f"R188: Community Notices missing {R188_TITLE!r}{where}")
    if any("Monday morning" in t for t in titles if "Holiday Cruisers" in t or "luggage drop" in t):
        hits.append(f"R188: Holiday Cruisers title must not include 'Monday morning'{where}")
    # R190 (Dec 11 2026): the second-place slot was the Dec 6 layout; later issues keep the wording checks only.
    if issue <= "2026-12-06" and len(titles) >= 2 and titles[1] != R188_TITLE:
        hits.append(f"R188: second Community Notice is {titles[1]!r}, expected {R188_TITLE!r}{where}")
    i = (html or "").find("Community Notices")
    j = (html or "").find("Community Stories", i) if i >= 0 else -1
    card = html[i:j] if i >= 0 and j > i else (html or "")
    ti = card.find(R188_TITLE)
    if ti >= 0:
        nxt = card.find('font-weight:bold;color:#333333;text-align:left;padding-right:', ti + len(R188_TITLE))
        row = card[ti:nxt if nxt > 0 else len(card)]
        row_txt = _ue(_re.sub(r"<[^>]+>", " ", row))
        if R188_DATE not in row_txt:
            hits.append(f"R188: Holiday Cruisers date line must be {R188_DATE!r}{where}")
        if R188_PHONE in row_txt or "4076176790" in row_txt.replace("-", ""):
            hits.append(f"R188: issue summary must not include {R188_PHONE}{where}")
        if R188_TEASER.split(".")[0] not in row_txt and "Jewell of the Seas" not in row_txt and "two busses" not in row_txt:
            hits.append(f"R188: main-page teaser must use Tony's wording (Jewell of the Seas / busses){where}")
        if not _re.search(r'href="[^"]*2026-12-05-holiday-cruisers-luggage-drop-off-notice\.html"[^>]*>More \u2192', row):
            hits.append(f"R188: Holiday Cruisers notice must have More \u2192 to {R188_PAGE}{where}")
    page = page_html or ""
    page_txt = _ue(_re.sub(r"<[^>]+>", " ", page))
    if page_html:
        if R188_SHIP not in page_txt:
            hits.append(f"R188: full page missing {R188_SHIP!r}{where}")
        if "busses" not in page_txt:
            hits.append(f"R188: full page missing source spelling 'busses'{where}")
        if "December 16th" not in page_txt:
            hits.append(f"R188: full page missing 'December 16th'{where}")
        if "December 7" in page_txt or "Dec 7" in page_txt:
            hits.append(f"R188: full page must not invent 'December 7' / 'Dec 7' (not in Tony's email){where}")
        if "????" in page_txt:
            hits.append(f"R188: full page still has the lost-emoji '????' placeholder{where}")
        if R188_PHONE not in page_txt:
            hits.append(f"R188: full page missing {R188_PHONE}{where}")
        if not _re.search(r'href="tel:\+?1?407[-.]?617[-.]?6790"', page, _re.I):
            hits.append(f"R188: full page phone must be a tap-to-call tel: link{where}")
    return hits


# R189 (Steven, Dec 10 2026): proof timing. Susan Fisher's proof goes out Friday evening after the main build, every week; Saturday
# stays the content deadline; items added after the proof get a short update email to Susan (drafted for Steven's OK), not a full re-proof.
R189_FROM = "2026-12-13"
R189_GUARD = "proof_timing_rule_problems"
R189_REQUIRED_PHRASES = (
    "Susan Fisher's proof goes out Friday evening after the main build, every week",
    "Saturday remains the content deadline",
    "short update email to Susan (drafted for Steven's OK)",
    "rather than a full re-proof",
)
def _r189_rule_text(repo=None):
    for line in (_repo_root(repo) / "STYLE-RULES.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("| R189 |"):
            return line
    return ""
def proof_timing_rule_problems(repo=None):
    """R189: STYLE-RULES.md carries the Friday-evening proof / Saturday-deadline rule with every required phrase."""
    rule = _r189_rule_text(repo)
    if not rule:
        return ["R189: STYLE-RULES.md has no R189 proof-timing row"]
    return [f"R189: the rule row must say {ph!r}" for ph in R189_REQUIRED_PHRASES if ph not in rule]


# R191 (Steven, Dec 11 2026, chat: "yes" to the six candidate names in the main-page teaser): the 2027 Election Candidates
# teaser on the Dec 13 issue may run to 4 lines so all six names show. Named issue + title only; R18/R60 stay at 3 for
# every other notice and every other issue. check_notices.py reads r191_line_cap.
R191_LINE_EXEMPT = {("2026-12-13", "2027 Election Candidates"): dict(max_lines=4, approved='Steven Leonowicz, Dec 11, 2026, chat: "yes" (six candidate names in the teaser)'),
    # R199 (Steven, Dec 19 2026 8:32 PM ET, phone: "Try and squeeze all the candidates names on the main page")
    ("2026-12-20", "2027 Candidate Information Sheets"): dict(max_lines=4, approved='Steven Leonowicz, Dec 19, 2026 8:32 PM ET, phone: "Try and squeeze all the candidates names on the main page"')}

def r191_line_cap(issue, title, default=3):
    for (iss, ttl), v in R191_LINE_EXEMPT.items():
        if issue == iss and (title or "").strip().startswith(ttl):
            return int(v["max_lines"])
    return default

def r191_problems(repo):
    """R190/R191 guard: each exemption is one issue + one title, capped at 4 lines, records Steven's approval; both rows exist."""
    from pathlib import Path as _P
    hits = []
    for (iss, ttl), v in R191_LINE_EXEMPT.items():
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", iss) or not ttl: hits.append(f"R191: bad key {(iss, ttl)!r}")
        if int(v.get("max_lines", 99)) > 4: hits.append(f"R191: {ttl}: cap above 4 lines")
        if "Steven" not in (v.get("approved") or ""): hits.append(f"R191: {ttl}: no Steven approval recorded")
    rules = (_P(repo) / "STYLE-RULES.md").read_text(encoding="utf-8")
    if not re.search(r"^\| R191 \|", rules, re.M): hits.append("R191: STYLE-RULES.md has no R191 row")
    if not re.search(r"^\| R190 \|", rules, re.M): hits.append("R190: STYLE-RULES.md has no R190 row")
    return hits


import ast as _ast194
# R194 (Steven, Dec 18 2026, voice call: "Yeah, for sure."): one rule number is defined once.
# A later module-level assignment of R192_FROM replaces the earlier one when the file loads.
# A later "R192" key in an explain.py dict does the same. duplicate_rule_problems reads the
# source (AST for Python, the row text for STYLE-RULES.md) so both copies are visible.
# The same run_checks label on the preview and the SEND is one check: strip the words
# preview, SEND and NL from the message and the templates match. A for-loop over those
# copies is one call in the source. A different message is a different check. Labels that
# already state several assertions of one rule are listed, with their template counts, in
# R194_ONE_RULE_TEMPLATES; a new label is allowed one message template.
R194_GUARD = "duplicate_rule_problems"
R194_ONE_RULE_TEMPLATES = {
    # L02 is one masthead-date check: palms on the default theme, themed side images otherwise. Only one branch runs.
    "L02": 2, "L05b": 2, "L13": 2, "L13b": 2, "L16": 2,
    "R104": 5, "R118": 3, "R120": 2, "R126": 2, "R144": 2, "R174": 2,
    "R77": 3, "R79": 4, "R80": 2, "R81": 3, "R83": 4, "R84": 3,
    "R85": 2, "R85d": 2, "R86": 10, "R87": 3, "R89": 2, "R91": 2,
    "R93": 4, "R94": 2, "R97": 2, "R99": 4,
}
_R194_ROW_RE = re.compile(r"^\|\s*(R\d+[a-z]?)\s*\|")
_R194_LABEL_RE = re.compile(r"^(?:R\d+[a-z]?|L\d+[a-z]?)$")
_R194_CONST_RE = re.compile(r"^R\d+[a-z]?_[A-Z][A-Z0-9_]*$")
_R194_COPY_RE = re.compile(r"\b(?:preview|send|nl)\b", re.I)

def _r194_rel(repo, path):
    repo = _Path(repo).resolve()
    try:
        return _Path(path).resolve().relative_to(repo).as_posix()
    except ValueError:
        return _Path(path).as_posix()

def _r194_const_parts(node):
    if isinstance(node, _ast194.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, _ast194.JoinedStr):
        return [v.value for v in node.values if isinstance(v, _ast194.Constant) and isinstance(v.value, str)]
    if isinstance(node, _ast194.BinOp) and isinstance(node.op, _ast194.Add):
        return _r194_const_parts(node.left) + _r194_const_parts(node.right)
    if isinstance(node, _ast194.IfExp):
        return _r194_const_parts(node.body) + _r194_const_parts(node.orelse)
    return []

def _r194_template(node):
    text = " ".join(_r194_const_parts(node)) if node is not None else ""
    text = _R194_COPY_RE.sub(" ", text)
    text = re.sub(r"[^a-z0-9]+", " ", text.casefold())
    return " ".join(text.split())

def _r194_style_row_problems(repo):
    path = _Path(repo) / "STYLE-RULES.md"
    if not path.is_file():
        return []
    found = {}
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = _R194_ROW_RE.match(line)
        if m:
            found.setdefault(m.group(1), []).append(n)
    return [f"R194: STYLE-RULES.md duplicate row {rid} (lines {', '.join(map(str, lines))})"
            for rid, lines in sorted(found.items()) if len(lines) > 1]

def _r194_walk_dicts(node, hits, rel):
    if isinstance(node, _ast194.Dict):
        found = {}
        for key in node.keys:
            if isinstance(key, _ast194.Constant):
                ident = key.value if isinstance(key.value, str) else repr(key.value)
                found.setdefault(ident, []).append(key.lineno)
        for ident, lines in sorted(found.items(), key=lambda kv: (str(kv[0]), kv[1])):
            if len(lines) > 1:
                hits.append(f"R194: {rel} duplicate key {ident!r} (lines {', '.join(map(str, lines))})")
        for val in node.values:
            _r194_walk_dicts(val, hits, rel)
    elif isinstance(node, (_ast194.List, _ast194.Tuple, _ast194.Set)):
        for elt in node.elts:
            _r194_walk_dicts(elt, hits, rel)
    elif isinstance(node, _ast194.IfExp):
        _r194_walk_dicts(node.body, hits, rel)
        _r194_walk_dicts(node.orelse, hits, rel)

def _r194_explain_problems(repo):
    path = _Path(repo) / "builder" / "core" / "explain.py"
    if not path.is_file():
        return []
    rel = _r194_rel(repo, path)
    try:
        tree = _ast194.parse(path.read_text(encoding="utf-8"))
    except SyntaxError as exc:
        return [f"R194: {rel} could not be parsed (line {exc.lineno})"]
    hits = []
    for stmt in tree.body:
        value = stmt.value if isinstance(stmt, (_ast194.Assign, _ast194.AnnAssign)) else None
        if value is not None:
            _r194_walk_dicts(value, hits, rel)
    return hits

def _r194_label_groups(path):
    """label -> {message template -> [line numbers]} for string-literal L.ok / L2.ok calls."""
    tree = _ast194.parse(_Path(path).read_text(encoding="utf-8"))
    groups = {}
    for node in _ast194.walk(tree):
        if not isinstance(node, _ast194.Call):
            continue
        func = node.func
        if not (isinstance(func, _ast194.Attribute) and func.attr == "ok" and isinstance(func.value, _ast194.Name)):
            continue
        if not node.args or not isinstance(node.args[0], _ast194.Constant) or not isinstance(node.args[0].value, str):
            continue
        if not _R194_LABEL_RE.match(node.args[0].value):
            continue
        msg = node.args[2] if len(node.args) > 2 else None
        groups.setdefault(node.args[0].value, {}).setdefault(_r194_template(msg), []).append(node.lineno)
    return groups

def _r194_label_problems(repo):
    path = _Path(repo) / "builder" / "core" / "run_checks.py"
    if not path.is_file():
        return []
    rel = _r194_rel(repo, path)
    try:
        groups = _r194_label_groups(path)
    except SyntaxError as exc:
        return [f"R194: {rel} could not be parsed (line {exc.lineno})"]
    hits = []
    for lab, temps in sorted(groups.items()):
        allowed = R194_ONE_RULE_TEMPLATES.get(lab, 1)
        if len(temps) > allowed:
            lines = sorted(n for nums in temps.values() for n in nums)
            hits.append(f"R194: {rel} duplicate label {lab} is used for {len(temps)} different checks (lines {', '.join(map(str, lines))})")
    return hits

def _r194_target_names(target):
    if isinstance(target, _ast194.Name):
        yield target.id
    elif isinstance(target, (_ast194.Tuple, _ast194.List)):
        for elt in target.elts:
            yield from _r194_target_names(elt)
    elif isinstance(target, _ast194.Starred):
        yield from _r194_target_names(target.value)

class _R194ConstVisitor(_ast194.NodeVisitor):
    """Module-level rule constants. A function or class body is a different scope and is not counted."""
    def __init__(self):
        self.found = {}
    def visit_FunctionDef(self, node):
        return
    visit_AsyncFunctionDef = visit_FunctionDef
    def visit_ClassDef(self, node):
        return
    def visit_Lambda(self, node):
        return
    def _add(self, targets, lineno):
        names = []
        for target in targets:
            for name in _r194_target_names(target):
                if name not in names:
                    names.append(name)
        for name in names:
            if _R194_CONST_RE.match(name):
                self.found.setdefault(name, []).append(lineno)
    def visit_Assign(self, node):
        self._add(node.targets, node.lineno)
    def visit_AnnAssign(self, node):
        self._add([node.target], node.lineno)
    def visit_AugAssign(self, node):
        self._add([node.target], node.lineno)

def _r194_const_problems(repo):
    """Rule constants (R192_FROM, R192_GUARD) assigned more than once at module level in one file.

    An assignment directly in the module, including one inside a module-level if, replaces the name
    when the file loads. An assignment inside a function or class does not.
    """
    root = _Path(repo)
    hits = []
    files = []
    for base in (root / "builder", root / "scripts"):
        if base.is_dir():
            files.extend(p for p in base.rglob("*.py") if "__pycache__" not in p.parts)
    for path in sorted(files):
        rel = _r194_rel(repo, path)
        try:
            tree = _ast194.parse(path.read_text(encoding="utf-8"))
        except SyntaxError as exc:
            hits.append(f"R194: {rel} could not be parsed (line {exc.lineno})")
            continue
        visitor = _R194ConstVisitor()
        visitor.visit(tree)
        for name, lines in sorted(visitor.found.items()):
            if len(lines) > 1:
                hits.append(f"R194: {rel} duplicate constant {name} (lines {', '.join(map(str, lines))})")
    return hits

def duplicate_rule_problems(repo):
    """R194. Each hit names the file, the identifier, and the line numbers of every copy."""
    return (_r194_style_row_problems(repo) + _r194_explain_problems(repo)
            + _r194_label_problems(repo) + _r194_const_problems(repo))


# R196 (Steven, Dec 18 2026, voice: "the line that has calendar check ... should be the same line and the same font
# for the comments and suggestions, but justified to the other, the left side of the line"; standing rule from Dec 20 2026):
# "Comments, Suggestions: palmhillblast@gmail.com" (clickable mailto link) sits left-justified on the same 11px #888888
# row as the right-justified Calendar check line.
R196_FROM = "2026-12-20"
R196_EMAIL = "palmhillblast@gmail.com"
# Steven, Dec 18 2026, voice: "comments dash suggestions in, in the subject matter" - the link pre-fills the subject.
R196_SUBJECT = "Comments - Suggestions"
R196_MAILTO = "mailto:palmhillblast@gmail.com?subject=Comments%20-%20Suggestions"
R196_TABLE_OPEN = '<table class="ph-footer-meta" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:12px 0 0 0;">'
_R196_CAL_P = re.compile(r'<p class="ph-cal-check"[^>]*>[^<]*</p>')
_R196_TABLE = re.compile(r'<table class="ph-footer-meta"[^>]*>.*?</table>', re.S)


def footer_feedback_row(calcheck_p):
    """R196: wrap one Calendar check <p> in the same-line footer row (feedback left, Calendar check right)."""
    inner = re.sub(r'(<p class="ph-cal-check" style="[^"]*?)margin:12px 0 0 0;', r"\g<1>margin:0;", calcheck_p, count=1)
    return (
        R196_TABLE_OPEN
        + '<tr><td align="left" style="font-size:11px;color:#888888;text-align:left;">Comments, Suggestions: '
        + f'<a href="{R196_MAILTO}" style="color:#888888;text-decoration:underline;">{R196_EMAIL}</a></td>'
        + '<td align="right" style="text-align:right;white-space:nowrap;">' + inner + "</td></tr></table>"
    )


def apply_footer_feedback(html, issue):
    """R196: from Dec 20 2026, put the feedback line on the Calendar check row. Earlier issues are returned unchanged.
    Idempotent: an existing row is rebuilt from its Calendar check <p>."""
    if not issue or str(issue) < R196_FROM:
        return html
    tables = _R196_TABLE.findall(html)
    if tables:
        if len(tables) != 1:
            return html
        p = _R196_CAL_P.search(tables[0])
        if not p:
            return html
        return html.replace(tables[0], footer_feedback_row(p.group(0)), 1)
    ps = _R196_CAL_P.findall(html)
    if len(ps) != 1:
        return html
    return html.replace(ps[0], footer_feedback_row(ps[0]), 1)


def footer_feedback_problems(issue, html, label=""):
    """R196 guard for issues on/after Dec 20 2026: exactly one ph-footer-meta row holding the left feedback link and the
    right-justified Calendar check <p>; the <p class="ph-cal-check"> stays intact so the R24/R25 regexes still match."""
    if not issue or str(issue) < R196_FROM:
        return []
    where = f" ({label})" if label else ""
    hits = []
    tables = _R196_TABLE.findall(html or "")
    if len(tables) != 1:
        hits.append(f"R196: expected exactly one same-line footer row ({R196_TABLE_OPEN}...), found {len(tables)}{where}")
        return hits
    t = tables[0]
    if not t.startswith(R196_TABLE_OPEN):
        hits.append(f"R196: footer row table must be {R196_TABLE_OPEN}{where}")
    left = re.search(
        r'<td align="left" style="font-size:11px;color:#888888;text-align:left;">Comments, Suggestions: '
        r'<a href="' + re.escape(R196_MAILTO) + r'"[^>]*>palmhillblast@gmail\.com</a></td>', t)
    if not left:
        hits.append(f"R196: left cell must read 'Comments, Suggestions: {R196_EMAIL}' with a {R196_MAILTO} link (subject '{R196_SUBJECT}'), 11px #888888{where}")
    ps = _R196_CAL_P.findall(t)
    if len(ps) != 1 or "text-align:right" not in ps[0] or not re.search(r">Calendar check - [^<]+</p>$", ps[0]):
        hits.append('R196: right cell must hold the right-justified <p class="ph-cal-check">Calendar check - ...</p>' + where)
    elif left and t.find(ps[0]) < left.end():
        hits.append(f"R196: the Calendar check must be in the right cell, after the feedback line{where}")
    if html.count("Comments, Suggestions:") != 1:
        hits.append(f"R196: 'Comments, Suggestions:' must appear exactly once{where}")
    if len(_R196_CAL_P.findall(html)) != 1:
        hits.append('R196: the page must keep exactly one <p class="ph-cal-check">' + where)
    return hits


def footer_feedback_repo_problems(repo):
    """R196 repo guard: the STYLE-RULES.md row exists, and the Dec 20 preview page carries the same-line footer row."""
    from pathlib import Path as _P
    repo = _P(repo)
    hits = []
    rules = (repo / "STYLE-RULES.md").read_text(encoding="utf-8")
    if not re.search(r"^\| R196 \|", rules, re.M):
        hits.append("R196: STYLE-RULES.md has no R196 row")
    prev = repo / "pages/previews/2026-12-20/PHNEWS-2026-12-20-preview.html"
    if prev.exists():
        hits += footer_feedback_problems("2026-12-20", prev.read_text(encoding="utf-8"), prev.name)
    return hits


# R197 (Steven, Dec 18 2026, voice): review copies are always merged first; never send to all users without his explicit order.
def review_merge_rule_problems(repo):
    """R197 guard: STYLE-RULES.md records the merge-for-review and never-send-to-all rule."""
    from pathlib import Path as _P
    rules = (_P(repo) / "STYLE-RULES.md").read_text(encoding="utf-8")
    row = re.search(r"^\| R197 \|.*$", rules, re.M)
    if not row:
        return ["R197: STYLE-RULES.md has no R197 row"]
    hits = []
    for needle in ("merge", "index.html", "200 OK", "Steve L", "explicit"):
        if needle not in row.group(0):
            hits.append(f"R197: the R197 row must mention '{needle}'")
    return hits


# R198 (Steven, Dec 19 2026, phone: "Yes and yes" to the new Stay Safe Online section; "Takes Chuck's name off the safety intro"):
# Stay Safe Online is a recurring section (Communications Committee tips supplied by Tony Ciaramitaro, every other Sunday from Dec 20).
# Standard dark-green #2D5016 section banner titled "Stay Safe Online", placed right after Community Stories and just above the
# Residents Reference Guide. Hidden entirely when the issue has no tip (content file STAY_SAFE absent/None), like Did You Know (R104).
# Launch week (Dec 20) only: one italic intro line, without Chuck's name. Tip text is Tony's wording, word for word; the link line
# carries the clickable palmhillcountryclub.net/stay-safe-online link. The Residents Reference Guide "Helpful Webpages" box carries a
# permanent Stay Safe Online link from Dec 20.
R198_FROM = "2026-12-20"
R198_GUARD = "stay_safe_problems"
R198_TITLE = "Stay Safe Online"
R198_URL = "https://www.palmhillcountryclub.net/stay-safe-online/"
R198_INTRO_DEC20 = "New biweekly series from the Communications Committee: short, practical tips to help residents protect the accounts where their money lives."
R198_REF_ANCHOR = '<div>• <a href="https://palmhillnews.vercel.app/pages/information/about-palm-hill-country-club.html" style="color:#3A6B1A;">About Palm Hill Country Club</a></div>'
R198_REF_LINK = f'<div>• <a href="{R198_URL}" style="color:#3A6B1A;">Stay Safe Online</a></div>'


R198_BASE = "https://palmhillnews.vercel.app/pages/"
R198_ARCHIVE_URL = "https://palmhillnews.vercel.app/pages/archive/stay-safe-online.html"
R198_ARCHIVE_LABEL = "Stay Safe Online Archives →"
# Same Listen control as the Community Notices rows: v4 speaker icon, 24px, "Listen", ?listen=1 on the tip's own page (R174).
R198_LISTEN_LINK = ('<a href="{href}" style="color:#3A6B1A;white-space:nowrap;font-size:14px;display:inline-block;margin-right:14px;">'
                    '<img src="https://palmhillnews.vercel.app/assets/images/phnews/v4/speaker-read-aloud-green-gold-48-v1.png" '
                    'width="24" height="24" alt="" style="display:inline-block;width:24px;height:24px;vertical-align:middle;border:0;'
                    'outline:none;text-decoration:none;margin:-3px 4px -3px 0;">Listen</a>')


def stay_safe_page(cfg):
    """Detail/read-aloud page of a tip (cfg['page']); the Listen icon opens it with ?listen=1."""
    return cfg.get("page")


def stay_safe_section(cfg):
    """R198 section. R198b (Steven, Dec 19 2026: "We'll need an archive page for this new safety section" / "And a listen icon"):
    the tip heading line carries the standard Listen icon (opens the tip page with ?listen=1) and the section ends with
    "Stay Safe Online Archives →" linking pages/archive/stay-safe-online.html, like Story Archives → in Community Stories."""
    from html import escape as _e
    intro = (f'<div class="ph-stay-safe-intro" style="font-size:15px;font-style:italic;color:#333333;padding:2px 8px 4px 8px;">{_e(cfg["intro"])}</div>'
             if cfg.get("intro") else "")
    link = (f'{_e(cfg["link_before"])}<a href="{_e(cfg["url"])}" style="color:#3A6B1A;">{_e(cfg["link_text"])}</a>{_e(cfg["link_after"])}')
    page = stay_safe_page(cfg)
    if page:
        head = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;"><tr>'
                f'<td valign="top" align="left" style="font-size:15px;line-height:18px;font-weight:bold;color:#333333;text-align:left;padding-right:8px;">{_e(cfg["heading"])}</td>'
                '<td valign="top" align="right" style="font-size:13px;line-height:18px;text-align:right;white-space:nowrap;width:1%;">'
                + R198_LISTEN_LINK.format(href=f"{R198_BASE}{page}?listen=1") + '</td></tr></table>')
    else:
        head = f'<div style="font-size:15px;line-height:18px;font-weight:bold;color:#333333;">{_e(cfg["heading"])}</div>'
    archive = ('<div class="ph-stay-safe-archive" style="margin-top:4px;padding:0 8px;font-size:14px;line-height:1.6;">'
               f'<a href="{R198_ARCHIVE_URL}" style="color:#3A6B1A;white-space:nowrap;">{R198_ARCHIVE_LABEL}</a></div>')
    return ('<div class="canonical-section"><div class="section-title" data-heading-variant="standard" align="center" '
            'style="background:#2D5016;color:#FFFFFF;padding:8px 12px;margin:0 0 6px 0;border-radius:3px;font-size:19px;font-weight:bold">'
            '<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">Stay Safe Online</span></div>'
            + intro +
            '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 12px 0;">'
            '<tr style="background:#FFFFFF;page-break-inside:avoid;break-inside:avoid;"><td style="padding:6px 8px;border-bottom:1px solid #ddd;">'
            + head +
            f'<div style="font-size:15px;color:#333333;margin-top:3px;">{_e(cfg["body"])}</div>'
            f'<div style="font-size:15px;color:#333333;margin-top:3px;">{link}</div>'
            '</td></tr></table>' + archive + '</div>')


def stay_safe_tip_page(cfg, issue, template):
    """R198b: the tip's own detail/read-aloud page, in the Did You Know detail-page shell (template =
    pages/2026-12-06-did-you-know-holiday-decorations.html text): title + Listen button, date line, Tony's wording word for
    word, the club link line, and a Stay Safe Online Archives link. Keeps the template's v2 page-listen script."""
    import re as _re
    from html import escape as _e
    from datetime import date as _d
    heading = cfg["heading"]; page = cfg["page"]
    t = template
    head_end = t.index("<main>"); tail = t[t.index("</main>"):]
    head = t[:head_end]
    head = _re.sub(r"<title>.*?</title>", f"<title>{_e(heading)} — Palm Hill Country Club</title>", head, flags=_re.S)
    head = _re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + R198_BASE + page + m.group(2), head)
    bi = t.index('<a class="ph-listen"'); btn = t[bi:t.index("</a>", bi) + 4]
    d = _d.fromisoformat(cfg.get("date") or issue)
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    date_line = f"{days[d.weekday()]}, {months[d.month - 1]} {d.day}, {d.year}"
    link = (f'{_e(cfg["link_before"])}<a href="{_e(cfg["url"])}" style="color:#3A6B1A">{_e(cfg["link_text"])}</a>{_e(cfg["link_after"])}')
    main = (f'<main><div class="hd"><h1 class="ph-section" style="margin:0">{_e(heading)}</h1>{btn}</div>\n'
            f'<p class="ph-meta" style="font-size:15px;color:#666">{date_line}</p>\n'
            f'<div class="content-card"><p>{_e(cfg["body"])}</p>\n<p>{link}</p></div>\n'
            f'<p class="source" style="font-size:14px;color:#666"><a href="{R198_ARCHIVE_URL}" style="color:#3A6B1A">{R198_ARCHIVE_LABEL}</a></p>\n')
    return head + main + tail


def stay_safe_archive_row(cfg, issue):
    """R198b: archive-items.json row for a tip in the stay-safe-online section."""
    body = cfg["body"].strip()
    first = body.split(". ")[0].rstrip(".") + "."
    return {"date": cfg.get("date") or issue, "title": cfg["heading"], "summary": first, "page": cfg["page"],
            "listen": cfg["page"], "issues": [issue]}


def add_stay_safe_reference_link(html):
    """R198: permanent Stay Safe Online link in Helpful Webpages (idempotent)."""
    if R198_REF_LINK in html:
        return html
    if html.count(R198_REF_ANCHOR) != 1:
        raise SystemExit("R198: Helpful Webpages 'About Palm Hill Country Club' bullet not found once")
    return html.replace(R198_REF_ANCHOR, R198_REF_ANCHOR + "\n          " + R198_REF_LINK, 1)


def stay_safe_problems(issue, html, cfg, label=""):
    """R198 guard: section present iff the issue has a tip; standard banner; placed after Community Stories and directly above
    the Residents Reference Guide (or after Letters, which sit directly above the guide); intro only on Dec 20 and never naming
    Chuck; tip wording as supplied; permanent reference link present."""
    if not issue or issue < R198_FROM:
        return []
    where = f" in {label}" if label else ""
    hits = []
    h = html or ""
    present = f">{R198_TITLE}</span>" in h
    if bool(cfg) != present:
        hits.append(f"R198: Stay Safe Online section {'missing' if cfg else 'shown with no tip'}{where}")
    if R198_REF_LINK not in h:
        hits.append(f"R198: permanent Stay Safe Online link missing from Helpful Webpages{where}")
    if not present:
        return hits
    heads = []
    known = set(R180_HEADS) | {R198_TITLE}
    for m in re.finditer(r">([^<]+)</span>", h):
        t = m.group(1).replace("&amp;", "&")
        if t in known and t not in heads:
            heads.append(t)
    i = heads.index(R198_TITLE)
    after = heads[i + 1] if i + 1 < len(heads) else None
    if after not in ("Residents Reference Guide", "Letters"):
        hits.append(f"R198: Stay Safe Online must sit just above the Residents Reference Guide (order: {heads}){where}")
    if "Community Stories" in heads and heads.index("Community Stories") > i:
        hits.append(f"R198: Stay Safe Online must come after Community Stories (order: {heads}){where}")
    a = h.find(f">{R198_TITLE}</span>")
    nxt = [x for x in (h.find('<div class="canonical-section">', a), h.find('<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 0 0;">', a)) if x > 0]
    sec = h[a:min(nxt) if nxt else len(h)]
    if "background:#2D5016" not in h[max(0, a - 400):a]:
        hits.append(f"R198: Stay Safe Online banner is not the standard dark-green #2D5016 banner{where}")
    has_intro = 'class="ph-stay-safe-intro"' in sec
    if issue == "2026-12-20" and cfg and cfg.get("intro") and not has_intro:
        hits.append(f"R198: Dec 20 launch intro line missing{where}")
    if issue != "2026-12-20" and has_intro:
        hits.append(f"R198: launch intro line is for Dec 20 only{where}")
    if re.search(r"Chuck", sec):
        hits.append(f"R198: Stay Safe Online section must not name Chuck{where}")
    if cfg:
        from html import escape as _e
        for k in ("heading", "body", "link_text"):
            if _e(cfg[k]) not in sec:
                hits.append(f"R198: tip {k} is not Tony's wording as supplied{where}")
        if f'href="{cfg["url"]}"' not in sec:
            hits.append(f"R198: tip link line is not clickable{where}")
        # R198b (Steven, Dec 19 2026): Listen icon on the tip heading line + Stay Safe Online Archives link.
        if cfg.get("page"):
            want = f'href="{R198_BASE}{cfg["page"]}?listen=1"'
            if want not in sec or "speaker-read-aloud-green-gold-48-v1.png" not in sec:
                hits.append(f"R198b: Listen icon missing on the Stay Safe Online tip (must open {cfg['page']}?listen=1){where}")
        if f'href="{R198_ARCHIVE_URL}"' not in sec or R198_ARCHIVE_LABEL not in sec:
            hits.append(f"R198b: Stay Safe Online Archives link missing from the Stay Safe Online section{where}")
    return hits


# R199 (Steven, Dec 19 2026 8:32 PM ET, phone: "Try and squeeze all the candidates names on the main page"):
# the Dec 20 "2027 Candidate Information Sheets" Community Notices entry on the main page lists all six 2027 Board
# candidates, spelled as in the Website Administrator notice (the notice page lists them). Names come from that page,
# never typed here; the teaser keeps its More -> link to the notice page.
R199_ISSUE = "2026-12-20"
R199_TITLE = "2027 Candidate Information Sheets"
R199_NOTICE_PAGE = "pages/2026-12-19-candidate-information-sheets-2027-notice.html"


def r199_candidate_names(repo):
    """The candidate names listed on the copied Website Administrator notice page (between 'Get to know them!' and the website line)."""
    from pathlib import Path as _P
    import html as _h
    s = (_P(repo) / R199_NOTICE_PAGE).read_text(encoding="utf-8")
    t = _h.unescape(re.sub(r"<[^>]+>", "\n", re.sub(r"<(script|style)\b.*?</\1>", "", s, flags=re.S)))
    lines = [x.strip() for x in t.split("\n") if x.strip()]
    i = lines.index("Get to know them!")
    names = []
    for x in lines[i + 1:]:
        if x.startswith("The Candidate Information Sheets"):
            break
        names.append(x)
    return names


def r199_problems(repo, issue_html, issue=R199_ISSUE):
    """R199 guard: on the Dec 20 main page (preview or SEND) the Candidate Information Sheets entry names every candidate."""
    from pathlib import Path as _P
    import html as _h
    if issue != R199_ISSUE:
        return []
    hits = []
    rules = (_P(repo) / "STYLE-RULES.md").read_text(encoding="utf-8")
    if not re.search(r"^\| R199 \| ", rules, re.M):
        hits.append("R199: STYLE-RULES.md has no R199 row")
    names = r199_candidate_names(repo)
    if len(names) != 6:
        hits.append(f"R199: notice page lists {len(names)} candidate names, expected 6: {names}")
    k = issue_html.find(">" + R199_TITLE + "</td>")
    if k < 0:
        return hits + [f"R199: '{R199_TITLE}' entry not found on the main page"]
    a = issue_html.find('margin-top:3px;">', k)
    b = issue_html.find("</div>", a)
    entry = issue_html[a:b]
    text = _h.unescape(re.sub(r"<[^>]+>", "", entry))
    pos = -1
    for n in names:
        j = text.find(n)
        if j < 0:
            hits.append(f"R199: candidate '{n}' missing from the main-page '{R199_TITLE}' entry")
        elif j < pos:
            hits.append(f"R199: candidate '{n}' out of notice order on the main page")
        else:
            pos = j
    if "2026-12-19-candidate-information-sheets-2027-notice.html" not in entry or "More →" not in text:
        hits.append("R199: main-page entry lost its More → link to the notice page")
    return hits


# ---------------------------------------------------------------------------
# R204/R205/R206 (Steven, Dec 24 2026 12:22 PM ET, voice: "I like it. Make it so."): special series sections.
# Generalized from the R198 Stay Safe Online machinery (standard dark-green banner, italic intro line, Listen icon on the
# title row, "<Series> Archives ->" link, archive section + hub tile). Stay Safe Online itself is NOT migrated (R198 as-is).
# Content file declares SERIES = [dict(key, heading, intro, part, of_parts, title, teaser, source, page, date_line, ...)].
# ---------------------------------------------------------------------------
SERIES_FROM = "2026-12-27"
SERIES_BASE = "https://palmhillnews.vercel.app/pages/"
SERIES_ARCH_BASE = "https://palmhillnews.vercel.app/pages/archive/"
SERIES_BANNER = ('<div class="section-title" data-heading-variant="standard" align="center" '
                 'style="background:#2D5016;color:#FFFFFF;padding:8px 12px;margin:0 0 6px 0;border-radius:3px;font-size:19px;font-weight:bold">'
                 '<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">{h}</span></div>')
SERIES_REQUIRED = ("key", "heading", "part", "of_parts", "title", "teaser", "source", "page")


def series_archive_url(key):
    return f"{SERIES_ARCH_BASE}{key}.html"


def series_archive_label(heading):
    return f"{heading} Archives \u2192"


def series_decl_problems(series):
    """R205: the SERIES declaration is complete and consistent."""
    hits, keys = [], set()
    for i, sd in enumerate(series or []):
        miss = [k for k in SERIES_REQUIRED if sd.get(k) in (None, "")]
        if miss:
            hits.append(f"R205: SERIES[{i}] is missing {miss}")
            continue
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", sd["key"]):
            hits.append(f"R205: SERIES key {sd['key']!r} must be a lowercase slug")
        if sd["key"] in keys:
            hits.append(f"R205: SERIES key {sd['key']!r} declared twice")
        keys.add(sd["key"])
        if not (isinstance(sd["part"], int) and isinstance(sd["of_parts"], int) and 1 <= sd["part"] <= sd["of_parts"]):
            hits.append(f"R205: SERIES {sd['key']!r} part {sd.get('part')!r} of {sd.get('of_parts')!r} is not valid")
    return hits


def _series_title_row(title, listen_href):
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;"><tr>'
            f'<td valign="top" align="left" style="font-size:15px;line-height:18px;font-weight:bold;color:#333333;text-align:left;padding-right:8px;">{title}</td>'
            '<td valign="top" align="right" style="font-size:13px;line-height:18px;text-align:right;white-space:nowrap;width:1%;">'
            + R198_LISTEN_LINK.format(href=listen_href) + '</td></tr></table>')


def series_section(sd):
    """R204 skeleton: standard dark-green banner heading, short intro line, the content (title row with Listen icon, date line,
    teaser + More -> to its own detail page, Source line), then the "<Series> Archives ->" link to the series archive page."""
    from html import escape as _e
    key, heading = sd["key"], sd["heading"]
    page = SERIES_BASE + sd["page"]
    intro = (f'<div class="ph-series-intro" style="font-size:15px;font-style:italic;color:#333333;padding:2px 8px 4px 8px;">{_e(sd["intro"])}</div>'
             if sd.get("intro") else "")
    date = (f'<div class="ph-notice-date" style="font-size:14px;color:#666666;text-align:left;padding-top:2px;">{_e(sd["date_line"])}</div>'
            if sd.get("date_line") else "")
    more = f' <a href="{page}" style="color:#3A6B1A;white-space:nowrap;">More \u2192</a>'
    archive = ('<div class="ph-series-archive" style="margin-top:4px;padding:0 8px;font-size:14px;line-height:1.6;">'
               f'<a href="{series_archive_url(key)}" style="color:#3A6B1A;white-space:nowrap;">{_e(series_archive_label(heading))}</a></div>')
    _banner = SERIES_BANNER.format(h=_e(heading))
    _icon = series_icon_html(key)
    if _icon:
        _banner = _banner.replace('<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">{h}</span>'.format(h=_e(heading)),
                                  _icon + '<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">' + _e(heading) + '</span>', 1)
    return (f'<div class="canonical-section ph-series-section" data-series="{_e(key)}">' + _banner
            + intro
            + '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 12px 0;">'
            '<tr style="background:#FFFFFF;page-break-inside:avoid;break-inside:avoid;"><td style="padding:6px 8px;border-bottom:1px solid #ddd;">'
            + _series_title_row(_e(sd["title"]), f"{page}?listen=1") + date
            + f'<div style="font-size:15px;color:#333333;margin-top:3px;">{_e(sd["teaser"])}{more}</div>'
            + f'<div style="font-size:13px;color:#666666;margin-top:5px;">Source: <a href="{page}" style="color:#3A6B1A;">{_e(sd["source"])}</a></div>'
            '</td></tr></table>' + archive + '</div>')


def series_fold_text(of_parts):
    """R206 fold-in wording (pending Steven's approval of the wording): factual, N from the series flag."""
    return f"All {of_parts} parts are in the archive"


def series_fold_row(sec):
    """R206: ONE Community Notices row for a completed series: series title, the fold-in line, link to the series archive page."""
    from html import escape as _e
    url = series_archive_url(sec["key"])
    heading = sec["heading"]
    return ('<tr class="ph-series-foldin" data-series="' + _e(sec["key"]) + '" style="background:#FFFFFF;page-break-inside:avoid;break-inside:avoid;">'
            '<td style="padding:6px 8px;border-bottom:1px solid #ddd;">'
            f'<div style="font-size:15px;line-height:18px;font-weight:bold;color:#333333;text-align:left;"><a href="{url}" style="color:#333333;text-decoration:none;">{_e(heading)}</a></div>'
            f'<div style="font-size:15px;color:#333333;margin-top:3px;">{_e(series_fold_text(sec["of_parts"]))} <a href="{url}" style="color:#3A6B1A;white-space:nowrap;">{_e(series_archive_label(heading))}</a></div>'
            '</td></tr>')


def _series_sections(items):
    return {k: v for k, v in (items.get("sections") or {}).items() if isinstance(v, dict) and v.get("series")}


def series_registry(repo):
    """R205/R206: series sections recorded in archive/archive-items.json (key -> section dict)."""
    d = _json.loads((_Path(repo) / "archive" / "archive-items.json").read_text(encoding="utf-8"))
    return _series_sections(d)


def series_next_issue(issue):
    from datetime import timedelta as _td
    return (_date.fromisoformat(issue) + _td(days=7)).isoformat()


def series_register(repo, sd, issue):
    """R205: register this part in archive/archive-items.json under the series key; create the series section (archive page +
    hub tile come from scripts/build_archive.js) when it is first seen. Idempotent. Returns the list of changes made."""
    import sys as _sys
    _sys.path.insert(0, str(_Path(repo) / "scripts"))
    import archive_items as _aj
    changes = []
    t, d = _aj.load(repo)
    key = sd["key"]
    if key not in d["sections"]:
        heading = sd["heading"]
        sec = {"series": True, "heading": heading, "of_parts": sd["of_parts"], "started": issue,
               "title": f"{heading} Archives", "hub_label": f"{heading} Archives",
               "prev": series_archive_label(heading), "past": series_archive_label(heading),
               "lead": f"{heading}: every part from past newsletters, newest first.", "items": []}
        anchor = '    "videos": {'
        if t.count(anchor) != 1:
            raise SystemExit("R205: cannot place the new series section in archive-items.json (videos anchor not found once)")
        body = _json.dumps(sec, ensure_ascii=False, indent=2)
        body = "\n".join(("    " + ln) if ln else ln for ln in body.split("\n"))
        block = f'    "{key}": ' + body.lstrip() + ",\n"
        want = _json.loads(t)
        want["sections"][key] = sec
        t = _aj._check(t.replace(anchor, block + anchor, 1), want)
        _aj.save_text(repo, t, want)
        changes.append(f"created series archive section {key}")
        t, d = _aj.load(repo)
    elif not d["sections"][key].get("series"):
        raise SystemExit(f"R205: archive section {key!r} exists but is not a series section")
    row = {"date": sd.get("date") or issue, "part": sd["part"], "title": sd["title"], "summary": sd["teaser"],
           "page": sd["page"], "listen": sd["page"], "source": sd["source"], "issues": [issue]}
    if sd.get("id"):
        row = {"date": row["date"], "id": sd["id"], **{k: v for k, v in row.items() if k != "date"}}
    have = [it for it in d["sections"][key]["items"] if it.get("page") == sd["page"]]
    if not have:
        items = sorted(d["sections"][key]["items"] + [row], key=lambda it: it.get("part", 0))
        _series_set_items(repo, key, items)
        changes.append(f"registered part {sd['part']} of {key}")
    # R206: the last part marks the series complete; the fold-in row shows on the next weekly issue only.
    last = sd["part"] == sd["of_parts"] or bool(sd.get("complete"))
    t, d = _aj.load(repo)
    sec = d["sections"][key]
    if last and not sec.get("complete_issue"):
        for field, value in (("complete_issue", issue), ("fold_in_issue", series_next_issue(issue))):
            t, d = _aj.load(repo)
            want = _json.loads(t)
            want["sections"][key][field] = value
            needle = f'"{key}": {{'
            i = t.index(needle) + len(needle)
            t = _aj._check(t[:i] + f'\n      "{field}": ' + _json.dumps(value) + "," + t[i:], want)
            _aj.save_text(repo, t, want)
        changes.append(f"series {key} complete on {issue}; fold-in on {series_next_issue(issue)}")
    return changes


def _series_set_items(repo, key, items):
    """R205: replace a series section's items (handles an empty `"items": []` list, which archive_items.set_items cannot)."""
    import sys as _sys
    _sys.path.insert(0, str(_Path(repo) / "scripts"))
    import archive_items as _aj
    t, d = _aj.load(repo)
    want = _json.loads(t)
    want["sections"][key]["items"] = list(items)
    k = t.index(f'"{key}": {{')
    i = t.index('"items":', k)
    j = t.index('[', i)
    depth, e = 0, j
    while True:
        c = t[e]
        if c == '[':
            depth += 1
        elif c == ']':
            depth -= 1
            if depth == 0:
                break
        e += 1
    body = "[" + "".join("\n      " + _json.dumps(v, ensure_ascii=False) + ("," if n < len(items) - 1 else "") for n, v in enumerate(items)) + ("\n      ]" if items else "]")
    out = _aj._check(t[:j] + body + t[e + 1:], want)
    return _aj.save_text(repo, out, want)


def series_foldins(repo, issue, series_now=()):
    """R206: completed series whose fold-in issue is this issue (and that are not rendered as a section this issue)."""
    now = {sd["key"] for sd in (series_now or [])}
    out = []
    for k, sec in series_registry(repo).items():
        if sec.get("fold_in_issue") == issue and k not in now:
            out.append(dict(sec, key=k))
    return out


def _series_span(h, heading_html):
    a = h.find(f">{heading_html}</span>")
    if a < 0:
        return None
    start = max(h.rfind('<div class="canonical-section', 0, a), 0)
    ends = [x for x in (h.find('<div class="canonical-section', a), h.find('<div class="section04">', a)) if x > 0]
    return h[start:min(ends) if ends else len(h)]


def series_problems(issue, html, series, repo=None, label=""):
    """R204/R205/R206 guard for one rendered issue (preview or SEND)."""
    where = f" in {label}" if label else ""
    from html import escape as _e
    h = html or ""
    hits = list(series_decl_problems(series))
    heads = [m.group(1) for m in re.finditer(r'<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">([^<]+)</span>', h)]
    reg = series_registry(repo) if repo else {}
    for sd in series or []:
        if series_decl_problems([sd]):
            continue
        hh = _e(sd["heading"])
        n = heads.count(hh)
        if n != 1:
            hits.append(f"R204: series section {sd['heading']!r} appears {n} times (expected once, its own section){where}")
            continue
        sec = _series_span(h, hh) or ""
        if 'class="canonical-section ph-series-section"' not in sec:
            hits.append(f"R204: {sd['heading']!r} is not rendered as a series section{where}")
        if "background:#2D5016" not in sec.split("</div>", 1)[0] + "</div>":
            hits.append(f"R204: {sd['heading']!r} banner is not the standard dark-green #2D5016 banner{where}")
        if sd.get("intro") and f'class="ph-series-intro"' not in sec:
            hits.append(f"R204: {sd['heading']!r} intro line missing{where}")
        elif sd.get("intro") and _e(sd["intro"]) not in sec:
            hits.append(f"R204: {sd['heading']!r} intro line is not the source wording{where}")
        page = SERIES_BASE + sd["page"]
        for what, needle in (("title", _e(sd["title"])), ("teaser", _e(sd["teaser"])),
                             ("Listen icon (?listen=1)", f'href="{page}?listen=1"'), ("More link", f'<a href="{page}" style="color:#3A6B1A;white-space:nowrap;">More \u2192</a>'),
                             ("Source", f'Source: <a href="{page}"')):
            if needle not in sec:
                hits.append(f"R204: {sd['heading']!r} section is missing its {what}{where}")
        if sd.get("date_line") and _e(sd["date_line"]) not in sec:
            hits.append(f"R204: {sd['heading']!r} date line {sd['date_line']!r} missing{where}")
        arch = f'href="{series_archive_url(sd["key"])}"'
        lab = _e(series_archive_label(sd["heading"]))
        if arch not in sec or lab not in sec:
            hits.append(f"R204: {sd['heading']!r} section is missing its {series_archive_label(sd['heading'])!r} link{where}")
        else:
            order = [sec.find('ph-series-intro') if sd.get("intro") else 0, sec.find(_e(sd["title"])), sec.find(lab)]
            if order != sorted(order):
                hits.append(f"R204: {sd['heading']!r} skeleton order must be intro, content, archive link{where}")
        # placement: directly above Community Notices (or in its slot when Community Notices is hidden, R104)
        i = heads.index(hh)
        later = heads[i + 1:]
        if "Community Notices" in later and later[0] != "Community Notices":
            hits.append(f"R204: {sd['heading']!r} must sit directly above Community Notices (order: {heads}){where}")
        if "Community Notices" not in later and later and later[0] != "Weekly Manager Update":
            hits.append(f"R204: {sd['heading']!r} is not in the Community Notices slot (order: {heads}){where}")
        # not duplicated in Community Notices
        cn = _series_span(h, "Community Notices") or ""
        if sd["page"] in cn:
            hits.append(f"R204: {sd['heading']!r} is duplicated in Community Notices{where}")
        if repo:
            rs = reg.get(sd["key"])
            if not rs:
                hits.append(f"R205: series {sd['key']!r} is not registered in archive/archive-items.json{where}")
            else:
                if not any(it.get("page") == sd["page"] for it in rs.get("items", [])):
                    hits.append(f"R205: part {sd['part']} ({sd['page']}) is not registered in the {sd['key']} archive{where}")
                rp = _Path(repo)
                if not (rp / "pages" / "archive" / f"{sd['key']}.html").exists():
                    hits.append(f"R205: series archive page pages/archive/{sd['key']}.html missing{where}")
                hub = rp / "pages" / "archive" / "main.html"
                if not hub.exists() or f'href="{sd["key"]}.html"' not in hub.read_text(encoding="utf-8"):
                    hits.append(f"R205: archive hub has no tile for {sd['key']}{where}")
            if not (rp / "pages" / sd["page"]).exists():
                hits.append(f"R205: detail page pages/{sd['page']} missing{where}")
    # R206: a completed series never renders its own section again; its fold-in row shows on the fold-in issue only.
    now = {sd["key"] for sd in (series or [])}
    for k, rs in reg.items():
        hh = _e(rs.get("heading", ""))
        if rs.get("complete_issue") and issue > rs["complete_issue"] and k not in now and hh in heads:
            hits.append(f"R206: completed series {rs.get('heading')!r} still renders its own section{where}")
        fold = f'class="ph-series-foldin" data-series="{k}"'
        want = rs.get("fold_in_issue") == issue and k not in now
        if want and fold not in h:
            hits.append(f"R206: fold-in row for completed series {rs.get('heading')!r} missing from Community Notices{where}")
        if not want and fold in h:
            hits.append(f"R206: fold-in row for {rs.get('heading')!r} shown outside its one fold-in issue{where}")
        if want and fold in h:
            cn = _series_span(h, "Community Notices") or ""
            if fold not in cn:
                hits.append(f"R206: fold-in row for {rs.get('heading')!r} is not in Community Notices{where}")
            if _e(series_fold_text(rs.get("of_parts"))) not in cn:
                hits.append(f"R206: fold-in row text is not {series_fold_text(rs.get('of_parts'))!r}{where}")
    return hits


def series_order(order, series, foldins=()):
    """L03: series sections sit directly above Community Notices, in declaration order."""
    order = list(order)
    for sd in series or []:
        hh = sd["heading"].replace("&", "&amp;")
        if hh in order:
            continue
        i = order.index("Community Notices") if "Community Notices" in order else (order.index("Weekly Manager Update") if "Weekly Manager Update" in order else len(order))
        order.insert(i, hh)
    return order


# ---------------------------------------------------------------------------
# R207/R208 (Steven, Dec 24 2026 2:33-2:36 PM ET, voice: "I think it should have, show with a link to the archives. 'Cause ...
# the archives aren't available unless we have a link on the main page to them."; relayed confirmation: "Correct. Locking that in.").
# R207: the Community Notices heading is always visible; with no rows the body is "No notices this week." + the Notice Archives link,
# styled exactly like the R104b Chair Reports placeholder.
# R208: special series sections get no permanent placeholder; they show only while a part runs, then fold into Community Notices (R206).
# ---------------------------------------------------------------------------
R207_FROM = "2026-12-27"
NOTICES_NONE = "No notices this week."
NOTICES_ARCHIVE_LABEL = "Community Notice Archives →"  # R211 (Dec 26 2026 review batch): was the R41 "Notice Archives →"
NOTICES_ARCHIVE_URL = "https://palmhillnews.vercel.app/pages/archive/community-notices.html"
R207_TABLE = '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 12px 0;">'


def notices_empty_section_body(arch_base, green, row_bg="#FFFFFF"):
    """R207: Community Notices body when the issue has no notice rows (same markup as the R104b chair placeholder)."""
    return (R207_TABLE
            + f'<tr style="background:{row_bg};page-break-inside:avoid;break-inside:avoid;"><td style="padding:10px 10px;border-bottom:1px solid #ddd;">'
            + f'<div class="ph-notices-none" style="font-size:15px;color:#333333;">{NOTICES_NONE}</div></td></tr>'
            + f'<tr><td style="padding:6px 8px;font-size:14px;"><a href="{arch_base}community-notices.html" style="color:{green};">{NOTICES_ARCHIVE_LABEL}</a></td></tr>'
            + '</table></div>')


def _r207_notices_section(h):
    a = h.find(">Community Notices</span>")
    if a < 0:
        return None
    start = max(h.rfind('<div class="canonical-section', 0, a), 0)
    ends = [x for x in (h.find('<div class="canonical-section', a), h.find('<div class="section04">', a)) if x > 0]
    return h[start:min(ends) if ends else len(h)]


def notices_always_visible_problems(issue, html, notices_expected, label=""):
    """R207 guard: the Community Notices heading is always present from R207_FROM; with no rows (locked list empty) the
    placeholder line and the Notice Archives link are present; with rows the placeholder is absent."""
    if not issue or issue < R207_FROM:
        return []
    where = f" in {label}" if label else ""
    h = html or ""
    hits = []
    sec = _r207_notices_section(h)
    if sec is None:
        return [f"R207: Community Notices heading missing (it is always shown){where}"]
    _before = sec.split(">Community Notices</span>")[0]
    _banner = _before[_before.rfind('<div class="section-title"'):] if '<div class="section-title"' in _before else ""
    if "background:#2D5016" not in _banner:
        hits.append(f"R207: Community Notices heading is not the usual dark-green section header{where}")
    if not (notices_expected or []):
        if NOTICES_NONE not in sec:
            hits.append(f"R207: empty Community Notices has no '{NOTICES_NONE}' line{where}")
        if NOTICES_ARCHIVE_URL not in sec or NOTICES_ARCHIVE_LABEL not in sec:
            hits.append(f"R207: empty Community Notices has no '{NOTICES_ARCHIVE_LABEL}' link to {NOTICES_ARCHIVE_URL}{where}")
        if NOTICES_NONE in sec and NOTICES_ARCHIVE_URL in sec and sec.find(NOTICES_NONE) > sec.find(NOTICES_ARCHIVE_URL):
            hits.append(f"R207: the Notice Archives link must follow the '{NOTICES_NONE}' line{where}")
    elif NOTICES_NONE in sec:
        hits.append(f"R207: '{NOTICES_NONE}' shown while Community Notices has rows{where}")
    return hits


def series_no_placeholder_problems(issue, html, series, repo=None, label=""):
    """R208 guard: a series heading appears only on an issue that runs one of its parts (declared in SERIES). No empty standing
    slot, placeholder line or heading is kept for a series when no part is running."""
    if not issue or issue < SERIES_FROM:
        return []
    where = f" in {label}" if label else ""
    h = html or ""
    from html import escape as _e
    heads = [m.group(1) for m in re.finditer(r'<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">([^<]+)</span>', h)]
    running = {_e(sd.get("heading", "")) for sd in (series or [])}
    known = {}
    if repo:
        for k, sec in series_registry(repo).items():
            known[_e(sec.get("heading", ""))] = k
    for sd in series or []:
        known.setdefault(_e(sd.get("heading", "")), sd.get("key"))
    hits = []
    for hh in known:
        if not hh:
            continue
        if hh in heads and hh not in running:
            hits.append(f"R208: series heading {hh!r} shown although no part runs this issue (no standing series slot){where}")
        if hh in running and heads.count(hh) != 1:
            hits.append(f"R208: series heading {hh!r} appears {heads.count(hh)} times{where}")
    for m in re.finditer(r'class="canonical-section ph-series-section" data-series="([^"]+)"', h):
        key = m.group(1)
        if key not in {sd.get("key") for sd in (series or [])}:
            hits.append(f"R208: series section {key!r} rendered without a part this issue{where}")
    if "ph-series-none" in h or "No series this week" in h:
        hits.append(f"R208: a series placeholder is shown{where}")
    return hits


# ---------------------------------------------------------------------------
# R209 (Steven, Dec 24 2026 2:53 PM ET, voice: "let's make that a rule."): Series archive lifecycle.
# (1) own series archive page, parts appended (R205); (2) own main-page section while running (R204);
# (3) no Community Notices archive entry during the run; once the final part has published and the series section has left the
#     main page (the following week, the R206 fold-in issue), exactly ONE Community Notices archive entry for the series;
# (4) that entry links to the series archive page; parts are never copied into the Community Notices archive.
# R206 keeps its one-issue main-page row ("All N parts are in the archive"); R209 governs the archive entry.
# Stay Safe Online (R198) is not in scope.
# ---------------------------------------------------------------------------
def series_notices_archive_row(key, sec):
    """R209: the single Community Notices archive entry for a finished series; its title links to the series archive page."""
    heading = sec.get("heading") or key
    return {"date": sec["fold_in_issue"], "id": f"series-{key}", "title": heading,
            "text": series_fold_text(sec.get("of_parts")), "series_archive": series_archive_url(key),
            "issues": [sec["fold_in_issue"]]}


def series_archive_lifecycle_sync(repo, issue):
    """R209: add the one Community Notices archive entry for each finished series once this issue reaches its fold-in issue
    (idempotent). Removes nothing. Returns changes."""
    import sys as _sys
    _sys.path.insert(0, str(_Path(repo) / "scripts"))
    import archive_items as _aj
    changes = []
    for key, sec in series_registry(repo).items():
        if not sec.get("fold_in_issue") or issue < sec["fold_in_issue"]:
            continue
        t, d = _aj.load(repo)
        row = series_notices_archive_row(key, sec)
        if any(it.get("id") == row["id"] for it in d["sections"]["community-notices"]["items"]):
            continue
        _aj.add_rows(repo, "community-notices", [row], key="id")
        changes.append(f"R209: added the Community Notices archive entry for finished series {key}")
    return changes


def series_archive_lifecycle_problems(repo, issue):
    """R209 guard on the archive data and pages."""
    rp = _Path(repo)
    d = _json.loads((rp / "archive" / "archive-items.json").read_text(encoding="utf-8"))
    cn_items = d["sections"]["community-notices"]["items"]
    cn_html_p = rp / "pages" / "archive" / "community-notices.html"
    cn_html = cn_html_p.read_text(encoding="utf-8") if cn_html_p.exists() else ""
    hits = []
    for key, sec in _series_sections(d).items():
        heading = sec.get("heading") or key
        parts = {it.get("page") for it in sec.get("items", []) if it.get("page")}
        entries = [it for it in cn_items if it.get("id") == f"series-{key}" or it.get("series_archive") == series_archive_url(key)]
        copied = [it for it in cn_items if it.get("page") in parts or (it.get("title") == heading and not it.get("series_archive"))]
        ended = bool(sec.get("fold_in_issue")) and issue >= sec["fold_in_issue"]
        surl = series_archive_url(key)
        if copied:
            hits.append(f"R209: series {heading!r} parts/entries copied into the Community Notices archive: {[c.get('title') for c in copied]}")
        if not ended:
            if entries:
                hits.append(f"R209: series {heading!r} has a Community Notices archive entry while it is still running")
            if surl in cn_html or f'id="series-{key}"' in cn_html:
                hits.append(f"R209: community-notices.html links to or lists the running series {heading!r}")
            sp = rp / "pages" / "archive" / f"{key}.html"
            if sec.get("items") and not sp.exists():
                hits.append(f"R209: series archive page pages/archive/{key}.html missing")
            elif sp.exists():
                st = sp.read_text(encoding="utf-8")
                for pg in parts:
                    if pg not in st:
                        hits.append(f"R209: part {pg} missing from the series archive page {key}.html")
        else:
            if len(entries) != 1:
                hits.append(f"R209: finished series {heading!r} must have exactly one Community Notices archive entry (found {len(entries)})")
            elif entries[0].get("series_archive") != surl:
                hits.append(f"R209: the Community Notices archive entry for {heading!r} does not link to {surl}")
            n = cn_html.count(f'href="{surl}"')
            if n != 1:
                hits.append(f"R209: community-notices.html links to {surl} {n} times (expected exactly one)")
    return hits


# R211 (Steven, Dec 26 2026, "All 5 pls"): every content section on the main newsletter puts its archive link
# on the same bottom-of-section row. Markup matches the Committee Chair Reports bottom row:
# <tr><td style="padding:6px 8px;font-size:14px;"><a ... style="color:#3A6B1A;">NAME Archives →</a></td></tr>
SECTION_ARCHIVE_ROW_FROM = "2026-12-27"
SECTION_ARCHIVE_ROW_STYLE = 'padding:6px 8px;font-size:14px;'


def section_archive_row(href, label):
    """R211: one shared bottom-of-section archive link row."""
    return (f'<tr class="ph-section-archive-row"><td style="{SECTION_ARCHIVE_ROW_STYLE}">'
            f'<a href="{href}" style="color:#3A6B1A;">{label}</a></td></tr>')


def _section_starts(html, start=0, end=None):
    # SEND adds a style attribute to the section wrappers (<div class="canonical-section" style="...">), so match the class prefix.
    import re as _re
    seg = html if end is None else html[:end]
    return [m.start() for m in _re.finditer(r'<div class="(?:canonical-section(?: ph-series-section)?|section04)"[ >]', seg) if m.start() >= start]


def _section_bounds(html, heading):
    h = html.find(f">{heading}</span>")
    if h < 0:
        return None
    _before = _section_starts(html, 0, h)
    a = _before[-1] if _before else -1
    # The Residents Reference Guide banner is a plain table (not a canonical-section); it ends the last content section.
    _rr = html.find('>Residents Reference Guide</span>', h)
    if _rr > 0:
        _rr = html.rfind('<table', h, _rr)
    nxt = [x for x in _section_starts(html, h) + [_rr] if x > 0]
    b = min(nxt) if nxt else len(html)
    return a, b


def apply_section_archive_rows(html, issue):
    """R211: move each content section's archive link onto the shared bottom row."""
    if issue < SECTION_ARCHIVE_ROW_FROM:
        return html
    import re as _re
    # President's Message and Weekly Manager Update: drop the inline " · Archives" placement.
    html = _re.sub(
        r'<span style="color:#999999;"> · </span><a href="([^"]*pages/archive/presidents-message\.html)"[^>]*>President\'s Message Archives →</a>',
        '', html, count=1)
    html = _re.sub(
        r'<span style="color:#999999;"> · </span><a href="([^"]*pages/archive/weekly-manager-updates\.html)"[^>]*>Weekly Manager Report Archives →</a>',
        '', html, count=1)

    specs = [
        ("From the Board President", "https://palmhillnews.vercel.app/pages/archive/presidents-message.html", "President's Message Archives →"),
        ("How Palm Hill Elects Its Board", "https://palmhillnews.vercel.app/pages/archive/how-palm-hill-elects-its-board.html", "How Palm Hill Elects Its Board Archives →"),
        ("Community Notices", "https://palmhillnews.vercel.app/pages/archive/community-notices.html", "Community Notice Archives →"),
        ("Weekly Manager Update", "https://palmhillnews.vercel.app/pages/archive/weekly-manager-updates.html", "Weekly Manager Report Archives →"),
        ("Community Stories", "https://palmhillnews.vercel.app/pages/archive/community-stories.html", "Story Archives →"),
        ("Stay Safe Online", "https://palmhillnews.vercel.app/pages/archive/stay-safe-online.html", "Stay Safe Online Archives →"),
        ("Did You Know", "https://palmhillnews.vercel.app/pages/archive/did-you-know.html", "Did You Know Archives →"),
    ]
    for heading, href, label in specs:
        bounds = _section_bounds(html, heading)
        if not bounds:
            continue
        a, b = bounds
        sec = html[a:b]
        # Remove any existing archive link for this section so it is not duplicated, then place the shared row at the bottom.
        sec = _re.sub(
            r'<div class="ph-series-archive"[^>]*>\s*<a href="[^"]+"[^>]*>' + _re.escape(label) + r'</a>\s*</div>',
            '', sec)
        sec = _re.sub(
            r'<div style="margin-top:4px;font-size:14px;line-height:1.6;"><a href="[^"]+"[^>]*>' + _re.escape(label) + r'</a></div>',
            '', sec)
        sec = _re.sub(
            r'<tr(?: class="ph-section-archive-row")?><td style="padding:6px 8px;font-size:14px;"><a href="[^"]+"[^>]*>' + _re.escape(label) + r'</a></td></tr>',
            '', sec)
        if heading == "Community Notices":
            for _old in ("Notice Archives →",):
                sec = _re.sub(
                    r'<tr(?: class="ph-section-archive-row")?><td style="padding:6px 8px;font-size:14px;"><a href="[^"]+"[^>]*>' + _re.escape(_old) + r'</a></td></tr>',
                    '', sec)
                sec = _re.sub(
                    r'<div style="margin-top:4px;font-size:14px;line-height:1.6;"><a href="[^"]+"[^>]*>' + _re.escape(_old) + r'</a></div>',
                    '', sec)
        row = section_archive_row(href, label)
        # Prefer inserting as the last row of the section's last table.
        close = sec.rfind('</table>')
        if close >= 0:
            sec = sec[:close] + row + sec[close:]
        else:
            # series section ends with </div>; put a one-row table before the section close
            end = sec.rfind('</div>')
            table = '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 12px 0;">' + row + '</table>'
            sec = sec[:end] + table + sec[end:] if end >= 0 else sec + table
        html = html[:a] + sec + html[b:]
    return html


def section_archive_row_problems(issue, html, where=""):
    """R211 guard: shown content sections end with the shared bottom archive row, and inline · archive links are gone."""
    if issue < SECTION_ARCHIVE_ROW_FROM:
        return []
    hits = []
    if '· </span><a href="https://palmhillnews.vercel.app/pages/archive/presidents-message.html"' in html:
        hits.append(f"R211: President's Message Archives is still inline{where}")
    if '· </span><a href="https://palmhillnews.vercel.app/pages/archive/weekly-manager-updates.html"' in html:
        hits.append(f"R211: Weekly Manager Report Archives is still inline{where}")
    specs = [
        ("Committee Chair Reports", "Committee Report Archives →"),
        ("From the Board President", "President's Message Archives →"),
        ("How Palm Hill Elects Its Board", "How Palm Hill Elects Its Board Archives →"),
        ("Community Notices", "Community Notice Archives →"),
        ("Weekly Manager Update", "Weekly Manager Report Archives →"),
        ("Community Stories", "Story Archives →"),
        ("Stay Safe Online", "Stay Safe Online Archives →"),
        ("Did You Know", "Did You Know Archives →"),
    ]
    for heading, label in specs:
        bounds = _section_bounds(html, heading)
        if not bounds:
            continue
        sec = html[bounds[0]:bounds[1]]
        needle = f'<tr class="ph-section-archive-row"><td style="{SECTION_ARCHIVE_ROW_STYLE}"><a '
        if label not in sec:
            hits.append(f"R211: {heading} is missing {label}{where}")
            continue
        if 'ph-section-archive-row' not in sec and heading != "Committee Chair Reports":
            hits.append(f"R211: {heading} archive link is not on the shared bottom row{where}")
        if sec.count(label) != 1:
            hits.append(f"R211: {heading} has {sec.count(label)} copies of {label}{where}")
    return hits


# R210 (Steven, Dec 26 2026, "All 5 pls"): the special-series banner has an icon slot. "How Palm Hill Elects Its Board"
# shows the green-and-gold ballot box icon, same 36px header treatment as the other section icons.
SERIES_ICON = {
    "how-palm-hill-elects-its-board": "https://palmhillnews.vercel.app/assets/images/phnews/2026-12/how-palm-hill-elects-its-board-ballot-512-v1.png",
}
SERIES_ICON_REL = {
    "how-palm-hill-elects-its-board": "public/assets/images/phnews/2026-12/how-palm-hill-elects-its-board-ballot-512-v1.png",
}


def series_icon_html(key):
    url = SERIES_ICON.get(key)
    if not url:
        return ""
    return ('<span class="ph-series-icon" style="display:inline-block;margin-right:8px">'
            f'<img alt="" src="{url}" width="36" height="36" '
            'style="display:inline-block;vertical-align:middle;border:0;outline:none;text-decoration:none;max-width:none;"></span>')


def series_icon_problems(html, repo=None, where=""):
    hits = []
    if "How Palm Hill Elects Its Board" not in html:
        return hits
    url = SERIES_ICON["how-palm-hill-elects-its-board"]
    i = html.find(">How Palm Hill Elects Its Board</span>")
    window = html[max(0, i - 500):i]
    if url not in window or 'width="36"' not in window:
        hits.append(f"R210: How Palm Hill Elects Its Board banner is missing the 36px ballot box icon{where}")
    if repo:
        from pathlib import Path as _P
        f = _P(repo) / SERIES_ICON_REL["how-palm-hill-elects-its-board"]
        if not f.exists():
            hits.append(f"R210: ballot box icon file missing{where}")
    return hits


# R212 (Steven, Dec 26 2026, "All 5 pls"): the All Archives hub (pages/archive/main.html) lists a
# "Community Notice Archives →" tile (community-notices.html) and hub tile labels use the section archive names.
# The Did You Know tile keeps its approved "Did You Know →" label (the hub guard keeps the did-you-know title off main.html).
R212_HUB_TILES = {
    "community-stories.html": "Story Archives →",
    "presidents-message.html": "President's Message Archives →",
    "committee-reports.html": "Committee Report Archives →",
    "manager-reports.html": "Shareholders Report Archives →",
    "weekly-manager-updates.html": "Weekly Manager Report Archives →",
    "stay-safe-online.html": "Stay Safe Online Archives →",
    "community-notices.html": "Community Notice Archives →",
    "did-you-know.html": "Did You Know →",
}


def hub_tile_problems(repo, where=""):
    from pathlib import Path as _P
    import re as _re
    f = _P(repo) / "pages" / "archive" / "main.html"
    if not f.exists():
        return [f"R212: pages/archive/main.html missing{where}"]
    h = f.read_text(encoding="utf-8")
    hits = []
    tiles = dict((m.group(1), m.group(2)) for m in _re.finditer(r'<a class="pa-tile" href="([^"]+)"><b>([^<]*)</b>', h))
    for href, label in R212_HUB_TILES.items():
        if href not in tiles:
            hits.append(f"R212: main.html has no {href} tile{where}")
        elif tiles[href] != label:
            hits.append(f"R212: main.html tile {href} reads '{tiles[href]}' (expected '{label}'){where}")
    if "Did You Know Archives" in h:
        hits.append(f"R212: main.html must not list the did-you-know section title{where}")
    return hits


# R213 (Steven, Dec 26 2026, "All 5 pls"): every detail page carries the standard return bar
# "<Section> Archives → · All Archives →" (All Archives = pages/archive/main.html), and the retired
# how-to-videos.html stub carries "All Archives →". R10 locked pages stay byte for byte as sent.
R213_ALL_ARCHIVES = "https://palmhillnews.vercel.app/pages/archive/main.html"
R213_LOCKED = ("pages/2026-09-30-shareholders-report.html", "pages/2026-10-09-weekly-manager-update.html")
R213_SECTION_LABEL = {
    "community-notices": "Community Notice Archives →",
}


def _r213_targets(repo):
    import json as _json, re as _re
    from pathlib import Path as _P
    repo = _P(repo)
    data = _json.loads((repo / "archive" / "archive-items.json").read_text(encoding="utf-8"))
    S = data.get("sections", data)
    out = {}  # page -> (section key, expected section label)
    keys = ["community-notices", "community-stories", "weekly-manager-updates", "meetings", "events", "committee-reports",
            "presidents-message", "stay-safe-online", "did-you-know"] + [k for k, v in S.items() if isinstance(v, dict) and v.get("series")]
    for k in keys:
        sec = S.get(k)
        if not isinstance(sec, dict):
            continue
        label = R213_SECTION_LABEL.get(k) or sec.get("prev")
        for it in sec.get("items", []):
            pages = [it.get("page"), it.get("listen")] + [a.get("page") for a in (it.get("also") or []) if isinstance(a, dict)] + list(it.get("strip_extra") or [])
            for p in pages:
                if p and p not in out:
                    out[p] = (k, label)
    for f in sorted((repo / "pages").glob("*.html")):
        n = f.name
        if n in out:
            continue
        if n.endswith("-zoom.html"):
            out[n] = ("meetings", S["meetings"].get("prev"))
        elif _re.search(r"-(all-events|recurring-activities|regularly-scheduled-activities)-by-", n):
            out[n] = ("events", S["events"].get("prev"))
    return out


def detail_return_link_problems(repo, where=""):
    from pathlib import Path as _P
    repo = _P(repo)
    hits = []
    for p, (k, label) in _r213_targets(repo).items():
        rel = f"pages/{p}"
        if rel in R213_LOCKED:
            continue
        f = repo / rel
        if not f.exists():
            continue
        h = f.read_text(encoding="utf-8")
        if k == "did-you-know" and "<!-- ph-archive-nav:none" in h:
            continue  # title-only Did You Know pages are outside this batch
        if R213_ALL_ARCHIVES not in h or "All Archives →" not in h:
            hits.append(f"R213: {rel} ({k}) has no 'All Archives →' link{where}")
        if label and label not in h:
            hits.append(f"R213: {rel} ({k}) has no '{label}' link{where}")
        if "← Back" in h and k in ("community-stories", "weekly-manager-updates"):
            hits.append(f"R213: {rel} ({k}) still uses the single ← Back link{where}")
    stub = repo / "pages" / "archive" / "how-to-videos.html"
    if stub.exists() and "All Archives →" not in stub.read_text(encoding="utf-8"):
        hits.append(f"R213: pages/archive/how-to-videos.html has no 'All Archives →' link{where}")
    return hits


# --- R214 (Steven, Dec 26 2026): recurring-activity pages must exclude CANCELLED calendar events ---
R214_FROM = "2026-12-27"
_R214_MONTHS = {
    "jan": 1, "january": 1, "feb": 2, "february": 2, "mar": 3, "march": 3,
    "apr": 4, "april": 4, "may": 5, "jun": 6, "june": 6, "jul": 7, "july": 7,
    "aug": 8, "august": 8, "sep": 9, "sept": 9, "september": 9,
    "oct": 10, "october": 10, "nov": 11, "november": 11, "dec": 12, "december": 12,
}


def _r214_time12(start_str):
    if not start_str:
        return "Time not listed"
    s = str(start_str).strip()
    m = re.fullmatch(r"(\d{1,2}):(\d{2})", s)
    if not m:
        return s
    h, mi = int(m.group(1)), int(m.group(2))
    ampm = "AM" if h < 12 else "PM"
    return f"{(h % 12) or 12}:{mi:02d} {ampm}"


def _r214_parse_date(text, window):
    m = re.search(r"([A-Za-z]+)\s+(\d{1,2})(?:,\s*(\d{4}))?", text or "")
    if not m:
        return None
    mon = _R214_MONTHS.get(m.group(1).lower())
    if not mon:
        return None
    day = int(m.group(2))
    if m.group(3):
        return f"{int(m.group(3)):04d}-{mon:02d}-{day:02d}"
    y0 = int(window[0][:4])
    y1 = int(window[1][:4])
    for y in (y0, y1):
        cand = f"{y:04d}-{mon:02d}-{day:02d}"
        if window[0] <= cand <= window[1]:
            return cand
    return f"{y0:04d}-{mon:02d}-{day:02d}"


def _r214_parse_recurring_rows(sort_key, html_text, window):
    import html as _html
    rows = set()
    if sort_key == "date":
        cur_date = None
        for m in re.finditer(r'<h2 class="gx-h">([^<]+)<span|<div class="ph-row-title">([^<]+)</div>', html_text):
            if m.group(1) is not None:
                cur_date = _r214_parse_date(_html.unescape(m.group(1)), window)
            elif cur_date:
                t = _html.unescape(m.group(2)).strip()
                parts = t.split(" · ", 1)
                if len(parts) == 2:
                    rows.add((cur_date, parts[0].strip(), parts[1].strip()))
    elif sort_key == "name":
        cur_name = None
        for m in re.finditer(r'<h2 class="gx-h">([^<]+)<span|<div class="ph-row-title">([^<]+)</div>', html_text):
            if m.group(1) is not None:
                cur_name = _html.unescape(m.group(1)).strip()
            elif cur_name:
                t = _html.unescape(m.group(2)).strip()
                parts = t.split(" • ", 1)
                if len(parts) == 2:
                    d = _r214_parse_date(parts[0], window)
                    if d:
                        rows.add((d, parts[1].strip(), cur_name))
    elif sort_key == "location":
        for m in re.finditer(
            r'<div class="ph-row-title">([^<]+)</div>\s*<div class="ph-row-loc">([^<]+)</div>',
            html_text,
        ):
            name = _html.unescape(m.group(1)).strip()
            loc_meta = _html.unescape(m.group(2)).strip()
            parts = loc_meta.split(" • ", 1)
            if len(parts) == 2:
                d = _r214_parse_date(parts[0], window)
                if d:
                    rows.add((d, parts[1].strip(), name))
    return rows


def cancelled_recurring_problems(issue, cal_events, pages_dir, window=None, where=""):
    from datetime import date as _d, timedelta as _td
    from pathlib import Path as _P
    pages_dir = _P(pages_dir)
    if window is None:
        d0 = _d.fromisoformat(issue)
        window = (issue, (d0 + _td(days=29)).isoformat())
    confirmed = {
        (e.get("date", ""), _r214_time12(e.get("start")), (e.get("name") or "").strip())
        for e in cal_events
        if window[0] <= e.get("date", "") <= window[1]
        and (e.get("status") or "").upper() == "CONFIRMED"
    }
    cancelled = []
    seen = set()
    for e in cal_events:
        d = e.get("date", "")
        if not (window[0] <= d <= window[1]):
            continue
        if (e.get("status") or "").upper() != "CANCELLED":
            continue
        key = (d, _r214_time12(e.get("start")), (e.get("name") or "").strip())
        if key in confirmed or key in seen:
            continue
        seen.add(key)
        cancelled.append(key)
    hits = []
    for sort_key in ("date", "name", "location"):
        fname = f"{issue}-recurring-activities-by-{sort_key}.html"
        fpath = pages_dir / fname
        if not fpath.exists():
            hits.append(f"R214: missing recurring page {fname}{where}")
            continue
        rendered = _r214_parse_recurring_rows(sort_key, fpath.read_text(encoding="utf-8"), window)
        for d, t12, name in sorted(cancelled):
            if (d, t12, name) in rendered:
                hits.append(f"R214: cancelled event {name!r} on {d} ({t12}) still appears on {fname}{where}")
    return hits
