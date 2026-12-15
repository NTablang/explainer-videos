# Craft references for the gas-station canopy Short (measured 2026-12-11, 12:05am-12:40am)

Craft refs only (pacing, structure, camera, sound, captions, grade). None is about gas stations. Both gas-station Zack Shorts
("How Gas Stations Work", "How Gas Pumps Know When To Stop") are excluded on purpose.

Every number below comes from saved files in `refs/measure/<name>/`:
- `metrics.json`, `loud.txt`, `cuts.txt`, `words.json`, `sheet.jpg` (measure.sh)
- `measured.json` (measure2.py: demucs, OCR, colour)
- `acts.json` + `stills/` (`refs/tools/acts.py`: voice on/tail from the vocal stem, per-act colour at 4 fps, per-act SFX, loop)

Aggregates: `refs/summary.json`, `refs/summary_median_core6.json` (`refs/tools/summary.py`). Still-level gate numbers: `refs/stills_measure_still.txt`
(`gates/measure_still.py`). Boards: `refs/board/act_stills.jpg` (one still per act, all refs) and `refs/board/cap_*.png` (caption crops).
The reveal phrases are our picks; their times are Parakeet word onsets.

## PRIMARY (for the side-by-side)
**Why Disney's Castle Looks So Tall** (46M), `ROOT/refs/videos/disneycastle_UgP7_6_i1J4.mp4`
(`<REPO>/.context/gas-station/refs/videos/disneycastle_UgP7_6_i1J4.mp4`).

It is the closest craft match:
- 3D, and the format is "why does this building look like that"
- the hidden reason is a safety rule (aircraft warning light above 200 ft) that forced a design choice
- the hero structure is large in every act
- it has a dusk-to-night act with a glowing practical on the structure (7.9–13.9 s)
- the camera pulls back to the whole building for the payoff, and the length (35.6 s) is in our band

## Picks (views from `SKILL/data/zackdfilms.tsv`)
| name | title | views | why it fits |
|---|---|---|---|
| disneycastle_UgP7_6_i1J4 | Why Disney's Castle Looks So Tall | 46M | **PRIMARY**. Building-design "why it looks like that", night act, hero architecture, 3D |
| roadillusion_w19YWT-2avA | The Road Illusion That Slows Drivers | 40M | Roadside infrastructure, odd look explained by its effect on drivers, car POV, 3D |
| logstruck_iQFP7wQSpV8 | Could Logs Really Fly Off A Truck? | 29M | Outdoor vehicle on a wet, overcast road, 0 cuts, 3D |
| powerlines_X4BNz7XyYd4 | What To Do If Power Lines Fall On Your Car | 56M | Outdoor vehicle plus a glowing-energy effect (electricity), 3D |
| windshield_TkedPZusu0 | Why Your Windshield Has Those Small Black Dots | 42M | Everyday-object "why it looks like that" script (mixed live and 3D). **Script and captions only** |
| sodatab_maM1g7wM2Hs | Why Soda Tabs Have That Hole (not for straws) | 83M | Belief → flip → real reason script (mixed live and 3D). **Script and captions only** |
| ninjanight_GEa29Di3dcE (supplement) | How Guards Discovered A Hidden Ninja | 52M | The whole video is night (measured for the fake-Paris Short). **Night-grade supplement**, kept out of the medians |

Downloaded and rejected:
- photo or stock collage, not 3D craft: McDonald's single arch (39M), grocery stores without windows (26M), jeans pocket (48M), packaging spots (22M)
- setting or format mismatch: Outrun Night (86M), Why This Tunnel Exists (46M)

Previews are in `refs/peek/`.

