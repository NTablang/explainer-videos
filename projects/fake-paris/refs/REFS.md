# Craft references for the "fake Paris" Short (measured 2026-12-09, ~10:45 pm)

Craft refs only: war/history deception or wartime-invention Shorts by Zack D. Films. None covers our subject.
Every number below comes from saved files in `refs/data/<id>/`:
- `metrics.json` (measure.sh)
- `measured.json` (measure2.py)
- `extra.json` (tools/extra.py: voice on/tail from the demucs vocal stem, colour per window, loop)
- `summary.json` and `summary_median_core6.json` (tools/summary.py)

The reveal phrases were picked by us. Their times are Parakeet word onsets.

## Picks (views from `shorts-study/lists/zackdfilms.tsv`)
| id | title | views | why |
|---|---|---|---|
| wUWuhmvibfs | Why One Shooter Gets A Blank Round | 139M | top30 #7; a built-in deception (the fake bullet) |
| dOn3rgeW1Jg | Tootsie Rolls Used In War? | 125M | top30 #10; a wartime mix-up story with reversals |
| kAW-bU01R3I | How Cartridge Traps Injured Soldiers | 99M | top30 #25; a hidden trap mechanism |
| b_91iefwRy4 | Disguising Footprints In WWII | 47M | deception device (fake prints) |
| QlxA4p88dNc | Soldiers Hide In Massive Horse | 30M | deception story with a **night city** act (22.5–34.7 s) |
| jJZuwels7U0 | Soldiers Used Giant Cones To Hear Planes | 13M | WWI air-defence invention (planes in the sky, map triangulation) |
| GEa29Di3dcE | How Guards Discovered A Hidden Ninja | 52M | **night-grade supplement**: the whole video is night. Kept out of the core-6 medians |

## Measured table
| id | dur s | words | wpm | w/sent | FK | but | "you see" | voice on / tail s | hard cuts | cam still % | caption cards / w per card / centre y | SFX /10 s | bed active % | voice−bed dB | LUFS / LRA | sat / luma |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blank Round | 26.89 | 80 | 178.5 | 20.0 | 7.1 | 1 | 1 | 0.08 / 0.37 | 0 | 5.5 | 32 / 2.75 / 0.78 | 5.58 | 48.5 | 14.7 | −8.5 / 1.4 | 0.24 / 0.54 |
| Tootsie Rolls | 35.27 | 101 | 171.8 | 16.8 | 8.9 | 2 | 1 | 0.16 / 0.47 | 4* | 10.8 | 43 / 2.02 / 0.74 | 8.79 | 100 | 14.6 | −8.6 / 1.3 | 0.19 / 0.60 |
| Cartridge Traps | 24.61 | 67 | 163.3 | 16.8 | 7.0 | 0 | 0 | 0.10 / 0.31 | 0 | 30.8 | 28 / 2.36 / 0.76 | 8.13 | 58.9 | 9.2 | −11.9 / 3.1 | 0.45 / 0.34 |
| Footprints | 25.10 | 67 | 160.2 | 13.4 | 7.8 | 0 | 0 | 0.08 / 0.34 | 0 | 8.4 | 34 / 1.91 / 0.78 | 3.98 | 87.3 | 17.7 | −7.6 / 1.4 | 0.24 / 0.41 |
| Horse (Troy) | 34.74 | 88 | 152.0 | 14.7 | 7.0 | 0 | 1 | 0.10 / 0.48 | 2 | 26.0 | 41 / 2.15 / 0.78 | 10.94 | 98.0 | 15.3 | −13.0 / 1.7 | 0.38 / 0.41 |
| Giant Cones | 38.41 | 110 | 171.8 | 15.7 | 6.0 | 1 | 0 | 0.06 / 0.47 | 1 | 9.7 | 44 / 2.32 / 0.74 | 5.73 | 90.1 | 18.7 | −8.0 / 1.5 | 0.34 / 0.61 |
| **core-6 median** | **30.8** | **84** | **167.6** | **16.3** | **7.1** | 0–2 | 3/6 | **0.09 / 0.42** | **0.5** | **10.3** | **37.5 / 2.24 / 0.77** (text h 4.2 % H) | **6.93** | **88.7** | **15.0** | **−8.55 / 1.45** | **0.29 / 0.47** |
| Ninja (night supp.) | 27.86 | 77 | 165.8 | 19.2 | 8.9 | 1 | 1 | 0.06 / 0.44 | 0 | 10.0 | 30 / 2.50 / 0.77 | 5.38 | 98.2 | 11.1 | −10.3 / 2.8 | 0.53 / 0.34 |

