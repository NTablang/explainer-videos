# MOTION, CAMERA & CADENCE: preview4 (villain-v4-preview.mp4, EEVEE 720x1280, real 30 fps, 967 f, 32.23 s)
Judge: independent. Earlier rounds: motion-preview1/2/3.md. Root-cause list: V4_PLAN.md. Gags: script/GAGS.md (G1 only).

Scratch files are in `judging/_motion_p4/`:
- `cand_motion.csv` (motion.py) and `mstats.py`
- `ov_a.jpg` / `ov_b.jpg` (2 fps boards)
- `w_*.jpg` (10 fps strips: open, six, l2, rip, fat, feed, crane, l6, end)
- `pop_full.jpg` (f509-514), `lift30.jpg` (f546-573 at 30 fps), `incense30.jpg` (f598-611), `fat_full.jpg`, `loop_full.jpg` (f0, f1, f966, f950, f915)
- `sbs_beats.jpg` (ref LEFT | ours RIGHT, matched by beat)
- `sync.txt` / `events_sync.json` (sfx_sync, tol 2 f, on sound/sfx_bed.wav)
- `measure_still.txt` (21 beat stills)

## Measurements (ours = per real frame; ref = grilled ice motion.csv, same formula)
| metric | ours v4 | ours v3 | ref (P) | note |
|---|---|---|---|---|
| camera speed median / p90 (%/f) | **1.27 / 7.51** | 1.36 / 9.44 | 1.42 / 7.74 | Matches the ref |
| frames < 0.3 %/f (near-locked) | **2.2%** | 21% | 8.8% | No near-locked run ≥ 0.4 s anywhere (the ref has two) |
| frames > 4 %/f | 17.1% | 22% | 19.6% | |
| fast segments (> 4 %/f, ≥ 3 f) | 9; peaks 6.9, 9.9, 14.3, 4.4, **34.9**, 12.6, 14.2 (crane), 12.6 (yaw), 8.3 (yaw back) | 13; max 44.4 | 12; max 22.5 | Every real camera move is now ≤ 14.3, below the ref's max. The 34.9 is not a camera move (see N1) |
| single-frame jumps | f512→513 (17.10 s) 34.9 %/f, zoom 0.82. Cause: an out-of-focus forearm covers ~75% of the frame f510-513, so the estimator is fooled; the background is continuous f509→f514 | f552→553 camera pop | – | |
| residual median / frame-diff median | 1.17 / 9.17 | 1.15 / 9.50 | 2.26 / 13.79 | Less world motion inside the frame than the ref (the ref has steam and smoke everywhere) |
| crane (21.07-22.10 s) | 1.03 s, peak 14.2 %/f | 0.75 s, 44.4 | – | |
| yaw left / yaw back | 12.6 / 8.3 %/f | 36.6 / 19.9 | – | |
| line 6 (23.5-26.5 s) | 1.0-1.33 %/f every half second, one continuous move | stop-start | – | |
| end push (29.5-32.2 s) | 0.6-0.9 %/f, lands on the f0 framing | locked 0.12 | – | |
| wide-strike intervals | crane wide 668→682 (14 f); 7a 843, 864, 878, 897, 915 = 21, 14, 19, 18 f (spread 7 f) | 15 f metronome | – | Jittered |
| sfx_sync (tol 2 f) | 32/73 | 26/63 | – | All 13 hero strikes (f8 to f915, incl. the 7a f843/864/878) are within 0.5 f. Most fails are row strikes ≤ 10k px, where the detector finds noise |
| grade (measure_still) | mean 0.355-0.449, sat 0.345-0.562 | – | 0.377 / 0.462 | In band; for the visual lens |

