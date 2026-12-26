"""R210-R213 (Steven, Dec 26 2026, review batch: "All 5 pls"): series banner icon slot, standardized bottom-row
section archive links, All Archives hub Community Notice tile + labels, detail-page/archive return links."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

PREVIEW = ROOT / "pages/previews/2026-12-27/PHNEWS-2026-12-27-preview.html"
ISSUE = "2026-12-27"


def _preview():
    return PREVIEW.read_text(encoding="utf-8")


def test_rules_documented():
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    for n in ("R210", "R211", "R212", "R213"):
        assert f"| {n} |" in rules
    for n in ("R200", "R201", "R202", "R203"):
        assert f"| {n} |" not in rules


def test_r210_series_banner_icon():
    page = _preview()
    assert sr.series_icon_problems(page, ROOT) == []
    assert "ph-series-icon" in page
    url = sr.SERIES_ICON["how-palm-hill-elects-its-board"]
    assert (ROOT / sr.SERIES_ICON_REL["how-palm-hill-elects-its-board"]).exists()
    broken = page.replace(url, "https://example.invalid/x.png")
    assert any(h.startswith("R210") for h in sr.series_icon_problems(broken, ROOT))
    assert sr.series_icon_html("no-such-series") == ""


def test_r211_bottom_row_archive_links():
    page = _preview()
    assert sr.section_archive_row_problems(ISSUE, page) == []
    assert "Community Notice Archives →" in page
    assert ">Notice Archives →<" not in page
    assert sr.section_archive_row_problems("2026-12-20", "") == []  # earlier issues unchanged
    missing = page.replace("Community Notice Archives →", "Notice Archives →")
    assert any("Community Notices" in h for h in sr.section_archive_row_problems(ISSUE, missing))
    row = sr.section_archive_row("https://x/y.html", "Story Archives →")
    assert row.startswith('<tr class="ph-section-archive-row"><td style="padding:6px 8px;font-size:14px;">')


def test_r212_hub_tiles():
    assert sr.hub_tile_problems(ROOT) == []
    hub = (ROOT / "pages/archive/main.html").read_text(encoding="utf-8")
    assert '<a class="pa-tile" href="community-notices.html"><b>Community Notice Archives →</b>' in hub
    assert '<a class="pa-tile" href="did-you-know.html"><b>Did You Know →</b>' in hub
    assert "Did You Know Archives" not in hub


def test_r213_detail_return_links():
    assert sr.detail_return_link_problems(ROOT) == []
    stub = (ROOT / "pages/archive/how-to-videos.html").read_text(encoding="utf-8")
    assert "All Archives →" in stub
    for rel in ("pages/2026-12-04-communications-committee-report.html",
                "pages/2026-12-27-listen-communications-committee-report.html"):
        h = (ROOT / rel).read_text(encoding="utf-8")
        assert "Committee Report Archives →" in h and "All Archives →" in h
    assert "pages/2026-10-09-weekly-manager-update.html" in sr.R213_LOCKED
