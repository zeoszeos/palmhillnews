"""R217: compact Events and Recurring sections from Jan 3, 2027; archived issues unchanged."""
import subprocess, sys
from pathlib import Path
import pytest
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "builder/core"))
import compact_events as ce
import issue_ctx
import style_rules as sr

ISSUE = "2027-01-03"
CAL = "https://www.palmhillcountryclub.net/calendar-1/"
B = "https://palmhillnews.vercel.app/pages/"


def header(name, value, variant="standard"):
    return (f'<div class="section-title" data-heading-variant="{variant}"><span style="-webkit-text-fill-color:#FFFFFF;">{name}</span>'
            f'<div style="font-size:14px;font-style:italic;color:#FFFFFF;margin-top:3px;">{value}</div></div>')


def event(name, day, extra="", detail="", more=False):
    src = f'Source: <a href="{CAL}" style="color:#3A6B1A;">Calendar</a>'
    if extra:
        src += f', <a href="{extra}" style="color:#3A6B1A;">Webmaster</a>'
    return (f'<tr style="background:#FFFFFF;page-break-inside:avoid;break-inside:avoid;"><td style="padding:6px 8px;border-bottom:1px solid #ddd;">'
            f'<table width="100%" role="presentation"><tr><td style="font-size:15px;font-weight:bold;color:#333333;">{name}</td>'
            f'<td style="font-size:14px;color:#666666;">North Clubhouse</td></tr>'
            f'<tr><td colspan="2" style="font-size:14px;">{day}<span style="white-space:nowrap;"> • 9:00 AM</span></td></tr></table>'
            + (f'<div style="font-size:15px;color:#333333;margin-top:3px;">{detail}</div>' if detail else "")
            + (f'<div style="font-size:14px;margin-top:4px;"><a href="{B}notice.html" style="color:#3A6B1A;">More →</a></div>' if more else "")
            + f'<div style="font-size:13px;color:#666666;margin-top:5px;">{src}</div></td></tr>')


def section(name, value, rows):
    return (f'<div class="canonical-section">{header(name, value)}<table width="100%">'
            f'<tr><td align="center" bgcolor="#EAF4E4" class="ph-ae-top" style="background:#EAF4E4;">'
            f'<a href="{B}{ISSUE}-all-events-by-date.html">See the All Events List</a></td></tr>{rows}</table></div>')


def sample(send=False):
    page = (
        section("Events - This Week", "January 3 through January 9",
                event("First event", "Wednesday, Jan 6, 2027", B + "notice.html", more=True)
                + event("Second event", "Saturday, Jan 9, 2027", detail="2 buses, 8 spaces each, arrive 9am leave 3pm"))
        + section("Events - Next Week", "January 10 through January 16",
                  event("Third event", "Friday, Jan 15, 2027", more=True))
        + '<div class="section04">' + header(ce.RECURRING, "January 3 through February 1, 2027")
        + '<div class="nav" style="font-size:15px;margin:5px 0 4px 0;">'
        + f'<a href="{B}a.html">By Date →</a> · <a href="{B}b.html">By Name →</a> · <a href="{B}c.html">By Location →</a></div>'
        + f'<div style="font-size:13px;color:#666666;margin:0 0 12px 0;">Source: <a href="{CAL}">Calendar</a></div></div>'
        + '<div class="canonical-section"><div class="section-title"><span>Community Notices</span></div>'
        + f'<div>Source: <a href="{CAL}">Calendar</a></div></div>'
    )
    if send:
        page = page.replace('<div class="canonical-section">', '<div class="canonical-section" style="background-color:#FBFDF9;">')
        page = page.replace('<div class="section04">', '<div class="section04" style="background-color:#FBFDF9;">')
    return page


@pytest.mark.parametrize("send", [False, True])
def test_compact_preview_and_send(send):
    old = sample(send)
    new = ce.apply(old, ISSUE)
    assert ce.problems(ISSUE, old)
    assert ce.problems(ISSUE, new) == []
    assert ce.apply(new, ISSUE) == new
    soup = BeautifulSoup(new, "html.parser")
    text = soup.get_text(" ", strip=True)
    assert "First event" in text and "Wednesday, Jan 6, 2027" in text
    assert "2 buses, 8 spaces each, arrive 9am leave 3pm" in text
    sources = [d.get_text("", strip=False).strip() for d in soup.find_all("div") if d.get_text().strip().startswith("Source:")]
    assert sources == ["Source: Calendar, Webmaster", "Source: Calendar", "Source: Calendar"]
    assert new.count(">More →</a>") == 2
    # Other sections are untouched.
    assert old[old.index('<div class="section-title"><span>Community Notices'):] == new[new.index('<div class="section-title"><span>Community Notices'):]
    assert sr.event_source_violations(new, ISSUE) == []
    assert sr.event_source_violations(new)  # older behavior still requires a Source line
    assert sr.event_source_violations(new, "2026-12-27")


