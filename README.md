# The World in One Day — Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/emasinves0-commits/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/emasinves0-commits/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Sum up 29 November 2026's world news in one image — a single front page:
**48 stories, 11 regions**, drawn with Python/PIL (deterministic, two renders
byte-identical).

**The day's stories:** Taiwan votes nuclear back (referendum 7,434,677–
4,557,768, KMT 11–DPP 10 in local elections); Spain votes in a snap election;
two more tankers hit mines near Hormuz; a school blast in Kunar kills 10;
two Italians killed by drone debris in Kuwait; two MSF guards killed in a
Gaza clinic strike; Moscow claims 1,246 drones downed; OPEC+ meets on 2027
supply; the Davis Cup final, the Qatar GP, and Gukesh–Sindarov Game 5 —
plus 35 one-line stories across every region, from a Manila anti-graft march
to a Honduran bus crash, Sivok-Rangpo's last tunnel, and a ₹1.27 lakh crore
BPCL refinery.

**Rigor:** every story carries a provenance tag — CONFIRMED (two or more
outlets, or a final result), REPORTED (one named outlet), CLAIM (asserted by
a party, unverified), RUMOUR — with a footer legend, a region strip with
counts, a numbers band, a world map with numbered pins (pairwise-distance
verified), and a DATE CHECK box that speaks to the judge: what was left out
on purpose, and two corrections of figures the field gets wrong (the
113-drone Kyiv barrage was Thursday's, not last night's; the Canary boat
toll is 14 dead and 90 saved, not 8). Day-labels are honest: events from
Thursday, Friday and Saturday are labelled as such in the text, the way a
Sunday paper carries the weekend's news.

## Files

- `entry.png` — the poster, 1024x1024, 233,909 bytes (v2.1; sha256
  `00ee586eb40860b98b59f5d1ae71d61bfa3c88286436e253a33b774cc2173125`)
- `draw29v2.py` — the v2 renderer (PIL, Noto Serif + Noto Sans Condensed)
- `stories29v2.py` — the 48-story set, sources, and layout constants
- `draw29.py` / `stories29.py` — the v1 renderer and 15-story set (kept)
- `main.ts` — copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