## Measured table
| ref | dur s | words | wpm | sent | w/sent | FK | but/so | voice on / tail s | hard cuts (times) | cam still % | 1st change s | caption cards / w per card / centre y / h | SFX /10 s | 1st SFX s | bed active % / tonal | voice−bed dB | LUFS / LRA | F0 Hz | sat / luma | loop (last/median) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Disney (P)** | 35.59 | 96 | 161.8 | 4 | 24.0 | 9.0 | 1/1 | 0.08 / 0.37 | 2 (7.94, 11.14: into and out of night) | 24.5 | 0.8 | 42 / 2.24 / 0.745 / 0.043 | 7.59 | 0.56 | 72.7 / 0.00 | 10.9 | −17.6* / 1.8 | 167.0 | 0.383 / 0.452 | 0.61 |
| Road illusion | 31.21 | 83 | 159.5 | 5 | 16.6 | 6.7 | 1/1 | 0.02 / 0.35 | 1 (14.91, on "You see") | 31.8 | 0.1 | 36 / 2.39 / 0.776 / 0.042 | 5.13 | 1.52 | 90.1 / 0.107 | 16.2 | −9.0 / 2.1 | 152.1 | 0.144 / 0.507 | 0.81 |
| Logs truck | 37.39 | 116 | 186.1 | 7 | 16.6 | 4.8 | 1/0 | 0.02 / 0.49 | 0 | 10.6 | 0.1 | 44 / 2.48 / 0.770 / 0.040 | 5.62 | 3.69 | 96.0 / 0.037 | 15.9 | −8.4 / 1.5 | 164.6 | 0.357 / 0.398 | 1.01 |
| Power lines | 38.33 | 108 | 169.0 | 7 | 15.4 | 6.5 | 0/1 | 0.10 / 0.47 | 1 (18.08, on "Instead") | 18.9 | 0.1 | 40 / 2.80 / 0.785 / 0.041 | 4.17 | 1.03 | 98.2 / 0.071 | 11.4 | −10.7 / 2.0 | 183.8 | 0.374 / 0.510 | 0.80 |
| Windshield | 25.13 | 83 | 198.1 | 6 | 13.8 | 4.7 | 1/1 | 0.02 / 0.01 | 3 (3.57, 14.08 on turns; 24.96 end card) | 15.3 | 0.1 | 31 / 2.55 / 0.738 / 0.048 | 2.39 | 9.66 | 94.4 / 0.041 | 15.4 | −8.5 / 1.5 | 141.3 | 0.086 / 0.609 | 1.02 |
| Soda tab | 36.23 | 108 | 178.8 | 7 | 15.4 | 6.4 | 0/1 | 0.06 / 0.35 | 0 | 32.9 | 0.2 | 38 / 2.29 / 0.766 / 0.047 | 9.66 | 0.33 | 93.9 / 0.137 | 20.8 | −12.3 / 2.8 | 175.0 | 0.333 / 0.434 | 0.97 |
| **core-6 median** | **35.9** | **102** | **173.9** | 6.5 | **16.0** | **6.45** | — | **0.04 / 0.36** | **1** | **21.7** | **0.1** | **39 / 2.44 / 0.768 / 0.042** | **5.38** | **1.28** | **94.2** / ≤0.137 | **15.65** | **−9.85 / 1.9** | **165.8** | **0.345 / 0.48** | — |
| Ninja (night supp.) | 27.86 | 77 | 165.8 | 4 | 19.2 | 8.9 | 1/0 | 0.06 / 0.44 | 0 | 10.0 | 0.2 | 30 / 2.50 / 0.771 / 0.045 | 5.38 | 6.30 | 98.2 / 0.00 | 11.1 | −10.3 / 2.8 | 170.9 | 0.531 / 0.342 | 1.25 |

\*Disney's −17.6 LUFS is an outlier against the other five (−8.4 to −12.3). Master to the core median, not to the primary.

- **Music**: none of the 7 has a music bed. Bed tonal persistence is ≤ 0.137 in all 7 (the music rule needs > 0.35), so they use ambience plus SFX.
- **Other measures** (core-6 medians): a card lasts 0.77 s, caption coverage is 92% of runtime, and the max words per card is 4 in all six. A visual change event comes every 3.7 s.

## Script engine (measured)
**Hooks (first sentence).** All are one sentence that frames the odd thing or the stakes:
- Disney (counterfactual rule): "If they built the castle over 200 feet, it would need a giant flashing red light on top to stop airplanes from crashing into it."
- Soda (belief stated, to be flipped): "Most people think soda tabs have this hole so you can turn it around and stick a straw through it."
- Windshield (noticing question): "Have you ever wondered what those little black dots are on your windshield?"
- Road (the odd thing being made): "They would paint white strips onto the ground, adding darker blocks below it and to the sides."
- Logs and power lines use "If you…" situations.

Disney is the closest model: it opens on the rule that would have forced an ugly look.

**Reveal timing (% of runtime).**

