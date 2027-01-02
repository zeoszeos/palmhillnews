#!/usr/bin/env python3
"""STYLE-RULES R42 (Steven, Oct 17 2026 10:29 PM): one source email = one Community Notice.

SOURCES maps every Community Notice source page (pages/<date>-...-notice.html, the copy of the email as sent) to its
sections. Guard (check_issue): FAIL when
  (a) a source page is linked by more than one Community Notice row (a split email),
  (b) a multi-section source's notice is not titled with the email's own subject,
  (c) a section has none of its key words in the notice teaser and is not listed in approved_omit (Steven's OK only),
  (d) a Community Notice links a source page that is not in SOURCES (add it before the build).
Exception: an Events row that comes from the calendar may also link the same page as its "Webmaster" source
(calendar_row). That row is not a notice and does not count for (a). Info emails like Linda's are never an event source of truth:
event dates/times/rooms come only from the Palm Hill calendar, RPM calendars and agenda emails (event_source_of_truth False).
R47 (Steven, Oct 18 12:23 AM): every Webmaster-sourced notice uses its full-email page (use_existing_page) for More → and
Listen; the short 2026-10-18-notice-*.html pages stay live but are not linked from the issue.
existing_page(title) -> the source page URL when the notice should use it for More / Listen (no new notice page is generated).
Usage: python3 scripts/source_sections.py ISSUE.html [...]   (exit 1 on any failure)"""
import re, sys, html as H
BASE = "https://palmhillnews.vercel.app/pages/"
SOURCES = {
    # Jan 3, 2027 Friday build.
    '2026-12-29-jigsaw-puzzles-notice.html': dict(subject='Jigsaw Puzzles', notice_title='Jigsaw Puzzles', use_existing_page=True, sections=[{'heading': 'Jigsaw Puzzles', 'keys': ['puzzles']}], approved_omit=[]),
    '2026-12-29-golf-information-notice.html': dict(subject='Golf Information', notice_title='Golf Information', use_existing_page=True, sections=[{'heading': 'Golf Adversary Meeting', 'keys': ['Golf Adversary Meeting']}, {'heading': 'Golf Lessons', 'keys': ['Golf Lessons']}], approved_omit=[]),
    '2026-12-29-candidates-night-notice.html': dict(subject='Reminder Candidates Night - January 6th', notice_title='Candidates Night', use_existing_page=True, sections=[{'heading': 'Candidates Night', 'keys': ['Candidates Night'], 'calendar_row': 'Candidates Night'}], approved_omit=[]),
    '2026-12-28-updates-from-linda-keehl-notice.html': dict(subject='Updates from Linda Keehl', notice_title='Updates from Linda Keehl', use_existing_page=True, sections=[{'heading': 'Chili Cook-Off and Feed', 'keys': ['Chili Cook-Off']}, {'heading': 'Celebration of Life- Gary Groom', 'keys': ['Celebration of Life']}, {'heading': 'Super Bowl Party', 'keys': ['Super Bowl Party']}], approved_omit=[]),
    # Dec 27: Tony Ciaramitaro's election series, intro + Part 1 (Dec 24 2026), one source email = one notice.
    "2026-12-24-how-palm-hill-elects-its-board-part-1-notice.html": dict(
        subject="For the e-newsletter: new election series, intro + Part 1",
        notice_title="How Palm Hill Elects Its Board", use_existing_page=True,
        sections=[dict(heading="New series: How Palm Hill Elects Its Board (intro + Part 1 of 3)",
                       keys=["HOPH Board of Directors", "January 20"])], approved_omit=[]),
    # Saturday late items (Steven Dec 19 2026): Candidate Information Sheets, Annual Membership Meeting second notice.
    "2026-12-19-candidate-information-sheets-2027-notice.html": dict(
        subject="Candidate Information Sheets for 2027",
        notice_title="2027 Candidate Information Sheets", use_existing_page=True,
        sections=[dict(heading="Candidate Information Sheets for 2027",
                       keys=["Candidate Information Sheets", "Get to know them"])], approved_omit=[]),
    "2026-12-18-annual-membership-meeting-second-notice.html": dict(
        subject="Notice is given of the Annual Membership Meeting of the HOPH, Inc.",
        notice_title="Annual Membership Meeting (Second Notice)", use_existing_page=True,
        sections=[dict(heading="Annual Membership Meeting January 20, 2027, 1:00 PM, North Clubhouse Recreation Hall",
                       keys=["Annual Membership Meeting", "January 20, 2027"])], approved_omit=[]),
    # Dec 25 2026 Friday build: five notices sent since Dec 20; one source email = one notice.
    "2026-12-23-vantaca-web-portal-access-outside-n-america-notice.html": dict(
        subject="[#XN10110725] Message from Home Owners of Palm Hill, Inc - Vantaca Web Portal Access Outside N. America",
        notice_title="Vantaca Web Portal Access Outside N. America", use_existing_page=True,
        sections=[dict(heading="Vantaca app and web portal inaccessible from outside North America",
                       keys=["outside North America", "traveling abroad"])], approved_omit=[]),
    "2026-12-22-exercise-class-holiday-cancellation-notice.html": dict(
        subject="Exercise Class - Holiday Cancellation",
        notice_title="Exercise Class - Holiday Cancellation", use_existing_page=True,
        sections=[dict(heading="No Exercise Class Dec 25, Dec 29 and Jan 1; classes resume January 5",
                       keys=["December 29th", "January 5, 2027"])], approved_omit=[]),
    "2026-12-22-north-laundry-room-now-open-notice.html": dict(
        subject="[#XN10081927] Message from Home Owners of Palm Hill, Inc - North Laundry Room Now Open",
        notice_title="North Laundry Room Now Open", use_existing_page=True,
        sections=[dict(heading="North Laundry Room open with new equipment",
                       keys=["North Laundry Room", "PayRange App"])], approved_omit=[]),
    "2026-12-21-cornhole-tournament-2-notice.html": dict(
        subject="Cornhole Tournament #2",
        notice_title="Cornhole Tournament #2", use_existing_page=True,
        sections=[dict(heading="January 9 Cornhole sign up sheets and registration time",
                       keys=["January 9, 2027", "11:15"])], approved_omit=[]),
    "2026-12-21-no-intermediate-yoga-notice.html": dict(
        subject="No Intermediate Yoga",
        notice_title="No Intermediate Yoga", use_existing_page=True,
        sections=[dict(heading="No Intermediate Yoga 12/23 or 12/30; class resumes 1/6",
                       keys=["12/30", "1/6 - 8am NCH"])], approved_omit=[]),
    # Dec 20 additions (Steven Dec 18 2026 7:09 PM ET): four new Community Notices; one source email = one notice.
    "2026-12-17-replacement-payment-coupon-booklets-notice.html": dict(
        subject="[#XN9997150] Message from Home Owners of Palm Hill, Inc - Important Update: Replacement Payment Coupon Booklets",
        notice_title="Important Update: Replacement Payment Coupon Booklets", use_existing_page=True,
        sections=[dict(heading="New payment processing lockbox address and replacement coupon booklets",
                       keys=["lockbox", "coupon booklets"])], approved_omit=[]),
    "2026-12-17-north-clubhouse-rooms-closed-notice.html": dict(
        subject="North Clubhouse rooms closed Dec 28 to 30 from 10am-4pm",
        notice_title="North Clubhouse rooms closed", use_existing_page=True,
        sections=[dict(heading="North Main Hall and Pool Room North closed Dec 28–30; Ping Pong canceled Dec 29",
                       keys=["North Main Hall", "Pool Room North", "Ping Pong"])], approved_omit=[]),
    "2026-12-16-2nd-christmas-golf-cart-parade-notice.html": dict(
        subject="2nd Christmas Golf Cart Parade",
        notice_title="2nd Christmas Golf Cart Parade", use_existing_page=True,
        sections=[dict(heading="2nd Christmas Golf Cart Parade on Wednesday, December 23",
                       keys=["December 23", "5:45 PM", "6:00 PM"])], approved_omit=[]),
    "2026-12-14-landscaping-service-delayed-notice.html": dict(
        subject="[#XN9953862] Message from Home Owners of Palm Hill, Inc - Landscaping Service Delayed Due to Weather",
        notice_title="Landscaping Service Delayed Due to Weather", use_existing_page=True,
        sections=[dict(heading="Landscaping service pushed back to December 22 due to weather",
                       keys=["December 22", "mowing schedule"])], approved_omit=[]),
    # Dec 13 draft (Dec 10 2026 review build, pending Steven): two Webmaster emails; one email = one notice.
    # Dec 11 2026 Friday-evening additions: Election Candidates (RPM), Golf Course Closed (Webmaster); one email = one notice.
    "2026-12-11-election-candidates-notice.html": dict(
        subject="[#XN9945971] Message from Home Owners of Palm Hill, Inc - 2027 Election Candidates", notice_title="2027 Election Candidates", use_existing_page=True,
        sections=[dict(heading="Candidates for the upcoming 2026 Board election", keys=["candidates", "Silcox"])], approved_omit=[]),
    "2026-12-11-golf-course-closed-notice.html": dict(
        subject="Golf Course Closed Dec 16 & 17th", notice_title="Golf Course Closed", use_existing_page=True,
        sections=[dict(heading="Golf Course closed Dec 16 4PM to Dec 17 7AM", keys=["closed starting", "Dollar Weed"])], approved_omit=[]),
    "2026-12-06-want-to-be-involved-in-candidates-night-notice.html": dict(
        subject="Want to be involved in Candidates Night?", notice_title="Want to be involved in Candidates Night?", use_existing_page=True,
        sections=[dict(heading="Shareholders invited; a question box in each clubhouse",
                       keys=["Shareholders", "box placed in each clubhouse"]),
                  dict(heading="How questions are used and answered",
                       keys=["bowls", "forwarded to the candidates", "one on one"])],
        approved_omit=["How questions are used and answered"]),
    "2026-12-05-corn-hole-equipment-notice.html": dict(
        subject="Corn Hole Equipment", notice_title="Corn Hole Equipment", use_existing_page=True,
        sections=[dict(heading="Cornhole courts open any time",
                       keys=["cornhole", "behind the tennis courts"]),
                  dict(heading="Equipment in the shed",
                       keys=["3 sets of boards", "shed", "return everything"])],
        approved_omit=["Equipment in the shed"]),
    # R186 (Steven, Dec 5 2026): Tony Ciaramitaro HOPH Board candidate deadline; one email = one notice; cover note not published.
    "2026-12-05-hoph-board-candidate-deadline-notice.html": dict(
        subject="Thinking of Running for the HOPH Board?",
        notice_title="Thinking of Running for the HOPH Board?",
        use_existing_page=True,
        sections=[dict(heading="HOPH Board candidate deadline Friday, December 11, 4:00 PM",
                       keys=["intent to run", "Friday, December 11", "4:00 PM"]),
                  dict(heading="Candidates Night and the election",
                       keys=["Candidates Night", "January 6", "January 20"])],
        # Main-page teaser is the first source sentence (R18); Candidates Night stays on the full-email page.
        approved_omit=["Candidates Night and the election"]),
    # R188 (Steven, Dec 5 2026): Holiday Cruisers luggage drop-off and shuttle volunteers; one email = one notice.
    "2026-12-05-holiday-cruisers-luggage-drop-off-notice.html": dict(
        subject="Holiday Cruisers luggage drop off and shuttle volunteers Monday morning",
        notice_title="Holiday Cruisers luggage drop off and shuttle volunteers",
        use_existing_page=True,
        sections=[dict(heading="Holiday Cruisers luggage drop-off and shuttle volunteers",
                       keys=["Jewell of the Seas", "busses", "Monday morning"])],
        # Main-page teaser is a mid-sentence R18 cut of the first source paragraph; keys stay on the full-email page.
        approved_omit=["Holiday Cruisers luggage drop-off and shuttle volunteers"]),
    # R187 (Steven, Dec 5 2026): Mahjong cancelled for December, Pat Bufford wording; one email = one notice.
    "2026-12-05-mahjong-cancelled-for-december-notice.html": dict(
        subject="Mahjong cancelled for December", notice_title="Mahjong cancelled for December", use_existing_page=True,
        sections=[dict(heading="No Mahjong for December, returns the first Wednesday of January",
                       keys=["no Mahjong", "first Wednesday of January"])], approved_omit=[]),
    # R166 (Steven, Dec 4 2026): Oct 19 holiday card reprint; one email = one notice; deadlines updated to Friday, December 18th.
    "2026-10-19-holiday-card-notice.html": dict(
        subject="Send holiday cards to neighbors, no stamps needed",
        notice_title="Must drop off your holiday cards by Friday, December 18th",
        use_existing_page=True,
        sections=[dict(heading="Holiday Card box and Friday, December 18th drop-off",
                       keys=["Holiday Card box", "Friday, December 18th", "hand-deliver", "Bill Bender, Kate Wesolowski and Mike Okash"])],
        # R170: main-page card is title + More only; those keys stay on the full-email page.
        approved_omit=["Holiday Card box and Friday, December 18th drop-off"]),
    # R167 (Steven, Dec 4 2026): Fireside Chat letter; wording as sent.
    "2026-12-04-fireside-chat-letter.html": dict(
        subject="Fireside Chat", notice_title="Fireside Chat", use_existing_page=True,
        sections=[dict(heading="Fireside Chat letter", keys=["Fireside Chat", "Elroy Bontrager", "land purchase"])],
        # R177: main-page teaser is the opening sentence (as in Letters); the rest stays on the full-email page.
        approved_omit=["Fireside Chat letter"]),
    # R165 (Steven, Dec 4 2026): Bill Bender Holiday Greeting close reminder; one email = one notice.
    "2026-12-04-christmas-greeting-reminder-notice.html": dict(
        subject="Christmas Greeting Reminder", notice_title="Christmas Greeting Reminder", use_existing_page=True,
        sections=[dict(heading="Holiday Greeting program closes 12/18", keys=["Holiday Greeting", "12/18"])], approved_omit=[]),
    # R164 (Friday routine, Dec 4 2026 6:18 PM ET): one email = one notice. Recycling is Webmaster; Election Inspectors is RPM.
    "2026-12-04-recycling-notice.html": dict(
        subject="Recycling", notice_title="Recycling", use_existing_page=True,
        sections=[dict(heading="Recycling saves the community money", keys=["recycle"])], approved_omit=[]),
    "2026-12-04-election-inspectors-notice.html": dict(
        subject="[#XN9869090] Message from Home Owners of Palm Hill, Inc - Election Inspectors", notice_title="Election Inspectors", use_existing_page=True,
        sections=[dict(heading="Election inspectors for the December 30th meeting", keys=["election inspectors"])], approved_omit=[]),
    # Dec 3 2026 12:30 PM ET (Steven "3 comm notice"): David Bates email note (palmhillblast 1a23160b072b712c); one email = one notice.
    "2026-12-01-holiday-guests-and-overnight-parking-notice.html": dict(
        subject="Holiday Guests and Overnight Parking", notice_title="Holiday Guests and Overnight Parking", use_existing_page=True,
        sections=[dict(heading="Holiday guests: no overnight parking in front of the home", keys=["guests", "towed"])], approved_omit=[]),
    # Steven Nov 28 2026: Linda Keehl Webmaster blast (Coffee change reminder); one email = one notice.
    "2026-11-28-south-coffee-and-christmas-breakfast-notice.html": dict(
        subject="Coffee change reminder", notice_title="South Coffee and Christmas Breakfast", use_existing_page=True,
        sections=[dict(heading="South coffee moved to Dec. 1 Christmas Breakfast", keys=["Coffee", "Dec. 1", "power outage"])], approved_omit=[]),
    # Steven Nov 20 2026 6:33 PM ET: RPM Thanksgiving and Spectrum emails (gotwicz) and Webmaster pianist notice, one email = one notice.
    "2026-11-20-holiday-schedule-trash-sanitation-field-notice.html": dict(
        subject="[#XN9638266] Message from Home Owners of Palm Hill, Inc - HOLIDAY SCHEDULE-TRASH & SANITATION FIELD", notice_title="Thanksgiving Holiday Schedule", use_existing_page=True,
        sections=[dict(heading="Thanksgiving holiday schedule", keys=["Thanksgiving Holiday"])], approved_omit=[]),
    "2026-11-20-spectrum-fiber-upgrade-notice.html": dict(
        subject="[#XN9635927] Message from Home Owners of Palm Hill, Inc -", notice_title="Spectrum Fiber Upgrade", use_existing_page=True,
        sections=[dict(heading="Spectrum Fiber upgrade", keys=["Fiber"])], approved_omit=[]),
    "2026-11-19-pianist-needed-for-cantata-ensemble-notice.html": dict(
        subject="Pianist Needed for Cantata Ensemble", notice_title="Pianist Needed for Cantata Ensemble", use_existing_page=True,
        sections=[dict(heading="Pianist needed for Cantata Ensemble", keys=["pianist"])], approved_omit=[]),
    # Steven Nov 20 2026 5:03 PM ET (voice, R141): RPM valet-trash email (gotwicz 1a1eb44bde4f4eee) plus Bob Newport clear-bags note, one Community Notice.
    "2026-11-17-new-valet-trash-service-notice.html": dict(
        subject="[#XN9606941] Message from Home Owners of Palm Hill, Inc - New Valet Trash Service Begins December 2nd", notice_title="New Valet Trash Service", use_existing_page=True,
        sections=[dict(heading="New valet trash service", keys=["Fed Up Trash Valet"])], approved_omit=[]),
    # Steven Nov 12 2026 (voice): Carolyn Story Board piece, moved into Community Notices; More → / Listen open the existing verbatim page.
    "2026-11-carolyn-story-serving-on-the-board.html": dict(
        subject="Serving on the Palm Hill Board of Directors", notice_title="Serving on the Palm Hill Board of Directors", use_existing_page=True,
        sections=[dict(heading="Serving on the Palm Hill Board of Directors", keys=["board member"])], approved_omit=[]),
    # Sat Nov 14 2026 9:38 AM ET Webmaster correction (Gail Stott, gotwicz). One email = one notice (R42).
    "2026-11-14-correction-i-got-it-game-night-notice.html": dict(
        subject="Correction:  I got it Game Night is Wednesday at 6:30 in the NCH", notice_title="Correction: I got it Game Night", use_existing_page=True,
        sections=[dict(heading="I got it Game Night correction", keys=["this Wednesday"])], approved_omit=[]),
    # Fri Nov 13 2026 sweep (Steven approved): four Webmaster emails (gotwicz). One email = one notice (R42).
    "2026-11-13-singing-ensemble-christmas-cantata-notice.html": dict(
        subject="Singing Ensemble for Christmas Cantata", notice_title="Singing Ensemble for Christmas Cantata", use_existing_page=True,
        sections=[dict(heading="Christmas Cantata ensemble", keys=["rehearsing"])], approved_omit=[]),
    "2026-11-13-palm-hill-annual-golf-cart-parade-notice.html": dict(
        subject="Palm Hill Annual Golf Cart Parade", notice_title="Palm Hill Annual Golf Cart Parade", use_existing_page=True,
        sections=[dict(heading="Christmas Golf Cart Parade flyer", keys=["5:30 PM"])], approved_omit=[]),
    "2026-11-13-christmas-golf-cart-route-notice.html": dict(
        subject="Christmas Golf Cart Route", notice_title="Christmas Golf Cart Route", use_existing_page=True,
        sections=[dict(heading="Christmas Golf Cart Route map", keys=["1800 Seminole Boulevard"])], approved_omit=[]),  # R133b (Steven Nov 15 2026): START/END map labels are not transcribed; key on the official address
    "2026-11-12-amazon-scam-email-notice.html": dict(
        subject="Amazon Scam Email", notice_title="Amazon Scam Email", use_existing_page=True,
        sections=[dict(heading="Amazon gift-card scam warning", keys=["SCAM"])], approved_omit=[]),
    # Thu Nov 12 2026 sweep for the Nov 15 draft: three Webmaster emails and one RPM message (gotwicz). One email = one notice.
    "2026-11-12-north-irrigation-down-notice.html": dict(
        subject="[#XN9559224] Message from Home Owners of Palm Hill, Inc - North Irrigation Down", notice_title="North Irrigation Down", use_existing_page=True,
        sections=[dict(heading="North irrigation shut down", keys=["irrigation"])], approved_omit=[]),
    "2026-11-10-exercise-class-beginning-notice.html": dict(
        subject="Exercise Class Beginning Tuesday, November 17th", notice_title="Exercise Class", use_existing_page=True,
        sections=[dict(heading="Exercise Class winter session", keys=["Exercise Class"])], approved_omit=[]),
    "2026-11-10-taste-of-golf-instructions-notice.html": dict(
        subject="Taste of Golf Instructions", notice_title="Taste of Golf Instructions", use_existing_page=True,
        sections=[dict(heading="Taste of Golf instructions", keys=["instructions"])], approved_omit=[]),
    "2026-11-09-ladies-christmas-luncheon-notice.html": dict(
        subject="December 2, 2026 Ladies Christmas Luncheon", notice_title="Ladies Christmas Luncheon", use_existing_page=True,
        sections=[dict(heading="Ladies Christmas Luncheon tickets", keys=["Tickets"])], approved_omit=[]),
    # Sat Nov 7 2026 morning sweep: Chair Yoga (Webmaster) and the Nov 11 water reschedule (RPM). One email = one notice.
    "2026-11-07-chair-yoga-class-canceled-notice.html": dict(
        subject="Chair Yoga class canceled Monday", notice_title="Chair Yoga class canceled", use_existing_page=True,
        sections=[dict(heading="Chair yoga class canceled", keys=["cancelled"])], approved_omit=[]),
    "2026-11-06-south-potable-water-shut-off-rescheduled-notice.html": dict(
        subject="South Potable Water Shut off (rescheduled)", notice_title="South Potable Water Shut off (rescheduled)", use_existing_page=True,
        sections=[dict(heading="South potable water shut off rescheduled", keys=["rescheduled"])], approved_omit=[]),
    # Sat Oct 31 2026 6 PM deadline sweep (staged pending Steven): three Sat Oct 31 Webmaster emails (leonowicz) -> Nov 1 notices
    "2026-10-31-cornhole-tournament-notice.html": dict(
        subject="Cornhole Tournament", notice_title="Cornhole Tournament", use_existing_page=True,
        sections=[dict(heading="Cornhole Tournament reminder", keys=["few openings"])], approved_omit=[]),
    "2026-10-31-senior-empowerment-lunch-and-learn-notice.html": dict(
        subject="REMINDER: Senior Empowerment Lunch & Learn", notice_title="Senior Empowerment Lunch & Learn", use_existing_page=True,
        sections=[dict(heading="Lunch & Learn reminders", keys=["Lunch registration"])], approved_omit=[]),
    "2026-10-31-worship-service-notice.html": dict(
        subject="Reminder - Worship Service Tomorrow", notice_title="Worship Service", use_existing_page=True,
        sections=[dict(heading="Worship Service", keys=["Worship service"])], approved_omit=[]),
    # Sat Oct 31 2026 morning sweep (staged pending Steven): two Fri Oct 30 Webmaster emails (leonowicz) -> Nov 1 notices
    "2026-10-30-palm-hill-community-channel-xumo-notice.html": dict(
        subject="How to access the Palm Hill Community Channel", notice_title="How to access the Palm Hill Community Channel", use_existing_page=True,
        sections=[dict(heading="XUMO remote steps", keys=["XUMO"])], approved_omit=[]),
    "2026-10-30-december-link-deadline-notice.html": dict(
        subject="December Link Deadline", notice_title="December Link Deadline", use_existing_page=True,
        sections=[dict(heading="December Link deadline", keys=["December Link"])], approved_omit=[]),
    # Steven Oct 30 2026 8:29 PM: five Oct 29 emails (gotwicz) -> Nov 1 notices; one email = one notice, one section each
    "2026-10-29-missing-amazon-package-notice.html": dict(
        subject="Missing Amazon Package", notice_title="Missing Amazon Package", use_existing_page=True,
        sections=[dict(heading="Missing Amazon package", keys=["Amazon package"])], approved_omit=[]),
    "2026-10-29-south-potable-water-shut-off-notice.html": dict(
        subject="South Potable Water Shut off", notice_title="South Potable Water Shut off", use_existing_page=True,
        sections=[dict(heading="South potable water shut off", keys=["South Potable Water Shut off"])], approved_omit=[]),
    "2026-10-29-social-shuffle-begins-notice.html": dict(
        subject="Social Shuffle Begins Monday. November 2nd", notice_title="Social Shuffle", use_existing_page=True,
        sections=[dict(heading="Social Shuffle", keys=["Social Shuffle"])], approved_omit=[]),
    "2026-10-29-mens-golf-association-meeting-notice.html": dict(
        subject="Palm Hill Men's Golf Association Meeting", notice_title="Palm Hill Men's Golf Association Meeting", use_existing_page=True,
        sections=[dict(heading="Men's Golf Association meeting", keys=["North Clubhouse"])], approved_omit=[]),
    "2026-10-29-spaghetti-tickets-still-available-notice.html": dict(
        subject="Spaghetti Tickets - Still Available", notice_title="Spaghetti Tickets - Still Available", use_existing_page=True,
        sections=[dict(heading="Spaghetti tickets contact", keys=["Spaghetti tickets"])], approved_omit=[]),
    "2026-10-08-info-from-linda-notice.html": dict(
        subject="Info from Linda", sent="Thursday, Oct 8, 2026, 5:25 PM ET", sender="Webmaster (Linda Keehl)",
        notice_title="Info from Linda", use_existing_page=True, event_source_of_truth=False,
        sections=[dict(heading="Halloween Dance", keys=["Halloween Dance"], calendar_row="Halloween Dance Party"),
                  dict(heading="PLEASE -PLEASE -PLEASE", keys=["respectful"]),
                  dict(heading="Largo Evening Market", keys=["Largo Evening Market"])],
        approved_omit=[]),
    "2026-10-16-swimming-pool-food-and-beverage-rules-notice.html": dict(
        subject="Reminder: Swimming Pool Food and Beverage Rules", notice_title="Swimming Pool Food and Beverage Rules",
        use_existing_page=True,  # R47 (Steven, Oct 18 12:23 AM): More → / Listen open the Webmaster full-email page
        sections=[dict(heading="Pool food, glass and guest rules", keys=["pool"])], approved_omit=[]),
    # L27/L29 (Steven, Oct 17 11:51 PM): source copies generated by scripts/notice_page.py from the builder's WM_COPIES
    "2026-10-15-november-pancakes-and-coffee-volunteers-notice.html": dict(
        subject="November Pancakes & Coffee Volunteers", notice_title="November Coffee and Pancake Volunteers",
        use_existing_page=True,  # R47 (Steven, Oct 18 12:23 AM): More → / Listen open the Webmaster full-email page
        sections=[dict(heading="Coffee and pancake volunteers", keys=["olunteers"])], approved_omit=[]),
    "2026-10-12-shuffleboard-information-notice.html": dict(
        subject="Shuffleboard Information", notice_title="Shuffleboard Season Reminders",
        use_existing_page=True,  # R47 (Steven, Oct 18 12:23 AM): More → / Listen open the Webmaster full-email page
        sections=[dict(heading="Shuffleboard reminders", keys=["courts"])], approved_omit=[]),
    # Steven Oct 23 5:09 AM: two Webmaster emails (gotwicz); RPM's duplicate of the sanitation email is ignored
    "2026-10-22-sanitation-field-notice.html": dict(
        subject="Help with maintaining Sanitation Field", notice_title="Help with maintaining Sanitation Field",
        use_existing_page=True,  # R47
        sections=[dict(heading="Brush Dumpster - Brush Only", keys=["brush dumpster"]), dict(heading="Broken Pavers", keys=["pavers"])], approved_omit=[]),
    # Steven Oct 24 11:38 AM: Bill Bender's flyer -- one flyer = one notice titled with its heading
    "2026-10-23-holiday-greeting-distribution-plan.html": dict(
        subject="Holiday Greeting Distribution Plan", notice_title="A convenient way to send holiday cards for Palm Hill residents",
        use_existing_page=True,
        sections=[dict(heading="Holiday greetings within Palm Hill", keys=["holiday greetings"])], approved_omit=[]),
    # Steven Oct 24 1:27 PM: ice machine notice (P&E report sentence + Steven's confirmed details)
    "2026-10-24-north-clubhouse-ice-machine-moved-notice.html": dict(
        subject="North Clubhouse Ice Machine Moved", notice_title="North Clubhouse Ice Machine Moved",
        use_existing_page=True,
        sections=[dict(heading="Ice machine moved to the pool table room", keys=["ice machine"])], approved_omit=[]),
    # Steven Oct 23 6:38 PM: three Webmaster emails (gotwicz); notice title = subject
    "2026-10-22-library-closed-notice.html": dict(
        subject="Library Closed starting the week of October 26th", notice_title="Library Closed starting the week of October 26th",
        use_existing_page=True,  # R47
        sections=[dict(heading="Library closed Oct 26 - Nov 1", keys=["Library will be closed"])], approved_omit=[]),
    "2026-10-21-stop-sign-rules-notice.html": dict(
        subject="Please observe important stop sign rules", notice_title="Please observe important stop sign rules",
        use_existing_page=True,  # R47
        sections=[dict(heading="Speed limits and stop signs", keys=["stop signs"])], approved_omit=[]),
    "2026-10-21-south-rec-club-seeking-officers-notice.html": dict(
        subject="2027 South Rec Club Seeking Officers", notice_title="2027 South Rec Club Seeking Officers",
        use_existing_page=True,  # R47
        sections=[dict(heading="2027 election positions", keys=["2027 election"])], approved_omit=[]),
    "2026-10-20-couples-golf-league-notice.html": dict(
        subject="Couples Golf Leagur", notice_title="Couples Golf League",
        use_existing_page=True,  # R47
        sections=[dict(heading="Couples Golf League", keys=["Couples Golf League"])], approved_omit=[]),
    "2026-10-14-taste-of-golf-notice.html": dict(
        subject="Taste of Golf", notice_title="Taste of Golf — November 18",
        use_existing_page=True,  # R47 (Steven, Oct 18 12:23 AM): More → / Listen open the Webmaster full-email page
        sections=[dict(heading="Taste of Golf", keys=["golfers"])], approved_omit=[]),
    "2026-09-30-property-fraud-alert-notice.html": dict(
        subject="Attention Palm Hill Residents", notice_title="Property Fraud Alert",
        use_existing_page=True,  # R47 (Steven, Oct 18 12:23 AM): More → / Listen open the Webmaster full-email page
        sections=[dict(heading="Property Fraud Alert link", keys=["Property Fraud Alert"])], approved_omit=[]),
    "2026-09-29-mowing-dates-notice.html": dict(
        subject="Mowing Dates", notice_title="October Mowing Date",
        sections=[dict(heading="BrightView mowing dates", keys=["mowing"])], approved_omit=[]),
    "2026-10-07-puzzle-library-notice.html": dict(
        subject="Puzzles at 1 Thatch Palm E", notice_title="Puzzle Library Closed October 10–16",
        sections=[dict(heading="Puzzle library closed", keys=["puzzle"])], approved_omit=[]),
    '2027-01-01-cornhole-tournament-notice.html': dict(subject='Cornhole Tournament', notice_title='Cornhole Tournament', use_existing_page=True, sections=[dict(heading='Cornhole Tournament', keys=['cornhole tournament'], calendar_row='Cornhole Tournament')], approved_omit=[]),
}

