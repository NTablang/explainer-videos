# MOTION, CAMERA & CADENCE: preview3 (villain-v3-preview.mp4, EEVEE 720x1280, real 30 fps, 32.23 s)
Judge: independent. Earlier rounds: judging/motion-preview1.md, judging/motion-preview2.md. Root-cause list: V3_PLAN.md. Gags: script/GAGS.md.

Scratch files are in `judging/_motion_p3/`:
- `cand_motion.csv` (motion.py) and `mstats30.py`
- `ov_a.jpg` / `ov_b.jpg` (2 fps boards)
- `w_*.jpg` (10 fps strips around every action)
- `hk/*.jpg` (per-frame tiles: hook, rip, G2 snap, G3 crop, f553 pop, loop)
- `sbs_beats.jpg` (ref|ours matched by beat)
- `events_sync.json` (sfx_sync, tol 2 f, on sound/sfx_bed.wav)
- `measure_still.txt` (17 beat stills)

## Measurements (ours = per real 30 fps frame; ref = grilled ice motion.csv, same formula)
| metric | ours v3 | ours v2 | ref (P) | note |
|---|---|---|---|---|
| camera speed median / p90 (%/f) | **1.36 / 9.44** | 0.25 / 3.59 | 1.42 / 7.74 | The median now matches the ref (5.4x v2) |
| frames < 0.3 %/f (near-locked) | 21% | 55% | 9% | Mostly the hook 0-3.9 s (0.15 %/f) and the end 30.0-32.2 s (0.12-0.15 %/f) |
| frames > 4 %/f | 22% | 9% | 20% | |
| fast segments (> 4 %/f, ≥ 3 f) | 13; peaks 7.6, 20.5, 14.1, 15.0, 6.3, 6.6, 4.2, 12.7, **44.4**, **36.6**, 6.4, 9.2, 19.9 | 7 | 12; peak max **22.5** | The crane (44.4) and the yaw (36.6) are 1.6-2x faster than anything in the ref |
| single-frame jumps | **f552→553 (18.43 s): 34.9 %/f, zoom 0.79** (camera pop); f313→314: 91.7 (shoe exit smear, not camera) | – | – | |
| non-camera residual median | 1.15 | 0.69 | 2.26 | |
| frame-diff median | 9.50 | 7.07 | 13.79 | |
| loop (\|last−first\| / median step, luma 108x192) | 2.33 | – | 6.09 | Numerically loops better than the ref, but the framing of f966 does not match f0 (see D9) |
| wide-strike intervals 22-27 s (events.json) | 15,14,15,14,15,14,17,14,15 f | 15 f flat | – | Still a metronome |
| sfx_sync (tol 2 f) | 26/63 | 22/66 | – | Hero strikes f8/66/111/179/231/271/897/915 are all within 0.5 f. The f311 "fail" is a detector artifact: contact is at f310 = 10.33, the same as the sound |

## Word to picture (vo.words.json vs the 10 fps strips)
| word | t word | picture | Δ |
|---|---|---|---|
| (frame 0) | 0.0 | Medium shot: grandma, the shoe up, strike on the brick at f8 | ✓ (but the camera is locked) |
| grandma | 2.16 | strike f66; face sharp in the top-left | ✓ |
| shoe | 3.68 | strike f111 | ✓ |
| six bucks | 4.08-4.56 | note placed 4.3-4.4 after a 7.6 %/f move | ✓ |
| touches | 5.92 | T-pose client in the wide, held f162-189 | ✓ |
| paper man | 7.68 | strike f231, paper man ~35% of the frame | ✓ |
| rips | 10.32 | contact f310; tear visible f316 (10.53) | +0.2 s |
| pork fat | 12.24 | fist with the fat at the tiger 12.3 | ✓ |
| bite | 15.76 | jaw opens red with the fat across the fangs 15.6-15.9 | ✓ |
| feeds | 16.64-16.8 | hand picks the halves 16.5-16.9, pushes them in 17.0 | ✓ |
| villain | 17.6 | halves held in the jaw 17.2-18.3 (~1.1 s) | ✓ |
| burn | 18.96 | tiger in the can 18.6, flames 19.0 | ✓ |
| five minutes | 20.24-20.56 | pot of stubs held 20.0-21.4 (1.4 s, ~25% of the frame, 0.64 %/f) | ✓ |
| highway bridge | 21.84-22.32 | wide lands 21.9-22.0 out of a 44 %/f blur | ✓ timing, ✗ readability during the move |
| March | 23.44 | yaw lands on the "MARCH 5" calendar 23.4 | ✓ |
| hundreds | 24.16 | slide to the row of stalls 24.2-24.7 | ✓ |
| hours | 26.0 | the queue stares at the lens 25.8-26.8 | ✓ |
| heritage | 29.52 | card f888 (29.6) to f930 (31.0) | ✓ |
| shoe | 30.48 | strike f915 | ✓ |

