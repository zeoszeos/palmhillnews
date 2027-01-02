"""R75 (coding batch 6, Steven Oct 24 2026 10:40 PM "do them all"): plain-English failure messages.
explain(text) -> one extra line for a failed guard/check: WHY it matters and HOW to fix it, keyed by the rule id the
failure message starts with (R-number from STYLE-RULES.md, L-number from the locked checks). Unknown ids fall back to the
rule's own title in STYLE-RULES.md. Adds lines only: pass/fail decisions and counts never change."""
import re
from pathlib import Path
_SR = Path(__file__).resolve().parents[2] / "STYLE-RULES.md"
L_FAMILY = {  # locked checks (run_checks.py / locked_checks.py), by number
    "L01": ("the masthead Vol./No. must match this issue", "set VOL_NO in builder/issues/<date>.py"),
    "L02": ("the masthead date must be this Sunday's date, with the theme's side images and, when themed, a red greeting row under the volume row", "check ISSUE; themes live in style_rules.MASTHEAD_THEMES and apply_masthead_theme"),
    "L03": ("sections must appear in the approved order", "fix the section order (or, for a new approved order, update run_checks ORDER)"),
    "L04": ("private/test items must never reach residents", "remove the listed item from the source data"),
    "L05": ("Meetings rows must match the calendar pull exactly", "re-pull the calendar or fix MTG_EXTRA / MTG_OVERRIDE in the content file"),
    "L06": ("meeting rows keep the approved layout", "rebuild; if it persists, the meetings markup in build_core changed"),
    "L07": ("This Week must list exactly the calendar's events for the week", "re-pull the calendar; check AS_RECURRING"),
    "L08": ("Upcoming/Next Week must list exactly the calendar's events in its window", "re-pull the calendar; Next Week (R92) label is derived from ISSUE; older issues set UPCOMING_LABEL_EXPECTED"),
    "R92b": ("See the All Events List link must be the first row of This Week and Next Week", "NEXT_WEEK_SECTION puts _ae_link() before the rows in build_core.py"),
    "R92": ("Events - Next Week sits directly under Events - This Week and covers only issue day +7..+13", "set NEXT_WEEK_SECTION = True in the content file; never type the range"),
    "L09": ("recurring activities must not appear as one-off events", "keep TREAT_AS_RECURRING and AS_RECURRING the same"),
    "L10": ("event rows keep the approved layout", "rebuild; check the event markup"),
    "L11": ("Community Notices must be exactly the approved list, in order", "fix NOTICES in the content file, or (once Steven approves) LOCKED NOTICES_EXPECTED"),
    "L12": ("the Board President section must keep its links, Listen and Source", "check the seed's President block"),
    "L13": ("Chair Reports must be exactly the approved reports and intros", "fix CHAIR_REPORTS, or (once approved) LOCKED CHAIR_EXPECTED"),
    "L14": ("chair report dates must show (3-letter months)", "fix CHAIR_DATES_EXPECTED / the report dates in the content file"),
    "L15": ("each chair report needs exactly one Listen", "check CHAIR_REPORTS listen pages"),
    "L16": ("each chair report needs Read Full Report and the archives link", "check CHAIR_REPORTS pages"),
    "L17": ("Recurring must show this week's window and its 3 pages", "run builder/core/recurring.py + recurring_grouped.py for this issue"),
    "L30": ("titles must use full month names", "spell the month out in the item title"),
    "L31": ("no links to an older issue's preview/recurring pages", "rebuild from the current content file"),
}
FIX = {  # R-rules with a specific fix line (others: rule title from STYLE-RULES.md)
    "R156": "fix PRESIDENT in builder/issues/2026-12-06.py (page, listen, archive, teaser_fragments verbatim from the archived message page, <= 135 characters) and rebuild; never hand-edit the HTML",
    "R157": "fix PRESIDENT[\"reprint\"] in builder/issues/2026-12-06.py (label, link_text, link_url, approved), the archive-items.json also_in entry, then rebuild with scripts/build_archive.js and builder/build_issue.py; never hand-edit the HTML",
    "R166": "put the Oct 19 holiday card reprint first in Community Notices with title 'Must drop off your holiday cards by Friday, December 18th' and both deadlines Friday, December 18th; Recycling is second (Bender reminder removed, R171); card is title + More only (R170); rebuild, never hand-edit HTML",
"R167": "add the letter in the issue content file LETTERS and rebuild so the Letters section sits immediately before the Residents Reference Guide; do not put it in Community Notices",
"R168": "split the email body into one builder block per source paragraph (notice_page.py); do not hand-edit HTML; archived pages stay as sent",
    "R169": "in chair_cards() use font-size:15px like other item bodies, not 17px/1.45; rebuild, never hand-edit HTML",
    "R170": "set NOTICE_TITLE_ONLY for the holiday card notice so the card is title + More only; keep the full page body; rebuild",
    "R171": "remove Christmas Greeting Reminder from NOTICES / NOTICES_EXPECTED; leave its Vercel page file in place; rebuild",
    "R172": "set PRESIDENT reprint lead_only so the main page shows the first archived paragraph plus Read Full Message and Archives; rebuild",
    "R173": "set R173_BULLETS and the New trash collection schedule heading in apply_reference_trash; drop Starting December 1st and conflicting Sanitation hours; rebuild",
    "R174": "every Listen link must be the article's own page URL with ?listen=1 (apply_listen_links in build_core); scripts/listen_inplace.html must not load an iframe or speak; rebuild, never hand-edit HTML",
    "R175": "set EVENT_TIME_OVERRIDE for Free Golf Lessons 2026-12-06 to 14:30 in builder/issues/2026-12-06.py; rebuild",
    "R176": "set reprint[headline] to the bold Palm Hill's Land Purchase Initiative line in apply_president_reprint (r176_headline_html); rebuild, never hand-edit HTML",
    "R177": "move Fireside Chat to the end of NOTICES, set LETTERS = [], rebuild; do not create a standalone section",
    "R178": "set STORY thumbnail (Wheel of Fortune photo, 90-110px, absolute URL, alt text) and rebuild; keep both photos on the article page",
    "R179": 'set CHAIR_ARCHIVE_ONLY = ["Golf Advisory Committee"] and LOCKED CHAIR_EXPECTED = {} so chair_cards omits the title line and the placeholder; keep the heading and one Committee Report Archives link; leave the report page in place and do not edit the archive page; rebuild, never hand-edit HTML',
    "R180": "after apply_president_summary, move the From the Board President section to immediately after Committee Chair Reports (move_section_after); update run_checks ORDER; rebuild, never hand-edit HTML",
    "R181": "wrap the trash box title in apply_trash_title_link with the absolute palm-hill-trash-recycling.html URL, same text style; rebuild, never hand-edit HTML",
    "R182": "after LINKS_SEVEN, drop the Palm Hill Trash/Recycling bullet from Helpful Webpages (it is the R181 title link); expect 6 links from Dec 6; rebuild",
    "R183": "drop 'clear bags required' from R173_BULLETS; rebuild, never hand-edit HTML",
    "R184": "set R173_BULLETS to the exact sentence 'Collection hours are from 8 AM to 4 PM.' once, drop the bags-out-by-8 line, keep the Debris/brush call number; rebuild",
    "R185": "record the two-stage proof procedure in config/proof_send.json (MyNetWire proof_send to palmhillblast only; Gmail proof_forward to Susan To and Tony/Chuck/Jean/Gail/Lisa/Teri Cc, exact opening note, explicit Steven OK); do not change issue HTML",
    "R186": "set FIRST_NOTICE and the first NOTICES row to HOPH_TITLE with Tony's deadline date line and resident-facing paragraph; link More to the HOPH copy page; do not publish the Hi Steve cover note; rebuild, never hand-edit HTML",
    "R187": "add the Mahjong cancellation as a Community Notice after HOPH and Holiday Cruisers, using Pat Bufford's wording and the Returns date line; rebuild, never hand-edit HTML",
    "R191": "keep each R191_LINE_EXEMPT entry to one issue + one title, max_lines <= 4, with Steven's approval; keep the R190/R191 rows in STYLE-RULES.md; never raise the global 3-line cap",
    "R193": "set the issue's theme in style_rules.MASTHEAD_THEMES (from/through and/or issues, side images, greeting text, optional greeting_color); the gold bar stays the standard tagline and the greeting is a red row under the volume row; build_core and publish_issue call apply_masthead_theme; Dec 13 and earlier stay unchanged",
    "R194": "give the new or renumbered rule its own unused id: one STYLE-RULES.md row, one explain.py key, one run_checks label per check, and one module-level R###_ constant assignment. Before merging, compare that id with the current week's local draft branch and any uncommitted work",
    "R189": "add or restore the R189 proof-timing row in STYLE-RULES.md (Friday evening proof after the main build; Saturday stays the content deadline; short update email to Susan drafted for Steven's OK for late items)",
    "R188": "add the Holiday Cruisers notice as the second Community Notice, title without Monday morning, date line in Tony's wording, teaser without the phone, tel: link on the copy page; rebuild, never hand-edit HTML",
"R161": "comment out (do not delete) any code that reads or applies PH Newsletter Gmail labels and add the R161 retirement comment; emails are identified by sender per R158; do not change issue content or HTML; the gotwicz exclusion folder is a separate open item the builder does not check",

    "R159": "when STORY is empty the Community Stories section must be fully hidden (no header, no placeholder); when STORY is set, the section must show a row with More →, Listen and a date line. Do not use STORY_OMIT_APPROVED as a gate. Never hand-edit the HTML",
    "R160": "run scripts/story_candidates.py for the Friday candidate list; it must not write STORY or any issue file. Present the list to Steven; only his pick goes into the content file",

    "R158": "restore INTAKE_INBOXES and STORY_CONTRIBUTORS in scripts/style_rules.py and the R158 row in STYLE-RULES.md (gotwicz is the public-list primary news source; palmhillblast is the committee/blast address; both scanned; contributor emails are flagged for Steven, never auto-published); no newsletter content change",
    "R88": "set DYK_NEW_JSON items (title_display, verbatim teaser, preview_page) and rerun builder/nov1/stage_nov1_content.py + the build",
    "R89": "set DYK_CARRY_PREVIOUS = False and DYK_NEW_JSON in the content file; never delete the previous items' pages or archive rows",
"R131": "set SPK in build_core.py to style_rules.LISTEN_ICON_URL (48px PNG in public/assets/images/phnews/v4/); rebuild",
"R132": "run style_rules.fix_masthead_single_paint after fix_masthead_seams in build_core.py and publish_issue.py; never hand-edit the HTML",
"R133": "fix the notice's text in builder/issues/<date>.py (ROUTE_* / WM_COPIES): Palm Hill = 1800 Seminole Boulevard, Largo, Florida 33778, Office (727) 581-8729; verify OCR'd image text against official facts and never transcribe handwritten map labels; rebuild, never hand-edit HTML",
"R133c": "the wrong word is listed in SOURCE_TYPO_FIXES: use Steven's word in the content file and summary_trim.SHORT, then rebuild",
"R134": "ask Steven \"Steve, I did OCR from this email. Does it look okay to you?\"; only after he confirms, set ocr_approved_by_steven=True (who/when in ocr_approved_note) in OCR_ITEMS and rebuild",
    "R140": "set REFERENCE_TRASH_BULLETS in style_rules.py to the minimal Starting December 1st list, run apply_reference_trash in the builder, and rebuild; never hand-edit the HTML",
    "R141": "add the valet-trash Community Notice in the issue content file (WM_COPIES + NOTICES) with the required source sentences on the copy page, then rebuild; never invent copy or hand-edit the HTML",
    "R143": "if the dated event is on Tony's club calendar, drop it from Community Notices (keep the notice page and link it from the calendar row); if it is not on the calendar, leave the notice; list a previously approved dual listing in R143_KEEP_AS_NOTICE only when Steven has said to keep it; rebuild, never hand-edit the HTML",
    "R144": "record the addition in NOTICE_TEASER_ADDITIONS (intact source sentence, Steven's wording, who/when); put it on the main-page teaser only; do not rewrite the source sentence or the source notice page body; for Nov 29 keep exactly the seven approved Community Notices; rebuild, never hand-edit the HTML",
    "R145": "record the Steven-picked tile in the story data main_photo (src, size, alt, which tile, crop, who/when); crop it from the original collage into a new asset; put that single photo on the main-page Community Stories card; leave the full cover collage on the story and Listen pages; rebuild, never hand-edit the HTML",
    "R148": "put only the start time on the Community Notice date line (no end time or range) unless the title is in NOTICE_EVENT_END_TIMES_APPROVED; a contact deadline in the body may keep source wording such as around 10am; rebuild, never hand-edit the HTML",
    "R149": "before sending a review or test copy, run scripts/check_send_live_images.py on the SEND; every <img> must return HTTP 200 with an image content-type from the live site (not a preview deployment); do not send if any image fails, or Gmail may cache the failure",
    "R150": "use the club calendar location (standing display map, e.g. North Main Hall -> North Clubhouse); do not replace it with a conflicting email or verbal name unless the event is on LOCATION_CALENDAR_OVERRIDE_APPROVED; rebuild, never hand-edit the HTML",
"R130": "drop the repeat from NOTICES / NOTICES_EXPECTED or add it to NOTICES_KEEP_FROM_PREVIOUS; never delete the notice page or archive row",
    "R90": "set source_line ('Source: <kind> email \"<subject>\" from <sender>, <Mon D, YYYY>.') on the DYK_NEW_JSON item and rerun builder/nov1/stage_nov1_content.py",
    "R91": "DYK_REPRISE items: title = live page heading, text_html = the content constant printed then, href = the existing live page; parked pages must be git rm'd and their archive rows removed (copy kept on the parked branch)",
    "R18b": "cut the teaser to its first source sentence(s); never reword",
    "R21": "add an EVENT_PAGE / EVENT_LINK entry for the event in the content file (or Steven drops the detail)",
    "R42": "one source email = one notice: merge the split notice or add the missing section",
    "R56": "list the matched event's notice in Community Notices (NOTICES) or remove the match",
    "R60": "shorten the item so its summary is at most 3 lines at 390/660 px (cut, never reword)",
    "R60b": "set HOLIDAY_TITLE / HOLIDAY_SOURCE_LABEL / HOLIDAY_PAGE in the content file to the approved wording",
    "R60c": "set ICE_TITLE / ICE_SOURCE_LABEL / ICE_PAGE and keep the ice notice 3rd in NOTICES",
    "R77": "put the chair's wording in block by block, drop the meeting date from the title, and list one card per committee",
    "R78": "from Nov 1 the Meetings header carries no date range: set MEETINGS_SHOW_RANGE = False in the content file (Oct 25 keeps True)",
    "R79": "run recurring.py + recurring_grouped.py for the issue (writes the three All Events pages); keep ALL_EVENTS_LINK_TEXT / ALL_EVENTS_NOTE as Steven wrote them",
    "R80": "All Events rows get Source lines from recurring.py (rsrc + EVENT_EXTRA_SRC); map a Webmaster notice to an event in EVENT_EXTRA_SRC, then rerun recurring.py + recurring_grouped.py",
    "R81": "Helpful Webpages has 7 links from Nov 1 (LINKS_SEVEN); rebuild videos.html (node scripts/build_archive.js) and palm-hill-link.html (python3 scripts/build_link_archive.py)",
    "R86": "run python3 scripts/meeting_conflict_report.py --issue <date>; from Nov 1 (released Oct 27) the content file has no MTG_OVERRIDE, so no row may say CONFLICT-OVERRIDDEN-BY-RULE; Finance and P&E must be listed as agenda-differs only; the -tony.txt file's first line must be exactly 'Subject: Calendar Conflicts Report' (TONY_SUBJECT); the Tony table has a Mismatch reason column and Palm Hill recurring / RPM recurring columns (On/Off) (Steven Oct 27 11:40 PM); RPM is reference only to spot dates missing from the calendar (never overrides; RPM day differences on calendar dates are not counted); known agenda typos go in meeting-conflict-sources.json as \"typo\"",
    "R87": "from Nov 1 set MEETINGS_ALL_IN_WINDOW = True and MTG_OVERRIDE = {}; the Meetings rows must be every CONFIRMED calendar committee/board meeting in the 0-30 day window, each once (Finance = calendar Mon Nov 16 10:00 AM)",
    "R85": "a phone number is printed without a tel: link (or the link digits differ); the builder wraps them via scripts/tel_links.py -- rebuild; a 7-digit number needs Steven to confirm the area code",
    "R84": "the story data needs photo{src (absolute palmhillnews URL), w, h, alt, caption} with the file under public/assets; rerun stage_nov1_content.py --story-only and build_archive.js",
    "R83": "the Community Story needs its data JSON + stage_nov1_content.py pages (python3 builder/nov1/stage_nov1_content.py --story-only); credit line exactly 'First published in the Palm Hill Link, <Month YYYY>' after </article>; remove any test/review/dry-run wording",
    "R82": "a calendar-only event needs EVENT_DETAIL + EVENT_LINK + EVENT_PAGE from the calendar listing (names verbatim)",
    "R62": "fix the date/time in MEETING_ROW_CHECKS or MTG_OVERRIDE (agenda/report date beats the calendar)",
    "R62b": "fix the Finance row in MTG_OVERRIDE / MEETING_ROW_CHECKS",
    "R62c": "each MTG_OVERRIDE must cite its agenda/report page and wording (MTG_OVERRIDE_SOURCE)",
    "R64": "read the failed checks listed above; fix the content file, or update LOCKED once Steven approves new content",
    "R71": "content files hold data only; logic goes in builder/core/",
    "R71b": "move the listed text from builder/core/ into builder/issues/<date>.py",
    "R115": "pages/previews/<issue>/ must use absolute https://palmhillnews.vercel.app/pages/... links (R70 sync calls absolutize_live_preview). The local review copy stays relative",
    "R116": "scripts/listen_inplace.html: Stop (ph-playing / the saved label) is the same control as Listen, so a second tap does not follow a dedicated listen-*.html href",
    "R117": "the ph-ae-top cell in both Events sections needs background and bgcolor #EAF4E4 (build_core.py _ae_link)",
    "R118": "the Nov 8 EMAIL for SUNSHINE DIRECTORS main card must keep the printed sentence through the semicolon and then 'Email address: Sunshineinpalmhill@gmail.com' as plain text (no mailto:). Set that teaser in builder/nov8/data/dyk-sunshine-directors.json and rebuild; do not cut it back to the semicolon",
    "R119": "scripts/page_listen_v2.html: on iPhone/iPad show Tap to listen immediately and do not treat a blocked auto-start as already playing. Listen stops only after speech has started (playing && started). Desktop still calls start(true) on load. Regenerate inlined listen pages from that shared script",
    "R120": "November 8 has no newer monthly shareholders report, so the September 30 card must not be on that main page. Hide the shareholders section in the issue HIDE_SECTIONS. Do not delete pages/2026-09-30-shareholders-report.html or its archive row. The guard is style_rules.sep30_shareholders_main_problem",
    "R121": "a calendar row whose visible title is only the word Reserved (any case; surrounding space or punctuation ignored) is a placeholder, not an event. style_rules.reserved_only_name drops it in build_core.ok and recurring.py before render. Do not drop a longer title that merely contains the word. The guard is style_rules.reserved_only_hits",
    "R104b": "when no chair report is inside the 30-day window, keep the Committee Chair Reports heading and the one line 'No reports this week.' plus the Committee Report Archives link; do not hide the section. A fresh report inside the window replaces the placeholder. The guard is style_rules.chair_empty_section_problem",
    "R122": "Tony's Palm Hill club calendar (data/cal-*.json) is the source of truth and always supersedes the RPM calendar. Do not print an RPM date, or set MTG_OVERRIDE / MTG_NOTE from RPM, that conflicts with the club calendar feed. The guard is style_rules.club_calendar_supersedes_rpm_problems",
    "R72": "copy the PDF into the work tree and give its relative path in the content file",
    "R73": "get the missing source (copy, never move) or drop the item -- never invent it",
    "R126": "a DYK or notice body printed the same substantial paragraph twice; use style_rules.rules_dyk_r126_parts so the official rule appears once, after a faithful summary intro, and keep any contributor closing note verbatim next to the Rules PDF link",
    "R74": "save a baseline only after Steven approves: scripts/save_visual_baseline.py",
}
_titles = None
def _rule_title(rid):
    global _titles
    if _titles is None:
        _titles = {}
        try:
            for m in re.finditer(r"^\| (R\d+[a-z]?) \| \*\*(.+?)\*\*", _SR.read_text(encoding="utf-8"), re.M): _titles.setdefault(m.group(1), m.group(2))
        except OSError: pass
    return _titles.get(rid) or _titles.get(re.sub(r"[a-z]+$", "", rid))
def explain(text):
    m = re.search(r"\b(R\d+[a-z]?|L\d+)(?=[a-z]?\b|:)", str(text))
    if not m: return "    why/fix: see the message above and STYLE-RULES.md"
    rid = m.group(1)
    if rid.startswith("L"):
        why, fix = L_FAMILY.get(rid[:3], ("a locked format check failed", "see builder/core/locked_checks.py " + rid))
        return f"    why: {why}. fix: {fix}. ({rid})"
    t = _rule_title(rid) or _rule_title(re.sub(r"[a-z]+$", "", rid)) or "see STYLE-RULES.md"
    fix = FIX.get(rid) or FIX.get(re.sub(r"[a-z]+$", "", rid)) or f"follow STYLE-RULES {rid}"
    return f"    why: {rid} -- {t.rstrip(':. ')}. fix: {fix}."
