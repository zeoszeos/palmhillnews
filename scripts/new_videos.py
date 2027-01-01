#!/usr/bin/env python3
"""R215 New Palm Hill Meeting Videos main-page section (from January 3, 2027). Read-only on the video archive."""
import argparse, functools, html, json, math, os, re, sys, urllib.error, urllib.request
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FROM = "2027-01-03"
TITLE = "New Palm Hill Meeting Videos"
MAX_VIDEOS = 7
WINDOW_DAYS = 35
ARCHIVE = "https://palmhillnews.vercel.app/pages/archive/meeting-videos.html"
ARCHIVE_LABEL = "Committee Meeting Video Archives →"
EMPTY = "No new meeting videos this week."
ICON_REL = "public/assets/images/phnews/v4/new-videos-camera-green-gold-72-v1.png"
ICON = "https://palmhillnews.vercel.app/assets/images/phnews/v4/new-videos-camera-green-gold-72-v1.png"
HELPFUL = '<div>• <a href="https://palmhillnews.vercel.app/pages/archive/videos.html" style="color:#3A6B1A;">Committee Meeting Videos</a></div>'
GROUPS = {
    "board": "Board of Directors",
    "buildings-and-grounds": "Buildings & Grounds Committee",
    "communications": "Communications Committee",
    "finance": "Finance Committee",
    "golf": "Golf Committee",
    "planning-and-environmental": "Planning & Environmental Committee",
    "rules-and-regulations": "Rules & Regulations Committee",
    "real-estate": "Real Estate Committee",
    "special-meetings": "Special Meetings & Town Halls",
}
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
# Arial/Liberation Sans regular advance widths, in em.
WIDTHS = {" ": 0.278, "!": 0.278, "\"": 0.355, "#": 0.556, "$": 0.556, "%": 0.889, "&": 0.667, "'": 0.191, "(": 0.333, ")": 0.333, "*": 0.389, "+": 0.584, ",": 0.278, "-": 0.333, ".": 0.278, "/": 0.278, "0": 0.556, "1": 0.556, "2": 0.556, "3": 0.556, "4": 0.556, "5": 0.556, "6": 0.556, "7": 0.556, "8": 0.556, "9": 0.556, ":": 0.278, ";": 0.278, "<": 0.584, "=": 0.584, ">": 0.584, "?": 0.556, "@": 1.015, "A": 0.667, "B": 0.667, "C": 0.722, "D": 0.722, "E": 0.667, "F": 0.611, "G": 0.778, "H": 0.722, "I": 0.278, "J": 0.5, "K": 0.667, "L": 0.556, "M": 0.833, "N": 0.722, "O": 0.778, "P": 0.667, "Q": 0.778, "R": 0.722, "S": 0.667, "T": 0.611, "U": 0.722, "V": 0.667, "W": 0.944, "X": 0.667, "Y": 0.667, "Z": 0.611, "[": 0.278, "\\": 0.278, "]": 0.278, "^": 0.469, "_": 0.556, "`": 0.333, "a": 0.556, "b": 0.556, "c": 0.5, "d": 0.556, "e": 0.556, "f": 0.278, "g": 0.556, "h": 0.556, "i": 0.222, "j": 0.222, "k": 0.5, "l": 0.222, "m": 0.833, "n": 0.556, "o": 0.556, "p": 0.556, "q": 0.556, "r": 0.333, "s": 0.5, "t": 0.278, "u": 0.556, "v": 0.5, "w": 0.722, "x": 0.5, "y": 0.5, "z": 0.5, "{": 0.334, "|": 0.26, "}": 0.334, "~": 0.584, "▶": 0.75, "—": 1.0, "–": 0.556, "’": 0.222}


def load(repo=None):
    return json.loads((Path(repo or ROOT) / "archive/committee-videos.json").read_text(encoding="utf-8"))


def is_approved(r):
    if r.get("approved") is False:
        return False
    if str(r.get("approval_status", "")).lower() in ("pending", "rejected", "unapproved"):
        return False
    flags = set(r.get("flags") or [])
    return not flags.intersection({"pending", "rejected", "unapproved", "duplicate"})


