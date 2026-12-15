# Preview judge: fakeparis-v2-preview.mp4 (animatic, 37.97 s)
Judged 3:05am 2026-12-10 by an independent preview judge. I ignored resolution and noise. I did not review the two issues the director is already fixing: the L3 scaffold braces and ropes, and the 34.5 s engineer-to-crane jump.

Evidence is in /tmp/fpjudge_v2prev:
- 2 fps boards `board_0..3.jpg`
- 15 fps strips `strip_blackout`, `strip_fields`, `strip_l4cut`, `strip_train`, `strip_raid` and `strip_sameman`
- grade per line `grade.txt` (measure_still formula, 4 fps, on the caption-free 15 fps animatic)
- motion `motion15.csv` (motion.py on the 15 fps source)

## Measurements: v2 vs r1 vs refs
| metric | v1 | v2 preview | refs / target |
|---|---|---|---|
| Camera fully still | 16.5 %, longest 1.2 s | **0.2 %, longest 0.07 s** | 0.2-8.9 % |
| First visual change | 1.2 s | **0.07 s** (frame 1 at 15 fps) | 0.03-0.1 s |
| In-frame residual (median) | 0.40 per 30 fps frame | **1.97 per 15 fps frame**. Refs summed per 2 frames: Horse 1.99, Ninja 1.45, Cones 1.82 | on par overall |
| Residual by section | - | 19-27 s: 0.55-0.99. 28-32 s: **0.22-0.39** | low in the decoy act |
| Hard jumps (diff > 25 and > 3x local) | 19.27, 34.37 | **14.87** (L3 to L4), 15.93 (lamps on, intended), **32.80** (snap to tower) | |
| Warm % (all) | 3.2 | **23.8** | ≥ 20 |
| Warm % / p95 / highlight by line | | L1 41.7 / .61 / #e6b99b; L2 20.7 / **.46**; L3 31.6 / .51; L4 42.2 / .70; **L5 6.4 / .40; L6 3.5 / .40 / #747783; L7 9.0 / .40 / #617189 (sky); L8 1.8 / .41 / #61728a (sky)**; L9 21.0 / .49 | every beat: ≥ 20 % warm, p95 ≥ 0.6, the brightest region is a practical |
| VO pauses ≥ 0.12 s (silencedetect −40 dB) | 20, 8.4 s total | **7, 1.0 s total** (~0.14 s each) | 0.2-1.0 s |
| Words / wpm | 110 / 177 (207 between pauses) | 110 / 176 (even pace) | 84 / 168 |
| Loudness | −10.0 LUFS | −10.1 LUFS, LRA 1.6 | ok |
| First SFX transient (bed stem) | 7.87 s | **~0.35 s** (bed jumps from −29 to −13 dBFS) | 0.4-2.2 s |
| Caption style | ALL CAPS, DIN, 0.057 H | sentence case, bold sans, shadow, gold key words. Box 0.037 H ("like dirty glass"), centre 0.768 H; 43 cards, shortest 0.39 s ("glowing") | 0.043 H, 0.77 H, ≥ 0.35 s |

## Scores (1-10 vs refs; same sub-criteria as r1)
**VISUAL 6.5** (v1 4)
- Asset fidelity: 7
- Object truth: 7
- Night grade: **5.5** (decoy act fails the gate)
- Hero scale: 6
- World and set: 7
- Cleanliness: 6
- Characters: 7

**MOTION / CADENCE 7** (v1 4.5)
- Camera life: 9
- Continuity: 6
- Subject action: 6
- Shot scale: 6
- Actions on words: 8
- Mechanism as motion: 7
- Cadence: 7
- Holds and payoff: 7

**AUDIO / CAPTIONS 8** (v1 REWORK)
- Delivery: 8
- Intelligibility: 9
- Loudness: 9
- SFX coverage and sync: 8
- Bed: 8
- Caption system: 8
- Caption timing: 8
- Start and end: 8
- Length and word budget: 6 (still 110 words, 37.5 s)

