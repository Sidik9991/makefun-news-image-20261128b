# data.py — story data for the news-image-20261128 REFRESH (full-day).
# Written fresh in this session (29 Nov 2026 ~09:3x WIB) for the
# 20261128b refresh. Every number below is wire-verified; see
# RESEARCH.md / SOURCES.md. The module validates its own counts
# (stories, regions, fields, pictured) before any drawing happens.
from collections import Counter

DATE = "Saturday 28 November 2026"
DAY = "SATURDAY 28 NOVEMBER 2026"

# Regions (11) and their short labels used on the region bar.
REGIONS = ["Oceania", "East Asia", "South Asia", "SE Asia", "Europe",
           "Rus/Ukr", "Middle East", "Africa", "Latin America",
           "North America", "Global"]

# Each story: id, region, field, kicker, headline, deck, source,
# certainty tag, scene key, lat/lon (pictured stories only).
# certainty: OFFICIAL | CONFIRMED | REPORTED | CLAIM

LEADS = [
    dict(n=1, region="Oceania", field="Elections",
         kicker="AUSTRALIA — VICTORIA VOTES",
         head="Labor out after 12 years in Victoria landslide",
         deck="Wilson, 36, first woman to win the premiership at the "
              "polls; Carroll loses his own seat.",
         src="Reuters · ABC", cert="CONFIRMED", scene="ballot_aus",
         lat=-37.8, lon=145.0,
         banner="COALITION 49+ OF 88 · LABOR 54 → 5"),
    dict(n=2, region="East Asia", field="Elections",
         kicker="TAIWAN — LOCAL ELECTIONS",
         head="Taiwan votes: KMT holds the cities, nuclear wins",
         deck="Taipei: Chiang 53.7% beats Shen 45.7%; referendum "
              "passes, 7.43m yes; China sends 33 warplanes.",
         src="Central Election Commission · AP", cert="CONFIRMED",
         scene="taipei101", lat=25.0, lon=121.6,
         banner="KMT 11 · DPP 10 · TAIPEI 53.7–45.7 · NUCLEAR YES 62%"),
    dict(n=3, region="South Asia", field="Disaster",
         kicker="AFGHANISTAN — KUNAR",
         head="Blast beside Afghan school kills 10 children",
         deck="Mining explosives depot beside the school; officials "
              "blame negligence.",
         src="AP · Reuters", cert="CONFIRMED", scene="blast_school",
         lat=34.9, lon=71.2,
         banner="10 KILLED · 110 HURT — MOSTLY CHILDREN"),
]