## Earlier defects
| # | earlier defect | status | evidence |
|---|---|---|---|
| p2-N1 | Lines 2-4 staged as a tabletop from 60 cm, camera barely moving | **FIXED** | Paper man ~35% of the frame at 7.7 s, tiger 25-30%, halves on the brick ~45%. Seconds 7-19 run at 1.0-4.5 %/f median (v2 0.2-0.5). In sbs_beats the scale matches the ref's grill macros |
| p2-N2 | Bare forearm from mid-left with no body; shoe cropped | **PARTLY** | The shoe is fully in frame at every contact (f231-240, f270, f310). The arm is still a bare forearm entering from the top. That is G1, but its sleeve cut is never visible in the macros |
| p2-N3 | Giant out-of-focus forearm across the rub | **PARTLY** | The forearm is now sharp and the fist reads. It still crosses ~25% of the frame from the top for 3.7 s (12.3-16.0). See D3 for the skewered fat |
| p2-N4 | No hand on "feeds" | **FIXED** | Hand on the halves 16.5-16.9, pushing them into the jaw 17.0-18.3 |
| p2-N5 | "Five minutes" pot swept past | **FIXED** | Held 1.4 s at ~25% of the frame before the move |
| p2-N6 | Crane passes through grandma's head | **FIXED** (no collision) | But see D5: the crane became a 0.75 s whip |
| p2-N7 | Column centre-frame plus a 1.2 s hold | **PARTLY** | The column is at the left edge (~12% of the width), the soffit reads in the top 30%, and the stall sits bottom-left with the bus and taxi beyond. Still a 0.9 s near-hold (22.0-22.9, 0.72 %/f) rather than a slow push; the stall people are ~12% of the frame height |
| p2-N8 | Wide strikes on a 15 f metronome | **NOT FIXED** | Intervals 15,14,15,14,15,14,17,14,15 f (spread about 1 f). 7a: 16,15,18,18,18. Target was 12-22 f jitter |
| p2-N9 | 7a arc behind her head, contact invisible | **FIXED** | From behind-left the shoe comes down onto the brick at 27.7, 28.2, 28.7 and 29.3 s, all in frame |
| p2-N10 | Heritage card on a moving frame for 0.73 s | **FIXED** | 1.4 s (29.6-31.0). The camera has settled by 30.0; only the first 0.3 s overlaps the 4-5 %/f descent |
| p2-N11 / p1-1 | Contact at the frame edge, inside the caption band | **PARTLY** | Contact is now at x 0.55-0.75 (no edge crop). It still lands at y ≈ 0.72-0.80, so the caption sits on the shoe and paper man at f8, 66, 111 and 915 |
| p1-5 | Dead time 10.7-12.4 | **FIXED** | 2.5-2.9 %/f, with the halves sliding apart, then the move to the tiger |
| p1-14 | Unmotivated slide 3.9-4.3 | **FIXED** | Now a motivated 7.6 %/f move onto the note on "six bucks" |

## Scores (1-10 vs refs)
| sub-criterion | v1 | v2 | v3 |
|---|---|---|---|
| Hook motion, first 2 s (process instantly visible) | 4 | 7 | **7** |
| Hero action and mechanism shown physically in motion | 3 | 4 | **7** |
| Camera path: one continuous, readable move | 5 | 6 | **6** |
| Camera life and energy vs ref | 5 | 5 | **7** |
| Word-to-picture timing (cadence) | 5 | 7 | **8** |
| Secondary motion and world life | 3 | 5 | **6** |
| Ending and loop | 6 | 8 | **7** |
| Gags (G1/G2/G3, graded separately) | – | – | **5** (G1 4, G2 6, G3 5) |

### Gags
- **G1 floating shoe arm: 4.**
  - In the hook and end the forearm's root is hidden behind her knee, so in a still it reads as her own arm. The joke never lands.
  - In the G2 wide (5.3-6.6 s) it lies alone on the cloth edge with no grandma in frame. That reads as a stray shoe, not a gag.
- **G2 T-pose client: 6.**
  - It reads instantly, sharp, held f162-189 (0.9 s). It is the funniest frame in the film.
  - The snap-out is ruined by D2, a rubber arm, and it starts during a 14 %/f whip. So the snap is a 10-frame smear, not 1-2 frames.
- **G3 queue stares: 5.**
  - The stare reads at full resolution (f776-796: every queue face turned to the lens).
  - At phone size the faces are ~3% of the frame height.
  - The camera is still blurring (9.2 %/f) until 25.6 s, so the settled stare lasts ~0.7 s. The floating umbrellas around it also look broken, which dilutes the "intentional" read.

## New / remaining defects
**D1. 5.0-5.43 s and 6.43-7.07 s: G2 is staged as an out-and-back trip.**
- What is wrong: a 20.5 %/f whip goes out from the note macro to a low wide under the soffit, then a 14.1 %/f whip comes back. Grandma is not in that wide.
- Why it matters: two whips in 2 s for one line feels like a cut away and back. The viewer loses the stall: who is beating, where is grandma?
- Root cause: camera and staging.

