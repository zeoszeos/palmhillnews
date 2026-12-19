"""R191b: an issue-scoped summary_trim.SHORT entry (4th field) applies only to its own issues."""
import importlib, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
ROW = '<div style="font-size:15px;color:#333333;margin-top:3px;">The following people are your candidates for the upcoming 2026 Board election.</div>'
def _trim(issue):
    os.environ["PHNEWS_ISSUE"] = issue
    import summary_trim; importlib.reload(summary_trim)
    return summary_trim.trim(ROW)
def test_dec13_keeps_six_names():
    assert "Charles Silcox" in _trim("2026-12-13")
def test_dec20_skips_dec13_only_entry():
    assert "Philip Bloom" not in _trim("2026-12-20")
