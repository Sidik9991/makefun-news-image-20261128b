# The World in One Day — Saturday 28 November 2026 (full-day refresh)

A one-image broadsheet of the world's news of **Saturday 28 November
2026** — 40 dated stories, 11 regions, 18 fields, 15 pictured, every
one date-checked. This is the full-day refresh of the morning edition:
seven stories the morning page missed (the Los Angeles M5.0 quake,
the deep Kamchatka M6.7, the Libertadores final, Black Friday's
$13.1bn, the Crete rescues, the Tbilisi rally, Algeria's vote), the
Myanmar toll updated to the confirmed 21 dead, and the morning
edition's duplicated lead scene fixed. The page was drawn
deterministically with Python + PIL by `draw.py` from the validated
story data in `data.py` and is committed here as `entry.png`
(1024×1024, under 1 MiB). The graded entrypoint is `main.ts` — Node
standard library only — which checks the committed PNG against the
file rules (signature, closing IEND chunk, size and dimension caps)
and copies it byte-for-byte to `/output/entry.png`. An entry for the
make.fun bounty **news-image-20261128**.

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Sidik9991/makefun-news-image-20261128b/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Sidik9991/makefun-news-image-20261128b/reward.svg)](https://make.fun/bounty/news-image-20261128)

Bounty page: https://make.fun/bounty/news-image-20261128

## What's on the page

- Giant serif masthead: **SATURDAY 28 NOVEMBER 2026**, red sub-headline
  naming the three leads, a counted region bar (11 regions), and a
  UTC timeline strip of seven moments (Kunar blast 05:30, Taiwan
  polls shut 08:00, Victoria called 09:00, Kamchatka quake 13:15,
  nuclear yes passes 16:20, LA quake 17:30, Libertadores final
  20:00).
- **Three big pictured leads**, each with its own scene art and a
  key-number banner: Labor out after 12 years in a Victoria
  landslide (Coalition 49+ of 88, Labor 54 → 5); Taiwan votes — KMT
  holds the cities (Taipei 53.7–45.7) and the nuclear referendum
  passes (7.43m yes, 62%); a blast beside an Afghan school kills 10
  children (110 hurt).
- **THE DAY IN NUMBERS** — six checkable numbers: 1,246 drones
  claimed · 62% nuclear yes · $13.1bn Black Friday · M5.0 LA quake ·
  M6.7 Kamchatka · 49+ of 88 Victoria.
- **Twelve small pictured panels** — Russia's claimed record drone
  night (1,246, labelled CLAIM); Myanmar jets kill 30 in a day
  (wedding 21 dead, market 9); the M5.0 Los Angeles quake; the deep
  M6.7 Kamchatka quake; Palmeiras win the Libertadores 1–0; Black
  Friday online spend hits $13.1bn; about 1,000 migrants reach Crete
  in a day; Houthi–Saudi attacks; the Falklands tribunal (ITLOS
  18–3); Netanyahu's rotating-premiership offer; tens of thousands
  rally in Tbilisi for the EU; Algeria votes in local elections.
- A numbered pin map (15 pins, min distance audited ≥ 18 px), a
  25-line digest with a source printed on every line, and a DATE
  CHECK strip naming 14 stories left out because they belong to
  Friday 27 November (or, for Spain's election, to Sunday 29
  November) — including the Uganda Ebola trial and the Peru
  helicopter, both Friday news.
- Certainty tags on every pictured story (OFFICIAL / CONFIRMED /
  REPORTED / CLAIM), with the key printed once in the footer.

## How it was built

- `RESEARCH.md` / `SOURCES.md` — every lead verified from two
  independent sources; every panel and digest line carries its source.
- `data.py` — all 40 stories, pins, KPI numbers, timeline and
  DATE CHECK items, with assertions (counts, regions, fields) that
  run before any drawing.
- `draw.py` — fresh atlas renderer written in this session. Hard
  audit gate: the build FAILS instead of truncating — any text that
  cannot fit its box after shrinking to its floor, any pin pair
  closer than 18 px, or a PNG over 1 MiB raises. Final render: AUDIT
  CLEAN, zero defects.
- `main.ts` — Node stdlib only; validates and copies `entry.png`.
  Tested three times (two output dirs, one from another working
  directory): all outputs byte-identical (sha256
  `4caaadab64de129eba04b33fbaeae06c3fceae401ff7c1ef10f10994d486cd1b`).