def existing_page(title):
    """URL of the source page a notice uses directly for More → and Listen (no generated notice page), else None."""
    for page, s in SOURCES.items():
        if s.get("use_existing_page") and s.get("notice_title") == H.unescape(title):
            return BASE + page
    return None

def _section(issue, heading):
    a = issue.find(f">{heading}</span>")
    if a < 0: return ""
    b = issue.find('<div class="canonical-section">', a)
    return issue[a:b if b > 0 else len(issue)]

def _rows(sec):
    return sec.split('<tr style="background:')[1:]

def notice_rows(issue):
    out = []
    for r in _rows(_section(issue, "Community Notices")):
        m = re.search(r'padding-right:8px;">([^<]+)</td>', r)
        if not m: continue
        body = re.search(r'<div style="font-size:15px;color:#333333;margin-top:3px;">(.*?)</div>', r, re.S)
        src = re.search(r'<div style="font-size:13px;color:#666666;margin-top:5px;">(.*?)</div>', r, re.S)
        text = H.unescape(re.sub(r"<[^>]+>", " ", body.group(1))) if body else ""
        srcs = re.findall(r'href="' + re.escape(BASE) + r'([^"?]+)', src.group(1)) if src else []
        out.append(dict(title=H.unescape(m.group(1)), text=re.sub(r"\s+", " ", text), sources=srcs,
                        links=re.findall(r'href="([^"]+)"', r)))
    return out

