#!/usr/bin/env python3
"""STYLE-RULES.md R18 (Steven Oct 16 2026): every main-newsletter item summary is 3 lines max at 390px (phone) and 660px;
the full text lives on its Vercel page. Short texts use only the source's own wording. Idempotent; applied by the builder
(make_live_preview + publish) and safe to run on the live issue / FINAL. Edit SHORT when a new long item appears."""
import re, sys
B = "https://palmhillnews.vercel.app/pages/"
MORE = '<a href="{u}" style="color:#3A6B1A;white-space:nowrap;">More →</a>'
# R47 (Steven, Oct 18 12:23 AM): a Webmaster-sourced notice's More → is the SAME full-email page as its 'Webmaster' Source link
# (never the short 2026-10-18-notice-*.html page); style_rules.assert_webmaster_more checks every build.
# full-text prefix -> (short text in source wording, full-text page or None when the row already links to it)
SHORT = [
 ('There is a cornhole tournament on Saturday, January 9, 2027, registration starting at 11:00. Details are in both clubhouses. There are still a few openings on the sign up sheet in the north.', 'There is a cornhole tournament on Saturday, January 9, 2027, registration starting at 11:00.', B + '2027-01-01-cornhole-tournament-notice.html', ("2027-01-03",)),
 # Jan 3 2027 Friday build: source wording; carried notices above reuse their published pages.
 ('Well, the puzzles are now in the North Laundry Room thanks to help from Elroy Bontrager, Greg Lockwood and Ted Silva - they did all the work, including taking the bookcases off my carport, stacking the pavers and sweeping!!!!', 'Well, the puzzles are now in the North Laundry Room thanks to help from Elroy Bontrager, Greg Lockwood and Ted Silva', B + '2026-12-29-jigsaw-puzzles-notice.html', ("2027-01-03",)),
 ('There will not be a Golf Adversary Meeting on Tuesday, January 5, 2027. Golf Lessons will resume this Sunday, January 3rd at 2:30pm. Please bring all clubs to the pro shop.', 'There will not be a Golf Adversary Meeting on Tuesday, January 5, 2027. Golf Lessons will resume this Sunday, January 3rd', B + '2026-12-29-golf-information-notice.html', ("2027-01-03",)),
 ('Chili Cook-Off and Feed. Celebration of Life- Gary Groom. Super Bowl Party.', 'Chili Cook-Off and Feed. Celebration of Life- Gary Groom. Super Bowl Party.', B + '2026-12-28-updates-from-linda-keehl-notice.html', ("2027-01-03",)),
 # Dec 25 2026 Friday build: five notices sent since Dec 20; source wording, cut never reworded; trim adds the inline More → (R23/R47)
 ('The Vantaca app and web portal are now inaccessible from outside North America.', 'The Vantaca app and web portal are now inaccessible from outside North America. RPM cannot restore access at this time.', B + '2026-12-23-vantaca-web-portal-access-outside-n-america-notice.html', ("2026-12-27", "2027-01-03")),
 ('There will be no Exercise Class on Friday, December 25th', 'There will be no Exercise Class on Tuesday, December 29th and Friday, January 1, 2027.', B + '2026-12-22-exercise-class-holiday-cancellation-notice.html', ("2026-12-27", "2027-01-03")),
 ('The North Laundry Room has new equipment installed', 'The North Laundry Room has new equipment installed and is open for use. Access Hours: 8:00 AM - 10:00 PM.', B + '2026-12-22-north-laundry-room-now-open-notice.html', ("2026-12-27", "2027-01-03")),
 ('Cornhole sign up sheets', 'Cornhole sign up sheets &amp; information are up in both clubhouses. Registration starts at 11:15.', B + '2026-12-21-cornhole-tournament-2-notice.html', ("2026-12-27",)),
 ('There will be no Intermediate Yoga', 'There will be no Intermediate Yoga 12/23 or 12/30.', B + '2026-12-21-no-intermediate-yoga-notice.html', ("2026-12-27", "2027-01-03")),
 # Dec 27: Tony's election series intro + Part 1; teaser = Tony's opening sentence, More -> the copied email (R23/R47)
 ('Every January we elect neighbors to the HOPH Board of Directors, and this year&#x27;s election is Wednesday, January 20.', 'Every January we elect neighbors to the HOPH Board of Directors, and this year&#x27;s election is Wednesday, January 20.', B + '2026-12-24-how-palm-hill-elects-its-board-part-1-notice.html'),
 # Saturday late items (Steven, Dec 19 2026): Candidate Information Sheets and Annual Membership Meeting second notice; source wording, More → the copied email
 # R199 (Steven, Dec 19 2026 8:32 PM ET, phone: "Try and squeeze all the candidates names on the main page"): all six names, as listed in the Website Administrator notice
 ('Here are your Candidate Information Sheets. Get to know them!', 'Here are your Candidate Information Sheets. Get to know them! Philip Bloom, Carmen Foti, Theresa MacGilvray, Lisa McClure, Gordon Sanford, Charles Silcox.', B + '2026-12-19-candidate-information-sheets-2027-notice.html', ("2026-12-20",)),
 ('NOTICE IS HEREBY GIVEN of the Annual Membership Meeting of the Home Owners of Palm Hill, Inc.', 'NOTICE IS HEREBY GIVEN of the Annual Membership Meeting of the Home Owners of Palm Hill, Inc. to be held:', B + '2026-12-18-annual-membership-meeting-second-notice.html', ("2026-12-20",)),
 # Dec 20 additions (Steven, Dec 18 2026 7:09 PM ET): four new notices; teaser already short (source sentences), trim adds the inline More → (R23/R47)
 ('Beginning January 1, 2027, Resource Property Management will be using a new payment processing lockbox address.', 'Beginning January 1, 2027, Resource Property Management will be using a new payment processing lockbox address.', B + '2026-12-17-replacement-payment-coupon-booklets-notice.html', ("2026-12-20",)),
 ('The North Main Hall and the Pool Room North will be closed from 10 AM to 4 PM on Monday, Dec 28, Tuesday, Dec 29 and Wednesday, Dec 30', 'The North Main Hall and the Pool Room North will be closed from 10 AM to 4 PM on Monday, Dec 28, Tuesday, Dec 29', B + '2026-12-17-north-clubhouse-rooms-closed-notice.html', ("2026-12-20",)),
 ('We can have another parade on Wednesday, December 23rd. Line up at 5:45 PM in front of the North Clubhouse. Start at 6:00 PM.', 'We can have another parade on Wednesday, December 23rd. Line up at 5:45 PM in front of the North Clubhouse. Start at 6:00 PM.', B + '2026-12-16-2nd-christmas-golf-cart-parade-notice.html', ("2026-12-20",)),
 ('Due to recent weather conditions, your landscaping service will be pushed back to December 22nd.', 'Due to recent weather conditions, your landscaping service will be pushed back to December 22nd.', B + '2026-12-14-landscaping-service-delayed-notice.html', ("2026-12-20",)),
 # Dec 11 2026 Friday-evening additions: 2027 Election Candidates (RPM), Golf Course Closed (Webmaster); source sentences, cut never reworded
 # R191 (Steven Dec 11 2026, "yes"): the six candidate names stay in the main-page teaser (3-line cap exemption, this notice only)
 ("The following people are your candidates for the upcoming 2026 Board election.", "The following people are your candidates for the upcoming 2026 Board election. Philip Bloom, Carmen Foti, Theresa MacGilvray, Lisa McClure, Gordon Sanford, Charles Silcox.", B + "2026-12-11-election-candidates-notice.html", ("2026-12-13",)),
 # R191b (Dec 17 2026): Dec 20 keeps the 3-line first-sentence teaser, still with More -> its copied RPM email page
 ("The following people are your candidates for the upcoming 2026 Board election.", "The following people are your candidates for the upcoming 2026 Board election.", B + "2026-12-11-election-candidates-notice.html", ("2026-12-20",)),
 ("The Golf Course will be closed starting at 4PM", "The Golf Course will be closed starting at 4PM, Wednesday, December 16, 2026 through 7AM Thursday, December 17, 2026.", B + "2026-12-11-golf-course-closed-notice.html"),
 # Dec 13 draft (Dec 10 2026 review build, pending Steven): Candidates Night, Corn Hole Equipment;
 # cut, never reworded; More -> the copied Webmaster email
 ("Shareholders are invited to be involved in the candidates’ night event.",
  "Shareholders are invited to be involved in the candidates’ night event. There will be a box placed in each clubhouse",
  B + "2026-12-06-want-to-be-involved-in-candidates-night-notice.html"),
 ("If you want to practice or just play cornhole you can anytime!",
  "If you want to practice or just play cornhole you can anytime! Palm Hill has cornhole courts located behind the tennis courts.",
  B + "2026-12-05-corn-hole-equipment-notice.html"),
 # R186/R187/R188 (Steven, Dec 5 2026, voice): HOPH Board deadline, Holiday Cruisers, Mahjong; cut, never reworded; More → the copied email
 ("If you&#x27;d like to run for the Board, you must give the Association written notice",
  "If you&#x27;d like to run for the Board, you must give the Association written notice of your intent to run by Friday, December 11 at 4:00 PM.",
  B + "2026-12-05-hoph-board-candidate-deadline-notice.html"),
 ("Hoping that you can help out the community on Monday morning",
  "Hoping that you can help out the community on Monday morning when we have two busses loading up",
  B + "2026-12-05-holiday-cruisers-luggage-drop-off-notice.html"),
 ("There will be no Mahjong for the month of December.",
  "There will be no Mahjong for the month of December. See you the first Wednesday of January.",
  B + "2026-12-05-mahjong-cancelled-for-december-notice.html"),
 # R170 (Steven, Dec 4 2026 ~10:45 PM ET): holiday card card is title + More only; no deadline teaser to trim.
 # R167 (Steven, Dec 4 2026): Fireside Chat letter teaser = opening sentence, wording as sent
 ("First I want thank Henry Klain,Carolyn Story and Greg Lockwood", "First I want thank Henry Klain,Carolyn Story and Greg Lockwood for initiating this meeting last evening.", B + "2026-12-04-fireside-chat-letter.html"),
 # R165 (Steven, Dec 4 2026): Bill Bender Holiday Greeting close reminder, source wording, cut never reworded
 ("The Holiday Greeting program will close 12/18", "The Holiday Greeting program will close 12/18 in order to to facilitate sorting & distribution before Christmas", B + "2026-12-04-christmas-greeting-reminder-notice.html"),
 # R164 (Friday routine, Dec 4 2026 6:18 PM ET): Recycling and Election Inspectors, source wording, cut never reworded
 ("I hope this might be helpful.If we recycle correctly", "I hope this might be helpful.If we recycle correctly we can save and make money for the community.", B + "2026-12-04-recycling-notice.html"),
 ("The list of election inspectors (aka ballot counters)", "The list of election inspectors (aka ballot counters) is being compiled for Board approval at the December 30th meeting.", B + "2026-12-04-election-inspectors-notice.html"),
 # Dec 3 2026 (Steven "3 comm notice"): David Bates's holiday-guest parking note, his exact sentence; More -> its own page
 ("If you are having guests over the holidays", "If you are having guests over the holidays please remember to not park a car in front of your home overnight to avoid being towed away.", B + "2026-12-01-holiday-guests-and-overnight-parking-notice.html"),
 # Steven Nov 28 2026: Dec 1 South Coffee / Christmas Breakfast (Linda Keehl blast); first source sentence; More → = the copied email
 ("I need to remind everyone that our Wed. Coffee on Dec. 2", "I need to remind everyone that our Wed. Coffee on Dec. 2 will have to be moved to Tues. Dec. 1.", B + "2026-11-28-south-coffee-and-christmas-breakfast-notice.html"),
 # Steven Nov 20 2026 6:33 PM ET: Thanksgiving / Spectrum / pianist notices; teasers are source sentences, cut never reworded; More → = the copied email
 ("Due to the Thanksgiving Holiday, Maintenance &amp; Administrative offices", "Due to the Thanksgiving Holiday, Maintenance &amp; Administrative offices will be off/closed.", B + "2026-11-20-holiday-schedule-trash-sanitation-field-notice.html"),
 # R144 (Steven Nov 23): keep the R18 cut of the source clause, plus the source's schedule-by-December-1 framing (not "starting December 1st"). Nov 22 as-sent pages are not rebuilt.
 ("Palm Hill has upgraded its Spectrum service to a Fiber solution", "Palm Hill has upgraded its Spectrum service to a Fiber solution. Schedule installation by December 1, 2026.", B + "2026-11-20-spectrum-fiber-upgrade-notice.html"),
 ("The Cantata Ensemble is seeking a pianist to accompany our performance", "The Cantata Ensemble is seeking a pianist to accompany our performance on Sunday, December 6th.", B + "2026-11-19-pianist-needed-for-cantata-ensemble-notice.html"),
 # Steven Nov 20 2026 5:03 PM ET (voice): Fed Up Trash Valet details as a Community Notice (R141); teaser is the first source sentences; More → = the copied RPM email plus Bob Newport's clear-bags note
 ("Effective December 1, 2026, Palm Hill will begin a new valet trash", "Effective December 1, 2026, Palm Hill will begin a new valet trash and recycling service with Fed Up Trash Valet LLC.", B + "2026-11-17-new-valet-trash-service-notice.html"),
 # Sat Nov 14 2026 9:38 AM ET Webmaster correction (Steven: add then end changes); teaser is the source sentence ("Noeth" -> "North", R133c Steven Nov 15); More → = the copied email (R47)
 ("Correction:  I got it Game Night is this Wednesday", "Correction:  I got it Game Night is this Wednesday at 6:30 in the North Clubhouse.", B + "2026-11-14-correction-i-got-it-game-night-notice.html"),
 # Fri Nov 13 2026 sweep (Steven approved): cut, never reworded; More → = the copied email (R47)
 ("Share your singing talents with us as the Palm Hill Christmas Cantata Ensemble", "Share your singing talents with us as the Palm Hill Christmas Cantata Ensemble begins rehearsing this Sunday!", B + "2026-11-13-singing-ensemble-christmas-cantata-notice.html"),
 ("December 12th, 2026. Line up 5:30 PM", "December 12th, 2026. Line up 5:30 PM in front of the North Clubhouse. Ending at South Clubhouse.", B + "2026-11-13-palm-hill-annual-golf-cart-parade-notice.html"),
 ("Palm Hill Country Club, 1800 Seminole Boulevard", "Palm Hill Country Club, 1800 Seminole Boulevard, Largo, Florida 33778. Office: (727) 581-8729.", B + "2026-11-13-christmas-golf-cart-route-notice.html"),
 ("You may have received an email from Bob Newport today", "You may have received an email from Bob Newport today requesting you to purchase an Amazon Gift Card for him. It is a SCAM.", B + "2026-11-12-amazon-scam-email-notice.html"),
 # Steven Nov 12 2026 (voice): Carolyn Story Board piece, moved into Community Notices; teaser is the first sentence, More → the full page
 ("A board member is the guardian of your community, assets, and lifestyle.", "A board member is the guardian of your community, assets, and lifestyle.", B + "2026-11-carolyn-story-serving-on-the-board.html"),
 # Thu Nov 12 2026 sweep for the Nov 15 draft: cut, never reworded; More → = the copied email (R47)
 ("The irrigation system in the North section has been temporarily shut down", "The irrigation system in the North section has been temporarily shut down due to a damaged riser.", B + "2026-11-12-north-irrigation-down-notice.html"),
 ("The winter session of the Exercise Class will begin", "The winter session of the Exercise Class will begin on Tuesday, November 17, 2026 at 9am, North Clubhouse.", B + "2026-11-10-exercise-class-beginning-notice.html"),
 ("These are the initial instructions for all participants of Taste of Golf.", "These are the initial instructions for all participants of Taste of Golf.", B + "2026-11-10-taste-of-golf-instructions-notice.html"),
 ("If you would like to purchase tickets for the 12/2/26 Ladies Christmas Luncheon", "This year we&#x27;ll be enjoying a delicious Italian buffet. Tickets are $32 each and are selling fast.", B + "2026-11-09-ladies-christmas-luncheon-notice.html"),
 # Sat Nov 7 2026 morning sweep: cut, never reworded; More → = the copied email (R47)
 ("The chair yoga class for Monday, November 9, is cancelled.", "The chair yoga class for Monday, November 9, is cancelled.", B + "2026-11-07-chair-yoga-class-canceled-notice.html"),
 ("South Potable Water Shut off scheduled for Wednesday, November 11th", "South Potable Water Shut off scheduled for Wednesday, November 11th @ 10:00am has been rescheduled", B + "2026-11-06-south-potable-water-shut-off-rescheduled-notice.html"),
 # Steven Nov 20 2026 6:33 PM ET: Corn Hole reminder uses Nov 16 wording; More → still the Oct 31 notice page (R47)
 ("There are still a few openings for our first cornhole tournament", "There are still a few openings for our first cornhole tournament on Saturday, November 28, 2026.", B + "2026-10-31-cornhole-tournament-notice.html"),
 ("Lunch registration is now closed. Advance sign-up", "Lunch registration is now closed. Advance sign-up was required to receive lunch. You may still attend without signing up.", B + "2026-10-31-senior-empowerment-lunch-and-learn-notice.html"),
 ("Please join us at our Palm Hill Worship service", "Please join us at our Palm Hill Worship service on Sunday, November 1 at 4 o\u2019clock in the North Club House.", B + "2026-10-31-worship-service-notice.html"),
 # Sat Oct 31 2026 morning sweep (staged pending Steven): Fri Oct 30 Webmaster emails; cut, never reworded; More → = the copied email (R47)
 ("Using Your XUMO Remote: Follow these simple steps", "Using Your XUMO Remote: Follow these simple steps to access Palm Hill Community News and Meetings on your television.", B + "2026-10-30-palm-hill-community-channel-xumo-notice.html"),
 ("The next Link Deadline arrives this Thursday, November 5.", "Anything you need or want to appear in the December Link needs to be submitted by November 5.", B + "2026-10-30-december-link-deadline-notice.html"),
 # Steven Oct 30 2026 8:29 PM: five Oct 29 emails (gotwicz) as Nov 1 notices; cut, never reworded; More → = the copied email (R47)
 ("We are search for an Amazon package that was delivered", "We are search for an Amazon package that was delivered to the wrong address. If you happen to see it please get in touch.", B + "2026-10-29-missing-amazon-package-notice.html"),
 ("Resident requested - South Potable Water Shut off", "Resident requested - South Potable Water Shut off Wednesday, November 4, 2026 from 10:00am for approximately 2 hours.", B + "2026-10-29-south-potable-water-shut-off-notice.html"),
 ("Join us for Social Shuffle in the North Shuffleboard Courts", "Join us for Social Shuffle in the North Shuffleboard Courts on Monday\u2019s at 11:00am, beginning November 2nd, 2026.", B + "2026-10-29-social-shuffle-begins-notice.html"),
 ("When: Monday, November 2, 2026. Time: 10:30 AM.", "When: Monday, November 2, 2026. Time: 10:30 AM. Where: North Clubhouse.", B + "2026-10-29-mens-golf-association-meeting-notice.html"),
 ("If anyone wants Spaghetti tickets for Sat November 14th", "If anyone wants Spaghetti tickets for Sat November 14th please contact Mary Lou Shaw at 608-312 -6958.", B + "2026-10-29-spaghetti-tickets-still-available-notice.html"),
 ("Bus loads at 8:00 AM for the arts and crafts festival", "Bus loads at 8:00 AM for the arts and crafts festival. $35 per seat, payable at coffee.", B + "2026-10-24-mount-dora-trip.html"),
 ("Palm Hill now has a private Facebook group just for residents,", "Palm Hill now has a private Facebook group just for residents.", None),
 # Steven Oct 23 5:09 AM: new Webmaster notices (gotwicz); teaser already short, trim adds the inline More → (R23/R47)
 ("The brush dumpster is designated for brush and yard waste ONLY.", "The brush dumpster is designated for brush and yard waste ONLY. Broken pavers should be placed in the construction dumpster.", B + "2026-10-22-sanitation-field-notice.html"),
 # Steven Oct 24 11:38 AM: Bill Bender's Holiday Greeting flyer (resident notice)
 ("A simple way for Palm Hill residents to send holiday greetings", "A simple way for Palm Hill residents to send holiday greetings to friends and neighbors within the community.", B + "2026-10-23-holiday-greeting-distribution-plan.html"),
 # Steven Oct 24 1:27 PM: North Clubhouse ice machine notice (Steven's confirmed sentence; More -> its own page holding Elaine's sentence + his details)
 ("The ice machine in the North Clubhouse was moved out of", "The ice machine in the North Clubhouse was moved out of the North meeting room and into the pool table room.", B + "2026-10-24-north-clubhouse-ice-machine-moved-notice.html"),
 # Steven Oct 23 6:38 PM: Library / stop sign / South Rec Webmaster notices
 ("The Library will be closed beginning MONDAY, OCTOBER 26TH", "The Library will be closed beginning MONDAY, OCTOBER 26TH through SUNDAY, NOVEMBER 1ST. Pick up books by Sunday the 25th.", B + "2026-10-22-library-closed-notice.html"),
 ("Please observe the posted speed limits and come to a complete stop", "Please observe the posted speed limits and come to a complete stop at all stop signs throughout our community.", B + "2026-10-21-stop-sign-rules-notice.html"),
 ("The South Recreation Club has positions available", "The South Recreation Club has positions available for the 2027 election. DEADLINE: December 2, 2026.", B + "2026-10-21-south-rec-club-seeking-officers-notice.html"),
 ("Couples Golf League will be starting November 5th.", "Couples Golf League will be starting November 5th. Couples League needs Hosting Volunteers.", B + "2026-10-20-couples-golf-league-notice.html"),
 ("All food and beverages must be kept at least 4 feet away", "All food and beverages must be kept at least 4 feet away from the edge of the pool. No glass containers.", B + "2026-10-16-swimming-pool-food-and-beverage-rules-notice.html"),
 ("An announcing chairperson is needed for November coffees", "Volunteers are needed for November coffees and for Pancakes on Saturday, Nov 14.", B + "2026-10-15-november-pancakes-and-coffee-volunteers-notice.html"),
 ("Please don&#x27;t walk on the courts;", "Please don&#x27;t walk on the courts; return discs and cue sticks; turn off lights and fans when you leave.", B + "2026-10-12-shuffleboard-information-notice.html"),
 ("New golfers and residents are welcome on Wednesday, Nov 18", "New golfers and residents are welcome on Wednesday, Nov 18 at 10:00 AM. Meet at the Pro Shop; it&#x27;s free.", B + "2026-10-14-taste-of-golf-notice.html"),
 # R42 (Steven, Oct 17 10:29 PM): Linda's whole "Info from Linda" email is ONE notice; More → opens the existing copy of her email
 ("Halloween Dance tickets are sold out.", "Halloween Dance tickets are sold out. Be respectful at clubhouses. Largo Evening Market: Sat. Oct. 24th, 5-9pm, Ulmer Park.", B + "2026-10-08-info-from-linda-notice.html"),
 ("The Palm Hill webmaster shared the sign-up link for", '<a href="https://www.propertyfraudalert.com/select" style="color:#3A6B1A;">Property Fraud Alert</a> is a free service that notifies you when a document is recorded under your name.', B + "2026-09-30-property-fraud-alert-notice.html"),
 ("58 work orders in Aug (72% done);", "58 work orders in Aug (72% done); new north clubhouse A/C; Fern St. still closed for storm-sewer repair.", None),
 ("The invoice for the transformer was paid;", "The invoice for the transformer was paid; installation will take approximately 6 weeks. Fern sewer liner expected the week of 10/26.", None),
 ("Doors open at 4:30 PM; dinner is served at 5:00 PM.", "Doors open at 4:30 PM; dinner is served at 5:00 PM. $12 donation; tickets at both coffees until Nov 9, none at the door.", B + "2026-11-14-mesco-spaghetti-dinner-fundraiser.html"),
 ("Henry Klain on the land purchase initiative:", "Henry Klain: on Sep 30 the Board formed a Land Advisory Team to study buying the land Palm Hill leases.", None),
 ("Did you know Palm Hill has a private, residents-only Facebook group?", "Did you know Palm Hill has a private, residents-only Facebook group? Park news, events and photos.", None),
]
OPEN = 'margin-top:3px;">'
# R191b (Dec 17 2026, enforcing R191 "for that issue and title only"): a SHORT entry may carry a 4th field, the issue dates it
# applies to. Outside those issues the entry is skipped (the item keeps its own 3-line teaser). Issue = env PHNEWS_ISSUE.
import os as _os
def _entries():
    iss = _os.environ.get("PHNEWS_ISSUE")
    for e in SHORT:
        if len(e) > 3 and iss and iss not in e[3]: continue
        yield e[:3]