## Word to picture (vo.words.json beats vs the 10 fps strips)
| word | t | picture | Δ |
|---|---|---|---|
| (frame 0) | 0.0 | Medium shot: grandma's face top-left, shoe raised; camera already pushing (1.1 %/f); strike f8 | ✓ |
| grandma | 2.16 | strike f66 | ✓ |
| shoe | 3.68 | strike f111; shoe ~35% of the frame width | ✓ |
| six bucks | 4.08-4.56 | 6.9 %/f move onto the note + can, held 4.4-5.1 | ✓ (but the note is already lying there, see N8) |
| touches | 5.92 | strike f179 | ✓ |
| paper man | 7.68 | strike f231, paper man ~30% of the frame | ✓ |
| rips | 10.32 | tear visible f309-312, shoe on the paper f311 | ✓ (D10 fixed) |
| pork fat | 12.24 | 14.3 %/f move to the tiger, fat on the face 12.3 | ✓ |
| tiger | 13.7 | tiger ~35% of the frame | ✓ |
| bite | 15.76 | jaw opens 15.4-15.5, fat across the fangs 15.6-15.9 | ✓ (-0.3 s) |
| feeds | 16.64-16.8 | hand picks the halves off the brick 16.3-16.9 | ✓ |
| villain | 17.6 | hand + halves at the tiger 17.3-18.4; the jaw is hidden under her fist | ~ |
| burn | 18.96 | tiger into the can f565, flames f569-570 | ✓ |
| five minutes | 20.24-20.56 | sticks burn down to stubs f604-610 with smoke, held to 21.0 | ✓ (good: the time passing is shown physically) |
| highway bridge | 21.84-22.32 | crane lands on the wide 21.9 (soffit, bus, stall) | ✓ |
| March | 23.44 | yaw lands on the MARCH 5 column 23.3 | ✓ |
| hundreds | 24.16 | queue along the kerb, a seated man in front | ✓ |
| hours | 26.0 | ~45% of the frame is empty brick; the queue is a far band ~4-6% of the frame height | ✗ (N4) |
| heritage | 29.52 | card f888 (29.6) to ~f930 (31.0) on a slow push | ✓ |
| shoe | 30.48 | strike f915 | ✓ |

## Earlier defects
| # | earlier defect | status | evidence |
|---|---|---|---|
| p3-D1 | G2 out-and-back whip 5.0-7.1 s | **FIXED** | G2 is gone. A small out-and-back remains: 3.9-4.4 out to the note (6.9 %/f), then 5.1-5.6 back to the brick (9.9 %/f). It is inside the ref range and motivated by "six bucks" |
| p3-D2 | Client's arm stretches like rubber | **FIXED** | No client limb appears anywhere in 5-7 s, and no stretched limb in any strip. (The client's knees are not there either, see N7) |
| p3-D3 | Fat strip skewers the tiger; tiny fist strokes | **PARTLY** | It no longer sticks out the back of the head. But 12.3-15.3 the strip is a fixed white bar across the tiger's face, poking out on both sides like a muzzle. The fist bobs ~8-12% of the width beside it and at times is not even touching it (f405: the fist is below-right of the strip's end). It reads as "a bandage on the face", not "rubbing the lips". 4 of 6 fat_rub events fail sync by 2.1-3.7 f |
| p3-D4 | f552→553 camera pop | **FIXED** | 18.0-18.5 s max 3.8 %/f; the tiger lift is continuous (lift30.jpg) |
| p3-D5 | Crane = 0.75 s, 44 %/f whip | **FIXED** | 1.03 s, peak 14.2 %/f. It lands on "highway bridge" at 21.9 with a 0.6 s slow settle (0.9 %/f) before the yaw |
| p3-D6 | Yaw peaks 36.6 %/f | **FIXED** | 12.6 %/f. The near column still crosses ~35% of the width mid-yaw (22.8-23.1), but it is blurred and brief |
| p3-D7 | Line 6 stop-start | **FIXED** (mechanics) / new composition problem N4 | One continuous 1.0-1.33 %/f lateral move 23.5-26.5 s, no gear changes |
| p3-D8 | Hook and end locked | **FIXED / PARTLY** | 0-2 s pushes at 1.08-1.30 %/f, and the end pushes at 0.6-0.9. But the planned ≥ 40% hand+shoe macro never happens: hand + shoe are ~12-15% of the frame at f9/66/111. And 2.0-3.5 slows to 0.55 %/f with the shoe out of the top of the frame 2.9-3.6 (N5) |
| p3-D9 | f0 blob; f966 ≠ f0 framing | **FIXED** | f0 ≈ f1 (no blob), and f966 is the same framing as f0 (loop_full.jpg). A prop-state seam remains: N9 |
| p3-D10 | Tear late | **FIXED** | Tear visible f309-312, while the shoe is on the paper at f311 |
| p3-D11 | Sync clusters | **PARTLY** | halves_into_jaw is still +6.2 f: the picture peak is the arm wipe (N1), not a push into the jaw. The 7a strikes now pass. Hero-off-screen strikes were not heard in line 6 (audio lens to confirm) |
| p2-N8 | Metronome wide strikes | **FIXED** | 7a intervals 21/14/19/18 f |
| p2-N11 | Contact inside the caption band | **FIXED** | Contact y ≈ 0.55-0.68 at f9/66/111/231/311; the caption sits at y ≈ 0.78 |
| V4 RC0 | Any trace of the T-pose or the queue stare | **NONE FOUND** | No T-pose, and no faces turned to the lens in 23.4-27.0 |

