"""R61: Fireside Chat Video is its own group, not Board; updated club headings still parse."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import pull_club_videos as P

# Minimal club-page markup: Fireside Chat after Training Videos, plus the Dec 2026 plural headings.
HTML = """
<h3>Board Meeting Videos</h3>
<a href="https://drive.google.com/file/d/1TRCtlllbCWyI48W3J9_PCXLY4Gje1yQr/view?usp=sharing">11/20/2026</a>
<a href="https://www.palmhillcountryclub.net/editor_upload/File/HOPH%20Board%20Minutes/2025_07_17%20Board%20Minutes.pdf">07/17/2025 minutes</a>
<h3>Finance Committee</h3>
<a href="https://drive.google.com/file/d/1Glug0BTEAayBnuq7r_iJb6Jmte-7CwHh/view?usp=sharing">11/16/2026</a>
<h3>Palm Hill Management Resource Team Town Hall Meeting Videos</h3>
<a href="https://drive.google.com/file/d/PHMRT/view?usp=sharing">12/03/2025</a>
<h3>Cable Broker Videos 2023 &amp; 2025</h3>
<a href="https://youtu.be/xLpFcdEYsYk">03/25/2025</a>
<h3>Town Hall “Land Purchase Initiative” Meeting Videos</h3>
<a href="https://drive.google.com/file/d/LAND/view?usp=sharing">04/12/2026</a>
<h3>Training Videos</h3>
<a href="https://drive.google.com/file/d/TRAIN/view?usp=sharing">01/01/2026</a>
<h3>Fireside Chat Video</h3>
<a href="https://drive.google.com/file/d/14GDu13d4Nf-9OFI-Bb4sF_oDTS4pFyjq/view?usp=sharing">12/02/2026</a>
"""


def _by_date(items):
    return {i["date"]: i for i in items}


def test_fireside_chat_is_own_group_not_board():
    items = P.parse(HTML)
    i = _by_date(items)["2026-12-02"]
    assert i["group"] == "fireside-chat"
    assert i["meeting"] == "Fireside Chat"
    assert i["label"] == "12/02/2026"
    assert i["note"] == ""
    assert i["url"].endswith("14GDu13d4Nf-9OFI-Bb4sF_oDTS4pFyjq/view?usp=sharing")
    assert i["group"] != "board"


def test_board_and_finance_dates_keep_their_groups():
    items = _by_date(P.parse(HTML))
    assert items["2026-11-20"]["group"] == "board"
    assert items["2026-11-20"]["meeting"] == ""
    assert items["2026-11-16"]["group"] == "finance"
    assert items["2026-11-16"]["meeting"] == ""


def test_training_videos_are_still_skipped():
    items = P.parse(HTML)
    assert all("TRAIN" not in i["url"] for i in items)


def test_updated_special_meeting_headings_still_map():
    items = _by_date(P.parse(HTML))
    assert items["2025-12-03"]["group"] == "special-meetings"
    assert items["2025-12-03"]["meeting"] == "PHMRT Town Hall"
    assert items["2025-03-25"]["meeting"] == "Cable Broker"
    assert items["2026-04-12"]["meeting"] == "Land Purchase Initiative Town Hall"


def test_dated_minutes_files_are_not_videos():
    items = P.parse(HTML)
    assert all("Minutes" not in i["url"] and "editor_upload" not in i["url"] for i in items)
    assert all(i["date"] != "2025-07-17" for i in items)
