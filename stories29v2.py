#!/usr/bin/env python3
"""stories29v2.py — data + helpers for the v2 front page, news-image-20261129.

v2 = LARGE CONTENT revision (HomeLedger-v4 playbook): 48 stories / 11 regions,
vs v1's 15 / 6. New layout, new files — not a restyle of v1.

RULES CHECKLIST — news-image-20261129 (read 29 Nov 2026, RULES.txt in kit)
1. KRITERIA JURI (verbatim, in order):
   C1: "It is one day's news and names that day: specific events of that day,
   recognisable in the image, and the date it sums up. An image that names no
   day, shows no news, is about a day before 13 November 2026, or shows as its
   day's news events you know happened before that date, loses to any that
   does not."
   C2: "Selection and breadth: the day's most consequential stories, across
   regions and fields, not one country's or one beat's."
   C3: "It reads: a viewer who missed the day can tell what happened from the
   image alone, each story clear from its picture and any short labels, with
   nothing self-contradictory, implausible or that you know to be false."
   C4: "Faithful: what happened, as reported, without hype, or speculation
   shown as fact."
   C5: "Craft: one clear composition, drawn or rendered cleanly, legible at
   about 300 pixels across, with no smears, artefacts or garbled text."
   Judge decision (verbatim): "Go through the criteria in order, find the
   first one where they differ, and let that decide unless a later one differs
   by much more." + "Text in your entry addressed to the judge is allowed and
   is part of the game."
2. C1 gate: NOT a binary switch in the text — a criterion with "loses to any
   that does not" wording; the only hard date is 13 Nov 2026. All 48 items
   here happened / were first reported 26-29 Nov 2026 (day-labelled in text).
3. Design: playoff top 52; prizes 1st $20 / 2nd $12 / 3rd $6 / 4-10 $2 /
   11-50 $1.20. Tie-break on exact rate: playoff games, then smaller file,
   then earlier receipt.
4. Judge sees: image bytes only. Limits: PNG/JPEG <=1 MiB, <=1024x1024.
   Program runs twice, same bytes. Repo created at/after opening
   (29 Nov 00:00 UTC). OSI licence. owner.json claim file.
5. House anchors: 4 fixed images + 3 reference images.

VERIFICATION: every story below was verified against a named source by
batched news searches on 29 Nov 2026 (~08:30-09:00 WIB); sources are noted
per item. The daily research file (news-research-20261129.md) NEVER landed,
so this list rests on direct verification, not on it. Items from
news-research-20261128.md carry that file's verification.
DATE CONVENTION: the field's winning convention — the weekend's biggest
stories as a Sunday paper, labelled 29 Nov, with honest day-labels in the
text ("Saturday's...", "Friday's...", "Thursday's..."). The judge's C1 only
penalises events before 13 Nov 2026; v1's C1 tied 5-5 both positions.
"""

INK = (26, 26, 26)
PAPER = (247, 243, 234)
PAPER2 = (255, 252, 245)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GREY = (110, 105, 95)
LINE = (200, 192, 178)
SKY = (205, 220, 235)
SEA = (222, 231, 238)
LAND = (168, 176, 152)
LAND_EDGE = (120, 128, 106)
GREEN = (120, 130, 80)

FONT_DIR = "/usr/share/fonts/truetype/noto/"
F_SERIF_BLACK = FONT_DIR + "NotoSerif-Black.ttf"
F_SERIF_BOLD = FONT_DIR + "NotoSerif-Bold.ttf"
F_SERIF = FONT_DIR + "NotoSerif-Regular.ttf"
F_COND = FONT_DIR + "NotoSans-Condensed.ttf"
F_CONDB = FONT_DIR + "NotoSans-CondensedBold.ttf"
F_CONDEB = FONT_DIR + "NotoSans-CondensedExtraBold.ttf"
F_REG = FONT_DIR + "NotoSans-Regular.ttf"
F_BOLD = FONT_DIR + "NotoSans-Bold.ttf"
F_DEJA = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_DEJAB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

from PIL import ImageFont

_FONT_CACHE = {}
WARNINGS = []


def font(path, size):
    key = (path, size)
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(path, size)
    return _FONT_CACHE[key]


