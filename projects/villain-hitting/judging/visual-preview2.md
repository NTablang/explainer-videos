# Judge: VISUAL FIDELITY & OBJECT TRUTH, preview 2
Candidate: renders/villain-v2-preview.mp4 (EEVEE 720x1280, 16 spp, real 30 fps, 32.23 s; 967 frames confirmed with ffprobe). Primary ref: Grilled Ice Cubes.
Noise and resolution are not judged. Content, staging, object truth, continuity and grade are.

Evidence (all in `judging/_visual_p2/`):
- `cand_board_a.jpg` and `cand_board_b.jpg`: 2 fps, 0-16 s and 16-32 s, time-labelled
- `board_ref_vs_ours.jpg`: ref on top, ours below, matched by beat (hook, process, mechanism, fire, crowd, place-wide, payoff, loop end)
- 10 fps strips:
  - `strip_hook.jpg`: 0-2.4 s
  - `strip_rip.jpg`: 9.8-11.6 s
  - `strip_feed.jpg`: 16.6-19.2 s
  - `strip_loop.jpg`: 29.6-32.2 s
  - `strip_7a.jpg`: 27.8-29.4 s, cropped on grandma
- `beats/b_<t>.png`: 34 full-res beat stills. `g1..g6.jpg` are 4-up grids of them.
- `crops/`: halves, fat, jaw, stubs, note, the 22.1 and 28.6 stall wides, the calendar, the queue and the seated-row faces
- `grade.txt`: measure_still.py on all 34 stills

## Scores (1-10 vs the reference; 10 = as good as Grilled Ice)
| criterion | p1 | p2 |
|---|---|---|
| Hero recognition in one still, sound off | 3 | 6.5 |
| Asset fidelity and materials | 3.5 | 5.5 |
| Mechanism shown physically (strike, never-touches, rip, fat, feed, burn) | 4.5 | 6.5 |
| Model-sheet and character continuity | 3 | 5 |
| World context and anchors (flyover shade, client, altar) | 4 | 5.5 |
| Hero size and composition vs the ref | 4 | 5 |
| Wides 5b-7a (highway bridge, queue, March, 7a) | 4.5 | 5.5 |
| Grade vs COMMON §5 | 5 | 5.5 |
| **Mean** | **3.9** | **5.6** |

## What a first-time viewer gets (sound off, phone size)
- **0-4 s:** "A smiling grey-haired grandma in a floral blouse swings a brown leather shoe down onto a brick." This is a real hook now.
- **5-11 s:** "On a red cloth: a brick with a paper doll, a paper tiger, a can, a dollar note; a shoe hits the doll and it tears." It is readable, but small in frame.
- **12-19 s:** "A long arm rubs a pink bar on the tiger's mouth, then drops the tiger into a can that catches fire." Readable.
- **21-27 s:** "Two people at a tiny stall under a concrete overpass; then a long row of stalls and a queue under the bridge, MARCH 5 on a pillar."
- **27-30 s:** "The grandma from above has a **brown stick poking out of her head**; a red heritage stamp card pops up."
- **30-32 s:** back to the hook macro.

## Earlier defects (visual-preview1.md)
| # | p1 defect | status | evidence |
|---|---|---|---|
| 1 | Shoe never readable | **FIXED in hook and loop, PARTLY in line 2** | `strip_hook`: a brown woven-leather shoe, sharp at 0.0, 1.4-1.9 and 2.5-3.5 s, sole and heel visible, contact on the brick at 2.2 and 3.7. Line 2: the contact at 7.7 and 9.0 is sharp, but at 5.9 (touches) and 10.3 (rips) the shoe is a **translucent ghost smear** (`g2.jpg`). |
| 2 | No grandma until 28.6 s | **FIXED** | Face, grey perm and floral blouse from frame 0. But her face is **motion-smeared at 0.0-0.2, 1.5, 2.0-2.2 ("a grandma"), 30.4-30.5 and 31.8-32.0** (`strip_hook`, `strip_loop`), so frame 0 and the word "grandma" both land on a blurred face. |
| 3 | Bare mannequin arm, from different sides | **FIXED** | Floral sleeve and freckled forearm, always from the upper left (13.7, 17.6). Residual: in 16.8-18.5 the hands are smooth and young-looking, and the forearm runs diagonally across the whole frame (giant scale). |
| 4 | Client never in the prop shots | **PARTLY** | His black shoe and knee are at the right edge 10-16 s, and his white cuff and hand 16.8-19 s. On "never touches them" (5.9 s) only his fingertips are at the frame edge. His face and "untouched body" never read. |
| 5 | Can reads as a cow-print cup | **PARTLY** | It is now dark brown with vertical orange streaks. It reads as a rusty pipe or bark-wrapped cup: no rolled rim, no ribs, no grey tin showing (`c_jaw_17.6`). |
| 6 | Pork fat invisible | **FIXED (object), PARTLY (meaning)** | A pink-and-white bar is in frame 12.5-17.6 s (≈5 s). It reads as a pink eraser. The tiger's jaw is not jammed open, because the fat is pressed against a closed mouth (`c_fat_15.8`). |
| 7 | Halves not shown going into the jaw | **PARTLY** | The halves reach the mouth at 17.3-18.0 s, only about 0.7 s, not the 1.5 s planned. They render **grey** (shadowed), not white, and they overlap the fat, so it is unclear what was fed (`c_jaw_17.6`). The tiger's yellow fold-stand is left behind on the cloth 18.2-29 s and reads as a stray yellow card. |
| 8 | Banknote: red smear, blank face | **FIXED** | Green note, white border, portrait oval and guilloche. It reads as money. |
| 9 | Floating capsule; altar too dominant | **FIXED** | The capsule is gone. The altar is small in the hook. |
| 10 | No flyover shade in close-ups | **NOT FIXED** | Lines 2-4 (5.5-19.5 s) are evenly sunlit: the cloth, props, pavement and railings are all at the same exposure, with no soffit shadow edge. The only soffit is a grey wedge top-right in the hook. Grade numbers are below. |
| 11 | Highway-bridge stall tiny | **PARTLY** | At 22.1 the stall spans about 45% of the width and the people are about 15% of the height. The soffit, beams, bus and kerb read. The column fills the left 35% and dominates. |
| 12 | March and queue unreadable | **PARTLY** | "MARCH / 5 / 驚蟄" is legible in the crop, though a grey band clips the top of the MARCH header. About 25 people stand in a line along the kerb, so it reads as a queue. But see new defects N2, N4 and N5. |
| 13 | 7a: grandma has no shoe; no ash | **PARTLY** | She swings now, but the shoe is near-black in the wides, a brown spike sticks out of her head (N1), and the brick is clean with no paper ash. |
| 14 | Loop frame ≠ frame 0 | **FIXED** | 31.9 s and 0.0 s are the same macro: grandma, brown shoe raised, brick. |

