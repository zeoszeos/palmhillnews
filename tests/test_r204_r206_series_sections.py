"""R204/R205/R206 (Steven, Dec 24 2026 12:22 PM ET, voice: "I like it. Make it so."): special series sections --
skeleton, SERIES flag + auto archive page/hub tile, completion fold-in into Community Notices. Stay Safe Online (R198) unchanged."""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

SD = dict(key="how-palm-hill-elects-its-board", heading="How Palm Hill Elects Its Board",
          intro="New series: How Palm Hill Elects Its Board", part=1, of_parts=3,
          title="How Palm Hill Elects Its Board, Part 1 of 3: Who can run, and how they get on the ballot",
          date_line="Sent: Thursday, Dec 24, 2026, 6:26 AM ET",
          teaser="Every January we elect neighbors to the HOPH Board of Directors, and this year's election is Wednesday, January 20.",
          source="Tony Ciaramitaro, Chair, Communications Committee",
          page="2026-12-24-how-palm-hill-elects-its-board-part-1-notice.html")


def _bar(t):
    return ('<div class="canonical-section"><div class="section-title" style="background:#2D5016;color:#FFFFFF;">'
            f'<span style="color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF;">{t}</span></div></div>')


def _repo(tmp_path):
    (tmp_path / "archive").mkdir()
    shutil.copy(ROOT / "archive" / "archive-items.json", tmp_path / "archive" / "archive-items.json")
    (tmp_path / "scripts").mkdir()
    shutil.copy(ROOT / "scripts" / "archive_items.py", tmp_path / "scripts" / "archive_items.py")
    d = json.loads((tmp_path / "archive" / "archive-items.json").read_text(encoding="utf-8"))
    d["sections"].pop(SD["key"], None)
    (tmp_path / "archive" / "archive-items.json").write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    return tmp_path


# ---------- R204 skeleton ----------
def test_r204_skeleton_order_and_parts():
    sec = sr.series_section(SD)
    assert 'class="canonical-section ph-series-section" data-series="how-palm-hill-elects-its-board"' in sec
    assert "background:#2D5016" in sec and ">How Palm Hill Elects Its Board</span>" in sec
    i_intro = sec.index("New series: How Palm Hill Elects Its Board")
    i_title = sec.index("Part 1 of 3: Who can run")
    i_arch = sec.index("How Palm Hill Elects Its Board Archives →")
    assert i_intro < i_title < i_arch
    assert 'href="https://palmhillnews.vercel.app/pages/2026-12-24-how-palm-hill-elects-its-board-part-1-notice.html?listen=1"' in sec
    assert "Sent: Thursday, Dec 24, 2026, 6:26 AM ET" in sec
    assert "More →" in sec and "Source: <a " in sec
    assert 'href="https://palmhillnews.vercel.app/pages/archive/how-palm-hill-elects-its-board.html"' in sec


def test_r204_guard_flags_missing_pieces():
    page = _bar("Recurring Meetings &amp; Events") + sr.series_section(SD) + _bar("Weekly Manager Update")
    assert [h for h in sr.series_problems("2026-12-27", page, [SD]) if h.startswith("R204")] == []
    bad = page.replace("New series: How Palm Hill Elects Its Board", "")
    assert any("intro" in h for h in sr.series_problems("2026-12-27", bad, [SD]))
    nodate = page.replace("Sent: Thursday, Dec 24, 2026, 6:26 AM ET", "")
    assert any("date line" in h for h in sr.series_problems("2026-12-27", nodate, [SD]))
    noarch = page.replace("How Palm Hill Elects Its Board Archives →", "")
    assert any("Archives" in h for h in sr.series_problems("2026-12-27", noarch, [SD]))


def test_r204_dec27_preview_has_series_section_not_in_notices():
    pv = ROOT / "pages/previews/2026-12-27/PHNEWS-2026-12-27-preview.html"
    s = pv.read_text(encoding="utf-8")
    assert s.count('class="canonical-section ph-series-section"') == 1
    assert ">Community Notices</span>" in s  # no rows on Dec 27 -> heading kept with placeholder (R207, supersedes the R204 hide)
    assert "ph-election-series" not in s  # ad-hoc R204 code removed


def test_r204_order_places_series_above_community_notices():
    order = ["Recurring Meetings &amp; Events", "Community Notices", "Weekly Manager Update"]
    assert sr.series_order(order, [SD]) == ["Recurring Meetings &amp; Events", "How Palm Hill Elects Its Board", "Community Notices", "Weekly Manager Update"]
    hidden = ["Recurring Meetings &amp; Events", "Weekly Manager Update"]
    assert sr.series_order(hidden, [SD]) == ["Recurring Meetings &amp; Events", "How Palm Hill Elects Its Board", "Weekly Manager Update"]


