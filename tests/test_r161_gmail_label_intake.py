"""R161: Gmail label-folder intake is retired; no uncommented code references those labels; emails are identified by sender (R158)."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def test_current_repo_passes():
    assert sr.gmail_label_intake_retired_problems(ROOT) == [], sr.gmail_label_intake_retired_problems(ROOT)


def test_written_rule_has_required_phrases():
    rule = sr._r161_rule_text(ROOT)
    assert rule.startswith("| R161 |")
    for phrase in sr.R161_REQUIRED_PHRASES:
        assert phrase in rule, phrase


def test_uncommented_label_is_flagged():
    hits = sr.r161_hits_in_text('q = "chair-meetings"\n', "sample.py")
    assert any("chair-meetings" in h and "sample.py:1:" in h for h in hits), hits
    hits = sr.r161_hits_in_text("const folder = 'shareholders-weekly';\n", "sample.js")
    assert any("shareholders-weekly" in h for h in hits), hits
    hits = sr.r161_hits_in_text('label = "PH Newsletter/community-notice"\n', "sample.py")
    assert any("PH Newsletter/community-notice" in h for h in hits), hits
    hits = sr.r161_hits_in_text('omit = "phnews-omit"\n', "sample.py")
    assert any("phnews-omit" in h for h in hits), hits
    hits = sr.r161_hits_in_text("q = 'label:\"PH Newsletter\"'\n", "sample.py")
    assert any("label:\"PH Newsletter\"" in h or "PH Newsletter" in h for h in hits), hits


def test_commented_label_is_allowed():
    note = sr.R161_RETIRED_NOTE
    src = (
        f"# {note}\n"
        "# previously: q = 'chair-meetings'\n"
        "# shareholders-weekly = True\n"
        "ok = 1\n"
    )
    assert sr.r161_hits_in_text(src, "sample.py") == []
    js = (
        f"// {note}\n"
        "// label = 'shareholders-monthly'\n"
        "const ok = 1;\n"
    )
    assert sr.r161_hits_in_text(js, "sample.js") == []
    block = "/* shareholders-monthly chair-meetings phnews-omit */\nconst ok = 1;\n"
    assert sr.r161_hits_in_text(block, "sample.js") == []


def test_page_slug_nas_path_and_section_names_not_flagged():
    samples = [
        'page = "pages/2026-09-30-shareholders-report.html"\n',
        'section = "community-notices"\n',
        r'path = r"\\freenas\PH Newsletter\02-Issues"' + "\n",
        'comment = "render the community-notice source-copy page"\n',
        'locked = "pages/2026-10-09-weekly-manager-update.html"\n',
    ]
    for src in samples:
        hits = sr.r161_hits_in_text(src, "sample.py")
        assert hits == [], (src, hits)


def test_missing_rule_row_is_flagged(tmp_path=None):
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as d:
        root = Path(d)
        (root / "STYLE-RULES.md").write_text("| R157 | a president reprint rule |\n", encoding="utf-8")
        hits = sr.gmail_label_intake_retired_problems(root)
        assert any("has no R161 row" in h for h in hits), hits


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
