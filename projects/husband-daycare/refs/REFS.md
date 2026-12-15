# Craft references for the Hamburg "husband daycare" (Männergarten) Short (measured 2026-12-13, 10:34pm–10:55pm)

These are craft refs only: pacing, structure, camera, sound, captions and grade. None of them is about husbands, pubs, Germany
or daycare. Never copy a topic or a shot from them.

**Reuse.** Round 1 (`.context/odd-business/refs/`) measured 6 core refs for the night villain-hitting video. Their saved
measurements were copied (not re-measured) into `refs/measure/<name>/` (without `sep/`, `frames6/`, `audio44.wav`).
Round 1's REFS.md, summary, still checks and boards are in `refs/round1/`. Three NEW daytime / people-in-a-room refs were
downloaded and measured here.

Every number below comes from saved files:
- per ref, `refs/measure/<name>/`: `metrics.json`, `loud.txt`, `cuts.txt`, `words.json`, `transcript.txt`, `sheet.jpg`,
  `motion.csv` (measure.sh); `measured.json` (measure2.py: demucs voice/bed split, Vision OCR, colour);
  `acts.json` + `stills/` (`refs/tools/acts.py`: voice on/tail from the vocal stem, per-act colour at 4 fps, per-act SFX, loop)
- `refs/summary.json`, `refs/summary_median_core6.json`, `refs/summary_median_new3_all9.json` (from `refs/tools/summary.py`;
  printout `refs/summary_print.txt`)
- `refs/stills_measure_still.txt` (gates/measure_still.py on each new act-midpoint still)
- boards: `refs/board/act_stills_new3.jpg`, `refs/board/cap_carts.png`, `refs/board/cap_goldstar.png`; peeks of all 6
  downloaded candidates in `refs/peek/`
Reveal phrases are our picks; their times are Parakeet word onsets (words.json). Shot/setting descriptions are from a visual
check of `sheet.jpg` and the boards.

Download: `--extractor-args youtube:player_client=android_vr -f 137+140` (1080x1920) worked for all 6 new downloads.

## PRIMARY (for the side-by-side)
**How Actors Made Shopping Carts Popular** (33M), `refs/videos/carts_pjuluvda0NU.mp4`
(`<REPO>/.context/odd-business-2/refs/videos/carts_pjuluvda0NU.mp4`)

Why it is the closest craft match:
- Daylight retail world full of people: a bright grocery store, a warm wooden workshop, and a brick SHOPPING STREET with
  shopkeepers (32.3–35.4 s). Our two worlds (shopping street + warm interior) both exist in it.
- People-focused odd-business reveal: a shop owner **hires people to act** ("So he hired actors", 21.76 s = 58%).
- A comic **men vs women** beat: "But men thought they would look too weak … while women were reminded of baby strollers"
  (12.24 s = 32%). That is the same gender-comedy register as wives parking husbands.
- Problem → money hook ("…meaning they spent less money"), the same economic logic as our pub (wives shop longer).
- Caveats (measured): 5 hard cuts (4.9, 16.62, 21.15, 29.53, 32.3 s, all place jumps) and a cool blue store grade
  (store acts 66–73% cool). Copy its structure, people staging and captions; take the pub grade from the warm refs below and
  keep our one continuous camera (playbook rule).

## Picks (views from `SKILL/data/zackdfilms.tsv`)
| name | title | views | why it fits |
|---|---|---|---|
| **carts_pjuluvda0NU (NEW)** | How Actors Made Shopping Carts Popular | 33M | **PRIMARY**: daylight store + shopping street, hired people, men/women gag, money logic |
| goldstar_9x2G3-ncCaU (NEW) | The Gold Star That Made Kids Stop Drawing | 15M | A group of kids around one table, minded by one adult with a reward: our "men minded like kindergarten kids" staging. Grade too bright/cool to copy |
| flooded_OQzmcva3_BI (NEW) | He Flooded His Own Restaurant | 45M | Odd-business reveal: frame 0 is the odd act itself in a daylight restaurant interior, then the reason, then "But…", payoff = money saved |
| grilledice_RLshmRQ4sCw (r1) | Grilled Ice Cubes In China | 22M | Odd-business twist model ("some say traditional… but actually"); night, so look excluded |
| mimes_Po4lyr05cfM (r1) | Why A City Replaced Police With Mimes | 34M | Urban odd-hire reveal, people on a street |
| rooster_7lv9vGQowHQ (r1) | The Magical Rooster That Exposed Thieves | 28M | A crowd in one room doing a ritual one by one |
| birdfeet_C2atg1duFFY (r1) | Why People Ate This Bird Feet First | 20M | Warm restaurant interior grade (75–83% warm) = our cosy pub |
| bells_w7PGmnhNUMY (r1) | Why Did People Put Bells On Graves? | 109M | Odd custom, "But" then "So as a solution" |
| watertorture_-tx8rzj6RXE (r1) | How Chinese Water Torture Worked | 56M | Day sky grade (luma 0.563), a daylight data point |