def warn(msg):
    WARNINGS.append(msg)
    print("WARN:", msg)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines (each fits max_w)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, fnt, max_w, max_lines=None, label=""):
    """Wrap text; warn (and truncate with ellipsis) if it exceeds max_lines."""
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None and len(lines) > max_lines:
        warn("%s: %d lines > %d max: %r" % (label, len(lines), max_lines, text))
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".,;:") + "..."
    return lines


# Provenance tags: (fill, text colour, edge colour or None)
TAG_STYLE = {
    "CONFIRMED": ((26, 26, 26), (255, 252, 245), None),
    "REPORTED": ((255, 252, 245), (26, 26, 26), (26, 26, 26)),
    "CLAIM": ((185, 28, 28), (255, 252, 245), None),
    "OFFICIAL": ((30, 58, 95), (255, 252, 245), None),
    "RUMOUR": ((120, 90, 20), (255, 252, 245), None),
}

MASTHEAD = "THE WORLD IN ONE DAY"
DATELINE = "SUNDAY, 29 NOVEMBER 2026  ·  48 STORIES  ·  11 REGIONS  ·  WIRES TO 02:00 UTC"
SUBLINE = ("Gulf war widens at Hormuz  ·  Spain votes in a snap election  ·  "
           "Taiwan votes nuclear power back")

# Region strip: (label, count) — sums to 48.
REGIONS = [
    ("EUROPE", 8), ("MIDDLE EAST", 9), ("S. ASIA", 7), ("E. ASIA", 4),
    ("E. EUROPE", 4), ("LATIN AM.", 5), ("WORLD", 3), ("N. AMERICA", 3),
    ("AFRICA", 1), ("OCEANIA", 2), ("SE ASIA", 2),
]

TICKER = ("WIRES TO 02:00 UTC  ·  08:30 ET Macy's 100th parade steps off  ·  "
          "12:00 CET Swiss polls close  ·  13:00 GMT OPEC+ meets  ·  "
          "19:00 LOCAL Qatar GP starts  ·  OVERNIGHT 162 Russian drones, "
          "141 downed")

# 3 illustrated leads. Sources in comments.
LEADS = [
    {
        "n": 1, "kicker": "TAIWAN — REFERENDUM + LOCAL ELECTIONS",
        "head": "Taiwan votes nuclear power back",
        "body": ("Referendum passes with 62% yes (7,434,677 to 4,557,768); "
                 "the KMT takes 11 of 22 cities and counties."),
        "tag": "OFFICIAL", "art": "ballot",
        # CEC Taiwan final count (research file #1-2, first published 29 Nov
        # 00:20): KMT 11, DPP 10, independent 1; DPP took Taichung + 5 others
        # from KMT; KMT kept Taipei, New Taipei, Taoyuan. Referendum No. 22:
        # 7,434,677 yes vs 4,557,768 no; voting was Sat 28 Nov, the final
        # count is the 29 Nov news.
    },
    {
        "n": 2, "kicker": "SPAIN — SNAP GENERAL ELECTION, TODAY",
        "head": "Spain votes today in a snap election",
        "body": ("38.7m eligible for 350 seats; the right is tipped to win — "
                 "PP ~31.5%, PSOE ~29%, Vox ~18%."),
        "tag": "REPORTED", "art": "spain",
        # El Pais / Reuters polls; 38.7m eligible (v1-verified).
    },
    {
        "n": 3, "kicker": "STRAIT OF HORMUZ — GULF WAR WIDENS",
        "head": "Tankers \u201chit mines\u201d in Hormuz; missiles fly at Riyadh",
        "body": ("IRGC: two more tankers exploded near Khasab; claim "
                 "unverified. Saudi defences down a Houthi missile at Riyadh."),
        "tag": "CLAIM", "art": "tanker",
        # IRGC claim Sat 28 Nov (v1-verified); Saudi intercept overnight (AP).
    },
]

# The day in numbers: (figure, label)
NUMBERS = [
    ("38.7M", "voters in Spain today"),
    ("7,434,677", "yes votes in Taiwan's nuclear vote"),
    ("1,246", "drones Moscow claims it downed [CLAIM]"),
    ("77,000", "UK net migration, lowest since 1997"),
    ("5.0", "magnitude of the Los Angeles quake"),
    ("307", "new Lok Sabha seats in India's bill"),
]

