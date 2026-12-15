# MOTION, CAMERA & CADENCE: preview2 (villain-v2-preview.mp4, EEVEE 720x1280, real 30 fps, 32.23 s)
Judge: independent. Earlier round: judging/motion-preview1.md (v1 animatic). Root-cause list: V2_PLAN.md.
Scratch files are in `judging/_motion_p2/`:
- `cand_motion.csv` (motion.py) and `mstats30.py`
- `ov_a.jpg` / `ov_b.jpg` (2 fps boards)
- `w_*.jpg` (10 fps strips around every action)
- `k_*.jpg` (full-res key frames)
- `sbs_beats.jpg` (ref|ours matched by beat)
- `events_sync.json` (sfx_sync, tol 2 f, on sfx_bed.wav)
- `measure_still.txt`

## Measurements (ours = per real 30 fps frame; ref = grilled ice)
| metric | ours v2 | ours v1 | ref (P) | note |
|---|---|---|---|---|
| near-duplicate frames | 0 | 388 | 0 | Real 30 fps now |
| camera still % (<0.05 %/f) | 0.6 | 0.4 | 0.5 | OK |
| camera speed median / p90 (%/f) | **0.25 / 3.59** | 0.27 / 2.76 | **1.42 / 7.74** | The median camera is still about 5.7x slower than the ref. Speed is concentrated in 4 big moves |
| non-camera residual median (in-frame life) | 0.69 | 0.15 | 2.26 | 4.6x better than v1, still 3.3x below the ref |
| frame-diff median | 7.07 | – | 13.79 | |
| fast moves > 4 %/f | 3.97-4.30 (slide to the note); 19.83-20.2 (pan to the pot); 20.8-21.7 (crane, peak 8.1); **22.9-23.37 yaw (peak 24.8)**; **26.9-27.4 yaw back (peak 21.6)**; 29.6-29.87 (descent) | | ref whips 0.4-0.6 s, peak 18-22 %/f | The yaws now match the ref's whip shape |
| slowest seconds (speed / residual / diff) | s10 0.09/0.33/1.6; s13 0.21/0.47/2.4; s24-26 0.20/0.45-0.49/2.3-2.7 | | | These are the dead zones |
| loop (last vs first / median) | **0.31** | 0.48 | 1.04 | A true visual loop |
| sfx_sync: hero strikes f8, 66, 111, 179, 231, 271, 915 | 7/7 within 0.5 f | | | Hero strike sync is exact |
| sfx_sync: all 66 events | 22/66 | 8/32 | | See the sync note under Defects |

## Word to picture (vo.words.json vs strips)
| word | t word | picture | Δ |
|---|---|---|---|
| grandma | 2.2 | strike f66 2.17; face in frame from f0 | ✓ |
| shoe | 3.7 | strike f111 3.67 | ✓ |
| six bucks | 4.2-4.6 | note lands 4.37-4.5 | ✓ |
| touches | 5.92 | strike 5.93, **client absent** | picture ✓, meaning ✗ |
| paper man | 7.7 | strike 7.67 on a paper man 4% of the frame | ✓ timing, ✗ size |
| rips | 10.32 | strike 10.33, tear opens 10.5-10.6 | ✓ |
| pork fat | 12.24 | arm enters 12.5 | +0.3 s |
| bite | 15.76 | fat_wedged f474: not perceivable | ✗ |
| feeds | 16.8 | **hand out of frame 16.3-17.2** | +0.4 s |
| villain | 17.6 | hand at the jaw 17.5-18.1 | ✓ |
| burn | 19.0 | flames 19.0 | ✓ |
| five minutes | 20.2-21.36 | pot of stubs swept past at 4-5 %/f, about 7% of the frame | ✗ not held |
| highway bridge | 21.8-22.3 | crane wide; the column blocks 35-40% of the frame | ✓ timing |
| March | 23.4 | yaw lands on the "5" calendar at 23.4 | ✓ |
| heritage | 29.52 | card f887 29.57 | ✓ (but on a moving frame, 0.73 s) |
| shoe | 30.5 | strike f915 30.47 | ✓ |

