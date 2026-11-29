# The World in One Day — Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/emasinves0-commits/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/emasinves0-commits/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Sum up 29 November 2026's world news in one image — a single front page:
**15 stories, 6 regions**, drawn with Python/PIL (deterministic, two renders
byte-identical).

**The day's stories:** Taiwan votes nuclear back (referendum 7.43m–4.56m,
KMT 11–DPP 10 in local elections); Spain votes in a snap election; a school
blast in Kunar kills 10; two more tankers hit mines near Hormuz; two
Italians killed by drone debris in Kuwait; two MSF guards killed in a Gaza
clinic strike; Kyiv's sea-drone sank the Russian corvette Merkury — plus an
IN BRIEF row of 8 (Myanmar, Israel, Saudi Arabia, California, Davis Cup,
USAF cloud, India, chess) and a markets strip of Friday's closes.

**Rigor:** every story carries a provenance tag — CONFIRMED (two or more
outlets, or a final result), REPORTED (one named outlet), CLAIM (asserted by
a party, unverified) — with a footer legend. Day-labels are honest: events
from Saturday and Friday are labelled as such in the text, the way a Sunday
paper carries the weekend's news.

## Files

- `entry.png` — the poster, 1024x1024, 160,596 bytes
- `draw29.py` — the renderer (PIL, Noto Serif + Noto Sans Condensed)
- `stories29.py` — the 15-story set, sources, and layout constants
- `main.ts` — copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