**D2. 6.37-6.70 s (f191-201): the client's arm stretches like rubber.**
- What is wrong: during the snap-out his left arm stretches ~1 m from the shoulder down to the cloth (f191), then up past the lens across his face (f193-198). This is not in GAGS.md.
- Why it matters: it reads as a rigging bug, and it hides his face on "touches them".
- Root cause: mechanics. The arm IK/target is still keyed toward the note position while the T-pose blends to idle.

**D3. 12.3-16.0 s: the fat strip skewers the tiger's head.**
- What is wrong:
  - The white strip passes through the tiger's head and sticks out the back of the head, instead of being rubbed on the mouth.
  - The fist barely moves: the strokes are ~3-5% of the frame width for 3.7 s.
  - All 6 fat_rub sync events fail by 3-5 f, because the picture motion is too small to measure.
- Why it matters: "rubs pork fat on its mouth" reads as "a stick through a paper tiger" until the jaw opens at 15.6.
- Root cause: mechanics and asset (strip placement, stroke amplitude).

**D4. 18.40→18.43 s (f552→553): a 1-frame camera pop.**
- What is wrong: the frame shifts ~15% and zooms 0.79 in one frame, right as the tiger is lifted.
- Why it matters: it reads as a jump cut inside the "one continuous camera".
- Root cause: camera (a keyframe discontinuity or constraint switch).

**D5. 21.27-22.03 s: the "crane" is a 0.75 s whip.**
- What is wrong: it peaks at 44.4 %/f, 2x the ref's fastest move (22.5). "Under a highway" is pure blur, and the straight-up rise in the script is unreadable.
- Why it matters: the one big spatial reveal feels like a smash cut, and the viewer gets the bridge only from the 0.9 s hold.
- Root cause: camera timing.

**D6. 22.9-23.4 s: the yaw to line 6 peaks at 36.6 %/f** (1.6x the ref max).
- What is wrong: mid-whip the near column fills ~50% of the frame (f693). The yaw back (26.9-27.4, 19.9 %/f) is within the ref range.
- Root cause: camera.

**D7. 23.4-27.0 s: line 6 is stop-start, not the planned slow lateral dolly.**
- What is wrong: the sequence is a 0.8 s near-hold on the calendar (0.47 %/f), a 6.4 %/f slide, a 0.4 s hold, a 9.2 %/f slide, then a hold on the queue.
- Why it matters: three gear changes in 3.6 s, and the G3 stare starts inside a blur.
- Root cause: camera.

**D8. 0.0-3.9 s and 30.0-32.2 s: the camera is locked (0.12-0.16 %/f) on a medium shot.**
- What is wrong:
  - Hand + shoe are ~15-20% of the frame against the planned ≥ 50% macro.
  - The ref moves 12-15 %/f inside its first second.
  - These two stretches are why 21% of our frames are near-locked against the ref's 9%.
- Why it matters: the hook is readable but static. Only the arm moves.
- Root cause: camera.

**D9. Frame 0 and the loop.**
- What is wrong:
  - f0 alone carries a large out-of-focus blob (her real arm or fan) at the lower left, gone by f1. It pops on the first frame, which is also the thumbnail.
  - f966 is framed tighter and higher than f0: her face is centred and ~1.4x bigger. So the loop seam shows a visible reframe even though the luma loop ratio is good.
- Root cause: camera (end keyframe ≠ frame 0) and mechanics (motion blur sampling the pre-roll).

**D10. 10.33→10.53 s: the paper tears late.**
- What is wrong: the tear appears at f316, 6 frames after contact (f310) and after the shoe has already left (f314), so it rips "by itself". The rip sound sits on the contact.
- Root cause: mechanics timing (minor).

**D11. Sync clusters (mostly the audio lens's call).**
- halves_into_jaw: sound +9 f after the push at 17.0.
- 7a strike f830: +3 f visual vs the sound at 27.79.
- Wide and row strikes in line 6 fail where the camera moves mask the spikes. The hero grandma's wide strikes keep sounding while she is off-screen for all of line 6.

## Top 3 changes
1. **Smooth the big moves without losing energy.**
   - Kill the f552→553 pop.
   - Re-time the crane as a 1.2-1.5 s eased rise, peaking ≤ 20 %/f, landing on "bridge" (22.3), with a slow push instead of the 0.9 s hold.
   - Cap the yaws at ≤ 25 %/f.
   - Make line 6 one continuous 1-2 %/f lateral dolly, with G3 on a settled frame.
2. **Fix G2 and the rub mechanics.**
   - Keep the T-pose inside a single slower pull-back that keeps grandma or her floating arm attached to the stall in frame, not a whip out and back.
   - Fix the snap-out arm stretch at its source (the arm/IK control) so the snap is truly 1-2 frames.
   - Put the fat strip ON the lips, not through the head, with 3-4 strokes of ≥ 10% frame travel.
3. **Give the hook and the loop a moving camera.**
   - 0-2 s: a push from the medium shot to a ≥ 40% hand+shoe macro (≥ 1 %/f), with the contact above the caption band. This also reveals G1's sleeve cut.
   - Remove the f0 blob, and make f966's framing equal f0.
   - Jitter the wide strikes to 12-22 f.

VERDICT: REWORK