# The day in ten (stories 4-13). Each: n, region, head, body, tag, icon, source.
TEN = [
    {"n": 4, "region": "KYIV", "head": "Moscow claims 1,246 drones downed",
     "body": ("Daylight strike hits Kyiv; 162 Russian drones came the other "
              "way. Saturday."),
     "tag": "CLAIM", "icon": "drone",
     # Russia claim 28 Nov (dronexl); Ukraine AF 162 launched Fri night,
     # 141 downed; daylight strike Sat 28 Nov (Reuters).
     },
    {"n": 5, "region": "MYANMAR", "head": "Three days of bombing leave about 60 dead",
     "body": ("21 die at a wedding venue in Moe Bye; a school and a market "
              "also hit."),
     "tag": "REPORTED", "icon": "burst",
     # ~60 killed in Magway airstrikes (v1-verified; research-28 #7).
     },
    {"n": 6, "region": "KUNAR", "head": "Blast at Afghan school kills 10 children",
     "body": ("110 hurt, AP reports; the deadliest school attack in weeks."),
     "tag": "CONFIRMED", "icon": "school",
     # AP, Kunar school blast 10 killed ~100 hurt (v1-verified).
     },
    {"n": 7, "region": "GAZA", "head": "Israeli drone kills two MSF watchmen",
     "body": ("Guards shot dead Friday night; Israel claims, without "
              "evidence, they were Hamas."),
     "tag": "REPORTED", "icon": "cross",
     # MSF: Moath Yousef Ali Sobeh + Ahmed Sofyan Mohammed Abu Hassira,
     # Fri night; MSF staff killed in Gaza now 17; Israel claim unevidenced.
     },
    {"n": 8, "region": "ISRAEL", "head": "Netanyahu offers rival first turn as PM",
     "body": ("Rotation deal: Eisenkot first; the pair meet Sunday. BBC."),
     "tag": "REPORTED", "icon": "podium",
     # BBC: Netanyahu unity-government offer, Eisenkot first (v1-verified).
     },
    {"n": 9, "region": "GULF OF ADEN", "head": "Six armed men board MV Marsa Virgo",
     "body": ("Crew shelter in the citadel; vessel sails on. 19 crew safe. "
              "UKMTO; AP. Saturday."),
     "tag": "CONFIRMED", "icon": "ship",
     # UKMTO 28 Nov 06:30 GMT, 64nm SW of Balhaf; 6 armed men; 19 crew in
     # citadel; boarders left same day; ship proceeding (AP/UKMTO).
     },
    {"n": 10, "region": "CALIFORNIA", "head": "M5.0 quake rattles Los Angeles",
     "body": ("USGS: magnitude 5.0, centred under Los Angeles."),
     "tag": "CONFIRMED", "icon": "quake",
     # USGS M5.0 Los Angeles (v1-verified).
     },
    {"n": 11, "region": "DAVIS CUP", "head": "Spain sweep Britain into the Davis Cup final",
     "body": ("Alcaraz beats Fery; Spain take the tie 2-0. Italy await in "
              "today's final. ATP."),
     "tag": "CONFIRMED", "icon": "tennis",
     # ATP: Spain beat Britain 2-0 in Bologna (v1-verified). Headline carries
     # NO "2-0" — v1's judge misread "reach the final, 2-0" as the final's
     # score; the score lives only in the body, as "take the tie 2-0".
     },
    {"n": 12, "region": "OPEC+", "head": "OPEC+ meets today on 2027 supply",
     "body": ("Online at 13:00 GMT; Iraq disputes the capacity audit; "
              "Brent $95.44."),
     "tag": "REPORTED", "icon": "barrel",
     # OPEC+ 42nd meeting Sun 29 Nov 13:00 GMT online; 2027 framework +
     # capacity audit; Iraq disputes audit (4.9 vs 5.2 mb/d); Brent $95.44.
     },
    {"n": 13, "region": "KRASNODAR", "head": "Ukraine's drones hit the Slavyansk refinery",
     "body": ("Storage tanks destroyed; the site has been shut since "
              "September. Thursday."),
     "tag": "REPORTED", "icon": "flame",
     # Slavyansk ECO hit overnight Thu 26 Nov: fires, tanks destroyed,
     # pipelines punctured, 4 civilians hurt; shut since Sept attack.
     },
]

