"""STYLE-RULES R70 (Steven, Oct 24 2026 9:56 PM): the live preview page and the SEND (emailed proof) copy carry the SAME
"Calendar check" footer line and the same masthead time. Root cause it guards: the repo preview
(pages/previews/<issue>/PHNEWS-<issue>-preview.html) was a hand-synced copy, left at an earlier build's stamp after the
SEND was rebuilt. The builder now syncs it (sync()), and check() fails on any mismatch.
R115 (Steven Nov 7 2026): that sync used to copy the R96 local review file unchanged. The review file's page links are
sibling filenames so they open from disk. The live preview sits at pages/previews/<issue>/, so those hrefs 404.
From 2026-11-01, sync() writes absolute https://palmhillnews.vercel.app/pages/... links (same as SEND) and check()
fails if any same-folder or archive/ relative .html href remains. Oct 25 and earlier stay a byte copy.
R115b (Steven Nov 12 2026): the November 1 live preview still had those relative hrefs after R115 landed, because
check() only looked at the issue passed to it (November 8). check() now scans every dated live preview from
2026-11-01 on, and fails if a relative page/archive href remains or an absolute /pages/ target is missing on disk.
Usage: python scripts/check_preview_send_stamp.py --issue 2026-10-25 [--root DIR] [--repo DIR]"""
import argparse, json, re, shutil, sys
from pathlib import Path
CAL = re.compile(r'<p class="ph-cal-check"[^>]*>([^<]*)</p>')
MAST = re.compile(r'white-space:nowrap;">(\d{1,2}:\d{2} [AP]M)</span>')
# R115: issues that publish the nested pages/previews/<issue>/ copy. Oct 25 and earlier stay a byte copy (acceptance_oct25).
ABSOLUTE_FROM = "2026-11-01"
PAGE = "https://palmhillnews.vercel.app/pages/"
_REL_PAGE = re.compile(r'href="(?!https?:|//|mailto:|tel:|#)([^"]*?\.(?:html|pdf)[^"]*)"')
_SCRIPT = re.compile(r"(<script\b[^>]*>.*?</script>)", re.I | re.S)

def _outside_script(html):
    return [p for p in _SCRIPT.split(html) if p[:7].lower() != "<script"]

def relative_page_hrefs(html):
    """R115: .html and .pdf hrefs with no scheme (sibling names, archive/..., other relative paths). They 404 from
    pages/previews/<issue>/. tel:, mailto:, #, and absolute http(s) are not included. Script text is ignored."""
    return [h for part in _outside_script(html) for h in _REL_PAGE.findall(part)]

def absolutize_live_preview(html):
    """R115: restore R96 sibling and archive/ page hrefs to PAGE + path. Idempotent. Does not add or remove script.
    Leaves tel:, mailto:, fragments, external https, and already-absolute links unchanged. Local review files are
    not passed here; sync() applies this only to the repo preview, and only when issue >= ABSOLUTE_FROM."""
    def repl_region(region):
        def repl(m):
            url = m.group(1)
            if url.startswith("/pages/"): url = url[len("/pages/"):]
            elif url.startswith("/"): return m.group(0)
            return 'href="' + PAGE + url + '"'
        return _REL_PAGE.sub(repl, region)
    return "".join(p if p[:7].lower() == "<script" else repl_region(p) for p in _SCRIPT.split(html))

def live_preview_files(repo):
    """Dated pages/previews/<YYYY-MM-DD>/PHNEWS-<YYYY-MM-DD>-preview.html files. Skips folders like listen-player."""
    root = Path(repo) / "pages/previews"
    if not root.is_dir():
        return []
    found = []
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.name):
            continue
        prev = d / f"PHNEWS-{d.name}-preview.html"
        if prev.is_file():
            found.append((d.name, prev))
    return found

def _rel_to_repo(path, repo):
    try:
        return Path(path).resolve().relative_to(Path(repo).resolve()).as_posix()
    except ValueError:
        return str(path)

