# Craft references for the Hong Kong "villain hitting" Short (measured 2026-12-13, 12:00pm–12:35pm)

These are craft refs only: pacing, structure, camera, sound, captions and grade. None of them is about villain hitting, Hong Kong, effigies or shoes. Never copy a topic or a shot from them.

Every number below comes from saved files in `refs/measure/<name>/`:
- `metrics.json`, `loud.txt`, `cuts.txt`, `words.json`, `transcript.txt`, `sheet.jpg`, `motion.csv` (from measure.sh)
- `measured.json` (from measure2.py: demucs voice/bed split, Vision OCR captions, colour)
- `acts.json` plus `stills/` (from `refs/tools/acts.py`): voice on and tail from the vocal stem, per-act colour at 4 fps, per-act SFX, loop score

Other saved files:
- Aggregates: `refs/summary.json` and `refs/summary_median_core6.json` (from `refs/tools/summary.py`; printout in `refs/summary_print.txt`).
- Still-gate numbers: `refs/stills_measure_still.txt` (from `gates/measure_still.py`, one still at each act midpoint).
- Boards: `refs/board/act_stills.jpg` (4 act stills per ref) and `refs/board/cap_*.png` (caption crops).
- Peeks of every downloaded candidate: `refs/peek/`.

The reveal phrases are our picks. Their times are Parakeet word onsets.

Download note: the default yt-dlp client is blocked (SABR, "page needs to be reloaded"). `--extractor-args youtube:player_client=android_vr -f 137+140` works and gives 1080x1920.

## PRIMARY (for the side-by-side)
**Grilled Ice Cubes In China** (22M), `refs/videos/grilledice_RLshmRQ4sCw.mp4`
(`<REPO>/.context/odd-business/refs/videos/grilledice_RLshmRQ4sCw.mp4`).

It is the closest craft match:
- An Asian night street stall: red canopy, neon signs, smoke and steam, hot coals as the brightest practical.
- Frame 0 is hands doing the odd process in close-up. The first words are the action ("They drop ice cubes onto the hot grill").
- An odd-business reveal: tourists buy it, people say it's traditional, "but it's actually just a stunt snack designed for clicks".
- One continuous take: 0 hard cuts, the camera still in only 4.7% of frames, 29.1 s long.