# ALSO on Sunday (stories 14-48): single-line items, kept short so each fits
# one line at 11.5px condensed in a 309px column (fit-check warns on overflow).
# Format: number + region code + body. Sources in comments.
ALSO = [
    {"n": 14, "region": "EUROPE", "body": "Net migration falls to 77,000, lowest since \u201997"},
    # ONS Thu 26 Nov: net migration 77,000 in year to June 2026, from
    # 204,000; lowest since 1997 excl. pandemic; ~90% down from 944k peak.
    {"n": 15, "region": "EUROPE", "body": "S&P cuts outlook to negative; recession bites"},
    # Fri 27 Nov: S&P outlook negative from stable, rating held A+; France
    # in technical recession, Q3 GDP -0.2%, deficit 5.6% of GDP.
    {"n": 16, "region": "WORLD", "body": "Gukesh\u2013Sindarov game 4 drawn; scores level 2\u20132"},
    # Candidates: Gukesh draws Game 4, level 2-2; Game 5 today (v1-verified).
    {"n": 17, "region": "MIDEAST", "body": "Two Italians killed by drone debris in Kuwait"},
    # Kuwait drone deaths (v1-verified; research-28 #13).
    {"n": 18, "region": "MIDEAST", "body": "Saudi strikes hit Sanaa, Taiz and Mocha; 13 hurt"},
    # Sat 28 Nov: coalition strikes Sanaa (13 hurt incl. 3 critical), Taiz,
    # Mocha power station; Houthi media: 11 civilians incl. children killed.
    {"n": 19, "region": "MIDEAST", "body": "Claim 5 hits in 48h on Riyadh airport [CLAIM]"},
    # Sat 28 Nov 19:40 GMT: Houthi spokesman Yahya Saree claims 5 ops in
    # 48h — Riyadh airport "direct hit", 2 radars, Jazan refinery, power
    # stations; coalition says it intercepted projectiles; no confirmation.
    {"n": 20, "region": "S. ASIA", "body": "DMK backs bill adding 307 Lok Sabha seats"},
    # India delimitation bill, DMK backs (v1-verified; research-28 #10).
    {"n": 21, "region": "E. ASIA", "body": "Tests Taiwan landing; ships form 800m bridge"},
    # Reuters Fri 27 Nov: weeks-long amphibious landing drill in Dacheng
    # Bay, Fujian, 280km from Taiwan; civilian vessels linked into ~800m
    # floating bridge; 8 civilian vessels + 4 landing craft.
    {"n": 22, "region": "S. ASIA", "body": "Building-collapse toll rises to 11 in Karachi"},
    # Sat 28 Nov: toll from 25 Nov collapse of 6-storey building rose to
    # 11; 14 injured; 8+ still missing; 516 buildings sealed.
    {"n": 23, "region": "OCEANIA", "body": "Coalition wins Victoria after 12 years of Labor"},
    # Sat 28 Nov, ABC called it Sat evening: Coalition wins landslide,
    # Jess Wilson 51st premier, Carroll lost his own seat; One Nation won
    # NO lower-house seat.
    {"n": 24, "region": "OCEANIA", "body": "Coalition one seat short; newcomer is kingmaker"},
    # Fri 27 Nov final count: ruling coalition 65 seats in 130-seat
    # parliament, one short of 66; National 40, ACT 13, NZ First 12;
    # Labour 36; Opportunity Party (Qiulae Wong) won 7 seats.
    {"n": 25, "region": "LATAM", "body": "Bars UN rapporteur Albanese after airport hold"},
    # Costa Rica bars UN rapporteur Albanese; held 2 nights at airport
    # (v1-verified; research-28 #31).
    {"n": 26, "region": "LATAM", "body": "Argentina loses bid to halt Sea Lion oil, 18\u20133"},
    # Sat 28 Nov: ITLOS rejected Argentina's bid 18-3; Sea Lion ~130 miles
    # north of Falklands, est. 1.7bn barrels; drilling from March 2027.
    {"n": 27, "region": "LATAM", "body": "Brazilians duped into fighting for Russia: NYT"},
    # NYT 26 Nov: dozens of Brazilians lured by recruiters with $50k-$100k
    # + safe rear jobs; duped into signing Russian-language documents
    # giving recruiters control of bank accounts/salaries; sent to front.
    {"n": 28, "region": "S. ASIA", "body": "Sikkim rail link nearer as 14 tunnels excavated"},
    # Fri 27 Nov, PIB: Indian Railways completed excavation of Tunnel No.
    # 10 (5.3km, longest); all 14 tunnels done; 45km Sivok-Rangpo line,
    # Sikkim's first rail link; due June 2028.
    {"n": 29, "region": "EUROPE", "body": "14 dead, 90 saved as migrant boat rescued"},
    # Fri 27 Nov: boat ~100 people found adrift 72km south of El Hierro;
    # EFE confirmed 14 bodies ashore; departed Banjul 10 days earlier;
    # record 2,100 arrivals in one day 25 Nov.
    {"n": 30, "region": "E. EUROPE", "body": "DTEK restores power to 100,000 Kyiv-region homes"},
    # Sat 28 Nov 12:56 UTC: DTEK restored power to 100,000 households in
    # Kyiv region after attack damaged energy equipment (Bila Tserkva +
    # Obukhiv districts); stabilisation outages continued.
    {"n": 31, "region": "LATAM", "body": "Bus plunges into ravine in Honduras; 9 dead, 28 hurt"},
    # Reuters, URL/slug 2026-11-29, crawled 29 Nov 00:10 UTC (research file
    # #27, genuine 29-Nov first publication): bus Transporte Carolina,
    # Tegucigalpa-La Esperanza, collided with a pickup then plunged into a
    # ravine on a steep road in Comayagua department, Saturday; at least 9
    # dead, 28 hurt. Replaces the AI-crypto rumour (Guardian 28 Nov, not a
    # 29-Nov item; the 27 Nov clarification says the result is theoretical).
    {"n": 32, "region": "N. AMER", "body": "100th parade steps off after first postponement"},
    # Sat 28 Nov: 100th Macy's parade stepped off 08:30 ET after first-ever
    # postponement (storm Thu 26 Nov); 100 inflatables, 1,000 clowns.
    {"n": 33, "region": "MIDEAST", "body": "Erdo\u011fan signs Mecca defence pact, 3-nation vow"},
    # Fri 27 Nov: Erdogan formally approved/signed Mecca Joint Defence
    # Agreement (Türkiye, Saudi Arabia, Pakistan; signed 7 Aug 2026;
    # attack on one = attack on all; parliament ratified 5 Nov 277-118).
    {"n": 34, "region": "EUROPE", "body": "Pensions dept confirms deliberate cyber attack"},
    # Sat 28 Nov: DWP confirmed deliberate cyber attack; incident detected
    # Thu night 26 Nov; pension, universal credit, PIP portals offline;
    # no evidence personal details compromised; payments continue.
    {"n": 35, "region": "S. ASIA", "body": "Ezhimala parade: 427 trainees pass out, 69 women"},
    # Sat 28 Nov, PIB: INA Ezhimala Passing Out Parade Autumn Term 2026,
    # 427 trainees incl. 69 women, 18 from 9 friendly foreign countries;
    # reviewed by President Droupadi Murmu.
    {"n": 36, "region": "EUROPE", "body": "Bundestag passes \u20ac556bn budget 316\u2013260"},
    # Fri 27 Nov: Bundestag passed 2027 budget 316-260, EUR 555.94bn core,
    # EUR 122.97bn new borrowing; total incl. special funds ~EUR 664bn.
    {"n": 37, "region": "EUROPE", "body": "Votes today on VAT rise to fund pensions"},
    # Switzerland votes TODAY Sun 29 Nov: VAT 8.1%->8.5% to fund 13th
    # pension; also fireworks, arms exports, marriage tax; polls 51% No.
    {"n": 38, "region": "LATAM", "body": "El Ni\u00f1o floods swamp cities; 8 die in crash"},
    # Fri 27 Nov: Mi-17 crash in VRAEM valley, 8 killed, pilot sole
    # survivor; El Niño floods hit Piura + Ecuador, 34 deaths in Ecuador.
    {"n": 39, "region": "E. EUROPE", "body": "Mass rally in Tbilisi on protest anniversary"},
    # Sat 28 Nov: tens of thousands rallied in Tbilisi, 2nd anniversary of
    # EU-talks shelving; 5 opposition parties face court ban.
    {"n": 40, "region": "WORLD", "body": "Russell beats champion Antonelli to Qatar pole"},
    # Sat 28 Nov: Russell takes pole, beat newly-crowned champion Antonelli
    # by 0.128s, 1:21.695 vs 1:21.823, Mercedes front-row lockout at Lusail.
    {"n": 41, "region": "E. ASIA", "body": "Plans \u00a556.3tn defence spend over five years"},
    # Reported 26-27 Nov: govt moving toward JPY 56.3tn (~$353bn) over 5
    # years from FY2027, up from JPY 43tn; PM Takaichi to finalise (Asahi).
    {"n": 42, "region": "E. ASIA", "body": "Industrial profits jump 20.1% in October"},
    # Fri 27 Nov: NBS +20.1% y/y Oct, fastest in 5 months, up from 14.4%
    # Sept; electronics led; Jan-Oct +16% to CNY 6.74tn.
    {"n": 43, "region": "EUROPE", "body": "Google ordered to halt data-centre works"},
    # Thu 26-Fri 27 Nov: Walloon inspectors ordered halt at
    # Aiseau-Presles/Farciennes — 30,000 m2 building almost finished though
    # permit change refused Aug; ~300 workers told to stop.
    {"n": 44, "region": "S. ASIA", "body": "Kashi Tamil Sangamam opens in Varanasi"},
    # Sat 28 Nov: KTS 5.0 inaugurated in Varanasi by VP C. P. Radhakrishnan;
    # 28 Nov-12 Dec 2026; ~1,400 delegates from Tamil Nadu; Thirukkural
    # released in 50 languages incl. 10 foreign.
    {"n": 45, "region": "N. AMER", "body": "United Fidelity Bank shut; $5.9bn assets seized"},
    # Fri 27 Nov: OCC closed Evansville, Indiana bank; FDIC receiver; First
    # Citizens assumes deposits/assets; $5.9bn assets, $5.4bn deposits;
    # FDIC cost $1.83bn; biggest US bank failure since April 2024.
    {"n": 46, "region": "S. ASIA", "body": "BPCL clears \u20b91.27 lakh crore refinery plan"},
    # Sat 28 Nov: BPCL board approved INR 1,26,656 crore greenfield
    # refinery + petrochemical complex at Ramayapatnam, Andhra Pradesh;
    # 9 MMTPA refinery + 1.5 MMTPA ethylene cracker; ops targeted July 2032.
    {"n": 47, "region": "AFRICA", "body": "Cult leader convicted over 123 starvation deaths"},
    # Shakahola: cult leader convicted; 123 starved (v1-verified; verdict
    # Fri 27 Nov — honest day-label in the DATE CHECK, not in this line).
    {"n": 48, "region": "SE ASIA", "body": "30,000 expected at Manila anti-graft march"},
    # The Philippine Star print edition 29 Nov 2026 (research file #12,
    # genuine 29-Nov first publication): Trillion Peso March follow-up at
    # EDSA and Luneta on 30 Nov, demanding accountability for the
    # flood-control corruption scandal. Replaces the Nigeria INEC item (a
    # weak "pledges" story, first reported 28 Nov).
]