# ---------- R205 SERIES flag ----------
def test_r205_declaration_validation():
    assert sr.series_decl_problems([SD]) == []
    assert sr.series_decl_problems([dict(SD, part=4)])
    assert sr.series_decl_problems([dict(SD, key="Bad Key")])
    assert sr.series_decl_problems([{k: v for k, v in SD.items() if k != "page"}])


def test_r205_register_creates_section_once_and_is_idempotent(tmp_path):
    repo = _repo(tmp_path)
    ch = sr.series_register(repo, SD, "2026-12-27")
    assert any("created series archive section" in c for c in ch)
    before = (repo / "archive" / "archive-items.json").read_text(encoding="utf-8")
    assert sr.series_register(repo, SD, "2026-12-27") == []
    assert (repo / "archive" / "archive-items.json").read_text(encoding="utf-8") == before
    reg = sr.series_registry(repo)[SD["key"]]
    assert reg["series"] is True and reg["of_parts"] == 3
    assert [it["page"] for it in reg["items"]] == [SD["page"]]
    assert "complete_issue" not in reg  # Part 1 of 3 is not the last part
    # Community Notices archive does not carry the series part
    d = json.loads(before)
    assert not any(it.get("page") == SD["page"] for it in d["sections"]["community-notices"]["items"])


def test_r205_archive_page_and_hub_tile_exist_for_dec27():
    assert (ROOT / "pages/archive/how-palm-hill-elects-its-board.html").exists()
    hub = (ROOT / "pages/archive/main.html").read_text(encoding="utf-8")
    assert 'href="how-palm-hill-elects-its-board.html"' in hub
    assert hub.index('href="stay-safe-online.html"') < hub.index('href="how-palm-hill-elects-its-board.html"')
    js = (ROOT / "scripts/build_archive.js").read_text(encoding="utf-8")
    assert "SERIES_KEYS" in js and ".series === true" in js


# ---------- R206 completion fold-in ----------
def test_r206_last_part_marks_complete_and_fold_in_next_issue(tmp_path):
    repo = _repo(tmp_path)
    sr.series_register(repo, SD, "2026-12-27")
    sr.series_register(repo, dict(SD, part=2, page="p2.html", title="Part 2"), "2027-01-03")
    assert sr.series_foldins(repo, "2027-01-10") == []
    sr.series_register(repo, dict(SD, part=3, page="p3.html", title="Part 3"), "2027-01-10")
    reg = sr.series_registry(repo)[SD["key"]]
    assert reg["complete_issue"] == "2027-01-10" and reg["fold_in_issue"] == "2027-01-17"
    assert [it["part"] for it in reg["items"]] == [1, 2, 3]
    assert sr.series_foldins(repo, "2027-01-10") == []  # last part's own issue still shows the section
    folds = sr.series_foldins(repo, "2027-01-17")
    assert len(folds) == 1 and folds[0]["key"] == SD["key"]
    assert sr.series_foldins(repo, "2027-01-24") == []  # one issue only (R130)


def test_r206_fold_row_wording_and_guard(tmp_path):
    repo = _repo(tmp_path)
    for n, iss in ((1, "2026-12-27"), (2, "2027-01-03"), (3, "2027-01-10")):
        sr.series_register(repo, dict(SD, part=n, page=SD["page"] if n == 1 else f"p{n}.html"), iss)
    row = sr.series_fold_row(sr.series_foldins(repo, "2027-01-17")[0])
    assert "All 3 parts are in the archive" in row
    assert 'href="https://palmhillnews.vercel.app/pages/archive/how-palm-hill-elects-its-board.html"' in row
    cn_open = _bar("Community Notices") + '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 12px 0;">'
    page = _bar("Recurring Meetings &amp; Events") + cn_open + row + "</table></div>" + _bar("Weekly Manager Update")
    assert [h for h in sr.series_problems("2027-01-17", page, [], repo) if h.startswith("R206")] == []
    missing = page.replace(row, "")
    assert any("fold-in row" in h for h in sr.series_problems("2027-01-17", missing, [], repo))
    assert any("outside its one fold-in issue" in h for h in sr.series_problems("2027-01-24", page, [], repo))
    still = _bar("Recurring Meetings &amp; Events") + sr.series_section(dict(SD, part=3)) + _bar("Weekly Manager Update")
    assert any("still renders" in h for h in sr.series_problems("2027-01-17", still, [], repo))


def test_rules_recorded_once_and_stay_safe_untouched():
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    for n in ("R204", "R205", "R206"):
        assert len(re.findall(rf"^\| {n} \|", rules, re.M)) == 1, n
    assert "Election series is its own section" not in rules
    ss = (ROOT / "pages/archive/stay-safe-online.html").read_text(encoding="utf-8")
    assert "Stay Safe Online, Tip #1" in ss
