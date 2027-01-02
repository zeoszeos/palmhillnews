"""PHNEWS Sunday, January 3, 2027 (Vol. 1, No. 25) -- issue content file (STYLE-RULES R71). Data only.
DRAFT for Steven's review. Standing data carried from 2026-12-27. No Community Story picked for Jan 3.
Do not merge, send, email, or publish without Steven's OK."""
ISSUE = '2027-01-03'
VOL_NO = 25
SHORT = 'jan3'
DEFAULT_REPO = '/workspace/phnews-jan3-build'   # box review build (Dec 24 Thursday draft)
DEFAULT_WORK = '/workspace/phnews-jan3-work'
# Community Story (R45/R83/R84). Steven, Nov 30, 2026 7:28 AM ET, chat: "Yes please"
# (to Carolyn Hooper, "Still Serving", December 2026 Link p.13, including the two portrait photos).
# This pick replaces the earlier Nov 30, 2026 6:58 AM ET omit ("Drop community story.").
# Verbatim from the December Link page; story + listen pages staged by builder/dec6/stage_dec6_content.py.
# Community Story (R45/R159): no pick yet for Dec 13. Candidates are listed for Steven in the PR; nothing inserted.
# Draft PR #193 (Palm Hill Bandits, June 2026 Link) is staged separately and is NOT used here unless Steven picks it.
# Community Story (R45/R83; Steven, Dec 11 2026, chat pt2255u: "use one that you found in back issues"): Friday candidate 1,
# 'Expecting? Story of the Month', Palm Hill Link August 2026, printed page 12 (Linda Henretta). Verbatim; staged by
# builder/dec13/stage_dec13_content.py (text only; the page's two photos are not used).
# Community Story (R45/R83/R84/R145). Steven, Dec 17, 2026 11:04 AM ET, approved: Dec 20 Community Story is
# "Palm Hill Bandits, By Dawn's Early Light" by Susan Kerr (June 2026 Link, cover + pp. 2 and 4), staged verbatim in draft PR #193.
# Same card conventions as PR #193 ISSUE-STORY.md: date line June 1, 2026 (R83), two-sentence page-4 opening teaser,
# small group photo on the main-page card (R145), story and Listen pages keep the full cover (R84).
# Dec 27 (Steven, Dec 17, 2026: locked "New Quilt Club Offers Friendship and Learning", Susan Kerr, April 2026 Link p. 9).
# Verbatim; story + listen pages staged by builder/dec27/stage_dec27_content.py (photo + printed caption on the story pages).
# Community Story (Steven, Jan 1, 2027 10:41 PM ET): Volunteers Are the Spirit of Palm Hill, Susan Kerr, Palm Hill Link February 2026 p. 9.
# Verbatim; story + listen pages staged by builder/jan3/stage_jan3_content.py. Opening line (teaser) is the candidate-list line.
STORY = dict(json="builder/jan3/data/community-story-volunteers-are-the-spirit.json", listen="2026-02-listen-volunteers-are-the-spirit-of-palm-hill.html", teaser_sentences=1)
STORY_PICK_APPROVED_DEC27 = "Steven Leonowicz, Dec 17, 2026: locked New Quilt Club Offers Friendship and Learning (Susan Kerr, April 2026 Link p. 9) for Dec 27"
STORY_PICK_APPROVED = "Steven Leonowicz, Dec 17, 2026 11:04 AM ET: Yes (Dec 20 Community Story = Palm Hill Bandits, By Dawn’s Early Light, June 2026 Link, PR #193 staging)"
STORY_OMIT_DRYRUN_NOTE = None         # Dec 20 has a story (Bandits, June 2026 Link)         # Dec 13 has a story (Expecting?, Aug 2026 Link)
# Carry policy (set up Oct 24 2026 8:3x PM; Steven confirms Friday): keep notices still valid on/after Nov 1, drop Oct 25 one-offs.
NOTICES_DROPPED = ['2027 Candidate Information Sheets', 'Annual Membership Meeting (Second Notice)', 'Important Update: Replacement Payment Coupon Booklets', 'North Clubhouse rooms closed', '2nd Christmas Golf Cart Parade', 'Landscaping Service Delayed Due to Weather', '2027 Election Candidates', 'Golf Course Closed', 'Want to be involved in Candidates Night?', 'Corn Hole Equipment', 'Thinking of Running for the HOPH Board?', 'Holiday Cruisers luggage drop off and shuttle volunteers', 'Mahjong cancelled for December', 'Must drop off your holiday cards by Friday, December 18th', 'Recycling', 'Election Inspectors', 'Holiday Guests and Overnight Parking', 'South Coffee and Christmas Breakfast', 'Thanksgiving Holiday Schedule', 'Spectrum Fiber Upgrade', 'Pianist Needed for Cantata Ensemble', 'New Valet Trash Service', 'Serving on the Palm Hill Board of Directors', 'Correction: I got it Game Night', 'Singing Ensemble for Christmas Cantata', 'Palm Hill Annual Golf Cart Parade', 'Christmas Golf Cart Route', 'Amazon Scam Email', 'North Irrigation Down', 'Exercise Class', 'Taste of Golf Instructions', 'Ladies Christmas Luncheon', 'Chair Yoga class canceled', 'South Potable Water Shut off (rescheduled)', 'December Link Deadline', 'Senior Empowerment Lunch & Learn', 'Worship Service', 'How to access the Palm Hill Community Channel', 'Missing Amazon Package', 'South Potable Water Shut off', 'Social Shuffle', "Palm Hill Men's Golf Association Meeting", 'Spaghetti Tickets - Still Available', 'A convenient way to send holiday cards for Palm Hill residents', 'North Clubhouse Ice Machine Moved', 'Library Closed starting the week of October 26th', 'Help with maintaining Sanitation Field', 'Please observe important stop sign rules', '2027 South Rec Club Seeking Officers', 'Couples Golf League', 'Swimming Pool Food and Beverage Rules', 'November Coffee and Pancake Volunteers', 'Shuffleboard Season Reminders', 'Taste of Golf', 'Info from Linda', 'Fireside Chat']                             # Dec 4 letter; ran Dec 6 (R177)
# R130 / R155 (Steven, Nov 30, 2026 7:52 AM ET, chat: "Four notices r ok"): a notice that ran in the previous
# sent issue (Nov 29, frozen at pages/archive/issues/2026-11-29.html) stays off this issue unless Steven keeps it
# by name. Approved keep-list: Spectrum Fiber Upgrade, New Valet Trash Service, Palm Hill Annual Golf Cart Parade,
# Christmas Golf Cart Route. Same message: "No volunteer notice" -- do not add a South volunteer notice; the four
# expired Nov 29 notices stay dropped (South Coffee, Ladies Luncheon, Pianist Needed, 2027 South Rec Officers).
# Inbox since Fri Nov 27: no new Webmaster, RPM, Megan, committee agenda, or chair-report items to add after the Nov 29 send.
NOTICES_KEEP_APPROVED = 'Steven Leonowicz, Nov 30, 2026 7:52 AM ET, chat: "Four notices r ok"'
NOTICES_NO_VOLUNTEER_APPROVED = 'Steven Leonowicz, Nov 30, 2026 7:52 AM ET, chat: "No volunteer notice"'
# Dec 3 2026 12:30 PM ET (Steven, chat "6 y"): Spectrum and New Valet Trash Service leave the keep-list.
# Dec 13 review copy: no keep-list yet (Steven decides). R130 drops every Dec 6 notice; still-valid ones are listed for him in the PR
# (holiday cards Dec 18, Election Inspectors Dec 18, Holiday Guests parking, Mahjong December, Recycling, Cruisers return Dec 16).
# R190 (Steven, Dec 11 2026, chat pt2255u: "all" to "Which Dec 6 notices to bring back"): the six still-current Dec 6 notices
# return on Dec 13 by name (R130 keep-list). HOPH Board (deadline Dec 11), Golf Cart Parade and Route (Dec 12) and Fireside Chat
# stay dropped (not offered; expired or R177). Bill Bender's Christmas Greeting Reminder did not run Dec 6 and stays off (R171).
# Dec 20 DRAFT keep-list (two-issue rule; pending Steven): the Dec 13-new notices that are still current run a second week.
# Golf Course Closed (Dec 16-17) is past. The R190 Dec 6 keep-list notices have run two issues (Dec 6, Dec 13) and drop.
# Dec 27: R130 as written -- every Dec 20 Community Notice drops unless Steven keeps it by name. Keep-list empty (none named yet).
# Steven, Jan 1, 2027 10:41 PM ET (Jan 3 proof decisions): keep only North Laundry Room Now Open. Vantaca Web Portal Access
# Outside N. America, Exercise Class - Holiday Cancellation and No Intermediate Yoga drop from this issue (R130); their detail pages and archive entries stay.
NOTICES_KEEP_FROM_PREVIOUS = ['North Laundry Room Now Open']
NOTICES_KEEP_APPROVED = 'Steven Leonowicz, Jan 1, 2027 10:41 PM ET: keep North Laundry Room Now Open; drop Vantaca Web Portal Access Outside N. America, Exercise Class - Holiday Cancellation and No Intermediate Yoga'
R60C_ICE_NOTICE = False               # the ice machine notice is dropped for Nov 1
DRYRUN_OK = True                      # PHNEWS_DRYRUN=1 lists content guards as TODOs (workspace only)
LOCKED = {'NOTICES_EXPECTED': ['Cornhole Tournament', 'Jigsaw Puzzles', 'Golf Information', 'Updates from Linda Keehl', 'North Laundry Room Now Open'], 'CHAIR_EXPECTED': {'Planning and Environmental Committee': 'The laundry is just about ready for the machines to go in.', 'Golf Advisory Committee': 'Fairways have been seeded.'}}

# =====================================================================================================================
# CARRIED FROM OCT 25 (Steven to review) -- coding batch 5 moved every per-issue item out of builder/core/ into the content
# files. Everything from here to the end of this file is the Oct 25 content, copied unchanged so the Nov 1 dry run stays
# byte-identical. Nothing below is approved Nov 1 content: replace or drop each section when Nov 1 content is decided.
# =====================================================================================================================
# ---------- Events (1): Upcoming/This Week event text, links and More → pages (R21/R23/R56) ----------
# Event detail rewritten from the calendar "info" (no personal phone numbers or home addresses).
EVENT_DETAIL = {
    "Blue Sky Shuffleboard Home game": "Residents or players only (not open to drop-ins).",

    # Dec 27: Sat Jan 9, 2027 Big Red Bus (2 buses) enters the Next Week window. Detail = the calendar info text, verbatim.
    "Big Red Bus (2 buses)": "2 buses, 8 spaces each, arrive 9am leave 3pm",
    # Dec 3 2026 calendar re-pull (new Dec 7 listing, pulled by the live build): detail = the calendar info text, verbatim (no phone or address in it).
    "Holiday Cruise Bus Departure": "Bus driver and stevedore tips covered. Conserve parking. Answer health questions on Royal Caribbean app the day before. Questions: Mickey Bontrager or Tony Ciaramitaro.",
    "Mount Dora Trip": "Bus loads at 8:00 AM for the arts and crafts festival, with an optional boat ride on the lake. $35 per seat, payable at coffee; the calendar shows about 12 seats left.",
    "Halloween Golf Cart Parade": "Line up at the North Clubhouse at 6:30 PM for the 7:00 PM parade to the South Clubhouse; it takes about 1½ hours. Charge golf-cart batteries fully.",
    "Halloween Dance Party": "Doors open at 6:15 PM with no assigned seating. The tickets are sold out as of now. Bring a treat to share for table-to-table trick-or-treating.",  # Steven Oct 17 10:29 PM: sold-out wording restored (Linda, Oct 8)
    "Senior Empowerment Luncheon": "The luncheon runs 10:00 AM to 1:00 PM; the room is booked from 9:15 AM for set-up. Pre-registration is required.",
    "North Clubhouse Craft Fair": "Crafters can rent a table for $20, 9:00 AM to 1:00 PM. See the club calendar for who to contact to book.",
    "Veterans Day Program": "Program at the South Clubhouse; check the club calendar for later details.",
    "Pot Luck Supper": "Doors open at 5:00 PM; dinner is at 5:30 PM. Bring your own table setup and drink.",
    "MESCO Spaghetti Dinner Fundraiser": "Doors open at 4:30 PM; dinner is served at 5:00 PM. The $12 donation covers bread and butter, salad, spaghetti and meatballs, dessert and coffee; BYOB for other drinks. Tickets are sold at both coffees until Monday morning, Nov 9; none at the door.",
    "Fall Festival": "Music and food trucks on the South Lawn and Patio.",
    "Cantata rehearsal": "To accommodate those attending the Fall Festival, this weekend's rehearsal will take place at 7:00 p.m. in the North Clubhouse.",
    "Christmas Golf Cart Parade": "Line up 5:30 PM in front of the North Clubhouse. Ending at South Clubhouse. Batteries should be fully charged. Parade takes 1.5 hours to complete.",
    # Steven Oct 26 2026 11:49 AM: use the calendar's organizer (Mickey Bontrager) for now; detail = calendar listing, light edit (2:00 -> 2:00 PM)
    "Thanksgiving Dinner": "Dinner served at 2:00 PM.",
    "Bookclub:Foster by Claire Keegan": "Book club discussion of Foster by Claire Keegan.",
    "Bocce Party": "Sign up at either clubhouse or by calling Pat Foor or Joe Cothran. Join us for the fellowship and fun!",
    "Taste of Golf": "Free. New golfers and residents welcome; golf teachers on each hole, treats and a hot dog on the Pro Shop patio. Sign up at the Pro Shop, North or South Clubhouse.",
    "Bookclub Lunch at Irish Pub": "Members and those joining book club only.",
    "December Cruise Information Meeting": "Information meeting for everyone going on the December cruise. Questions: Tony Ciaramitaro.",
    "Bridge Club": "Moved due to Haunted House",
    # Nov 22 BOX-ONLY TEST (calendar pull cal-20261115-1412; light edits of the calendar listing, flagged for Steven):
    # the Bazaar listing's home phone is left out (not OK'd for print), same as the Oct 31 North Clubhouse Craft Fair row.
    "North Clubhouse Bazaar": "Rent a table for $20 to sell your goods, 9 a.m. to 1 p.m. Christmas decorations welcome as donations. See the club calendar for who to contact to book.",
    "Bookclub activity.  Lunch at a Vietnamese Restaurant": "Lunch before book club, on the same day as the discussion in the South Hall instead of 12/10. Members only.",
    # Nov 20 2026 calendar re-pull: one-off Hoss Collar Shuffle (Sun Nov 22). The listing's personal phone is left out
    # (not OK'd for print), same as the North Clubhouse Bazaar row. Wording is the calendar info minus the contact line.
    "Hoss Collar Shuffle": "New players arrive 6:00pm to learn the basics. Cost $1, bring exact amount. Wear closed toe shoes. All levels welcome.",
    # Same pull: new off-site book-club lunch on Jan 21, 2027. Detail = calendar info, verbatim.
    "Bookclub Activity.  Lunch at a seafood restaurant TBA": "For members and those wishing to join bookclub. Book discussed on 1/14:  Remarkably Bright Creatures by VanPelt.",
    # Nov 21 2026 4:04 PM ET calendar re-pull: one-off Free Golf Lessons (Sun Dec 6). Calendar info, verbatim.
    "Free Golf Lessons": "Everyone welcome. Bring golf clubs. Instructors: Caroline Zimmerman & Chuck Barovian. Questions: contact Caroline Zimmerman.",
    # Nov 23 2026 early-draft calendar pull (cal-20261123-0148): one-off Nativity Pageant (Sun Dec 6). Calendar info, verbatim.
    "Nativity Pageant": "In place of the December Worship Service.",
    # Nov 26 2026 calendar re-pull: one-off Hoss Collar (Sun Nov 29). Same listing text as the Nov 22 Hoss Collar
    # Shuffle row; the personal phone is left out (not OK'd for print). Wording is the calendar info minus the contact line.
    "Hoss Collar": "New players arrive 6:00pm to learn the basics. Cost $1, bring exact amount. Wear closed toe shoes. All levels welcome.",
    # Same pull: one-off Fireside Chat (Wed Dec 2). Calendar info, verbatim.
    "Fireside Chat": "Informal Q&A as per webblast.",
    # Dec 4 2026 9:57 AM ET calendar re-pull (cal-20261204-0957): NEW one-off Sun Dec 6, 4:00-6:00 PM, North Clubhouse (organizer
    # Mollie Cardno, booking 120626-1600-NCH). Detail = the calendar info text, verbatim (no phone or address in it).
    '"Love Came Down" - A Christmas Story (Cantata)': "An hour of music and narration, ending with Silent Night and a candle-lighting outside the Clubhouse. No tickets needed.",
}
EVENT_EXTRA_SRC = {"Halloween Golf Cart Parade": BASE + "2026-09-18-halloween-golf-cart-parade-notice.html",
                   "Halloween Dance Party": BASE + "2026-10-08-info-from-linda-notice.html",
                   "Taste of Golf": BASE + "2026-11-10-taste-of-golf-instructions-notice.html",
                   "Cantata rehearsal": BASE + "2026-11-13-singing-ensemble-christmas-cantata-notice.html",
                   "Christmas Golf Cart Parade": BASE + "2026-11-13-palm-hill-annual-golf-cart-parade-notice.html",
                   # Sat Oct 31 6 PM sweep (staged pending Steven): R56 -- calendar row + Webmaster reminder notice (calendar facts only, More -> notice)
                   "Senior Empowerment Luncheon": BASE + "2026-10-31-senior-empowerment-lunch-and-learn-notice.html"}
EVENT_LINK = {
    "Candidates Night": ("More →", BASE + '2026-12-29-candidates-night-notice.html'),
"Halloween Dance Party": ("More →", BASE + "2026-10-31-halloween-dance.html"),
              "Mount Dora Trip": ("More →", BASE + "2026-10-24-mount-dora-trip.html"),
              "MESCO Spaghetti Dinner Fundraiser": ("More →", BASE + "2026-11-14-mesco-spaghetti-dinner-fundraiser.html"),
              "Thanksgiving Dinner": ("More →", BASE + "2026-11-26-thanksgiving-dinner.html"),
              "Thanksgiving/Friendsgiving Dance": ("More →", BASE + "2026-11-21-thanksgiving-friendsgiving-dance.html"),  # R114 (Steven Nov 4 2026 8:50 PM)
              "Bocce Party": ("More →", BASE + "2026-10-28-bocce-party.html"),
              "Taste of Golf": ("More →", BASE + "2026-11-10-taste-of-golf-instructions-notice.html"),
              "Senior Empowerment Luncheon": ("More →", BASE + "2026-10-31-senior-empowerment-lunch-and-learn-notice.html"),
              "Cantata rehearsal": ("More →", BASE + "2026-11-13-singing-ensemble-christmas-cantata-notice.html"),
              "Christmas Golf Cart Parade": ("More →", BASE + "2026-11-13-palm-hill-annual-golf-cart-parade-notice.html"),
              "Christmas Social Hour": ("More →", BASE + "2026-12-16-christmas-social-and-sing-a-long-notice.html")}   # Dec 20 (Steven Dec 18 7:09 PM ET): Webmaster "Christmas Social and Sing-a-Long" copy page   # Sat Oct 31 6 PM sweep (staged, R56)      # existing Webmaster copy page (gotwicz 1a13d9d5ef6e178f)
# R21: full calendar listing text for the More → page. Personal phone numbers are not printed, EXCEPT on event pages Steven
# has explicitly OK'd (PHONE_OK_PAGES; Bocce Party approved Oct 16 11:37 PM). Issue summaries never carry them.
PHONE_OK_PAGES = {"Bocce Party", "Thanksgiving/Friendsgiving Dance"}  # Dance: Steven Nov 4 2026 8:50 PM (R114)
# R114: More → event pages whose OK'd phone numbers must be tap-to-call (tel:) links on the page.
EVENT_PAGE_TEL = [("Thanksgiving/Friendsgiving Dance", "269-317-6890", "2026-11-21-thanksgiving-friendsgiving-dance.html")]
EVENT_PAGE = {"Bocce Party": ("2026-10-28-bocce-party.html",
    ["Sign up at either clubhouse or by calling Pat Foor (727-631-3372) or Joe Cothran (727-512-1185). Join us for the fellowship and fun!",  # PHONE_OK_PAGES
     "Rescheduled from 4:00 PM to 6:00 PM (6:00 to 7:00 PM)."]),
    # R21 calendar re-pull Sat Oct 17 1:47 PM: start moved 4:00 PM -> 5:00 PM; the More → page date line now comes from the calendar
    "MESCO Spaghetti Dinner Fundraiser": ("2026-11-14-mesco-spaghetti-dinner-fundraiser.html",
    ["Doors open at 4:30 PM; dinner is served at 5:00 PM. The $12 donation covers bread and butter, salad, spaghetti and meatballs, dessert and coffee; BYOB for other drinks. Tickets are sold at both coffees until Monday morning, Nov 9; none at the door."]),
    # R21/R82 (Steven Oct 26 2026 11:49 AM): calendar listing text (booking 112626-1200-SMH), names exactly as the calendar gives them
    "Thanksgiving Dinner": ("2026-11-26-thanksgiving-dinner.html",
    ["Dinner served at 2:00 PM. Mickey Bontrager, Elroy Bontrager, Kate and Jeff Wesolowski."]),
    # R21/R114 (Steven Nov 4 2026 8:50 PM): calendar listing text exactly (booking 112126-1800-NCH); phone OK'd, tap-to-call
    "Thanksgiving/Friendsgiving Dance": ("2026-11-21-thanksgiving-friendsgiving-dance.html",
    ["Music by Zone II (60s, 70s & 80s). Tickets $8 per person at coffee hours or call Mollie Cardno 269-317-6890; assigned seating when purchased."])}

# ---------- Events (2): INFO_COVERED, TITLE + Oct 20/22 calendar re-pull additions (folded into data) ----------
INFO_COVERED = {
    "Blue Sky Shuffleboard Home game",
"Big Red Bus (2 buses)",  # Dec 27: summary carries the whole listing
                "Holiday Cruise Bus Departure", "Halloween Golf Cart Parade", "Senior Empowerment Luncheon", "North Clubhouse Craft Fair", "Pot Luck Supper", "Fall Festival",
                "Veterans Day Program", "Bookclub:Foster by Claire Keegan",
                "Bookclub Lunch at Irish Pub", "December Cruise Information Meeting", "Bridge Club",
                "North Clubhouse Bazaar", "Bookclub activity.  Lunch at a Vietnamese Restaurant",
                "Hoss Collar Shuffle", "Bookclub Activity.  Lunch at a seafood restaurant TBA",
                "Free Golf Lessons",
                "Nativity Pageant",
                "Hoss Collar", "Fireside Chat",
                '"Love Came Down" - A Christmas Story (Cantata)'}  # Nov 26 calendar re-pull: listing text only (phone left off Hoss Collar)
TITLE = {"Bookclub:Foster by Claire Keegan": "Book Club: Foster by Claire Keegan", "Bookclub Lunch at Irish Pub": "Book Club Lunch at Irish Pub",
         "Bookclub activity.  Lunch at a Vietnamese Restaurant": "Book Club Lunch at a Vietnamese Restaurant", "December Bookclub": "December Book Club",
         "Bookclub Activity.  Lunch at a seafood restaurant TBA": "Book Club Lunch at a seafood restaurant TBA"}   # Nov 22; Jan 21 lunch from Nov 20 calendar re-pull
# R143 (Steven Nov 21 2026 4:02 PM ET): dated events that are on Tony's club calendar belong in the
# calendar sections, not Community Notices. These notices also describe a calendar-dated event, but
# Steven has already approved them as Community Notices; leave them until he applies R143 to them.
R143_KEEP_AS_NOTICE = {
    "Cornhole Tournament",  # Steven, Jan 1, 2027 9:05 PM ET: agreed to add the new Jan 1 reminder as a Community Notice as well as the calendar event.
    "Palm Hill Annual Golf Cart Parade",  # calendar: Christmas Golf Cart Parade, Dec 12; R56 More -> existing notice. R155 approved keep (Steven Nov 30 7:52 AM ET)
}

# Oct 25: events new to the issue window (calendar re-pull Oct 20 2:40 PM). Detail = the calendar listing text (light edits only).
# Calendar re-pull Oct 22 7:55 PM: new one-off Bridge Club (Oct 26, Pool Room South); detail = its calendar listing text verbatim
# (batch 5: these additions were EVENT_DETAIL.update / EVENT_LINK[...] = ... statements; folded into the data above, same order)

# ---------- Meetings: committee/board extras, notes and agenda/report overrides (R62/R62b/R62c) ----------
# Steven, Oct 16 (MEETING-SOURCES-COMPARE.md): Finance from agenda email (no Zoom link yet); Palm Hill dates for Nov conflicts, flagged TBC
# R86/R87 (Steven Oct 30 2026 11:21 AM "follow the Palm Hill calendar"): no MTG_EXTRA rows -- the calendar now shows the Nov 18
# Board of Directors meeting RESCHEDULED (moved to Fri Nov 20, 1:00 PM, which the calendar lists CONFIRMED). Was: Nov 18 TBC row.
MTG_EXTRA = []
# R87b (same message): the calendar's "Board Meeting" (Meetings category, e.g. Thu Nov 5 1:00 PM) is a board meeting too.
MEETINGS_NAME_RE_EXTRA = r"\bboard meeting\b"
# Steven Oct 30 2026 11:30 AM: B&G Nov 10 calendar date is firm -- "(date to be confirmed)" note removed.
MTG_NOTE = {}
# STYLE-RULES R86 (Steven Oct 27 2026 2:24 PM; Tony Oct 26 "Calendar dates only works for me"): from Nov 1 the Palm Hill calendar
# rules meeting dates/times. R62/R62b/R62c overrides released for Nov 1: no override keys (Finance = calendar Mon Nov 16, 10:00 AM;
# P&E = calendar Tue Nov 10, 12:30 PM). Agenda/report differences are listed by scripts/meeting_conflict_report.py.
MTG_OVERRIDE = {}
MTG_OVERRIDE_SOURCE = {}
# STYLE-RULES R87 (Steven Oct 27 2026 2:24 PM, Tony's option (c)): every meeting in the Meetings window, repeats and all.
MEETINGS_ALL_IN_WINDOW = True

# ---------- Community Notices (1): Tony's Facebook group notice (top row) ----------
# (title, text, source label, source href or None, listen href or None)
TONY_FB_PLACEHOLDER = False  # set False Saturday once Tony's wording (due Fri Oct 16, palmhillblast) is pasted below
TONY_FB = ("Join the Palm Hill Residents Group on Facebook", None)  # Tony's wording arrived Fri Oct 16 (palmhillblast); verbatim
FBURL = "https://www.facebook.com/groups/720846344400510"
# R60 (Steven Oct 21 8:34 PM): live published Oct 18 URLs (publish_oct18 MAP), never pages/previews/ or #listen-pending
FBQR = "https://palmhillnews.vercel.app/pages/assets/phnews/2026-10-18/fb-group-qr.png"
FBPAGE_NOTICE = "https://palmhillnews.vercel.app/pages/2026-10-18-facebook-group-notice.html"
FBPAGE_DYK = "https://palmhillnews.vercel.app/pages/2026-10-18-did-you-know-facebook-group.html"
FB_LISTEN = "https://palmhillnews.vercel.app/pages/2026-10-18-notice-join-the-palm-hill-residents-group-on-facebook.html?listen=1"  # as in the approved Oct 18 issue
TONY_FB_TXT = ('Palm Hill now has a private Facebook group just for residents, with park news, event reminders and photos posted by the admins (comments are turned off). '
    'Every request is checked against the member directory, so use the address and email the Office has for you, answer all 3 questions, or Facebook will turn the request down. '
    f'Search Facebook for &quot;Palm Hill Country Club - Residents Only Group&quot; or join here: <a href="{FBURL}" style="color:{G};">{FBURL}</a>'
    f'<br><a href="{FBPAGE_NOTICE}" style="color:{G};font-size:14px;">Full notice with QR code to scan →</a>')
TONY_FB_SOURCE = "Tony Ciaramitaro, Communications Chair"

# ---------- Community Notices (2): Webmaster source-email copy pages (L27/L29), verbatim ----------
WM_COPY_PANCAKES = "2026-10-15-november-pancakes-and-coffee-volunteers-notice.html"   # gotwicz 1a13ffdbd4141bdd
WM_COPY_SHUFFLE = "2026-10-12-shuffleboard-information-notice.html"                   # gotwicz 1a13200e1dcdde48
WM_COPY_GOLF = "2026-10-14-taste-of-golf-notice.html"                                  # gotwicz 1a13d9d5ef6e178f
WM_COPY_SANIT = "2026-10-22-sanitation-field-notice.html"                            # gotwicz 1a164e859613b210 (Steven Oct 23 5:09 AM, A)
WM_COPY_COUPLES = "2026-10-20-couples-golf-league-notice.html"                        # gotwicz 1a15c9dca2aac0fc (Steven Oct 23 5:09 AM, C)
WM_COPY_LIBRARY = "2026-10-22-library-closed-notice.html"                             # gotwicz 1a164ed6011d050d (Steven Oct 23 6:38 PM)
WM_COPY_STOP = "2026-10-21-stop-sign-rules-notice.html"                                # gotwicz 1a15eb6fba34f8ab (Steven Oct 23 6:38 PM; RPM duplicate ignored)
WM_COPY_SOUTHREC = "2026-10-21-south-rec-club-seeking-officers-notice.html"            # gotwicz 1a15eb2704b3f9a0 (Steven Oct 23 6:38 PM; image-only email)
# Steven Oct 30 2026 8:29 PM: five Oct 29 Palm Hill emails (gotwicz) added as Community Notices (R93 date lines, source wording)
WM_COPY_AMAZON = "2026-10-29-missing-amazon-package-notice.html"                       # gotwicz 1a188f3c35f60e0b
WM_COPY_WATER_S = "2026-10-29-south-potable-water-shut-off-notice.html"                # gotwicz 1a188c43d05d7df5 (RPM #XN9409838)
WM_COPY_SOCIAL_SHUFFLE = "2026-10-29-social-shuffle-begins-notice.html"                # gotwicz 1a188b1bcff509fa
WM_COPY_MENS_GOLF = "2026-10-29-mens-golf-association-meeting-notice.html"             # gotwicz 1a1882f2503385a3
WM_COPY_SPAGHETTI = "2026-10-29-spaghetti-tickets-still-available-notice.html"         # gotwicz 1a1880b577f20ce7
# Sat Oct 31 2026 morning sweep (STAGED in a draft PR, pending Steven's OK): two Fri Oct 30 evening Webmaster emails (leonowicz)
WM_COPY_LINK_DEC = "2026-10-30-december-link-deadline-notice.html"                     # leonowicz 1a18f12ee530aafa (Lisa Bria)
WM_COPY_CHANNEL = "2026-10-30-palm-hill-community-channel-xumo-notice.html"            # leonowicz 1a18f3dd208ede75 (Gail Stott)
# Sat Oct 31 2026 6 PM deadline sweep (STAGED in a draft PR, pending Steven's OK): three Sat Oct 31 Webmaster emails (leonowicz)
WM_COPY_CORNHOLE = "2026-10-31-cornhole-tournament-notice.html"                        # leonowicz 1a1928943f130516 (image-only flyer)
WM_COPY_SENIOR_LL = "2026-10-31-senior-empowerment-lunch-and-learn-notice.html"        # leonowicz 1a1923d6204ee46a (Bonnie Swanson)
WM_COPY_WORSHIP = "2026-10-31-worship-service-notice.html"                             # leonowicz 1a191d8809626222 (Claudia Hartz)
# Nov 15 sweep (Thu Nov 12 2026). Verbatim bodies; the per-recipient unsubscribe line is left out. gotwicz Gmail.
WM_COPY_IRRIGATION = "2026-11-12-north-irrigation-down-notice.html"           # gotwicz 1a1d0bfbee7da9ec Thu Nov 12 12:13 PM ET (RPM #XN9559224)
WM_COPY_EXERCISE = "2026-11-10-exercise-class-beginning-notice.html"          # gotwicz 1a1c8d83f9657711 Tue Nov 10 11:22 PM ET
WM_COPY_TOG_INSTR = "2026-11-10-taste-of-golf-instructions-notice.html"       # gotwicz 1a1c6a3df667d596 Tue Nov 10 12:20 PM ET
WM_COPY_LADIES_LUNCH = "2026-11-09-ladies-christmas-luncheon-notice.html"     # gotwicz 1a1c1e454ceb4faf Mon Nov 9 2:58 PM ET
IRRIGATION_TITLE = "North Irrigation Down"   # RPM subject "[#XN9559224] Message from Home Owners of Palm Hill, Inc - North Irrigation Down"
IRRIGATION_BODY = "The irrigation system in the North section has been temporarily shut down due to a damaged riser. Our maintenance team is assessing the damage and will make repairs as soon as possible."
EXERCISE_TITLE = "Exercise Class"            # R93: subject "Exercise Class Beginning Tuesday, November 17th" -- date words stay off the title
EXERCISE_BODY = "The winter session of the Exercise Class will begin on Tuesday, November 17, 2026 at 9am, North Clubhouse."
EXERCISE_DATE = "Begins: Tuesday, November 17, 2026 at 9am · North Clubhouse"
TOG_INSTR_TITLE = "Taste of Golf Instructions"
TOG_INSTR_BODY = "These are the initial instructions for all participants of Taste of Golf."
TOG_INSTR_BULLETS = ["Groups are posted at the Pro Shop, North and South Clubhouses.",
    "Each assigned group is identified by the name of the leader.",
    "Leaders will be identified with signs to welcome you.",
    "Meet at the parking lot behind The Pro Shop on November 18th at 10:00AM.",
    "Only you and your cart are allowed in the parking lot.",
    "Your Car must be Parked in Another Location.",
    "Bring your golf clubs and golf cart if you are using them.",
    "You will receive all further instructions when you arrive for your fun day."]