## r1 defects: status
### Visual r1
1. Hook unreadable as "second Paris" (0-5.5 s): **PARTLY.** Frame 0 is now a gorgeous lit Paris with the bomber, and the image is strong. But the "second Paris" and "the wrong one" are never pictured: no decoy appears in 0-6.5 s. See N1.
2. Specks and cropped moon at 0 s: **FIXED.**
3. Placeholder parquet ground: **FIXED.** There is real patchwork farmland, roads, poplars and villages (11.5-12.5 s). The fields still read as flat colour tiles at 27-32 s.
4. Blackout as a hue shift: **FIXED.** A dark wave sweeps the city at 7.7-8.5 s.
5. "Lights left on" as a moon glint: **PARTLY.** The strays exist (9-11 s), but they are pinpricks: L2 p95 is 0.17 at 9-11 s, and the bomber leaves frame at about 9.4 s, during "still hunted".
6. Glide over a void (11-12.3 s): **FIXED.** Fields, then the decoy on the horizon.
7. Engineer alone and static: **FIXED.** At 13.0-14.8 s he is medium, animated, with workers and lamps. From 14.5 s a worker's back occludes him.
8. Roofs read as solar panels: **FIXED.** Truss interior.
9. Glow not shown from underneath: **FIXED.** The best beat in the film: under the canvas at 15.9 s, then rising above at 17-18.5 s.
10. "A train" smear at 18.9 s: **FIXED.**
11. Runway lights: **FIXED.** 5-car light train among sheds (19.5-21.5 s).
12. Train glides rather than steps, no rails: **PARTLY.** Rails are visible and the train is carriage-shaped, but stepping can't be read at 15 fps. It shrinks to under 25 % of the width by 22.5 s.
13. Decoy never looks like a city: **PARTLY.** Building masses and roof rectangles now read as a town, but only in an extreme wide (24-27 s). The dimming is subtle: warm falls 4.2 to 2.2 % over 24.3-25.3 s.
14. Last bomber a speck: **PARTLY.** At 27.2-27.5 s the wing pass is big and excellent. By 28.0 s it is under 15 % of the width, and by 28.5 s a speck.
15. Switched-off roofs turn light blue: **FIXED.** They go dark (warm falls 8.9 to 0.0 % over 29.0-30.7 s).
16. Paris a pancake disc: **FIXED.** Suburbs and a lit city at 32.6 s.
17. Engineer small at the tower: **PARTLY.** He reads at 33.1-34.4 s, at about 25 % of the height, backlit. The orb is gone.
18. Camera through a building at 34.33 s: **not judged** (known 34.5 s jump).
19. Ending a toy field and not a loop: **FIXED.** It ends on a lit Paris aerial with the Champ de Mars, which echoes frame 0. The Champ de Mars is a black slab at 0-2 s and 37-38 s (see N6).

### Motion r1
1. Parked opening: **FIXED.**
2. Caption on the fuselage: **FIXED.** The bomber sits at y 0.3-0.6.
3. Bomber never returns: **FIXED.** It returns at 8-9.3 s and 27-29 s.
4. Dead air at 8.6-10.9 s: **PARTLY.** The bomber leaves at 9.4 s, and 9.4-11 s is a dark drift.
5. Snap at 12.73 s and statue engineer: **FIXED** (glide arrival).
6. Orb and static unlit trusses: **PARTLY.** The orb is gone, but there is a hard jump at 14.87 s (rope knot fills the frame, then the trusses) and a dark, near-static truss shot at 15.0-15.85 s.
7. 2.5 s drift over lit roofs: **FIXED.** The camera rises through the reveal.
8. Flash cut at 19.27 s: **FIXED.**
9. Runway view parked: **FIXED.**
10. Train a 3-5 px bar: **PARTLY** (see visual 12).
11. Parked at 25.8-27 s: **PARTLY.** Pan is 1.7 %/s at 25-27 s (not zero), but it is a static-feeling wide.
12. Re-brighten at 27 s: **PARTLY.** Lamp levels look held, but warm rises 1.9 to 7.8 % at 26.7-27.1 s because the reframe brings lit roofs in. It still reads as "back on".
13. Switch-off all at once, hold 0.7 s: **FIXED-ish.** A 1.7 s fade (29.0-30.7 s), then about 1.3 s of dark hold before the whip at 32.0 s. It is a fade, not row by row.
14. 1.4 s zoom-blur at 31.6-33 s: **PARTLY.** Now a 0.9 s chain at 32.0-32.9 s: fields, then a horizon Paris, then **jumps at 32.67, 32.80 and 32.87 s** onto the tower base, with dark foreground at 32.87-33.07 s.
15. Snap under the tower, man 0.6 s: **PARTLY.** The snap is still there at 32.80 s (diff 37.9). The man holds about 1.3 s.
16. Building clip: **known.**
17. Tower held 1 s, pull-back on "bulbs": **FIXED.** The cascade climbs 33.0-34.5 s, and the tower stays large through "quarter million bulbs" (35-36.5 s).
18. 80 % extreme wides: **PARTLY.** The 0-19 s and 33-38 s sections are fine. 19.4-32 s (12.6 s, a third of the film) is still aerial wide.
19. Frame 0 contradicts the ending: **FIXED.** Frame 0 now shows real Paris.

