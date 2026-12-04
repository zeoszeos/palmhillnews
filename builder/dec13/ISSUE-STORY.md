# Community Story for the Dec 13, 2026 issue (Vol. 1, No. 22)

Staged only. This branch does **not** include `builder/issues/2026-12-13.py`, so a merge
cannot replace the live Dec 6 issue. When the Friday Dec 13 build starts, copy the
idea of `builder/issues/2026-12-06.py` into `builder/issues/2026-12-13.py` (R71/HOWTO)
and set:

```python
# Community Story (R45/R83/R84). Steven, Dec 4, 2026, voice: use the June 2026 Link
# story "Palm Hill Bandits, By Dawn's Early Light" by Susan Kerr (pp. 2 and 4).
# Date line is June 1, 2026 (1st of the Link issue month, R83). Cover photo on the
# story and Listen pages only; main-page card stays text-only unless Steven picks
# a photo under R145.
STORY = dict(
    json="builder/dec13/data/community-story-palm-hill-bandits.json",
    listen="2026-06-listen-palm-hill-bandits-by-dawns-early-light.html",
    teaser_sentences=2,
)
STORY_PICK_APPROVED = 'Steven Leonowicz, Dec 4, 2026, voice: prepare the Community Stories section for the Dec 13 issue using Palm Hill Bandits, By Dawn\'s Early Light'
STORY_OMIT_DRYRUN_NOTE = None
STORY_DATE_LABEL = "Jun 2026"
```

Then run `python3 builder/dec13/stage_dec13_content.py --story-only` if the pages need
refreshing, and the usual issue build so the Community Stories section, R18 teaser,
Listen control, Story Archives link, and archive row are added. Do not merge, publish,
or email without Steven's OK.