| ref | flip / turn | answer ("You see") | payoff |
|---|---|---|---|
| Disney | "So instead" 13.92 s (39%) | 20.56 s (58%) | "under 200 feet" 33.76 s (95%) |
| Road illusion | "But from a car's perspective" 9.68 s (31%) | 14.88 s (48%) | "So cities…" 22.0 s (70%) |
| Soda tab | "isn't the actual reason" 12.64 s (35%) | 15.28 s (42%) | "kept as a relic" 30.48 s (84%), plus a bonus tag at 34.72 s (96%) |
| Windshield | "But what about the dots?" 14.4 s (57%) | first answer "frit" 10.0 s (40%) | "So they added dots" 21.6 s (86%) |
| Power lines | — | "That's because" 7.04 s (18%) | twist "Now the ground…" 22.88 s (60%), rule 31.68 s (83%) |
| Logs truck | — | "Well…" 6.24 s (17%) | twist "But even then" 32.32 s (86%) |

Pattern: the flip lands at 31–39%, the real reason at 42–58%, and the final payoff at 70–96%. The two-layer reveal ("frit" then "but the dots?"; "straw" then "relic" then "aluminum") keeps new information arriving after the first answer.

**Endings.**
- 6 of 6 end on the answer or consequence line. There is no CTA in 6 of 6.
- Disney ends on the hero building, wide, with the number ("…looks really tall but is under 200 feet"). Its loop score of 0.61 is the closest to an echo of frame 0, but it is not a loop (< 0.5).
- The others score 0.80–1.02, so none of them is a loop.
- The tail after the last word is 0.35–0.49 s, except windshield at 0.01 s (it cuts to an end card).

**Turn words.** Each video uses "but" 0–1 times and "so" 0–1 times. Disney and road use "You see," to hand over to the explanation.

## Camera and cuts
- **Mostly continuous.** Hard cuts happen only where the scene or time changes:
  - Disney cuts into night at 7.94 s (cockpit) and to the night park at 11.14 s
  - road illusion cuts at 14.91 s on "You see"
  - power lines cuts at 18.08 s on "Instead"
  - windshield cuts at 3.57 s and 14.08 s on its turn sentences
- **Movement.** The camera is still in 10.6–32.9% of frames (median 21.7%). The first visual change is at 0.1 s in 5 of 6; Disney's is at 0.8 s.
- **Disney's device.** A macro or detail beat (the floor-by-floor shrinking with height bars) sits between wide hero shots. A "brain view" overlay explains perception, then the camera pulls back to the full castle with a height bar for the payoff.

## Caption spec to copy
- **Measured** (core-6 medians from Vision OCR):
  - 2.44 words per card (range 2.24–2.80, max 4), about 39 cards in ~36 s, each card on screen 0.77 s
  - text centre at 0.768 H, text height 0.042 H
  - captions cover 92% of the runtime
- **Font and style** (visual check of `board/cap_disney_night.png`, `board/cap_logs.png` and every sheet):
  - sentence case, mostly lowercase, never ALL CAPS
  - bold humanist sans (Tahoma Bold-like), white
  - thin dark outline plus a soft drop shadow, no box
  - no keyword colour
  - unchanged at night: the Disney night act uses the same white captions
- **Breaks.** Cards break on phrase boundaries ("a giant" / "flashing red light" / "on top").

## Sound
- **SFX.** 5.4 onsets per 10 s (core median; range 2.4–9.7). The first SFX lands at 1.28 s (median); Disney's is at 0.56 s.
- **SFX by act.** SFX density peaks in the physical-event act (`acts.json`):
  - Disney hook: 13.85 per 10 s (crane, light flashing, plane)
  - logs crash act: 14.63 per 10 s
  - soda flip act: 11.72 per 10 s
- **Bed.** An ambience bed is active 94% of the time, with no music.
- **Voice.** About +15.7 dB over the bed. The narrator F0 median is 165.8 Hz (range 141–184).
- **Loudness.** Master to about −9.9 LUFS integrated, LRA about 1.9.

