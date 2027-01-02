"""R194: one rule number is defined once (row, explain.py key, run_checks label, module constant)."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def _write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_current_tree_has_no_duplicates():
    assert sr.duplicate_rule_problems(ROOT) == []


def test_recorded_template_counts_match_run_checks():
    groups = sr._r194_label_groups(ROOT / "builder" / "core" / "run_checks.py")
    multi = {label: len(temps) for label, temps in groups.items() if len(temps) > 1}
    assert multi == sr.R194_ONE_RULE_TEMPLATES


def test_rule_row_records_the_premerge_step_and_approval():
    row = next(line for line in (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8").splitlines() if line.startswith("| R194 |"))
    assert 'voice call: "Yeah, for sure."' in row
    assert "Dec 18, 2026" in row
    assert "local draft branch" in row
    assert "uncommitted work" in row
    assert "cannot see uncommitted work" in row
    assert sr.R194_GUARD == "duplicate_rule_problems"


def test_duplicate_style_rows_include_letter_suffixes():
    with TemporaryDirectory() as d:
        root = Path(d)
        _write(root, "STYLE-RULES.md", "\n".join([
            "| R192 | holiday masthead |",
            "| R192b | canceled meetings |",
            "| R192 | poinsettia greeting |",
            "| R192b | chair report |",
            "| R191 | a different rule |",
        ]) + "\n")
        hits = sr.duplicate_rule_problems(root)
    assert any("STYLE-RULES.md duplicate row R192 (lines 1, 3)" in h for h in hits)
    assert any("STYLE-RULES.md duplicate row R192b (lines 2, 4)" in h for h in hits)
    assert not any("R191" in h for h in hits)


def test_distinct_suffix_is_not_a_duplicate():
    with TemporaryDirectory() as d:
        root = Path(d)
        _write(root, "STYLE-RULES.md", "| R192 | one |\n| R192b | two |\n")
        assert sr.duplicate_rule_problems(root) == []


def test_duplicate_explain_keys_are_seen_before_python_collapses_them():
    with TemporaryDirectory() as d:
        root = Path(d)
        _write(root, "builder/core/explain.py",
               'FIX = {\n    "R192": "holiday masthead",\n    "R191": "teaser",\n    "R192": "canceled meetings",\n}\n'
               'L_FAMILY = {\n    "L05b": "one",\n    "L05b": "two",\n}\n')
        hits = sr.duplicate_rule_problems(root)
    assert any("builder/core/explain.py duplicate key 'R192' (lines 2, 4)" in h for h in hits)
    assert any("builder/core/explain.py duplicate key 'L05b' (lines 7, 8)" in h for h in hits)
    # The same id in two different dicts is not one key written twice.
    _write(root, "builder/core/explain.py", 'FIX = {"R192": "a"}\nOTHER = {"R192": "b"}\n')
    assert sr.duplicate_rule_problems(root) == []


def test_different_check_labels_are_duplicates_and_preview_send_is_one_check():
    with TemporaryDirectory() as d:
        root = Path(d)
        _write(root, "builder/core/run_checks.py", "\n".join([
            'L.ok("R192", True, "holiday masthead uses mirrored poinsettias")',
            'L.ok("R192", True, "chair-reported canceled committee meetings stay off the list")',
            'L.ok("R193", True, "preview: gold bar keeps the standard tagline")',
            'L.ok("R193", True, "SEND: gold bar keeps the standard tagline")',
            'for _n, _x in (("preview", page), ("SEND", send)):',
            '    L.ok("R194", True, f"{_n}: one greeting row under the volume row")',
        ]) + "\n")
        hits = sr.duplicate_rule_problems(root)
    assert hits == ["R194: builder/core/run_checks.py duplicate label R192 is used for 2 different checks (lines 1, 2)"]


def test_extra_assertion_on_a_grandfathered_label_is_still_a_duplicate():
    with TemporaryDirectory() as d:
        root = Path(d)
        _write(root, "builder/core/run_checks.py", "\n".join([
            'L.ok("L05b", True, "one meeting per committee")',
            'L.ok("L05b", True, "no meeting listed twice for the same date")',
            'L.ok("L05b", True, "a third check that is not part of this rule")',
        ]) + "\n")
        hits = sr.duplicate_rule_problems(root)
    assert any("duplicate label L05b is used for 3 different checks (lines 1, 2, 3)" in h for h in hits)


def test_duplicate_module_constants_and_ordinary_reassignment():
    with TemporaryDirectory() as d:
        root = Path(d)
        _write(root, "scripts/style_rules.py", "\n".join([
            'R192_FROM = "2026-12-20"',
            'R192_GUARD = "canceled_meetings"',
            'R192b_FROM = "2026-12-20"',
            'R192_FROM = "2026-12-27"',
            'R192_GUARD = "holiday_masthead"',
            'ORDER = ["Meetings"]',
            'ORDER = [h for h in ORDER if h]',
            'R191_FROM = "2026-12-13"',
            'if True:',
            '    R191_FROM = "replaced at import"',
            'def local():',
            '    R193_FROM = "inside a function"',
        ]) + "\n")
        _write(root, "builder/core/other.py", 'R192_FROM = "once in another module"\n')
        hits = sr.duplicate_rule_problems(root)
    assert any("scripts/style_rules.py duplicate constant R192_FROM (lines 1, 4)" in h for h in hits)
    assert any("scripts/style_rules.py duplicate constant R192_GUARD (lines 2, 5)" in h for h in hits)
    assert any("scripts/style_rules.py duplicate constant R191_FROM (lines 8, 10)" in h for h in hits)
    assert not any("R192b_FROM" in h or "ORDER" in h or "R193_FROM" in h or "other.py" in h for h in hits)