## Scores (1-10 vs refs)
| sub-criterion | v2 | v3 | v4 |
|---|---|---|---|
| Hook motion, first 2 s (process instantly visible) | 7 | 7 | **7** |
| Hero action and mechanism shown physically in motion | 4 | 7 | **6** |
| Camera path: one continuous, readable move | 6 | 6 | **8** |
| Camera life and energy vs ref | 5 | 7 | **8** |
| Word-to-picture timing (cadence) | 7 | 8 | **8** |
| Secondary motion and world life | 5 | 6 | **6** |
| Ending and loop | 8 | 7 | **8** |
| Glitch (G1, house style) | – | 5 | **7** |

- **Hero action: 6.** The strikes and the rip are 8-level. Lines 3-4 drag the score down:
  - the fat muzzle (D3)
  - the arm wipe across the lens on "feeds" (N1)
  - the jaw hidden under the fist on "villain" (N2)
  - the tiger tossed out of the top of the frame (N3)
- **Glitch G1: 7.**
  - It is quiet and unforced. The floral forearm swings out from behind her knee at f0, at 29.6-32.2 and at the loop. Nothing points at it, there is no sound for it, and her face stays calm.
  - In the macros of lines 1-2 the striking arm is a bare forearm from the top-left, so the gag never shows there.
  - The one risk: at 31.6-32.2 the end push lands with the raised shoe centre-frame in front of her face. At thumbnail size the dark arm and shoe can read as her own leg kicked up. That is a little loud for the last frame.

## New / remaining defects
**N1. 17.00-17.13 s (f509-513): a forearm wipes across the lens.**
- What is wrong:
  - A pale, out-of-focus forearm sweeps through the near plane and covers ~60-80% of the frame for 4 frames. The halves blur out of her hand.
  - At f513-514 a torn half lies on the cloth by the tiger's feet, not in the jaw.
  - motion.py reads it as a 34.9 %/f "jump", and halves_into_jaw sync is +6 f.
- Why it matters: on "She feeds it" the viewer sees a flash of skin instead of the feeding.
- Root cause: mechanics/staging. The pinch hand's path from the brick to the tiger passes between the lens and the subject.

**N2. 17.3-18.4 s: on "your villain" the jaw is never seen taking the halves.**
- What is wrong: the fist sits on the tiger's head with the halves fanned beside it.
- Why it matters: the mechanism ("feeds it") is asserted by the VO, not shown.
- Root cause: staging. The hand should come from above/behind the tiger and leave the mouth open to the lens.

**N3. 18.5-18.9 s (f555-565): the tiger is flung up out of the top of the frame.**
- What is wrong: it dangles at the top edge for ~5 frames with no hand visible (f558-561), then drops into the can.
- Why it matters: it reads as a toss, not a placement. It is minor and mostly saved by the flame on "burn".
- Root cause: mechanics (lift arc too high) or camera (no tilt-follow).

