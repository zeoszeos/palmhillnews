#!/usr/bin/env python3
"""R215 (Steven, Jan 1 2027: "35 and a cool video icon on the section title"): New Palm Hill Meeting Videos section
directly after Committee Chair Reports, up to 7 videos from archive/committee-videos.json dated
within 35 days of the issue, newest first, weekday shortened only where the line would wrap."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import new_videos as nv

ISSUE = "2027-01-03"


def rows(*items):
    return [{"date": d, "group": g, "url": f"https://drive.google.com/file/d/{g}-{d}/view", "flags": []} for d, g in items]


SAMPLE = rows(
    ("2026-11-20", "board"),                     # 44 days before Jan 3: outside the 35-day window
    ("2026-11-29", "finance"),                   # exactly 35 days before: inside
    ("2026-12-04", "communications"),
    ("2026-12-08", "golf"),
    ("2026-12-09", "buildings-and-grounds"),
    ("2026-12-09", "planning-and-environmental"),
    ("2027-01-04", "board"),                     # after the issue date: not shown
)

CHAIR = ('<div class="canonical-section"><div class="section-title" align="center"><span style="color:#FFFFFF !important;'
         '-webkit-text-fill-color:#FFFFFF;">Committee Chair Reports</span></div><table><tr><td>x</td></tr></table></div>')
PRES = ('<div class="canonical-section"><div class="section-title" align="center"><span style="color:#FFFFFF !important;'
        '-webkit-text-fill-color:#FFFFFF;">From the Board President</span></div></div>')
HELP = nv.HELPFUL


def repo_with(tmp_path, data):
    (tmp_path / "archive").mkdir(parents=True, exist_ok=True)
    (tmp_path / "archive/committee-videos.json").write_text(json.dumps(data), encoding="utf-8")
    icon = tmp_path / nv.ICON_REL
    icon.parent.mkdir(parents=True, exist_ok=True)
    icon.write_bytes(b"png")
    return tmp_path


def page_with(repo, issue=ISSUE):
    return nv.insert("<html><body>" + CHAIR + PRES + HELP + "</body></html>", issue, repo)


def test_r215_constants_match_steven():
    assert (nv.FROM, nv.MAX_VIDEOS, nv.WINDOW_DAYS, nv.TITLE) == ("2027-01-03", 7, 35, "New Palm Hill Meeting Videos")
    assert nv.ARCHIVE == "https://palmhillnews.vercel.app/pages/archive/meeting-videos.html"
    assert nv.ARCHIVE_LABEL == "Committee Meeting Video Archives →"
    assert nv.EMPTY == "No new meeting videos this week."


def test_r215_window_is_35_days_and_newest_first():
    got = nv.select(ISSUE, SAMPLE)
    assert [r["date"] for r in got] == ["2026-12-09", "2026-12-09", "2026-12-08", "2026-12-04", "2026-11-29"]
    assert "board" not in [r["group"] for r in got]


def test_r215_caps_at_seven():
    many = rows(*[(f"2026-12-{d:02d}", "golf") for d in range(1, 10)])
    assert len(nv.select("2027-01-03", many)) == 7
    assert [r["date"] for r in nv.select("2027-01-03", many)][0] == "2026-12-09"


def test_r215_line_format_uses_abbreviated_months():
    r = {"date": "2026-12-09", "group": "buildings-and-grounds"}
    assert nv.line(r) == "▶ Buildings & Grounds Committee — Wednesday, Dec 9, 2026"
    assert nv.line(r, True) == "▶ Buildings & Grounds Committee — Wed, Dec 9, 2026"


def test_r215_section_sits_directly_after_chair_reports(tmp_path):
    repo = repo_with(tmp_path, SAMPLE)
    page = page_with(repo)
    chair, sec, pres = nv.extract(page, "Committee Chair Reports"), nv.extract(page), nv.extract(page, "From the Board President")
    assert chair[1] <= sec[0] < sec[1] <= pres[0]
    assert nv.problems(ISSUE, page, repo) == []
    assert nv.ICON in sec[2] and 'width="36" height="36"' in sec[2]


def test_r215_not_applied_before_jan_3(tmp_path):
    repo = repo_with(tmp_path, SAMPLE)
    base = CHAIR + PRES + HELP
    assert nv.insert(base, "2026-12-27", repo) == base
    assert nv.problems("2026-12-27", base, repo) == []


def test_r215_empty_week_message(tmp_path):
    repo = repo_with(tmp_path, rows(("2026-11-20", "board")))
    page = page_with(repo)
    sec = nv.extract(page)[2]
    assert nv.EMPTY in sec and 'class="ph-new-video"' not in sec
    assert nv.problems(ISSUE, page, repo) == []


def test_r215_guard_catches_wrong_position_links_and_order(tmp_path):
    repo = repo_with(tmp_path, SAMPLE)
    page = page_with(repo)
    sec = nv.extract(page)
    moved = page[:sec[0]] + page[sec[1]:]
    moved = moved.replace("</body>", sec[2] + "</body>")
    assert any("directly after" in h for h in nv.problems(ISSUE, moved, repo))
    bad_link = page.replace("golf-2026-12-08", "golf-elsewhere")
    assert any("does not match" in h for h in nv.problems(ISSUE, bad_link, repo))
    old = page.replace('data-video-date="2026-11-29"', 'data-video-date="2026-11-20"')
    assert nv.problems(ISSUE, old, repo)
    no_help = page.replace(HELP, "")
    assert any("Helpful Webpages" in h for h in nv.problems(ISSUE, no_help, repo))
    no_icon = page.replace(nv.ICON, "https://example.com/x.png")
    assert any("icon" in h for h in nv.problems(ISSUE, no_icon, repo))


def test_r215_guard_checks_links_return_200(tmp_path):
    repo = repo_with(tmp_path, SAMPLE)
    page = page_with(repo)
    assert nv.problems(ISSUE, page, repo, links=True, fetch=lambda u: 200) == []
    hits = nv.problems(ISSUE, page, repo, links=True, fetch=lambda u: 404)
    assert hits and all("404" in h for h in hits)


def test_r215_copies_must_agree(tmp_path):
    repo = repo_with(tmp_path, SAMPLE)
    page = page_with(repo)
    assert nv.consistency_problems(ISSUE, {"preview": page, "SEND": page}, repo) == []
    other = page_with(repo_with(tmp_path / "b", rows(("2026-12-08", "golf"))))
    assert any("differs" in h for h in nv.consistency_problems(ISSUE, {"preview": page, "SEND": other}, repo))


def test_r215_real_archive_jan_3_lines_and_file_untouched():
    src = ROOT / "archive/committee-videos.json"
    before = src.read_bytes()
    chosen = nv.select(ISSUE, nv.load(ROOT))
    assert [nv.line(r) for r in chosen] == [
        "▶ Buildings & Grounds Committee — Wednesday, Dec 9, 2026",
        "▶ Planning & Environmental Committee — Wednesday, Dec 9, 2026",
        "▶ Golf Committee — Tuesday, Dec 8, 2026",
        "▶ Communications Committee — Friday, Dec 4, 2026",
    ]
    page = nv.insert(CHAIR + PRES + HELP, ISSUE, ROOT)
    assert nv.problems(ISSUE, page, ROOT) == []
    assert src.read_bytes() == before
    assert (ROOT / nv.ICON_REL).is_file()


def test_r215_guard_requires_new_title(tmp_path):
    repo = repo_with(tmp_path, SAMPLE)
    page = page_with(repo)
    assert ">New Palm Hill Meeting Videos</span>" in page
    old = page.replace(">New Palm Hill Meeting Videos</span>", ">New Videos</span>")
    assert any("New Palm Hill Meeting Videos" in h for h in nv.problems(ISSUE, old, repo))