## New defects
| # | time | what is wrong | why it matters | root cause |
|---|---|---|---|---|
| N1 | 21.0-29.9 (every wide) | **A long brown plank or stick protrudes from the back of grandma's head** and stays fixed to it (`strip_7a.jpg` 27.9-29.3, `c_stall_22.1`, `c_stall_28.6`). She swings a separate near-black shoe with her hand. | On "highway bridge" and "as official heritage" the heroine looks like she has a stake through her skull. It is the most visible object error in the cut, and on the payoff. | asset (wide grandma rig: a mis-parented or stretched shoe or hair mesh) |
| N2 | 21-29.9 | **The wide grandma is a different, lower-fidelity model.** She has a dark grey helmet-like hair cap, her face is hidden or dark, and the shoe is near-black, not brown. The macro rig has a light grey curly perm, a smiling face and a brown shoe. | Model-sheet break: the viewer can't tell she is the same grandma. "Shoe and all" relies on the shoe being one object. | asset / continuity |
| N3 | 28.6, 29.5 (client); 23.4-26.5 (row) | **False-colour skin.** The client's face in 7a is saturated red. In the line-6 row, faces and arms are neon orange, red and magenta (`c_rowfaces_24.2.png`). | It reads as a render glitch or as people "on fire". It cheapens the wides at phone size. | asset material / lighting (red emissive or bounce bleeding into skin) |
| N4 | 23.4-26.9 | **The stall row is obvious clones** of the same grandma + white-shirt client pair, about 8 times. No shoe swing is readable at any of them. The altar "cabinets" are tiny yellow-topped tables. | "Hundreds queue" turns into "a copy-paste row". The plan's "a grandma swinging a shoe at each altar" doesn't land. | asset / staging |
| N5 | 22-27 | **The wide pavement is a red-brown noise carpet**, not brick pavers. The close-ups have crisp interlocking pavers, so the two scales don't match. | The ground looks like indoor carpet, against "pavement under a highway". | asset (texture scale / mip at distance) |
| N6 | 5.5-19.5 | **The process is small in frame.** The brick, paper man, tiger, can and note sit in a band at about 0.42-0.62 H, roughly 20% of the frame area. The top 40% is railings and street, the bottom 30% is cloth and pavers. The ref's process fills 50-70% (`board_ref_vs_ours.jpg`, process and mechanism). | The rip (10.4 s) and the halves (11 s) are only about 12% of the frame width. The tear is easy to miss at phone size. | camera / staging |
| N7 | 0.0, 2.2, 30.5, 31.9 | **Grandma's face is smeared** on frame 0 and on the word "grandma". | The hook's first impression is a blurry face. The sharp smiling face only appears at 0.4 and 2.5 s. | mechanics (head bob speed vs motion blur) |
| N8 | 20.0-20.6 | **"Five minutes" stubs are tiny.** The pot is about 9% of the frame width; the stubs are about 1 cm white nubs with glowing tips. The frame is dominated by grandma's trouser leg and the altar. | The time-passing proof isn't legible without the caption. | camera / staging |
| N9 | 0-4, 5-19 | **Background street is a flat CG facade.** One repeated window pattern, and the "HK taxi" is a red SUV with a roof rack, not a red Toyota Crown sedan. | It is less of a giveaway than N1-N3, but it breaks "real Hong Kong" for anyone who knows it. | asset |
| N10 | 29.6-30.2 | The heritage card covers grandma's head and face, then cross-fades over her face as the camera dives. | Minor: the card is legible (red seal, "HONG KONG INTANGIBLE CULTURAL HERITAGE INVENTORY · 2014"). Shift it up or right. | captions / layout |