TOG_INSTR_DATE = "Meet: November 18th at 10:00AM · parking lot behind The Pro Shop"
LADIES_LUNCH_TITLE = "Ladies Christmas Luncheon"   # R93: subject "December 2, 2026 Ladies Christmas Luncheon" -- date stays off the title
LADIES_LUNCH_BODY = ("If you would like to purchase tickets for the 12/2/26 Ladies Christmas Luncheon at The Bayou Club, please contact me ASAP before they are sold out. "
    "This year we'll be enjoying a delicious Italian buffet.  Tickets are $32 each and are selling fast.  Contact Sandy Obi at (585)797-4299.")
LADIES_LUNCH_DATE = "Luncheon: 12/2/26 · The Bayou Club"
CAROLYN_BOARD_TITLE = "Serving on the Palm Hill Board of Directors"
CAROLYN_BOARD_BODY = "A board member is the guardian of your community, assets, and lifestyle."
CAROLYN_BOARD_DATE = "First published: November 2026"
CAROLYN_BOARD_PAGE = "2026-11-carolyn-story-serving-on-the-board.html"
# Sat Nov 14 2026 9:38 AM ET (Steven 4:45 PM ET: add then end changes). Webmaster correction (Gail Stott),
# gotwicz 1a1daad5c262bccb. Verbatim body except the source typo "Noeth", corrected to "North" at Steven's direction
# (R133c, Steven Nov 15 2026 ~11:13 AM ET, told Tony and Susan by email). Unsubscribe left out.
# Fresh calendar pull cal-20261114-1648.json already has I Got It on Wed Nov 18, 6:30 PM, North Main Hall
# (info: "Changed from South") and cancels Mon Nov 16 ("Entered in error"). No extra calendar/event row (R42
# calendar-row exception; I Got It stays on the Recurring pages, L09). Community Notice carries the correction
# in the newsletter itself (R42 / R125). Linda Baun's Nov 13 9:11 PM ET "Tonight" reminder is not added (stale).
WM_COPY_GAME_NIGHT = "2026-11-14-correction-i-got-it-game-night-notice.html"
GAME_NIGHT_TITLE = "Correction: I got it Game Night"   # R93: subject "Correction:  I got it Game Night is Wednesday at 6:30 in the NCH" -- date/time/place stay off the title
GAME_NIGHT_SUBJECT = "Correction:  I got it Game Night is Wednesday at 6:30 in the NCH"
GAME_NIGHT_BODY = "Correction:  I got it Game Night is this Wednesday at 6:30 in the North Clubhouse."   # R133c: source "Noeth" -> "North" (Steven Nov 15 2026)
GAME_NIGHT_DATE = "Game Night: this Wednesday at 6:30 in the North Clubhouse"
GAME_NIGHT_SENT = "Saturday, Nov 14, 2026, 9:38 AM ET"
# R133c (Steven Nov 15 2026 ~11:13 AM ET, told Tony and Susan by email): source typos corrected at Steven's direction.
# (wrong word, Steven's word, who/when). run_checks fails if the wrong word is in the preview, SEND, or a notice page.
SOURCE_TYPO_FIXES = [("Noeth", "North", "Steven Nov 15 2026, Game Night correction notice")]
# Fri Nov 13 2026 sweep (Steven approved adding these Webmaster emails). Verbatim bodies; unsubscribe left out. gotwicz Gmail.
# Parade + route emails are image-only flyers (club-site images); transcribed text is only what is clearly printed.
WM_COPY_CANTATA = "2026-11-13-singing-ensemble-christmas-cantata-notice.html"   # gotwicz 1a1d72de67a369a3 Fri Nov 13 12:30 PM ET (Mollie Cardno)
WM_COPY_PARADE = "2026-11-13-palm-hill-annual-golf-cart-parade-notice.html"     # gotwicz 1a1d63b9403c2f14 Fri Nov 13 10:36 AM ET (image-only flyer)
# Dec 3 2026 (R163): Golf Fore the Cause flyer copy page and club-hosted image (details in the Dec 3 block above WM_COPIES)
WM_COPY_GOLFFORE = "2026-12-02-golf-fore-the-cause-notice.html"
GOLFFORE_IMG = "https://www.palmhillcountryclub.net/editor_upload/Image/GolffortheCause.png"
WM_COPY_ROUTE = "2026-11-13-christmas-golf-cart-route-notice.html"              # gotwicz 1a1d6405a331ef88 Fri Nov 13 10:38 AM ET (image-only map)
WM_COPY_SCAM = "2026-11-12-amazon-scam-email-notice.html"                       # gotwicz 1a1d214b00d8d6ce Thu Nov 12 1:29 PM ET (Bob Newport)
CANTATA_TITLE = "Singing Ensemble for Christmas Cantata"
CANTATA_BODY = "Share your singing talents with us as the Palm Hill Christmas Cantata Ensemble begins rehearsing this Sunday! To accommodate those attending the Fall Festival, this weekend's rehearsal will take place at 7:00 p.m. in the North Clubhouse. The Cantata will be presented on Sunday, December 6th at 4:00 p.m. in the North Clubhouse, celebrating the true meaning of Christmas through song and narration."
CANTATA_DATE = "Rehearsal: this weekend at 7:00 p.m. in the North Clubhouse · Cantata: Sunday, December 6th at 4:00 p.m. in the North Clubhouse"
SCAM_TITLE = "Amazon Scam Email"
SCAM_BODY = "You may have received an email from Bob Newport today requesting you to purchase an Amazon Gift Card for him. It is a SCAM. When ever getting an email like this please get in contact with the person you received the email from first before doing anything."
PARADE_TITLE = "Palm Hill Annual Golf Cart Parade"
PARADE_IMG = "https://www.palmhillcountryclub.net/editor_upload/Image/7112E469-713E-427C-A764-6C9A2CE4F4FA.png"
PARADE_ALT = "Palm Hill Annual Christmas Golf Cart Parade. December 12th, 2026. Line up 5:30 PM in front of the North Clubhouse. Ending at South Clubhouse. Batteries should be fully charged. Parade takes 1.5 hours to complete."
PARADE_TEASER = "December 12th, 2026. Line up 5:30 PM in front of the North Clubhouse. Ending at South Clubhouse. Batteries should be fully charged. Parade takes 1.5 hours to complete."
PARADE_DATE = "Parade: December 12th, 2026 · Line up: 5:30 PM in front of the North Clubhouse · Ending at South Clubhouse"
ROUTE_TITLE = "Christmas Golf Cart Route"
ROUTE_IMG = "https://www.palmhillcountryclub.net/editor_upload/Image/IMG_2330.png"
# R133 / R133b (Steven Nov 15 2026 ~11:13-11:15 AM ET, told Tony and Susan by email): the map text was OCR'd from the hand-drawn
# image and carried the wrong ZIP (33770) and office phone (554-6799) plus the handwritten START / END labels. Official facts:
# 1800 Seminole Boulevard, Largo, Florida 33778; office (727) 581-8729 (Residents Reference Guide). Map image unchanged; labels not transcribed.
ROUTE_ALT = "Hand-drawn route on the Palm Hill Country Club map. Palm Hill Country Club, 1800 Seminole Boulevard, Largo, Florida 33778, Office: (727) 581-8729."
ROUTE_TEASER = "Palm Hill Country Club, 1800 Seminole Boulevard, Largo, Florida 33778. Office: (727) 581-8729."
# Sat Nov 7 2026 morning sweep (draft, before Susan's proof). Verbatim bodies; unsubscribe already absent.
WM_COPY_CHAIR_YOGA = "2026-11-07-chair-yoga-class-canceled-notice.html"                 # gotwicz 1a1b5cc77232729c Sat Nov 7 6:37 AM ET
WM_COPY_WATER_1111 = "2026-11-06-south-potable-water-shut-off-rescheduled-notice.html"  # gotwicz 1a1b174eb713f7a4 Fri Nov 6 10:23 AM ET (supersedes the 10:00am wording)
CHAIR_YOGA_TITLE = "Chair Yoga class canceled"   # R93: subject "Chair Yoga class canceled Monday" — date word stays off the title
CHAIR_YOGA_BODY = "The chair yoga class for Monday, November 9, is cancelled. Classes will resume November 16 at 9:15 a.m., South Clubhouse."
CHAIR_YOGA_DATE = "Cancelled: Monday, November 9 · Resumes: November 16 at 9:15 a.m., South Clubhouse"
WATER_1111_TITLE = "South Potable Water Shut off (rescheduled)"
WATER_1111_BODY = "South Potable Water Shut off scheduled for Wednesday, November 11th @ 10:00am has been rescheduled to shut off at 2:30pm for approximately 2 hours."
WATER_1111_DATE = "Shut off: Wednesday, November 11th · Rescheduled: 2:30pm for approximately 2 hours"  # source words (November 11th, 2:30pm); R93 needs a label on each dated part
CORNHOLE_IMG = "https://www.palmhillcountryclub.net/editor_upload/Image/827E9BE2-A63E-4981-99FA-CFDD9C846292.png"
SOUTHREC_IMG = "https://www.palmhillcountryclub.net/editor_upload/Image/South_Recreation_Club_Election_Smaller.jpeg"
# R134 (Steven Nov 15 2026 11:32 AM ET, voice): OCR of a handwritten map or any handwritten content from an email is flagged
# to Steven ("Steve, I did OCR from this email. Does it look okay to you?") before it is treated as settled. Every notice on this
# issue whose copy was read off an image is listed here. handwritten=True needs ocr_approved_by_steven=True or run_checks R134
# FAILS. Set True only after Steven confirms the text (record who/when in ocr_approved_note). Printed flyers: handwritten=False.
OCR_ITEMS = [
    dict(title="Golf Fore The Cause", page=WM_COPY_GOLFFORE, image=GOLFFORE_IMG, ocr_source=True, handwritten=False,
         ocr_approved_by_steven=None, ocr_approved_note="Printed flyer (not handwritten); added to the All Events List at Steven's direction Dec 3 2026 12:42 PM ET (R163)"),
    dict(title=ROUTE_TITLE, page=WM_COPY_ROUTE, image=ROUTE_IMG, ocr_source=True, handwritten=True,
         ocr_approved_by_steven=True,
         ocr_approved_note="Steven approved corrected text Nov 15 11:34 AM ET by voice"),
    dict(title=PARADE_TITLE, page=WM_COPY_PARADE, image=PARADE_IMG, ocr_source=True, handwritten=False,
         ocr_approved_by_steven=None, ocr_approved_note="Printed flyer (not handwritten); notice added at Steven's direction Nov 13 2026 (R125)"),
    dict(title="2027 South Rec Club Seeking Officers", page=WM_COPY_SOUTHREC, image=SOUTHREC_IMG, ocr_source=True, handwritten=False,
         ocr_approved_by_steven=None, ocr_approved_note="Printed flyer (not handwritten); notice added at Steven's direction Oct 23 2026"),
    dict(title="Cornhole Tournament", page=WM_COPY_CORNHOLE, image=CORNHOLE_IMG, ocr_source=True, handwritten=False,
         ocr_approved_by_steven=None, ocr_approved_note="Printed flyer (not handwritten); notice first added at Steven's direction Oct 31 2026; Nov 16 reminder reuses this page (Steven Nov 20 2026 6:33 PM ET)"),
]
# R141 (Steven Nov 20 2026 5:03 PM ET, voice): full Fed Up Trash Valet details as a Community Notice.
# RPM email gotwicz 1a1eb44bde4f4eee, Tue Nov 17 2026 3:48 PM ET, subject "New Valet Trash Service Begins December 2nd".
# Clear-bags sentence from Webmaster Bob Newport, Wed Nov 18 (1a1f09b8bf98e63b). Source wording only; R93 date off the title.
WM_COPY_VALET = "2026-11-17-new-valet-trash-service-notice.html"
VALET_TITLE = "New Valet Trash Service"
VALET_BODY = "Effective December 1, 2026, Palm Hill will begin a new valet trash and recycling service with Fed Up Trash Valet LLC."  # R18: first source sentence; first-collection sentence is on the date line and copy page
VALET_DATE = "Effective: December 1, 2026 · First collection: recycling on December 2nd"
VALET_SUBJECT = "[#XN9606941] Message from Home Owners of Palm Hill, Inc - New Valet Trash Service Begins December 2nd"
VALET_SENT = "Tuesday, Nov 17, 2026, 3:48 PM ET"
VALET_BLOCKS = [
    ("p", "Dear Palm Hill Residents,"),
    ("p", "Effective December 1, 2026, Palm Hill will begin a new valet trash and recycling service with Fed Up Trash Valet LLC. The first collection will be the recycling on December 2nd. Please review the details below."),
    ("h", "Collection Schedule"),
    ("ul", [
        "Trash: Mondays and Thursdays for the ENTIRE community (You will now have two days of collection from your home!)",
        "Recycling: Wednesdays for the ENTIRE community",
        "Collection takes place between 8:00 a.m. and 4:00 p.m. on service days.",
    ]),
    ("h", "What You Need to Do"),
    ("ul", ["Place your trash or recycling bags on the sidewalk or at the end of your driveway by 8:00 a.m. on collection days."]),
    ("h", "Items Not Accepted"),
    ("ul", [
        "Oversized items that don't fit in normal plastic kitchen bags",
        "Excessively heavy bags (If you can't pick it up, split it up)",
        "Broken glass or sharp or dangerous objects protruding from bags",
        "Hazardous, biohazardous, explosive, or other materials not allowed by law",
    ]),
    ("h", "Holiday Schedule"),
    ("p", "There is no collection on New Year's Eve and Day, Easter, Memorial Day, July 4th, Labor Day, Thanksgiving, or Christmas Eve and Day. If a scheduled pickup falls on one of these holidays, collection will take place the following day."),
    ("p", "Any questions can be directed to the Palm Hill business office at (727) 581-8729."),
    ("p", "Sincerely,"),
    ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
    ("p", "(727) 581-2662 | www.resourcepropertymgmt.com"),
    ("p", "Clear bags are still required for recycling."),
    ("p", "Bob Newport"),
]

# Steven Nov 20 2026 6:33 PM ET: add these to the Nov 22 issue (source wording only; R18 teasers; R93 date off the title).
# 1) RPM Thanksgiving holiday schedule, gotwicz 1a1fac42b6f6c314, Fri Nov 20 2026 4:02 PM ET.
WM_COPY_HOLIDAY_SCHED = "2026-11-20-holiday-schedule-trash-sanitation-field-notice.html"
HOLIDAY_SCHED_TITLE = "Thanksgiving Holiday Schedule"
HOLIDAY_SCHED_BODY = "Due to the Thanksgiving Holiday, Maintenance & Administrative offices will be off/closed Thursday, November 26 & Friday, November 27, 2026. The sanitation field will be closed both days."  # R18: first two source sentences
HOLIDAY_SCHED_DATE = "Offices and sanitation field closed: Thursday, November 26 & Friday, November 27, 2026 · Recycling: Wednesday, November 25th"
HOLIDAY_SCHED_SUBJECT = "[#XN9638266] Message from Home Owners of Palm Hill, Inc - HOLIDAY SCHEDULE-TRASH & SANITATION FIELD"
HOLIDAY_SCHED_SENT = "Friday, Nov 20, 2026, 4:02 PM ET"
HOLIDAY_SCHED_BLOCKS = [
    ("p", "Due to the Thanksgiving Holiday, Maintenance & Administrative offices will be off/closed Thursday, November 26 & Friday, November 27, 2026.  The sanitation field will be closed both days."),
    ("p", "Trash will remain normal for the week and recyclables will collected on Wednesday, November 25th for the entire park."),
    ("p", "Sincerely,"),
    ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
    ("p", "(727) 581-2662 | www.resourcepropertymgmt.com"),
]
# 0) South Coffee / Christmas Breakfast (Steven Nov 28: add Linda Keehl Webmaster
# blast of Sat Nov 28 2026 5:03 AM ET, Tony fwd 8:07 AM; start 8 AM only, no end time).
# Body is the blast wording (wrapped lines joined). The date line is start-only (R148)
# from Tony's club calendar (2026-12-01 08:00 South Coffee @ South Main Hall).
# "around 10am" stays only in the Martha Ladd contact-deadline sentence.
WM_COPY_COFFEE_XMAS = "2026-11-28-south-coffee-and-christmas-breakfast-notice.html"
COFFEE_XMAS_TITLE = "South Coffee and Christmas Breakfast"
COFFEE_XMAS_SUBJECT = "Coffee change reminder"
COFFEE_XMAS_SENT = "Saturday, Nov 28, 2026, 5:03 AM ET"
COFFEE_XMAS_DATE = "Coffee: Tuesday, December 1, 2026 · Start: 8:00 AM · Place: South Clubhouse · Call: 517-320-0302"
COFFEE_XMAS_TEASER = "I need to remind everyone that our Wed. Coffee on Dec. 2 will have to be moved to Tues. Dec. 1."  # R18: prefix of the first source sentence (3-line cap at 390px); full sentence stays on the copy page
COFFEE_XMAS_CAL_LINE = "Club calendar: Tuesday, December 1, 2026 · Start: 8:00 AM · Place: South Clubhouse · Call: 517-320-0302."  # R93 date-line words; start only (R148)
COFFEE_XMAS_BLOCKS = [
    ("p", COFFEE_XMAS_CAL_LINE),
    ("p", "Hello Palm Hill- I need to remind everyone that our Wed. Coffee on Dec. 2 will have to be moved to Tues. Dec. 1 due to a power outage planned for the south clubhouse. This coffee on the 1st is a very special coffee time. It is our yearly Christmas Breakfast with- raffles, prizes for Christmas dress up, breakfast, gifts, and our business meeting to close our slate of nominations for our elections in January."),
    ("p", "We are looking for some key positions that need to be filled. All the great activities that go on here in Palm Hill are planned by your Inside Entertainment Director. This is an important position that would come with board backing and many volunteers that are also needed to do the events. We are also looking for a Bazaar Director to keep our beloved resale store and furniture store going along with the big sale in March. It is a big job but there are a lot of people to help and support. A good sense of organization is helpful. A smaller job open is that of Inspiration. We love to hear our inspiring words at the beginning of our coffees. Maybe this is your thing."),
    ("p", "Just remember that just because you can't take a whole job that you can still help: Set-up for events. Kitchen help at coffee or event. Bazaar sorting and pricing. Assistant to Inside Entertainment. Many hands make the work more fun!"),
    ("p", "If you are interested in any of these positions, please let Martha Ladd know ASAP but no later than close of the meeting on Tues. Dec. 1 (around 10am). Martha Ladd is on our search committee and would love to hear from you even if you only want to ask a question. Call at 517-320-0302 email- bigbadbamal@hotmail.com."),
    ("p", "We look forward to having you join us on Tues. Dec. 1 for Breakfast and Christmas goodies. Thank-you to everyone who already gives their time and to those being brave to give it a try. You are the reason the South Clubhouse is home to so much fun."),
    ("p", "Linda Keehl, President, South Recreation Club."),
]
COFFEE_XMAS_SOURCE = (
    "Source: Palm Hill webmaster notice (Linda Keehl, President, South Recreation Club), "
    "Sat Nov 28 2026 5:03 AM ET, copied as sent. Club calendar date line (start time only) "
    "from Tony's club calendar, Dec 1 8:00 AM, South Clubhouse (South Main Hall)."
)

# 2) RPM Spectrum Fiber upgrade, gotwicz 1a1fa3b629ace05e, Fri Nov 20 2026 1:32 PM ET. Subject line after the ticket number is blank; title is taken from the first sentence.
WM_COPY_SPECTRUM = "2026-11-20-spectrum-fiber-upgrade-notice.html"
SPECTRUM_TITLE = "Spectrum Fiber Upgrade"
SPECTRUM_BODY = "Palm Hill has upgraded its Spectrum service to a Fiber solution, which is now fully operational, enhancing service quality and reliability in the community. If you have not called to schedule a professional installation to upgrade your equipment, call 855-326-5115 by December 1, 2026, to prevent any service interruptions. Effective December 8, 2026, all accounts that have not been upgraded will be disconnected."  # R18: source sentences (copy page / archive); do not add Steven's teaser fact here
# R144 (Steven Nov 23 2026 2:05 AM ET, voice: the upgrade "is supposed to start December 1st"): main-page teaser only.
# The full first source sentence is over the 3-line teaser cap, so R18 already cuts it at "Fiber solution".
# That source clause stays intact. Steven Nov 23 (after the 2:05 AM draft): use the source's "schedule by December 1"
# framing, not "starting December 1st." Addition is source wording, cut short, no Dec 8 disconnect in the teaser.
# Copy page stays SPECTRUM_BLOCKS.
SPECTRUM_SOURCE_SENTENCE = "Palm Hill has upgraded its Spectrum service to a Fiber solution"
SPECTRUM_STEVEN_ADDITION = "Schedule installation by December 1, 2026."
SPECTRUM_TEASER = SPECTRUM_SOURCE_SENTENCE + ". " + SPECTRUM_STEVEN_ADDITION
SPECTRUM_DATE = "Schedule installation by: December 1, 2026 · Unupgraded accounts disconnected: December 8, 2026 · Call: 855-326-5115"
NOTICE_TEASER_ADDITIONS = {
    SPECTRUM_TITLE: dict(
        source=SPECTRUM_SOURCE_SENTENCE,
        addition=SPECTRUM_STEVEN_ADDITION,
        by="Steven Leonowicz, Nov 23 2026: 2:05 AM ET keep-list; later approved schedule-by-December-1 framing (source wording)",
    ),
}
SPECTRUM_SUBJECT = "[#XN9635927] Message from Home Owners of Palm Hill, Inc -"
SPECTRUM_SENT = "Friday, Nov 20, 2026, 1:32 PM ET"
SPECTRUM_BLOCKS = [
    ("p", "Palm Hill has upgraded its Spectrum service to a Fiber solution, which is now fully operational, enhancing service quality and reliability in the community. To ensure a seamless transition for the entire community, we are proceeding with the final phase of our infrastructure upgrade and will be removing old equipment."),
    ("p", "If you have not called to schedule a professional installation to upgrade your equipment, call 855-326-5115 by December 1, 2026, to prevent any service interruptions. Effective December 8, 2026, all accounts that have not been upgraded will be disconnected. If you have already upgraded your service, no further action is needed."),
    ("p", "If you have any questions, please contact Spectrum at 855-326-5115."),
    ("p", "Sincerely,"),
    ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
    ("p", "(727) 581-2662 | www.resourcepropertymgmt.com"),
]
# 3) Webmaster pianist notice, gotwicz 1a1f59984188f5fd, Thu Nov 19 2026 3:57 PM ET.
WM_COPY_PIANIST = "2026-11-19-pianist-needed-for-cantata-ensemble-notice.html"
PIANIST_TITLE = "Pianist Needed for Cantata Ensemble"
PIANIST_BODY = "The Cantata Ensemble is seeking a pianist to accompany our performance on Sunday, December 6th. If you are interested, please text me at 269-317-6890."  # R18: source sentences
PIANIST_DATE = "Performance: Sunday, December 6th · Text: 269-317-6890"
PIANIST_SUBJECT = "Pianist Needed for Cantata Ensemble"
PIANIST_SENT = "Thursday, Nov 19, 2026, 3:57 PM ET"
PIANIST_BLOCKS = [
    ("p", "The Cantata Ensemble is seeking a pianist to accompany our performance on Sunday, December 6th. If you are interested, please text me at 269-317-6890."),
    ("p", "Many thanks,"),
    ("p", "Mollie Cardno"),
]
# 4) Corn Hole reminder: Nov 16 email wording (gotwicz 1a1e6730552bf448, Mon Nov 16 2026 5:20 PM ET); More → existing Oct 31 page.
CORNHOLE_REMINDER_BODY = "There are still a few openings for our first cornhole tournament on Saturday, November 28, 2026. Sign up sheets & details are located in both clubhouses. All levels welcome, let's fill this tournament up!"  # R18: Nov 16 source sentences
CORNHOLE_REMINDER_DATE = "Tournament: Saturday, November 28, 2026 · Contact: 518-866-2079"

# Dec 3 2026 12:30 PM ET (Steven, chat "3 comm notice"): David Bates's Dec 1 note to palmhillblast (Gmail 1a23160b072b712c,
# Tue Dec 1 2026 6:32 AM ET, reply on the "Gentle reminder: Committee Reports..." thread) runs as a Community Notice in his exact wording.
# PLACEHOLDER WORDING for Steven to confirm: title (the note has none) and the source label. Change them here only.
WM_COPY_DAVID = "2026-12-01-holiday-guests-and-overnight-parking-notice.html"
DAVID_TITLE = "Holiday Guests and Overnight Parking"       # chosen plain descriptive title (flagged)
DAVID_SOURCE_LABEL = "David Bates email"                    # modeled on R60b "Bill Bender email" (flagged)
DAVID_SUBJECT = DAVID_TITLE
DAVID_SENT = "Tuesday, Dec 1, 2026, 6:32 AM ET"
DAVID_BODY = "If you are having guests over the holidays please remember to not park a car in front of your home overnight to avoid being towed away."
DAVID_NO_DATE_NOTE = "Dec 3 draft: David Bates's Dec 1 email gives no date (flagged for Steven)"

# R164 (Friday routine, Dec 4 2026 6:18 PM ET; pending Steven's review). Words copied as sent.
# Election Inspectors: RPM gotwicz 1a2417143bcc4176, Fri Dec 4 2026 9:24 AM ET. A volunteer call, not an event row.
WM_COPY_INSPECT = "2026-12-04-election-inspectors-notice.html"
INSPECT_TITLE = "Election Inspectors"
INSPECT_SUBJECT = "[#XN9869090] Message from Home Owners of Palm Hill, Inc - Election Inspectors"
INSPECT_SENT = "Friday, Dec 4, 2026, 9:24 AM ET"
INSPECT_BODY = ("The list of election inspectors (aka ballot counters) is being compiled for Board approval at the December 30th meeting. "
                "You will need to be available for an hour-long training meeting before the annual meeting day and from 10 am until approximately 3 pm on the day of the Annual meeting. "
                "Inspectors must be impartial: they cannot be a current Board member, a candidate, or their spouse. "
                "If you are interested in participating, please contact the office no later than December 18th.")