def select(issue, rows):
    end = date.fromisoformat(issue)
    start = end - timedelta(days=WINDOW_DAYS)
    eligible = [r for r in rows if is_approved(r) and start <= date.fromisoformat(r["date"]) <= end]
    eligible.sort(key=lambda r: r["date"], reverse=True)
    return eligible[:MAX_VIDEOS]


def line(r, short=False):
    d = date.fromisoformat(r["date"])
    day = DAYS[d.weekday()]
    if short:
        day = day[:3]
    if r["group"] not in GROUPS:
        raise SystemExit(f"R215: unknown video group {r['group']!r} in archive/committee-videos.json")
    return f"▶ {GROUPS[r['group']]} — {day}, {MONTHS[d.month - 1]} {d.day}, {d.year}"


def text_width(t):
    return 15 * sum(WIDTHS.get(c, 0.8) for c in t)


def render(issue, repo=None, rows=None):
    import style_rules as sr
    rows = load(repo) if rows is None else rows
    chosen = select(issue, rows)
    e = html.escape
    body, css = [], []
    for i, r in enumerate(chosen):
        full, short = line(r), line(r, True)
        d = date.fromisoformat(r["date"])
        day = DAYS[d.weekday()]
        prefix = f"▶ {GROUPS[r['group']]} — "
        suffix = f", {MONTHS[d.month - 1]} {d.day}, {d.year}"
        width = text_width(full)
        if width > 604:
            weekday = day[:3]
        elif width > 334:
            # The 660px newsletter card has 16px of cell padding here; phones add outer margins.
            breakpoint = min(659, math.ceil(width + 56))
            weekday = (f'<span class="ph-nv-full ph-nv-full-{i}">{day}</span>'
                       f'<span class="ph-nv-short ph-nv-short-{i}" style="display:none;mso-hide:all;">{day[:3]}</span>')
            css.append(f'@media only screen and (max-width:{breakpoint}px)'
                       f'{{.ph-nv-full-{i}{{display:none !important;}}'
                       f'.ph-nv-short-{i}{{display:inline !important;mso-hide:none !important;}}}}')
        else:
            weekday = day
        bg = "#FFFFFF" if i % 2 == 0 else "#EAF4E4"
        body.append(
            f'<tr class="ph-new-video" data-video-date="{e(r["date"])}" style="background:{bg};page-break-inside:avoid;break-inside:avoid;">'
            f'<td style="padding:6px 8px;border-bottom:1px solid #ddd;font-size:15px;line-height:21px;">'
            f'<a href="{e(r["url"], quote=True)}" style="color:#3A6B1A;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:21px;text-decoration:underline;">'
            f'{e(prefix)}{weekday}{e(suffix)}</a></td></tr>')
    if not chosen:
        body.append('<tr class="ph-new-videos-empty" style="background:#FFFFFF;page-break-inside:avoid;break-inside:avoid;">'
                    '<td style="padding:10px 10px;border-bottom:1px solid #ddd;">'
                    f'<div style="font-size:15px;color:#333333;">{EMPTY}</div></td></tr>')
    style = ('<style id="ph-new-videos-mobile">' + "".join(css) + '</style>') if css else ""
    return (style +
            '<div class="canonical-section"><div class="section-title" data-heading-variant="standard" align="center" '
            'style="background:#2D5016;color:#FFFFFF;padding:8px 12px;margin:0 0 6px 0;border-radius:3px;font-size:19px;font-weight:bold">'
            f'<span style="display:inline-block;margin-right:8px"><img alt="" src="{ICON}" width="36" height="36" '
            'style="display:inline-block;vertical-align:middle;border:0;outline:none;text-decoration:none;max-width:none;"></span>'
            f'<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">{TITLE}</span></div>'
            '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 12px 0;">'
            + "".join(body) + sr.section_archive_row(ARCHIVE, ARCHIVE_LABEL) + '</table></div>')


STYLE_RE = re.compile(r'<style id="ph-new-videos-mobile">.*?</style>', re.S)