PANELS = [
    dict(n=4, region="Rus/Ukr", field="Conflict",
         kicker="RUSSIA — DRONE WAR",
         head="Russia claims record drone night: 1,246 downed",
         deck="Claim unverified. Ukraine: 162 fired, 141 downed; "
              "9–10 killed.",
         src="Reuters · Ukrinform", cert="CLAIM", scene="drones",
         lat=55.8, lon=37.6),
    dict(n=5, region="SE Asia", field="Conflict",
         kicker="MYANMAR — MOE BYE",
         head="Myanmar jets kill 30 in a day",
         deck="Wedding strike: 21 dead, 5 children; market in "
              "Mrauk-U: 9 dead.",
         src="AFP · Al Jazeera", cert="REPORTED", scene="jet_strike",
         lat=19.8, lon=97.1),
    dict(n=6, region="North America", field="Quake",
         kicker="USA — LOS ANGELES",
         head="M5.0 quake shakes Los Angeles; no injuries",
         deck="9:30 a.m. off Manhattan Beach; 40+ aftershocks, "
              "largest M4.5.",
         src="USGS · AP", cert="OFFICIAL", scene="quake_city",
         lat=34.0, lon=-118.5),
    dict(n=7, region="Rus/Ukr", field="Quake",
         kicker="RUSSIA — KAMCHATKA",
         head="Deep M6.7 quake strikes Kamchatka",
         deck="13:15 UTC, 188 km deep; no damage, no tsunami.",
         src="USGS · EMSC", cert="OFFICIAL", scene="volcano",
         lat=53.7, lon=158.1),
    dict(n=8, region="Latin America", field="Sport",
         kicker="URUGUAY — LIBERTADORES",
         head="Palmeiras win Libertadores 1–0",
         deck="Sosa 52' in Montevideo; fourth title for the club.",
         src="FIFA · Flashscore", cert="CONFIRMED", scene="trophy",
         lat=-34.9, lon=-56.2),
    dict(n=9, region="North America", field="Business",
         kicker="USA — BLACK FRIDAY",
         head="Black Friday online spend hits $13.1bn",
         deck="Adobe: +11.1%, a record; AI traffic doubles.",
         src="Reuters · Adobe", cert="CONFIRMED", scene="shopping",
         lat=40.7, lon=-74.0),
    dict(n=10, region="Europe", field="Migration",
         kicker="GREECE — CRETE",
         head="About 1,000 migrants reach Crete in a day",
         deck="2 dead off Gavdos, 41 rescued; boats from Libya.",
         src="Reuters · AP", cert="CONFIRMED", scene="boat",
         lat=35.2, lon=25.2),
    dict(n=11, region="Middle East", field="Conflict",
         kicker="YEMEN — SAUDI ARABIA",
         head="Houthis and Saudis trade attacks",
         deck="Missile at Riyadh down; Sanaa strikes wound 15+; "
              "ship boarded.",
         src="Africanews · Middle East Eye", cert="REPORTED",
         scene="missile", lat=24.7, lon=46.7),
    dict(n=12, region="Latin America", field="Law",
         kicker="S. ATLANTIC — FALKLANDS",
         head="Tribunal rejects Argentina's Falklands bid",
         deck="ITLOS 18–3: no jurisdiction; Sea Lion oil project "
              "goes ahead.",
         src="BBC · CBS", cert="OFFICIAL", scene="scales",
         lat=-51.7, lon=-57.8),
    dict(n=13, region="Middle East", field="Politics",
         kicker="ISRAEL — UNITY OFFER",
         head="Netanyahu offers Eisenkot rotating premiership",
         deck="Two years each, Eisenkot first; he has not accepted "
              "the offer.",
         src="France 24 · ANSA", cert="REPORTED", scene="parliament",
         lat=31.8, lon=35.2),
    dict(n=14, region="Europe", field="Protest",
         kicker="GEORGIA — TBILISI",
         head="Tens of thousands rally in Tbilisi for EU",
         deck="Two years since talks froze; five parties face a ban.",
         src="AFP · Arab News", cert="REPORTED", scene="crowd",
         lat=41.7, lon=44.8),
    dict(n=15, region="Africa", field="Elections",
         kicker="ALGERIA — LOCAL VOTE",
         head="Algeria votes in local elections",
         deck="Turnout 34.52% for councils; 24 million voters.",
         src="APS · Anadolu", cert="OFFICIAL", scene="ballot_box",
         lat=36.8, lon=3.1),
]

# Digest: (text, source). One line each, source printed.
DIGEST = [
    ("Italy: Iranian-made drone killed 2 in Kuwait", "Al Jazeera"),
    ("Zelenskyy calls Trump–Putin friendship “strange”", "BBC"),
    ("El Niño floods hit Peru and Ecuador, 34 dead", "Al Jazeera"),
    ("IDF confirms Gaza clinic strike, 2 MSF guards dead", "France 24"),
    ("Estonia to close Russia border 1 Dec", "Euronews"),
    ("North Korea hackers launder $6.3bn crypto haul", "Japan Times"),
    ("US women reach 2027 World Cup, 8–0", "CBC"),
    ("South Africa buries Mlambo-Ngcuka, 71", "SAnews"),
    ("Shenzhou crews hand over Tiangong station", "Xinhua"),
    ("Russell takes Qatar GP pole, 1:21.695", "F1"),
    ("France marches draw 44,500", "Reuters"),
    ("Macy's 100th parade marches, 2 days late", "AP"),
    ("Zelenskyy: Libya ship strike not coordinated", "Reuters"),
    ("UK energy bills to rise 26% in January", "BBC Business"),
    ("Oil near $91 as Houthi attacks tighten supply", "OilPrice"),
    ("Baghdad moves to control Kurdish oil", "France 24"),
    ("Tirana student protests turn violent", "CBC"),
    ("North Korea and Russia agree joint projects", "Yonhap"),
    ("US blockade pushes Chinese refiners off Iranian oil", "BBC"),
    ("Chinese radar seen at Cambodia's Ream base", "SCMP"),
    ("Thousands protest power rates in Puerto Rico", "Al Jazeera"),
    ("Matildas beat Colombia 3–1, Catley's 150th", "ABC"),
    ("Bezzecchi wins Valencia MotoGP sprint", "Asharq"),
    ("Japan's births rise for first time in 11 years", "Japan Times"),
    ("Argentina bans gambling ads, 72 votes", "MercoPress"),
]