### Audio r1
1. Choppy VO: **FIXED.** 1.0 s of pauses.
2. Timbre: **FIXED** per audio/VOICE.md (Archie, 141.6 Hz; not re-measured by me).
3. Silent hook: **FIXED** (0.35 s transient).
4. Clicks with no source: **FIXED.** Clicks are planned at 19.8-23.8 s, while the train is visible 19.5-23.8 s.
5. Caption style: **FIXED.**
6. Flash cards: **FIXED** (minimum 0.39 s).
7. Clunk early: **FIXED.** Clunks at 29.6-30.6 s sit inside the picture fade at 29.0-30.7 s.
8. Length: **NOT FIXED** (110 words, 37.5 s; no trim).

## NEW defects
| # | time | defect | root cause |
|---|---|---|---|
| N1 | 0-6.5 s | **"a second Paris… hit the wrong one" has no picture.** Only one Paris is ever seen in the hook. With sound off, it's "a bomber over a city". | staging / camera (the decoy is never in frame in L1) |
| N2 | 19.4-31.1 s | **The decoy act fails the night gate.** Warm is 1.8-9 %, p95 is 0.40, and the brightest region in L7/L8 is the *sky* (#617189). It is a third of the runtime and reads grey-blue and murky next to L1/L4/L9. | grade / light rig (the decoy aerial is ungraded; decoy STATUS said "grade must carry", and it doesn't) |
| N3 | 27.13, 27.47, 27.6, 27.8, 28.2, 29.2, 31.47, 31.6 s | **Single-frame flicker.** The lower half drops to flat dark teal for one frame (luma −10 to −25 vs neighbours) while the camera is smooth. It reads as strobing on a phone. | the camera passing through or in and out of the low cloud or fog layer near the bomber path (render / camera clearance), or a cloud-volume sampling seed. Check whether this survives at 16 spp. |
| N4 | 14.83-14.90 s | A hard jump from the engineer through a rope knot to the trusses (diff 36.8). Not a matched move. | camera transition (separate from the rope removal) |
| N5 | 15.0-15.85 s | Under the canvas *before* the lamps: a near-black truss shot for 0.85 s, with a grey quad at the lower left at 15.10-15.25 s. | grade / stray geometry |
| N6 | 0-2.3 s, 37-38 s | The Champ de Mars is a pure black rectangle that reads as a hole in the city. The Eiffel Tower is unlit and invisible in frame 0. | asset / grade (lawn has no bounce; tower unlit pre-1925 is correct, but a silhouette is needed) |
| N7 | 32.0-33.07 s | "the same man" caption over fields, then a dark foreground; the man isn't on screen until 33.13 s. The caption and the picture mismatch for about 1.1 s. | camera timing (whip too long) |
| N8 | 28.0-29.4 s | "after the last raid" = a bomber speck receding, with a residual of 0.22 (nothing moves). The cadence sags. | camera (doesn't follow the bomber) |

## TOP 5 fixes (about 45 min of scene and camera edits, ranked by impact)
1. **Grade the decoy act (19.4-31.1 s) to the two-colour rig.** Raise the decoy lamp, train and roof emission (about 2-3x) and pull the sky and world ambient down about 40 % in that range only (keyed world strength, or per-shot exposure). Gate it with measure_still on stills at 20, 24, 28 and 30 s: warm ≥ 15-20 % and p95 ≥ 0.55 before the dim. For the post-switch-off hold, accept a low warm % but make the sky darker than the ground practicals. (N2, r1 visual 13 and 14.)
2. **Kill the flicker (N3).** Find what the camera intersects at f812-940 (the cloud or fog object near the bomber path). Push the camera clearance or move the cloud layer, then re-render 6-8 frames at the final spp to confirm before launch. A strobing frame in the final would be the most "broken-looking" defect.
3. **Put the decoy in the hook (N1).** At 4.5-6.4 s ("bombers would hit the wrong one"), tilt or pan the L1 chase so a second, fainter lit grid sits on the horizon beyond the bomber's nose. Or end L1 on the bomber banking toward it. This is a camera-key change only.
4. **Fix the two transitions: 14.87 s (N4) and 32.0-33.1 s (N7, r1 motion 14 and 15).** Make L3 to L4 a pan or whip with one continuous direction, off the engineer's arm and up to the trusses, not through the knot. Shorten the L9 whip so the tower base and the man land by about 32.6 s, which removes the 32.67, 32.80 and 32.87 jumps and the dark foreground.
5. **Keep the bomber big through "only ready after the last raid" (27.5-29.4 s; N8, r1 visual 14).** Track it with the camera so it stays ≥ 25 % of the width as it banks away over the decoy, and let it enter cloud at about 29.2 s. Also lock the framing at 26.7-27.1 s so the lit-roof share doesn't jump (r1 motion 12).

Not in the 45 min (note only): the script is still 110 words / 37.5 s (refs 84 / 30.8). Lift the Champ de Mars black (N6) with lawn bounce or a few lamps; this is cheap if the world agent is touching the grade anyway.

VERDICT: big step up; not yet SHIP. Fixes 1-2 are the ones to do before spending on the final render.