\*Tootsie: three of its four "cuts" fall at 8.84–8.91 s, a single transition. The real cuts are at 8.9 and 14.98 s.

Narrator F0 median is 169.6 Hz (the same house narrator). The bed's tonal persistence is ≤ 0.047 in all 7, so none has a music bed: they use ambience plus SFX.

## Script engine (measured)
**Hook.** The deception is already happening in the first sentence and in frame 0, told in the third person:
- "Hidden inside the massive wooden horse were Greek soldiers ready to strike."
- "They opened the pallet of ammunition only to find it was full of Tootsie Rolls."
- "They were placed on the soles of the agent's boots…"
- "He hid beneath the floorboards to spy on his enemy…"

"You/your" runs at only 0–1.2 per 100 words. This differs from the top-30 "If you…" pattern, because history stories are told about "they".

**"You see," turn.** 4 of 7 hand over from hook to explanation with "You see," at 5.2 s (Tootsie), 5.4 s (Blank), 11.8 s (Ninja) and 13.4 s (Troy). "But" is rare (median 0.5 per video).

**Beat clock.** One sentence takes about 5–6.7 s; the core-6 median is about 5.9 s (duration ÷ sentences). There are 4–7 sentences per video.

**Reveal timing (% of runtime).** The core mechanism or answer lands at 31–65%:

| video | beat | time | % |
|---|---|---|---|
| Blank | "but it still fires" | 8.4 s | 31% |
| Tootsie | "but radio op" | 10.56 s | 30% |
| Tootsie | "candy saves them" | 19.36 s | 55% |
| Cartridge | mechanism | 8.32 s | 34% |
| Footprints | "worn backwards" | 16.24 s | 65% |
| Troy | "You see, pretended" | 13.36 s | 38% |
| Troy | "That night" | 22.48 s | 65% |
| Cones | "lines crossed" | 25.12 s | 65% |
| Ninja | "mosquitoes" | 11.76 s | 42% |

The **final consequence is held to 71–97%**:

| video | beat | % |
|---|---|---|
| Blank | "less guilty" | 71% |
| Tootsie | "plug bullet holes" | 79% |
| Footprints | "impossible to follow" | 78% |
| Cones | "but modern planes" | 85% |
| Cartridge | "explode" | 87% |
| Ninja | "flamethrower" | 88% |
| Troy | "downfall" | 97% |

**Ending.** The last sentence is the outcome or consequence in 7/7. There is no CTA in 7/7. None is a visual loop: last-frame-vs-first diff ÷ median diff is 0.81–1.87, and our loop threshold is < 0.5. The endings sit on a consequence shot (burning Troy, the sleeping soldier, the guarded warlord). Tail after the voice is 0.31–0.48 s.

**Hard cuts** happen only on time or place jumps:
- Troy 13.71 s on "You see, the Greeks" (flashback) and 17.35 s on "They said"
- Cones 32.53 s on "but modern planes" (jump to the present)
- Tootsie 14.98 s (to the depot)

Everything else is a continuous move or a whip. Night arrives by a whip, not a cut (next section).

