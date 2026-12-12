"""R189: proof timing rule (Friday evening proof, Saturday content deadline, short update email for late items)."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def test_rule_row_present_and_complete():
    assert sr.proof_timing_rule_problems(ROOT) == []
    assert sr._r189_rule_text(ROOT).startswith("| R189 |")


def test_missing_row_is_flagged():
    with TemporaryDirectory() as d:
        (Path(d) / "STYLE-RULES.md").write_text("| R188 | x |\n", encoding="utf-8")
        assert sr.proof_timing_rule_problems(Path(d))


def test_missing_phrase_is_flagged():
    with TemporaryDirectory() as d:
        (Path(d) / "STYLE-RULES.md").write_text("| R189 | Saturday remains the content deadline |\n", encoding="utf-8")
        assert len(sr.proof_timing_rule_problems(Path(d))) == len(sr.R189_REQUIRED_PHRASES) - 1
