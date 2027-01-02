"""STYLE-RULES R217 (Steven, Jan 1, 2027 11:44 PM ET): compact event sections in new builds.
Earlier issues, including every archived as-sent issue, are returned unchanged."""
import html, re
from bs4 import BeautifulSoup, NavigableString

FROM = "2027-01-03"
EVENTS = ("Events - This Week", "Events - Next Week")
RECURRING = "Recurring Meetings &amp; Events"
WRAPPER = re.compile(r'<div class="(?:canonical-section|section04)"(?:\s[^>]*)?>')
RANGE = re.compile(r'<div style="font-size:14px;font-style:italic;color:#FFFFFF;margin-top:3px;">([^<]*)</div></div>')
DATE = re.compile(r'(<td\b[^>]*\bcolspan="2"[^>]*>)(.*?)(</td>)', re.S)
MORE = re.compile(r'<div style="font-size:14px;margin-top:4px;">(<a\b[^>]*>More →</a>)</div>', re.S)
SOURCE = re.compile(r'<div\b[^>]*>\s*(Source:.*?)</div>', re.S)
EVENT = re.compile(
    r'(<tr\b[^>]*><td\b[^>]*><table\b[^>]*role="presentation"[^>]*>.*?</table>)(.*?)(</td></tr>)', re.S)
SEP = " · "


def plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def spans(s, heading):
    h = s.find(f">{heading}</span>")
    if h < 0:
        return None
    starts = [m.start() for m in WRAPPER.finditer(s, 0, h)]
    if not starts:
        raise SystemExit(f"R217: no section wrapper for {html.unescape(heading)}")
    a = starts[-1]
    # The next section starts at the wrapper immediately before the next section-title heading.
    nxt = re.compile(r'<div class="section-title"').search(s, h)
    if nxt:
        before = [m.start() for m in WRAPPER.finditer(s, h, nxt.start())]
        b = before[-1] if before else nxt.start()
    else:
        b = len(s)
    return a, b


def range_span(value):
    return f'<span style="font-size:15px;font-style:italic;color:#333333;font-weight:normal;">{value}</span>'


def apply(s, issue):
    if issue < FROM:
        return s
    for heading in EVENTS + (RECURRING,):
        sp = spans(s, heading)
        if not sp:
            raise SystemExit(f"R217: {html.unescape(heading)} section missing")
        a, b = sp
        sec = s[a:b]
        m = RANGE.search(sec)
        if not m:
            # Already compacted (e.g. preview -> SEND).
            if 'data-compact="R217"' in sec:
                continue
            raise SystemExit(f"R217: {html.unescape(heading)} date range not found")
        value = m.group(1)
        sec = sec[:m.start()] + "</div>" + sec[m.end():]
        if heading == RECURRING:
            nav = re.search(r'(<div class="nav"[^>]*>)', sec)
            if not nav:
                raise SystemExit("R217: Recurring Meetings & Events navigation not found")
            end = nav.end()
            opened = nav.group(1)[:-1] + ' data-compact="R217">'
            sec = sec[:nav.start()] + opened + range_span(value) + SEP + sec[end:]
        else:
            top = re.search(r'(<td\b[^>]*class="ph-ae-top"[^>]*>)', sec)
            if not top:
                raise SystemExit(f"R217: {heading} All Events List row not found")
            sec = sec[:top.start()] + top.group(1)[:-1] + ' data-compact="R217">' + range_span(value) + SEP + sec[top.end():]

            def compact_row(row):
                head, tail, close = row.groups()
                mores = MORE.findall(tail)
                if len(mores) > 1:
                    raise SystemExit(f"R217: {heading}: more than one More → link in an event")
                if mores:
                    d = DATE.search(head)
                    if not d:
                        raise SystemExit(f"R217: {heading}: event date line not found")
                    more = mores[0]
                    if "white-space:nowrap" not in more:
                        more = re.sub(r'style="([^"]*)"', lambda x: f'style="{x.group(1)}white-space:nowrap;"', more, count=1)
                    head = head[:d.start()] + d.group(1) + d.group(2) + "<span> · </span>" + more + d.group(3) + head[d.end():]
                    tail = MORE.sub("", tail)

                def source(x):
                    return "" if plain(x.group(1)) == "Source: Calendar" else x.group(0)
                tail = SOURCE.sub(source, tail)
                return head + tail + close

            sec = EVENT.sub(compact_row, sec)
        s = s[:a] + sec + s[b:]
    return s


def _soup_section(soup, heading):
    want = html.unescape(heading)
    hits = [t for t in soup.select(".section-title")
            if any(c.name == "span" and c.get_text(" ", strip=True) == want for c in t.find_all("span", recursive=False))]
    if len(hits) != 1:
        return None, None
    return hits[0], hits[0].parent


def _text(el):
    return re.sub(r"\s+", " ", el.get_text("", strip=False)).strip()


def expected_range(issue, key):
    from datetime import date, timedelta
    d = date.fromisoformat(issue)
    start, end = {"this": (0, 6), "next": (7, 13), "recurring": (0, 29)}[key]
    a, b = d + timedelta(days=start), d + timedelta(days=end)
    out = f"{a:%B} {a.day} through {b:%B} {b.day}"
    return out + (f", {b.year}" if key == "recurring" else "")