## How they make NIGHT readable (Troy 22.5–34.7 s, Ninja whole video; `extra*.json`, `night_tile.jpg`)
| window | mean luma | luma p5/p50/p95 | % px < 0.1 | sat | highlight RGB (top 3 %) | shadow RGB (bottom 30 %) | warm / cool px % | caption-band luma |
|---|---|---|---|---|---|---|---|---|
| Troy day (0–22.5 s) | 0.503 | 0.08/0.51/0.85 | 6.9 | 0.38 | #f9f5f2 | #422c1d | 55 / 22 | 0.48 |
| Troy moonlit night (22.5–29.9) | 0.181 | 0.004/0.15/0.42 | 40.8 | 0.43 | **#c79171 (warm)** | **#050509 (blue-black)** | 22 / 14 | 0.32 |
| Troy burning city (29.9–34.7) | 0.374 | 0.15/0.33/0.74 | 1.4 | 0.22 | #e1dee3 | #3a3239 | 15 / 25 | 0.46 |
| Ninja night (all) | 0.348 | 0.05/0.36/0.64 | 11.4 | **0.52** | **#f0bf99 (warm)** | **#142835 (teal-blue)** | 30 / **43** | 0.31 |

Patterns:
1. **Night is a two-colour light rig, not a dark image.** A cool moonlight fill is the base: a deep-navy sky gradient and blue-lilac cobbles or teal grass. On top sit warm, motivated practical lights: an orange torch or gate light on a pillar, warm paper-window interiors, lanterns, fire. The highlights are measured warm (#c79171, #f0bf99) and the shadows cool (#050509, #142835).
2. **Saturation stays up at night** (0.43 and 0.52 against 0.38 by day), so night never goes grey.
3. **Luma**: Ninja keeps the whole film at a mean of 0.35 with only 11% crushed pixels, so the ground and characters stay readable. Troy's moonlit act goes darker (0.18 mean, 41% under 0.1) but keeps a p95 of 0.42. Its silhouettes read against the lit gate pillar and the navy sky, and the fire act lifts luma back to 0.37 with smoke haze and point fires.
4. **The day→night switch is a whip on the word "night".** At 22.12 s the scene score peaks at 0.22 (< 0.3, so not a hard cut; `night_switch_scene.txt`). Luma falls from 0.58 to 0.17 between 22.4 and 22.6 s, as "night" is spoken (22.24–22.48 s).
5. **Captions do not change at night** (white with dark outline). The band behind them is luma 0.31–0.32, so they read better than by day.
6. **Sound does not drop at night.** Troy's night act runs 23.7 SFX onsets per 10 s (marching, battle, fire), against 10.9 for the whole video. Ninja runs 5.4 per 10 s.

## Recommendation for OUR video (night city decoy, 1918)
- **Length and pace**: 32–36 s, about 90–100 words at about 165 wpm, sentences of about 15–17 words, FK ≤ 8. This is the upper half of the core-6 band (24.6–38.4 s), because a story with a mechanism needs 6–7 beats, like Tootsie, Troy and Cones.
- **Structure** (core-6 medians):
  - Voice at 0.1 s. Sentence 1 shows the deception in progress: bombers over a lit city that is not Paris.
  - "You see," hands over to the explanation at 5–13 s.
  - One sentence ≈ one picture ≈ 5–6 s.
  - The core trick (how the fake city fooled the pilots) lands at 40–65%.
  - The biggest consequence or twist lands at 78–90%.
  - The last line is the outcome, with no CTA, then a 0.3–0.5 s tail.
- **Camera**: continuous, about 10% of frames still, no hard cuts except a single time jump if needed (for example to the present day or the real Paris).
- **Captions**: 2.2 words per card, centred at 77% H, text height 4.2% H.
- **Sound**: about 7 SFX per 10 s, rising in the action beats (engines, flak, bombs); an ambience bed active about 89% of the time with no music; voice +15 dB over the bed; −8.5 LUFS, LRA about 1.5.
- **Night grade** (most important):
  - Treat it as day-for-night: mean luma 0.25–0.35, with darker beats down to about 0.18 for no more than a few seconds.
  - Shadows navy or teal (around #142835), never pure black over large areas.
  - Warm practicals (street lamps, lit windows, the decoy's lights) as the brightest pixels, around #f0bf99, p95 ≥ 0.6.
  - Saturation 0.4–0.5, cool:warm pixels about 1.4:1.
  - Keep the hero (the plane or the lit decoy) in warm light against the cool fill.
  - If the film starts in daylight, enter night with a whip on the spoken word "night".
  - The decoy lights are our own practicals, which is the same device the references use to make night readable.