## Earlier defects (motion-preview1.md)
| # | v1 defect | status | evidence |
|---|---|---|---|
| 1 | Shoe never readable in the hook | **FIXED (readability); contact PARTLY** | Grandma's face, floral blouse and brown shoe are in every frame 0-3.9 s (w_open, k_contacts). Frame 0 is mid-down-stroke. Every contact still lands at the **right frame edge (event box x1 = 1.0, shoe toe cut)** and inside the caption band (y 0.75-0.85) |
| 2 | Metronome strikes | **FIXED in close-ups / NEW in wides** | Close-up gaps are 58/45/68/52/40/40 f, so they vary. The wides strike exactly every 15 f (622…862) |
| 3 | No client in close-ups 5-20 s | **PARTLY** | Absent 6.2-9.7 s, including "never touches them" (5.9). His black shoe and trouser legs enter at frame right from 9.8 s and stay to 19.5 s, but read as a dark blob, not knees |
| 4 | Tear not visible | **PARTLY** | The tear opens in frame at f318 and the halves are held on the brick to 16.5 s (k_rip_fat). The paper man is about 12% of the frame width, and the rip strike is a 2-frame smear from the top edge (10.33-10.4) |
| 5 | Dead time 11.3-13.3 | **NOT FIXED (moved)** | 10.7-12.4 s is a near-freeze: speed 0.09 %/f, diff 1.6, nothing moving. The hold for the halves was intended, but nothing animates it |
| 6 | Frozen arm 13.7-16.4 | **NOT FIXED** | The forearm holds one pose 12.8-15.9 s (3.1 s). The rub oscillation is invisible at 10 fps. The fat strip is a few pixels, and the jammed jaw on "bite" is unreadable |
| 7 | Halves never fed | **PARTLY** | A white blur goes to the jaw 17.3-18.1 but the hand hides it. Lift and drop into the can (18.2-18.8) are readable; fire on "burn" |
| 8 | 18.3-18.9 static | **FIXED** | The tiger drop fills it |
| 9 | Crane is a jump + 1.6 s hold | **PARTLY** | The rise is now 20.7-21.7 (about 1.0 s, peak 8.1 %/f). It is followed by a 1.2 s near-hold, 21.7-22.9 (0.28 %/f) |
| 10 | 2-frame yaw whips | **FIXED** | 0.47 s each, with motion blur and an eased peak of 24.8 / 21.6 %/f. This matches the ref's 6.5-7.0 s whip. Each lands cleanly on its framing |
| 11 | Line 6 frozen tableau | **PARTLY** | Slow drift, one car passing, and the foreground seated man turns. The 40+ standing queue reads as rigid identical poses at phone size. Nobody on the kerb fans or uses a phone, and the row grandmas are too small to read swings. Residual 0.45 is the lowest in the film, over 3.4 s |
| 12 | 7a grandma idle | **FIXED** | She swings 27.4-29.5. New issue: the arc goes up behind her head and the contact is never visible (see N9) |
| 13 | End swings are sideways sweeps | **FIXED** | A down-stroke onto the brick on "shoe" (30.47). Loop score 0.31 |
| 14 | Unmotivated slide 3.9-4.3 | **PARTLY** | Still a 4-5 %/f slide that drops grandma's face. It is now motivated by the note landing on "six bucks" |

## Scores (1-10 vs refs)
| sub-criterion | v1 | v2 |
|---|---|---|
| Hook motion, first 2 s (process instantly visible) | 4 | **7** |
| Hero action and mechanism shown physically in motion | 3 | **4** |
| Camera path: one continuous, readable move | 5 | **6** |
| Camera life and energy vs ref | 5 | **5** |
| Word-to-picture timing (cadence) | 5 | **7** |
| Secondary motion and world life | 3 | **5** |
| Ending and loop | 6 | **8** |

## New / remaining defects
**N1. 5.3-19.5 s (lines 2-4, 44% of the runtime): the mechanism is staged as a small tabletop seen from about 60 cm, and the camera barely moves.**
- What is wrong:
  - The props occupy only a sliver of the frame: the paper man is about 4% of the frame, the tiger about 5%, and the fat strip under 0.5%.
  - The camera barely moves: 0.2-0.5 %/f.
  - The ref keeps hands plus object at 40-70% of the frame and tracks the action (sbs_beats: ref 7.0 / 12.0 vs ours 10.6 / 15.0).
- Why it matters: at phone size a first-time viewer sees "a red cloth with small things on it". The rip, the rub and the bite are not legible, and these are the three steps that make the video.
- Root cause: camera and staging.

**N2. 6.0-10.4 s: the striking arm is a bare forearm entering from mid-left with no body.**
- What is wrong: no sleeve is visible. The swing peak exits the top of frame (7.0-7.5 s, shoe cropped for 0.5 s).
- Why it matters: it reads as a disembodied arm, which breaks the hook's "grandma" read.
- Root cause: camera framing (too low and tight on the props, not on the arc) and staging.