def unmatched(s, base=B):
    """R18b (Steven, Oct 24 2026 9:05 PM, coding batch 1): SHORT entries whose saved full-text prefix is not in s.
    Returns [(prefix, url, current)]; current=True when the entry's More page is linked in s (the item is in this issue
    but its text no longer starts with the saved prefix, so it would go out untrimmed). The builder reports all and fails on current."""
    out = []
    for pre, short, url in _entries():
        if s.find(OPEN + pre) >= 0: continue
        cur = bool(url) and (url.replace(B, base) in s) and short not in s
        out.append((pre, url, cur))
    return out
def trim(s, base=B):
    for pre, short, url in _entries():
        i = s.find(OPEN + pre)
        if i < 0: continue
        a = i + len(OPEN); b = s.index("</div>", a); inner = s[a:b]
        tail = inner[inner.index("<br><a"):] if "<br><a" in inner else ""
        new = short + ((" " + MORE.format(u=url.replace(B, base))) if url else "") + tail
        s = s[:a] + new + s[b:]
        if url:  # inline More → replaces the row's own More → div (one More → per item; STYLE-RULES R25)
            dup = f'<div style="font-size:14px;margin-top:4px;"><a href="{url.replace(B, base)}" style="color:#3A6B1A;">More →</a></div>'
            e = a + len(new) + len("</div>")
            if s.startswith(dup, e): s = s[:e] + s[e + len(dup):]
    return s
if __name__ == "__main__":
    for f in sys.argv[1:]:
        t = open(f, encoding="utf-8").read(); n = trim(t); open(f, "w", encoding="utf-8").write(n); print(("trimmed " if n != t else "unchanged ") + f)