## Picks (views from `SKILL/data/zackdfilms.tsv`)
| name | title | views | why it fits |
|---|---|---|---|
| grilledice_RLshmRQ4sCw | Grilled Ice Cubes In China | 22M | **PRIMARY**: night Asian street stall, hands close-up, smoke, odd-business twist |
| rooster_7lv9vGQowHQ | The Magical Rooster That Exposed Thieves | 28M | Strange ritual explained: hands touch a bowl one by one, a dim warm interior, a crowd of suspects, and the ritual's hidden real mechanism |
| birdfeet_C2atg1duFFY | Why People Ate This Bird Feet First | 20M | Strange ritual told step by step through hands in macro (cloth over the head = the ritual reveal), warm dim restaurant |
| mimes_Po4lyr05cfM | Why A City Replaced Police With Mimes | 34M | Urban odd-job reveal, opens on a night street with city lights, crowds, payoff number |
| bells_w7PGmnhNUMY | Why Did People Put Bells On Graves? | 109M (top-30 #18) | Odd custom with a physical mechanism (hand pulls a string, bell rings), belief, then "But", then "So as a solution" |
| watertorture_-tx8rzj6RXE | How Chinese Water Torture Worked | 56M | Repeated impact on a target in close-up (our shoe-on-paper rhythm). **Day sky grade, so it is kept out of the look targets** |
| ninjanight_GEa29Di3dcE (supplement) | How Guards Discovered A Hidden Ninja | 52M | Measurement copied from gas-station refs. **Night-grade supplement**, kept out of the medians |

Downloaded and rejected:
- barbers SVx-ZrVYaqY (16M): a collage of photos and engravings, not 3D craft.
- monk Mfezzuk46xE (27M): a blue studio void.
- nightingale IUpT8UejFnk (30M): 24 s, studio backdrop, little of our setting.

## Measured table
| ref | dur s | words | wpm | sent | w/sent | FK | but/so | voice on / tail s | hard cuts (times) | cam still % | 1st change s | caption cards / w per card (max) / card s / centre y / h | SFX /10 s | 1st SFX s | bed active % / tonal | voice−bed dB | LUFS / LRA | F0 Hz | sat / luma | loop (last/median) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Grilled ice (P)** | 29.07 | 82 | 169.2 | 5 | 16.4 | 6.9 | 2/0 | 0.08 / 0.57 | 0 | 4.7 | 0.1 | 31 / 2.68 (4) / 0.89 / 0.769 / 0.043 | 4.82 | 1.01 | 96.6 / 0.04 | 14.2 | −11.0 / 2.1 | 172.3 | 0.462 / 0.377 | 1.04 |
| Rooster | 34.32 | 88 | 153.9 | 7 | 12.6 | 5.5 | 1/1 | 0.12 / 0.50 | 0 | 25.0 | 0.1 | 40 / 2.12 (4) / 0.83 / 0.783 / 0.038 | 10.20 | 0.72 | 86.3 / 0.036 | 9.6 | −11.2 / 2.2 | 169.6 | 0.443 / 0.222 | 0.83 |
| Bird feet | 31.83 | 94 | 177.2 | 6 | 15.7 | 6.1 | 0/0 | 0.06 / 0.55 | 0 | 4.1 | 0.4 | 37 / 2.54 (4) / 0.84 / 0.784 / 0.039 | 8.48 | 0.53 | 96.9 / 0.024 | 17.0 | −8.2 / 2.2 | 167.0 | 0.527 / 0.432 | 1.00 |
| Mimes | 33.44 | 79 | 141.8 | 6 | 13.2 | 6.0 | 0/1 | 0.08 / 0.36 | 2 (5.87, 6.57: jump to the city-wide on "all over the city") | 15.6 | 0.1 | 32 / 2.34 (4) / 1.00 / 0.751 / 0.041 | 5.68 | 2.41 | 58.4 / 0.0 | 14.0 | −10.3 / 2.5 | 180.7 | 0.352 / 0.362 | 1.14 |
| Bells | 35.46 | 89 | 150.6 | 5 | 17.8 | 8.9 | 1/1 | 0.14 / 0.36 | 0 | 25.0 | 0.1 | 37 / 2.38 (5) / 0.93 / 0.784 / 0.039 | 5.36 | 2.93 | 52.0 / 0.034 | 12.5 | −12.4 / 1.9 | 177.8 | 0.601 / 0.361 | 0.91 |
| Water torture | 33.44 | 83 | 148.9 | 7 | 11.9 | 6.4 | 2/0 | 0.06 / 0.40 | 2 (21.15, 21.19: one flash pair) | 14.3 | 0.1 | 41 / 2.02 (3) / 0.75 / 0.794 / 0.044 | 4.79 | 0.23 | 99.4 / 0.036 | 19.8 | −8.4 / 1.6 | 162.1 | 0.338 / 0.563 | 1.06 |
| **core-6 median** | **33.44** | **85.5** | **152.3** | 6 | **14.45** | **6.25** | — | **0.08 / 0.45** | **0** | **14.95** | **0.1** | **37 / 2.36 / 0.865 / 0.784 / 0.040** | **5.52** | **0.87** | **91.45** / ≤0.04 | **14.1** | **−10.65 / 2.15** | **170.95** | **0.453 / 0.369** | — |
| Ninja (night supp.) | 27.86 | 77 | 165.8 | 4 | 19.2 | 8.9 | 1/0 | 0.06 / 0.44 | 0 | 10.0 | 0.2 | 30 / 2.50 (5) / 0.88 / 0.771 / 0.045 | 5.38 | 6.30 | 98.2 / 0.0 | 11.1 | −10.3 / 2.8 | 170.9 | 0.531 / 0.342 | 1.25 |

How to read the table:
- wpm = words ÷ full duration, tail included (measure2 method).
- Visual change cadence is a core median of 5.6 s per event (range 3.55–6.86). Grilled ice registers 0 events because the smoke never stops moving (frame-diff median 0.0997, the highest of the set).
- None has music: bed tonal persistence is ≤ 0.04 in all 6, and the music rule needs > 0.35.
- Mimes (58%) and bells (52%) have patchy beds. The other four sit at 86–99%.

## Script engine (measured)
**Hooks: first sentence, and what frame 0 shows** (frame-0 contents from a visual check of `peek/`):
- 4 of 6 open **mid-process with an action verb and no "If you"**:
  - grilled ice: "They drop ice cubes onto the hot grill." (hands, grill)
  - rooster: "The rooster is placed under a bowl with garlic rubbed on the back…" (hands, bowl)
  - bird feet: "The bird was forced to eat…" (hands, bird)
  - water torture: "A single drop would fall, hitting the prisoner's forehead." (the impact)
- Bells uses "Imagine…" and mimes uses "If the driver slipped him some cash…". In both, frame 0 is a person in the situation.
- "you" per 100 words is 0 in 4 of 6. The ritual refs describe "they" and "each person", not the viewer.

**Reveal timing (% of runtime)**
| ref | belief / setup | flip | ritual's real reason | twist after the answer | payoff (last line) |
|---|---|---|---|---|---|
| Grilled ice | — | "but the goal isn't to cook it" 11.92 s (41%) | "coat it in smoky flavor" ~14 s | "Now some say… traditional" 19.76 s (68%), "but it's actually" 24.24 s (83%) | "designed for clicks" 27.12 s (93%) |
| Rooster | "it'll crow if the thief touches it" 6.64 s (19%) | "But if one hand smells like nothing" 21.12 s (62%) | "So they're probably innocent" 19.36 s (56%) | — | "the thief is exposed" 30.88 s (90%) |
| Bird feet | — | — | "cloth over your head" 18.80 s (59%), "This is to hide… from God" 20.32 s (64%) | — | "was the beak" 30.80 s (97%) |
| Mimes | — | — | "hired a group of mimes" 12.88 s (39%), "Instead of writing tickets" 13.92 s (42%) | — | "deaths dropped by more than half" 30.88 s (92%) |
| Bells | — | "But in the 19th century" 10.72 s (30%) | "So, as a solution" 19.44 s (55%) | — | "ring the bell" 32.08 s (90%) |
| Water torture | — | "but the prisoner is strapped down" 8.00 s (24%) | "As hours pass" 16.48 s (49%) | "But the tap would shut off at random" 24.72 s (74%) | "losing their minds" 31.60 s (94%) |

The pattern:
1. Show the odd process first: the strange steps in hands for 0–30%.
2. The odd thing's name or reason lands at 39–64%.
3. Three of six add a twist after the answer at 62–83%. The grilled-ice "people say traditional, but actually…" twist is the best model for a ritual that is also a paid business.
4. The payoff lands at 90–97%.

**Turn words.** "but" is used 0–2 times and "so" 0–1 times per video. Sentences are short (median 14.45 words) and plain (FK 6.25).

**Endings.**
- 6 of 6 end on the payoff line. There is no CTA in 6 of 6.
- The tail after the last word is 0.36–0.57 s (median 0.45 s).
- None is a visual loop: last-frame vs median distance is 0.83–1.14, and a loop needs < 0.5. The rooster comes closest (0.83): it ends on the rooster under the bowl.

## Camera and cuts
- **One continuous camera.** 4 of 6 have 0 hard cuts.
  - Mimes cuts once into the city-wide shot (5.87 s and 6.57 s, a scene/time jump).
  - Water torture has one flash pair (21.15 s and 21.19 s).
- **Camera stillness depends on the set.** The camera is still in 4.1–25% of frames (median 14.95%).
  - The hands-process refs keep moving: grilled ice 4.7% and bird feet 4.1%.
  - The ritual-crowd refs hold more: rooster and bells 25%.
- **First visual change** is at 0.1 s in 5 of 6 (bird feet 0.4 s).
- **The grilled-ice device** (visual check of `sheet.jpg`):
  - a macro of hands and food on the coals, with steam crossing the lens
  - a push past the stall to a tourist eating
  - a pull back to the vendor and the stall, with a phone filming for the "clicks" twist
- **Rooster and bird-feet device.** The ritual action is shown big in hands: a hand on the bowl, the cloth pulled over the head, the bird held in fingers. The human face reacts in the next beat.

## Caption spec to copy
- **Measured** (core-6 medians from Vision OCR):
  - 2.36 words per card (range 2.02–2.68), max 4 words (bells 5), about 37 cards in ~33 s, each on screen 0.865 s
  - text centre at **0.784 H** (range 0.751–0.794), text height **0.040 H**
  - captions cover 96% of the runtime
- **Font and style** (visual check of `board/cap_grilledice.png`, `board/cap_rooster.png` and `board/act_stills.jpg`):
  - white, bold humanist sans (Tahoma Bold-like), sentence case, never ALL CAPS
  - thin dark outline plus a soft drop shadow, no box
  - no keyword colour
  - the same style over hot embers (grilled ice) and over dark rooms (rooster)
  - OCR returns upper case; the real case comes from the crops
- **Behind the caption.** The caption band (70–86% H) averages luma 0.20–0.27 in the rooster acts and 0.36–0.51 in grilled ice. A dark band is normal in the night and ritual refs, so the outline must stay legible on both.

## Sound
- **SFX.** 5.52 onsets per 10 s (core median; range 4.79–10.20). The first SFX lands at 0.87 s (median); grilled ice at 1.01 s, bird feet at 0.53 s.
- **SFX by act.** The ritual or hands acts are the densest (`acts.json`):
  - rooster flip and payoff: 14.39 per 10 s
  - bird feet hands prep: 13.16
  - grilled ice hook process: 8.62 (sizzle and pops)
  - bells hook: 13.99
  - quiet explanation acts drop to 0–4.3 (grilled ice crowd 0.0, bells flip 0.0)
  - For us, every shoe strike gets its own slap SFX in the hook and ritual acts.
- **Bed.** A continuous ambience bed, no music, active 91% of the time (median).
- **Voice.** +14.1 dB over the bed (median; 9.6–19.8). Narrator F0 median 170.95 Hz (162–181).
- **Loudness.** −10.65 LUFS integrated (−8.2 to −12.4), LRA 2.15.

## Look targets per act (from `acts.json`: 4 fps whole-act windows; warm% as defined in `gates/measure_still.py`)
| ref act | mean luma | p95 | sat | warm % | cool % | highlight | shadow | SFX /10 s |
|---|---|---|---|---|---|---|---|---|
| **Grilled ice A1 hook: hands process on coals (0–9.3)** | **0.391** | **0.941** | **0.466** | **54.4** | 11.5 | #fefefe | #520e0a | 8.62 |
| Grilled ice A2 mechanism + flip (9.3–16.1) | 0.466 | 0.903 | 0.356 | 77.4 | 1.0 | #fefefe | #582924 | 2.94 |
| **Grilled ice A3 night street crowd (16.1–19.8)** | **0.285** | **0.744** | **0.489** | **55.2** | 6.9 | #f7e1b8 | #1b0b09 | 0.0 |
| **Grilled ice A4 twist + payoff (19.8–29.1)** | **0.356** | **0.774** | **0.511** | **64.5** | 8.3 | #fdecdc | #5c0e0b | 4.30 |
| Rooster A1 ritual setup (0–9.0) | 0.272 | 0.644 | 0.478 | 53.5 | 3.1 | #c2c99f | #22120f | 8.93 |
| Rooster A2 hands on bowl (9.0–16.2) | 0.202 | 0.456 | 0.363 | 34.1 | 13.6 | #af9e98 | #170d0d | 4.12 |
| Rooster A4 flip + payoff (21.1–34.3) | 0.217 | 0.549 | 0.441 | 42.2 | 7.6 | #c9bdbf | #1b0e0e | 14.39 |
| Bird feet A3 ritual reveal (16.8–23.8) | 0.339 | 0.653 | 0.510 | 75.0 | 0.1 | #cebea6 | #2e1812 | 4.26 |
| Bird feet A4 payoff (23.8–31.8) | 0.329 | 0.638 | 0.576 | 83.1 | 0.0 | #cdbaa2 | #3b1d13 | 6.26 |
| **Mimes A1 night city street (0–7.4)** | **0.285** | **0.692** | **0.397** | **30.2** | **21.5** | #d1ccc7 | #090a0e | 2.69 |
| Mimes A2 odd-hire reveal (7.4–13.9) | 0.304 | 0.660 | 0.324 | 25.5 | 23.8 | #cec9c6 | #191f25 | 9.26 |
| Ninja A2 night setup | 0.263 | 0.489 | 0.472 | 26.4 | 26.2 | #d6b6a3 | #030f1b | 13.08 |
| Ninja A3 night reveal | 0.387 | 0.664 | 0.486 | 25.6 | 56.5 | #f8c99d | #282f3a | 2.69 |
| Ninja A4 night payoff | 0.347 | 0.639 | 0.615 | 25.9 | 56.6 | #f0bc96 | #102e45 | 4.62 |

Single-still checks (`stills_measure_still.txt`):

| still | mean | p95 | sat | warm % | highlight |
|---|---|---|---|---|---|
| grilled ice 4.6 s | 0.413 | 0.935 | 0.411 | 47.8 | #fcfcfb |
| grilled ice 17.9 s | 0.251 | 0.750 | 0.518 | 49.1 | #fbe99c (a warm sign practical) |
| grilled ice 24.4 s | 0.322 | 0.746 | 0.524 | 63.9 | — |
| mimes night 3.7 s | 0.177 | 0.512 | 0.475 | 24.7 | — |
| rooster 12.6 s | 0.117 | 0.373 | — | 11.8 | — (too dark for our gate) |

In grilled ice the brightest region is always a practical (the coals, a sign, the stall lamp), never the sky. Water-torture and bells day acts (sky-blue, luma 0.53–0.61) are **not** used.

**Targets for OUR night underpass** (gate stills per act with `gates/measure_still.py`):
| our act | mean | p95 | sat | warm % | cool % | notes |
|---|---|---|---|---|---|---|
| Hook: shoe hitting the paper effigy in close-up under shrine light (0 to ~30%) | 0.33–0.39 (grilled ice A1 0.391) | ≥ 0.75, ideally ~0.9 (grilled ice 0.941) | 0.45–0.50 | 50–55 (grilled ice 54.4, rooster 53.5) | ≤ 12 | The brightest region is a practical: candle, incense ember or shrine bulb. Shadows deep red-brown, about #1b0b09–#520e0a. Smoke crosses the lens. |
| World: flyover, neon, grandmas, queue (~30–60%) | 0.26–0.30 (mimes night 0.285, grilled ice crowd 0.285) | 0.69–0.75 | 0.40–0.49 | 30–55 | 7–22 (neon and navy, mimes 21.5) | Warm shrine practicals against cool neon and a navy flyover underside. Never let the sky or the road lights outshine the shrine. |
| Reason or twist (~60–85%) | 0.30–0.39 (bird feet A3 0.339, ninja reveal 0.387) | 0.65–0.75 | 0.49–0.51 | 55–75 | ≤ 10 | Back to the warm ritual close-up (bird-feet ritual reveal stays 75% warm). |
| Payoff, last line (85–100%) | 0.33–0.36 (grilled ice A4 0.356, ninja A4 0.347) | ≥ 0.75 (grilled ice 0.774) | 0.51–0.60 | ≥ 42–64 | ≤ 10, or up to ~57 if a neon wide (ninja A4) | A wide pull-back to the shrine under the flyover, with the warm practicals glowing. |

These meet the playbook night gate (warm ≥ 20%, p95 ≥ 0.6, mean 0.25–0.35 in the dark beats). Do **not** go as dark as rooster A2 (mean 0.202, p95 0.456): it fails our gate.

## Recommendation for OUR video
- **Length and pace.** 31–33 s, about 85 words, about 160–170 wpm of speech (32 s × 160 ÷ 60 ≈ 85).
  - The core-6 median is 33.4 s, 85.5 words and 152 wpm (tail included). The primary runs 29.1 s, 82 words, 169 wpm. The top-30 median is 30 s and 80 words.
  - 6 sentences of about 14 words (median 14.45), FK ≤ 6.5 (median 6.25).
- **Structure** (measured percentages):
  1. **Voice at about 0.08 s.** Frame 0 already shows the ritual mid-action: a shoe coming down on the paper villain in close-up, hands in frame, smoke. Sentence 1 is the action with no setup, as in 4 of 6 ("They…" / "The…" + verb).
  2. **Process beats, 0–30%.** The odd steps, one picture per sentence, a slap SFX on every strike (this act runs 8.6–14 SFX per 10 s).
  3. **Pull back to the world, ~30–45%.** The flyover, the shrine row, the paying customer. Our "what is this" lands here (mimes hire at 39%, grilled ice flip at 41%).
  4. **The reason, ~55–64%.** Why people pay, with "So…" or "This is to…" (bells 55%, bird feet 64%).
  5. **A twist after the answer, ~68–83%.** The grilled-ice model: "some say X… but it's actually Y" (68% then 83%).
  6. **Payoff, 90–97%.** The last line is the payoff, over a wide shot of the shrine under the flyover. No CTA, then a tail of 0.36–0.57 s.
- **Camera.**
  - One continuous camera with 0 hard cuts; one cut at most, and only on a place or time jump (mimes).
  - Still frames 5–15% (grilled ice 4.7%, median 14.95%), first change by 0.1 s, something new about every 5.6 s.
  - Macro hands, then push to a person, then pull back to the stall/world (grilled ice).
- **Captions.** 2.4 words per card, max 4, about 0.87 s each, centre 0.784 H, height 0.040 H. White, Tahoma-Bold-like, sentence case, thin dark outline plus soft shadow, no box, no colour, 96% coverage.
- **Sound.**
  - About 5.5 SFX per 10 s overall, with ritual/strike acts at ≥ 13 per 10 s. First SFX by about 0.5–1.0 s.
  - A continuous night-city ambience bed (traffic rumble overhead, incense crackle), no music.
  - Voice about +14 dB over the bed; −10.65 LUFS, LRA about 2.1; narrator F0 about 170 Hz.
