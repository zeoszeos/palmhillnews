#!/usr/bin/env python3
"""R214 (Steven, Dec 26 2026): recurring-activity pages must regenerate from the latest
calendar snapshot and exclude CANCELLED events on all three sorts (by date, name, location)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import style_rules as sr

SAMPLE_EVENTS = [
    {"date": "2027-01-01", "start": "10:15", "name": "Palm Hill Players Rehearsal", "status": "CANCELLED", "recurring": True, "cancelReason": "New Year's Day"},
    {"date": "2027-01-08", "start": "10:15", "name": "Palm Hill Players Rehearsal", "status": "CONFIRMED", "recurring": True},
    {"date": "2027-01-01", "start": "09:00", "name": "Full Body Exercise", "status": "CANCELLED", "recurring": True, "cancelReason": "Holiday"},
]

BY_DATE_WITH_CANCELLED = """
<h2 class="gx-h">Friday, January 1, 2027<span class="n">(2)</span></h2>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">10:15 AM · Palm Hill Players Rehearsal</div><div class="ph-row-loc">North Clubhouse</div></div></div>
<h2 class="gx-h">Friday, January 8, 2027<span class="n">(1)</span></h2>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">10:15 AM · Palm Hill Players Rehearsal</div><div class="ph-row-loc">North Clubhouse</div></div></div>
"""

BY_NAME_WITH_CANCELLED = """
<h2 class="gx-h">Palm Hill Players Rehearsal<span class="n">(2)</span></h2>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">Friday, Jan 1, 2027 • 10:15 AM</div><div class="ph-row-loc">North Clubhouse</div></div></div>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">Friday, Jan 8, 2027 • 10:15 AM</div><div class="ph-row-loc">North Clubhouse</div></div></div>
"""

BY_LOC_WITH_CANCELLED = """
<h2 class="gx-h">North Clubhouse<span class="n">(2)</span></h2>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">Palm Hill Players Rehearsal</div><div class="ph-row-loc">Friday, Jan 1, 2027 • 10:15 AM</div></div></div>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">Palm Hill Players Rehearsal</div><div class="ph-row-loc">Friday, Jan 8, 2027 • 10:15 AM</div></div></div>
"""

BY_DATE_CLEAN = """
<h2 class="gx-h">Friday, January 8, 2027<span class="n">(1)</span></h2>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">10:15 AM · Palm Hill Players Rehearsal</div><div class="ph-row-loc">North Clubhouse</div></div></div>
"""

BY_NAME_CLEAN = """
<h2 class="gx-h">Palm Hill Players Rehearsal<span class="n">(1)</span></h2>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">Friday, Jan 8, 2027 • 10:15 AM</div><div class="ph-row-loc">North Clubhouse</div></div></div>
"""

BY_LOC_CLEAN = """
<h2 class="gx-h">North Clubhouse<span class="n">(1)</span></h2>
<div class="ph-row"><div class="ph-row-line"><div class="ph-row-title">Palm Hill Players Rehearsal</div><div class="ph-row-loc">Friday, Jan 8, 2027 • 10:15 AM</div></div></div>
"""


def test_r214_flags_cancelled_on_all_three_sorts(tmp_path):
    (tmp_path / "2026-12-27-recurring-activities-by-date.html").write_text(BY_DATE_WITH_CANCELLED, encoding="utf-8")
    (tmp_path / "2026-12-27-recurring-activities-by-name.html").write_text(BY_NAME_WITH_CANCELLED, encoding="utf-8")
    (tmp_path / "2026-12-27-recurring-activities-by-location.html").write_text(BY_LOC_WITH_CANCELLED, encoding="utf-8")
    hits = sr.cancelled_recurring_problems("2026-12-27", SAMPLE_EVENTS, tmp_path, ("2026-12-27", "2027-01-25"))
    assert len(hits) == 3, hits
    assert any("by-date.html" in h for h in hits)
    assert any("by-name.html" in h for h in hits)
    assert any("by-location.html" in h for h in hits)


def test_r214_passes_when_cancelled_excluded(tmp_path):
    (tmp_path / "2026-12-27-recurring-activities-by-date.html").write_text(BY_DATE_CLEAN, encoding="utf-8")
    (tmp_path / "2026-12-27-recurring-activities-by-name.html").write_text(BY_NAME_CLEAN, encoding="utf-8")
    (tmp_path / "2026-12-27-recurring-activities-by-location.html").write_text(BY_LOC_CLEAN, encoding="utf-8")
    hits = sr.cancelled_recurring_problems("2026-12-27", SAMPLE_EVENTS, tmp_path, ("2026-12-27", "2027-01-25"))
    assert hits == [], hits


def test_dec27_recurring_pages_exclude_jan1_cancelled_rehearsal():
    pages = ROOT / "pages"
    if not (pages / "2026-12-27-recurring-activities-by-date.html").exists():
        return
    hits = sr.cancelled_recurring_problems("2026-12-27", SAMPLE_EVENTS, pages, ("2026-12-27", "2027-01-25"))
    assert hits == [], hits