Downloaded and rejected (peeks in `refs/peek/`): grocery kNQUk_r9bV4 (26M, live-action/photo footage, not 3D craft);
shed eDzUcKLUJYM (20M, mostly laptop/phone screens); dictatorship dnLpJNwTXfU (21M, 51.6 s, teal grade).

## Measured table
| ref | dur s | words | wpm | sent | w/sent | FK | but/so | voice on / tail s | hard cuts (times) | cam still % | 1st change s | change every s | cards / w per card (max) / card s / centre y / h / cover % | SFX /10 s | 1st SFX s | bed active % / tonal | voice−bed dB | LUFS / LRA | F0 Hz | sat / luma | loop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Carts (P, new)** | 37.76 | 105 | 166.9 | 6 | 17.5 | 7.9 | 1/2 | 0.10 / 0.34 | 5 (4.9, 16.62, 21.15, 29.53, 32.3) | 21.2 | 0.1 | 5.39 | 47 / 2.34 (4) / 0.73 / 0.777 / 0.040 / 91.4 | 4.77 | 3.10 | 95.0 / 0.03 | 18.9 | −11.0 / 1.9 | 169.6 | 0.442 / 0.452 | 1.01 |
| Gold star (new) | 49.50 | 131 | 158.8 | 6 | 21.8 | 9.7 | 0/2 | 0.08 / 0.42 | 4 (9.78–9.88: one flash burst) | 11.3 | 0.2 | 4.95 | 57 / 2.32 (4) / 0.75 / 0.758 / 0.042 / 86.2 | 5.86 | 0.82 | 98.8 / 0.136 | 16.9 | −11.7 / 2.0 | 175.0 | 0.231 / 0.629 | 1.40 |
| Flooded (new) | 36.22 | 96 | 159.0 | 5 | 19.2 | 8.1 | 1/0 | 0.10 / 0.56 | 3 (0.03 = frame 0, 23.39, 31.36) | 5.0 | 0.1 | 9.06 | 45 / 2.22 (4) / 0.74 / 0.784 / 0.041 / 92.5 | 5.80 | 2.48 | 89.8 / 0.061 | 10.2 | −11.9 / 2.3 | 177.8 | 0.355 / 0.401 | 0.92 |
| Grilled ice (r1) | 29.07 | 82 | 169.2 | 5 | 16.4 | 6.9 | 2/0 | 0.08 / 0.57 | 0 | 4.7 | 0.1 | 29.07 | 31 / 2.68 (4) / 0.89 / 0.769 / 0.043 / 94.6 | 4.82 | 1.01 | 96.6 / 0.04 | 14.2 | −11.0 / 2.1 | 172.3 | 0.462 / 0.377 | 1.04 |
| Rooster (r1) | 34.32 | 88 | 153.9 | 7 | 12.6 | 5.5 | 1/1 | 0.12 / 0.50 | 0 | 25.0 | 0.1 | 6.86 | 40 / 2.12 (4) / 0.83 / 0.783 / 0.038 / 96.6 | 10.20 | 0.72 | 86.3 / 0.036 | 9.6 | −11.2 / 2.2 | 169.6 | 0.443 / 0.222 | 0.83 |
| Bird feet (r1) | 31.83 | 94 | 177.2 | 6 | 15.7 | 6.1 | 0/0 | 0.06 / 0.55 | 0 | 4.1 | 0.4 | 6.37 | 37 / 2.54 (4) / 0.84 / 0.784 / 0.039 / 97.9 | 8.48 | 0.53 | 96.9 / 0.024 | 17.0 | −8.2 / 2.2 | 167.0 | 0.527 / 0.432 | 1.00 |
| Mimes (r1) | 33.44 | 79 | 141.8 | 6 | 13.2 | 6.0 | 0/1 | 0.08 / 0.36 | 2 (5.87, 6.57) | 15.6 | 0.1 | 4.78 | 32 / 2.34 (4) / 1.00 / 0.751 / 0.041 / 95.7 | 5.68 | 2.41 | 58.4 / 0.0 | 14.0 | −10.3 / 2.5 | 180.7 | 0.352 / 0.362 | 1.14 |
| Bells (r1) | 35.46 | 89 | 150.6 | 5 | 17.8 | 8.9 | 1/1 | 0.14 / 0.36 | 0 | 25.0 | 0.1 | 3.55 | 37 / 2.38 (5) / 0.93 / 0.784 / 0.039 / 96.8 | 5.36 | 2.93 | 52.0 / 0.034 | 12.5 | −12.4 / 1.9 | 177.8 | 0.601 / 0.361 | 0.91 |
| Water torture (r1) | 33.44 | 83 | 148.9 | 7 | 11.9 | 6.4 | 2/0 | 0.06 / 0.40 | 2 (21.15, 21.19 flash) | 14.3 | 0.1 | 4.78 | 41 / 2.02 (3) / 0.75 / 0.794 / 0.044 / 92.2 | 4.79 | 0.23 | 99.4 / 0.036 | 19.8 | −8.4 / 1.6 | 162.1 | 0.338 / 0.563 | 1.06 |
| **new-3 median** | 37.76 | 105 | 159.0 | 6 | 19.2 | 8.1 | — | 0.10 / 0.42 | 4 | 11.3 | 0.1 | 5.39 | 47 / 2.32 / 0.74 / 0.777 / 0.041 / 91.4 | 5.80 | 2.48 | 95.0 | 16.9 | −11.7 / 2.0 | 175.0 | 0.355 / 0.452 | — |
| **all-9 median** | **34.32** | **89** | **158.8** | **6** | **16.4** | **6.9** | — | **0.08 / 0.42** | **2** | **14.3** | **0.1** | **5.39** | **40 / 2.34 / 0.83 / 0.783 / 0.041 / 94.6** | **5.68** | **1.01** | **95.0** | **14.2** | **−11.0 / 2.1** | **172.3** | **0.442 / 0.401** | — |
| core-6 (r1) median | 33.44 | 85.5 | 152.3 | 6 | 14.45 | 6.25 | — | 0.08 / 0.45 | 0 | 14.95 | 0.1 | 5.58 | 37 / 2.36 / 0.865 / 0.784 / 0.040 / 96.2 | 5.52 | 0.87 | 91.45 | 14.1 | −10.65 / 2.15 | 170.95 | 0.453 / 0.369 | — |