INSPECT_SHORT = "The list of election inspectors (aka ballot counters) is being compiled for Board approval at the December 30th meeting."
INSPECT_DATE = "Board approval: the December 30th meeting · Contact the office: no later than December 18th"
# Recycling: Webmaster gotwicz 1a241e2cfebf3062, Fri Dec 4 2026 11:28 AM ET. Spelling and spacing kept.
WM_COPY_RECYCLE = "2026-12-04-recycling-notice.html"
RECYCLE_TITLE = "Recycling"
RECYCLE_SENT = "Friday, Dec 4, 2026, 11:28 AM ET"
RECYCLE_P1 = ("I hope this might be helpful.If we recycle correctly we can save and make money for the community.There is a trash compactor ( or garbage ) Please don't put recyclable items in the garbage bags.When the city picks up that compactor they charge us a pick up fee for the compactor plus the charge for the weight of the garbage. When they pick up the recycling compactor they only charge us for the pick up of the compactor but not any weight charges,so if we keep recycling material out of the garbage compactor we save money.")
RECYCLE_P2 = ("There is a metal pile behind the garbage compactor and an aluminum trailer behind the recycling compactor.There is a construction dumpster in the white fenced in area, it is for wood products please don't put cardboard,metal,aluminum, electric wires ,any appliances or faucets in the construction dumpster.Also recliners with metal bases can be put by the metal pile and I will remove the metal.We save and  make money on all the items mentioned.Please keep aluminum cans in a separate bag from other recycling bags , also steel food cans should be kept separated, please rinse out the food cans.Items such as cooking pans can also be put on the table behind the recycling compactor as well as lamps and small appliances and faucets .")
RECYCLE_P3 = ("We take the brass out of the faucets , brass and copper bring a nice price.There is a pile for decorative landscape blocks but if they are broke please put the broken pcs in the construction dumpster.Another thing that would help, when cabinets or drawers aren't flattened they take up alot of space.If you drop most of these cabinet and drawers on the corner they fall apart and you can save a lot of space.The fee to pick up that dumpster is quite a bit ,if we can make it so they only pick it up once a week instead of twice a week we can save money.Thank you to all who recycle correctly.")
RECYCLE_SHORT = "I hope this might be helpful.If we recycle correctly we can save and make money for the community."
RECYCLE_NO_DATE_NOTE = "Friday routine Dec 4 2026: the Webmaster email gives no date (flagged for Steven)"
# R165 (Steven, Dec 4 2026, chat: "Yes, add Bill's Holiday Greeting notice to the PR #194 preview as a draft").
# Bill Bender to gotwicz 1a2439a5969ba8a2, Fri Dec 4 2026 7:28 PM ET, subject "Christmas Greeting Reminder".
# Words copied as sent, including "to to". The email states the close date and why; it gives no how-to or contact details.
WM_COPY_GREET = "2026-12-04-christmas-greeting-reminder-notice.html"
GREET_TITLE = "Christmas Greeting Reminder"
GREET_SUBJECT = "Christmas Greeting Reminder"
GREET_SENT = "Friday, Dec 4, 2026, 7:28 PM ET"
GREET_P1 = "Please include in your weekly newsletter, That the Holiday Greeting program will close 12/18 in order to to facilitate sorting & distribution before Christmas ....."
GREET_SHORT = "The Holiday Greeting program will close 12/18 in order to to facilitate sorting & distribution before Christmas"
GREET_DATE = "will close: 12/18"
# R166 (Steven, Dec 4 2026, voice): reprint of the Oct 19 Webmaster blast (gotwicz 1a154e910b23db84,
# Mon Oct 19 2026 11:44 AM ET, subject "Send holiday cards to neighbors, no stamps needed").
# Wording as sent except both deadline lines now read Friday, December 18th (Steven). Unsubscribe dropped.
# Title is Steven's exact wording, including Friday, (approved R93 exception).
WM_COPY_CARD = "2026-10-19-holiday-card-notice.html"
CARD_TITLE = "Must drop off your holiday cards by Friday, December 18th"
CARD_SUBJECT = "Send holiday cards to neighbors, no stamps needed"
CARD_SENT = "Monday, Oct 19, 2026, 11:44 AM ET"
CARD_OPEN = ("A few of your Palm Hill neighbors have an idea. They think a lot of us would send more holiday cards to friends here in the park if it didn't cost a stamp each, so they've volunteered to collect and hand-deliver them this Hanukkah and Christmas. This is a resident volunteer effort, not a club program. Here's how to take part.")
CARD_HOW = "How it works:"
CARD_UL = [
    "Address your card like a regular letter: your neighbor's name and Palm Hill address. Write HANUKKAH on the envelope of Hanukkah cards.",
    "Drop it in the Holiday Card box in either clubhouse, any time the box is out. Leaving for a while? Drop cards off before you go.",
    "Neighbors deliver it in time for each holiday.",
]
CARD_DEADLINES = "Hanukkah cards by Friday, December 18th. Christmas cards by Friday, December 18th."
CARD_HUNDRED = ("Send one card or a hundred. It's free, and it's open to every resident. Cards for the office staff and the maintenance crew are welcome too. If you're up north or in Canada, contact Bill and he'll tell you how to get your cards to him. Good to know: Amazon and Walmart have online card offerings now, too.")
CARD_CONTACT = "Want to help sort or deliver, or have a question? Contact Bill Bender at BBenderfla@outlook.com or 315-520-0263."
CARD_CLOSE = "That's all it is: friends greeting friends, and neighbors staying connected over the holidays."
CARD_SIG = "Bill Bender, Kate Wesolowski and Mike Okash"
CARD_SHORT = CARD_DEADLINES  # R18: source wording; summary names the Dec 18 drop-off
CARD_DATE = "Hanukkah cards by: Friday, December 18th · Christmas cards by: Friday, December 18th"
CARD_SOURCE = "Source: Palm Hill webmaster notice, Oct 19, 2026, copied as sent, with the card drop-off date updated to Friday, December 18th (Steven, Dec 4 2026). Only the per-recipient unsubscribe link was left out."
# R167 (Steven, Dec 4 2026 9:42 PM ET): Elroy Bontrager Fireside Chat letter, wording and spelling as sent.
WM_COPY_FIRE = "2026-12-04-fireside-chat-letter.html"
FIRE_TITLE = "Fireside Chat"
FIRE_SUBJECT = "Fireside Chat"
FIRE_SENT = "Friday, Dec 4, 2026, 11:54 AM ET"
FIRE_P1 = ("First I want thank Henry Klain,Carolyn Story and Greg Lockwood for initiating this meeting last evening.I also want to thank all the persons on the committees and the board for volunteering of their personal time working to improve our community.I mean volunteering a lot of hours and not getting paid.I personally believe the decisions made based on recommendations by the committees are made with the interest of the whole community not for personal gain.We are all human beings and aren't perfect and do make mistakes at times.I would encourage anybody that thinks they can do a better job to get involved either on a committee or put your name on for the board.that way you can put in the hours and get yelled at all the open meetings.")
FIRE_P2 = ("As for the land purchase initiative.We can have a set amount toward the loan for 25 years and then that amount would go away and the land would belong to us as share holders.Instead of seeing the rent go up by 3% annually and every 15 years go up 50 or 60%.In 25 years we could be paying the Taylor family $700.00 or more each month per household.For the life of me I don't understand the few ,very vocal persons objecting to this plan.If these persons would consider logic for the best of this community and get on board and convince their followers also, we could easily get the 75% needed to proceed.")
FIRE_P3 = "By the way these are just my opinions and I am an imperfect human being and do make mistakes.My wife and I do volunteer a lot of time also because we love this community."
FIRE_P4 = "This is a great community , but we can make it even better if we work together without complaining and bickering."
FIRE_P5 = "God bless you all in this Christmas season."
FIRE_P6 = "Love to all   Elroy Bontrager"
FIRE_SHORT = "First I want thank Henry Klain,Carolyn Story and Greg Lockwood for initiating this meeting last evening."
FIRE_DATE = "Friday, Dec 4, 2026"
FIRE_SOURCE = "Source: Palm Hill webmaster notice, Dec 4, 2026, copied as sent. Only the per-recipient unsubscribe link was left out."
FIRE_BLOCKS = [("p", FIRE_P1), ("p", FIRE_P2), ("p", FIRE_P3), ("p", FIRE_P4), ("p", FIRE_P5), ("p", FIRE_P6)]

# R186 (Steven, Dec 5 2026, voice): Tony Ciaramitaro's HOPH Board candidate deadline leads Community Notices.
# Source: tonysee99@outlook.com to palmhillblast, Sat Dec 5 2026 3:19 PM ET, message 1a247dca2b88d1bf.
# Resident-facing block only (the "Hi Steve / add this under Community Notices" cover note is not published).
WM_COPY_HOPH = "2026-12-05-hoph-board-candidate-deadline-notice.html"
HOPH_TITLE = "Thinking of Running for the HOPH Board?"
HOPH_SUBJECT = "Thinking of Running for the HOPH Board?"
HOPH_SENT = "Saturday, Dec 5, 2026, 3:19 PM ET"
HOPH_DEADLINE = "Deadline: Friday, December 11, 4:00 PM"
HOPH_BODY = ("If you'd like to run for the Board, you must give the Association written notice of your intent to run by Friday, December 11 at 4:00 PM. "
             "The easiest way is the \"Submit an Intent to Run Form\" button in the Association's \"Call for Candidates\" email from GetQuorum, sent November 21. "
             "You can also upload a one-page information sheet with your qualifications or platform. "
             "Candidates Night is Wednesday, January 6 at 6:30 PM in the North Clubhouse, and the election is Wednesday, January 20.")
HOPH_SOURCE = "Source: email from Tony Ciaramitaro, Dec 5, 2026; wording copied as sent."
HOPH_SOURCE_LABEL = "Tony Ciaramitaro"
HOPH_DATE = HOPH_DEADLINE

# R188 (Steven, Dec 5 2026, voice): Holiday Cruisers luggage drop-off and shuttle volunteers.
# Webmaster notice to leonowicz/gotwicz (not palmhillblast), Sat Dec 5 2026 4:39 PM ET, message 1a24825e3aceab03.
# Title drops the source's "Monday morning" (R93). Date line uses Tony's wording; Dec 7 is Steven's confirmation, not in the email.
# The "????" after "no luggage handling involved!" was a lost emoji and is omitted (R101f).
# Phone 407-617-6790 is tap-to-call on the copy page only (R21/R114: issue summaries never carry phone numbers).
WM_COPY_CRUISERS = "2026-12-05-holiday-cruisers-luggage-drop-off-notice.html"
CRUISERS_TITLE = "Holiday Cruisers luggage drop off and shuttle volunteers"
CRUISERS_SUBJECT = "Holiday Cruisers luggage drop off and shuttle volunteers Monday morning"
CRUISERS_SENT = "Saturday, Dec 5, 2026, 4:39 PM ET"
CRUISERS_DATE = "Monday morning: 9:30 AM \u00b7 Return: December 16th"  # R148: start only; 10:30 AM stays on the copy page
CRUISERS_P1 = "Hello Palm Hillers.... Holiday Cruisers and Landlubbers..."
CRUISERS_P2 = "Hoping that you can help out the community on Monday morning when we have two busses loading up everyone who will be departing on the Jewell of the Seas from Tampa."
CRUISERS_P3 = "Trying to get everyone in and out of the South Clubhouse parking lot that morning, along with those who were otherwise planning on parking there, will become a bit of a logistical challenge. And frankly, all of our cars won't fit in the lot, and/or will fill it to near capacity."
CRUISERS_P4 = "So..... we have had a wonderful suggestion from one of our resident geniuses to try and muster up a few volunteers who won't be sailing with the group to help shuttle folks from the lot, after luggage has been dropped off, and follow them back to their houses to drop off their car and return them to the lot."
CRUISERS_P5 = "Cruisers ------ please plan on this routine if at all possible!"
CRUISERS_P6 = "Neighbors ------- we could really use the help if you are available! You can either use your car or a golf cart as there should be no luggage handling involved!"
CRUISERS_P7 = "When we return on December 16th, we are asking for volunteers to help do the same in reverse."
CRUISERS_P8 = "Please call Tony Ciaramitaro at 407-617-6790 if you would consider volunteering to help shuttle folks on Monday morning from 9:30 AM to about 10:30 AM, and/or the following Wednesday, 12/16. I would anticipate that we would optimally need about 6 to 10 drivers to shuttle."
CRUISERS_P9 = "Huge thanks in advance to everyone!"
CRUISERS_SIG = "Tony Ciaramitaro"
CRUISERS_ROLE = "Outside Entertainment"
CRUISERS_PHONE = "407-617-6790"
CRUISERS_TEASER = CRUISERS_P2
CRUISERS_SOURCE = "Source: Palm Hill webmaster notice, Dec 5, 2026, copied as sent. Only the per-recipient unsubscribe link was left out."

# R187 (Steven, Dec 5 2026, voice): Mahjong cancelled for December, Pat Bufford webmaster notice.
# To leonowicz (not palmhillblast), Sat Dec 5 2026 10:52 AM ET, message 1a246e81ae6e4b76. Do not calendar-check this item.
WM_COPY_MAHJONG = "2026-12-05-mahjong-cancelled-for-december-notice.html"
MAHJONG_TITLE = "Mahjong cancelled for December"
MAHJONG_SUBJECT = "Mahjong cancelled for December"
MAHJONG_SENT = "Saturday, Dec 5, 2026, 10:52 AM ET"
MAHJONG_BODY = "There will be no Mahjong for the month of December. See you the first Wednesday of January."
MAHJONG_SIG = "Pat Bufford"
MAHJONG_DATE = "Returns: the first Wednesday of January"
MAHJONG_SOURCE = "Source: Palm Hill webmaster notice, Dec 5, 2026, copied as sent. Only the per-recipient unsubscribe link was left out."

# ---------- Dec 13 DRAFT notices (Webmaster, gotwicz, swept Dec 10 2026; pending Steven) ----------
# Want to be involved in Candidates Night?: gotwicz 1a24c9ec4d6e8ab3, Sun Dec 6 2026 1:29 PM ET (Elaine Winegar, Chair of Candidates
# Night Committee). Source title is all caps; the main-page title uses the email subject's own wording. The email gives no date.
# Tony's calendar: Candidates Night Wed Jan 6, 2027 6:30 PM North Main Hall (the calendar owns date/time/place; not added to this notice).
WM_COPY_CANDNIGHT = "2026-12-06-want-to-be-involved-in-candidates-night-notice.html"
CANDNIGHT_TITLE = "Want to be involved in Candidates Night?"
CANDNIGHT_SUBJECT = "Want to be involved in Candidates Night?"
CANDNIGHT_SENT = "Sunday, Dec 6, 2026, 1:29 PM ET"
CANDNIGHT_H = "WANT TO BE INVOLVED IN CANDIDATES’ NIGHT?"
CANDNIGHT_P1 = ("Shareholders are invited to be involved in the candidates’ night event. There will be a box placed in each clubhouse, accepting questions to be asked of the board candidates. "
                "The questions should not be directed specifically to any one person since we do not know the candidates at this time. The questions will be randomly chosen by the candidate from bowls.  "
                "Also included in the bowls will be questions gathered by the Communications Committee and used by other Cooperatives/HOAs when screening potential board members.")
CANDNIGHT_P2 = ("Please use this opportunity to help voters evaluate the candidates’ qualifications and commitment to the position. Feel free to submit your questions anonymously or by identifying yourself. "
                "There is no guarantee that all questions will be answered that night, due to time constraints, but all questions will be forwarded to the candidates after that event. "
                "They will be asked to answer a number of them and the responses will be shared with the community.")
CANDNIGHT_P3 = "The shareholders next opportunity to question the candidates will be immediately after the formal event, when voters will be able to speak one on one with individual candidates."
CANDNIGHT_P4 = "Please take advantage of the question boxes in the clubhouses. We all need to know who we are voting for."
CANDNIGHT_SIG = "Elaine Winegar"
CANDNIGHT_ROLE = "Chair of Candidates Night Committee"
CANDNIGHT_TEASER = ("Shareholders are invited to be involved in the candidates’ night event. "
                    "There will be a box placed in each clubhouse, accepting questions to be asked of the board candidates.")   # R18: source sentences
CANDNIGHT_SHORT = CANDNIGHT_TEASER
CANDNIGHT_NO_DATE_NOTE = "Dec 13 draft: Elaine Winegar's Dec 6 Webmaster email gives no date (calendar: Candidates Night Wed Jan 6, 6:30 PM, North Main Hall) (flagged for Steven)"
CANDNIGHT_SOURCE = "Source: Palm Hill webmaster notice, Dec 6, 2026, copied as sent. Only the per-recipient unsubscribe link was left out."

# Corn Hole Equipment: gotwicz 1a248dfc3900b8cd, Sat Dec 5 2026 8:02 PM ET (Sandy & Earl Sullivan), after the Dec 6 SEND was built.
# 518-866-2079 is the number Steven OK'd for the Sullivans' cornhole flyer (R102); here it stays on the copy page only.
WM_COPY_CORNHOLE_EQ = "2026-12-05-corn-hole-equipment-notice.html"
CORNHOLE_EQ_TITLE = "Corn Hole Equipment"
CORNHOLE_EQ_SUBJECT = "Corn Hole Equipment"
CORNHOLE_EQ_SENT = "Saturday, Dec 5, 2026, 8:02 PM ET"
CORNHOLE_EQ_P1 = ("If you want to practice or just play cornhole you can anytime! Palm Hill has cornhole courts located behind the tennis courts.  "
                  "There are 3 sets of boards, bags, & score towers in the shed at the end of the cornhole courts.  "
                  "You are welcome to use the courts & equipment at any time.  Please be sure to return everything to the shed when finished.  Have fun around Palm Hill!")
CORNHOLE_EQ_SIG = "Sandy & Earl Sullivan 518-866-2079"
CORNHOLE_EQ_TEASER = "If you want to practice or just play cornhole you can anytime! Palm Hill has cornhole courts located behind the tennis courts."   # R18: source sentences
CORNHOLE_EQ_SHORT = CORNHOLE_EQ_TEASER
CORNHOLE_EQ_NO_DATE_NOTE = "Dec 13 draft: the Sullivans' Dec 5 Webmaster email is standing information with no date (flagged for Steven)"
CORNHOLE_EQ_SOURCE = "Source: Palm Hill webmaster notice, Dec 5, 2026, copied as sent. Only the per-recipient unsubscribe link was left out."

# ---------- Dec 13 Friday-evening additions (Webmaster + RPM, gotwicz, swept Fri Dec 11 2026 ~6:30 PM ET; pending Steven) ----------
# 2027 Election Candidates: RPM gotwicz 1a266ec0493ad508, Fri Dec 11 2026 4:04 PM ET. Words copied as sent (names one per line on the copy page).
WM_COPY_ELECT = "2026-12-11-election-candidates-notice.html"
ELECT_TITLE = "2027 Election Candidates"
ELECT_SUBJECT = "[#XN9945971] Message from Home Owners of Palm Hill, Inc - 2027 Election Candidates"
ELECT_SENT = "Friday, Dec 11, 2026, 4:04 PM ET"
ELECT_P1 = "The following people are your candidates for the upcoming 2026 Board election."
ELECT_NAMES = ["Philip Bloom", "Carmen Foti", "Theresa MacGilvray", "Lisa McClure", "Gordon Sanford", "Charles Silcox"]
ELECT_P2 = "The second notice of the annual meeting will be emailed or mailed to you no later than December 21, 2026."
# R191 (Steven, Dec 11 2026, chat pt2255u: "yes" to putting the six candidate names in the main-page teaser): first source
# sentence + the six names as listed in the email (comma-joined). Exempt from the 3-line teaser cap for this notice only (R191).
# Dec 20 draft: R191 exemption was for Dec 13 only, so the teaser is cut back to the first source sentence (3-line cap); names stay on the copy page.
ELECT_TEASER = ELECT_P1
ELECT_SHORT = ELECT_TEASER
ELECT_DATE = "Second notice of the annual meeting: no later than December 21, 2026"
# Golf Course Closed: Webmaster gotwicz 1a2663d33d1e5019, Fri Dec 11 2026 12:53 PM ET. The email subject ("Golf Course Closed Dec 16 & 17th")
# carries dates, so the main-page title drops them (R93); the copy page keeps the subject as sent. Title is a placeholder for Steven to confirm.
WM_COPY_GOLFCLOSE = "2026-12-11-golf-course-closed-notice.html"
GOLFCLOSE_TITLE = "Golf Course Closed"
GOLFCLOSE_SUBJECT = "Golf Course Closed Dec 16 & 17th"
GOLFCLOSE_SENT = "Friday, Dec 11, 2026, 12:53 PM ET"
GOLFCLOSE_P1 = ("The Golf Course will be closed starting at 4PM, Wednesday, December 16, 2026 through 7AM Thursday, December 17, 2026.  "
                "The Golf Course Superintendent and staff will be spraying chemicals for Dollar Weed and watering the course through the night. "
                "For the safety of everyone and protecting the Golf Course, Walking or Driving on the golf course, including Putting Green area, during this time is prohibited.  "
                "Play will resume after 7AM on Thursday, December 17th.")
GOLFCLOSE_P2 = "Any questions, please reach out to Randy Mitchell."
GOLFCLOSE_TEASER = "The Golf Course will be closed starting at 4PM, Wednesday, December 16, 2026 through 7AM Thursday, December 17, 2026."   # R18: first source sentence
GOLFCLOSE_SHORT = GOLFCLOSE_TEASER
GOLFCLOSE_DATE = "Closed starting: 4PM, Wednesday, December 16, 2026"   # R148: start time only; the 7AM reopening is in the teaser and on the copy page

# Cantata: Webmaster gotwicz 1a23da6812c4ac00, Thu Dec 3 2026 3:43 PM ET. Second source on the calendar row only.
WM_COPY_LOVE = "2026-12-03-love-came-down-a-christmas-story-notice.html"
LOVE_SUBJECT = "\u201cLove Came Down\u201d - A Christmas Story"
LOVE_SENT = "Thursday, Dec 3, 2026, 3:43 PM ET"
LOVE_P1 = "Please join us this Sunday, December 6th at 4:00 p.m. in the North Clubhouse for an hour of music and narration depicting the Christmas story."
LOVE_P2 = "Twenty-six of your neighbors and friends will be presenting a Cantata to begin this joyous season. The performance will conclude with everyone singing \"Silent Night\" together during a candle-lighting ceremony outside the Clubhouse."
LOVE_P3 = ("We want to extend our heartfelt thanks to our wonderful vocalists: Terri Bach, Elroy Bontrager, Mickey Bontrager, Tom DuBay, Deane Fink, Judy Flanagan, Claudia Hartz, Chet Hudnall, Violet Hutton, Barb Jacobs, Christine Lanaway, Bud Larwood, Maureen Livers, Steve Livers, MaryAnn Malgieri, Terri MacGilvray, Judy Rudolph, Mariann Viel, and Jim Winegar; our brilliant pianist, Linda Bradburn; our Advent Candle lighters, Linda Keehl, Donna Renna, Michael Okash, and Bernadette Witkiewicz; and our audio tech, Stewart Ashton. Without their dedication and talents, this presentation would not be possible.")
LOVE_P4 = "Tickets are not needed as we are honored to bring this celebration to our community. We hope you will be able to join us."
EVENT_SOURCE_ONLY = {
    "Candidates Night": BASE + '2026-12-29-candidates-night-notice.html',
'"Love Came Down" - A Christmas Story (Cantata)': BASE + WM_COPY_LOVE}

# Dec 3 2026 12:30 PM ET (Steven, voice, REVERSES the earlier "4 skip"): "Golf Fore The Cause" Save the Date flyer (Webmaster email to
# gotwicz, Gmail 1a236deeb982cbc4, Wed Dec 2 2026 8:08 AM ET, subject "Golf Fore The Cause", image-only). Event is Sat Feb 27, 2027, far beyond
# the publish window: NOT on the main page (R163); it goes on the All Events List pages (the "See the All Events List" target) as a
# Save the Date block with the flyer text in source wording plus the image. Flyer gives no time, place or price: none added.
GOLFFORE_ALT = "Golf Fore the Cause 2027 Save the Date flyer: Saturday, February 27, 2027, benefiting Clothes To Kids, sponsored by the Palm Hill Ladies Golf Association."
GOLFFORE_TITLE = "Golf Fore the Cause 2027"
GOLFFORE_LINES = ["Benefiting Clothes To Kids\u00ae", "Sponsored by the Palm Hill Ladies Golf Association"]
GOLFFORE_PARAS = [
    "All Palm Hill residents are invited! Join us for a day of golf, dinner with neighbors, and our annual basket raffle. Come out to the course, join us for dinner, or do both. You don't have to play golf to take part.",
    "Help local kids walk into school feeling ready and confident. Clothes To Kids gives children whose families are facing financial hardship or a crisis a welcoming place to choose clothes that fit and that they feel good wearing. Each child can receive a week's worth of school clothing at no cost, including shoes, new socks, and new underwear.",
    "Want to help with the basket raffle? Put together a basket to donate. We'd love to include it!",
    "Questions or Basket Donations: Karen Simon \u00b7 506-640-1172 \u00b7 Bonnie Swanson \u00b7 716-870-3208",
]
# R163: far-future events announced by flyer / image-only notices. Shown only on the All Events List pages (By Date, By Name, By Location).
FAR_FUTURE_EVENTS = [dict(kicker="Save the Date", title=GOLFFORE_TITLE, date="2027-02-27", date_line="Saturday, February 27, 2027",
                          lines=GOLFFORE_LINES, paragraphs=GOLFFORE_PARAS, image=GOLFFORE_IMG, image_alt=GOLFFORE_ALT,
                          source_label="Webmaster", source_page=WM_COPY_GOLFFORE)]


# ---------- Saturday late items (Steven, Dec 19 2026, phone: "Candidates sheets in community notices section"; "Yes and yes" to
# the Annual Membership Meeting second notice and the Stay Safe Online section) ----------
# Website Administrator "Candidate Information Sheets for 2027": gotwicz 1a28e17190daf5bf, Sat Dec 19 2026 6:36 AM ET.
WM_COPY_CANDSHEETS = "2026-12-19-candidate-information-sheets-2027-notice.html"
CANDSHEETS_TITLE = "2027 Candidate Information Sheets"
CANDSHEETS_SUBJECT = "Candidate Information Sheets for 2027"
CANDSHEETS_SENT = "Saturday, Dec 19, 2026, 6:36 AM ET"
CANDSHEETS_PDF = "https://www.palmhillcountryclub.net/editor_upload/File/Candidate%20Info%20Sheets%202027.pdf"
CANDSHEETS_BLOCKS = [
    ("p", "Here are your Candidate Information Sheets."),
    ("a", (CANDSHEETS_PDF, "Click to view")),
    ("h", "Get to know them!"),
    ("p", "Philip Bloom"),
    ("p", "Carmen Foti"),
    ("p", "Theresa MacGilvray"),
    ("p", "Lisa McClure"),
    ("p", "Gordon Sanford"),
    ("p", "Charles Silcox"),
    ("p", "The Candidate Information Sheets are also found on our website, palmhillcountryclub.net. From HOME → BOARD ELECTION 2027"),
]
CANDSHEETS_TEASER = "Here are your Candidate Information Sheets. Get to know them! Philip Bloom, Carmen Foti, Theresa MacGilvray, Lisa McClure,"   # R18: source wording

# Webmaster "Notice is given of the Annual Membership Meeting of the HOPH, Inc.": gotwicz 1a28c01940f6943f, Fri Dec 18 2026 8:53 PM ET.
WM_COPY_AMM = "2026-12-18-annual-membership-meeting-second-notice.html"
AMM_TITLE = "Annual Membership Meeting (Second Notice)"
AMM_SUBJECT = "Notice is given of the Annual Membership Meeting of the HOPH, Inc."
AMM_SENT = "Friday, Dec 18, 2026, 8:53 PM ET"
AMM_ZOOM = "https://us06web.zoom.us/j/81483196585?pwd=jc3uu04M4H1xKCPEz13169IteWS3og.1"
AMM_BLOCKS = [
    ("p", "HOME OWNERS OF PALM HILL, INC."),
    ("p", "NOTICE IS HEREBY GIVEN of the Annual Membership Meeting of the Home Owners of Palm Hill, Inc. to be held:"),
    ("p", "DATE OF MEETING: January 20, 2027"),
    ("p", "TIME OF MEETING: 1:00 PM"),
    ("p", "PLACE OF MEETING: North Clubhouse Recreation Hall, 1800 Seminole, Largo, FL 33778"),
    ("p", "The order of business for the Annual Membership Meeting shall be as follows:"),
    ("p", "1. Call Meeting to Order"),
    ("p", "2. Pledge of Allegiance"),
    ("p", "3. Announcement of Inspectors of Election"),
    ("p", "4. Elections of Directors"),
    ("p", "5. Certifying Quorum/Roll Call"),
    ("p", "6. Proof of Notice of the Meeting"),
    ("p", "7. Disposal of any Unapproved Minutes"),
    ("p", "8. Reports of Officers"),
    ("p", "9. Reports of Committees"),
    ("p", "10. Unfinished Business"),
    ("p", "11. New Business"),
    ("p", "a) Use of Reserve Funds in a Disaster/Catastrophic Event"),
    ("p", "12. Adjournment"),
    ("p", "You are invited to a Zoom webinar!"),
    ("p", "When: Jan 20, 2027 01:00 PM Eastern Time (US and Canada)"),
    ("p", "Topic: Annual Meeting"),
    ("p", "Join from PC, Mac, iPad, or Android:"),
    ("a", (AMM_ZOOM, AMM_ZOOM)),
    ("p", "Webinar ID: 814 8319 6585"),
    ("p", "Passcode: 831278"),
]
AMM_TEASER = "NOTICE IS HEREBY GIVEN of the Annual Membership Meeting of the Home Owners of Palm Hill, Inc. to be held:"   # R18: source wording, cut at the end
AMM_DATE = "Meeting: January 20, 2027, 1:00 PM, North Clubhouse Recreation Hall"

# ---------- Dec 20 additions (Steven, Dec 18 2026 7:09 PM ET, chat: "add them as you suggest"): four new Community Notices, newest first ----------
# RPM "Important Update: Replacement Payment Coupon Booklets": gotwicz 1a2848e38bcd6f5c, Thu Dec 17 2026 10:10 AM ET.
WM_COPY_COUPON = "2026-12-17-replacement-payment-coupon-booklets-notice.html"
COUPON_TITLE = "Important Update: Replacement Payment Coupon Booklets"
COUPON_SUBJECT = "[#XN9997150] Message from Home Owners of Palm Hill, Inc - Important Update: Replacement Payment Coupon Booklets"
COUPON_SENT = "Thursday, Dec 17, 2026, 10:10 AM ET"
COUPON_BLOCKS = [
    ("p", "Dear Homeowner,"),
    ("p", "We want to make you aware of an important upcoming change regarding your association payments."),
    ("p", "Beginning January 1, 2027, Resource Property Management will be using a new payment processing lockbox address. The new address is:"),
    ("p", "c/o Resource Property Management"),
    ("p", "PO Box 162143"),
    ("p", "Altamonte Springs, FL 32716-2143."),
    ("p", "Because of this change, some homeowners will be receiving new payment coupon booklets to replace their existing ones."),
    ("p", "Here's what you need to know:"),
    ("p", "If you receive a new coupon booklet, it is intentional and part of our payment processing transition."),
    ("p", "Your new booklet will contain the updated mailing address mentioned above for future payments."),
    ("p", "Replacement booklets are being provided at no additional cost to your association."),
    ("p", "Homeowners with ongoing special assessment payments may also receive updated coupons."),
    ("p", "An informational letter will accompany your new booklet explaining the change."),
    ("p", "If you have questions regarding your payment coupons or any type of billing question, please use your web portal by selecting REQUESTS at the top left of your DASHBOARD page. You may also email customerservice@resourcepropertymgmt.com"),
    ("p", "Important: Once you receive your replacement booklet, please use the new coupons for payments beginning January 1, 2027, and discontinue using the old coupons."),
    ("p", "Important for Homeowners Using Bank Bill Pay: If you have recurring or scheduled payments set up through your bank's online bill pay service, please update the payment mailing address with your bank to reflect the new remittance address. This will help prevent payment delays or misdirected payments beginning January 1, 2027."),
    ("p", "We appreciate your cooperation as we work to make this transition as seamless as possible."),
    ("p", "Thank you, and Happy Holidays!"),
    ("p", "Resource Property Management"),
    ("p", "Accounting Department"),
    ("p", "Sincerely,"),
    ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
    ("p", "(727) 581-2662 | www.resourcepropertymgmt.com"),
]
COUPON_TEASER = "Beginning January 1, 2027, Resource Property Management will be using a new payment processing lockbox address. Because of this change, some homeowners will be receiving new payment coupon booklets to replace their existing ones."   # R18: source sentences
COUPON_DATE = "New payment address: Beginning January 1, 2027"

# Webmaster "North Clubhouse rooms closed Dec 28 to 30 from 10am-4pm": gotwicz 1a285113b9f68045, Thu Dec 17 2026 12:33 PM ET.
# Title "North Clubhouse rooms closed" (R93: titles carry no dates); the copy page keeps the subject as sent.
WM_COPY_NCHCLOSED = "2026-12-17-north-clubhouse-rooms-closed-notice.html"
NCHCLOSED_TITLE = "North Clubhouse rooms closed"
NCHCLOSED_SUBJECT = "North Clubhouse rooms closed Dec 28 to 30 from 10am-4pm"
NCHCLOSED_SENT = "Thursday, Dec 17, 2026, 12:33 PM ET"
NCHCLOSED_BLOCKS = [
    ("p", "Hello Palm Hillers,"),
    ("p", "The North Main Hall and the Pool Room North will be closed from 10 AM to 4 PM on Monday, Dec 28, Tuesday, Dec 29 and Wednesday, Dec 30 while ceiling repairs are made."),
    ("p", "Ping Pong on Tuesday, Dec 29 is canceled for that day."),
    ("p", "The North Library stays open as usual, so Bridge, Hand and Foot Cards, and Mahjong meet as scheduled. Both rooms are back to normal before 10 AM and after 4 PM each day, and all week after that."),
    ("p", "Thanks for your patience!"),
    ("p", "Tony Ciaramitaro"),
]
NCHCLOSED_TEASER = "The North Main Hall and the Pool Room North will be closed from 10 AM to 4 PM on Monday, Dec 28, Tuesday, Dec 29 and Wednesday, Dec 30 while ceiling repairs are made. Ping Pong on Tuesday, Dec 29 is canceled for that day."   # R18: source sentences
NCHCLOSED_DATE = "Closed: Monday, Dec 28, Tuesday, Dec 29 and Wednesday, Dec 30"   # R148: no time range on the date line; hours are in the teaser

# Webmaster "2nd Christmas Golf Cart Parade": gotwicz 1a28182af9970327, Wed Dec 16 2026 7:59 PM ET.
WM_COPY_PARADE2 = "2026-12-16-2nd-christmas-golf-cart-parade-notice.html"
PARADE2_TITLE = "2nd Christmas Golf Cart Parade"
PARADE2_SUBJECT = "2nd Christmas Golf Cart Parade"
PARADE2_SENT = "Wednesday, Dec 16, 2026, 7:59 PM ET"
PARADE2_BLOCKS = [
    ("p", "We can have another parade on Wednesday, December 23rd."),
    ("p", "Line up at 5:45 PM in front of the North Clubhouse. Start at 6:00 PM."),
    ("p", "Same route will be done as the one on the 12th. This will give the people that were on the cruise a chance to see the carts decorated for Christmas or anyone else that might have missed it."),
    ("p", "Any questions or other ideas, contact: CSP194@yahoo.com"),
]
PARADE2_TEASER = "We can have another parade on Wednesday, December 23rd. Line up at 5:45 PM in front of the North Clubhouse. Start at 6:00 PM."   # R18: source sentences
PARADE2_DATE = "Parade: Wednesday, December 23rd"