def test_guard_catches_calendar_only_source():
    new = ce.apply(sample(), ISSUE)
    bad = new.replace('<div style="font-size:15px;color:#333333;margin-top:3px;">2 buses',
                      f'<div style="font-size:13px;color:#666666;margin-top:5px;">Source: <a href="{CAL}">Calendar</a></div>'
                      '<div style="font-size:15px;color:#333333;margin-top:3px;">2 buses')
    assert any("Calendar-only Source line" in p for p in ce.problems(ISSUE, bad))


def test_guard_catches_separated_more_and_extra_lines():
    new = ce.apply(sample(), ISSUE)
    bad = new.replace("</table>", '<tr><td colspan="2">extra</td></tr></table>', 1)
    assert any("two lines" in p for p in ce.problems(ISSUE, bad))
    link = f'<a href="{B}notice.html" style="color:#3A6B1A;white-space:nowrap;">More →</a>'
    assert "<span> · </span>" + link in new
    moved = new.replace("<span> · </span>" + link + "</td></tr></table>",
                        "</td></tr></table>" + f'<div style="font-size:14px;margin-top:4px;">{link}</div>', 1)
    assert any("More → must be on the day/time line" in p for p in ce.problems(ISSUE, moved))


def test_guard_requires_additional_sources():
    from types import SimpleNamespace
    c = SimpleNamespace(EVENT_EXTRA_SRC={"First event": B + "notice.html"}, EVENT_LINK={"First event": ("More →", B + "notice.html")})
    new = ce.apply(sample(), ISSUE)
    assert ce.problems(ISSUE, new, content=c) == []
    start = new.index('<div style="font-size:13px;color:#666666;margin-top:5px;">')
    end = new.index("</div>", start) + len("</div>")
    bad = new[:start] + new[end:]
    assert any("additional source must remain" in p for p in ce.problems(ISSUE, bad, content=c))


def test_guard_catches_recurring_and_header_changes():
    new = ce.apply(sample(), ISSUE)
    assert ce.problems(ISSUE, new.replace(">January 3 through February 1, 2027</span> · ", "></span>"))
    assert ce.problems(ISSUE, new.replace(">January 10 through January 16</span> · ", "></span>"))


def test_current_jan3_preview_and_removals():
    p = ROOT / f"pages/previews/{ISSUE}/PHNEWS-{ISSUE}-preview.html"
    s = p.read_text(encoding="utf-8")
    c = issue_ctx.load(ISSUE)
    assert ce.problems(ISSUE, s, content=c) == []
    assert ">From the Board President</span>" not in s
    chairs = c.CHAIR_MAIN_OMIT
    assert ("Communications Committee", "2026-12-04") in chairs
    soup = BeautifulSoup(s, "html.parser")
    _, chair = ce._soup_section(soup, "Committee Chair Reports")
    chair_text = chair.get_text(" ", strip=True)
    assert "Communications Committee" not in chair_text
    assert "Planning and Environmental Committee" in chair_text
    assert "Golf Advisory Committee" in chair_text
    for page in ("2026-12-04-communications-committee-report.html",
                 "2026-12-27-listen-communications-committee-report.html",
                 "2026-12-17-henry-klain-holiday-message.html"):
        assert (ROOT / "pages" / page).is_file()


def test_archived_issues_are_exempt():
    files = sorted((ROOT / "pages/archive/issues").glob("*.html"))
    assert files
    for p in files:
        raw = p.read_bytes()
        s = raw.decode("utf-8")
        day = p.stem
        if len(day) == 10 and day < ISSUE:
            assert ce.apply(s, day).encode("utf-8") == raw
            assert ce.problems(day, s) == []
    old = sample()
    assert ce.apply(old, "2026-12-27") == old