def _redirect_served_paths(repo):
    """Paths under /pages/ that vercel.json serves through an exact-source redirect (R15/R29: the big Link PDFs are hosted outside the
    deploy tree, e.g. /pages/archive/link/Link-2026-12.pdf -> jsDelivr / the link-pdfs release). R157 links the December Link this way."""
    try:
        vj = json.loads((Path(repo) / "vercel.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    return {r["source"][len("/pages/"):] for r in vj.get("redirects", []) if r.get("source", "").startswith("/pages/") and ":" not in r["source"] and "*" not in r["source"]}

def missing_page_targets(html, repo):
    """Absolute PAGE hrefs whose path (query/fragment stripped) is neither a file under repo/pages/ nor an exact vercel.json redirect source."""
    missing, seen = [], set()
    served = _redirect_served_paths(repo)
    for part in _outside_script(html):
        for url in re.findall(r'href="' + re.escape(PAGE) + r'([^"]+)"', part):
            path = url.split("?", 1)[0].split("#", 1)[0]
            if path in seen:
                continue
            seen.add(path)
            if not (Path(repo) / "pages" / path).is_file() and path not in served:
                missing.append(url)
    return missing

def check_live_preview_hrefs(repo):
    """R115/R115b: every live preview from ABSOLUTE_FROM on has only absolute page/archive hrefs,
    and each of those hrefs exists under pages/. Previews dated earlier are left as byte copies."""
    fails = []
    repo = Path(repo)
    for issue, path in live_preview_files(repo):
        if issue < ABSOLUTE_FROM:
            continue
        html = path.read_text(encoding="utf-8")
        shown = _rel_to_repo(path, repo)
        bad = relative_page_hrefs(html)
        if bad:
            fails.append(
                f"R115: live preview {shown} has {len(bad)} relative page href(s) that 404 under /pages/previews/{issue}/ (e.g. {bad[0]})"
            )
        missing = missing_page_targets(html, repo)
        if missing:
            fails.append(
                f"R115: live preview {shown} has {len(missing)} page href(s) with no file under pages/ (e.g. {missing[0]})"
            )
    return fails

def stamps(html):
    c, m = CAL.findall(html), MAST.findall(html)
    assert len(c) == 1, f"R70: expected 1 Calendar check line, found {len(c)}"
    return c[0], (m[0] if m else None)

def stamp_time(footer, issue):
    """R70d: 'Calendar check - December 4, 9:57 AM' -> datetime (issue year), or None. Content stamp, not file mtime."""
    from datetime import datetime
    m = re.search(r"([A-Z][a-z]+ \d{1,2}), (\d{1,2}:\d{2} [AP]M)", footer or "")
    if not m: return None
    try: return datetime.strptime(f"{str(issue)[:4]} {m.group(1)} {m.group(2)}", "%Y %B %d %I:%M %p")
    except ValueError: return None

def send_is_older(issue, send_html, preview_html):
    """R70d: True when the SEND's Calendar check stamp is strictly EARLIER than the preview's (the SEND is a leftover from
    an earlier build, which the next publish_issue run replaces). Equal, newer, or unreadable stamps are not 'older'."""
    a, b = stamp_time(stamps(send_html)[0], issue), stamp_time(stamps(preview_html)[0], issue)
    return bool(a and b and a < b)

def sync(local_preview, repo, issue):
    dst = Path(repo) / f"pages/previews/{issue}/PHNEWS-{issue}-preview.html"
    dst.parent.mkdir(parents=True, exist_ok=True)   # R70c: first build of a new issue
    if str(issue) < ABSOLUTE_FROM:  # Oct 25 rebuild path: byte copy, including R96 relative hrefs
        shutil.copyfile(local_preview, dst); return dst
    # R115: the local review copy stays relative (R96). The nested live preview gets SEND's absolute page URLs.
    dst.write_text(absolutize_live_preview(Path(local_preview).read_text(encoding="utf-8")), encoding="utf-8")
    return dst

STALE_HINT = "SEND is from an earlier build, re-run publish_issue (python3 scripts/publish_issue.py --issue {i} --root {r} [--dry-run])"

def stale_copy(issue, root, preview_html):
    """R70b (Steven Nov 4 2026 9:06 PM): a rebuild that changes the calendar stamp makes an existing SEND stale. COPY it (never
    delete/move) to PHNEWS-<issue>-SEND.stale-<old stamp>.html so the mismatch is visible; the strict check still fails until
    publish_issue regenerates SEND. Returns the copy path or None."""
    sd = Path(root) / f"PHNEWS-{issue}-SEND.html"
    if not sd.exists(): return None
    s = stamps(sd.read_text(encoding="utf-8")); p = stamps(preview_html)
    if s == p: return None
    tag = re.sub(r"[^A-Za-z0-9]+", "-", s[0].replace("Calendar check", "")).strip("-").lower() or "unknown"
    dst = Path(root) / f"PHNEWS-{issue}-SEND.stale-{tag}.html"
    if not dst.exists(): shutil.copy2(sd, dst)
    return dst

def check(issue, root, repo, build_phase=False):
    """Strict by default (R70/R70b: preview and SEND carry the same stamps; run after publish_issue and in standalone run_checks).
    build_phase=True (R70d) is for the builder's own in-build checks, which run BEFORE publish_issue can regenerate SEND:
    a SEND whose Calendar check stamp is OLDER than this build's preview is the expected leftover, so it is not a failure
    there (stale_copy() has already copied it aside and build_core prints the publish_issue step). A SEND that is newer than,
    or differs from the preview in any other way, still fails in both phases."""
    pv = Path(repo) / f"pages/previews/{issue}/PHNEWS-{issue}-preview.html"; sd = Path(root) / f"PHNEWS-{issue}-SEND.html"
    # R70c (Nov 22 box-only test build, Nov 15 2026): the FIRST build of a new issue runs run_checks before sync() has ever written
    # pages/previews/<issue>/, so this used to crash (FileNotFoundError). Fall back to the work-tree preview this build just wrote
    # (same stamps; sync() copies it right after run_checks) and say so; the live-preview R94 block check runs on the next build.
    first = not pv.exists()
    if first:
        lp = Path(root) / f"PHNEWS-{issue}-preview.html"
        if not lp.exists(): return [f"R70c: no preview for {issue} in the work tree or pages/previews/ (build the issue first)"], (None, None)
        pv = lp
    pt = pv.read_text(encoding="utf-8"); p = stamps(pt); fails = []
    # R115 (Steven Nov 7 2026) / R115b (Steven Nov 12 2026): every dated live preview from Nov 1 on
    # (not only this --issue) must use absolute page URLs, and those URLs must exist under pages/.
    fails.extend(check_live_preview_hrefs(repo))
    # R94 (Steven Oct 30 2026 4:02 PM): from v2_from the live preview carries exactly one in-place Listen block and no other
    # script; the SEND/email copy carries none. Comparisons with SEND ignore only that block (page_listen.strip_inplace).
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import page_listen as pl
    if pl.v2_for(issue) and not first:
        if pt.count("<!-- ph-inplace-listen:start -->") != 1: fails.append("R94: live preview lacks the in-place Listen block")
        if "<script" in pl.strip_inplace(pt).lower(): fails.append("R94: live preview has a script other than the in-place Listen block")
    if not sd.exists(): return fails, p
    st = sd.read_text(encoding="utf-8"); s = stamps(st)
    if "<script" in st.lower(): fails.append("R94/R76c: SEND copy contains <script>")
    if build_phase and (p[0], p[1]) != (s[0], s[1]) and send_is_older(issue, st, pt): return fails, p  # R70d
    if p[0] != s[0]: fails.append(f"R70: preview footer '{p[0]}' != SEND footer '{s[0]}'")
    if p[1] != s[1]: fails.append(f"R70: preview masthead time '{p[1]}' != SEND masthead time '{s[1]}'")
    if fails and any(f.startswith("R70:") for f in fails): fails.append("R70b: " + STALE_HINT.format(i=issue, r=root))
    return fails, p

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--issue", required=True)
    a.add_argument("--root", default="/workspace/phnews-consolidation/oct18"); a.add_argument("--repo", default=str(Path(__file__).resolve().parents[1]))
    a = a.parse_args(); f, p = check(a.issue, a.root, a.repo)
    ok = f"R70 PASS: preview = SEND ({p[0]}; masthead {p[1]})"
    if not any(x.startswith("R115") for x in f): ok += "; R115 PASS: every live preview from 2026-11-01 on has absolute page links that exist under pages/"
    print("\n".join(f) if f else ok); sys.exit(1 if f else 0)