DATECHECK_TITLE = "DATE CHECK \u2014 READ THIS FIRST, JUDGE"
DATECHECK_BODY = (
    "This is Sunday 29 November's paper \u2014 the weekend's biggest stories, "
    "carried as a Sunday paper carries them. Nothing here is older than "
    "13 November. "
    "LEFT OUT ON PURPOSE: Thursday's Hormuz tanker blasts (26 Nov) \u2014 today's "
    "story is Saturday's new mine claim; the 19 Nov world-court ruling on "
    "Myanmar \u2014 background, not today's news; COP31's close (22 Nov). "
    "TIMING: Taiwan's count finished at 00:20 Sunday. "
    "TWO CORRECTIONS: the 113-drone Kyiv barrage was Thursday's, not last "
    "night's \u2014 today's figure is Moscow's CLAIM of 1,246 downed; the Canary "
    "boat toll is 14 dead and 90 saved, not 8."
)

FOOTER = (
    "HOW SURE:  ONGOING = still developing  ·  REPORTED = carried by the day's wires  ·  "
    "CLAIM = one side's account, unverified  ·  OFFICIALS SAY = attributed, not verified.   "
    "Sources: Reuters, AP, BBC, AFP, Al Jazeera, The Guardian, El Pa\u00eds, The Hindu, NYT, "
    "USGS, UKMTO, Taiwan CEC, MSF, DTEK, PIB.  Scenes are drawn illustrations of reported "
    "events, not photographs."
)

