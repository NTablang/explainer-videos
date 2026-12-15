# Motion, camera and cadence judge: husband-v2 (round 2 of 2)

Candidate: `renders/husband-v2.mp4` (1080x1920, 33.07 s, 992 f @30). Primary reference: `refs/videos/carts_pjuluvda0NU.mp4`.
Judged as a first-time viewer at phone size, sound off then on. Previous round: `judging/motion-preview1.md`.

## 1. Preview1 defects: FIXED / PARTLY / NOT FIXED / WORSE
| # | v1 defect | v2 status | where | evidence |
|---|---|---|---|---|
| 1 | f855 reporter visibility pop = unintended hard cut | **FIXED** | 28.0-28.9 s | Reporters are already in the room during the f832-846 whip (grey hoodies at f838-842). Clock frames f850-866 are clean, with no one-frame jump (`u_transition_828_892.jpg`). Pop detector (pan > 3x the ±3-frame median): only f887 at 6.6 %/f, the cameraman pass. Nothing at f855. |
| 2 | Camera flies through the reporter crowd (1.4 s of blurred backs) | **PARTLY** | 29.2-30.0 s | No fly-through any more, but the camera rises past a TV cameraman's back. His hood and shoulder camera fill 50-60% of the frame for ~0.8 s (f876-900), right on "first weeks". His box camera reads as a box head at phone size (`r_payoff.jpg` 29.6 s) |
| 3 | BEERS: the bottles leave frame before they land | **NOT FIXED** | 14.6-15.6 s | At f450 the minder holds the 2 bottles low in her near hand, half inside her forearm by the desk edge (~8% of frame width), while her other arm points an open empty palm at Klaus. They are never set down by his elbow, and he never holds a beer later. From f453 to f468, Uwe's navy hoodie crosses the lens and fills 60-75% of the frame (`t_beers_1400_1680.jpg`, `r_beers_scared.jpg`) |
| 4 | Camera passes through the stairwell wall | **FIXED** | 15.7-16.5 s | No wall smear. The move is now an orbit past Uwe's shoulder onto the two men (`t_beers_1400_1680.jpg`, row 2) |
| 5 | SCARED: the reaction and its cause are never in one frame | **PARTLY** | 16.8-18.9 s | Uwe now faces the lens with a readable worried face, but it is mild (brows only, mouth neutral). Klaus beside him is in profile and **grinning**. The door that "scared" them is not in frame: `events_scene.json` door_shut_472 `in_frame:false`. The click at 15.72 s is a sound with no picture |
| 6 | CHILDCARE: an occlusion pass on the word | **PARTLY / NOT FIXED** | 20.0-21.7 s | At f618 the certificate ("URKUNDE", gold seal) is at the right edge, ~20% of frame width and readable. But the camera keeps panning while Klaus walks through the frame, and from 21.2 to 21.7 s his grey back fills ~65% of the frame. Also at f618 the minder's hand pokes out through the front of the desk (`r_cc_hands.jpg`) |
| 7 | 2.33 s locked medium-wide; FEE and NAME tiny | **FIXED** (FEE marginal) | 10.3-13.0 s | Medium-close on the desk with a slow push. The jar of red notes is ~10% of width, the "10 €" sign is readable, and the red note goes into the jar at f330-336. The "KLAUS" sticker is readable at f387 (~9% of width) (`c_fee_name_beer.jpg`). Line 3 pan median 1.55 %/f, still 2.2%, longest still 0.10 s (v1: 2.33 s lock). |
| 8 | VELVET ROPE: the minder and the unhook are off-screen | **PARTLY** | 24.0-25.6 s | The minder is in frame, full length, holding the unhooked rope end at f729. The rope crosses the frame on VELVET (f750) and ROPE (f764). But the unhook itself happens behind Uwe's hoodie (23.7-24.1 s). She does not lead anyone by the hand: both of her hands hang empty |
| 9 | Uwe's arm locked forward, gripping nothing | **WORSE** | 24.3-25.6 s | His arm still reaches forward with nothing in his hand. The open palm now hovers at the minder's hip and backside for ~1.3 s (`r_rope.jpg`). It reads as groping, the loudest unintended moment in the film |
| 10 | TOY CARS: 1.0 s, then a 13-16 %/f yaw on the word | **PARTLY** | 26.3-27.7 s | The yellow Beetle is in frame 26.3-27.6 s (~1.3 s, still under 1.5 s) with the grinning man and remote behind it, a strong frame. The whip to the clock now starts at ~f831, after CARS (f827), and lasts f831-846. Whip f828-848 mean 14.0 %/f (~0.5 s, now after the word). The f845 spike of 44.6 is a blur misread inside the whip; no pop flagged. |
| 11 | The door→garden yaw grazes Klaus's face and the minder's head | **NOT FIXED** | 6.1-6.8 s | The yaw still sweeps across the minder's blurred head and ponytail (~40% of frame at f189-201), then across a wall panel (`t_door_yaw_0450_0750.jpg`) |
| 12 | Flash sources off-frame | **FIXED** | 30.8-32.4 s | 6 flashes, all with their source box in frame. sfx_sync on the SFX bed: all 6 at 0.0-0.1 f (`events_judge_bed_sync.json`) |

