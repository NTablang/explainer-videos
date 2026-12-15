# Judge: VISUAL FIDELITY & OBJECT TRUTH, preview 1
Candidate: renders/villain-v1-animatic.mp4 (32.23 s, EEVEE 360x640 8 spp upscaled). Primary ref: Grilled Ice Cubes (refs/videos/grilledice_RLshmRQ4sCw.mp4).
Previous rounds: none (first round). The heritage stamp card is missing, as expected; it is not scored.

Evidence (all in `judging/_visual_p1/`):
- `cand_board_a.jpg`, `cand_board_b.jpg`: 2 fps, 0-16 s and 16-32 s
- `ref_board_a.jpg`, `ref_board_b.jpg`
- `board_ref_vs_ours.jpg`: the reference on top and ours below, matched by beat: hook, process, mechanism, flip, crowd, twist, payoff
- `strip_hook.jpg`: 10 fps, 0-4.8 s
- `shoe_30fps.jpg`: every frame from 0.5 to 1.0 s
- `beats/h1..h7.jpg` and `beats/b_<t>.png`: 29 beat stills at 540x960
- Grade: measure_still.py on all 29 stills. The numbers are below.

## Scores (1-10 vs the reference; 10 = as good as Grilled Ice)
| criterion | score |
|---|---|
| Hero recognition in one still, sound off (shoe, grandma, paper man, tiger, can, note) | 3 |
| Asset fidelity and materials | 3.5 |
| Mechanism shown physically (strike, never-touches, rip, pork fat, feed, burn) | 4.5 |
| Model-sheet and character continuity (sleeve, hand side, props) | 3 |
| World context and anchors (flyover shade, client, column in close-ups) | 4 |
| Hero size and composition vs the ref (hands and process fill the frame) | 4 |
| Wides 5b-7a (highway bridge, queue, March) | 4.5 |
| Grade vs COMMON §5 targets | 5 |
| **Mean** | **3.9** |

## What a first-time viewer gets (sound off, phone size)
- 0-4 s: "an altar box and a red cloth with a brick and a paper doll". No grandma and no shoe can be read.
- 5-20 s: "a toy tiger and a cow-print cup on a red rug; a disembodied arm does things". The tiger, the paper man and the fire read.
- 21-29 s: "people sitting under a car park".
- 30 s: an old lady's face finally appears.

The reference shows a person doing the odd process in close-up from frame 0, and hands with the food fill 50-70% of the frame. Ours shows props in an empty set.

## Defects
| # | time | what is wrong | why it matters | root cause |
|---|---|---|---|---|
| 1 | 0.0-4.2 | **The shoe is never readable.** Each strike is a 2-3 frame smear (`shoe_30fps.jpg`: frames 0.70-0.73). At contact it is a flat grey bent slab, not a brown leather shoe (`b_3.7`, `b_9.0`, `b_30.5`). | "Beat them with a shoe" is the whole hook and the title object. Nobody can name it from any still. | asset + mechanics (no readable hold frame) |
| 2 | 0.0-28 | **There is no grandma until 28.6 s.** On "a grandma" (2.2 s) the frame is an altar box plus an arm smear. Frame 0 has no hand or shoe at all (`b_0.1`), against the plan's "hand + shoe fill ≥ 50%, her grey head in the top-left". | The hook's subject is missing. The ref puts the vendor's hands in frame 0 and his face by 1 s. | staging / camera |
| 3 | 13.5-17.8 | **The arm is a bare, smooth, mannequin-pink limb** with no green floral sleeve. It enters from the upper RIGHT at 15.8 s, the upper LEFT at 16.8 s and straight down at 17.6 s. At 30.5 s her sleeve is white, but the 28.6 s wide shows a green floral blouse. | It reads as "a giant's arm", not grandma's hand. Identity and continuity break, against the locked model sheet. | asset + staging |
| 4 | 5.9-20 | **The client is never in any prop shot.** "But she never touches them" (5.9 s) shows only props, with no knees, cuff or stool. | The core contrast ("never touches them") is told, not shown. | staging / camera |
| 5 | 4.2-29.5 | **The "rusty tin can" reads as a cow-print or marble cup** (brown/white blotches) in every shot. | It is a recognisable wrong object. In the 21-22 s wide it looks like a mug. | asset (material) |
| 6 | 12.2-15.8 | **Pork fat is invisible on "pork fat"** (12.2 s, no fat in frame). At 15.8 s there is a tiny pink speck at the mouth. The "jaw jammed open" is not legible. | This is a whole sentence of mechanism with no picture. | asset scale + staging |
| 7 | 16.8-17.6 | **The torn halves are not shown going into the jaw.** At 16.8 s they still lie on the brick; at 17.6 s a white strip hangs under the tiger as it drops. | "She feeds it your villain" is not physically clear. Hold the stuffing ≥ 1.5 s. | mechanics / timing |
| 8 | 4.4-29.5 | **The banknote has a red flame-shaped smear** across its corner in every shot, and its face is a blank green card. | It reads as "a playing card with blood", not money. "Six bucks" is unsupported. | asset |
| 9 | 0-3.7 | A **floating white capsule** hangs in mid-air left of the altar (about x 0.08, y 0.25 H). The altar box dominates the frame, larger than every hero prop. | It is a visible error, and the wrong hero. | asset / layout |
| 10 | 0-20.6 | **No flyover shade in any close-up.** There is no soffit edge, the props are evenly lit like open sky, and the red cloth fills 40-60% of the frame. | Lines 1-5a lose the "under a highway bridge" world and the depth the ref gets from practicals and steam. | grade / lighting / camera |
| 11 | 22.1 | **The "highway bridge" stall is tiny** (people ≈ 10% of frame height). The column has a black rounded cap that reads as a chimney or bin, not concrete. The double-decker is a flat white-red box. | The payoff wide doesn't sell "under a highway". The stall must stay the hero (≥ 25-40% of the width). | camera / asset |
| 12 | 23.4-27 | **"Every March": only a small "5" is legible.** The MARCH header is unreadable. The "queue" is about 25 people on red stools, many rendered as black silhouettes or with blown white shirts. No grandmas are visibly swinging shoes at the other altars. The lanterns are flat red diamonds. The paving is a noisy red-brown mottle, not brick. | "Hundreds queue for hours" reads as "a few dozen sitting". The date fact is not delivered visually. | asset / staging |
| 13 | 27.6-29.5 | In the 7a descent, grandma holds no shoe and the client crouches stiffly. There is no paper ash on the brick. | The loop's setup is weak. "Shoe and all" lands on a smear again (30.5 s). | staging / mechanics |
| 14 | 30.5-32.2 | The loop frame differs from frame 0. Paper man gone and stubs are logical, but frame 0 still lacks the hand and shoe, so the loop echo is "altar + brick" rather than the hook action. | The replay is less seamless. | staging |