class _Divs(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.lines = [0]
        for m in re.finditer("\n", source):
            self.lines.append(m.end())
        self.events = []
        self.feed(source)

    def pos(self):
        l, c = self.getpos()
        return self.lines[l - 1] + c

    def handle_starttag(self, tag, attrs):
        if tag == "div":
            self.events.append(("start", self.pos(), dict(attrs).get("class") or ""))

    def handle_endtag(self, tag):
        if tag == "div":
            self.events.append(("end", self.pos(), ""))


def extract(page, heading=TITLE):
    h = page.find(f">{heading}</span>")
    if h < 0:
        return None
    events = _Divs(page).events
    candidates = [i for i, ev in enumerate(events) if ev[0] == "start" and ev[1] < h
                  and ("canonical-section" in ev[2].split() or "section04" in ev[2].split())]
    if not candidates:
        return None
    i = candidates[-1]
    depth = 0
    for j in range(i, len(events)):
        ev = events[j]
        depth += 1 if ev[0] == "start" else -1
        if depth == 0:
            a, b = events[i][1], ev[1] + len("</div>")
            return a, b, page[a:b]
    return None


def insert(page, issue, repo=None):
    if issue < FROM:
        return page
    if extract(page):
        raise SystemExit("R215: New Palm Hill Meeting Videos section already present")
    chair = extract(page, "Committee Chair Reports")
    if not chair:
        raise SystemExit("R215: Committee Chair Reports section not found")
    return page[:chair[1]] + render(issue, repo) + page[chair[1]:]


def plain(fragment):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


class _Section(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.rows = []
        self.imgs = []
        self.stack = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "tr":
            self.rows.append({"attrs": a, "links": [], "text": "", "full": "", "short": "", "htmlcells": []})
        elif tag == "img":
            self.imgs.append(a)
        if not self.rows:
            return
        r = self.rows[-1]
        if tag == "a":
            r["links"].append({"href": a.get("href", ""), "text": "", "full": "", "short": ""})
        if tag == "span":
            self.stack.append(a.get("class") or "")

    def handle_endtag(self, tag):
        if tag == "span" and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if not self.rows:
            return
        r = self.rows[-1]
        cls = {c for x in self.stack for c in x.split()}
        full = "" if "ph-nv-short" in cls else data
        short = "" if "ph-nv-full" in cls else data
        r["text"] += data
        r["full"] += full
        r["short"] += short
        if r["links"]:
            l = r["links"][-1]
            l["text"] += data
            l["full"] += full
            l["short"] += short


def _norm(t):
    return " ".join(t.split())


def signature(page):
    sec = extract(page)
    if not sec:
        return None
    p = _Section(sec[2])
    styles = STYLE_RE.findall(page)
    return {
        "images": [(i.get("src"), i.get("width"), i.get("height")) for i in p.imgs],
        "rows": [(r["attrs"].get("class", ""), r["attrs"].get("data-video-date", ""),
                  _norm(r["full"]), _norm(r["short"]),
                  [(l["href"], _norm(l["full"]), _norm(l["short"])) for l in r["links"]]) for r in p.rows],
        "responsive": [re.sub(r"\s+", "", s) for s in styles],
    }


@functools.lru_cache(maxsize=None)
def http_status(url):
    if not re.match(r"^https?://", url or ""):
        return 0
    status = 0
    for _ in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (PHNEWS R215 link check)"})
            with urllib.request.urlopen(req, timeout=20) as r:
                status = r.status
        except urllib.error.HTTPError as ex:
            status = ex.code
        except Exception:
            status = 0
        if status == 200:
            break
    return status


def problems(issue, page, repo=None, where="", links=False, fetch=None):
    if not issue or issue < FROM:
        return []
    repo = Path(repo or ROOT)
    w = f" ({where})" if where else ""
    hits = []
    def bad(msg):
        hits.append(f"R215: {msg}{w}")

    sec = extract(page)
    chair = extract(page, "Committee Chair Reports")
    if not sec:
        return [f"R215: New Palm Hill Meeting Videos section missing{w}"]
    if page.count(f">{TITLE}</span>") != 1:
        bad("expected exactly one New Palm Hill Meeting Videos heading")
    if not chair:
        bad("Committee Chair Reports section missing")
    else:
        between = page[chair[1]:sec[0]] if sec[0] >= chair[1] else None
        if between is None or STYLE_RE.sub("", between).strip():
            bad("New Palm Hill Meeting Videos must sit directly after Committee Chair Reports")

    # Catch duplicate rows/markers even if a malformed section lost its heading.
    p = _Section(sec[2])
    if len(p.imgs) != 1 or (p.imgs[0].get("src"), p.imgs[0].get("width"), p.imgs[0].get("height")) != (ICON, "36", "36"):
        bad("section title must have the 36px New Palm Hill Meeting Videos camera icon")
    if not (repo / ICON_REL).is_file():
        bad("New Palm Hill Meeting Videos camera icon file is missing")
    title = re.search(r'<div class="section-title".*?</span>\s*</div>', sec[2], re.S)
    if not title or ICON not in title.group(0) or title.group(0).find(ICON) > title.group(0).find(f">{TITLE}</span>"):
        bad("camera icon must appear directly before the New Palm Hill Meeting Videos title")

    rows = p.rows
    if not rows or rows[-1]["attrs"].get("class") != "ph-section-archive-row":
        bad("last row must be the shared bottom archive row")
    archive_rows = [r for r in rows if r["attrs"].get("class") == "ph-section-archive-row"]
    if len(archive_rows) != 1 or [(l["href"], _norm(l["text"])) for l in archive_rows[0]["links"]] != [(ARCHIVE, ARCHIVE_LABEL)]:
        bad("archive row must link Committee Meeting Video Archives → to pages/archive/meeting-videos.html")
    if 'padding:6px 8px;font-size:14px;' not in sec[2]:
        bad("archive row does not use the R211 spacing")

    content = [r for r in rows if r not in archive_rows]
    chosen = select(issue, load(repo))
    videos = [r for r in content if r["attrs"].get("class") == "ph-new-video"]
    if len(videos) > MAX_VIDEOS or page.count('class="ph-new-video"') != len(videos):
        bad("expected at most 7 video rows, all inside New Palm Hill Meeting Videos")
    dates = [r["attrs"].get("data-video-date", "") for r in videos]
    if dates != sorted(dates, reverse=True):
        bad("videos are not newest first")
    end = date.fromisoformat(issue)
    for d in dates:
        try:
            age = (end - date.fromisoformat(d)).days
            if not 0 <= age <= WINDOW_DAYS:
                bad(f"video date {d} is outside the 35-day window")
        except ValueError:
            bad(f"invalid video date {d!r}")

    if not chosen:
        if len(content) != 1 or content[0]["attrs"].get("class") != "ph-new-videos-empty" or _norm(content[0]["full"]) != EMPTY or content[0]["links"]:
            bad(f"empty section must show only '{EMPTY}' and the archive row")
    else:
        if len(content) != len(videos) or len(videos) != len(chosen):
            bad("video entries do not match archive/committee-videos.json")
        for got, want in zip(videos, chosen):
            full, short = line(want), line(want, True)
            width = text_width(full)
            exp_full = short if width > 604 else full
            exp_short = short if width > 334 else full
            ls = got["links"]
            if (got["attrs"].get("data-video-date") != want["date"] or len(ls) != 1
                    or ls[0]["href"] != want["url"]
                    or _norm(got["full"]) != exp_full or _norm(got["short"]) != exp_short
                    or _norm(ls[0]["full"]) != exp_full or _norm(ls[0]["short"]) != exp_short):
                bad(f"video entry does not match archive/committee-videos.json: {want['group']} {want['date']}")

    expected = render(issue, repo)
    if STYLE_RE.findall(page) != STYLE_RE.findall(expected):
        bad("mobile weekday shortening styles are missing or changed")
    if page.count(HELPFUL) != 1:
        bad("Helpful Webpages Committee Meeting Videos bullet changed or missing")

    if links:
        fetch = fetch or http_status
        urls = list(dict.fromkeys(l["href"] for r in rows for l in r["links"]))
        for u in urls:
            code = fetch(u)
            if code != 200:
                bad(f"link returned {code or 'no response'}, expected 200: {u}")
    return hits


def issue_pages(issue, preview, repo, work=None, build_phase=False):
    repo = Path(repo)
    pages = {"preview": preview}
    if work:
        send = Path(work) / f"PHNEWS-{issue}-SEND.html"
        if send.exists() and not build_phase:
            pages["SEND"] = send.read_text(encoding="utf-8")
    if not build_phase:
        web = repo / f"pages/previews/{issue}/PHNEWS-{issue}-preview.html"
        if web.exists():
            pages["web preview"] = web.read_text(encoding="utf-8")
    # Published web copies are checked only when they belong to this same issue.
    for name, rel in (("web issue", f"pages/archive/issues/{issue}.html"),
                      ("web home", "pages/archive/index.html"), ("web index", "index.html")):
        f = repo / rel
        if f.is_file():
            t = f.read_text(encoding="utf-8")
            d = date.fromisoformat(issue)
            mast = f"Sunday, {d.strftime('%B')} {d.day}, {d.year}"
            if mast in t and (name == "web issue" or 'class="section-title"' in t):
                pages[name] = t
    return pages


def consistency_problems(issue, pages, repo=None, links=False, fetch=None):
    if not issue or issue < FROM:
        return []
    hits = []
    base_name = next(iter(pages), None)
    base = signature(pages[base_name]) if base_name else None
    for n, (name, page) in enumerate(pages.items()):
        hits += problems(issue, page, repo, name, links=links and n == 0, fetch=fetch)
        if n and signature(page) != base:
            hits.append(f"R215: New Palm Hill Meeting Videos differs between {base_name} and {name}")
    return hits


RENDER_JS = r"""() => {
 const bars=[...document.querySelectorAll('.section-title')];
 const bar=bars.find(e=>e.innerText.trim()==='New Palm Hill Meeting Videos');
 if(!bar) return {missing:true, rows:[]};
 const sec=bar.parentElement;
 const rows=[...sec.querySelectorAll('tr.ph-new-video')].map(r=>{
   const a=r.querySelector('a');
   const visible=e=>!!e && getComputedStyle(e).display!=='none' && getComputedStyle(e).visibility!=='hidden';
   const full=a.querySelector('.ph-nv-full'), short=a.querySelector('.ph-nv-short');
   const range=document.createRange(); range.selectNodeContents(a);
   const tops=new Set([...range.getClientRects()].filter(x=>x.width>1&&x.height>1).map(x=>Math.round(x.top)));
   return {text:a.innerText.replace(/\s+/g,' ').trim(), full:visible(full), short:visible(short),
           responsive:!!full, lines:[...tops], width:a.getBoundingClientRect().width,
           available:r.querySelector('td').clientWidth-parseFloat(getComputedStyle(r.querySelector('td')).paddingLeft)-parseFloat(getComputedStyle(r.querySelector('td')).paddingRight)};
 });
 return {missing:false,rows};
}"""


def render_problems(page, view):
    data = page.evaluate(RENDER_JS)
    if data["missing"]:
        return [f"R215 [{view}]: New Palm Hill Meeting Videos section missing"]
    hits = []
    for r in data["rows"]:
        if r["responsive"]:
            if r["full"] == r["short"]:
                hits.append(f"R215 [{view}]: expected one visible weekday: {r['text']}")
            if r["full"]:
                tops = r["lines"]
                if tops and max(tops) - min(tops) > 8:
                    hits.append(f"R215 [{view}]: full weekday wraps; shorten it: {r['text']}")
    return hits


def main():
    ap = argparse.ArgumentParser(description="R215: check preview, SEND and web copies")
    ap.add_argument("--issue", required=True)
    ap.add_argument("--repo", default=os.environ.get("PHNEWS_REPO") or str(ROOT))
    ap.add_argument("--root", default=os.environ.get("PHNEWS_WORK"))
    a = ap.parse_args()
    repo = Path(a.repo)
    root = Path(a.root) if a.root else None
    preview_path = root / f"PHNEWS-{a.issue}-preview.html" if root else repo / f"pages/previews/{a.issue}/PHNEWS-{a.issue}-preview.html"
    pages = issue_pages(a.issue, preview_path.read_text(encoding="utf-8"), repo, root)
    hits = consistency_problems(a.issue, pages, repo, links=True)
    for h in hits:
        print("FAIL", h)
    if not hits:
        print(f"R215 PASS: {a.issue}; consistent copies: {', '.join(pages)}; all video and archive links returned 200")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.exit(main())
