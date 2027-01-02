"""R217: compact Events and Recurring sections from Jan 3, 2027; archived issues unchanged."""
import re, subprocess, sys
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
    assert sources == ["Source: Calendar", "Source: Calendar"]  # Recurring and Community Notices unchanged
    dates = [td for td in soup.select('td[colspan="2"]')]
    assert [td.get_text("", strip=False) for td in dates] == [
        "Wednesday, Jan 6, 2027 • 9:00 AM · More → • Calendar · Webmaster",
        "Saturday, Jan 9, 2027 • 9:00 AM • Calendar",
        "Friday, Jan 15, 2027 • 9:00 AM · More → • Calendar",
    ]
    for td in dates:
        cal = [a for a in td.find_all("a") if a.get_text() == "Calendar"]
        assert len(cal) == 1 and cal[0]["href"] == CAL and cal[0]["style"] == "color:#3A6B1A;"
    assert f'<a href="{B}notice.html" style="color:#3A6B1A;">Webmaster</a>' in new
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
    moved = new.replace("<span> · </span>" + link, "", 1).replace(
        "</table>", "</table>" + f'<div style="font-size:14px;margin-top:4px;">{link}</div>', 1)
    assert any("More → must be on the day/time line" in p for p in ce.problems(ISSUE, moved))


def test_guard_requires_additional_sources():
    from types import SimpleNamespace
    c = SimpleNamespace(EVENT_EXTRA_SRC={"First event": B + "notice.html"}, EVENT_LINK={"First event": ("More →", B + "notice.html")})
    new = ce.apply(sample(), ISSUE)
    assert ce.problems(ISSUE, new, content=c) == []
    link = f' · <a href="{B}notice.html" style="color:#3A6B1A;">Webmaster</a>'
    assert link in new
    bad = new.replace(link, "", 1)
    assert any("additional Webmaster source link must remain" in p for p in ce.problems(ISSUE, bad, content=c))
    assert ce.problems(ISSUE, new.replace(B + "notice.html\" style=\"color:#3A6B1A;\">Webmaster", "https://example.com/wrong.html\" style=\"color:#3A6B1A;\">Webmaster"), content=c)
    separate = f'<div style="font-size:13px;color:#666666;margin-top:5px;">Source:<a href="{B}notice.html" style="color:#3A6B1A;">Webmaster</a></div>'
    bad = bad.replace("</table>", "</table>" + separate, 1)
    assert any("Source links belong on the day/time line" in p for p in ce.problems(ISSUE, bad, content=c))


@pytest.mark.parametrize("change", ["remove", "wrong_url", "wrong_style", "before_more"])
def test_guard_requires_calendar_link_at_end_of_every_date_line(change):
    new = ce.apply(sample(), ISSUE)
    link = f'<a href="{CAL}" style="color:#3A6B1A;">Calendar</a>'
    part = '<span data-r217-sources="1"> • ' + link + "</span>"
    assert new.count(part) == 2
    if change == "remove":
        bad = new.replace(part, "", 1)
    elif change == "wrong_url":
        bad = new.replace(part, part.replace(CAL, "https://example.com/"), 1)
    elif change == "wrong_style":
        bad = new.replace(part, part.replace("#3A6B1A", "#000000"), 1)
    else:
        bad = new.replace('<span> · </span>', part + '<span> · </span>', 1)
    assert ce.problems(ISSUE, bad)
    if change in ("remove", "wrong_url"):
        assert sr.event_source_violations(bad, ISSUE)


def test_section_source_removed_only_when_every_event_has_calendar():
    source = f'<div style="font-size:13px;color:#666666;">Source: <a href="{CAL}" style="color:#3A6B1A;">Calendar</a></div>'
    old = sample()
    a, b = ce.spans(old, "Events - This Week")
    sec = old[a:b]
    end = sec.rfind("</table>") + len("</table>")
    with_source = old[:a] + sec[:end] + source + sec[end:] + old[b:]
    new = ce.apply(with_source, ISSUE)
    assert new == ce.apply(old, ISSUE)
    a, b = ce.spans(new, "Events - This Week")
    sec = new[a:b]
    end = sec.rfind("</table>") + len("</table>")
    bad = new[:a] + sec[:end] + source + sec[end:] + new[b:]
    assert any("section-level" in p for p in ce.problems(ISSUE, bad))
    empty = sample().replace(event("Third event", "Friday, Jan 15, 2027", more=True), "")
    a, b = ce.spans(empty, "Events - Next Week")
    sec = empty[a:b]
    end = sec.rfind("</table>") + len("</table>")
    kept = empty[:a] + sec[:end] + source + sec[end:] + empty[b:]
    assert source in ce.apply(kept, ISSUE)
    # Recurring and all existing source links survive.
    assert new.count(f'<a href="{CAL}"') == old.count(f'<a href="{CAL}"')


def test_missing_original_source_fails():
    old = sample()
    bad = re.sub(r'<div style="font-size:13px;color:#666666;margin-top:5px;">Source:.*?</div>', "", old, count=1)
    with pytest.raises(SystemExit):
        ce.apply(bad, ISSUE)


def test_guard_catches_recurring_and_header_changes():
    new = ce.apply(sample(), ISSUE)
    assert ce.problems(ISSUE, new.replace(">January 3 through February 1, 2027</span> · ", "></span>"))
    assert ce.problems(ISSUE, new.replace(">January 10 through January 16</span> · ", "></span>"))


def test_current_jan3_preview_and_removals():
    p = ROOT / f"pages/previews/{ISSUE}/PHNEWS-{ISSUE}-preview.html"
    s = p.read_text(encoding="utf-8")
    c = issue_ctx.load(ISSUE)
    assert ce.problems(ISSUE, s, content=c) == []
    current = BeautifulSoup(s, "html.parser")
    for heading in ce.EVENTS:
        _, sec = ce._soup_section(current, heading)
        for row in sec.find("table", recursive=False).find_all("tr", recursive=False):
            inner = row.find("table")
            if inner is not None:
                date = inner.find_all("tr", recursive=False)[1]
                assert [a.get("href") for a in date.find_all("a") if a.get_text() == "Calendar"] == [CAL]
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