# Region assignment for every digest line (same order as DIGEST).
DIGEST_REGIONS = [
    "Middle East", "Rus/Ukr", "Latin America", "Middle East",
    "Europe", "East Asia", "North America", "Africa", "East Asia",
    "Middle East", "Europe", "North America", "Middle East",
    "Europe", "Global", "Middle East", "Europe", "East Asia",
    "Middle East", "SE Asia", "North America", "Oceania",
    "Europe", "East Asia", "Latin America",
]

# Field (beat) assignment for every digest line (same order).
DIGEST_FIELDS = [
    "Conflict", "Diplomacy", "Disaster", "Conflict", "Diplomacy",
    "Crime", "Sport", "Obituary", "Space", "Sport", "Protest",
    "Culture", "Diplomacy", "Energy", "Business", "Diplomacy",
    "Protest", "Diplomacy", "Diplomacy", "Military", "Protest",
    "Sport", "Sport", "Demographics", "Politics",
]

KPI = [("1,246", "drones claimed"),
       ("62%", "nuclear yes"),
       ("$13.1bn", "Black Friday"),
       ("M5.0", "LA quake"),
       ("M6.7", "Kamchatka"),
       ("49+ / 88", "Victoria")]

UTC_TIMELINE = [
    ("05:30", "Kunar blast"),
    ("08:00", "Taiwan polls shut"),
    ("09:00", "Victoria called"),
    ("13:15", "Kamchatka quake"),
    ("16:20", "Nuclear yes passes"),
    ("17:30", "LA quake"),
    ("20:00", "Libertadores final"),
]

DATE_CHECK = [
    ("Spain votes in snap election", "Sun 29 Nov"),
    ("Uganda launches mRNA Ebola trial", "Fri 27 Nov"),
    ("Peru helicopter found, 8 dead", "Fri 27 Nov"),
    ("S&P cuts France outlook", "Fri 27 Nov"),
    ("CENTCOM denies $2.5m Hormuz toll", "Fri 27 Nov"),
    ("Germany passes €556bn budget", "Fri 27 Nov"),
    ("Chinese shares +4.2% · Wall St +1.6%", "Fri 27 Nov"),
    ("EU budget summit ends without deal", "Fri 27 Nov"),
    ("Mackenzie guilty, 123 deaths", "Fri 27 Nov"),
    ("Canada upholds Bill 21", "Fri 27 Nov"),
    ("OpenAI countersues Apple", "Fri 27 Nov"),
    ("Mexico files DEA complaint", "Fri 27 Nov"),
    ("Norse Atlantic files for bankruptcy", "Fri 27 Nov"),
    ("Malinin world-record 114.81", "Fri 27 Nov"),
]

CERTAINTY_KEY = [
    ("OFFICIAL", "an authority's own word"),
    ("CONFIRMED", "2+ independent outlets"),
    ("REPORTED", "witnesses or one outlet"),
    ("CLAIM", "one side's word, unverified"),
]


def validate():
    """Assert every count the page prints. Raises on any mismatch."""
    assert len(LEADS) == 3, len(LEADS)
    assert len(PANELS) == 12, len(PANELS)
    assert len(DIGEST) == 25, len(DIGEST)
    assert len(DIGEST_REGIONS) == len(DIGEST)
    assert len(DIGEST_FIELDS) == len(DIGEST)
    total = len(LEADS) + len(PANELS) + len(DIGEST)
    assert total == 40, total
    pictured = LEADS + PANELS
    assert len(pictured) == 15, len(pictured)
    assert [s["n"] for s in pictured] == list(range(1, 16))
    # Regions: every story's region must be one of the 11, and all 11 used.
    counts = Counter()
    for s in LEADS + PANELS:
        counts[s["region"]] += 1
    for r in DIGEST_REGIONS:
        counts[r] += 1
    assert set(counts) <= set(REGIONS), set(counts) - set(REGIONS)
    assert len(counts) == 11, sorted(counts)
    assert sum(counts.values()) == 40
    # Fields: distinct beats across all 40 stories.
    fields = {s["field"] for s in LEADS + PANELS} | set(DIGEST_FIELDS)
    assert len(KPI) == 6 and len(UTC_TIMELINE) == 7
    assert len(DATE_CHECK) == 14
    return counts, fields, total


if __name__ == "__main__":
    counts, fields, total = validate()
    print("total", total, "| regions", len(counts), dict(counts))
    print("fields", len(fields), sorted(fields))
    print("pictured", 15, "| KPI", len(KPI), "| UTC", len(UTC_TIMELINE))