**Count: FIXED 4 (1, 4, 7, 12) · PARTLY 5 (2, 5, 6, 8, 10) · NOT FIXED 2 (3, 11) · WORSE 1 (9).**

## 2. Scores: preview1 → v2 (1-10 against the carts reference)
| criterion | v1p | **v2** | one-line reason |
|---|---|---|---|
| Camera path and continuity | 6 | **6** | Pop and wall pass gone. But there are 5 new or remaining occlusion passes (6.2-6.7, 15.1-15.6, 21.2-21.7, 23.7-24.1, 25.6-26.2 s), plus the cameraman's back at 29.2-30.0. That is ~3.3 s (10% of the film) where a body or back fills ≥ 50% of the frame |
| Camera energy and speed vs ref | 7 | **7** | Pan median 0.70 %/f (ref 0.41, v1p 0.72), p90 4.48 (ref 3.98, v1p 5.46), max 44.6 (ref 33.2, at its real cuts). The 2.33 s dead lock and the f855 pop are gone (longest still 1.37 s). But holds are fewer (still 12.9% vs ref 21.2%) and fast frames more (43 frames > 10 %/f vs ref 21): two ~0.5 s whips at 10-14 %/f (f183-215, f828-848) plus the f717-720 hoodie pass |
| Framing and hero size per beat | 5 | **6** | The desk beat is now medium-close with the props readable, SCARED has big faces, and the toy car and clock are hero-sized. HANDS cuts both men to slivers at the frame edges. The ref keeps hero and prop centred at 40-70% of width (`board_pairs.jpg`) |
| Action on the stressed word | 5 | **6** | Proven: STRANGER, FEE (marginal), NAME, TOY CARS, SIX, OUTNUMBERED, and ROPE (partly). Weak: RECEIPT (tiny ticket ~3% at f84-92), SCARED (one mild face, no cause), CHILDCARE (edge plus pan). Failed: BEERS and **HANDS** |
| Consequence holds (≥ 1.5 s) | 5 | **6** | Toy car ~1.3 s, the clock at 6:00 clean ~0.55 s (f850-866), beers 0 s. The final payoff tableau holds ~2.5 s (30.5-33.0) |
| Transitions | 5 | **7** | No unintended cut. The toy car→clock whip (f831-846) reads as a deliberate whip. One soft occluder pass into the payoff |
| Character motion | 6 | **4** | HANDS (21.9-23.6 s): the minder stands in a blank A-pose, arms out with palms open, touching neither man. Uwe's open hand hovers at her backside for 24.3-25.6 s. Her hand pokes through the desk at f618. The beer hand-off is unclear. The minder's walk and the RC driver are fine |
| Cadence | 8 | **8** | A new beat every 2-3 s, frame 0 in motion, never dead |
| Sound on picture (motion side) | 6 | **7** | Visible events land: sticker -0.2 f, rope +2.0 f, flashes 0 f (SFX bed). Still sound-only: door clicks at 6.60, 11.04 and 15.72 s for doors that are off-screen, and the last one is the SCARED cause |
| **Glitch (GAGS.md: Klaus's feet slide, 24.5-25.8 s)** | 6 | **3** | Klaus is only a khaki leg and brown shoe at the right edge (24.7-25.5 s), then hidden behind Uwe's jeans. The slide cannot be seen. The frame's loud oddity is Uwe's hand at the minder's hip (unlisted). The listed glitch is lost |

Grade on beat stills (`stills.txt`): mean luma 0.25-0.46, warm 21-79%, inside the ref's warm-interior ranges (carts workshop 0.287, counter 0.416). Not a motion issue.

## 3. Camera numbers (speed = |pan| + 100·|ln zoom|, % of frame per frame)
Method: `gates/motion.py` was CPU-starved on the shared Mac (load ~470; killed after 30 min). Pan was measured instead with `work_motion_r2/tools/pcorr2.py`: streaming phase correlation at 270 wide, caption band excluded, translation only (zoom not measured). Calibrated on the v1 preview against v1's motion.py pan: median 0.72 vs 0.69, p90 5.46 vs 5.62, r = 0.79. The reference row is the PAN part of its saved motion.py CSV. Files: `pc2_ours.csv`, `pc2_v1.csv`, `pc2_stats.txt`.

| pan only, %/f | median | p90 | p99 | max | still % (<0.05) | frames > 10 %/f | longest still |
|---|---|---|---|---|---|---|---|
| Carts (ref, 37.8 s) | 0.41 | 3.98 | 17.2 | 33.2 (its real cuts) | 21.2 | 21 | 1.13 s |
| v1 preview | 0.72 | 5.46 | 10.2 | 11.5 | 20.6 | 11 | 1.50 s (motion.py: 2.33 s) |
| **v2** | **0.70** | **4.48** | 14.1 | 44.6 (in-whip misread) | **12.9** | **43** | 1.37 s |

Per line (v2): L1 median 0.31 / max 1.3 (smooth hook); L2 p90 11.0, 22 frames > 10 (the door→garden yaw f183-215, mean 10.3 %/f, through the minder's head); L3 median 1.55, no lock; L4 max 7.5; L5 median 0.36, still 28%; L6 p90 11.9, 18 frames > 10 (hoodie pass f717-720 at 13-16 %/f, whip f835-847); L7 median 0.22, still 33% (payoff hold), rise f870-905 mean 1.1 %/f.

## 4. New defects in v2 (not in preview1)
1. **21.9-23.6 s, HANDS (f687): no hand-hold at all.** The minder stands centred in an A-pose, arms ~30° out, palms open. Klaus and Uwe stand at the frame edges, cut in half, with their hands ~0.3-0.5 m from hers. The one line that says "just took their HANDS" shows her not taking them. v1 did show the hand-holds. *Cause: mechanics (no grip constraint / pose) + staging.*
2. **24.3-25.6 s: Uwe's open hand at the minder's hip and backside** while she walks ahead (`r_rope.jpg`). A first-time viewer reads it as groping, not "led by the hand". *Cause: mechanics (hand target = her hand, never reached).*
3. **15.1-15.6 s, BEERS → door click: Uwe's hoodie crosses the lens** and fills 60-75% of the frame for ~0.5 s, right after the bottles. *Cause: camera/staging (an extra walks between the lens and the subject).*
4. **23.7-24.1 s, "Then she led them": Uwe's hoodie fills ~80% of the frame**, hiding the rope unhook. *Cause: camera (follow cam placed behind the walker).*
5. **25.6-26.2 s, "where grown men": Uwe's jeans and backside fill ~80% of the frame** as the camera drops low past him (`t_rope_2400_2660.jpg`). *Cause: camera path (no clearance from the walkers on the drop).*
6. **20.6 s (f618): the minder's hand pokes out through the front of the desk** as she comes round it. *Cause: mechanics (arm-desk intersection).*
7. **29.4-30.0 s: the TV camera on the cameraman's shoulder reads as a grey box head** at phone size, filling half the frame on "first weeks". *Cause: asset + camera (too close to a low-detail prop).*
8. **30.8-33.0 s: a green card-table corner with a magenta blob and a clipped chair intrude at the bottom of the frame**, and a reporter's back sits dead centre over the sofa (`r_payoff.jpg` 31.0/32.5 s). The tableau still reads, but the bottom 20% is junk. *Cause: camera framing.*

What works: the hook (hands CU pull-back) is smooth and clear. The desk beat is now a readable medium-close with jar, sign and sticker. SCARED has a real face to the lens. Toy cars is a strong hero frame. The whip to the clock is clean and the clock reads 6:00 on SIX. The payoff tableau shows ~8 reporters (TV cameras, boom, flashes) around 3-4 seated husbands, with flashes in frame on OUTNUMBERED. It is one continuous room with no cut.

## 5. Top 3 changes that would raise the score most
1. **Rebuild the HANDS → "led them" mechanics (f640-790).** Child-of constraints from Klaus's right hand to the minder's left hand bone and from Uwe's left hand to her right hand, closing by f680 and held to f790. Pose her elbows bent at ~100° with a smile instead of the A-pose. At f687 frame all three to the knees (35 mm, camera 2.5 m in front), with both clasped hand pairs inside the middle 60% of width. While she leads (f709-790) she walks ahead with both arms trailing back into their hands. That removes Uwe's hip reach and makes Klaus's feet slide (GAGS) visible and quiet.
2. **Gate the camera against the cast: no body fills > 30% of the frame (f440-800, f870-905).** Route Uwe's walk-on (f453-468) behind the desk line instead of between the lens and the desk, or delay it to f475. Put the line-6 follow cam 1.2 m to the SIDE of the walkers (east-south, looking north-west) instead of behind Uwe, so the unhook (f725-740) and the rope (f750-764) are clear. On the drop to the floor (f765-790), keep ≥ 0.6 m lateral clearance from Uwe's legs. On the payoff rise (f870-905), pass ≥ 1 m from the TV cameraman, or let him step aside at f870. Tilt C8 up ~6° so the card-table corner leaves the bottom of the frame.
3. **Make BEERS and SCARED land physically (f440-560).** At f445-450, the minder sets both bottles down upright on the desk by Klaus's elbow in the foreground. Then Klaus picks one up, and the camera holds to f462. Re-aim C5 so the glass door up the stairs is in frame over the men's shoulders when it clicks shut (f472), then push to their faces. Give Klaus the scared shape key (brows up and knitted, mouth tight) instead of the grin, and hold it ≥ 1.5 s (f500-550).

VERDICT: REWORK (criteria below 8: path, energy, framing, word-action, holds, transitions, character motion, sound-on-picture, glitch)
