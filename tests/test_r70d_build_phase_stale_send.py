"""R70d (Dec 4 2026): a normal live-calendar rebuild must not fail on the SEND left over from the previous build.
Root cause: the builder's own in-build checks (build_core post-sync R70 check + run_checks R70/R70b) run BEFORE publish_issue
can regenerate SEND, so any rebuild with a newer calendar stamp saw an older SEND and exited 1 (workaround was PHNEWS_CAL_OFFLINE=1
+ PHNEWS_BUILD_STAMP to reproduce the old stamp). Build phase now tolerates an OLDER SEND only; the standalone/final check stays strict."""
import os, sys, tempfile
from pathlib import Path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import check_preview_send_stamp as s

ISSUE = "2026-10-04"   # before the v2 Listen block requirement (R94), so the fixture needs no Listen markup

def page(stamp, mast, extra=""):
    return (f'<span style="white-space:nowrap;">{mast}</span><p class="ph-cal-check" style="x">Calendar check - {stamp}</p>{extra}')

def fixture(preview, send):
    root = Path(tempfile.mkdtemp()); repo = Path(tempfile.mkdtemp())
    (root / f"PHNEWS-{ISSUE}-preview.html").write_text(preview, encoding="utf-8")
    if send is not None: (root / f"PHNEWS-{ISSUE}-SEND.html").write_text(send, encoding="utf-8")
    return root, repo

NEW = page("October 3, 9:57 AM", "9:57 AM")
OLD = page("October 2, 1:11 PM", "1:11 PM")

def test_strict_check_still_fails_on_older_send():
    root, repo = fixture(NEW, OLD)
    fails, _ = s.check(ISSUE, root, repo)
    assert any(f.startswith("R70:") for f in fails) and any(f.startswith("R70b:") for f in fails)

def test_build_phase_accepts_older_send():
    root, repo = fixture(NEW, OLD)
    assert s.check(ISSUE, root, repo, build_phase=True)[0] == []

def test_build_phase_still_fails_on_newer_send():
    root, repo = fixture(OLD, NEW)    # SEND newer than the preview: a real mismatch, never a leftover
    fails, _ = s.check(ISSUE, root, repo, build_phase=True)
    assert any(f.startswith("R70:") for f in fails)

def test_build_phase_still_fails_on_same_footer_different_masthead():
    root, repo = fixture(page("October 3, 9:57 AM", "9:57 AM"), page("October 3, 9:57 AM", "9:58 AM"))
    assert any(f.startswith("R70:") for f in s.check(ISSUE, root, repo, build_phase=True)[0])

def test_build_phase_still_fails_on_script_in_send():
    root, repo = fixture(NEW, page("October 2, 1:11 PM", "1:11 PM", "<script>x</script>"))
    assert any("R94/R76c" in f for f in s.check(ISSUE, root, repo, build_phase=True)[0])

def test_matching_stamps_pass_in_both_phases():
    root, repo = fixture(NEW, NEW)
    assert s.check(ISSUE, root, repo)[0] == [] and s.check(ISSUE, root, repo, build_phase=True)[0] == []

def test_send_is_older_helper():
    assert s.send_is_older(ISSUE, OLD, NEW) and not s.send_is_older(ISSUE, NEW, OLD) and not s.send_is_older(ISSUE, NEW, NEW)
