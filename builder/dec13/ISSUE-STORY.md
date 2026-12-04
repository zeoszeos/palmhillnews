# Community Story for the Dec 13, 2026 issue (Vol. 1, No. 22)

Staged only. This branch does **not** include `builder/issues/2026-12-13.py`, so a merge
cannot replace the live Dec 6 issue. When the Friday Dec 13 build starts, copy the
idea of `builder/issues/2026-12-06.py` into `builder/issues/2026-12-13.py` (R71/HOWTO)
and set:

```python
# Community Story (R45/R83/R84/R145). Steven, Dec 4, 2026, voice: use the June 2026
# Link story "Palm Hill Bandits, By Dawn's Early Light" by Susan Kerr (pp. 2 and 4).
# Date line is June 1, 2026 (1st of the Link issue month, R83).
# Email intro: the two-sentence page-4 opening ("Since the early 1970s…"),
# teaser_sentences=2 (Steven, Dec 4, 2026 11:17 AM ET, voice).
# Main-page card shows the small group photo in story data main_photo (R145;
# Steven, Dec 4, 2026 11:17 AM ET, voice: "let's display the small group photo
# on the main page"). Story and Listen pages keep the full cover (R84).
STORY = dict(
    json="builder/dec13/data/community-story-palm-hill-bandits.json",
    listen="2026-06-listen-palm-hill-bandits-by-dawns-early-light.html",
    teaser_sentences=2,
)
STORY_PICK_APPROVED = 'Steven Leonowicz, Dec 4, 2026, voice: prepare the Community Stories section for the Dec 13 issue using Palm Hill Bandits, By Dawn\'s Early Light; 11:17 AM ET: keep the Since the early 1970s teaser, and display a small group photo on the main-page card'
STORY_OMIT_DRYRUN_NOTE = None
STORY_DATE_LABEL = "Jun 2026"
```

Then run `python3 builder/dec13/stage_dec13_content.py --story-only` if the pages need
refreshing, and the usual issue build so the Community Stories section, R18 teaser,
R145 main-page photo, Listen control, Story Archives link, and archive row are added.
Do not merge, publish, or email without Steven's OK.