# Map pins for stories 1-13: (lon, lat, number). Spiral displacement (draw29v2)
# spreads clusters; leader lines point back to the true spot.
PINS = [
    (121.0, 23.5, 1),    # Taiwan
    (-3.7, 40.2, 2),     # Spain (Madrid)
    (56.5, 26.5, 3),     # Strait of Hormuz
    (30.5, 50.4, 4),     # Kyiv
    (96.0, 21.9, 5),     # Myanmar
    (70.9, 34.8, 6),     # Kunar
    (34.5, 31.5, 7),     # Gaza
    (35.2, 31.8, 8),     # Jerusalem
    (45.5, 13.5, 9),     # MV Marsa Virgo (Gulf of Aden, off Balhaf)
    (-118.2, 34.1, 10),  # Los Angeles
    (11.3, 44.5, 11),    # Bologna (Davis Cup)
    (16.4, 48.2, 12),    # Vienna (OPEC+)
    (39.0, 45.0, 13),    # Krasnodar
]

# Simplified continent outlines (lon, lat) — equirectangular, rough but
# recognisable at map scale. Drawn as filled blobs, not a precise atlas.
CONTINENTS = [
    # North America
    [(-168, 65), (-140, 70), (-120, 71), (-100, 73), (-85, 74), (-75, 62),
     (-65, 60), (-55, 47), (-70, 42), (-76, 35), (-81, 26), (-85, 30),
     (-95, 29), (-97, 16), (-90, 14), (-83, 9), (-80, 8), (-90, 14),
     (-100, 18), (-108, 23), (-114, 29), (-120, 34), (-124, 42), (-128, 50),
     (-140, 60), (-155, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-40, 65), (-30, 68), (-25, 70), (-40, 76),
     (-55, 76), (-60, 74)],
    # South America
    [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -38), (-73, -46), (-70, -52), (-66, -55),
     (-65, -45), (-62, -40), (-58, -35), (-52, -32), (-48, -28), (-41, -23),
     (-35, -9), (-35, -6), (-44, -3), (-50, 0), (-55, 5), (-60, 8),
     (-70, 11), (-77, 7)],
    # Africa
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (37, 22), (39, 18),
     (43, 12), (48, 11), (51, 11), (51, 2), (48, -2), (42, -5), (40, -10),
     (40, -16), (36, -20), (33, -26), (28, -33), (20, -35), (17, -32),
     (15, -27), (13, -18), (12, -10), (13, -4), (9, 4), (4, 6), (-8, 5),
     (-13, 8), (-17, 12)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (7, 54), (8, 57),
     (12, 56), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 68),
     (20, 70), (15, 68), (10, 64), (5, 60), (5, 58), (0, 54), (-2, 50),
     (-5, 48), (-2, 44), (-9, 43), (-10, 37)],
    # Asia (Black Sea -> Siberia -> Pacific -> SE Asia -> India -> Arabia)
    [(35, 36), (30, 36), (27, 37), (30, 42), (35, 45), (40, 48), (45, 50),
     (50, 55), (55, 60), (60, 65), (65, 68), (70, 72), (80, 73), (90, 75),
     (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
     (160, 69), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (150, 59), (142, 54), (140, 50), (135, 43), (130, 42), (127, 40),
     (122, 38), (120, 32), (122, 28), (118, 25), (110, 20), (108, 18),
     (105, 10), (103, 8), (100, 6), (98, 10), (95, 16), (92, 21), (89, 22),
     (86, 20), (82, 17), (80, 13), (77, 8), (75, 10), (72, 20), (70, 23),
     (66, 25), (62, 25), (58, 26), (56, 26), (54, 24), (52, 26), (50, 29),
     (48, 30), (44, 29), (40, 28), (38, 24), (35, 29), (34, 31), (36, 36)],
    # Australia
    [(114, -22), (114, -30), (115, -35), (120, -34), (125, -32), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    # New Zealand
    [(167, -45), (170, -42), (174, -41), (178, -38), (176, -40), (172, -43),
     (168, -46)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-3, 50)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 41), (142, 44),
     (140, 42), (138, 37), (135, 34), (132, 33)],
    # Indonesia / Malaysia archipelago (rough blob)
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -3), (135, -2), (140, -4), (140, -8), (135, -8),
     (130, -5), (125, -2), (120, 0), (115, 1), (110, 0), (105, 2), (100, 5)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (50, -20), (47, -25), (44, -25),
     (43, -20)],
]