Positives:
- The paper man is clearly a paper man with an ink name.
- The rip at 10.3 s is visible as two halves.
- The tiger reads as a tiger, in side profile.
- The can fire with sparks reads.
- The incense stubs at 20.4 s are visible.
- The 5b soffit with cross beams and columns does say "under a structure".
- The client and grandma are in profile in 7a, in the right left/right order.

## Grade (measure_still.py; targets from COMMON §5)
| shot | mean | p95 | sat | warm% | target / verdict |
|---|---|---|---|---|---|
| Close-ups, lines 1-4 (0.1-19 s) | 0.41-0.51 (mostly ~0.49) | **0.72-0.87** | 0.42-0.54 | **52-94** (lines 2-3: 89-94) | Target mean 0.36-0.44, p95 0.85-0.95, warm 45-70. **Too bright and flat, too red.** |
| 5a (20.4-21) | 0.47-0.49 | 0.81-0.84 | 0.49-0.53 | 68-71 | p95 is low and the mean is high |
| Wides 5b-6 (22-26) | 0.31-0.38 | **0.76-0.85** | 0.43-0.47 | 45-50 | 23.4 s mean 0.314 is below 0.36; p95 is below 0.80 at 23-26 s |
| 7a (27.6-29.5) | 0.38-0.41 | 0.80-0.84 | 0.51 | 49-63 | Roughly OK |
| 7b (30.5-31.9) | 0.50 | 0.82-0.87 | 0.43-0.46 | 51-55 | Mean too high |

The ref's A1 hook measures 0.391 / 0.941 / 0.466 / 54%. Ours has no bright practical or specular: the p95 shortfall means no hot highlights. The ref uses coals, steel and steam.

## Top 3 changes (largest score gain)
1. **Rebuild the hook and props around grandma and a real shoe** (asset + staging).
   - Use a real brown leather shoe asset with a readable 4-6 frame peak hold, sole and heel visible, plus a contact frame. Note: the plan's 1/30 s exposure smear kills it.
   - Put her grey head and floral sleeve in frame 0, from the upper left every time.
   - Put the client's knees and green stool in every prop shot (5.9-20 s).
2. **Fix object truth on the props.**
   - A real rusty can material instead of the cow print.
   - An aged, sleeved hand instead of the bare mannequin arm.
   - A banknote with a white border and portrait oval, and no red smear.
   - Delete the floating capsule.
   - A visible pork-fat strip held ≥ 1.5 s on "pork fat", and the halves stuffed into the jaw on "feeds".
   - Concrete column tops, brick paving in the wides, and a legible MARCH calendar.
3. **Light and frame the stall as shade under the flyover.**
   - Soffit edge and bright street in the close-ups.
   - Candle and incense practicals plus specular for p95 ≥ 0.85.
   - Mean down to ~0.40, and tighter framing so the red cloth is < 35% of the frame (warm 45-70%).
   - In 5b, raise the stall to ≥ 25% of the frame width.
   - In line 6, show a real queue standing and sitting along the kerb, with shoe-swinging grandmas at the near altars.

VERDICT: REWORK