def check_issue(issue):
    fails, rows = [], notice_rows(issue)
    seen = {}
    for r in rows:
        for p in r["sources"]:
            if p.endswith("-notice.html"): seen.setdefault(p, []).append(r["title"])
    for p, titles in seen.items():
        if len(titles) > 1: fails.append(f"R42a {p} is linked by {len(titles)} Community Notices {titles} (one source email = one notice)")
        s = SOURCES.get(p)
        if not s:
            fails.append(f"R42d {p} ({titles[0]}) is not in scripts/source_sections.py SOURCES; map its sections first"); continue
        r = next(x for x in rows if p in x["sources"])
        multi = len(s["sections"]) > 1
        if multi and r["title"] != s["subject"]:
            fails.append(f"R42b {p}: multi-topic notice must be titled with the email subject {s['subject']!r}, not {r['title']!r}")
        for sec in s["sections"]:
            if sec["heading"] in s.get("approved_omit", []): continue
            if not any(k.lower() in r["text"].lower() for k in sec["keys"]):
                fails.append(f"R42c {p}: section {sec['heading']!r} missing from the {r['title']!r} teaser (keys {sec['keys']}) and not approved-omit")
        if s.get("use_existing_page"):
            url = BASE + p
            if not any(l.split("?")[0] == url for l in r["links"]):
                fails.append(f"R42e {r['title']}: More/Listen must open the existing source page {url}")
            gen = [l for l in r["links"] if re.search(r"\d{4}-\d{2}-\d{2}-notice-|/previews/\d{4}-\d{2}-\d{2}/notices/", l)]  # A6: any issue date
            if gen: fails.append(f"R42e {r['title']}: links a generated notice page {gen}; use_existing_page means no new page")
    return fails

if __name__ == "__main__":
    bad = 0
    for f in sys.argv[1:]:
        fl = check_issue(open(f, encoding="utf-8").read())
        print(f"R42 {f}: {'OK' if not fl else 'FAIL'}"); [print("  " + x) for x in fl]; bad += bool(fl)
    sys.exit(1 if bad else 0)