**N4. 24.8-26.6 s ("queue here / for hours"): line 6 composition decays.**
- What is wrong:
  - The dolly drifts toward the building side and down the pavement, so the bottom ~45% of the frame becomes empty brick.
  - The queue shrinks to a far band of ~4-6% frame height. The seated waiters, fans and phones the script relies on for "for hours" are unreadable at phone size.
  - The row grandmas' swings are ~2-5k px and unreadable.
  - The ref's crowd beat (17.9 s) is a medium close-up of ONE person (sbs_beats.jpg).
- Why it matters: "for hours" lands on an empty floor.
- Root cause: camera (path and pitch) and staging (no near waiting person on "hours").

**N5. Hook and line 2 cadence: the shoe leaves the frame for 0.5-0.7 s between every macro strike.**
- What is wrong:
  - The gaps are 2.9-3.6, 7.1-7.6, 8.4-8.9 and 9.6-10.25 s, with only a static paper man on a brick in frame.
  - During 2.0-3.5 the camera also slows to 0.55 %/f.
  - The ref's process never leaves the frame.
- Why it matters: each gap is a small dead beat in the most important first 10 s.
- Root cause: staging/camera. The swing arc is taller than the frame; either frame wider at the top of the swing or shorten the backswing.

**N6. 21.9-22.6 s: the "highway bridge" wide is small.**
- What is wrong: the stall people are ~10-13% of the frame height, and the f668/f682 strikes are ~2.4k px.
- Why it matters: it is readable as an establishing shot, but the stall is barely a subject. The 0.6 s settle before the yaw is short for so much information.
- Root cause: camera (minor).

**N7. 5.3-6.6 s ("But she never touches them"): no client is in frame.**
- What is wrong: the macro shows the brick, can and note only, and none of the client's knees or cuff (V4_PLAN RC0 asked for them).
- Why it matters: "them" has no picture, so the contrast is told, not shown.
- Root cause: staging.

**N8. 4.1-4.4 s ("six bucks"): the note is already lying on the cloth.**
- What is wrong: no client hand lays it down (script 1b). The camera simply moves to it, and note_lands sync fails at +6.6 f because nothing lands.
- Root cause: staging/mechanics (minor).

**N9. Loop seam f966→f0: the props change state.**
- What is wrong: the tiger pops in at the right edge, the banknote vanishes, the incense goes from stubs + smoke back to tall sticks, and the paper man is whole in both. The framing is identical.
- Why it matters: a sharp-eyed rewatch sees the props pop.
- Root cause: mechanics/continuity (minor).

**N10. 27.4-29.5 s (7a): the stall is seen from the client's side, front-right.**
- What is wrong: grandma is ~25% of the frame height, and the client is cropped to dark shapes at the lower right. The 7a strikes are small (12-19k px), though they are on time.
- Why it matters: it is not the behind-above two-profile view in the script, and it is a bit static (0.4 %/f 27.5-28.5).
- Root cause: camera (minor).

## Top 3 changes
1. **Re-stage the line 3-4 hand mechanics** (D3, N1, N2, N3). This is the biggest remaining gap.
   - The fat strip lives IN the fingers and only touches the lips: 3-4 visible strokes with the strip moving, never a fixed bar across the face.
   - The feeding hand comes in from behind/above the tiger, never between the lens and the subject.
   - The open jaw with both zigzag halves in it is held ≥ 1 s, unobstructed.
   - The tiger is lowered (not flung) into the can with the hand in frame.
2. **Fix line 6's frame for "for hours"** (N4).
   - Keep the queue at ≥ 15-20% of the frame height through 26.5. Pitch up / track along the kerb instead of drifting over empty pavement.
   - End the dolly on a near seated waiter with a fan or phone at a medium size, as the ref does for its crowd beat.
3. **Tighten the hook and line 2 strike framing** (D8, N5, N7).
   - Push to a real hand+shoe macro (≥ 35-40% of the frame) by "shoe" (3.7 s).
   - Keep the shoe in frame through the backswing (shorter arc, or frame the top of the swing). Remove the 0.5-0.7 s empty gaps.
   - Put the client's untouched knee in frame on "never touches them".

VERDICT: REWORK