Positives:
- The hook works: grandma, the floral blouse and the brown leather shoe are readable in one still.
- The paper man (angry face, ink name, red stripe) and the paper tiger are both charming and clear.
- The tear is a real two-piece tear.
- The note is money.
- The tiger goes into the can and catches fire on "burn" (18.9 s).
- The soffit with cross beams and the column read as "under a highway".
- The queue stands in a line along the kerb.
- The heritage card is crisp and legible.
- The loop matches.

## Grade (measure_still.py; COMMON §5 targets)
| shot | mean | p95 | sat | warm% | verdict |
|---|---|---|---|---|---|
| Hook 1a-1b (0.1-5.0) | 0.345-0.371 | 0.80-0.85 | 0.50-0.53 | 52-62 | Mean is at or just under the 0.36 floor. **p95 is below 0.85** except at 3.0 s. This is close to the ref A1 (0.391 / 0.941 / 0.466 / 54) apart from the missing hot highlight. |
| Lines 2-4 (5.9-19.0) | **0.38-0.49** (mostly 0.46-0.48) | **0.72-0.81** | **0.33-0.48** (mostly 0.33-0.43) | 64-77 | Too bright and too flat for "shade under the flyover": the mean is over 0.44, p95 is under 0.85, and sat is mostly under 0.42. It matches the ref's A2 (0.466 / 0.903 / 0.356 / 77) on mean and sat, but has no specular or practical to reach p95. |
| 5a (20.4-21.0) | 0.35-0.38 | 0.75-0.77 | 0.54-0.55 | 60-68 | p95 is low |
| 5b (22.1-23.0) | **0.315-0.333** | 0.81-0.83 | 0.47-0.48 | 55-61 | The mean is under the 0.36 floor. Warm at 22.1 s is 60.5%, just over the 60% cap. |
| Line 6 (23.4-26.0) | **0.301-0.304** | **0.75-0.82** | 0.47-0.50 | 40 | Too dark: the mean is under 0.36 and p95 is under 0.80 at 24-26 s. Warm and cool are in range. |
| 7a (27.6-29.5) | 0.35-0.42 | 0.80-0.81 | 0.50-0.52 | 50-63 | OK. Cool is 10-15% (in range). |
| 7b (30.5-31.9) | 0.32-0.36 | 0.79-0.80 | 0.52 | 54-58 | The mean is slightly low and p95 is low |

Bottom line: no shot reaches the ref's hot highlights (p95 0.90-0.94; ours peaks at 0.85, with one 0.93 on the card). The close-ups in lines 2-4 are over-lit and flat. The wides in 5b and 6 are under-exposed.

## Top 3 changes (largest score gain)
1. **Fix the wide-shot people assets** (asset; addresses N1-N5).
   - Remove the brown spike parented to grandma's head.
   - Give the wide grandma the macro rig's light grey perm and face, and the same brown shoe material.
   - Fix the false-colour red and magenta skin on the 7a client and the line-6 row. This is a material or emissive root cause, not a grade issue.
   - Vary the row (offset clips, mixed models) and make at least the 2 nearest grandmas visibly swing shoes.
   - Add paper ash on the 7a brick.
   - Use a real paver texture scale in the wides.
2. **Re-frame and re-light lines 2-4 as the shade under the flyover** (camera + grade).
   - Push in or lower so the brick, paper man, tiger and hand fill at least 45% of the frame, with the railings at most in the top 20%. This makes the rip and the halves read at phone size.
   - Cast the soffit shadow over the cloth with the bright street behind.
   - Use a warm candle or incense practical plus specular on the brass pot and the can.
   - Targets: mean about 0.40, p95 at least 0.85, sat at least 0.42. Measured now: 0.46-0.49 / 0.72-0.81 / 0.33-0.41.
   - Lift the 5b and line-6 wides to a mean of at least 0.36.
3. **Make the mechanism frames true and sharp** (mechanics + asset).
   - A sharp contact frame on every line-2 strike (5.9 and 10.3 are translucent ghosts).
   - Keep grandma's face sharp on frame 0 and on "grandma" (2.2 s).
   - Halves fed into an OPEN jaw with the fat wedged across the fangs, held at least 1.5 s, the paper lit white.
   - Burn or remove the tiger's fold-stand.
   - Give the can a rolled rim and ribs with grey tin showing between the rust streaks.
   - Show the client's knee and cuff clearly on "never touches them" (5.9 s).

VERDICT: REWORK (no criterion ≥ 8; mean 5.6, up from 3.9)
