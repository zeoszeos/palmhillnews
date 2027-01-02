import copy
import json
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "builder/core"))
sys.path.insert(0, str(REPO / "scripts"))
import conflict_decisions as cd
import decision_record as dr

ISSUE = "2027-01-03"


PRIVATE_LOG = Path("/workspace/phnews-private/conflict-decisions.json")


def seed_log():
    """The R216 conflict log is private: the durable copy, else the git-ignored private-records copy."""
    for c in (PRIVATE_LOG, REPO / cd.LOG_REPO_PRIVATE):
        if c.exists():
            return c
    raise AssertionError("private R216 conflict log missing")


@pytest.fixture
def repo(tmp_path, monkeypatch):
    for rel in ("builder/jan3/data/source-index.json", "vercel.json", ".vercelignore"):
        dest = tmp_path / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO / rel, dest)
    log = tmp_path / "private" / "conflict-decisions.json"
    log.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(seed_log(), log)
    monkeypatch.setenv(cd.LOG_ENV, str(log))
    return tmp_path


def log_of(repo):
    return cd.log_path(repo)


def change_log(repo, fn):
    p = log_of(repo)
    d = json.loads(p.read_text())
    fn(d)
    p.write_text(json.dumps(d))


def change(repo, rel, fn):
    p = repo / rel
    d = json.loads(p.read_text())
    fn(d)
    p.write_text(json.dumps(d))


def test_conflict_log_is_private(repo):
    tracked = subprocess_tracked = __import__("subprocess").run(["git", "-C", str(REPO), "ls-files", cd.LOG_TRACKED_OLD],
                                                             capture_output=True, text=True).stdout.strip()
    assert tracked == "", "R216 conflict log must not be tracked in the public repo"
    assert cd.LOG_REPO_PRIVATE.startswith("private-records/")
    assert "/private-records/" in (REPO / ".gitignore").read_text()


def test_missing_private_log_fails(repo, monkeypatch, tmp_path):
    monkeypatch.setenv(cd.LOG_ENV, str(tmp_path / "nowhere" / "conflict-decisions.json"))
    assert cd.problems(repo, ISSUE, "jan3")
    with pytest.raises(SystemExit, match="R216"):
        cd.require(repo, ISSUE, "jan3")


def test_log_back_in_repo_fails(repo):
    (repo / "data").mkdir(exist_ok=True)
    (repo / cd.LOG_TRACKED_OLD).write_text(seed_log().read_text())
    assert any(cd.LOG_TRACKED_OLD in p for p in cd.problems(repo, ISSUE, "jan3"))


def test_seed_log_is_valid_and_covers_source_index(repo):
    assert cd.problems(repo, ISSUE, "jan3") == []
    decisions, _ = cd.load(repo)
    assert {e["id"] for e in decisions} == {
        "cornhole-2027-01-09", "gary-groom-2027-01-15",
        "organizational-meeting-2027-01", "golf-advisory-2027-01",
        "golf-committee-report-jan-12-2027"}


def test_conflict_without_decision_stops_build(repo):
    change(repo, "builder/jan3/data/source-index.json",
           lambda d: d["conflicts"].append({"id": "unresolved-conflict", "item": "Unresolved"}))
    assert any("unresolved-conflict" in p for p in cd.problems(repo, ISSUE, "jan3"))
    with pytest.raises(SystemExit, match="R216"):
        cd.require(repo, ISSUE, "jan3")


@pytest.mark.parametrize("field", ["id", "issue_date", "item", "conflicting_sources", "decision", "decided_by", "decided_at", "reasoning"])
def test_every_required_field_is_checked(repo, field):
    change_log(repo, lambda d: d["decisions"][0].pop(field))
    assert any(field in p for p in cd.problems(repo, ISSUE, "jan3"))


def test_malformed_and_duplicate_entries(repo):
    data = json.loads(log_of(repo).read_text())
    e = data["decisions"][0]
    e["reasoning"] = " "
    e["conflicting_sources"] = [{"source": "Calendar"}]
    e["decided_at"] = "yesterday"
    e["consultation"] = 5
    data["decisions"].append(copy.deepcopy(e))
    p = " ".join(cd.validate(data))
    for word in ("reasoning", "source", "decided_at", "consultation", "duplicate"):
        assert word in p
    log_of(repo).write_text("{bad")
    assert cd.problems(repo, ISSUE, "jan3")


def test_optional_consultation_can_be_absent(repo):
    change_log(repo, lambda d: d["decisions"][0].pop("consultation"))
    assert cd.problems(repo, ISSUE, "jan3") == []


