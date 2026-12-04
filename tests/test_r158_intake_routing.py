"""R158: intake scans gotwicz (public list, primary news) and palmhillblast (committee list); Community Story contributor emails are flagged for Steven and never auto-published."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr


def test_recorded_config_and_written_rule_pass():
    assert sr.intake_routing_problems(ROOT) == [], sr.intake_routing_problems(ROOT)


def test_both_inboxes_are_scanned_and_gotwicz_is_primary():
    assert sr.intake_inboxes_to_scan() == ("gotwicz@gmail.com", "palmhillblast@gmail.com")
    assert sr.intake_primary_inbox() == "gotwicz@gmail.com"
    g, b = sr.INTAKE_INBOXES
    assert g["role"] == "public_distribution" and g["primary_news"] is True
    assert b["role"] == "communications_committee" and b["primary_news"] is False


def test_contributor_emails_route_to_story_and_are_not_auto_published():
    assert sr.intake_route("david.palmhill@gmail.com") == "community_story"
    assert sr.intake_route("David Bates <david.palmhill@gmail.com>") == "community_story"
    assert sr.intake_route("nystory11@gmail.com") == "community_story"
    assert sr.intake_route("noreply@palmhillcountryclub.net") is None
    assert sr.story_contributor_for("nystory11@gmail.com")["name"] == "Carolyn Story"
    assert "Carolyn Hooper" in sr.story_contributor_for("nystory11@gmail.com")["also_known_as"]
    assert sr.story_contributor_for("david.palmhill@gmail.com")["roles"][0] == "Palm Hill Board Vice President"


def test_written_rule_has_the_list_distinction_and_contributor_list():
    rule = sr._r158_rule_text(ROOT)
    for phrase in sr.R158_REQUIRED_PHRASES:
        assert phrase in rule, phrase
    # The written rule and the recorded inbox/contributor config do not name the Dec 2 In Memory resident.
    cfg = sr._json.dumps(list(sr.INTAKE_INBOXES) + list(sr.STORY_CONTRIBUTORS))
    assert "Bryant Jones" not in rule and "Bryant Jones" not in cfg


def test_guard_fails_if_primary_or_contributor_list_is_wrong(monkeypatch=None):
    # The guard reads the live module constants; check the failure branches by calling it
    # against a temporarily swapped tuple, then restore.
    saved = sr.INTAKE_INBOXES
    try:
        sr.INTAKE_INBOXES = (
            {"email": "palmhillblast@gmail.com", "role": "communications_committee", "primary_news": True, "scan": True, "description": "x"},
            {"email": "gotwicz@gmail.com", "role": "public_distribution", "primary_news": False, "scan": True, "description": "x"},
        )
        hits = sr.intake_routing_problems(ROOT)
        assert any("gotwicz@gmail.com (first)" in h or "primary news source must be gotwicz" in h for h in hits)
    finally:
        sr.INTAKE_INBOXES = saved
    saved_c = sr.STORY_CONTRIBUTORS
    try:
        sr.STORY_CONTRIBUTORS = (saved_c[0],)
        hits = sr.intake_routing_problems(ROOT)
        assert any("David Bates and Carolyn Story" in h for h in hits)
    finally:
        sr.STORY_CONTRIBUTORS = saved_c


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
            print("PASS", n)