def problems(issue, s, label="", content=None):
    if issue < FROM:
        return []
    soup = BeautifulSoup(s, "html.parser")
    bad = []
    where = f" ({label})" if label else ""

    def fail(msg):
        bad.append(f"R217{where}: {msg}")

    extra = {}
    titles = {}
    links = {}
    if content is not None:
        extra = dict(getattr(content, "EVENT_EXTRA_SRC", {}) or {})
        extra.update(getattr(content, "EVENT_SOURCE_ONLY", {}) or {})
        titles = getattr(content, "TITLE", {}) or {}
        links = getattr(content, "EVENT_LINK", {}) or {}
    reverse = {v: k for k, v in titles.items()}

    for heading, key in ((EVENTS[0], "this"), (EVENTS[1], "next"), (RECURRING, "recurring")):
        name = html.unescape(heading)
        title, sec = _soup_section(soup, heading)
        if sec is None:
            fail(f"{name} section must appear exactly once")
            continue
        want = expected_range(issue, key)
        if _text(title) != name:
            fail(f"{name}: header must show only the section title; the date range belongs on the line below")
        if heading == RECURRING:
            nav = sec.find("div", class_="nav", recursive=False)
            nt = _text(nav) if nav else ""
            expected = f"{want} · By Date → · By Name → · By Location →"
            if nt != expected or (nav and nav.find("br")):
                fail(f"{name}: first line must be {expected!r}, got {nt!r}")
            siblings = [c for c in sec.find_all(recursive=False) if _text(c)]
            rest = [_text(c) for c in siblings[1:]]
            if len(rest) != 2 or rest[1] != "Source: Calendar":
                fail(f"{name}: expected two lines, date range with links then Source: Calendar; got {rest}")
            continue

        table = sec.find("table", recursive=False)
        if table is None:
            fail(f"{name}: events table missing")
            continue
        rows = table.find_all("tr", recursive=False)
        top = [r for r in rows if r.find("td", class_="ph-ae-top")]
        if len(top) != 1 or rows[0] is not top[0]:
            fail(f"{name}: first row must combine the date range and See the All Events List")
        else:
            cell = top[0].find("td")
            anchors = cell.find_all("a")
            if (len(anchors) != 1 or not _text(cell).startswith(want + " · ")
                    or _text(cell) != want + " · " + _text(anchors[0]) or cell.find(["br", "div"])):
                fail(f"{name}: date range and All Events List link must share one line")

        for row in rows:
            if row in top:
                continue
            inner = row.find("table")
            if inner is None:
                if _text(row):
                    fail(f"{name}: unexpected row {_text(row)[:80]!r}")
                continue
            cell = inner.parent
            lines = inner.find_all("tr", recursive=False)
            ev = _text(lines[0].find("td")) if lines and lines[0].find("td") else "?"
            if len(lines) != 2:
                fail(f"{name} / {ev}: event must have two lines (name and location; day, date and time), has {len(lines)}")
                continue
            first = lines[0].find_all("td", recursive=False)
            second = lines[1].find_all("td", recursive=False)
            first_style = (first[0].get("style") or "").replace(" ", "") if first else ""
            if len(first) != 2 or not _text(first[0]) or "font-weight:bold" not in first_style:
                fail(f"{name} / {ev}: line 1 must be the bold event name and its location")
            st = _text(second[0]) if len(second) == 1 else ""
            if len(second) != 1 or not re.match(r"(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), ", st):
                fail(f"{name} / {ev}: line 2 must be the day, date and time; got {st!r}")
            if inner.find("br"):
                fail(f"{name} / {ev}: extra line break inside the two event lines")

            original = ev if content is None else (ev if any(x in links or x in extra for x in [ev]) else reverse.get(ev, ev))
            mores = [a for a in cell.find_all("a") if _text(a) == "More →"]
            inline = [a for a in lines[1].find_all("a") if _text(a) == "More →"]
            if mores != inline or len(mores) > 1:
                fail(f"{name} / {ev}: More → must be on the day/time line")
            if inline and not re.search(r" · More →$", st):
                fail(f"{name} / {ev}: day/time line must end with More →")

            sources = []
            for child in cell.children:
                if child is inner:
                    continue
                if isinstance(child, NavigableString):
                    if str(child).strip():
                        fail(f"{name} / {ev}: unexpected text {str(child).strip()[:60]!r}")
                    continue
                t = _text(child)
                if t.startswith("Source:"):
                    sources.append((child, t))
                elif child.name != "div" or "font-size:15px;color:#333333;margin-top:3px;" not in (child.get("style") or ""):
                    fail(f"{name} / {ev}: unexpected extra line {t[:80]!r}")
            for el in cell.find_all(["div", "td", "p"]):
                if _text(el) == "Source: Calendar" and not any(_text(c) == "Source: Calendar" for c in el.find_all(["div", "td", "p"])):
                    fail(f"{name} / {ev}: Calendar-only Source line must be removed")
            if len(sources) > 1:
                fail(f"{name} / {ev}: more than one Source line")
            if content is not None:
                candidates = [original]
                if ev in reverse and reverse[ev] != original:
                    candidates.append(reverse[ev])
                mapped = next((extra[c] for c in candidates if extra.get(c)), None)
                if mapped:
                    if len(sources) != 1 or sources[0][1] != "Source: Calendar, Webmaster":
                        fail(f"{name} / {ev}: additional source must remain as Source: Calendar, Webmaster")
                elif sources and sources[0][1] != "Source: Calendar":
                    fail(f"{name} / {ev}: Source line has no matching additional source")
                linked = next((links[c] for c in candidates if c in links), None)
                if linked and not inline:
                    fail(f"{name} / {ev}: missing More → on the day/time line")
    return bad


def assert_ok(issue, s, label="", content=None):
    bad = problems(issue, s, label, content)
    if bad:
        raise SystemExit("; ".join(bad))
    return s