def test_cornhole_decision_is_reused_without_changing_other_dates(repo):
    building = dict(date="2027-01-09", name="Cornhole Tournament", start="10:00", end="15:00",
                    venue="South Shuffleboard Building", recurring=True)
    courts = dict(date="2027-01-09", name="Cornhole Tournament", start="11:00", end="15:00",
                  venue="South Shuffleboard Outside Courts", recurring=False)
    later = dict(building, date="2027-02-13")
    events = [building, courts, later]
    original = copy.deepcopy(events)
    assert cd.resolve(events, repo, ISSUE, "jan3") == [courts, later]
    assert cd.resolve(events, repo, "2027-01-10", "jan10") == [courts, later]
    assert cd.resolve(events, repo, "2026-12-27", "dec27") == original
    assert events == original
    changed = [building, dict(courts, start="12:00")]
    with pytest.raises(SystemExit, match="R216"):
        cd.resolve(changed, repo, ISSUE, "jan3")


def section(title, name, day, time, venue):
    return (f'<div class="canonical-section"><div class="section-title"><span style="color:#FFFFFF !important;">{title}</span></div>'
            f'<td valign="top" align="left" style="font-size:15px;font-weight:bold;color:#333333;">{name}</td>'
            f'<td>{venue}</td><td>{cd.fmt_date(day)}<span> • {cd.fmt_time(time)}</span></td></div>')


def windows():
    return {"THIS_WEEK": ("2027-01-03", "2027-01-09"), "NEXT_WEEK": ("2027-01-10", "2027-01-16"),
            "RECURRING": ("2027-01-03", "2027-02-01"), "MEETINGS": ("2027-01-03", "2027-02-02")}


def test_rendered_guard(repo):
    decisions = cd.require(repo, ISSUE, "jan3")
    good = (section("Events - This Week", "Cornhole Tournament", "2027-01-09", "11:00", "South Shuffleboard Outside Courts")
            + section("Events - Next Week", "Celebration of Life for Gary Groom", "2027-01-15", "12:00", "South Clubhouse"))
    venues = {"South Main Hall": "South Clubhouse"}
    assert cd.rendered_problems(good, decisions, windows(), venues) == []
    bad = good + section("Events - This Week", "Cornhole Tournament", "2027-01-09", "10:00", "South Shuffleboard Building")
    assert any("cornhole" in p for p in cd.rendered_problems(bad, decisions, windows(), venues))
    omitted = good + section("Committee &amp; Board Meeting Schedules", "Golf Advisory Committee Meeting", "2027-01-12", "13:00", "Board Room")
    assert any("golf-advisory" in p for p in cd.rendered_problems(omitted, decisions, windows(), venues))


def test_decision_record_exists_is_current_and_private(repo, tmp_path):
    from bs4 import BeautifulSoup
    from docx import Document

    work = tmp_path / "work"
    (work / "data").mkdir(parents=True)
    event = dict(date="2027-01-09", name="Cornhole Tournament", start="11:00", end="15:00",
                 venue="South Shuffleboard Outside Courts", status="CONFIRMED")
    (work / "data/cal-20270101-1817.json").write_text(json.dumps({"events": [event]}))
    (work / "build-audit-jan3.json").write_text(json.dumps({
        "calendar_file": "cal-20270101-1817.json", "meetings": [],
        "this_week": [["2027-01-09", "Cornhole Tournament"]], "upcoming": [], "all_events": []}))
    page = section("Events - This Week", "Cornhole Tournament", "2027-01-09", "11:00", "South Shuffleboard Outside Courts")
    (work / f"PHNEWS-{ISSUE}-preview.html").write_text(page)
    C = SimpleNamespace(ISSUE=ISSUE, SHORT="jan3", VOL_NO=25, WINDOWS=windows(), HIDE_SECTIONS={}, NOTICES_DROPPED=[])

    assert any("missing decision record" in p for p in dr.guard(repo, work, C, page))
    path = dr.generate(repo, work, C)
    assert path == repo / "private-records" / f"decision-record-{ISSUE}.docx"
    assert dr.guard(repo, work, C, page) == []
    text = "\n".join(p.text for p in Document(path).paragraphs)
    for expected in ("Steven Leonowicz, as editor", "Tony Ciaramitaro, Communications Committee Chair",
                     "Cornhole Tournament", "Block Captains Needed", "Consultation:", "Items left out"):
        assert expected in text

    leaked = repo / "pages" / path.name
    leaked.parent.mkdir()
    shutil.copy2(path, leaked)
    assert any("deployed folder" in p for p in dr.guard(repo, work, C, page))
    leaked.unlink()

    change(repo, "vercel.json", lambda d: d.update(outputDirectory="."))
    assert any("outputDirectory" in p for p in dr.guard(repo, work, C, page))
    shutil.copy2(REPO / "vercel.json", repo / "vercel.json")
    change(repo, "vercel.json", lambda d: d.update(buildCommand=d["buildCommand"] + " && cp -r private-records public/"))
    assert any("Vercel build command" in p for p in dr.guard(repo, work, C, page))
    shutil.copy2(REPO / "vercel.json", repo / "vercel.json")

    change_log(repo, lambda d: d["decisions"][0].update(reasoning="Updated reasoning."))
    assert any("out of date" in p for p in dr.guard(repo, work, C, page))
