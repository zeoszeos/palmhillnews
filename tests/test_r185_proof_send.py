"""R185: MyNetWire proofs go to palmhillblast only; Gmail forward to proofers only with Steven's explicit OK."""
import copy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def _cfg():
    return copy.deepcopy(sr.load_proof_send_config(ROOT))


def test_recorded_config_and_written_rule_pass():
    assert sr.proof_send_target_problems(ROOT) == [], sr.proof_send_target_problems(ROOT)


def test_written_rule_has_required_phrases():
    rule = sr._r185_rule_text(ROOT)
    assert rule.startswith("| R185 |")
    for phrase in sr.R185_REQUIRED_PHRASES:
        assert phrase in rule, phrase


def test_missing_rule_row_is_flagged():
    with TemporaryDirectory() as d:
        root = Path(d)
        (root / "config").mkdir()
        (root / "config" / "proof_send.json").write_text(
            (ROOT / "config" / "proof_send.json").read_text(encoding="utf-8"), encoding="utf-8"
        )
        (root / "STYLE-RULES.md").write_text("| R123 | live links before a review copy |\n", encoding="utf-8")
        hits = sr.proof_send_target_problems(root)
        assert any("missing the R185 written rule" in h for h in hits), hits


def test_mynetwire_extra_recipient_fails():
    cfg = _cfg()
    cfg["proof_send"]["allowed_recipients"] = [
        "palmhillblast@gmail.com",
        "someone@example.com",
    ]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("allowed recipients must be only palmhillblast@gmail.com" in h for h in hits), hits


def test_mynetwire_proofer_address_fails():
    cfg = _cfg()
    cfg["proof_send"]["allowed_recipients"] = ["susantfisher11@aol.com"]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("proofer address susantfisher11@aol.com" in h and "MyNetWire" in h for h in hits), hits


def test_mynetwire_max_count_over_two_fails():
    cfg = _cfg()
    cfg["proof_send"]["max_count"] = 3
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("max_count must be 1 or 2" in h for h in hits), hits


def test_mynetwire_active_all_users_fails():
    hits = sr.proof_send_target_problems(
        ROOT,
        send={
            **_cfg()["proof_send"],
            "send_to": "Active All Users",
        },
    )
    assert any("Active All Users" in h and "never send" in h for h in hits), hits


def test_forward_susan_not_in_to_fails():
    cfg = _cfg()
    cfg["proof_forward"]["to"] = ["tonysee99@outlook.com"]
    cfg["proof_forward"]["cc"] = [
        "susantfisher11@aol.com",
        "chassilcox@gmail.com",
        "stjmarie73@gmail.com",
    ]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("To must be exactly Susan Fisher" in h or "must be in To" in h for h in hits), hits


def test_forward_missing_proofer_fails():
    cfg = _cfg()
    cfg["proof_forward"]["cc"] = ["tonysee99@outlook.com", "chassilcox@gmail.com"]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("missing proofer" in h and "stjmarie73@gmail.com" in h for h in hits), hits


def test_forward_extra_proofer_fails():
    cfg = _cfg()
    cfg["proof_forward"]["cc"] = list(cfg["proof_forward"]["cc"]) + ["gail@example.com"]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("extra recipient" in h and "gail@example.com" in h for h in hits), hits


def test_forward_wrong_note_fails():
    cfg = _cfg()
    cfg["proof_forward"]["opening_note"] = "Please review this week's newsletter."
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("opening note must be exactly the approved wording" in h for h in hits), hits


def test_forward_old_note_wording_fails():
    cfg = _cfg()
    cfg["proof_forward"]["opening_note"] = sr.R185_OLD_OPENING_NOTE
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("opening note must be exactly the approved wording" in h for h in hits), hits
    assert cfg["proof_forward"]["opening_note"] != sr.R185_OPENING_NOTE


def test_forward_missing_gail_fails():
    cfg = _cfg()
    cfg["proof_forward"]["cc"] = [a for a in cfg["proof_forward"]["cc"] if a != "gstott811@gmail.com"]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("missing proofer" in h and "gstott811@gmail.com" in h for h in hits), hits


def test_forward_missing_lisa_fails():
    cfg = _cfg()
    cfg["proof_forward"]["cc"] = [a for a in cfg["proof_forward"]["cc"] if a != "lisasoslow@gmail.com"]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("missing proofer" in h and "lisasoslow@gmail.com" in h for h in hits), hits


def test_forward_missing_teri_fails():
    cfg = _cfg()
    cfg["proof_forward"]["cc"] = [a for a in cfg["proof_forward"]["cc"] if a != "teri.tranquility@yahoo.com"]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("missing proofer" in h and "teri.tranquility@yahoo.com" in h for h in hits), hits


def test_forward_committee_address_fails():
    cfg = _cfg()
    cfg["proof_forward"]["cc"] = [
        "tonysee99@outlook.com",
        "chassilcox@gmail.com",
        "golfcommittee@palmhillcountryclub.net",
    ]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("committee or role address" in h for h in hits), hits
    assert any("extra recipient" in h or "Cc must be exactly" in h or "missing proofer" in h for h in hits), hits


def test_forward_without_explicit_ok_fails():
    cfg = _cfg()
    cfg["proof_forward"]["requires_explicit_steven_ok"] = False
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("explicit OK" in h for h in hits), hits


def test_forward_calendarpalmhill_role_address_fails():
    cfg = _cfg()
    cfg["proof_forward"]["cc"] = [
        a if a != "teri.tranquility@yahoo.com" else "calendarpalmhill@gmail.com"
        for a in cfg["proof_forward"]["cc"]
    ]
    hits = sr.proof_send_target_problems(ROOT, cfg=cfg)
    assert any("calendarpalmhill@gmail.com" in h and "committee or role address" in h for h in hits), hits
    assert any("missing proofer" in h and "teri.tranquility@yahoo.com" in h for h in hits), hits


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
