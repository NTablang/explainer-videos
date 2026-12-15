# Judge: VISUAL FIDELITY & OBJECT TRUTH, FINAL
Candidate: `renders/villain-v4-final.mp4`. ffprobe: 1080x1920, 30/1 fps, 967 frames, 32.233 s, 16.0 Mb/s. Primary ref: Grilled Ice Cubes (1080x1920, 29.97 fps, 29.07 s).
This is the shipped cut, so noise and resolution are judged too.

Evidence (all in `judging/_visual_final/`):
- `board_a.jpg` and `board_b.jpg`: 2 fps contact boards of the final.
- `pboard_b.jpg`: the same board made from preview 4.
- Strips at 10 fps:
  - `strip_note.jpg` (3.8-5.4)
  - `strip_lens.jpg` (16.7-17.4)
  - `strip_crane.jpg` (21.2-22.4)
  - `strip_loop.jpg` (31.0-32.2)
- `loopb.jpg`: f963, f966, f0 and f2.
- `sbsboard.jpg`: 8 beats taken from the side-by-side, ref LEFT and ours RIGHT.
- `full/`: 26 full-res beat stills.
- `crops/`: 100% crops of the tiger, queue, bridge people, heritage card and paper man.
- `grade.txt`: measure_still.py on all 26 stills.

## Is it the same animation as preview 4?
**Yes.** I compared all 64 frames at 2 fps (final vs preview 4, both downscaled to 180x320). The mean L1 is 0.005-0.010 on every frame, so nothing was re-staged. Every preview-4 defect that comes from staging, mechanics or camera is still there. Only the render quality changed, plus the composited heritage card.

## Scores (1-10 vs the reference)
| criterion | p1 | p2 | p3 | p4 | **final** |
|---|---|---|---|---|---|
| Hero recognition in one still, sound off | 3 | 6.5 | 7.5 | 7.5 | **7.5** |
| Asset fidelity and materials | 3.5 | 5.5 | 6.5 | 7 | **7** |
| Mechanism shown physically | 4.5 | 6.5 | 7 | 7.5 | **7.5** |
| Model-sheet and character continuity | 3 | 5 | 6 | 6.5 | **6.5** |
| World context and anchors | 4 | 5.5 | 7 | 7 | **7** |
| Hero size and composition vs the ref | 4 | 5 | 7 | 7.5 | **7.5** |
| Wides 5b-7a | 4.5 | 5.5 | 6 | 7 | **7** |
| Grade vs COMMON §5 | 5 | 5.5 | 7 | 7 | **7** |
| Render quality: noise, resolution, compositing (final only) | – | – | – | – | **8.5** |
| **Mean** | 3.9 | 5.6 | 6.75 | 7.1 | **7.2** |
| Glitch (G1 only) | – | – | 5 | 7 | **7** |

**Render quality (8.5).**
- The 32-spp render is clean. The median high-pass residual is 0.25 DN on the close-ups (9.0, 13.7, 29.5, 2.3), and there is no firefly or denoiser smear.
- At 1080 you can read the 陳大文 ink, the brick grain, the leather and the rust as well as the ref's ice and coals.
- The heritage card (about 29.57-30.9 s, about 1.3 s) is crisp, legible and clear of her face.
- Two things keep it below 9:
  - The shoe smears still read as brown fur (1.2, 5.9, 10.3).
  - The 1080 detail exposes asset weaknesses that the 720 preview hid (F1-F3 below).

## Preview-4 defects: still present in the final?
| # | p4 defect | final | evidence |
|---|---|---|---|
| V1 | No client in any close-up. The note flies in with no hand, and nobody is there to be "not touched". | **STILL PRESENT** | `strip_note.jpg`: the note enters from frame right at 4.1-4.2 with no hand. Board 5.5-6.6 shows only the shoe, the brick and the pot. |
| V2 | On "a grandma" (2.0-2.4) her face is out of frame | **STILL PRESENT** | Board 1.0-3.5 shows only her forearm and the shoe. Her face is visible only at f0 and in the loop end. |
| V3 | The rub fist enters from the upper RIGHT and never grips the fat | **STILL PRESENT, and worse at 1080** | Board 12.5-15.0. `crops/tiger.png`: at full res the "fat" is a smooth white plastic band with a pink stripe, wrapped across the tiger's cheek and neck, not in its mouth. The fist hovers to its right. |
| V4 | The feed arm passes the lens | **STILL PRESENT** | `strip_lens.jpg` 17.0-17.1: a blurred pink forearm covers about 60% of the frame. |
| V5 | A paper man flies onto the brick by itself | **STILL PRESENT** | `strip_crane.jpg` 21.4-21.5: a white sheet flies in front of her black trousers with no hand. |
| N11 | An intact paper man is back after the burn | **STILL PRESENT** | `full/t30.0.png`: intact man on the brick, no ash. |
| V6 | The can is still in full flame after "five minutes" | **STILL PRESENT** | Strip 21.5-22.3, and the 7a flame at 30.0. |
| V7 | The empty brick fills the bottom of the five-minutes shot | **STILL PRESENT** | Board 20.0-20.5: a defocused brick covers about 30% of the frame. |
| V8 | In 7a the column dominates and grandma is small | **STILL PRESENT** | Board 27.5-29.0. |
| V9 | Close-up p95 too low, warm too high | **STILL PRESENT** | Values below. |
| V10 | Line-6 saturation low | **STILL PRESENT** | sat 0.341 at 23.4, 0.348 at 24.2, 0.374 at 25.3 (target ≥ 0.38). |
| N3 | Arm axis (the rub arm comes from the right) | **STILL PRESENT** | Same as V3. |
| N5 | The torn halves read as blocks, and the hand covers the jaw | **STILL PRESENT (minor)** | Strip 16.9-17.3. |
| N9 | Queue: one male model in hoodie colour swaps | **STILL PRESENT, more visible at 1080** | `crops/queue.png`: the same face, haircut and hoodie, repeated 8 or more times. |
| N12 | Shoe smears read as brown fur | **STILL PRESENT** | Board 1.0, 2.5, 8.0. |
| p3 N9 | Flat facades; a single-deck coach, not an HK double-decker | **STILL PRESENT** | `full/t22.3.png` |
| G2 / G3 / fan | Deleted gags | **No trace** | The 5.0-7.1 shots stay on the strike macro. The queue faces don't track the lens. There is no fan. |
| N1, N2, N6, N7, N8, N10 | Fixed in p4 | **Still fixed** | |

