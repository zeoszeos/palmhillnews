"""R209 (Steven, Dec 24 2026 2:53 PM ET, voice: "let's make that a rule."): Series archive lifecycle."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

KEY = "how-palm-hill-elects-its-board"
SD = dict(key=KEY, heading="How Palm Hill Elects Its Board", intro="New series: How Palm Hill Elects Its Board", part=1, of_parts=3,
          title="How Palm Hill Elects Its Board, Part 1 of 3: Who can run, and how they get on the ballot",
          teaser="Every January we elect neighbors to the HOPH Board of Directors, and this year's election is Wednesday, January 20.",
          source="Tony Ciaramitaro, Chair, Communications Committee",
          page="2026-12-24-how-palm-hill-elects-its-board-part-1-notice.html")


def _copy_repo(tmp_path):
    for d in ("archive", "pages", "public", "scripts"):
        if (ROOT / d).exists():
            shutil.copytree(ROOT / d, tmp_path / d, dirs_exist_ok=True)
    for f in ("vercel.json", "STYLE-RULES.md"):
        if (ROOT / f).exists():
            shutil.copy(ROOT / f, tmp_path / f)
    return tmp_path


def _build_archive(repo):
    r = subprocess.run(["node", "scripts/build_archive.js"], cwd=repo, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-800:]


def test_r209_dec27_running_series_not_in_community_notices_archive():
    assert sr.series_archive_lifecycle_problems(ROOT, "2026-12-27") == []
    cn = (ROOT / "pages/archive/community-notices.html").read_text(encoding="utf-8")
    assert "Elects Its Board" not in cn and KEY not in cn and SD["page"] not in cn
    reg = sr.series_registry(ROOT)[KEY]
    assert any(it["page"] == SD["page"] for it in reg["items"])
    assert SD["page"] in (ROOT / f"pages/archive/{KEY}.html").read_text(encoding="utf-8")


def test_r209_simulated_post_part3_adds_exactly_one_entry(tmp_path):
    repo = _copy_repo(tmp_path)
    # simulate Parts 2 and 3 (reuse the Part 1 page file so the archive page check finds a page)
    sr.series_register(repo, dict(SD, part=2, title="Part 2"), "2027-01-03")
    sr.series_register(repo, dict(SD, part=3, title="Part 3"), "2027-01-10")
    reg = sr.series_registry(repo)[KEY]
    assert reg["complete_issue"] == "2027-01-10" and reg["fold_in_issue"] == "2027-01-17"
    # last part's own issue: still running -> no entry
    assert sr.series_archive_lifecycle_sync(repo, "2027-01-10") == []
    _build_archive(repo)
    assert sr.series_archive_lifecycle_problems(repo, "2027-01-10") == []
    assert KEY not in (repo / "pages/archive/community-notices.html").read_text(encoding="utf-8")
    # the following week (fold-in issue): exactly one entry, linking the series archive page
    assert len(sr.series_archive_lifecycle_sync(repo, "2027-01-17")) == 1
    assert sr.series_archive_lifecycle_sync(repo, "2027-01-17") == []  # idempotent
    assert sr.series_archive_lifecycle_sync(repo, "2027-01-24") == []
    _build_archive(repo)
    assert sr.series_archive_lifecycle_problems(repo, "2027-01-17") == []
    assert sr.series_archive_lifecycle_problems(repo, "2027-01-24") == []
    d = json.loads((repo / "archive/archive-items.json").read_text(encoding="utf-8"))
    ents = [it for it in d["sections"]["community-notices"]["items"] if it.get("id") == f"series-{KEY}"]
    assert len(ents) == 1 and ents[0]["series_archive"] == sr.series_archive_url(KEY)
    assert not any(it.get("page") == SD["page"] for it in d["sections"]["community-notices"]["items"])
    cn = (repo / "pages/archive/community-notices.html").read_text(encoding="utf-8")
    assert cn.count(f'href="{sr.series_archive_url(KEY)}"') == 1
    assert "All 3 parts are in the archive" in cn


def test_r209_guard_catches_early_or_duplicate_entries(tmp_path):
    repo = _copy_repo(tmp_path)
    d = json.loads((repo / "archive/archive-items.json").read_text(encoding="utf-8"))
    d["sections"]["community-notices"]["items"].insert(0, {"date": "2026-12-27", "title": SD["heading"], "page": SD["page"]})
    (repo / "archive/archive-items.json").write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    probs = sr.series_archive_lifecycle_problems(repo, "2026-12-27")
    assert any("copied" in p for p in probs)  # a part copied into the Community Notices archive during the run


def test_r209_rule_recorded_once():
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^\| R209 \|", rules, re.M)) == 1
