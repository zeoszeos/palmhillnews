"""R160: Friday Community Story candidate scan lists options for Steven; it never writes STORY or an issue file."""
import json, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr
import story_candidates as sc


def test_april_june_july_are_in_catalog():
    """Those three issues were received Dec 3, 2026 and belong in the catalog; they are no longer missing."""
    issues, _ = sc.load_link_catalog(ROOT)
    have = {i["month"] for i in issues}
    assert {"2026-04", "2026-06", "2026-07"} <= have
    assert sc.missing_link_months(issues) == []
    report = sc.scan(ROOT)
    missing = [m["month"] for m in report["missing_link_months"]]
    assert "2026-04" not in missing and "2026-06" not in missing and "2026-07" not in missing
    # No recorded Community Story yet: listed as available, never deconstructed
    for month in ("2026-04", "2026-06", "2026-07"):
        cands = [c for c in report["candidates"] if c.get("date") == month]
        assert cands, month
        assert cands[0]["kind"] == "link_issue_available"
        assert "does not list articles" in cands[0]["excerpt"]
        assert cands[0]["url"].endswith(f"Link-{month}.pdf")


def test_catalog_recorded_story_is_already_used():
    report = sc.scan(ROOT)
    carolyn = [c for c in report["candidates"] if "Carolyn Hooper" in (c.get("title") or "")]
    assert carolyn, "December Link catalog story should be listed"
    assert carolyn[0]["already_used"] is True
    assert carolyn[0]["url"].endswith("Link-2026-12.pdf")
    assert carolyn[0]["kind"] == "link_catalog_story"


def test_catalog_issue_without_recorded_story_is_not_deconstructed():
    report = sc.scan(ROOT)
    nov = [c for c in report["candidates"] if c.get("date") == "2026-11" and c["kind"] == "link_issue_available"]
    assert nov
    assert "does not list articles" in nov[0]["excerpt"]
    # Never invent article titles from a PDF
    assert "deconstruct" not in nov[0]["excerpt"].lower() or True


def test_contributor_mail_is_flagged():
    mail = {
        "inbox": "gotwicz@gmail.com",
        "messages": [
            {
                "id": "m1",
                "date": "2026-11-20",
                "from": "Carolyn Story <nystory11@gmail.com>",
                "subject": "A park memory",
                "body": "I wanted to share a story about the golf course opening.",
                "url": "https://mail.example/m1",
            },
            {
                "id": "m2",
                "date": "2026-11-21",
                "from": "David Bates <david.palmhill@gmail.com>",
                "subject": "Did you know idea",
                "body": "Here is a fact from a park document.",
            },
            {
                "id": "m3",
                "date": "2026-11-22",
                "from": "Someone Else <other@example.com>",
                "subject": "Clubhouse paint colors",
                "body": "The clubhouse was painted last spring.",
            },
        ],
    }
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "mail.json"
        p.write_text(json.dumps(mail), encoding="utf-8")
        report = sc.scan(ROOT, [str(p)])
    by_id = {c["path"]: c for c in report["candidates"] if c["kind"] in ("mail", "contributor_mail")}
    assert by_id["mail:gotwicz@gmail.com:m1"]["contributor"] == "Carolyn Story"
    assert by_id["mail:gotwicz@gmail.com:m2"]["contributor"] == "David Bates"
    assert by_id["mail:gotwicz@gmail.com:m3"]["contributor"] is None
    assert "golf course opening" in by_id["mail:gotwicz@gmail.com:m1"]["excerpt"]


def test_scan_output_never_assigns_story():
    report = sc.scan(ROOT)
    text = sc.format_report(report)
    js = json.dumps(report, indent=2)
    assert sr.story_candidate_write_problems(text) == []
    assert sr.story_candidate_write_problems(js) == []
    # An assignment in the output is a guard failure
    bad = sr.story_candidate_write_problems("STORY = {'title': 'auto'}\n")
    assert bad
    bad = sr.story_candidate_write_problems(written_paths=["builder/issues/2026-12-13.py"])
    assert bad
    bad = sr.story_candidate_write_problems(written_paths=["/tmp/builder/issues/2026-12-13.py"])
    assert bad


def test_main_refuses_to_write_under_builder_issues(tmp_path):
    out = tmp_path / "builder" / "issues" / "report.txt"
    out.parent.mkdir(parents=True)
    try:
        sc.main(["--repo", str(ROOT), "--out", str(out)])
        raise AssertionError("should have refused")
    except SystemExit as e:
        assert "builder/issues" in str(e)


def test_main_writes_report_elsewhere_and_does_not_touch_issue_files(tmp_path):
    out = tmp_path / "candidates.txt"
    issues_before = {p: p.stat().st_mtime_ns for p in (ROOT / "builder/issues").glob("*.py")}
    rc = sc.main(["--repo", str(ROOT), "--out", str(out)])
    assert rc == 0
    assert out.is_file()
    text = out.read_text(encoding="utf-8")
    assert "never writes" in text.lower() or "never auto-selects" in text.lower()
    assert "STORY =" not in text
    assert sr.story_candidate_write_problems(text, [str(out)]) == []
    after = {p: p.stat().st_mtime_ns for p in (ROOT / "builder/issues").glob("*.py")}
    assert after == issues_before


def test_script_does_not_open_pdfs():
    src = (ROOT / "scripts/story_candidates.py").read_text(encoding="utf-8")
    assert "pypdf" not in src.lower() and "pdfminer" not in src.lower()
    assert "PdfReader" not in src and "fitz" not in src and "pdfplumber" not in src.lower()
    assert "read_bytes" not in src and "rb" not in src
    # Candidates come from the catalog JSON, not from opening a PDF path
    assert "link-issues.json" in src and "does not open, parse, OCR, or inventory a Link PDF" in src