# RPM "Landscaping Service Delayed Due to Weather": gotwicz 1a274bd074026b7b, Mon Dec 14 2026 8:27 AM ET.
WM_COPY_LANDSCAPE = "2026-12-14-landscaping-service-delayed-notice.html"
LANDSCAPE_TITLE = "Landscaping Service Delayed Due to Weather"
LANDSCAPE_SUBJECT = "[#XN9953862] Message from Home Owners of Palm Hill, Inc - Landscaping Service Delayed Due to Weather"
LANDSCAPE_SENT = "Monday, Dec 14, 2026, 8:27 AM ET"
LANDSCAPE_BLOCKS = [
    ("p", "Dear Palm Hill Homeowners,"),
    ("p", "Due to recent weather conditions, your landscaping service will be pushed back to December 22nd. The landscapers will resume their regular mowing schedule once the new year starts."),
    ("p", "We appreciate your patience and understanding. If you have any questions, please contact the Palm Hill business office at (727) 581-8729."),
    ("p", "Thank you, Resource Property Management Home Owners of Palm Hill, Inc."),
    ("p", "Sincerely,"),
    ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
    ("p", "(727) 581-2662 | www.resourcepropertymgmt.com"),
]
LANDSCAPE_TEASER = "Due to recent weather conditions, your landscaping service will be pushed back to December 22nd. The landscapers will resume their regular mowing schedule once the new year starts."   # R18: source sentences
LANDSCAPE_DATE = "Landscaping service: December 22nd"

# Webmaster "Christmas Social and Sing-a-Long": gotwicz 1a282413f7e2b0d3, Wed Dec 16 2026 11:27 PM ET.
# Copy page linked from the calendar row "Christmas Social Hour" (More →). No duplicate row or notice.
WM_COPY_XMAS_SOCIAL = "2026-12-16-christmas-social-and-sing-a-long-notice.html"
XMAS_SOCIAL_SUBJECT = "Christmas Social and Sing-a-Long"
XMAS_SOCIAL_SENT = "Wednesday, Dec 16, 2026, 11:27 PM ET"
XMAS_SOCIAL_BLOCKS = [
    ("p", "Please join us for a Christmas Social & Sing-a-Long this Sunday, December 20th, from 7:00 p.m. to 8:30 p.m. in the North Clubhouse."),
    ("p", "We will be providing hot chocolate, cookies, Glühwein (warm mulled red wine), as well as cheese and crackers compliments of both Clubhouses. You are also welcome to bring any additional snacks or drinks of your choice to enjoy."),
    ("p", "To add to the holiday merriment, Chuck Obi will be displaying Christmas songs on the TV so everyone can sing along."),
    ("p", "'Tis the season to be jolly by spending time together and making new memories...we hope to see you there!"),
    ("p", "Mollie & Linda"),
    ("p", "Inside Entertainment"),
]

# ---------- Dec 27 addition: Tony Ciaramitaro's election series, intro + Part 1 ----------
# Tony Ciaramitaro (tonysee99@outlook.com) to palmhillblast, "For the e-newsletter: new election series, intro + Part 1",
# Thu Dec 24 2026 6:26 AM ET (1a2a7cd9a8f22fa4): "Could you run this in this week's e-newsletter?" Intro + Part 1 verbatim;
# the "Hi Steve ... Tony" cover note is not published. Correction, Tony, Thu Dec 24 2026 10:00 AM ET (1a2a8912dc6d241e):
# "Right after the Annual Meeting, the new Board holds its organizational meeting and elects its officers from among the
# directors." -> "Soon after the Annual Meeting, usually within a few days, the new Board holds its organizational meeting,
# elects its officers from among the directors, and usually names directors as committee liaisons."
# Parts 2 and 3 follow in the next two weeks (Tony).
WM_COPY_ELECTION = "2026-12-24-how-palm-hill-elects-its-board-part-1-notice.html"
ELECTION_TITLE = "How Palm Hill Elects Its Board"
ELECTION_SUBJECT = "For the e-newsletter: new election series, intro + Part 1"
ELECTION_SENT = "Thursday, Dec 24, 2026, 6:26 AM ET"
ELECTION_ORG_OLD = "Right after the Annual Meeting, the new Board holds its organizational meeting and elects its officers from among the directors."
ELECTION_ORG_NEW = "Soon after the Annual Meeting, usually within a few days, the new Board holds its organizational meeting, elects its officers from among the directors, and usually names directors as committee liaisons."
ELECTION_BLOCKS = [
    ("h", "New series: How Palm Hill Elects Its Board"),
    ("p", "Every January we elect neighbors to the HOPH Board of Directors, and this year's election is Wednesday, January 20. Each year neighbors ask the same good questions. Who can run? How does someone get on the ballot? Where do the ballots go, who counts them, and can I watch?"),
    ("p", "Over the next three weeks, we'll answer them all, start to finish:"),
    ("ul", ["Part 1 (this week): the Board, who can run, and how names get on the ballot",
            "Part 2: how to vote, online or on paper, and how your vote is kept safe",
            "Part 3: counting day, who counts, how you can watch, and what happens after"]),
    ("p", "The whole story also runs in the January LINK."),
    ("h", "How Palm Hill Elects Its Board, Part 1 of 3: Who can run, and how they get on the ballot"),
    ("p", "Hello Palm Hillers,"),
    ("p", "This week: the Board itself, who can run, and the notices and deadlines that put names on the ballot. Much of it is set by Florida law for cooperatives (Chapter 719 and the state's election rules), and the rest by our own Bylaws and Rules."),
    ("h", "The Board and its terms"),
    ("p", "HOPH is run by a Board of nine directors. All must be shareholders, and all are volunteers ... no one is paid. Under our Bylaws, every director is elected to a three-year term, and the terms are staggered so that usually three seats come up each January."),
    ("p", "The exception is a seat that opens up early. When a director leaves before their term is up, the rest of the Board appoints someone to fill the seat until the next annual meeting. At that election the seat goes back to the voters, but only for whatever is left of the original term. The top finishers win the full three-year seats, and the winner with the fewest votes takes the shorter one. That's why last January four seats were filled: three for three years and one for a single year. This year it's back to normal: three seats, all for full three-year terms."),
    ("p", ELECTION_ORG_NEW),  # Tony's Dec 24 10:00 AM ET correction
    ("h", "Who can run"),
    ("p", "Any shareholder in good standing can run. Under state law, that means you're current on everything you owe the Association, you haven't been suspended or removed from a board by the state, and you have no felony conviction unless your civil rights were restored at least five years ago. Candidates also go through a background check under our Rules, and two co-owners of the same unit can't serve on the Board at the same time."),
    ("p", "There's no nominating committee and no official slate. Florida's rules don't allow one. Anyone eligible who files by the deadline goes on the ballot."),
    ("h", "How someone gets on the ballot: the notices and deadlines"),
    ("p", "Florida law sets the clock, counting back from election day:"),
    ("ul", ["At least 60 days before: the First Notice. The Park Office sent it November 18, by email through GetQuorum and by mail. It announced the meeting and invited anyone interested to run.",
            "40 days before (Friday, December 11, 4:00 PM): notice of intent. Each candidate gave the Association a signed, written notice of intent to run: by mail, email or in person (the form in the First Notice packet could be used), or online through the GetQuorum email.",
            "35 days before (Wednesday, December 16, 4:00 PM): the information sheet. Optional. One side of one page, written by the candidate and mailed with the ballot exactly as written. The Association can't edit it.",
            "At least 30 days before (by December 21): the Second Notice. Your ballot, the envelopes and the candidates' information sheets.",
            "Wednesday, January 6, 6:30 PM, North Clubhouse: Candidates Night. Come hear the candidates and ask your own questions!",
            "Tuesday, January 19, 4:00 PM: online voting closes.",
            "Wednesday, January 20, 1:00 PM, North Clubhouse Rec Hall (and on Zoom): the Annual Meeting and election."]),
    ("p", "You'll find who's running, and their information sheets, in your Second Notice ballot packet. And if no more people file than there are seats, there's no vote at all: the candidates simply take their seats."),
    ("p", "Next week, Part 2: how to vote, online or on paper, and how your vote is kept safe."),
    ("p", "Tony Ciaramitaro"),
    ("p", "Chair, Communications Committee"),
]
ELECTION_TEASER = "Every January we elect neighbors to the HOPH Board of Directors, and this year's election is Wednesday, January 20."  # R18: Tony's opening sentence
ELECTION_SOURCE = "Tony Ciaramitaro, Chair, Communications Committee"

# ---------- Dec 25 Friday build: five notices sent since the Dec 20 issue (verbatim from gotwicz; newest first) ----------
# RPM "Vantaca Web Portal Access Outside N. America": gotwicz 1a2a492e2c6d8485, Wed Dec 23 2026 3:23 PM ET.
WM_COPY_VANTACA = "2026-12-23-vantaca-web-portal-access-outside-n-america-notice.html"
VANTACA_TITLE = "Vantaca Web Portal Access Outside N. America"
VANTACA_SUBJECT = "[#XN10110725] Message from Home Owners of Palm Hill, Inc - Vantaca Web Portal Access Outside N. America"
VANTACA_SENT = "Wednesday, Dec 23, 2026, 3:23 PM ET"
VANTACA_BLOCKS = [
    ("p", "Dear Homeowner,"),
    ("p", "The Vantaca app and web portal are now inaccessible from outside North America. This is a result of tighter security measures introduced after last week's potential breach. RPM cannot restore access at this time, and Vantaca remains on heightened security. We are working with Vantaca on a solution and appreciate your patience."),
    ("p", "Homeowners: If you are traveling abroad and need to make a payment, please call our corporate headquarters at 727-581-2662 or email customerservice@resourcepropertymgmt.com. A member of our Accounts Receivable team will review your options with you."),
    ("p", "Board members: If you are traveling abroad and cannot access the portal to approve invoices, please contact your manager to approve them for you."),
    ("p", "We will keep you updated when this status changes. Thank you for your patience and understanding while Vantaca works diligently to keep our managed associations and their owners information safeguarded."),
    ("p", "Sincerely,"),
    ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
    ("p", "(727) 581-2662 | www.resourcepropertymgmt.com"),
]
VANTACA_TEASER = "The Vantaca app and web portal are now inaccessible from outside North America. RPM cannot restore access at this time, and Vantaca remains on heightened security."   # R18: source sentences
VANTACA_DATE = "Sent: Wednesday, Dec 23, 2026"

# Webmaster "Exercise Class - Holiday Cancellation": gotwicz 1a2a0dd560acb2cb, Tue Dec 22 2026 10:06 PM ET. Calendar agrees (Dec 29, Jan 1 cancelled).
WM_COPY_EXHOL = "2026-12-22-exercise-class-holiday-cancellation-notice.html"
EXHOL_TITLE = "Exercise Class - Holiday Cancellation"
EXHOL_SENT = "Tuesday, Dec 22, 2026, 10:06 PM ET"
EXHOL_P = "There will be no Exercise Class on Friday, December 25th, Tuesday, December 29th and Friday, January 1, 2027. Classes will resume on Tuesday, January 5, 2027, 9am, North Clubhouse."
EXHOL_BLOCKS = [("p", EXHOL_P), ("p", "Connie Paxhia"), ("p", "727-586-0313")]
EXHOL_DATE = "Classes resume: Tuesday, January 5, 2027, 9am, North Clubhouse"

# RPM "North Laundry Room Now Open": gotwicz 1a29dd05a4a1db83, Tue Dec 22 2026 7:53 AM ET.
WM_COPY_LAUNDRY = "2026-12-22-north-laundry-room-now-open-notice.html"
LAUNDRY_TITLE = "North Laundry Room Now Open"
LAUNDRY_SUBJECT = "[#XN10081927] Message from Home Owners of Palm Hill, Inc - North Laundry Room Now Open"
LAUNDRY_SENT = "Tuesday, Dec 22, 2026, 7:53 AM ET"
LAUNDRY_BLOCKS = [
    ("p", "Dear Residents,"),
    ("p", "We are pleased to announce that the North Laundry Room has new equipment installed and is open for use, effective this morning."),
    ("p", "Laundry Room Details:"),
    ("ul", ["Cost: $ 2.50 per load.",
            "Payment Options: Coins or the PayRange App (instructions are on the bulletin board by the entrance)",
            "Access Hours: 8:00 AM - 10:00 PM."]),
    ("p", "We kindly ask all residents to treat the machines and the laundry room with care so that it remains clean and functional for everyone's enjoyment."),
    ("p", "Thank you for your cooperation."),
    ("p", "Sincerely,"),
    ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
    ("p", "(727) 581-2662 | www.resourcepropertymgmt.com"),
]
LAUNDRY_TEASER = "The North Laundry Room has new equipment installed and is open for use. Access Hours: 8:00 AM - 10:00 PM."   # R18: source wording, lead-in trimmed
LAUNDRY_DATE = "Sent: Tuesday, Dec 22, 2026"

# Webmaster "Cornhole Tournament #2": gotwicz 1a29af0598128f66, Mon Dec 21 2026 6:29 PM ET (an empty first copy went out Dec 20).
WM_COPY_CORNHOLE2 = "2026-12-21-cornhole-tournament-2-notice.html"
CORNHOLE2_TITLE = "Cornhole Tournament #2"
CORNHOLE2_SENT = "Monday, Dec 21, 2026, 6:29 PM ET"
CORNHOLE2_P = "Just wanted to let everyone know the January 9, 2027 Cornhole sign up sheets & information are up in both clubhouses. PLEASE note there is a time change for the start. Registration starts at 11:15."
CORNHOLE2_BLOCKS = [("p", CORNHOLE2_P), ("p", "See you there!"), ("p", "Sandy & Earl Sullivan 518-866-2079. Let's fill it up!")]
CORNHOLE2_TEASER = "Cornhole sign up sheets & information are up in both clubhouses. PLEASE note there is a time change for the start. Registration starts at 11:15."   # R18: source wording, lead-in trimmed
CORNHOLE2_DATE = "Tournament: January 9, 2027"

# Webmaster "No Intermediate Yoga": gotwicz 1a299a0585caad0c, Mon Dec 21 2026 12:22 PM ET. Copy page keeps the sender's spelling as sent.
WM_COPY_YOGA = "2026-12-21-no-intermediate-yoga-notice.html"
YOGA_TITLE = "No Intermediate Yoga"
YOGA_SENT = "Monday, Dec 21, 2026, 12:22 PM ET"
YOGA_BLOCKS = [
    ("p", "There will be no Intermediate Yoga 12/23 or 12/30 (NCH ceiing maintenance). Class will resume Wednesday, 1/6 - 8am NCH."),
    ("p", "Merry Christmas and Happy New Year to all!"), ("p", "Namaste'"), ("p", "Peggy Novara")]
YOGA_TEASER = "There will be no Intermediate Yoga 12/23 or 12/30. Class will resume Wednesday, 1/6 - 8am NCH."   # R18: source sentences, parenthetical trimmed
YOGA_DATE = "Class resumes: Wednesday, 1/6"   # R148: time/place stay in the full notice

# ---------- Jan 3 Friday build: new Webmaster emails (verbatim; per-recipient unsubscribe footer left out) ----------
# Webmaster 'Jigsaw Puzzles': gotwicz 1a2c350725f9b067, Tuesday, Dec 29, 2026, 2:39 PM ET.
JAN3_JIGSAW_PUZZLES = 'Jigsaw Puzzles'
JAN3_JIGSAW_PUZZLES_PAGE = '2026-12-29-jigsaw-puzzles-notice.html'
JAN3_JIGSAW_PUZZLES_TEASER = 'Well, the puzzles are now in the North Laundry Room thanks to help from Elroy Bontrager, Greg Lockwood and Ted Silva - they did all the work, including taking the bookcases off my carport, stacking the pavers and sweeping!!!!'

# Webmaster 'Golf Information': gotwicz 1a2c34c18536dd4a, Tuesday, Dec 29, 2026, 2:34 PM ET.
JAN3_GOLF_INFORMATION = 'Golf Information'
JAN3_GOLF_INFORMATION_PAGE = '2026-12-29-golf-information-notice.html'
JAN3_GOLF_INFORMATION_TEASER = 'There will not be a Golf Adversary Meeting on Tuesday, January 5, 2027. Golf Lessons will resume this Sunday, January 3rd at 2:30pm. Please bring all clubs to the pro shop.'

# Webmaster 'Reminder Candidates Night - January 6th': gotwicz 1a2c2b58bcd30f1a, Tuesday, Dec 29, 2026, 11:49 AM ET.
JAN3_CANDIDATES_NIGHT = 'Candidates Night'
JAN3_CANDIDATES_NIGHT_PAGE = '2026-12-29-candidates-night-notice.html'
JAN3_CANDIDATES_NIGHT_TEASER = 'Name badges are required and will be checked at the door.'

# Webmaster 'Updates from Linda Keehl': gotwicz 1a2bdb33b7922edc, Monday, Dec 28, 2026, 12:29 PM ET.
JAN3_UPDATES_FROM_LINDA_KEEHL = 'Updates from Linda Keehl'
JAN3_UPDATES_FROM_LINDA_KEEHL_PAGE = '2026-12-28-updates-from-linda-keehl-notice.html'
JAN3_UPDATES_FROM_LINDA_KEEHL_TEASER = 'Chili Cook-Off and Feed. Celebration of Life- Gary Groom. Super Bowl Party.'

# Webmaster 'Cornhole Tournament': gotwicz 1a2d3469148c4700, Friday, Jan 1, 2027, 5:02 PM ET. Late email; Steven agreed Jan 1, 2027 to add it.
JAN3_CORNHOLE = 'Cornhole Tournament'
JAN3_CORNHOLE_PAGE = '2027-01-01-cornhole-tournament-notice.html'
JAN3_CORNHOLE_TEASER = 'There is a cornhole tournament on Saturday, January 9, 2027, registration starting at 11:00. Details are in both clubhouses. There are still a few openings on the sign up sheet in the north.'