**N3. 12.5-16.3 s: a giant out-of-focus forearm cuts diagonally across about 30% of the frame from the top.**
- What is wrong: the fingers work at the right frame edge, half hidden behind the client's leg.
- Why it matters: it reads as a pole or a leg, not "she rubs fat on its mouth".
- Root cause: staging and camera.

**N4. 16.3-17.2 s: no hand in frame on "She feeds it" (16.8).**
- What is wrong: the picture arrives 0.4 s after the word.
- Root cause: timing.

**N5. 19.8-20.6 s, "All in five minutes": the pot of stubs is swept past during a 4-5 %/f pan, at about 7% of the frame, and never held.**
- Why it matters: the "five minutes" proof (full sticks become stubs) is invisible.
- Root cause: camera and timing.

**N6. 20.8-21.0 s: the crane passes through grandma's head and shoulder at the lens.**
- What is wrong: a blurred head fills the left 40% of the frame for about 6 frames.
- Why it matters: it reads as a glitch inside the one big move.
- Root cause: the camera path collides with the character.

**N7. 21.4-22.9 s and 27.4-28.4 s: the mural column stands in the foreground and fills 35-40% of the frame centre-left.**
- What is wrong:
  - The stall shrinks to the bottom-centre third.
  - The flyover deck is a thin top band, so "highway bridge" doesn't read as a bridge overhead.
  - The 1.2 s near-hold makes this the dullest wide in the film.
- Root cause: camera placement.

**N8. 20.7-28.7 s: the wide strikes are mechanical.**
- What is wrong: the wide strikes land exactly every 15 frames (0.5 s), and the row grandmas strike on fixed 4-5 frame offsets.
- Why it matters: it reads as a loop, not people.
- Root cause: mechanics.

**N9. 27.4-29.5 s (7a): the swing arc goes up behind her head and the contact is never visible.**
- What is wrong: at 28.3 s the raised shoe in front of a candle flame reads like a torch.
- Root cause: mechanics and camera angle.

**N10. 29.57-30.3 s: the heritage card pops in during the fast descent (4-5 %/f) and stays on screen about 0.73 s.**
- Why it matters: a 7-word card on a blurred, moving frame can't be read in time.
- Root cause: timing (card duration and camera settle).

**N11. Hook (0-3.9 s) and end (30.5 s): the contact point sits at the right frame edge, inside the caption band.**
- Why it matters: the shoe toe is cut off and the caption competes with the impact.
- Root cause: camera framing.

Sync note:
- Every hero strike is exact (within 0.5 f), and the tiger drop is exact (+0.3 f).
- The fire whoomph has no separate onset after the can drop (the flames show at 19.0 s, the loudest onset is at 18.81 s).
- The rip sound sits on the strike (10.33 s), 6-8 frames before the tear opens (f318).
- Most of the 44 failures are wide or row strikes and the fat events. There the picture spike is masked by camera motion or the action is too small to register, which is itself evidence for N1 and N8.

## Top 3 changes
1. **Re-stage lines 2-4 as a hand-tracking macro, like the ref grill shots.**
   - Put the camera at 25-35 cm on the hand's working point, with hand + prop at least 40% of the frame. Use a continuous push and drift (aim for at least 1 %/f median), with the grandma's sleeved arm entering from the upper left.
   - Keep the client's knee and white cuff at frame right throughout lines 2-4.
   - This fixes N1-N3 and the camera-energy gap at once.
2. **Make each mechanism visible on its word.**
   - Show a big tear with the halves pulled apart at least 3 cm.
   - Give the rub 3-4 visible strokes, with a thumb-sized fat strip and a jaw that visibly jams open on "bite" (15.8).
   - Have the hand in frame on "feeds" (16.8), pushing the halves in from the side, not under the palm.
   - Hold the pot of stubs for at least 0.8 s on "five minutes" before the crane.
   - Animate the 10.7-12.4 hold (a slow push onto the halves).
3. **Fix the big-move framing and the wide life.**
   - Offset the crane so it clears grandma's head and the column sits at the frame edge, not centre. Finish it on a slow push, not a 1.2 s hold.
   - Line 6: a slow lateral dolly along the queue, with seated idlers fanning and checking phones, and row grandmas large enough to read their swings.
   - Jitter the wide strike intervals (12-22 f) and make the 7a strikes come down onto the brick.
   - Let the heritage card land on a settled frame and stay at least 1.3 s.

VERDICT: REWORK