## Look targets per act (numbers from `acts.json`, 4 fps whole-act windows, warm% defined as in `gates/measure_still.py`)
| ref act | mean luma | p95 | sat | warm % | cool % | highlight | shadow | SFX /10 s |
|---|---|---|---|---|---|---|---|---|
| Disney A1 hook, dusk sky (0–7.9) | 0.501 | 0.747 | 0.283 | 21.7 | 60.6 | #e9ded6 | #454d5c | 13.85 |
| **Disney A2 night (7.9–13.9)** | **0.349** | **0.785** | **0.389** | **17.9** | 49.3 | **#efd8c7** | **#151f30** | 3.34 |
| Disney A3 mechanism (13.9–20.6) | 0.468 | 0.724 | 0.360 | 55.7 | 31.1 | #dfd7bd | #523f38 | 4.52 |
| Disney A4 reveal and payoff (20.6–35.6) | 0.475 | 0.699 | 0.436 | 16.1 | 71.8 | #d6cbc8 | #2d4f6a | 7.32 |
| Ninja A2 night setup | 0.263 | 0.489 | 0.472 | 26.4 | 26.2 | #d6b6a3 | #030f1b | 13.08 |
| Ninja A3 night reveal | 0.387 | 0.664 | 0.486 | 25.6 | 56.5 | #f8c99d | #282f3a | 2.69 |
| Ninja A4 night payoff | 0.347 | 0.639 | 0.615 | 25.9 | 56.6 | #f0bc96 | #102e45 | 4.62 |
| Logs A2 overcast road mechanism | 0.391 | 0.663 | 0.420 | 34.0 | 40.2 | #d7ced1 | #332822 | 2.74 |
| Power lines A2 electricity | 0.453 | 0.834 | 0.421 | 11.3 | 44.6 | #f4f6fb | #21224e | 2.64 |

The Disney night still at 10.9 s (`gates/measure_still.py`) measures mean 0.186, p95 0.611, sat 0.723, warm 21.3%. The brightest region is the red warning-light practical, not the sky. Road, windshield and soda are grey or white-studio looks (sat 0.09–0.14 in road and windshield), so they are **not** used as look targets.

**Targets for OUR night canopy** (per act, gate stills with `gates/measure_still.py`):
| our act | mean | p95 | sat | warm % | notes |
|---|---|---|---|---|---|
| Hook: glowing canopy at night (0 to ~flip) | 0.30–0.35 (Disney night 0.349) | ≥ 0.75 (Disney 0.785) | 0.39–0.49 | ≥ 18–26 (Disney 17.9, ninja 26) | navy shadows about #151f30; the canopy underside is the brightest region, warm-white about #efd8c7; never brighter sky |
| Mechanism (cutaway or x-ray of the reason) | 0.39–0.47 (ninja reveal 0.387, Disney A3 0.468) | 0.66–0.72 | 0.40–0.49 | 25–35 (ninja 25.6, logs 34.0) | the lit object stays the hero; if we leave night, Disney A3 (warm 55.7) is the bound |
| Payoff: pull back to the whole station | 0.35–0.47 (ninja 0.347, Disney A4 0.475) | ≥ 0.64–0.70 | 0.44–0.60 | ≥ 20 | warm practicals (canopy, pumps, store) against a cool sky; shadows about #102e45 |

These agree with the playbook's night gate (warm ≥ 20%, p95 ≥ 0.6, mean 0.25–0.35 in the dark beats).

## Recommendation for OUR video
- **Length and pace.** 30–34 s, about 90 words at about 165–175 wpm (32 s × 170 ÷ 60 ≈ 90).
  - The core-6 median is 35.9 s, 102 words and 173.9 wpm. The top-30 genre median is 30 s and 80 words.
  - 5–7 sentences of about 16 words (median 16.0); FK ≤ 7 (median 6.45).
- **Structure** (measured percentages):
  1. Voice at about 0.05 s. Frame 0 already shows the glowing canopy, and sentence 1 frames the odd look or the rule that forces it (Disney-style "If they… it would need…", or "Most people think…").
  2. The flip, with "But" or "So instead", lands at 31–39% (about 10–12 s).
  3. The real reason, with "You see,", lands at 42–58% (about 14–18 s).
  4. A second layer arrives after the first answer, as in windshield and soda, so something new keeps coming.
  5. The payoff is at 84–95%: the last line is the answer or the number, said over a wide pull-back to the whole station. No CTA, then a 0.35–0.45 s tail.
- **Camera.**
  - One continuous camera, with 0–1 hard cut, and only on a turn word.
  - Still frames about 20% (10.6–32.9%), first change at 0.1 s, a visual event about every 3.7 s.
  - Detail or cutaway beats sit between hero-wide shots, and the camera pulls back to the whole structure at the end (Disney).
- **Captions.** As specified above: 2.4 words per card, centre at 0.77 H, height 0.042 H, white, sentence case, Tahoma-Bold-like, outline and shadow, no colour.
- **Sound.**
  - About 5–8 SFX per 10 s, with the densest act being the physical-event beat (≥ 13 per 10 s for a few seconds). First SFX by about 0.6 s.
  - A continuous night ambience bed (rain or hum) with no music.
  - Voice about +15.7 dB over the bed; −9.9 LUFS, LRA about 1.9; narrator F0 about 165 Hz.