WM_COPIES = [
    (JAN3_CORNHOLE_PAGE, JAN3_CORNHOLE, 'Friday, Jan 1, 2027, 5:02 PM ET', [('p', 'Just a reminder'), ('p', 'There is a cornhole tournament on Saturday, January 9, 2027, registration starting at 11:00. Details are in both clubhouses. There are still a few openings on the sign up sheet in the north.'), ('p', 'Contact Earl & Sandy Sullivan 518-866-2079 with any questions.'), ('p', 'Hope to see you there!'), ('p', 'Please remember to let us know if you cannot make it that day! Thank you.')], dict(title=JAN3_CORNHOLE)),

    (JAN3_JIGSAW_PUZZLES_PAGE, 'Jigsaw Puzzles', 'Tuesday, Dec 29, 2026, 2:39 PM ET', [('p', 'Well, the puzzles are now in the North Laundry Room thanks to help from Elroy Bontrager, Greg Lockwood and Ted Silva - they did all the work, including taking the bookcases off my carport, stacking the pavers and sweeping!!!!'), ('p', "Puzzles can be returned to my carport (there will be a table) if you aren't getting more. If you are, then just leave the puzzles on the counter in the laundry room."), ('p', 'There will be a bowl in which to put any pieces that are "found". I will try to find where they belong.'), ('p', "I would prefer that you don't put away the puzzles you are returning. I like to check them out before they are put away."), ('p', 'Due to lack of room, the 1000+ piece puzzles will be in the South Clubhouse.'), ('p', 'Correction from 1st web blast - the laundry room is only available from 8am to 10pm.'), ('p', 'Jane Singer')], dict(title=JAN3_JIGSAW_PUZZLES)),
    (JAN3_GOLF_INFORMATION_PAGE, 'Golf Information', 'Tuesday, Dec 29, 2026, 2:34 PM ET', [('p', 'There will not be a Golf Adversary Meeting on Tuesday, January 5, 2027.'), ('p', 'Golf Lessons will resume this Sunday, January 3rd at 2:30pm. Please bring all clubs to the pro shop.'), ('p', 'Caroline Zimmerman')], dict(title=JAN3_GOLF_INFORMATION)),
    (JAN3_CANDIDATES_NIGHT_PAGE, 'Reminder Candidates Night - January 6th', 'Tuesday, Dec 29, 2026, 11:49 AM ET', [('p', "Reminder: Candidates' Night is Wednesday, January 6 at 6:30 PM in the North Clubhouse."), ('p', 'Come hear the candidates and ask your own questions! Name badges are required and will be checked at the door. They must be a red badge or have a red shareholder red dot sticker. If you need one made, please allow a few days.'), ('p', 'Have a question for the candidates? Drop it in the question box in either clubhouse by Sunday, January 3rd.'), ('p', 'See you there!'), ('p', 'Elaine Lantz-Winegar'), ('p', 'You are invited to a Zoom webinar!'), ('p', 'When: Jan 6, 2027 06:30 PM Eastern Time (US and Canada)'), ('p', 'Topic: Candidates Night'), ('p', 'Join from PC, Mac, iPad, or Android:'), ('a', ('https://us06web.zoom.us/j/89423676609?pwd=zH59o8dIh6znQAS7Mx7LdcgpIWUM2A.1', 'https://us06web.zoom.us/j/89423676609?pwd=zH59o8dIh6znQAS7Mx7LdcgpIWUM2A.1')), ('p', 'Passcode:829072'), ('p', 'Webinar ID: 894 2367 6609'), ('p', 'Passcode: 829072')], dict(title=JAN3_CANDIDATES_NIGHT)),
    (JAN3_UPDATES_FROM_LINDA_KEEHL_PAGE, 'Updates from Linda Keehl', 'Monday, Dec 28, 2026, 12:29 PM ET', [('p', 'Chili Cook-Off and Feed'), ('p', 'I am pleased to announce that on Sun. Jan. 17th there will be a Chili Cook-Off and All you can Eat at the South clubhouse. There is a sign-up for chili cookers and the tickets are $10 for those wanting to try all the chilis. You can get tickets from Linda Keehl at coffees or from Doug Lorenz 214-789-8604. Drop your Chili off at 12:00 in a crock pot fully cooked. The doors will open to serve at 1:00. Yes,we will put the football game on.'), ('p', 'Celebration of Life- Gary Groom'), ('p', 'There will be a Celebration of Life for Gary Groom on Fri. Jan. 15th from 3-5:30 at the south clubhouse.'), ('p', 'Super Bowl Party'), ('p', 'Sunday Feb. 14th is Super Bowl Sunday and Yes we will have a party at the south clubhouse. There will be sign-ups for bringing hot and cold snacks to share. Look for more info to be coming out soon.'), ('p', 'If you have questions contact Linda Keehl 612-616-2701.')], dict(title=JAN3_UPDATES_FROM_LINDA_KEEHL)),

    # Dec 25 Friday build: five notices sent since Dec 20.
    (WM_COPY_VANTACA, VANTACA_SUBJECT, VANTACA_SENT, VANTACA_BLOCKS,
        dict(source="Source: Resource Property Management message to residents, copied as sent.",
             sender="Resource Property Management", title=VANTACA_TITLE)),
    (WM_COPY_EXHOL, EXHOL_TITLE, EXHOL_SENT, EXHOL_BLOCKS,
        dict(title=EXHOL_TITLE)),
    (WM_COPY_LAUNDRY, LAUNDRY_SUBJECT, LAUNDRY_SENT, LAUNDRY_BLOCKS,
        dict(source="Source: Resource Property Management message to residents, copied as sent.",
             sender="Resource Property Management", title=LAUNDRY_TITLE)),
    # Jan 3: do not regenerate the unpublished Dec 21 Cornhole Tournament #2 copy; Cornhole stays a calendar event (R143).
    (WM_COPY_YOGA, YOGA_TITLE, YOGA_SENT, YOGA_BLOCKS,
        dict(title=YOGA_TITLE)),
    # Dec 27: Tony's election series intro + Part 1 (Dec 24), with his 10:00 AM ET correction.
    (WM_COPY_ELECTION, ELECTION_SUBJECT, ELECTION_SENT, ELECTION_BLOCKS,
        dict(source="Source: Tony Ciaramitaro, Chair, Communications Committee, copied as sent (with his Dec 24 correction).",
             sender="Tony Ciaramitaro, Chair, Communications Committee", title=ELECTION_TITLE)),
    # Saturday late items (Steven, Dec 19 2026): Candidate Information Sheets, then Annual Membership Meeting second notice.
    (WM_COPY_CANDSHEETS, CANDSHEETS_SUBJECT, CANDSHEETS_SENT, CANDSHEETS_BLOCKS,
        dict(source="Source: Palm Hill Website Administrator notice, copied as sent.",
             sender="Website Administrator", title=CANDSHEETS_TITLE)),
    (WM_COPY_AMM, AMM_SUBJECT, AMM_SENT, AMM_BLOCKS,
        dict(title=AMM_TITLE)),
    # Dec 20 additions (Steven Dec 18 7:09 PM ET): coupon booklets, North Clubhouse rooms closed, 2nd parade, landscaping delay, Christmas Social.
    (WM_COPY_COUPON, COUPON_SUBJECT, COUPON_SENT, COUPON_BLOCKS,
        dict(source="Source: Resource Property Management message to residents, copied as sent.",
             sender="Resource Property Management", title=COUPON_TITLE)),
    (WM_COPY_NCHCLOSED, NCHCLOSED_SUBJECT, NCHCLOSED_SENT, NCHCLOSED_BLOCKS,
        dict(title=NCHCLOSED_TITLE)),
    (WM_COPY_PARADE2, PARADE2_SUBJECT, PARADE2_SENT, PARADE2_BLOCKS,
        dict(title=PARADE2_TITLE)),
    (WM_COPY_LANDSCAPE, LANDSCAPE_SUBJECT, LANDSCAPE_SENT, LANDSCAPE_BLOCKS,
        dict(source="Source: Resource Property Management message to residents, copied as sent.",
             sender="Resource Property Management", title=LANDSCAPE_TITLE)),
    (WM_COPY_XMAS_SOCIAL, XMAS_SOCIAL_SUBJECT, XMAS_SOCIAL_SENT, XMAS_SOCIAL_BLOCKS,
        dict(title=XMAS_SOCIAL_SUBJECT)),
    # Dec 11 Friday-evening additions (newest first): 2027 Election Candidates (RPM), Golf Course Closed (Webmaster).
    (WM_COPY_ELECT, ELECT_SUBJECT, ELECT_SENT, [
        ("p", ELECT_P1)] + [("p", n) for n in ELECT_NAMES] + [("p", ELECT_P2),
        ("p", "Sincerely,"),
        ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
        ("p", "(727) 581-2662 | www.resourcepropertymgmt.com")],
        dict(source="Source: Resource Property Management message to residents, copied as sent.",
             sender="Resource Property Management", title=ELECT_TITLE)),
    (WM_COPY_GOLFCLOSE, GOLFCLOSE_SUBJECT, GOLFCLOSE_SENT, [
        ("p", GOLFCLOSE_P1), ("p", GOLFCLOSE_P2)],
        dict(title=GOLFCLOSE_TITLE)),
    # Dec 13 DRAFT: North Block Captain (Dec 10), Candidates Night (Dec 6), Corn Hole Equipment (Dec 5) -- pages + notices.
    (WM_COPY_CANDNIGHT, CANDNIGHT_SUBJECT, CANDNIGHT_SENT, [
        ("h", CANDNIGHT_H), ("p", CANDNIGHT_P1), ("p", CANDNIGHT_P2), ("p", CANDNIGHT_P3), ("p", CANDNIGHT_P4),
        ("p", CANDNIGHT_SIG), ("p", CANDNIGHT_ROLE)],
        dict(source=CANDNIGHT_SOURCE, title=CANDNIGHT_TITLE)),
    (WM_COPY_CORNHOLE_EQ, CORNHOLE_EQ_SUBJECT, CORNHOLE_EQ_SENT, [
        ("p", CORNHOLE_EQ_P1), ("p", CORNHOLE_EQ_SIG)],
        dict(source=CORNHOLE_EQ_SOURCE, title=CORNHOLE_EQ_TITLE)),
    # R186/R188/R187: Dec 5 HOPH Board deadline, Holiday Cruisers, Mahjong cancellation (pages + notices).
    (WM_COPY_HOPH, HOPH_SUBJECT, HOPH_SENT, [
        ("h", HOPH_DEADLINE),
        ("p", HOPH_BODY),
        ("p", "Thanks!"),
        ("p", "Tony")],
        dict(source=HOPH_SOURCE, title=HOPH_TITLE, sender="Tony Ciaramitaro")),
    (WM_COPY_CRUISERS, CRUISERS_SUBJECT, CRUISERS_SENT, [
        ("p", CRUISERS_P1),
        ("p", CRUISERS_P2),
        ("p", CRUISERS_P3),
        ("p", CRUISERS_P4),
        ("p", CRUISERS_P5),
        ("p", CRUISERS_P6),
        ("p", CRUISERS_P7),
        ("p", CRUISERS_P8),
        ("p", CRUISERS_P9),
        ("p", CRUISERS_SIG),
        ("p", CRUISERS_ROLE),
        ("p", CRUISERS_PHONE)],
        dict(source=CRUISERS_SOURCE, title=CRUISERS_TITLE)),
    (WM_COPY_MAHJONG, MAHJONG_SUBJECT, MAHJONG_SENT, [
        ("p", MAHJONG_BODY),
        ("p", MAHJONG_SIG)],
        dict(source=MAHJONG_SOURCE, title=MAHJONG_TITLE)),
    # R166: Oct 19 holiday card reprint (page + notice). Then R165 greeting, R164 Recycling / Election Inspectors.
    (WM_COPY_CARD, CARD_SUBJECT, CARD_SENT, [
        ("p", CARD_OPEN),
        ("h", CARD_HOW),
        ("ul", CARD_UL),
        ("p", CARD_DEADLINES),
        ("p", CARD_HUNDRED),
        ("p", CARD_CONTACT),
        ("p", CARD_CLOSE),
        ("p", CARD_SIG)],
        dict(source=CARD_SOURCE, title=CARD_TITLE)),
    # R167: Fireside Chat letter page (not a Community Notice).
    (WM_COPY_FIRE, FIRE_SUBJECT, FIRE_SENT, FIRE_BLOCKS,
        dict(source=FIRE_SOURCE, title=FIRE_TITLE)),
    # R165: Christmas Greeting Reminder (Dec 4 7:28 PM ET), then R164 Recycling (11:28 AM ET) and Election Inspectors (9:24 AM ET).
    (WM_COPY_GREET, GREET_SUBJECT, GREET_SENT, [
        ("p", "Steve,"),
        ("p", GREET_P1),
        ("p", "Thanks"),
        ("p", "Bill Bender")],
        dict(source="Source: email from Bill Bender, Dec 4, 2026; wording copied as sent.",
             sender="Bill Bender", title=GREET_TITLE)),
    # R164: Recycling (Dec 4 11:28 AM ET) then Election Inspectors (Dec 4 9:24 AM ET). Cantata email is a source page, not a notice.
    (WM_COPY_RECYCLE, RECYCLE_TITLE, RECYCLE_SENT, [
        ("p", RECYCLE_P1), ("p", RECYCLE_P2), ("p", RECYCLE_P3), ("p", "Elroy Bontrager")],
        dict(title=RECYCLE_TITLE)),
    (WM_COPY_INSPECT, INSPECT_SUBJECT, INSPECT_SENT, [
        ("p", INSPECT_BODY),
        ("p", "Sincerely,"),
        ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
        ("p", "(727) 581-2662 | www.resourcepropertymgmt.com")],
        dict(source="Source: Resource Property Management message to residents, copied as sent.",
             sender="Resource Property Management", title=INSPECT_TITLE)),
    (WM_COPY_LOVE, LOVE_SUBJECT, LOVE_SENT, [
        ("p", LOVE_P1), ("p", LOVE_P2), ("p", LOVE_P3), ("p", LOVE_P4),
        ("p", "Bonnie Swanson \u2013 Narrator"),
        ("p", "Mollie Cardno \u2013 Musical Director")],
        dict(title=LOVE_SUBJECT)),
    # Dec 3 2026: Golf Fore the Cause flyer copy page (image + transcribed text, same pattern as the Nov 13 parade flyer).
    (WM_COPY_GOLFFORE, "Golf Fore The Cause", "Wednesday, Dec 2, 2026, 8:08 AM ET",
        [("img", (GOLFFORE_IMG, GOLFFORE_ALT)), ("p", "Save the Date"), ("p", GOLFFORE_TITLE), ("p", "Saturday, February 27, 2027")]
        + [("p", x) for x in GOLFFORE_LINES] + [("p", x) for x in GOLFFORE_PARAS],
        dict(title="Golf Fore The Cause")),
    # Dec 3 2026: David Bates's note, newest first (Dec 1, 6:32 AM ET).
    (WM_COPY_DAVID, DAVID_SUBJECT, DAVID_SENT, [("p", DAVID_BODY)],
        dict(source="Source: email note from David Bates, Dec 1, 2026; wording copied as sent.", sender="David Bates", title=DAVID_TITLE)),
    # Steven Nov 28 2026: newest first (coffee/Christmas Breakfast 5:03 AM, then Nov 20 items).
    (WM_COPY_COFFEE_XMAS, COFFEE_XMAS_SUBJECT, COFFEE_XMAS_SENT, COFFEE_XMAS_BLOCKS,
        dict(title=COFFEE_XMAS_TITLE)),  # default source/sender (L27/L29: never "Palm Hill Webmaster" or "Linda Keehl," on the Source line)
    # Steven Nov 20 2026 6:33 PM ET: newest first (Thanksgiving 4:02 PM, Spectrum 1:32 PM, pianist Nov 19).
    (WM_COPY_HOLIDAY_SCHED, HOLIDAY_SCHED_SUBJECT, HOLIDAY_SCHED_SENT, HOLIDAY_SCHED_BLOCKS,
        dict(source="Source: Resource Property Management message to residents, Nov 20, copied as sent.",
             sender="Resource Property Management", title=HOLIDAY_SCHED_TITLE)),
    (WM_COPY_SPECTRUM, SPECTRUM_SUBJECT, SPECTRUM_SENT, SPECTRUM_BLOCKS,
        dict(source="Source: Resource Property Management message to residents, Nov 20, copied as sent.",
             sender="Resource Property Management", title=SPECTRUM_TITLE)),
    (WM_COPY_PIANIST, PIANIST_SUBJECT, PIANIST_SENT, PIANIST_BLOCKS,
        dict(title=PIANIST_TITLE)),
    # R141 (Steven Nov 20 2026 5:03 PM ET): RPM valet-trash email, plus Bob Newport's clear-bags note at the end.
    (WM_COPY_VALET, VALET_SUBJECT, VALET_SENT, VALET_BLOCKS,
        dict(source="Source: Resource Property Management message to residents, Nov 17, copied as sent. Clear-bags sentence from Webmaster notice (Bob Newport), Nov 18.",
             sender="Resource Property Management", title=VALET_TITLE)),
    # Sat Nov 14 2026 9:38 AM ET correction (Steven: add then end changes): newest first
    (WM_COPY_GAME_NIGHT, GAME_NIGHT_SUBJECT, GAME_NIGHT_SENT, [
        ("p", GAME_NIGHT_BODY),
        ("p", "Gail Stott"),
        ("p", "Webmaster")],
        dict(title=GAME_NIGHT_TITLE)),
    # Fri Nov 13 2026 sweep (Steven approved): newest first; parade and route are image-only flyers (R60a)
    (WM_COPY_CANTATA, "Singing Ensemble for Christmas Cantata", "Friday, Nov 13, 2026, 12:30 PM ET", [
        ("p", "Share your singing talents with us as the Palm Hill Christmas Cantata Ensemble begins rehearsing this Sunday!"),
        ("p", "To accommodate those attending the Fall Festival, this weekend's rehearsal will take place at 7:00 p.m. in the North Clubhouse."),
        ("p", "The Cantata will be presented on Sunday, December 6th at 4:00 p.m. in the North Clubhouse, celebrating the true meaning of Christmas through song and narration."),
        ("p", "We hope you will join us!"),
        ("p", "Many thanks,"),
        ("p", "Mollie Cardno"),
        ("p", "Palm Hill Cantata Ensemble")],
        dict(title=CANTATA_TITLE)),
    (WM_COPY_ROUTE, "Christmas Golf Cart Route", "Friday, Nov 13, 2026, 10:38 AM ET", [
        ("img", (ROUTE_IMG, ROUTE_ALT)),
        ("p", "Palm Hill Country Club"),
        ("p", "1800 Seminole Boulevard"),
        ("p", "Largo, Florida 33778"),
        ("p", "Office: (727) 581-8729")],  # R133 (Steven Nov 15 2026): official ZIP + office phone; handwritten START/END labels not transcribed (R133b)
        dict(title=ROUTE_TITLE)),
    (WM_COPY_PARADE, "Palm Hill Annual Golf Cart Parade", "Friday, Nov 13, 2026, 10:36 AM ET", [
        ("img", (PARADE_IMG, PARADE_ALT)),
        ("p", "Palm Hill Annual Christmas Golf Cart Parade"),
        ("p", "December 12th, 2026"),
        ("p", "Line up 5:30 PM in front of the North Clubhouse"),
        ("p", "Ending at South Clubhouse"),
        ("p", "Batteries should be fully charged."),
        ("p", "Parade takes 1.5 hours to complete.")],
        dict(title=PARADE_TITLE)),
    (WM_COPY_SCAM, "Amazon Scam Email", "Thursday, Nov 12, 2026, 1:29 PM ET", [
        ("p", "Attention Residents:"),
        ("p", SCAM_BODY),
        ("p", "Thanks!"),
        ("p", "Bob Newport")],
        dict(title=SCAM_TITLE)),
    # Nov 15 sweep (Thu Nov 12 2026): newest first
    (WM_COPY_IRRIGATION, "[#XN9559224] Message from Home Owners of Palm Hill, Inc - North Irrigation Down", "Thursday, Nov 12, 2026, 12:13 PM ET", [
        ("p", "Dear Homeowners,"),
        ("p", IRRIGATION_BODY),
        ("p", "Until repairs are complete, the North section's irrigation system will remain off. We will update you when the system is back in service."),
        ("p", "Thank you for your patience. If you have questions, please contact the Association office at (727) 581-8729."),
        ("p", "Sincerely,"),
        ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
        ("p", "(727) 581-2662 | www.resourcepropertymgmt.com")],
        dict(source="Source: Resource Property Management message to residents, copied as sent.",
             sender="Resource Property Management", title=IRRIGATION_TITLE)),
    (WM_COPY_EXERCISE, "Exercise Class Beginning Tuesday, November 17th", "Tuesday, Nov 10, 2026, 11:22 PM ET", [
        ("p", EXERCISE_BODY),
        ("p", "Connie Paxhia"),
        ("p", "727-586-0313")],
        dict(title=EXERCISE_TITLE)),
    (WM_COPY_TOG_INSTR, "Taste of Golf Instructions", "Tuesday, Nov 10, 2026, 12:20 PM ET", [
        ("p", TOG_INSTR_BODY),
        ("ul", TOG_INSTR_BULLETS),
        ("p", "Carolyn Zimmerman")],
        dict(title=TOG_INSTR_TITLE)),
    (WM_COPY_LADIES_LUNCH, "December 2, 2026 Ladies Christmas Luncheon", "Monday, Nov 9, 2026, 2:58 PM ET", [
        ("p", LADIES_LUNCH_BODY),
        ("p", "Submitted by:"),
        ("p", "Sandy Obi"),
        ("p", "(585)797-4299")],
        dict(title=LADIES_LUNCH_TITLE)),
    # Sat Nov 7 morning sweep: newest first (Chair Yoga Sat 6:37 AM ET, then the Fri 10:23 AM ET water reschedule)
    (WM_COPY_CHAIR_YOGA, "Chair Yoga class canceled Monday", "Saturday, Nov 7, 2026, 6:37 AM ET", [
        ("p", CHAIR_YOGA_BODY),
        ("p", "Rebecca Baker"),
        ("p", "(509) 630-3403")],
        dict(title=CHAIR_YOGA_TITLE)),
    (WM_COPY_WATER_1111, WATER_1111_TITLE, "Friday, Nov 6, 2026, 10:23 AM ET", [
        ("p", WATER_1111_BODY),
        ("p", "Sincerely,"),
        ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
        ("p", "(727) 581-2662 | www.resourcepropertymgmt.com")],
        dict(source="Source: Resource Property Management message to residents, copied as sent.",
             sender="Resource Property Management", title=WATER_1111_TITLE)),
    # Sat Oct 31 6 PM sweep: Sat Oct 31 Webmaster emails, verbatim (staged pending Steven); flyer shown as sent, its words as text (R60a)
    (WM_COPY_CORNHOLE, "Cornhole Tournament", "Saturday, Oct 31, 2026, 11:11 AM ET", [
        ("img", (CORNHOLE_IMG, "Cornhole Tournament. Palm Hill Country Club. Saturday, November 28, 2026. Registration ends at 10:15AM. $5 per player, includes hot dog lunch. All levels welcome. Sign up in both clubhouses. Contact Earl & Sandy Sullivan 518-866-2079.")),
        # the email body is one flyer image (no text); shown as sent, its words as text (R60a; R101: flyer phone number included -- Steven Oct 31 7:33 PM)
        ("p", "Cornhole Tournament, Palm Hill Country Club"),
        ("p", "Saturday, November 28, 2026"), ("p", "Registration ends at 10:15AM"),
        ("p", "$5 per player, includes hot dog lunch"), ("p", "All levels welcome"),
        ("p", "Sign up in both clubhouses"), ("p", "Contact Earl & Sandy Sullivan 518-866-2079")]),
    (WM_COPY_SENIOR_LL, "REMINDER: Senior Empowerment Lunch & Learn", "Saturday, Oct 31, 2026, 9:53 AM ET", [
        ("h", "Senior Empowerment Lunch & Learn"),
        ("p", "When: Wednesday, November 4"), ("p", "Time: 10 a.m.\u20131 p.m."), ("p", "Where: South Clubhouse"),
        ("p", "A few friendly reminders:"),
        ("p", "Please arrive no earlier than 10 a.m."),
        ("p", "Lunch registration is now closed. Advance sign-up was required to receive lunch."),
        ("p", "You may still attend without signing up."),
        ("p", "Please plan to stay until 1 p.m. to hear from all healthcare providers and visit each table."),
        ("p", "Please sign in when you arrive."),
        ("p", "We look forward to seeing you there!"),
        ("p", "Your Palm Hill Wellness Team & Largo Police Senior Services"),
        ("p", "Respectfully submitted,"), ("p", "Bonnie Swanson")],
        dict(title="Senior Empowerment Lunch & Learn")),
    (WM_COPY_WORSHIP, "Reminder - Worship Service Tomorrow", "Saturday, Oct 31, 2026, 8:02 AM ET", [
        ("h", "Worship Service"),
        ("p", "Sunday, November 1"), ("p", "4:00 p.m.  (Doors open at 3:30)"),
        ("p", "Please join us at our Palm Hill Worship service on Sunday, November 1 at 4 o\u2019clock in the North Club House."),
        ("p", "Communion will be served and the Palm Hill Worship Choir, along with Barbara Brubaker on the piano, will fill the hall with music.   If you would like to sing with the choir or play an instrument,  please contact Mollie at 269-317-6890."),
        ("p", "This is a non-denominational service and all are welcome.   Our mission is to provide a place for all to connect with God. Our purpose is to Love God,  Love People, Reach Up,  Reach Out and Reach In."),
        ("p", "For information please contact our Worship Team: Claudia Hartz  (315) 368-8166, Steve or Maureen Livers (727) 481-8142, Mollie Cardno (269) 317-6890, Bernadette Witkiewicz (585) 749-2348, Bonnie Swanson (716) 870-3208."),
        ("p", "Submitted by:"), ("p", "Claudia  Hartz"), ("p", "Worship Team")],
        dict(title="Worship Service")),
    # Sat Oct 31 morning sweep: Fri Oct 30 evening Webmaster emails, verbatim (staged pending Steven)
    (WM_COPY_CHANNEL, "How to access the Palm Hill Community Channel", "Friday, Oct 30, 2026, 7:54 PM ET", [
        ("h", "How to Watch the Palm Hill Community Channel"), ("h", "Using Your XUMO Remote"),
        ("p", "Follow these simple steps to access Palm Hill Community News and Meetings on your television."),
        ("p", "Step 1: Turn on your television."),
        ("p", "Step 2: Select Spectrum and go to any TV channel."),
        ("p", "Step 3: Press the Back button on your XUMO remote twice."),
        ("p", "Step 4: At the top of your TV screen, you should see the following menu:"),
        ("p", "Home | Live TV | My Library | On Demand"),
        ("p", "Make sure Home is highlighted."),
        ("p", "Step 5: Using the large center navigation button on your XUMO remote, continue moving down through the Home screen until you reach the bottom."),
        ("p", "Step 6: Look for \u201cMy Community Channel.\u201d"),
        ("p", "Step 7: Highlight the bright blue \u201cView Now\u201d button and press the center OK/Select button on your remote."),
        ("p", "Step 8: Your Palm Hill Community Channel will open!"),
        ("p", "You\u2019re all set!"),
        ("p", "You can now enjoy Palm Hill Community News, meetings, and other important community information right from your television."),
        ("p", "Gail Stott"), ("p", "Webmaster"), ("p", "Palmhill.webmaster1@gmail.com")]),
    (WM_COPY_LINK_DEC, "December Link Deadline", "Friday, Oct 30, 2026, 6:44 PM ET", [
        ("p", "The next Link Deadline arrives this Thursday, November 5. Anything you need or want to appear in the December Link needs to be submitted by November 5."),
        ("p", "Submit your information to:"), ("p", "phcclink@gmail.com"),
        ("p", "Thank you,"), ("p", "Lisa Bria"), ("p", "727- 417-6742")]),
    # Oct 29 emails (Steven Oct 30 2026 8:29 PM), verbatim; the 5th element (optional) = notice_page.render keywords (R95)
    (WM_COPY_AMAZON, "Missing Amazon Package", "Thursday, Oct 29, 2026, 1:54 PM ET", [
        ("p", "We are search for an Amazon package that was delivered to the wrong address.  If you happen to see it please get in touch with Teddi McCune 727-481-1855 at 31 Thatch Palm W."),
        ("p", "Thank you!"), ("p", "Teddi McCune")]),
    (WM_COPY_WATER_S, "Message from Home Owners of Palm Hill, Inc - South Potable Water Shut off  Wednesday, November 4, 2026 from 10:00am for approximately 2 hours", "Thursday, Oct 29, 2026, 1:45 PM ET", [
        ("p", "Resident requested - South Potable Water Shut off  Wednesday, November 4, 2026 from 10:00am for approximately 2 hours"),
        ("p", "Sincerely,"), ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc"),
        ("p", "(727) 581-2662 | www.resourcepropertymgmt.com")],
        dict(source="Source: Resource Property Management message to residents, copied as sent.", sender="Resource Property Management",
             title="South Potable Water Shut off")),
    (WM_COPY_SOCIAL_SHUFFLE, "Social Shuffle Begins Monday. November 2nd", "Thursday, Oct 29, 2026, 12:36 PM ET", [
        ("p", "Join us for Social Shuffle in the North Shuffleboard Courts on Monday\u2019s at 11:00am, beginning November 2nd, 2026."),
        ("p", "This is a weekly event which runs through March of 2027. Social Shuffle is a great way to learn more about the game of Shuffleboard. All skill levels are welcome."),
        ("p", "Please remember to wear closed toe shoes for your safety."),
        ("p", "If you have any questions, call Stewart."), ("p", "702-544-2649")]),
    (WM_COPY_MENS_GOLF, "Palm Hill Men's Golf Association Meeting", "Thursday, Oct 29, 2026, 10:43 AM ET", [
        ("h", "Palm Hill Men's Golf Association Meeting"),
        ("p", "When:   Monday, November 2, 2026"), ("p", "Time:   10:30 AM"), ("p", "Where:  North Clubhouse"),
        ("p", "If you have any questions please let one of us know."),
        ("p", "Jeff Wesolowski, President"), ("p", "Randy Mitchell, Vice President"), ("p", "Wayne Marshall, Secretary"), ("p", "Tom Locher, Treasurer")]),
    (WM_COPY_SPAGHETTI, "Spaghetti Tickets - Still Available", "Thursday, Oct 29, 2026, 10:13 AM ET", [
        ("p", "If anyone wants Spaghetti tickets for Sat November 14th please contact Mary Lou Shaw at 608-312 -6958.I was called back to Massachusetts on a family emergency. Sorry for any inconvenience."),
        ("p", "Joe Martin"), ("p", "Mesco")]),
    (WM_COPY_LIBRARY, "Library Closed starting the week of October 26th", "Thursday, Oct 22, 2026, 1:48 PM ET", [
        ("p", "We are very excited to offer our residents and their guests the experience of our Haunted Library again this year.  Our designer, Duane Smathers, along with Judy Flannigan, will be creating another Library that will definitely reflect the Halloween spirit."),
        ("p", "As additional animatronics will be featured, they will need the upcoming week to transform the room.   Therefore the Library will be closed beginning MONDAY, OCTOBER 26TH through SUNDAY, NOVEMBER 1ST."),
        ("p", "If you would like to pick up a book, please do so by Sunday the 25th.  To return books during that week,  Heidi Weeks has kindly placed a box in our main Recreation Hall near the curtain by the library for that purpose.   We so appreciate everyone's understanding and patience."),
        ("p", "Thank you,"),
        ("p", "Mollie Cardno"), ("p", "Inside Entertainment"), ("p", "North Recreation Hall")]),
    (WM_COPY_STOP, "Please observe important stop sign rules", "Wednesday, Oct 21, 2026, 9:42 AM ET", [
        ("p", "We hope this message finds you well. We are writing to remind all residents and their guests to please observe the posted speed limits and come to a complete stop at all stop signs throughout our community."),
        ("p", "As our northern friends join us for the season, there will be more vehicles on the road, making it even more important that we all follow these safety guidelines."),
        ("p", "The safety of our residents, their families, and guests is our top priority. Many of our neighbors enjoy walking, jogging, and cycling throughout Palm Hill, and we want to ensure everyone can do so safely."),
        ("p", "Please remember to:"),
        ("ul", ["Observe the posted speed limit at all times",
                "Come to a complete stop at all stop signs whether you are in a car, on a bike or in a golf cart",
                "Watch for pedestrians, cyclists, and golf carts",
                "Remind your guests and service providers of these safety rules"]),
        ("p", "Your cooperation in maintaining a safe environment for everyone is greatly appreciated. If you have any questions or concerns, please don't hesitate to contact the office at (727) 581-8729."),
        ("p", "Thank you for your attention to this important matter."),
        ("p", "Sincerely,"),
        ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc")]),
    (WM_COPY_SOUTHREC, "2027 South Rec Club Seeking Officers", "Wednesday, Oct 21, 2026, 9:34 AM ET", [
        # the email body is one flyer image (no text); the flyer is shown as sent, alt text = its words (personal phone numbers left out)
        ("img", (SOUTHREC_IMG, "South Recreation Club. 2027 Election. Make a Difference! The South Recreation Club has the following positions available for the 2027 election: Inside Entertainment, Outside Entertainment, Bazaar Director. Deadline: December 2, 2026 at the close of the business meeting. If you're interested, please contact a search committee member: Joan Dougall, Martha Ladd, Tony Ciaramitaro. Get Involved... Help Keep Our Club Great! Thank you!")),
        ("p", "The South Recreation Club has the following positions available for the 2027 election: Inside Entertainment, Outside Entertainment, Bazaar Director."),
        ("p", "DEADLINE: December 2, 2026 at the close of the business meeting."),
        ("p", "If you're interested, please contact a search committee member: Joan Dougall, Martha Ladd, Tony Ciaramitaro.")]),
    (WM_COPY_SANIT, "Help with maintaining Sanitation Field", "Thursday, Oct 22, 2026, 1:42 PM ET", [
        ("p", "Dear Palm Hill Residents,"),
        ("p", "We need your help in maintaining our sanitation field and keeping disposal areas properly organized."),
        ("p", "Brush Dumpster - Brush Only: Please remember that the brush dumpster is designated for brush and yard waste ONLY. Do not place any trash, plastic bags, or other materials in this dumpster or on the brush pile near it. Only natural brush and plant material should be disposed of here."),
        ("p", "Broken Pavers: If you have broken pavers, please do not leave them in the sanitation field. All broken pavers and similar construction debris should be placed in the construction dumpster."),
        ("p", "Proper sorting helps us manage waste efficiently and keeps costs down for our community. Thank you for your cooperation in following these guidelines."),
        ("p", "If you have questions about where to dispose of specific items, please contact the office at (727) 581-8729."),
        ("p", "Thank you for helping keep Palm Hill clean and well-maintained."),
        ("p", "Sincerely,"),
        ("p", "Resource Property Management, Inc. on behalf of Home Owners of Palm Hill, Inc")]),
    (WM_COPY_COUPLES, "Couples Golf Leagur", "Tuesday, Oct 20, 2026, 11:59 PM ET", [   # subject as sent
        ("p", "Couples Golf League will be starting November 5th. A sign-up sheet for play and a Host Sign-up sheet, for the whole season, is posted at the Pro Shop. Couples League needs Hosting Volunteers."),
        ("p", "For Palm Hill Couples interested, please sign up and reach out to Mike McCarthy with any questions."),
        ("p", "Look forward to a fun Golf Season!"),
        ("p", "Julie Hughes")]),
    (WM_COPY_PANCAKES, "November Pancakes & Coffee Volunteers", "Thursday, Oct 15, 2026, 10:29 AM ET", [
        ("p", "An announcing chairperson is needed for the month of November for the North Club House coffees."),
        ("p", "8 volunteers are needed for November coffees in the North."),
        ("p", "14 volunteers are needed for pancakes on November 14th - arrival time is 7:30 AM"),
        ("p", "Please use the sign up sheets on the bulletin board at the north clubhouse."),
        ("p", "Thank you,"),
        ("p", "Mollie Cardon")]),
    (WM_COPY_SHUFFLE, "Shuffleboard Information", "Monday, Oct 12, 2026, 5:24 PM ET", [
        ("h", "With shuffleboard season approaching, just a few reminders:"),
        ("ul", ["For safety reasons, please do not walk on the courts.",
                "After use, return the disc to holders, and place under benches.",
                "After use, return cue sticks to wall hangers.",
                "When leaving the buildings, close the windows and turn off the lights and fans.",
                "All persons under 18 years old must be accompanied by an adult.",
                "No smoking.",
                "For safety, wear closed toe shoes"]),
        ("h", "Additional information for the north courts with embedded beads:"),
        ("ul", ["Do not drop the disc directly onto the beaded surface, as that can dislodge the beads. Place the disc outside of the playing area and push them forward into the kitchen to start play."]),
        ("p", "Thank you from the Shuffleboard Club.")]),
    (WM_COPY_GOLF, "Taste of Golf", "Wednesday, Oct 14, 2026, 11:31 PM ET", [
        ("h", "Palm Hill Country Club"),
        ("h", "\u201cTaste of Golf\u201d"),
        ("h", "November 18, 2026; 10 AM"),
        ("p", "Welcome New Golfers & Residents for a fun filled day to learn & play golf."),
        ("p", "Meet at Pro Shop.  Event is FREE."),
        ("p", "Golf teachers on each hole, teaching golf basics: Golf etiquette, Warm-up, Driving, Chipping, Putting, Reading the green."),
        ("p", "Not a golfer\u2026.Come walk & watch & enjoy the beauty of the course."),
        ("p", "Treats on each hole & enjoy a Hot Dog on the Pro Shop patio!"),
        ("p", "Join in on the fun and meet new friends!"),
        ("p", "Sign Up sheets:  Pro Shop, North Clubhouse, South Clubhouse"),
        ("p", "Questions contact:"),
        ("p", "Caroline Zimmerman")]),
]

# ---------- Community Notices (3): resident flyer + ice machine notice pages ----------
# Steven Oct 24 11:38 AM: Bill Bender's flyer (gotwicz, bbenderfla@outlook.com, Fri Oct 23 11:38 PM ET, "Please add to your news
# letter....", attachment "Mari, Card.jpg"; the message is in Spam and stays there). Page = flyer image + its text as printed.
# Bill's email/phone are printed on the flyer as the program contact, so they are kept.
HOLIDAY_PAGE = "2026-10-23-holiday-greeting-distribution-plan.html"
HOLIDAY_IMG = "/pages/assets/notices/2026-10-23-holiday-greeting-distribution-plan.jpg"  # copy of /workspace/sweep/1024-0930/bill-bender-mari-card.jpg
HOLIDAY_BLOCKS = [
    ("img", (HOLIDAY_IMG, "Holiday Greeting Distribution Plan flyer")),
    ("h", "Holiday Greeting Distribution Plan"),
    ("p", "A simple way for Palm Hill residents to send holiday greetings to friends and neighbors within the community."),
    ("h", "Purpose"),
    ("p", "To offer shareholders a distribution plan for holiday greetings at Hanukkah and Christmas time. Limited to addresses within Palm Hill that do not require postage."),
    ("h", "How It Works"),
    ("ul", ["Send 1 or 1100 greetings — there is no minimum or limit.",
            "Save the cost of outside postage, currently about $.82 per item in the U.S.",
            "Any resident can participate, limited to greetings within Palm Hill.",
            "Address greetings as you would a normal letter: name and address.",
            "Greetings will be deposited in specially designated drop boxes in the clubhouses. Deposits can be made anytime the boxes are available.",
            "Boxes will be monitored and emptied as necessary. Contents will be stored until holiday week.",
            "If you are leaving, please drop off before you depart.  If you are not on site, please contact Bill for instructions."]),
    ("h", "Important Notes"),
    ("ul", ["Amazon and Wal-Mart have online offerings now!",
            "Sorting will take place as often as necessary by our committee.",
            "Please clearly mark on the envelope any cards for Hanukkah to ease sorting."]),
    ("h", "Distribution"),
    ("ul", ["Distribution will be made by residents approximately 1 week before Hanukkah or Christmas.",
            "In addition to our 1100 homes, cards will also be accepted for the administration offices and maintenance employees.",
            "Canadian and Northern friends: feel free to reach out for suggestions on getting your cards to us."]),
    ("h", "Volunteers Welcome"),
    ("p", "As the program develops, additional folks will be needed for various tasks. Please notify us if you would like to help."),
    ("h", "Contact"),
    ("p", "Comments or questions should be directed to:"),
    ("p", "Bill Bender"), ("p", "BBenderfla@outlook.com"), ("p", "315-520-0263"),
    ("h", "Friends Greeting Friends"),
    ("p", "This program is solely to encourage friends and neighbors to connect during the holiday season — friends greeting friends. Share your thoughts."),
    ("p", "Thank you... Let’s Succeed!!!!!"),
    ("p", "Bill Bender, Kate Wesoloowski, & Mike Okash")]
# Steven Oct 24 1:27 PM: North Clubhouse ice machine notice = Elaine Cole's sentence (Oct 14 P&E report, verbatim) + Steven's own
# confirmed details (he checked it in person), his words formed into sentences, no added facts. Title chosen (no source heading).
ICE_PAGE = "2026-10-24-north-clubhouse-ice-machine-moved-notice.html"
ICE_TITLE = "North Clubhouse Ice Machine Moved"   # chosen title (flagged: no source heading)
ICE_ELAINE = "The ice machine has been relocated so it no longer is a nuisance to the classes."   # Elaine Cole, P&E Oct 14, verbatim
ICE_STEVEN = ["The ice machine in the North Clubhouse was moved out of the North meeting room and into the pool table room.",
              "It's more convenient, and people getting ice won't disturb any meetings going on in the meeting room."]
_ICE_PE = "2026-10-14-planning-and-environmental-committee-report.html"
ICE_TEASER = ICE_STEVEN[0]
# Generated notice pages (scripts/notice_page.py render): one dict per page; the core writes each page and its Listen copy.
NOTICE_PAGES = [
    dict(page=HOLIDAY_PAGE, subject="Please add to your news letter....", sent="Friday, Oct 23, 2026, 11:38 PM ET", blocks=HOLIDAY_BLOCKS,
         kw=dict(source="Source: flyer from Bill Bender (Mari, Card.jpg), shown as sent with its text transcribed as printed.",
                 title="Holiday Greeting Distribution Plan", sender="Bill Bender")),
    dict(page=ICE_PAGE, subject=ICE_TITLE, sent="Saturday, Oct 24, 2026", blocks=[
        ("h", "From the Planning and Environmental Committee Report (Oct 14, Elaine Cole)"), ("p", ICE_ELAINE),
        ("h", "Details confirmed by Steven Leonowicz"), ("p", " ".join(ICE_STEVEN))],
         kw=dict(source="Source: Oct P&E Committee Report", source_href=BASE + _ICE_PE, title=ICE_TITLE,
                 sender="Oct P&E Committee Report (Elaine Cole); details confirmed by Steven Leonowicz")),
]
# Source-verbatim checks: (exact sentence, report page it must appear in, rule note)
SOURCE_VERBATIM = [(ICE_ELAINE, _ICE_PE, "R60c: Elaine's ice machine sentence must be verbatim from the P&E Oct 14 report")]

# ---------- Community Notices (4): teasers (R18) and the notice list, in order; earlier-issue drops ----------
LINDA_TEASER = "Halloween Dance tickets are sold out. Be respectful at clubhouses. Largo Evening Market: Sat. Oct. 24th, 5-9pm, Ulmer Park."  # R42/R18: Linda's own words, all 3 sections, 3 lines max
SANIT_TEASER = "The brush dumpster is designated for brush and yard waste ONLY. Broken pavers should be placed in the construction dumpster."  # R18: source sentences, light trims
COUPLES_TEASER = "Couples Golf League will be starting November 5th. Couples League needs Hosting Volunteers."  # R18: source sentences verbatim
LIBRARY_TEASER = "The Library will be closed beginning MONDAY, OCTOBER 26TH through SUNDAY, NOVEMBER 1ST. Pick up books by Sunday the 25th."  # R18: source sentences verbatim
STOP_TEASER = "Please observe the posted speed limits and come to a complete stop at all stop signs throughout our community."  # R18: source sentence, lead-in trimmed
SOUTHREC_TEASER = "The South Recreation Club has positions available for the 2027 election. DEADLINE: December 2, 2026."  # R18: flyer wording
HOLIDAY_TITLE = "A convenient way to send holiday cards for Palm Hill residents"  # Steven correction Oct 24 11:39 AM: exact main-page title (R60b guard)
HOLIDAY_TEASER = "A simple way for Palm Hill residents to send holiday greetings to friends and neighbors within the community."  # flyer's own words, verbatim
NOTICES = [
    (JAN3_CORNHOLE, JAN3_CORNHOLE_TEASER, "Webmaster", BASE + JAN3_CORNHOLE_PAGE),

    (JAN3_JIGSAW_PUZZLES, JAN3_JIGSAW_PUZZLES_TEASER, "Webmaster", BASE + JAN3_JIGSAW_PUZZLES_PAGE),
    (JAN3_GOLF_INFORMATION, JAN3_GOLF_INFORMATION_TEASER, "Webmaster", BASE + JAN3_GOLF_INFORMATION_PAGE),
    (JAN3_UPDATES_FROM_LINDA_KEEHL, JAN3_UPDATES_FROM_LINDA_KEEHL_TEASER, "Webmaster", BASE + JAN3_UPDATES_FROM_LINDA_KEEHL_PAGE),

    # Dec 25 Friday build: four notices sent since Dec 20, newest first.
    (VANTACA_TITLE, VANTACA_TEASER, "RPM", BASE + WM_COPY_VANTACA),
    (EXHOL_TITLE, EXHOL_P, "Webmaster", BASE + WM_COPY_EXHOL),
    (LAUNDRY_TITLE, LAUNDRY_TEASER, "RPM", BASE + WM_COPY_LAUNDRY),
    # Cornhole Tournament #2 (Jan 9) is on the club calendar, so R143 keeps it out of Community Notices. Steven, Dec 26 2026 12:04 PM ET: keep it out (no R143 exception). Copy page kept: pages/2026-12-21-cornhole-tournament-2-notice.html.
    (YOGA_TITLE, YOGA_TEASER, "Webmaster", BASE + WM_COPY_YOGA),
    # Dec 27: Tony's election series is its own series section (R204/R205), not a Community Notice.
    # Saturday late items (Steven, Dec 19 2026): newest first, above the Dec 17 coupon booklets.
    (CANDSHEETS_TITLE, CANDSHEETS_TEASER, "Website Administrator", BASE + WM_COPY_CANDSHEETS),
    (AMM_TITLE, AMM_TEASER, "Webmaster", BASE + WM_COPY_AMM),
    # Dec 20 (Steven, Dec 18 2026 7:09 PM ET): four new notices, newest first, above "2027 Election Candidates".
    (COUPON_TITLE, COUPON_TEASER, "RPM", BASE + WM_COPY_COUPON),
    (NCHCLOSED_TITLE, NCHCLOSED_TEASER, "Webmaster", BASE + WM_COPY_NCHCLOSED),
    (PARADE2_TITLE, PARADE2_TEASER, "Webmaster", BASE + WM_COPY_PARADE2),
    (LANDSCAPE_TITLE, LANDSCAPE_TEASER, "RPM", BASE + WM_COPY_LANDSCAPE),
    # Dec 13 DRAFT (pending Steven): newest first.
    (ELECT_TITLE, ELECT_TEASER, "RPM", BASE + WM_COPY_ELECT),
    (GOLFCLOSE_TITLE, GOLFCLOSE_TEASER, "Webmaster", BASE + WM_COPY_GOLFCLOSE),
    (CANDNIGHT_TITLE, CANDNIGHT_TEASER, "Webmaster", BASE + WM_COPY_CANDNIGHT),
    (CORNHOLE_EQ_TITLE, CORNHOLE_EQ_TEASER, "Webmaster", BASE + WM_COPY_CORNHOLE_EQ),
    # R186: HOPH Board candidate deadline leads. Then R188 Holiday Cruisers, R187 Mahjong, then the holiday card (R166/R170).
    (HOPH_TITLE, HOPH_BODY, HOPH_SOURCE_LABEL, BASE + WM_COPY_HOPH),
    (CRUISERS_TITLE, CRUISERS_TEASER, "Webmaster", BASE + WM_COPY_CRUISERS),
    (MAHJONG_TITLE, MAHJONG_BODY, "Webmaster", BASE + WM_COPY_MAHJONG),
    # R166/R170: Oct 19 holiday card reprint (title + More only). R171 greeting reminder is off this issue.
    (CARD_TITLE, CARD_SHORT, "Webmaster", BASE + WM_COPY_CARD),
    # R171: Christmas Greeting Reminder removed from this issue (page WM_COPY_GREET stays live).
    # R164 Friday Dec 4 2026: Recycling 11:28 AM ET, then Election Inspectors 9:24 AM ET.
    (RECYCLE_TITLE, RECYCLE_P1, "Webmaster", BASE + WM_COPY_RECYCLE),
    (INSPECT_TITLE, INSPECT_BODY, "RPM", BASE + WM_COPY_INSPECT),
    # Dec 3 2026 12:30 PM ET (Steven, "3 comm notice"): David Bates's holiday-guest towing note, newest first.
    (DAVID_TITLE, DAVID_BODY, DAVID_SOURCE_LABEL, BASE + WM_COPY_DAVID),
    # Steven Nov 28 2026: newest first — Dec 1 South Coffee / Christmas Breakfast (Linda Keehl blast).
    (COFFEE_XMAS_TITLE, COFFEE_XMAS_TEASER, "Webmaster", BASE + WM_COPY_COFFEE_XMAS),
    # Steven Nov 20 2026 6:33 PM ET: newest first, ahead of the valet notice and the keep-list.
    (HOLIDAY_SCHED_TITLE, HOLIDAY_SCHED_BODY, "RPM", BASE + WM_COPY_HOLIDAY_SCHED),
    (SPECTRUM_TITLE, SPECTRUM_TEASER, "RPM", BASE + WM_COPY_SPECTRUM),  # R144: teaser = R18-cut source clause + source "Schedule installation by December 1, 2026."; copy page stays SPECTRUM_BLOCKS
    (PIANIST_TITLE, PIANIST_BODY, "Webmaster", BASE + WM_COPY_PIANIST),
    # R141 (Steven Nov 20 2026 5:03 PM ET): full Fed Up Trash Valet details; newest first, ahead of the keep-list.
    (VALET_TITLE, VALET_BODY, "RPM", BASE + WM_COPY_VALET),
    # The November Cornhole reminder is retired from the main page; its Oct 31 page and archive row remain.
    # Steven Nov 12 2026 (voice): Carolyn Story's Board piece, moved from Community Stories into Community Notices.
    # Full verbatim page + Listen stay at CAROLYN_BOARD_PAGE (Link Nov 2026 p 36).
    (CAROLYN_BOARD_TITLE, CAROLYN_BOARD_BODY, "Carolyn Story", BASE + CAROLYN_BOARD_PAGE),
    # Sat Nov 14 2026 9:38 AM ET Webmaster correction (Steven: add then end changes). Carolyn stays first.
    (GAME_NIGHT_TITLE, GAME_NIGHT_BODY, "Webmaster", BASE + WM_COPY_GAME_NIGHT),
    # Fri Nov 13 2026 sweep (Steven approved). Then newest Webmaster emails; parade then route
    # are kept as a pair (route was sent 2 minutes later) so the event sits above its map.
    (CANTATA_TITLE, CANTATA_BODY, "Webmaster", BASE + WM_COPY_CANTATA),
    (PARADE_TITLE, PARADE_TEASER, "Webmaster", BASE + WM_COPY_PARADE),
    (ROUTE_TITLE, ROUTE_TEASER, "Webmaster", BASE + WM_COPY_ROUTE),
    (SCAM_TITLE, SCAM_BODY, "Webmaster", BASE + WM_COPY_SCAM),
    # Nov 15 sweep (Thu Nov 12 2026): newest first. Teasers are source sentences; summary_trim SHORT cuts them to 3 lines and adds More →.
    (IRRIGATION_TITLE, IRRIGATION_BODY, "RPM", BASE + WM_COPY_IRRIGATION),
    (EXERCISE_TITLE, EXERCISE_BODY, "Webmaster", BASE + WM_COPY_EXERCISE),
    (TOG_INSTR_TITLE, TOG_INSTR_BODY, "Webmaster", BASE + WM_COPY_TOG_INSTR),
    (LADIES_LUNCH_TITLE, LADIES_LUNCH_BODY, "Webmaster", BASE + WM_COPY_LADIES_LUNCH),
    # Sat Nov 7 morning sweep: newest first. Teasers are source sentences; summary_trim SHORT cuts them to 3 lines and adds More →.
    (CHAIR_YOGA_TITLE, CHAIR_YOGA_BODY, "Webmaster", BASE + WM_COPY_CHAIR_YOGA),
    (WATER_1111_TITLE, WATER_1111_BODY, "RPM", BASE + WM_COPY_WATER_1111),
    # R103 (Steven Oct 31 2026, via Susan): Webmaster December Link Deadline notice first in Community Notices
    ("December Link Deadline",
     "The next Link Deadline arrives this Thursday, November 5. Anything you need or want to appear in the December Link needs to be submitted by November 5. Submit your information to: phcclink@gmail.com",
     "Webmaster", BASE + WM_COPY_LINK_DEC),
    # Sat Oct 31 6 PM sweep (STAGED pending Steven): Sat Oct 31 Webmaster emails, newest first (11:11, 9:53, 8:02 AM ET); teasers = source wording (R18)
    # Cornhole Tournament moved up: Steven Nov 20 2026 6:33 PM ET reminder uses the Nov 16 wording and this same Oct 31 page.
    ("Senior Empowerment Lunch & Learn",
     "Lunch registration is now closed. Advance sign-up was required to receive lunch. You may still attend without signing up. Please sign in when you arrive.",
     "Webmaster", BASE + WM_COPY_SENIOR_LL),
    ("Worship Service",
     "Please join us at our Palm Hill Worship service on Sunday, November 1 at 4 o\u2019clock in the North Club House. This is a non-denominational service and all are welcome.",
     "Webmaster", BASE + WM_COPY_WORSHIP),
    # Sat Oct 31 morning sweep (STAGED pending Steven): Fri Oct 30 evening Webmaster emails, newest first (7:54, 6:44 PM ET); teasers = source sentences (R18)
    ("How to access the Palm Hill Community Channel",
     "Using Your XUMO Remote: Follow these simple steps to access Palm Hill Community News and Meetings on your television. Step 1: Turn on your television. Step 2: Select Spectrum and go to any TV channel.",
     "Webmaster", BASE + WM_COPY_CHANNEL),
    # Steven Oct 30 2026 8:29 PM: five Oct 29 emails, newest first (sent 1:54, 1:45, 12:36, 10:43, 10:13 AM ET); teasers = source sentences (R18)
    ("Missing Amazon Package",
     "We are search for an Amazon package that was delivered to the wrong address. If you happen to see it please get in touch with Teddi McCune 727-481-1855 at 31 Thatch Palm W.",
     "Webmaster", BASE + WM_COPY_AMAZON),
    ("South Potable Water Shut off",
     "Resident requested - South Potable Water Shut off Wednesday, November 4, 2026 from 10:00am for approximately 2 hours.",
     "RPM", BASE + WM_COPY_WATER_S),
    ("Social Shuffle",   # R93: subject "Social Shuffle Begins Monday. November 2nd" -> date moved to the date line
     "Join us for Social Shuffle in the North Shuffleboard Courts on Monday\u2019s at 11:00am, beginning November 2nd, 2026. This is a weekly event which runs through March of 2027. All skill levels are welcome.",
     "Webmaster", BASE + WM_COPY_SOCIAL_SHUFFLE),
    ("Palm Hill Men's Golf Association Meeting",
     "When: Monday, November 2, 2026. Time: 10:30 AM. Where: North Clubhouse. If you have any questions please let one of us know.",
     "Webmaster", BASE + WM_COPY_MENS_GOLF),
    ("Spaghetti Tickets - Still Available",
     "If anyone wants Spaghetti tickets for Sat November 14th please contact Mary Lou Shaw at 608-312 -6958. I was called back to Massachusetts on a family emergency. Sorry for any inconvenience.",
     "Webmaster", BASE + WM_COPY_SPAGHETTI),
    # Steven Oct 24 11:38 AM: Bill Bender's flyer (resident notice; Source = Bill Bender, linked to its page)
    (HOLIDAY_TITLE, HOLIDAY_TEASER, "Bill Bender email", BASE + HOLIDAY_PAGE),
    # Steven Oct 24 1:27 PM: position 3 (right after Bill Bender); Source links the Oct 14 P&E report page
    (ICE_TITLE, ICE_TEASER, "Oct P&E Committee Report", BASE + _ICE_PE),
    # Steven Oct 23 6:38 PM: three more Webmaster emails (gotwicz), newest first; RPM duplicate of the stop sign email ignored
    ("Library Closed starting the week of October 26th", LIBRARY_TEASER, "Webmaster", BASE + WM_COPY_LIBRARY),
    # Steven Oct 23 5:09 AM (A, C): two Webmaster emails (gotwicz); one email = one notice (R42); RPM duplicate of the sanitation email ignored
    ("Help with maintaining Sanitation Field", SANIT_TEASER, "Webmaster", BASE + WM_COPY_SANIT),
    ("Please observe important stop sign rules", STOP_TEASER, "Webmaster", BASE + WM_COPY_STOP),
    ("2027 South Rec Club Seeking Officers", SOUTHREC_TEASER, "Webmaster", BASE + WM_COPY_SOUTHREC),
    ("Couples Golf League", COUPLES_TEASER, "Webmaster", BASE + WM_COPY_COUPLES),
    ("Swimming Pool Food and Beverage Rules",  # Webmaster, Fri Oct 16 12:29 PM ET (gotwicz 1a1458d5b589bff6); newest notice after Tony's
     "All food and beverages must be kept at least 4 feet away from the edge of the pool (the \"wet deck\" area). No glass containers of any kind are permitted inside the fenced pool area; please use plastic or other non-breakable containers. Residents are responsible for ensuring that their guests comply with all pool rules and regulations.",
     "Webmaster", BASE + "2026-10-16-swimming-pool-food-and-beverage-rules-notice.html"),
    ("November Coffee and Pancake Volunteers",
     "An announcing chairperson is needed for November coffees at the North Clubhouse, along with 8 coffee volunteers. Pancakes on Saturday, Nov 14 need 14 volunteers, arriving at 7:30 AM. Sign-up sheets are on the North Clubhouse bulletin board.",
     "Webmaster", BASE + WM_COPY_PANCAKES),  # L27/L29: linked short Webmaster, no date/sender
    ("Shuffleboard Season Reminders",
     "Please don't walk on the courts; return discs to their holders under the benches and cue sticks to the wall hangers; close windows and turn off lights and fans when you leave. Anyone under 18 must be with an adult, no smoking, and wear closed-toe shoes. On the north courts with embedded beads, don't drop the disc onto the beaded surface — set it outside the playing area and push it forward into the kitchen.",
     "Webmaster", BASE + WM_COPY_SHUFFLE),  # L27/L29: "(Shuffleboard Club)" is a sender name -> dropped
    ("Taste of Golf",   # R93: was "Taste of Golf — November 18" (date moved to NOTICE_DATE_LINE)
     "New golfers and residents are welcome on Wednesday, Nov 18 at 10:00 AM. Meet at the Pro Shop; it's free. Golf teachers on each hole cover etiquette, warm-up, driving, chipping, putting and reading the green, with treats on each hole and a hot dog on the Pro Shop patio. Not a golfer? Walk, watch and enjoy the course. Sign-up sheets are at the Pro Shop and both clubhouses.",
     "Webmaster", BASE + WM_COPY_GOLF),  # L27/L29
    # STYLE-RULES R42 (Steven, Oct 17 10:29 PM): one source email = one notice. Linda Keehl's "Info from Linda" (Webmaster, Thu Oct 8
    # 5:25 PM ET) has three sections -- Halloween Dance, PLEASE-PLEASE-PLEASE (clubhouse courtesy), Largo Evening Market -- so it is ONE
    # notice titled with her subject, teaser in her words covering all three (scripts/source_sections.py SOURCES + guard). More → and
    # Listen open the existing copy of her email (use_existing_page: no generated notice page). The old 2026-10-18-notice-clubhouse-
    # courtesy-during-busy-season.html stays live (URL valid) but is no longer linked from the issue. Her email is not an event source of
    # truth: the Halloween Dance Party row's date/time/room come from the calendar.
    ("Info from Linda",
     LINDA_TEASER,
     "Webmaster", BASE + "2026-10-08-info-from-linda-notice.html"),
    ("Property Fraud Alert",
     f'The Palm Hill webmaster shared the sign-up link for <a href="https://www.propertyfraudalert.com/select" style="color:{G};">Property Fraud Alert</a>, a free service that notifies you when a document is recorded under your name.',
     "Webmaster", BASE + "2026-09-30-property-fraud-alert-notice.html"),
    ("October Mowing Date",
     "Reminder: BrightView's next tentative resident mowing date is Tuesday, Oct 27. The schedule may change.",
     "RPM", BASE + "2026-09-29-mowing-dates-notice.html"),
    # R177 (Steven, Dec 5 2026 ~12:43 AM ET): Elroy's Fireside Chat letter is the last Community Notice
    # (no longer in Letters; no standalone section). Page and wording unchanged.
    (FIRE_TITLE, FIRE_SHORT, "Webmaster", BASE + WM_COPY_FIRE),
]
# R93 (Steven Oct 30 2026 11:58 AM; approved 12:13 PM "yes to all"): every notice shows a brief date line directly under its title,
# "<What>: <date>" in source wording only (two dates split with " · "), or an approved "No date". Titles carry no dates.
NOTICE_DATES = True
# R166: Steven required this exact title, which includes Friday, December 18th (R93 exemption for this notice only).
NOTICE_TITLE_DATE_APPROVED = {
    PARADE2_TITLE: 'Steven, Dec 18 2026 7:09 PM ET, chat: "add them as you suggest" (2nd Christmas Golf Cart Parade notice; "2nd" is the parade number, not a date)',
    CARD_TITLE: 'Steven, Dec 4 2026, voice: title must be exactly "Must drop off your holiday cards by Friday, December 18th"',
}
NOTICE_TITLE_ONLY = {CARD_TITLE}  # R170: title + More → only; no date line, no teaser
NOTICE_DATE_LINE = {
    JAN3_JIGSAW_PUZZLES: 'Sent: Tuesday, Dec 29, 2026',
    JAN3_GOLF_INFORMATION: 'Golf Lessons: Sunday, January 3rd at 2:30pm',
    JAN3_UPDATES_FROM_LINDA_KEEHL: 'Sent: Monday, Dec 28, 2026',

    VANTACA_TITLE: VANTACA_DATE,  # Dec 23 RPM: sent date (no event date in the source)
    EXHOL_TITLE: EXHOL_DATE,  # Dec 22 Webmaster: source wording
    LAUNDRY_TITLE: LAUNDRY_DATE,  # Dec 22 RPM: sent date (open "effective this morning")
    CORNHOLE2_TITLE: CORNHOLE2_DATE,  # Dec 21 Webmaster: source date
    YOGA_TITLE: YOGA_DATE,  # Dec 21 Webmaster: source wording
    ELECTION_TITLE: "Sent: Thursday, Dec 24, 2026, 6:26 AM ET",  # R93: source Sent line (Tony, Dec 24); no event date for the series itself
    AMM_TITLE: AMM_DATE,  # Dec 18 Webmaster second notice: source date, time and place
    COUPON_TITLE: COUPON_DATE,  # Dec 17 RPM: source date only
    NCHCLOSED_TITLE: NCHCLOSED_DATE,  # Dec 17 Tony: closure days in source wording
    PARADE2_TITLE: PARADE2_DATE,  # Dec 16 Webmaster: source date only
    LANDSCAPE_TITLE: LANDSCAPE_DATE,  # Dec 14 RPM: source date only
    ELECT_TITLE: ELECT_DATE,  # Dec 11 RPM: source date only
    GOLFCLOSE_TITLE: GOLFCLOSE_DATE,  # Dec 11 Webmaster: closure window in source wording
    HOPH_TITLE: HOPH_DATE,  # R186/R93: Tony's deadline line, tokens as written on the source page
    CRUISERS_TITLE: CRUISERS_DATE,  # R188/R93: Tony's Monday morning hours and December 16th (no "Dec 7" in source wording)
    MAHJONG_TITLE: MAHJONG_DATE,  # R187/R93: return wording from Pat Bufford's notice
    FIRE_TITLE: "Sent: Friday, Dec 4, 2026, 11:54 AM ET",  # R177/R93: labeled date line, words from the source Sent line
    GREET_TITLE: GREET_DATE,  # kept for the live page; the reminder is off this issue (R171)
    INSPECT_TITLE: INSPECT_DATE,  # R164: source dates only; the 10 am–3 pm range stays off this line (R148)
    COFFEE_XMAS_TITLE: COFFEE_XMAS_DATE,  # R148: start time only (Steven Nov 28 10:55 AM ET)
    HOLIDAY_SCHED_TITLE: HOLIDAY_SCHED_DATE,
    SPECTRUM_TITLE: SPECTRUM_DATE,
    PIANIST_TITLE: PIANIST_DATE,
    VALET_TITLE: VALET_DATE,
    CAROLYN_BOARD_TITLE: CAROLYN_BOARD_DATE,
    GAME_NIGHT_TITLE: GAME_NIGHT_DATE,
    CANTATA_TITLE: CANTATA_DATE,
    PARADE_TITLE: PARADE_DATE,
    EXERCISE_TITLE: EXERCISE_DATE,
    TOG_INSTR_TITLE: TOG_INSTR_DATE,
    LADIES_LUNCH_TITLE: LADIES_LUNCH_DATE,
    CHAIR_YOGA_TITLE: CHAIR_YOGA_DATE,
    WATER_1111_TITLE: WATER_1111_DATE,
    JAN3_CORNHOLE: "Tournament: Saturday, January 9, 2027",
    "Senior Empowerment Lunch & Learn": "When: Wednesday, November 4, 10 a.m.\u20131 p.m. · South Clubhouse",       # Webmaster Oct 31 (staged)
    "Worship Service": "Service: Sunday, November 1, 4:00 p.m. (Doors open at 3:30) · North Club House",                    # Webmaster Oct 31 (staged)
    "December Link Deadline": "Deadline: Thursday, November 5",                                                     # Webmaster Oct 30 (staged)
    "South Potable Water Shut off": "Shut off: Wednesday, November 4, 2026 from 10:00am for approximately 2 hours",   # RPM Oct 29
    "Social Shuffle": "Begins: November 2nd, 2026 at 11:00am · Runs: weekly through March of 2027",                # Webmaster Oct 29
    "Palm Hill Men's Golf Association Meeting": "Meeting: Monday, November 2, 2026, 10:30 AM · North Clubhouse",     # Webmaster Oct 29 (calendar: 10:00-11:30 AM North Main Hall -- flagged)
    "Spaghetti Tickets - Still Available": "Dinner: Sat November 14th",                                             # Webmaster Oct 29
    "A convenient way to send holiday cards for Palm Hill residents":
        "Distribution: approximately 1 week before Hanukkah or Christmas · If you are leaving: please drop off before you depart",  # Bill Bender flyer
    "2027 South Rec Club Seeking Officers": "Deadline: December 2, 2026 at the close of the business meeting",   # Webmaster Oct 21
    "Couples Golf League": "Starts: November 5th",                                                               # Webmaster Oct 20
    "November Coffee and Pancake Volunteers":
        "Coffees: month of November (North Clubhouse) · Pancakes: November 14th, arrival time 7:30 AM",         # Webmaster Oct 15
    "Taste of Golf": "Event: November 18, 2026; 10 AM · Meet at Pro Shop",                                       # Webmaster Oct 14
}
# R148 (Steven Nov 28 2026 10:55 AM ET): Community Notice event/date lines show a start
# time only, unless Steven explicitly approved an end time for that notice. Titles listed
# here may show a start–end range or an end time; everyone else fails the R148 guard.
# Empty for Nov 29: no currently shown notice has an approved end time.
NOTICE_EVENT_END_TIMES_APPROVED = set()

# R150 (Steven Nov 28 2026 11:13 AM ET): displayed locations that differ from the
# club calendar (after CALENDAR_VENUE_DISPLAY) need an explicit OK. Empty: Fireside
# Chat keeps "North Clubhouse" (calendar display of the feed's "North Main Hall").
LOCATION_CALENDAR_OVERRIDE_APPROVED = {}

NOTICE_NO_DATE = {  # source gives no date; Steven Oct 30 2026 12:13 PM "yes to all": leave undated
    CANDSHEETS_TITLE: "Dec 19 Website Administrator email gives no event date",  # Saturday late item
    CANDNIGHT_TITLE: CANDNIGHT_NO_DATE_NOTE,
    CORNHOLE_EQ_TITLE: CORNHOLE_EQ_NO_DATE_NOTE,
    CARD_TITLE: "R170: title already states Friday, December 18th; no date line or teaser on the card",
    RECYCLE_TITLE: RECYCLE_NO_DATE_NOTE,  # R164
    DAVID_TITLE: DAVID_NO_DATE_NOTE,
    SCAM_TITLE: "Nov 15 draft: the Webmaster email (Thu Nov 12) warns about a scam received that day; no event date (flagged for Steven)",
    ROUTE_TITLE: "Nov 15 draft: the route email is an image-only map with START and END labels and no printed date (flagged for Steven)",
    IRRIGATION_TITLE: "Nov 15 draft: the RPM email (Thu Nov 12) gives no date or end date (flagged for Steven)",
    "How to access the Palm Hill Community Channel": "Sat Oct 31 morning sweep (staged); its email gives no date (flagged for Steven)",
    "Missing Amazon Package": "Steven Oct 30 2026 8:29 PM added it; its email gives no date (flagged for Steven)",
    "Join the Palm Hill Residents Group on Facebook": "Steven Oct 30 2026 12:13 PM",
    "Swimming Pool Food and Beverage Rules": "Steven Oct 30 2026 12:13 PM",
    "Shuffleboard Season Reminders": "Steven Oct 30 2026 12:13 PM",
}
# Steven Oct 20 3:03 PM: drop stale carried-over notices (Linda's Oct 24 market email, Oct 27 mowing date, Taste of Golf notice --
# Taste of Golf stays as an event row). Guard: none of these titles may appear in Community Notices.
NOTICES_DROPPED_OCT25 = {"October Mowing Date", "Property Fraud Alert"}  # Steven Oct 21 8:43 PM: Property Fraud Alert dropped (its Vercel page stays live)  # Steven Oct 21 11:20 AM: Info from Linda + Taste of Golf notice restored (R56 event cards link them)

# ---------- Community Notices (5): Listen overrides ----------
NOTICE_LISTEN_OVERRIDE = {
    ICE_TITLE: BASE + ICE_PAGE,  # R60c: Listen reads the notice's own page (Source is the P&E report)
    CAROLYN_BOARD_TITLE: BASE + "2026-11-listen-carolyn-story-serving-on-the-board.html",  # dedicated Listen page (same as when this was the Community Story)
}

# ---------- Committee Chair Reports: cards, full report pages, archive-only reports, archive rows ----------
# ---------- Chair reports: stacked cards (to-do #12) ----------
CHAIR = [  # newest first; no Source line; no word "Report" in titles; 17px summary; action row at bottom
    ("Communications Committee", "2026-09-21", "Tony Ciaramitaro chaired his first meeting: booking system, Facebook trial, Zoom training.",
     BASE + "2026-09-21-communications-committee-report.html", BASE + "2026-10-04-listen-communications-committee-report.html"),
    ("Planning and Environmental Committee", "2026-09-09", "The committee found buying the land HOPH rents feasible; its report is with the Board.",
     BASE + "2026-09-16-planning-and-environmental-committee-report.html", BASE + "2026-10-04-listen-planning-environmental-committee-report.html"),
    ("Golf Advisory Committee", "2026-09-08", "Sprinkler work continues and hole #1 has a new sand trap. Golf clinic proposed for Nov 18.",
     BASE + "2026-09-08-golf-advisory-committee-report.html", BASE + "2026-10-04-listen-golf-advisory-committee-report.html"),
]
# Steven, Oct 17 1:40 PM (post-proof addition): Golf Advisory Committee summary from Carolyn Story (nystory11@gmail.com),
# palmhillblast "Golf Advisory Committee", Sat Oct 17 1:20 PM ET. Meeting date: not stated in the email; Tuesday Oct 13, 2026
# per the calendar-confirmed Golf Committee meeting (agenda: Board liaison Carolyn Story, Communications request, next meeting
# Nov 10) and "Finances (as of 10/13)". Full text = Carolyn's wording, block by block (scripts/chair_report_page.py).
GOLF_1013_PAGE = "2026-10-13-golf-advisory-committee-report.html"
GOLF_1013_LISTEN = "2026-10-18-listen-golf-advisory-committee-report.html"
GOLF_1013 = [
    ("p", "Please find the summary of our recent meeting notes below:"),
    ("h2", "Finances (as of 10/13) – Megan Leftwich"),
    ("ul", ["Budget: $2,534.31 over budget for the month; $5,519.89 over YTD.",
            "Activity: 76 paid memberships, 46 paid cart fees, and 8 ten-packs sold."]),
    ("h2", "Golf Course Update – Joe Clay, Superintendent"),
    ("ul", ["Course Conditions: Weather is currently affecting growth, but normal conditions are expected in about a week.",
            "Projects: Pro Shop plantings are complete, sod green work is ongoing, and new sand traps were added."]),
    ("h2", "Board Liaison Update – Carolyn Story"),
    ("ul", ["The amended Code of Conduct was unanimously approved by the Board of Directors on September 26, 2026.",
            "Commended the team on the upcoming Golf Clinic."]),
    ("h2", "Code of Conduct & Accountability – Caroline Zimmerman, Chair"),
    ("ul", ["Posting: The approved Code of Conduct will be posted in the Link, Pro Shop, and sign-up area, and included in membership packets.",
            "Accountability: Members must pay before play each season. The membership list is available to the Pro Shop."]),
    ("h2", "Fiscal Year"),
    ("ul", ["The Golf Committee is currently processing a request to move the fiscal year start from July to April."]),
    ("h2", "Associations & Leagues"),
    ("ul", ["Women's League (Sue Waldecker): Friday morning slot is reserved; league starts Nov 6, with the first meeting on Nov 13. Volunteer/chair sign-ups are in the Pro Shop. First year using an online handicap system managed by K. Kummer and D. Southward.",
            "Couples League (Mike McCarthy): Hosting sign-up is available at the Pro Shop. Thanksgiving, Christmas Eve, and New Year's Eve will be open play.",
            "Bandits (Chuck Silcox): Members are slowly returning."]),
    ("h2", "Pro Shop & Events"),
    ("ul", ["Deep cleaning is complete, and two large artificial ferns are on order for the patio.",
            "Golf Clinic: 15 people signed up so far. Sign-up sheets are in the Pro Shop and North/South Clubhouses."]),
    ("h2", "Communication Committee"),
    ("ul", ["Approved minutes will be sent after each meeting for posting on the PHCC website."]),
    ("h2", "Next Meeting"),
    ("ul", ["Date & Time: November 10, 2026, at 2:00 PM EST", "Location: SCH"]),
]
# Oct 23 Friday build: Planning and Environmental Committee report from Elaine Cole (elainezcole@gmail.com), palmhillblast
# "Blast report of P&E 10/14", Fri Oct 23 2:43 PM ET (Google Docs attachment "On-line report of P&E 10/14"). Meeting date
# confirmed (R30) by the Webmaster agenda "Notice is given of a Planning and Environmental Meeting" (gotwicz, Oct 9) and the
# "Reminder: Planning and Environmental Committee Meeting Today" notice (Oct 14): Wed Oct 14, 2026, 1:00 PM, South Board Room.
# Full text = Elaine's wording, block by block. Her "12:30 a.m." for Nov 10 is kept as written (flagged for Steven).
PE_1014_PAGE = "2026-10-14-planning-and-environmental-committee-report.html"
PE_1014_LISTEN = "2026-10-25-listen-planning-environmental-committee-report.html"
PE_1014 = [
    ("p", "There were 3 items on the P&E agenda: update on progress in the north clubhouse for wellness classes, decision on laundry service lease, and master plan update."),
    ("p", "The committee approved a motion to the Board to pay $857.33 to WindowFilm LLC, to provide privacy coverings for wellness classes. The ice machine has been relocated so it no longer is a nuisance to the classes. A hydration station has been installed. This station will accommodate filling water bottles."),
    ("p", "The committee also approved a motion to the Board that it contract with Laundry Leasing LLC to provide and maintain 2 washers and 2 dryers. Committee members who researched the issue of Largo's Business Receipt Tax determined that this operation will not subject Palm Hill to the tax."),
    ("p", "The Master Plan sub-committee will meet in late-October. It is working on evaluating HOPH's assets."),
    ("p", "The next meeting will be on Tuesday, Nov. 10, at 12:30 a.m."),
]
# R79 (Steven, Oct 26 2026 11:25 AM): "a link named See the All Events List and a note on the all events page that says These are
# all events that are not on the Recurring Events Page" -- his wording, verbatim (no arrow, no trailing period).
ALL_EVENTS_PAGE = True
# R152 (Steven Nov 30 2026 ~6:55 AM ET, voice: ear cleanings are still okay to put in as an event).
# Tony calendar: Ear Cleaning, Wed Dec 16, 8:30 AM–12:00, Board Room South, category Meetings.
# Standing MasterPlan allowlist is unchanged. Do not confuse with AS_RECURRING "Ear Wax Removal".
EVENTS_FROM_MEETINGS_CATEGORY = ['Ear Cleaning', 'Candidates Night']
# R81 (Steven approved Oct 24; "go" Oct 26 2026 11:49 AM): Helpful Webpages 9 -> 7 links (docs/NOV1-START.md carry-over a)
LINKS_SEVEN = True
# R82 (Steven Oct 26 2026 11:49 AM): More → pages built from the calendar listing only; run_checks checks this calendar wording is on the page
R82_CAL_PAGES = {"Thanksgiving Dinner": "Mickey Bontrager, Elroy Bontrager, Kate and Jeff Wesolowski"}
ALL_EVENTS_LINK_TEXT = "See the All Events List"
ALL_EVENTS_NOTE = "These are all events that are not on the Recurring Events Page"
# R78 (Steven, Oct 26 2026 11:15 AM, option (a) of his reply to Tony): no date range in the Committee & Board Meeting Schedules
# header; one row per committee/board (R54) and agenda-wins (R62/R62b/R62c) unchanged.
MEETINGS_SHOW_RANGE = False
# R77 (Nov 1): Communications Committee Report, meeting of Monday Oct 12, 2026 -- Tony Ciaramitaro (tonysee99@outlook.com) to
# Chuck Silcox, cc palmhillblast, "Communications Committee Report - October 12, 2026 Meeting", Mon Oct 26 2026 10:01 AM ET
# (thread 1a17884503342ec9). Tony's wording verbatim, bullet by bullet; his email has a stray line break after the bullet
# marker before "Committee-run Zoom" -- joined into one bullet (no words changed). Title drops "- Meeting of October 12, 2026"
# (date goes on the date line, R77). Replaces the Sep 21 Communications card (latest per committee, 30-day retention).
COMMS_1012_PAGE = "2026-10-12-communications-committee-report.html"
COMMS_1012_LISTEN = "2026-11-01-listen-communications-committee-report.html"
COMMS_1012 = [
    ("ul", ["Six of nine members attended, and the September 21 minutes were approved.",
            "Webmaster: 66 email blasts have gone out to 1,362 addresses since the last meeting.",
            "Website: more than 78,000 page views and about 4,500 visitors in the last 90 days, almost half of the views on Homes for Sale and Rent. The site is getting a facelift ahead of its February renewal.",
            "Calendar: the new calendar and booking system went live September 30. RPM has its own Board Room page, and a public Events Calendar is under About.",
            "e-Newsletter: a weekly \"Did You Know\" rule is coming, at David Bates' suggestion.",
            "Facebook: Henry Klain approved the two-month trial on October 9. The committee agreed, with no objection, to include the private Palm Hill Country Club - Residents Only Group. Both are one-way with comments off, only Jean Stjernstrom and Tony Ciaramitaro post, and group members are checked against the member directory.",
            "Committee-run Zoom: the chair proposed automating meeting setup and recordings, and Megan offered RPM's help at meetings. Chuck, Gail and Megan will review and if necessary, will revise the process to reduce volunteer steps to setup and manage meetings.",
            "Candidates Night: Wednesday, January 6, at 6:30 p.m. 14 of 34 past candidates have answered the survey.",
            "Next meeting: Monday, November 9, 2026 at 10:00 a.m., South Clubhouse Boardroom and Zoom."]),
    ("p", "Thank you!"),
    ("p", "Tony Ciaramitaro"),
    ("p", "Communications Committee Chair"),
]
COMMS_1012_TEASER = "Facebook: Henry Klain approved the two-month trial on October 9."  # Tony's wording (R18, fits 3 lines)
# R77 (Nov 22): Communications Committee Report, meeting of Monday Nov 9, 2026 -- Tony Ciaramitaro (tonysee99@outlook.com) to
# Chuck Silcox, cc Terri MacGilvray and palmhillblast, "Communications Committee Report - November 9, 2026 Meeting",
# Mon Nov 16 2026 12:54 PM ET (thread 1a1e57f65bfd72ee). Tony's wording verbatim, bullet by bullet; Outlook put a stray
# line break after the bullet marker on several items -- joined into one bullet each (no words changed). Title drops
# "- Meeting of November 9, 2026" (date goes on the date line, R77). Replaces the Oct 12 Communications card (latest
# per committee, 30-day retention) and the R104b "No reports this week." placeholder. No attachments, agenda, or Zoom
# link in the email. Next meeting in the report ("Friday, December 4, 2026 at 9:00 a.m.") matches Tony's calendar
# (Fri Dec 4, 9:00–11:00 a.m., Board Room South, CONFIRMED); location is not in Tony's wording, so it stays off the page.
COMMS_1109_PAGE = "2026-11-09-communications-committee-report.html"
COMMS_1109_LISTEN = "2026-11-22-listen-communications-committee-report.html"
COMMS_1109 = [
    ("ul", ["All nine members attended, and the October 12 minutes were approved.",
            "RPM: the chair met with Megan Leftwich on November 3. RPM now sends regular resident and sales updates, and the committee returns reconciliation reports.",
            "Website: the new home page went live November 2, with a Coming Up box and near real-time notices. How Palm Hill Works pages are with committee chairs for review. We need more current event photos. The committee is continuing its incremental work on website design and content updating and anticipate core completion by year end.",
            "Domain email and files: Tony is researching a Palm Hill-owned email and file system so club files stop living in personal accounts. A recommendation may come to the Board around January.",
            "Webmaster: 77 email blasts to 1,367 residents since October 12.",
            "Community Channel: slides are now drafted automatically from the calendar, and RPM agreed to upload new slides daily as we increase frequency.",
            "Calendar: a residents-only disclaimer will be added to the public calendar.",
            "Facebook trial: the residents' group has 262 members, with zero comments by design. Final report for current Facebook trial to be submitted to the board next month.",
            "e-Newsletter: about 60 to 70 percent of the weekly newsletter now comes from the calendar.",
            "Candidates Night: Wednesday, January 6, at 6:30 p.m. Candidates will get possible questions ahead of time.",
            "Next meeting: Friday, December 4, 2026 at 9:00 a.m."]),
    ("p", "Thank you!"),
    ("p", "Tony Ciaramitaro"),
    ("p", "Communications Committee Chair"),
]
COMMS_1109_TEASER = "Website: the new home page went live November 2, with a Coming Up box and near real-time notices."  # Tony's wording (R18, first sentence of the Website bullet)
# R77 (Nov 29): Golf Advisory Committee Report, meeting of Tuesday Nov 10, 2026 -- Carolyn Story (nystory11@gmail.com)
# to palmhillblast, "GOLF ADVISORY COMMITTEE", Tue Nov 24 2026 9:11 PM ET (message 1a21079093c565a3). Minutes wording
# verbatim, bullet by bullet; Gmail wrapped a few lines -- joined into one bullet or paragraph each (no words changed).
# Title is "Golf Advisory Committee Report" (date goes on the date line, R77). Meeting of Nov 10 is inside the 30-day
# window (cutoff Oct 30). Replaces the Oct 13 Golf card (latest per committee, 30-day retention). No attachments.
# Next meeting in the report ("December 8, 2:00 p.m., South Boardroom") matches Tony's calendar (Dec 8 2:00 PM, Board Room South).
GOLF_1110_PAGE = "2026-11-10-golf-advisory-committee-report.html"
GOLF_1110_LISTEN = "2026-11-29-listen-golf-advisory-committee-report.html"
GOLF_1110 = [
    ("p", "Date: November 10, 2:00 p.m. Report by: Randy Mitchell, for Joe Clay Next meeting: December 8, 2:00 p.m., South Boardroom"),
    ("h2", "Course Conditions and Maintenance"),
    ("ul", ["Seeding of the fairways with winter ryegrass is scheduled for 11/21.",
            "Blue and white markers on some tee boxes will stay in the same location to allow the grass to grow.",
            "During winter play, use the cart path to allow grass to grow. The 90-degree rule is enforced.",
            "Play has increased. It is important to repair divots on the greens and tee boxes.",
            "Tree trimming on the fifth hole is out for bids and will be reviewed through the Buildings and Grounds Committee."]),
    ("h2", "Membership Report (Megan)"),
    ("ul", ["126 paid memberships",
            "67 paid golf cart fees",
            "14 10-packs sold"]),
    ("h2", "Fiscal Year Transition (Megan)"),
    ("p", "Megan presented and explained the process and transition timeline for changing the golf committee fiscal year. A partial prorated season would align future billing with the new fiscal calendar."),
    ("p", "Decision: The committee voted to table this for now, to allow more understanding and information on the impact on membership."),
    ("h2", "Board Meeting Summary"),
    ("p", "Carolyn Story presented to the board the summary of the last golf meeting, including plans for the upcoming Taste of Golf, a valuable opportunity for all shareholders to experience our beautiful golf course."),
    ("h2", "Association and League Reports"),
    ("p", "Women's Association (Sue Waldecker)"),
    ("ul", ["There are now 24 players and one new member.",
            "The Ladies Golf Association meeting is on 11/13.",
            "A new app, Golf League Tracker, is being used to calculate handicaps, prepare pairings and print scorecards."]),
    ("p", "Men's Association (Lawrence Lotz)"),
    ("ul", ["The annual dues payment process was streamlined this year: members complete information on an envelope, insert annual dues and turn it in at the pro shop.",
            "Members are reminded to sign in before each round of golf.",
            "Pro shop staff will be on site 8:30 a.m. to 2:30 p.m. Lawrence suggested a possible volunteer sheet for members to staff the pro shop after the staff leave."]),
    ("p", "Couples League (Mike McCarthy)"),
    ("ul", ["Everything is going along fine. There were 56 golfers last Thursday.",
            "They are looking for people to host future couples golf days."]),
    ("p", "Bandits (Lawrence Lotz)"),
    ("ul", ["The season has begun and more Bandits are arriving each week."]),
    ("h2", "Individual Reports"),
    ("ul", ["Landscaping (Mike McCarthy): The Men's Association meeting was looking for suggestions for course improvements and/or needs. Contact Joe Clay, Jeff Wesso or Randy Mitchell.",
            "Future Planning (Mike Leahy): The goal this year is to work with Joe Clay to identify the square footage needed for equipment, and its location and placement.",
            "Pro Shop (Sue Waldecker): The inside and outside were cleaned, and the new plantings look very attractive.",
            "Accountability (Caroline Zimmerman): Lawrence Lotz will be working on the volunteer list to assist pro shop staff after hours."]),
    ("h2", "Taste of Golf (Carolyn Zimmerman)"),
    ("ul", ["Date: November 18.",
            "82 golfers signed up to date.",
            "Groupings are complete for the 13 stations, with 40 volunteers.",
            "The golf course will be closed that day from 9 a.m. to 3 p.m."]),
    ("h2", "Next Meeting"),
    ("p", "December 8, 2:00 p.m., South Boardroom."),
    ("p", "Submitted by"),
    ("p", "Carolyn M. Story, Board Liaison"),
]
GOLF_1110_TEASER = "During winter play, use the cart path to allow grass to grow. The 90-degree rule is enforced."  # minutes wording (R18)
# R77 (Dec 27 review batch, Steven Dec 26 2026 "All 5 pls"): Communications Committee Report, meeting of Friday Dec 4, 2026 --
# Tony Ciaramitaro (tonysee99@outlook.com) to Chuck Silcox, "Communications Committee Report - December 4, 2026 Meeting",
# Mon Dec 21 2026 1:37 PM ET (message 1a299e492dc3bf09), Word attachment "2026-12-04 Communications Committee Report to the Board (DRAFT).docx".
# The .docx report text matches the email body word for word (heading + 11 bullets). The .docx also carries the signature
# "Thank you!" / "Tony Ciaramitaro" / "Communications Committee Chair", the same closing used on the Nov 9 Communications page.
# The email greeting and "Thanks Chuck!" are not part of the report. Title drops "- Meeting of December 4, 2026" (date goes on the date line, R77).
COMMS_1204_PAGE = "2026-12-04-communications-committee-report.html"
COMMS_1204_LISTEN = "2026-12-27-listen-communications-committee-report.html"
COMMS_1204 = [
    ("ul", ["Eight of nine members attended, and the November 9 minutes were approved.",
            "Facebook: the committee approved, 7 to 1, a motion recommending that the Board adopt the Palm Hill Facebook Page and the Residents Only Group as official Palm Hill communications channels, alongside the weekly e-newsletter and the Community Channel. The motion is already on the Board's agenda. Comments are off and only admins post.",
            "Board election: a three-part series in our channels and a four-page January LINK article will explain the election from end to end. The Board Election 2027 page is on the website.",
            "Website: a Volunteers section and a Palm Hill Says Thank You box are coming in January. The platform renews February 8 at $577.50; the committee has no objection to renewing.",
            "Calendar: Teri Bach is our calendar and booking administrator, at calendar@palmhillcountryclub.net. The residents-only note is now on the public calendar.",
            "Domain email and filing system: a full presentation comes at our January meeting.",
            "Webmaster: 73 email blasts to 1,374 residents since November 9.",
            "Community Channel: slides now go up about twice a week, with RPM's help.",
            "Cross training: members will begin writing how-to's for their roles, with a plan set in January.",
            "Candidates Night: Wednesday, January 6, at 6:30 p.m., on track.",
            "Next meeting: Monday, January 11, 2027 at 10:00 a.m."]),
    ("p", "Thank you!"),
    ("p", "Tony Ciaramitaro"),
    ("p", "Communications Committee Chair"),
]
COMMS_1204_TEASER = "Facebook: the committee approved, 7 to 1, a motion recommending that the Board adopt the Palm Hill Facebook Page and the Residents Only Group as official Palm Hill communications channels, alongside the weekly e-newsletter and the Community Channel."  # Tony's wording (R18)
# Chair reports with a generated full page (scripts/chair_report_page.py); the core writes the page (never overwriting a published
# one), seeds its listen-* page and puts the card at the top of CHAIR, in this order (so the last one listed ends up first).
# R77 (Dec 20 draft): Planning and Environmental Committee report, meeting of Wednesday Dec 9, 2026 -- Elaine Cole
# (elainezcole@gmail.com), chair, to palmhillblast "P&E summary", Wed Dec 16 2026 10:10 PM ET (message 1a281fadbd1c57f4).
# Her wording verbatim, line by line; Gmail wrapped long lines -- joined into one paragraph each (no words changed). No
# attachments, Agenda or Zoom link in the email. Replaces the Oct 14 P&E card (latest per committee); Oct 14 stays in the
# Committee Report Archives. Next meeting in the report ("1/13 at 1:00 pm") is checked against Tony's calendar by the build.
PE_1209_PAGE = "2026-12-09-planning-and-environmental-committee-report.html"
PE_1209_LISTEN = "2026-12-20-listen-planning-environmental-committee-report.html"
PE_1209 = [
    ("p", "On December 9, the Planning Committee reviewed the status of a few projects."),
    ("p", "The laundry is just about ready for the machines to go in."),
    ("p", "Privacy film has been installed on doors and windows for the benefit of wellness practitioners.  The film has been cut off at the bottom to make sure nobody opens the doors into anybody behind them."),
    ("p", "The Master Plan committee can use volunteers; please contact Marianne Rodgers."),
    ("p", "The Committee recommended that the Park engage an engineer to give us some preliminary advice on how extensive the renovations would be if we insulate the north clubhouse main room from the noise that comes from activities in the library room.  The engineer would also be asked for advice on creating more room in the south billiard room, and on opening up the existing board room in the south."),
    ("p", "The Committee commended Elroy Bontrager for his effort to educate all shareholders on the money we make from recycling."),
    ("p", "The final meeting of its term is 1/13 at 1:00 pm."),
]
PE_1209_TEASER = "The laundry is just about ready for the machines to go in."   # Elaine's wording (R18)

# Steven, Jan 1, 2027 10:41 PM ET: include Carolyn Story's Golf Committee report (Carolyn Story <nystory11@gmail.com> to
# palmhillblast, "Fwd:", Fri Jan 1 2027 6:09 PM ET, message 1a2d3844379c0a70; forwarded copy of her Dec 22, 2026 summary).
# Her wording as sent, line by line; Gmail wrapped long lines -- joined into one bullet or paragraph each (no words changed).
# Kept as sent although it lists "Next meeting: January 12, 2027", which the club calendar shows as cancelled (R216 log).
# Steven's approval puts it in Committee Chair Reports, so Golf Advisory is not archive-only this issue (R179 narrowed Dec 19).
GOLF_1208_PAGE = "2026-12-08-golf-advisory-committee-report.html"
GOLF_1208_LISTEN = "2027-01-03-listen-golf-advisory-committee-report.html"
GOLF_1208 = [
    ("p", "I brought this summary to the Dec 30th board of directors meeting."),
    ("p", "Golf Committee Summary, December 8, 2026"),
    ("ul", ["Course: Fairways have been seeded. A closure for Dollar Weed treatment was set for December 16, with reopening December 17.",
            "Finances: November income was $31,129.09 against a $33,640.00 budget. There are 161 golf memberships, and the proposed fiscal year change was dropped.",
            "Golf fees: A subcommittee will begin work in January on new membership rates, with a member survey suggested.",
            "Volunteers and upkeep: A daily sign-up schedule is being created to remind golfers to sign in and pay. The 5th hole tree trimming is out for bid.",
            "Upcoming events: Sadie Hawkins is January 23, 2027, and Golf Fore the Cause is February 27, 2027.",
            "Next meeting: January 12, 2027, at 1:00 PM."]),
    ("p", "\"It Is What It Is\""),
    ("p", "Carolyn Story"),
]
GOLF_1208_TEASER = "Fairways have been seeded."  # Carolyn's wording (R18)
CHAIR_REPORTS = [
    dict(page=GOLF_1013_PAGE, listen=GOLF_1013_LISTEN, title="Golf Advisory Committee Report", blocks=GOLF_1013,
         source="Source: Golf Advisory Committee Report (Carolyn Story)",
         card=("Golf Advisory Committee", "2026-10-13",
        "The amended Code of Conduct was unanimously approved by the Board of Directors on September 26, 2026.",  # Carolyn's wording
        BASE + GOLF_1013_PAGE, BASE + GOLF_1013_LISTEN)),
    dict(page=PE_1014_PAGE, listen=PE_1014_LISTEN, title="Planning and Environmental Committee Report", blocks=PE_1014,
         source="Source: Planning and Environmental Committee Report (Elaine Cole)",
         card=("Planning and Environmental Committee", "2026-10-14",
        "Motion to the Board: pay $857.33 to WindowFilm LLC, to provide privacy coverings for wellness classes.",  # Elaine's wording, trimmed to 3 lines (R18)
        BASE + PE_1014_PAGE, BASE + PE_1014_LISTEN)),
    dict(page=COMMS_1012_PAGE, listen=COMMS_1012_LISTEN, title="Communications Committee Report", blocks=COMMS_1012,
         source="Source: Communications Committee Report (Tony Ciaramitaro)",
         card=("Communications Committee", "2026-10-12", COMMS_1012_TEASER,
        BASE + COMMS_1012_PAGE, BASE + COMMS_1012_LISTEN)),
    dict(page=COMMS_1109_PAGE, listen=COMMS_1109_LISTEN, title="Communications Committee Report", blocks=COMMS_1109,
         source="Source: Communications Committee Report (Tony Ciaramitaro)",
         card=("Communications Committee", "2026-11-09", COMMS_1109_TEASER,
        BASE + COMMS_1109_PAGE, BASE + COMMS_1109_LISTEN)),
    dict(page=GOLF_1110_PAGE, listen=GOLF_1110_LISTEN, title="Golf Advisory Committee Report", blocks=GOLF_1110,
         source="Source: Golf Advisory Committee Report (Carolyn Story)",
         card=("Golf Advisory Committee", "2026-11-10", GOLF_1110_TEASER,
        BASE + GOLF_1110_PAGE, BASE + GOLF_1110_LISTEN)),
    dict(page=COMMS_1204_PAGE, listen=COMMS_1204_LISTEN, title="Communications Committee Report", blocks=COMMS_1204,
         source="Source: Communications Committee Report (Tony Ciaramitaro)",
         card=("Communications Committee", "2026-12-04", COMMS_1204_TEASER,
        BASE + COMMS_1204_PAGE, BASE + COMMS_1204_LISTEN)),
    dict(page=PE_1209_PAGE, listen=PE_1209_LISTEN, title="Planning and Environmental Committee Report", blocks=PE_1209,
         source="Source: Planning and Environmental Committee Report (Elaine Cole)",
         card=("Planning and Environmental Committee", "2026-12-09", PE_1209_TEASER,
        BASE + PE_1209_PAGE, BASE + PE_1209_LISTEN)),
    dict(page=GOLF_1208_PAGE, listen=GOLF_1208_LISTEN, title="Golf Advisory Committee Report", blocks=GOLF_1208,
         source="Source: Golf Advisory Committee Report (Carolyn Story)",
         card=("Golf Advisory Committee", "2026-12-08", GOLF_1208_TEASER,
        BASE + GOLF_1208_PAGE, BASE + GOLF_1208_LISTEN)),
]
# Archive rows this issue adds (R59; archive/archive-items.json, idempotent on the row's page): (section, row)
ARCHIVE_ROWS = [
    ("committee-reports", {"date": "2026-10-14", "title": "Planning and Environmental Committee Report", "page": PE_1014_PAGE,
                                    "listen": PE_1014_LISTEN, "issues": ["2026-10-25"]}),
    ("committee-reports", {"date": "2026-10-12", "title": "Communications Committee Report", "page": COMMS_1012_PAGE,
                                    "listen": COMMS_1012_LISTEN, "issues": ["2026-11-01"]}),
    ("committee-reports", {"date": "2026-11-09", "title": "Communications Committee Report", "page": COMMS_1109_PAGE,
                                    "listen": COMMS_1109_LISTEN, "issues": ["2026-11-22"]}),
    ("committee-reports", {"date": "2026-11-10", "title": "Golf Advisory Committee Report", "page": GOLF_1110_PAGE,
                                    "listen": GOLF_1110_LISTEN, "issues": ["2026-11-29"]}),
    ("committee-reports", {"date": "2026-12-09", "title": "Planning and Environmental Committee Report", "page": PE_1209_PAGE,
                                    "listen": PE_1209_LISTEN, "issues": ["2026-12-20"]}),
    ("committee-reports", {"date": "2026-12-04", "title": "Communications Committee Report", "page": COMMS_1204_PAGE,
                                    "listen": COMMS_1204_LISTEN, "issues": ["2026-12-27"]}),
    ("committee-reports", {"date": "2026-12-08", "title": "Golf Advisory Committee Report", "page": GOLF_1208_PAGE,
                                    "listen": GOLF_1208_LISTEN, "issues": ["2027-01-03"]}),
]
# Rules and Regulations (Bob Newport, palmhillblast "Re: Committee Chair Reports Archive", Sat Oct 17 12:05 PM ET): the three
# attached reports are Mar 23, May 11 and Aug 10, 2026 -- all older than the 30-day retention cutoff (Sep 18), and Aug 10 is
# already published -- so none is added to the Oct 18 Chair Reports section without Steven's decision.
# Steven, Oct 17 (answer t839s3231): "Add March and May to the Chair Reports archive only". Full report + listen-* seed pages
# from Bob's own wording (Word files "Rules Mtg. March 23 26.docx", "Rules Meeting May 2026.docx"; R30), block by block, typos kept.
# ARCHIVE ONLY: not added to CHAIR (the Oct 18 issue / SEND are unchanged); archive rows live in archive/archive-items.json
# (committee-reports, issues: []) and build_archive.js adds the date line + R28 bottom-right speaker Listen. Aug 10 stays as published.
RULES_ARCHIVE_ONLY = [
    ("2026-03-23-rules-and-regulations-committee-report.html", "2026-03-23-listen-rules-regulations-committee-report.html", [
        ("p", "Rules and Regulation Committee"),
        ("p", "March 23, 2026 11 am"),
        ("p", "Boardroom, Zoom, and Ch.732"),
        ("p", "The Rules and Regulation Committee held a meeting on 23 March. 2026 at 11 am. Since this was the first meeting of the committee, the agenda was just topics for future actions, and discussions on Park issues. Also to allow the committee to meet each other."),
        ("p", "Topics for future actions and discussion are, Replacement of trees that are removed, ESA animals and the responsibility of them trespassing on others property, (especially where they toilet), Guns and Weapons Policy, Possible Speed Bump Locations, and Increasing the Application fee."),
        ("p", "There was Discussion of Rule Enforcement in the park, and this will be a subject for future discussion. The meeting was adjourned at 11:40 am.")]),
    ("2026-05-11-rules-and-regulations-committee-report.html", "2026-05-11-listen-rules-regulations-committee-report.html", [
        ("p", "Rules and Regulation Committee"),
        ("p", "May 11, 2026 1 pm"),
        ("p", "Boardroom, Zoom, and Ch.732"),
        ("p", "The Rules and Regulations Meeting was called to order at 1pm, and adjourned at 2:30pm. Although the length of the meeting was fairly long the number of Topics was limited. Discussion of a Firearms rule was briefly discussed but was tabled until further input could be accessed. There was also a brief discussion on Speed bumps but was tabled for future discussion. There was a lot of discussion on ESA dogs, but it is to be further reviewed in a Future meeting. The Committee reviewed the proposed Violations Policy, and made adjustments to it. It was then approved to be sent to the Board for adoption. The next meeting was set for August 10, 2026, at 1pm. Then the meeting was adjourned"),
        ("p", "Submitted by Bob Newport, Committee Laison")]),
]
RULES_ARCHIVE_TITLE = "Rules and Regulations Committee Report"
RULES_ARCHIVE_SOURCE = "Source: Rules and Regulations Committee Report (Bob Newport)"

# ---------- Community Story archive row label (story itself: STORY above) ----------
STORY_DATE_LABEL = "Feb 2026"   # archive "date_label" for this issue's story row (Link month, same form as Feb 2026 / Oct 2026)

# ---------- Weekly Manager Update (page items, PDF attachment, main-page card) ----------
# Weekly Manager Update Nov 13 (Megan Leftwich, "Weekly Update 2026.11.13", originally sent Fri Nov 13 2026
# 4:44 PM ET; forwarded to palmhillblast 1a1e9f23bcff3551, Tue Nov 17 2026 9:38 AM ET) replaces Nov 6 on this
# issue (retention rule; Steven Nov 20 2026 6:33 PM ET). Built from the Nov 6 page's card template with her
# wording item by item (never hand-edited), same pattern as Nov 8 PR #158. Opening prose is WMU_INTRO (not
# bullets). R142 (Steven Nov 20 2026 7:40 PM ET, "Cut those"): the DC shooting paragraph, the CAI CEO / safety
# resources mention, and the Assault and Battery Policy bullet are cut; remaining wording is hers exactly.
# Attachments are held (R65b) pending Steven: Brightview Quality_Site_Assessment_Palm_Hill_Country_Club.pdf
# and Electrical Box.jpg (named in the last bullet). The held CAI CEO email is not hosted or quoted. Nov 6 page
# and archive row stay as published. The page sign-off stays the weekly-update shell.
# Dec 20 draft: Weekly Manager Update Dec 11 (Megan Leftwich, "Weekly Update 2026.12.11", sent to the Board Mon Dec 14 2026
# 8:20 AM; forwarded to palmhillblast "Fw: Weekly Update 2026.12.11" 1a274c52789d1f6a, Mon Dec 14 2026 8:36 AM ET, "Here is the
# redacted weekly update for you") replaces Nov 13 on the main page; Nov 13 stays in the Weekly Manager Report Archives.
# Her wording item by item. Nothing cut (R142): she sent it redacted and it has no legal or safety items. Attachments she names
# (tree trimming IFB specifications, second notice copy) were not in the forward (only a signature image); none hosted (R65b).
WMU_1023_PAGE = "2026-12-11-weekly-manager-update.html"
WMU_GREETING = "Good Morning Everyone,"
WMU_INTRO = [
    "Sorry, I left this in my drafts because I was focused on the second notice on Friday.",
    "I know a lot of people are on the cruise which made for a slower week for us here.",
]
WMU_1023 = [
    "Maintenance is working on catching up on maintenance requests and tackling some projects now that they are off trash and recycling duty. This week was the first full week of collection and everything appears to be running smoothly. The new company will not be collecting bags on Wednesday if they are not clear and will instead be picking them up on Thursdays.",
    "The CAMY awards were Wednesday night and sadly, I did not win. I will continue to give you all my best and hope to be nominated again in the future.",
    "The air conditioner in the South went down this week. United AC was out to repair this on Wednesday. Two of the contactors were bad and were replaced which got the system up and running again, however, they also will be replacing the phase monitors in the unit which I have approved.",
    "The IFB for the tree trimming was sent out on Wednesday with a pre-bid meeting scheduled for 12/25 at 10:00 AM. See attached specifications for this.",
    "Jess is ordering signs to use when the golf course is closed. We are getting ones that can be placed at each tee so that people cannot miss the closure if they start somewhere they are not supposed to. Additionally, we are obtaining a sign for the first tee to remind people to sign in before they tee off.",
    "We have a records inspection scheduled for Monday at 10:00 AM to review the surveys that were completed regarding the land purchase.",
    "Second notice has been completed and sent to RPM corporate for review. I've attached a copy for your review. We are still waiting on information sheets from two candidates and then we will be ready to copy and send this out. We are down to only 301 paper copies needed, the rest will be sent electronically.",
]
WMU_TEMPLATE = "2026-11-13-weekly-manager-update.html"   # previous update page = card template
WMU_TEMPLATE_DATE = "2026-11-13"                         # must not survive in the new page (above the Listen block)
WMU_REPLACE = [("November 13, 2026", "December 11, 2026"), ("Nov 13, 2026", "Dec 11, 2026"),
               ("2026-11-13-weekly-manager-update", "2026-12-11-weekly-manager-update"), ("2026.11.13", "2026.12.11")]
WMU_1023_PDF_SRC = None
WMU_PDF_INLINE = {}
WMU_PDF_MISSING = []
ARCHIVE_ROWS_LATE = [   # archive rows added after the weekly update page is built (R59)
    ("weekly-manager-updates", {"date": "2026-10-23", "title": "Weekly Manager Update", "byline": "Megan Leftwich",
                                         "page": "2026-10-23-weekly-manager-update.html", "issues": ["2026-10-25"]}),
    ("weekly-manager-updates", {"date": "2026-10-30", "title": "Weekly Manager Update", "byline": "Megan Leftwich",
                                         "page": "2026-10-30-weekly-manager-update.html", "issues": ["2026-11-01"]}),
    ("weekly-manager-updates", {"date": "2026-11-06", "title": "Weekly Manager Update", "byline": "Megan Leftwich",
                                         "page": "2026-11-06-weekly-manager-update.html", "issues": ["2026-11-08"]}),
    ("weekly-manager-updates", {"date": "2026-11-13", "title": "Weekly Manager Update", "byline": "Megan Leftwich",
                                         "page": "2026-11-13-weekly-manager-update.html", "issues": ["2026-11-22"]}),
    ("weekly-manager-updates", {"date": "2026-12-11", "title": "Weekly Manager Update", "byline": "Megan Leftwich",
                                         "page": WMU_1023_PAGE, "issues": ["2026-12-20"]}),
]
# Main-page Weekly Manager Update card: the seed card to replace (title + a phrase proving it is the old one) and the new date line/teaser
WMU_CARD_OLD = '<div style="font-size:15px;font-weight:bold;color:#333333;">Weekly Manager Update — October 9</div>'
WMU_CARD_OLD_MARK = "Duke Energy Waiver"
WMU_CARD_DATE = "Friday, Dec 11, 2026"   # report title "Weekly Update 2026.12.11" (sent Mon Dec 14)
# First source sentence of the remaining opening paragraph (R142).
WMU_CARD_TEASER = "I know a lot of people are on the cruise which made for a slower week for us here."   # her words (DRAFT pick: the second intro sentence; the first is an apology for the late send)


# ---------- Manager reports with a Listen on the title line ----------
MANAGER_LISTEN = [("Shareholders Report — September 30 Board Meeting", BASE + "2026-09-30-shareholders-report.html"),
                 ("Weekly Manager Update", BASE + WMU_1023_PAGE)]

# ---------- Did You Know (1): Tony's Facebook item text (HTML-escaped as printed) ----------
DYK_FB_TEXT = 'Did you know Palm Hill has a private, residents-only Facebook group? Park news, events and photos. Search &quot;Palm Hill Country Club - Residents Only Group&quot; on Facebook and answer all 3 questions.'

# ---------- Did You Know (2): Rules item text (R39) -- main-page framing teaser + archive summary ----------
DYK_RULES_SUMMARY = ("The speed limit in the park is 15 mph. It's okay to go 15 mph and make a full stop at a stop sign. "
    "Golf Carts and all motor vehicles shall not be operated after dark without tail lights and headlights.")  # Steven 6:28 PM: 3 sentences max
DYK_RULES_PV = "https://palmhillnews.vercel.app/pages/previews/2026-10-18/did-you-know-traffic-rules.html"
# R39 (Steven, Oct 17 6:32 PM): teaser mode per item -- "framing" (topic/source description, no author name, no rule quotes) or
# "distilled" (<= 3 verbatim source sentences). Traffic Rules = framing on the main page; the archive row keeps the distilled summary.
DYK_RULES_TEASER_MODE = "framing"
DYK_RULES_TEASER = "A look at traffic rules from the park's official Rules and Regulations."   # Steven's wording, 6:32 PM
DYK_CONTRIBUTOR_NAMES = ["Dave", "David", "Bates", "Board VP"]
DYK_RULES_ARCHIVE_KEY = {"id": "traffic-rules", "title": "Traffic Rules"}   # its archive row (archive-items.json)
DYK_RULES_SOURCE_FILE = "data/dyk-traffic-rules-source.json"   # in the work tree

# ---------- Did You Know (3): this issue's items, teasers (R39/R18c/R66) and archive rows ----------
DYK_ITEMS_JSON = "builder/oct25/data/dyk-link-oct2026-spectrum.json"     # source-verbatim DYK items (stage script output)
DYK_RULES_ITEM_JSON = "builder/oct25/data/dyk-dave-assessments.json"     # the Rules DYK item (shown first, R31)
_PV25 = "https://palmhillnews.vercel.app/pages/previews/2026-10-25/"
# R39 distilled teasers: at most 3 verbatim sentences from each item (ALL CAPS kept, RD9)
_TEASE = {"2026-10-25-spectrum-information": "SPECTRUM SUPPORT PHONE NUMBER: 877-647-7732 is the Community Solutions Line for Bulk Owners Customer Support.",  # R18c cut (Steven Oct 24 12:18 PM)
          "2026-10-25-spectrum-music-channels": "Did you know with our new Spectrum set up we have access to several music channels? Simply turn on your TV then select the Spectrum app."}
DYK_PAGE_PREFIX = "2026-10-25-"   # final page URL = pages/<prefix><preview_page> (Oct 18 pattern)
_DYK_TITLE = {"2026-10-25-spectrum-information": "Spectrum Support Phone Number"}   # Steven Oct 21: short block title (source wording)
_DYK3_TEASER_FULL = ("$100.00 total ($50.00 transfer + $50.00 administrative) is required when a home/unit is transferred; "
                "maintenance fees are due on the first day of the month, delinquent if not received by the tenth.")
_R66_PHRASES = {"2026-10-25-assessments-due": ["home transfer fees", ["monthly maintenance fee due dates", "late fees"]]}  # A, B
DYK_RULES_ITEM_TEASER_APPROVED = "Information on home transfer fees, monthly maintenance fee due dates, and late fees."  # Steven's chosen option 2 (R66)
DYK_ROW_DATE = "2026-10-25"; DYK_ROW_ISSUES = ["2026-10-25"]   # archive rows for these DYK items (R59/R66b)
# R88 (Steven Oct 29 2026 11:11 AM "add the spectrum warning"): new Nov 1 DYK item, top of the section. WORDING PENDING Steven.
# PARKED (Steven Oct 29 2026 7:32 PM, via Mail Scan): Spectrum unplugging item pulled until a proper answer is agreed in the
# palmhillblast thread (no official Spectrum source). Data kept: builder/nov1/data/dyk-spectrum-unplugging.json; full item
# (page, preview, guards) at branch nov1-dyk-spectrum-parked (a2b4659). RESTORE: set DYK_NEW_JSON back to that path, set
# DYK_REPRISE = None, rerun builder/nov1/stage_nov1_content.py + the build (page + archive row are regenerated).
# R88 (Steven Nov 6, 2026): Sunshine Directors box from the November 2026 Link, page 10. The Facebook reprise was Nov 1's
# stand-in (R91). R89 keeps last week's Did You Know off this main page, so Nov 8 shows this issue's new item only.
# The Facebook page and its Oct 18 archive row stay. Spectrum unplugging stays parked.
# R118 (Steven Nov 7, 2026): that item's main-card teaser includes the printed email line. Do not cut it back to the semicolon.
# Nov 15 (Steven Nov 12 2026 2:06 PM): one of Dave Bates's Rules & Regs emails not used before, his exact wording, linked to the
# rule. DRAFT PICK (pending Steven): 'Rule VI' (Nov 9) = Rules and Regulations VI.G, homesite care and maintenance. Main teaser =
# the rule's first sentence, verbatim (R39 distilled). R126 (Steven Nov 13 2026 9:16 PM ET): the item page has a plain-language
# summary intro and highlights, then official Rule VI.G once, then Dave's closing note verbatim next to the Rules PDF link.
# R89 keeps Sunshine Directors (Nov 8) off this main page.
# Nov 22 BOX-ONLY TEST (DRAFT PICK pending Steven): the other unused Dave Bates email, 'rule for newsletter' (Nov 9) = Rules and
# Regulations V.A, golf course use (his B. paragraph stops mid-sentence, so only V.A). Same R126 shape as Nov 15. R89 keeps Rule VI.G
# (Nov 15) off this main page.
# Steven, Nov 30, 2026 7:20 AM ET, chat: "1 is great timing thx" — Holiday decorations (XI.H.2).
DYK_PICK_APPROVED = 'Steven Leonowicz, Nov 30, 2026 7:20 AM ET, chat: "1 is great timing thx"'
DYK_NEW_JSON = None   # Dec 13 draft: no DYK pick yet; section hidden (R104/R89)
DYK_PARKED_PAGES = ["2026-11-01-did-you-know-spectrum-unplugging.html"]   # must not be linked or archived while parked
DYK_REPRISE = None
# R89 (Steven Oct 29 2026 11:33 AM "Remove last week's dyk items from the main nl page"): Oct 25 items stay in the archive only
DYK_CARRY_PREVIOUS = False   # R89: main page shows only this issue's new XI.H.2 item (not prior DYKs)
# R66c (Steven Oct 24 3:34 PM): Oct 18 Traffic Rules archive row teaser in R66 style (archive row only)
R66C_SOURCE_JSON = "builder/oct18/data/dyk-traffic-rules-source.json"; R66C_ROW_DATE = "2026-10-18"; R66C_ROW_ID = "traffic-rules"
R66C_PHRASES = ["the speed limit", "stop signs", "lights after dark", "operators under 16", "motorcycles", "golf cart registration"]

# ---------- Community Notices (6): archive rows added by this issue (R59) ----------
NOTICE_ARCHIVE_ROWS = [
    dict(date="2027-01-03", id="2027-01-01-cornhole-tournament", title=JAN3_CORNHOLE, text=JAN3_CORNHOLE_TEASER, page=JAN3_CORNHOLE_PAGE, source="Palm Hill Webmaster notice, Jan 1", issues=["2027-01-03"]),

    dict(date="2027-01-03", id='2026-12-29-jigsaw-puzzles', title=JAN3_JIGSAW_PUZZLES, text=JAN3_JIGSAW_PUZZLES_TEASER, page=JAN3_JIGSAW_PUZZLES_PAGE, source="Palm Hill Webmaster notice, Dec 29", issues=["2027-01-03"]),
    dict(date="2027-01-03", id='2026-12-29-golf-information', title=JAN3_GOLF_INFORMATION, text=JAN3_GOLF_INFORMATION_TEASER, page=JAN3_GOLF_INFORMATION_PAGE, source="Palm Hill Webmaster notice, Dec 29", issues=["2027-01-03"]),
    dict(date="2027-01-03", id='2026-12-28-updates-from-linda-keehl', title=JAN3_UPDATES_FROM_LINDA_KEEHL, text=JAN3_UPDATES_FROM_LINDA_KEEHL_TEASER, page=JAN3_UPDATES_FROM_LINDA_KEEHL_PAGE, source="Palm Hill Webmaster notice, Dec 28", issues=["2027-01-03"]),

                # Dec 27: the election series Part 1 is archived in its own series archive (R205), not in Community Notices.
                dict(date="2026-12-27", id="2026-12-23-vantaca-web-portal-access-outside-n-america", title=VANTACA_TITLE,
                     text=VANTACA_TEASER, page=WM_COPY_VANTACA, source="Resource Property Management message, Dec 23", issues=["2026-12-27"]),
                dict(date="2026-12-27", id="2026-12-22-exercise-class-holiday-cancellation", title=EXHOL_TITLE,
                     text=EXHOL_P, page=WM_COPY_EXHOL, source="Palm Hill Webmaster notice, Dec 22", issues=["2026-12-27"]),
                dict(date="2026-12-27", id="2026-12-22-north-laundry-room-now-open", title=LAUNDRY_TITLE,
                     text=LAUNDRY_TEASER, page=WM_COPY_LAUNDRY, source="Resource Property Management message, Dec 22", issues=["2026-12-27"]),
                dict(date="2026-12-27", id="2026-12-21-no-intermediate-yoga", title=YOGA_TITLE,
                     text=YOGA_TEASER, page=WM_COPY_YOGA, source="Palm Hill Webmaster notice, Dec 21", issues=["2026-12-27"]),
                dict(date="2026-12-20", id="2026-12-19-candidate-information-sheets-2027", title=CANDSHEETS_TITLE,
                     text=CANDSHEETS_TEASER, page=WM_COPY_CANDSHEETS, source="Palm Hill Website Administrator notice, Dec 19", issues=["2026-12-20"]),
                dict(date="2026-12-20", id="2026-12-18-annual-membership-meeting-second-notice", title=AMM_TITLE,
                     text=AMM_TEASER, page=WM_COPY_AMM, source="Palm Hill Webmaster notice, Dec 18", issues=["2026-12-20"]),
                dict(date="2026-12-20", id="2026-12-17-replacement-payment-coupon-booklets", title=COUPON_TITLE,
                     text=COUPON_TEASER, page=WM_COPY_COUPON, source="Resource Property Management message, Dec 17", issues=["2026-12-20"]),
                dict(date="2026-12-20", id="2026-12-17-north-clubhouse-rooms-closed", title=NCHCLOSED_TITLE,
                     text=NCHCLOSED_TEASER, page=WM_COPY_NCHCLOSED, source="Palm Hill Webmaster notice, Dec 17", issues=["2026-12-20"]),
                dict(date="2026-12-20", id="2026-12-16-2nd-christmas-golf-cart-parade", title=PARADE2_TITLE,
                     text=PARADE2_TEASER, page=WM_COPY_PARADE2, source="Palm Hill Webmaster notice, Dec 16", issues=["2026-12-20"]),
                dict(date="2026-12-20", id="2026-12-14-landscaping-service-delayed", title=LANDSCAPE_TITLE,
                     text=LANDSCAPE_TEASER, page=WM_COPY_LANDSCAPE, source="Resource Property Management message, Dec 14", issues=["2026-12-20"]),
                dict(date="2026-12-13", id="2026-12-11-election-candidates", title=ELECT_TITLE,
                     text=ELECT_SHORT, page=WM_COPY_ELECT, source="Resource Property Management message, Dec 11", issues=["2026-12-13"]),
                dict(date="2026-12-13", id="2026-12-11-golf-course-closed", title=GOLFCLOSE_TITLE,
                     text=GOLFCLOSE_SHORT, page=WM_COPY_GOLFCLOSE, source="Palm Hill Webmaster notice, Dec 11", issues=["2026-12-13"]),
                dict(date="2026-12-13", id="2026-12-06-want-to-be-involved-in-candidates-night", title=CANDNIGHT_TITLE,
                     text=CANDNIGHT_SHORT, page=WM_COPY_CANDNIGHT, source="Palm Hill Webmaster notice, Dec 6", issues=["2026-12-13"]),
                dict(date="2026-12-13", id="2026-12-05-corn-hole-equipment", title=CORNHOLE_EQ_TITLE,
                     text=CORNHOLE_EQ_SHORT, page=WM_COPY_CORNHOLE_EQ, source="Palm Hill Webmaster notice, Dec 5", issues=["2026-12-13"]),
                dict(date="2026-12-06", id="2026-12-05-hoph-board-candidate-deadline", title=HOPH_TITLE,
                     text=HOPH_BODY, page=WM_COPY_HOPH, source="Email from Tony Ciaramitaro, Dec 5", issues=["2026-12-06"]),
                dict(date="2026-12-06", id="2026-12-05-holiday-cruisers-luggage-drop-off", title=CRUISERS_TITLE,
                     text=CRUISERS_TEASER, page=WM_COPY_CRUISERS, source="Palm Hill Webmaster notice, Dec 5", issues=["2026-12-06"]),
                dict(date="2026-12-06", id="2026-12-05-mahjong-cancelled-for-december", title=MAHJONG_TITLE,
                     text=MAHJONG_BODY, page=WM_COPY_MAHJONG, source="Palm Hill Webmaster notice, Dec 5", issues=["2026-12-06"]),
                dict(date="2026-12-06", id="2026-10-19-holiday-card", title=CARD_TITLE,
                     text=CARD_SHORT, page=WM_COPY_CARD, source="Palm Hill Webmaster notice, Oct 19 (drop-off date updated Dec 4)", issues=["2026-12-06"]),
                # R171: Christmas Greeting Reminder is off this issue; do not add a Dec 6 archive row. Page stays live.
                dict(date="2026-12-06", id="2026-12-06-recycling", title=RECYCLE_TITLE,
                     text=RECYCLE_SHORT, page=WM_COPY_RECYCLE, source="Palm Hill Webmaster notice, Dec 4", issues=["2026-12-06"]),
                dict(date="2026-12-06", id="2026-12-06-election-inspectors", title=INSPECT_TITLE,
                     text=INSPECT_SHORT, page=WM_COPY_INSPECT, source="Resource Property Management message, Dec 4", issues=["2026-12-06"]),
                dict(date="2026-12-06", id="2026-12-06-holiday-guests-and-overnight-parking", title=DAVID_TITLE,
                     text=DAVID_BODY, page=WM_COPY_DAVID, source="Email note from David Bates, Dec 1", issues=["2026-12-06"]),
                dict(date="2026-11-22", id="2026-11-22-holiday-schedule-trash-sanitation-field", title=HOLIDAY_SCHED_TITLE,
                     text=HOLIDAY_SCHED_BODY, page=WM_COPY_HOLIDAY_SCHED, source="Resource Property Management message, Nov 20", issues=["2026-11-22"]),
                dict(date="2026-11-22", id="2026-11-22-spectrum-fiber-upgrade", title=SPECTRUM_TITLE,
                     text=SPECTRUM_BODY, page=WM_COPY_SPECTRUM, source="Resource Property Management message, Nov 20", issues=["2026-11-22"]),
                dict(date="2026-11-22", id="2026-11-22-pianist-needed-for-cantata-ensemble", title=PIANIST_TITLE,
                     text=PIANIST_BODY, page=WM_COPY_PIANIST, source="Palm Hill Webmaster notice, Nov 19", issues=["2026-11-22"]),
                dict(date="2026-11-22", id="2026-11-22-new-valet-trash-service", title=VALET_TITLE,
                     text=VALET_BODY, page=WM_COPY_VALET, source="Resource Property Management message, Nov 17; clear-bags sentence from Webmaster notice (Bob Newport), Nov 18", issues=["2026-11-22"]),
                dict(date="2026-11-22", id="2026-11-22-cornhole-tournament", title="Cornhole Tournament",
                     text=CORNHOLE_REMINDER_BODY, page=WM_COPY_CORNHOLE, source="Palm Hill Webmaster notice, Nov 16 (reminder); copy page is the Oct 31 notice", issues=["2026-11-22"]),
                dict(date="2026-11-15", id="2026-11-15-correction-i-got-it-game-night", title=GAME_NIGHT_TITLE,
                     text=GAME_NIGHT_BODY, page=WM_COPY_GAME_NIGHT, source="Palm Hill Webmaster notice, Nov 14", issues=["2026-11-15"]),
                dict(date="2026-11-15", id="2026-11-15-singing-ensemble-christmas-cantata", title=CANTATA_TITLE,
                     text="Share your singing talents with us as the Palm Hill Christmas Cantata Ensemble begins rehearsing this Sunday!",
                     page=WM_COPY_CANTATA, source="Palm Hill Webmaster notice, Nov 13", issues=["2026-11-15"]),
                dict(date="2026-11-15", id="2026-11-15-palm-hill-annual-golf-cart-parade", title=PARADE_TITLE,
                     text=PARADE_TEASER, page=WM_COPY_PARADE, source="Palm Hill Webmaster notice, Nov 13", issues=["2026-11-15"]),
                dict(date="2026-11-15", id="2026-11-15-christmas-golf-cart-route", title=ROUTE_TITLE,
                     text=ROUTE_TEASER, page=WM_COPY_ROUTE, source="Palm Hill Webmaster notice, Nov 13", issues=["2026-11-15"]),
                dict(date="2026-11-15", id="2026-11-15-amazon-scam-email", title=SCAM_TITLE,
                     text="You may have received an email from Bob Newport today requesting you to purchase an Amazon Gift Card for him. It is a SCAM.",
                     page=WM_COPY_SCAM, source="Palm Hill Webmaster notice, Nov 12", issues=["2026-11-15"]),
                dict(date="2026-11-15", id="2026-11-15-north-irrigation-down", title=IRRIGATION_TITLE,
                     text=IRRIGATION_BODY, page=WM_COPY_IRRIGATION, source="Resource Property Management message, Nov 12", issues=["2026-11-15"]),
                dict(date="2026-11-15", id="2026-11-15-exercise-class", title=EXERCISE_TITLE,
                     text=EXERCISE_BODY, page=WM_COPY_EXERCISE, source="Palm Hill Webmaster notice, Nov 10", issues=["2026-11-15"]),
                dict(date="2026-11-15", id="2026-11-15-taste-of-golf-instructions", title=TOG_INSTR_TITLE,
                     text=TOG_INSTR_BODY, page=WM_COPY_TOG_INSTR, source="Palm Hill Webmaster notice, Nov 10", issues=["2026-11-15"]),
                dict(date="2026-11-15", id="2026-11-15-ladies-christmas-luncheon", title=LADIES_LUNCH_TITLE,
                     text="If you would like to purchase tickets for the 12/2/26 Ladies Christmas Luncheon at The Bayou Club, please contact me ASAP before they are sold out.",
                     page=WM_COPY_LADIES_LUNCH, source="Palm Hill Webmaster notice, Nov 9", issues=["2026-11-15"]),
                dict(date="2026-11-08", id="2026-11-08-chair-yoga-class-canceled", title=CHAIR_YOGA_TITLE,
                     text="The chair yoga class for Monday, November 9, is cancelled.",
                     page=WM_COPY_CHAIR_YOGA, source="Palm Hill Webmaster notice, Nov 7", issues=["2026-11-08"]),
                dict(date="2026-11-08", id="2026-11-08-south-potable-water-shut-off-rescheduled", title=WATER_1111_TITLE,
                     text="South Potable Water Shut off scheduled for Wednesday, November 11th @ 10:00am has been rescheduled",
                     page=WM_COPY_WATER_1111, source="Resource Property Management message, Nov 6", issues=["2026-11-08"]),
                dict(date="2026-10-25", id="2026-10-25-sanitation-field", title="Help with maintaining Sanitation Field", text=SANIT_TEASER,
                     page=WM_COPY_SANIT, source="Palm Hill Webmaster notice, Oct 22", issues=["2026-10-25"]),
                dict(date="2026-10-25", id="2026-10-25-couples-golf-league", title="Couples Golf League", text=COUPLES_TEASER,
                     page=WM_COPY_COUPLES, source="Palm Hill Webmaster notice, Oct 20", issues=["2026-10-25"]),
                # Steven Oct 23 6:38 PM
                dict(date="2026-10-25", id="2026-10-25-library-closed", title="Library Closed starting the week of October 26th", text=LIBRARY_TEASER,
                     page=WM_COPY_LIBRARY, source="Palm Hill Webmaster notice, Oct 22", issues=["2026-10-25"]),
                dict(date="2026-10-25", id="2026-10-25-stop-sign-rules", title="Please observe important stop sign rules", text=STOP_TEASER,
                     page=WM_COPY_STOP, source="Palm Hill Webmaster notice, Oct 21", issues=["2026-10-25"]),
                dict(date="2026-10-25", id="2026-10-25-south-rec-club-seeking-officers", title="2027 South Rec Club Seeking Officers", text=SOUTHREC_TEASER,
                     page=WM_COPY_SOUTHREC, source="Palm Hill Webmaster notice, Oct 21", issues=["2026-10-25"]),
                dict(date="2026-10-25", id="2026-10-25-holiday-greeting-distribution-plan", title=HOLIDAY_TITLE, text=HOLIDAY_TEASER,
                     page=HOLIDAY_PAGE, source="Flyer from Bill Bender, Oct 23", issues=["2026-10-25"]),
                dict(date="2026-10-25", id="2026-10-25-north-clubhouse-ice-machine-moved", title=ICE_TITLE, text=ICE_TEASER,
                     page=ICE_PAGE, source="Oct P&E Committee Report (Elaine Cole); details confirmed by Steven Leonowicz", issues=["2026-10-25"])]

# CARRIED FROM OCT 25 (Steven to review): the footer row checks below are the Oct 25 values, unchanged.
# ---------- footer row checks (R62 / R62b / R60b / R60c / L08 / L14) ----------
MEETING_ROW_CHECKS = [   # R62/R62b: a meetings row must show (need) and must not show (never) these, text before its Source line
    # Dec 6 window Dec 6–Jan 5. Communications Committee Fri Dec 4, 9:00 AM is before this issue's meetings window
    # (R69 starts on the issue date) and is not checked here. No new calendar-vs-email conflict was found for this early draft.
]
HOLIDAY_SOURCE_LABEL = "Bill Bender email"            # R60b linked Source wording
ICE_SOURCE_LABEL = "Oct P&E Committee Report"         # R60c linked Source wording
# R92 (Steven Oct 30 2026 11:40 AM): Events - Next Week (Nov 8-14) directly under This Week; label derived from ISSUE (L08).
NEXT_WEEK_SECTION = True
UPCOMING_LABEL_EXPECTED = None   # unused with NEXT_WEEK_SECTION (was stale Oct 25 carry-over "November 1 through November 22")
CHAIR_DATES_EXPECTED = ["Tuesday, Dec 8, 2026", "Wednesday, Dec 9, 2026"]   # L14 chair report dates (R179 narrowed Dec 19 2026); Dec 4 Communications added Dec 26
CHAIR_DATES_LABEL = "chair date Planning and Environmental Dec 9 (3-letter months)"
RECURRING_CHECK_LABEL = 'Recurring: Jan 3 through February 1, 2027, By Date/Name/Location pages'
# R154: Communications Nov 9 off the main page only; report page and archive row stay.
# Steven Leonowicz, Jan 1, 2027 11:44 PM ET final review of the Jan 3 issue: Communications Committee Dec 4 report is old.
# Main page and SEND only; the full report, Listen page and archive entries stay online.
CHAIR_MAIN_OMIT = [("Communications Committee", "2026-11-09"), ("Communications Committee", "2026-12-04")]
# R179 (Steven, Dec 5 2026 ~2:48 AM ET, voice): Golf Advisory is off the main page entirely (no title
# line). The heading and one Committee Report Archives → link stay. The Nov 10 report page and its
# listen page stay published (R10); the committee-reports archive page is not edited.
# R179 narrowed (Steven, Dec 19 2026): R179 was written for Dec 6; after Dec 6 it applies only to a week with no fresh chair
# report. Elaine Cole's Dec 9 Planning and Environmental Committee report is fresh (inside the 30-day window), so its card
# shows on the Dec 20 main page under R77. Golf Advisory Nov 10 stays off the main page.
# Steven, Jan 1, 2027 10:41 PM ET: include Carolyn's Golf report in Committee Chair Reports (was archive-only under R179).
CHAIR_ARCHIVE_ONLY = []

# R100 (Steven Oct 31 2026 6:07 PM "Drop community notice"): Tony's Facebook group notice off the main page; Did You Know item kept.
TONY_FB_NOTICE = False
# R99 (Steven Oct 31 2026, "Put it in its own banner, and add some tasteful clock icons"): DST banner, wording verbatim.
# R102 (Steven Oct 31 2026 7:33 PM, voice): flyer phone numbers Steven OKs are printed verbatim and must be tap-to-call
# in the NL row (preview + SEND) and on the copy page. (label, number as printed, page file)
REQUIRED_TEL = []  # Dec 13: the route notice is off this issue (Dec 12 parade); was  # R133 (Steven Nov 15 2026): official office number; only notices on this issue's approved keep-list
_NOV1_TOP_BANNER = dict(heading="\u23f0 Did you set your clocks back one hour?",
                  body="Daylight Saving Time ended at 2 a.m. on Sunday, November 1. Enjoy the extra hour!")
# R101 (Steven Oct 31 2026 7:34 PM, voice: "don't forget to vote on Tuesday" / "you can vote here in the park"): second small
# banner under the DST one; his wording, light polish. The in-park location is Steven's word (not from a source). No hours/links.
VOTE_BANNER = dict(heading="\u2605 Don't forget to vote on Tuesday, November 3!"  # R101f (Steven Nov 1 12:32 AM)
                  , body="")  # R101e (Steven Oct 31 10:18 PM): body line removed
TOP_BANNERS = []   # Nov 8: DST (Nov 1) and vote (Nov 3) banners are past

# R103 (Steven Oct 31 2026, via Susan's proof note): the Webmaster December Link Deadline notice is the first Community Notice
FIRST_NOTICE = None  # Dec 27: no Community Notices (hidden, R104; the election series has its own series section, R204)
# R167 Letters section is empty this week (R177): Fireside Chat moved to the end of Community Notices.
LETTERS = []

# R104 (Steven Nov 1 2026 11:55 AM: "if there are no current items in a section, we won't even show the section header"):
# sections (by key: president, story, chair, manager, dyk, ...) with no current item are left out entirely (header and all). Archive pages and URLs stay live.
HIDE_SECTIONS = {'president': 'Steven Leonowicz, Jan 1, 2027 11:44 PM ET: the Dec 17, 2026 message from the Board President is old; remove it from the Jan 3, 2027 issue. Detail and archive pages stay online.', 'dyk': 'No new Did You Know item received for January 3; previous items are not carried (R89).', 'shareholders': 'September 30 monthly report; no newer monthly report (Steven Nov 7 2026)'}
# R156 (Steven, Dec 1 2026 11:05 PM ET, voice -- counts as his decision): Henry Klain's Oct 10 land purchase message is shown again on
# the main page as a summary linking the existing October 2026 archive entry, because the December 2026 Link (pp. 4-5) reprinted it.
# 'president' is therefore NOT in HIDE_SECTIONS for this issue (R104 hide note "ran Oct 25 and Nov 1; no new message" retired for Dec 6).
# One item, the existing October message; no new message page. Teaser = Henry's own words from the Oct 10 email, trimmed with " … ";
# every fragment must be verbatim in the archived message page (guard). At most 3 lines at 390px (R18). Source line stays
# "Source: Henry Klain, Board President" (no rule allows a Link source line on this item). Draft only.
# Dec 20 (Steven, Dec 17 2026: Henry sent a last minute message from the president that we need in this week's nl; Dec 18 7:09 PM ET
# "add them as you suggest"; 7:16 PM ET "lead with henrys message"): Henry Klain's "Holiday Message from our President Henry Klain"
# (Webmaster email to gotwicz, Gmail 1a285e2213fe824c, Thu Dec 17 2026 4:21 PM ET). Main page shows only the first paragraph of the
# message page (R172), then Read Full Message and President's Message Archives. R195: the section leads the newsletter, directly
# below the masthead. Full text on pages/2026-12-17-henry-klain-holiday-message.html, verbatim as sent.
PRESIDENT = dict(
    page="2026-12-17-henry-klain-holiday-message.html",
    listen="2026-12-17-listen-henry-klain-holiday-message.html",
    archive="pages/archive/presidents-message.html",
    date_iso="2026-12-17",
    teaser_fragments=["As we enter the Christmas season and the holidays ahead, may the coming weeks bring peace, joy, and opportunities for celebration to people everywhere."],
    approved='Steven Leonowicz, Dec 18, 2026 7:09 PM ET, chat: "add them as you suggest" (Henry\'s holiday message in the President\'s Message section); 7:16 PM ET: "lead with henrys message"',
    reprint=dict(
        label="Reprint",
        approved='Steven Leonowicz, Dec 18, 2026 7:09 PM ET: main page shows only the opening paragraph, then Read Full Message and Archives (R172 layout).',
        lead_only=True,  # R172
        headline="Holiday Message from our President Henry Klain",  # R176 bold headline = the email subject as sent
    ),
)
# Steven, Jan 1, 2027 11:44 PM ET: the Dec 17 message above is old and is hidden from the Jan 3 issue (HIDE_SECTIONS 'president').
# The message page, its Listen page and the President's Message Archives stay online.
PRESIDENT = None
# Weekly Manager Update: pulled for this issue (R104/R153). Archive manager pages stay.
# R179: Golf Advisory Committee is off the main page (no title line); the Nov 10 report stays in the archives.
# Communications Committee Nov 9 stays in the archive only (R154).


# R175 (Steven, Dec 5 2026 12:14 AM ET, voice): Free Golf Lessons start at 2:30 PM (the early time); the 3:00 option is dropped.
# Tony's calendar feed says 15:00. Steven's decision wins for this issue; the build prints the conflict. Start time only; the date,
# place and the rest of the wording stay as the calendar has them.
EVENT_TIME_OVERRIDE = {}   # Dec 13: the R175 Dec 6 Golf Lessons override is past
# R192 (Steven, Dec 12 2026, voice): Compliance Committee, Thu Dec 17 1:00 PM, South Clubhouse Boardroom, is cancelled per its chair.
# Tony's feed still lists it CONFIRMED (re-pulled Dec 12 3:01 PM ET), so the builder treats it as CANCELLED. No new date was given.
EVENT_CANCEL_OVERRIDE = {}   # Dec 20: the Dec 17 Compliance cancellation is past; no new chair-reported cancellation
EVENT_CANCEL_APPROVED = None

# R198 (Steven, Dec 19 2026): Stay Safe Online recurring section. Tony Ciaramitaro, gotwicz 1a28e3fdb61066f9, Sat Dec 19 2026 7:21 AM ET.
# Tip #1 word for word; launch-week intro only on Dec 20 (Steven: no Chuck's name). None = section hidden.
# Dec 27: no Stay Safe Online tip. Tony's Dec 19 team email: Tip #1 Sun Dec 20, Tip #2 Sun Jan 3, then every other week.
# None = the section is hidden (R198/R104).
STAY_SAFE = None

# R204/R205 (Steven, Dec 24 2026 12:22 PM ET, voice: "I like it. Make it so."): Tony Ciaramitaro's series "How Palm Hill Elects
# Its Board" is its OWN special series section (heading = Tony's series title), Part 1 of 3 on Dec 27; Parts 2 and 3 follow.
# Intro line = Tony's own series heading from his Dec 24 email. Part 1 full text (with his correction) is on the detail page.
SERIES = []