## New defects (visible only at final resolution)
| # | time | what is wrong | why it matters to a viewer | root cause |
|---|---|---|---|---|
| F1 | 12.4-16.0 | At 1080 the pork fat is plainly a glossy plastic band strapped across the tiger's cheek and neck, intersecting the head outline. There is also a pale translucent oval on the tiger's belly (`crops/tiger.png`). | "Pork fat" now reads as a bandage or gag. The oval looks like a texture error. | asset / mechanics |
| F2 | 22.3 | The coach's tyres render as white or grey discs with no black rubber (`full/t22.3.png`). | In the one establishing wide, the bus looks like a toy or a placeholder. | asset (material) |
| F3 | 29.5-30.3, and 0.3-1.3 | At full res G1's detached floral sleeve shows as a hollow fabric cylinder hovering at her knee (`full/t30.0.png`). | It is still quiet, but at 1080 it is easier to catch than in the preview. Not a separate defect: it lowers the glitch's "accidental" feel a little. | staging |

## Grade (measure_still.py on the final; same values as p4 to within ±0.01)
| shot | mean | p95 | sat | warm% | verdict |
|---|---|---|---|---|---|
| Hook (1.2, 2.3) | 0.39-0.41 | 0.86-0.87 | 0.54 | 69-70 | In target |
| 1b note (4.6) | 0.417 | **0.741** | 0.467 | **74.6** | p95 low, warm high |
| Touches (6.0) | 0.445 | 0.849 | 0.430 | 68.9 | Borderline |
| Line 2 (7.7, 9.0, 10.4) | 0.35-0.42 | **0.74**-0.89 | 0.44-0.53 | **73-78** | Too warm; 7.7 p95 low |
| Line 3 (12.2-15.8) | 0.37-0.43 | **0.78-0.81** | 0.45-0.60 | **72-84** | p95 low, too warm |
| Line 4 (16.4-19.0) | 0.36-0.44 | **0.78-0.83** | 0.44-0.58 | 63-74 | p95 low |
| 5a pot (20.3) | 0.451 | **0.748** | 0.434 | 71.3 | Mean over, p95 low |
| 5b bridge (22.3) | 0.414 | 0.793 | 0.394 | 49.4 | Borderline p95 |
| Line 6 (23.4-26.0) | 0.38-0.43 | 0.81-0.90 | **0.34-0.44** | 46-58 | Sat low at 23.4-25.3 |
| 7a and 7b (27.5-31.5) | 0.42-0.45 | 0.86-0.91 | 0.42-0.47 | 58-63 | In target (31.5 mean 0.45 is a little over) |

## Loop
f966 vs f0: L1 = 0.035, against 0.026 for f965-966 and 0.039 for f0-f1. The framing is the same and the cut is seamless (`loopb.jpg`).

## Glitch (G1): 7
- It is played straight: her face stays calm and smiling, and nothing points at it.
- At 31.0-32.2 the sleeveless forearm rises out of her lap and lifts the shoe high, which reads as a leg kick. It's mildly confusing but deadpan.
- It is held at 7 because the unlisted self-flying paper man (V5) is still a second "rig accident". At 1080 the floating sleeve (F3) is a little more visible.

## Ref vs ours (`sbsboard.jpg`)
- **Close-ups match the ref's scale and material level.**
- **People beats:** the ref uses tight, well-made single-person mid-shots (19.2, 22.3). Ours puts the client only in wides, at about 10% of the frame height.
- **Hot practical:** the ref always has glowing coals. Our mid-film close-ups have no hot point, so p95 sits at 0.74-0.83.

## Top 3 changes
1. **Client in the close-ups, and her face on "grandma" (V1, V2).** His hand lays the note in frame, and his knee and hand sit at frame right on "never touches them". Finish the push-in at about 2.5 s with her face still top-left.
2. **Fix the line 3-4 hand and the fat (V3, F1, V4).**
   - The arm comes from the upper left, and the fat is pinched in her fingers and sits inside the open jaw, with a fatty, translucent material.
   - Re-path the feed arm so it stays clear of the lens.
3. **Ritual continuity and the hot practical (V5, N11, V6, V9).**
   - Delete the self-flying paper man.
   - Show ash (or a hand laying a new sheet) in 7a, and let the can die to smoke after the stubs.
   - Add a hot point (glowing incense tips or a candle) to lift close-up p95 to 0.85 or more, and trim line 2-3 warm to 70% or less.

VERDICT: REWORK (no criterion ≥ 8 except render quality; mean 7.2; glitch 7). The render is ship-clean. The remaining gap is staging and mechanics, unchanged since preview 4.
