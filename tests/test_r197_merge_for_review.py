"""R197: review copies are merged first (index.html stays on the published issue); never send to anyone but Steven
without his strict explicit order. R193 documents the equidistant greeting spacing."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def test_r197_rule_recorded():
    assert sr.review_merge_rule_problems(ROOT) == []
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^\| R197 \|", rules, re.M)) == 1


def test_rule_numbers_unique_in_style_rules():
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    nums = re.findall(r"^\| (R\d+[a-z]?) \|", rules, re.M)
    # R193 appears once in the main table; later rows are amendments keyed by other labels
    for n in ("R193", "R196", "R197"):
        assert nums.count(n) == 1, n


def test_r193_documents_equidistant_spacing():
    rules = (ROOT / "STYLE-RULES.md").read_text(encoding="utf-8")
    row = re.search(r"^\| R193 \|.*$", rules, re.M).group(0)
    assert "padding:5px 16px 5px 16px;" in row
    assert "padding:0px 20px 16px 20px;" in row
    assert "#FBFDF9" in row
    src = (ROOT / "scripts/style_rules.py").read_text(encoding="utf-8")
    assert "background:#FBFDF9;padding:5px 16px 5px 16px;" in src