Notes:
- wpm = words ÷ full duration, tail included (measure2 method). "loop" = last frame vs median distance to frame 0; < 0.5 = loop. None of the 9 loops.
- No music in any of the 9: bed tonal persistence ≤ 0.136 (gold star highest), the music rule needs > 0.35.
- The 3 new refs are longer and wordier (37.8 s, 105 words) and cut more (3–5 cuts at place/time jumps). Round 1's ritual refs are 0-cut.

## Script engine (measured)
**Hooks (first sentence; frame 0 from sheet.jpg)**
- Carts: "When the customer tried to carry too many items, they would end up leaving some behind, meaning they spent less money." (a shopper juggling groceries in an aisle; the problem in costs)
- Flooded: "He started to fill his own restaurant with water, completely flooding it." (hand + hose in the restaurant: **the odd act itself at frame 0**, 4.7 s, then "You see…" at 5.12 s = 14%)
- Gold star: "The kids were happily doodling when the man dangled a shiny star in front of them…" (kids around one table, crayons; the adult's hand enters with the reward)
- Round 1: 4 of 6 open mid-process with an action verb ("They drop ice cubes…").
- So: 7 of 9 open on the people/act in progress ("When the customer…", "He started…", "The kids…", "They drop…", "The rooster…", "The bird…", "A single drop…"); bells opens "Imagine…", mimes "If the driver…". 0 of 9 open with "If you". "you" per 100 words: carts 0.0, flooded 1.0, gold star 4.6 (only in its moral).

**Reveal timing (% of runtime)**
| ref | setup / reason | flip ("But") | odd move / mechanism | consequence | payoff (last line) |
|---|---|---|---|---|---|
| **Carts (P)** | problem stated 0–6.4 s (0–17%); "So he invented" 7.04 s (19%) | "But men…" 12.24 s (32%) | "So he hired actors" 21.76 s (58%) | "Once the real customers saw this" 25.12 s (67%), "spend more" 31.6 s (84%) | "Soon, other stores… modern shopping cart" 32.56–37.04 s (86–98%) |
| Flooded | odd act 0–4.7 s; "You see" 5.12 s (14%) | "But by pumping in clean water first" 14.56 s (40%) | "This creates a seal" 23.6 s (65%) | "And when the storm passed" 28.0 s (77%) | "saving him thousands" 34.88 s (96%) |
| Gold star | "dangled" 2.96 s (6%) | "As the days passed" 9.84 s (20%) | "stars ran out" 20.48 s (41%) | "You see" reason 27.28 s (55%) | "So when you…" moral 37.76 s (76%) → end 48.3 s |
| Grilled ice (r1) | — | "but the goal isn't" 11.92 s (41%) | "some say… traditional" 19.76 s (68%) | "but it's actually" 24.24 s (83%) | "designed for clicks" 27.12 s (93%) |
| Mimes (r1) | — | — | "hired a group of mimes" 12.88 s (39%) | "Instead of tickets" 13.92 s (42%) | "deaths dropped" 30.88 s (92%) |

Pattern for an odd-business reveal (measured): odd act on screen at frame 0 → the reason/problem by 14–19% → the "But" flip
at 32–41% → the odd hire/mechanism at 39–65% (carts 58%, mimes 39%, flooded 65%) → the consequence at 67–83% → payoff money/number line at 84–96%.
Turn words: "but" 0–2, "so" 0–2 per video (carts uses "So he…" twice as the business-owner's moves).

**Endings.** Carts ends on a generalisation ("leading to the modern shopping cart") over a studio-blue cart (35.4–37.76 s);
flooded ends on the money payoff ("saving him thousands") on the owner in his dried restaurant; gold star ends on a "you" moral.
0 of 9 have a CTA. Tail after the last word 0.34–0.57 s (all-9 median 0.42).

## Camera and cuts
- Round-1 core: 0 cuts in 4/6. New refs cut at place jumps only (carts: store→workshop→store→store→street; flooded 23.39, 31.36 s; gold star one flash burst at the "As the days passed" time jump).
- **For us: one continuous camera (playbook).** Our only place jump (street → pub) should be a physical push through the pub
  door/window, not a cut. At most 1 cut and only for the time jump ("hours later, wives collect"), as mimes/gold star do.
- Camera still 4.1–25% (all-9 median 14.3%, new-3 11.3%); first visual change 0.1 s; something new every ~5.4 s (all-9 median 5.39).
- **Staging to copy** (visual check):
  - Carts: one hero shopper at mid-shot centre-frame in the aisle, props big in her arms; group beats show 2–4 people at mid-distance with shelves behind; the hired actor walks *toward* camera pushing the cart (A4).
  - Gold star: kids seated round ONE table seen from a high 3/4 angle, the adult's hand/reward entering from the top of frame; then the adult standing at the head of the room facing the kids; then macro of hands on paper. This is our pub table of men with name tags and a minder.
  - Flooded: frame 0 = a hand doing the odd act in close-up, then pull out to the building exterior for the "You see" reason.

## Caption spec to copy (unchanged from round 1; confirmed on the new refs)
- **Measured** (all-9 medians, Vision OCR): **2.34 words per card**, max 4 (bells 5), card on screen **0.83 s** (new-3 0.74 s),
  text centre **0.783 H** (range 0.751–0.794), text height **0.041 H**, coverage 94.6% (new-3 91.4%). Carts: 47 cards, 2.34 w/card, 0.777 H, 0.040 H.
- **Style** (visual check of `board/cap_carts.png`, `board/cap_goldstar.png`, `round1/board/cap_*.png`): white, bold humanist sans
  (Tahoma/Verdana Bold-like), **sentence case lower-case**, thick dark outline + soft drop shadow, no box, no keyword colour.
  The same style sits on the bright store floor (caption-band luma 0.606–0.618) and the dark workshop (0.249): the outline carries legibility.
- Daylight warning: the gold-star caption band averages luma 0.62–0.74 (bright classroom); the outline must stay thick on our bright street.

## Sound
- SFX **5.68 per 10 s** (all-9 median; new 4.77–5.86). Busiest acts: flooded mechanism 12.22, gold star "stars run out" 10.98,
  carts "customers spend more" (till/cart beats) 10.71, rooster flip 14.39. Quiet explanation acts drop to 0–2 (carts street 0.0, carts hook 2.04, flooded hook 1.96).
- First SFX: all-9 median 1.01 s (new refs later: carts 3.10, flooded 2.48, gold star 0.82). Aim ≤ 1 s: the drop-off door/bell.
- Bed: continuous ambience, no music, active 95% (median); for us: shopping-street murmur outside, pub room tone inside.
- Voice over bed +14.2 dB (all-9 median; carts 18.9). Loudness −11.0 LUFS integrated, LRA 2.1. Narrator F0 172.3 Hz (carts 169.6).

## Look targets per act (DAYTIME). From `acts.json` (4 fps whole-act windows; warm/cool as gates/measure_still.py)
| ref act | mean luma | p95 | sat | warm % | cool % | highlight | shadow | SFX /10 s |
|---|---|---|---|---|---|---|---|---|
| **Carts A6 brick shopping street, day (32.3–35.4)** | **0.375** | **0.735** | **0.336** | **16.2** | 27.1 | #e0e4e5 | #1e1d20 | 0.0 |
| Gold star A5 brick street, day (37.8–49.5) | 0.492 | 0.794 | 0.305 | 41.9 | 22.5 | #f4eed7 | #3a444b | 4.27 |
| Flooded A2 exterior day, building + grass (5.1–14.6) | 0.519 | 0.810 | 0.297 | 57.3 | 5.8 | #dfddd6 | #3a352b | 5.26 |
| Carts A1 hook, bright store aisle (0–4.9) | 0.588 | 0.878 | 0.278 | 19.3 | 67.3 | #e1ecf0 | #434446 | 2.04 |
| **Carts A2 warm wooden workshop interior (4.9–12.2)** | **0.303** | **0.714** | **0.551** | **38.2** | 27.5 | #e4e0dc | #1e1a18 | 6.85 |
| **Carts A5 store + wooden counter, payoff (29.5–32.3)** | **0.422** | **0.853** | **0.444** | **49.5** | 37.2 | #e8ece7 | #3f291d | 10.71 |
| Flooded A4 warm close-up (23.6–28.0) | 0.333 | 0.666 | 0.561 | 56.2 | 18.2 | #c7c2c0 | #301810 | 2.27 |
| Bird feet (r1) A3 warm restaurant ritual (16.8–23.8) | 0.339 | 0.653 | 0.510 | 75.0 | 0.1 | #cebea6 | #2e1812 | 4.26 |
| Bird feet (r1) A4 warm payoff (23.8–31.8) | 0.329 | 0.638 | 0.576 | 83.1 | 0.0 | #cdbaa2 | #3b1d13 | 6.26 |
| Carts A3 men/women flip, store (12.2–21.15) | 0.534 | 0.888 | 0.406 | 10.0 | 72.6 | #e0edf6 | #2e3741 | 5.59 |
| Carts A4 hired actors, store (21.15–29.5) | 0.454 | 0.852 | 0.442 | 7.0 | 66.4 | #d8e8f3 | #1a2129 | 4.79 |
| Gold star A1 kids round one table (0–9.8) | 0.699 | 1.000 | 0.230 | 40.2 | 34.0 | #ffffff | #706d74 | 5.10 |
| Flooded A5 payoff, owner indoors (28.0–36.22) | 0.390 | 0.882 | 0.339 | 29.2 | 28.1 | #f4f3e7 | #171615 | 3.65 |

Single-still checks (`stills_measure_still.txt`, act midpoints): carts street 33.8 s mean 0.336 / p95 0.677 / sat 0.347 / warm 14.7;
carts workshop 8.6 s 0.287 / 0.772 / 0.599 / 28.2; carts counter 30.9 s 0.416 / 0.864 / 0.450 / 46.1; gold-star street 43.6 s 0.435 / 0.659 / 0.397 / 37.7;
gold-star classroom 4.9 s 0.709 / **1.000** / 0.251 / 53.9; flooded exterior 9.8 s 0.516 / 0.803 / 0.272 / 58.1.
Gold star's classroom clips (p95 1.000) and is desaturated (0.18–0.23): copy its staging, not its grade.

**Targets for OUR acts** (gate stills per act with `gates/measure_still.py`):
| our act | mean | p95 | sat | warm % | cool % | anchor refs |
|---|---|---|---|---|---|---|
| Hook + drop-off: busy shopping street, day, wife walks husband to the pub door (0 – ~25%) | 0.38–0.50 | 0.74–0.81 | 0.30–0.40 | 16–42 | ≤ 27 | carts street 0.375/0.735, gold-star street 0.492/0.794, flooded ext 0.519/0.810. Sky must not clip: p95 ≤ 0.85 |
| Inside the pub: men minded like kids, name tags, games, minder (~25–60%) | 0.30–0.42 | 0.71–0.85 | 0.44–0.56 | 38–56 (≤ 75) | ≤ 28 | carts workshop 0.303/0.714/0.551/38.2, carts counter 0.422/0.853, flooded A4 0.333/56.2, bird feet 75% warm. Warm wood + window daylight as the brightest region |
| Reveal / why (wives shop longer, shops gain) (~55–70%) | 0.42–0.50 | 0.80–0.85 | 0.40–0.45 | ≥ 16 | ≤ 40 | carts A4 0.454/0.852/0.442; if on the street, use the hook row. Do NOT copy carts' 66–73% cool store blue |
| Collect + payoff: wives pick up husbands, money/number line (~85–100%) | 0.39–0.42 | 0.85–0.88 | 0.34–0.45 | 29–50 | ≤ 37 | carts A5 0.422/0.853/0.444/49.5, flooded A5 0.390/0.882/29.2 |
Whole-video sanity: all-9 median sat 0.442, luma 0.401; top-30 median sat 0.45, luma 0.52.

## Recommendation for OUR video
- **Length and pace: 32–34 s, ~88 words, ~160 wpm.** All-9 median 34.32 s / 89 words / 158.8 wpm; core-6 33.44 s / 85.5;
  top-30 30.19 s / 80.5. The new refs run long (37.8 s / 105 words): do not copy that length. 6 sentences of ~15 words
  (all-9 16.4, core-6 14.45), FK ≤ 7 (all-9 6.9).
- **Structure** (from the measured reveal table):
  1. **Voice at ~0.08 s, frame 0 = the odd act in progress** (flooded model): a wife handing her husband over at the pub door
     like a kid at daycare, name tag going on. Sentence 1 is the act ("Wives drop their husbands off…"), no "If you".
  2. **The problem / why, by ~15–20%** (carts 17–19%, flooded 14%): husbands drag wives out of shops → shops lose money.
  3. **"But" flip ~32–40%** (carts 32%, flooded 40%): optional men-vs-women comic beat like carts' "men thought… women…".
  4. **The odd business revealed ~40–60%** (carts hire 58%, mimes 39%): inside the pub: games, beer tokens, a minder, name tags.
  5. **Consequence ~67–83%** (carts 67–84%): wives shop longer/spend more; the minder's routine.
  6. **Payoff 85–97%**: collection time + one money/number line, then a 0.34–0.57 s tail. No CTA.
- **Camera:** one continuous camera (street → push through the pub door → the table of men → back out for collection);
  still 10–15%, first change ≤ 0.1 s, a new picture every ~5.4 s; at most one cut for a time jump.
- **Captions:** 2.3 words/card (max 4), ~0.8 s each, centre 0.78 H, height 0.04 H, white bold Tahoma/Verdana-like sentence case,
  thick dark outline + soft shadow, no box, no colour, ≥ 91% coverage.
- **Sound:** ~5.7 SFX per 10 s, first SFX ≤ 1 s, busiest act ≥ 10 per 10 s (the games/beer table); continuous street/pub
  ambience, no music; voice +14 to +19 dB over bed; −11 LUFS, LRA ~2; narrator F0 ~170 Hz.
- **Side-by-side:** use `refs/videos/carts_pjuluvda0NU.mp4` (37.76 s); for the pub interior beats also compare against
  `refs/measure/carts_pjuluvda0NU/stills/A2_workshop_8.6s.png` and `A5_customers_store_30.9s.png`.
