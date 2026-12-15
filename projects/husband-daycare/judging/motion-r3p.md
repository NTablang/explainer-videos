# Motion, camera and cadence judge: husband-v3b PREVIEW (round 3)

Candidate: `renders/husband-v3b-preview.mp4` (720x1280, 33.07 s, 992 f @30, 16 spp preview; resolution and noise not graded). Primary reference: `refs/videos/carts_pjuluvda0NU.mp4`.
Watched as a first-time viewer at phone size, sound off then on. Work files: `judging/work_motion_r3p/`. The main ones are:
- 4 fps sheets `u4_0..2.jpg`
- 10 fps beat strips `t_*.jpg`
- full-res grabs `g_*.jpg`
- ref|ours beat board `board_pairs.jpg`
- camera stats `mstats.txt` (from `motion_ours.csv` (gates/motion.py) and `pc2_v3b.csv` (pcorr2, the same method as r2))
- sync `events_scene_sync_bed.json`
- grade `stills.txt`

## 1. r2 defects: FIXED / PARTLY / NOT FIXED / WORSE
| # | r2 defect | v3b status | where | evidence |
|---|---|---|---|---|
| 1 | f855 reporter pop / unintended cut | **FIXED** | 28.3-29.0 s | The clock frames f849-870 are clean (`t_cars_clock.jpg`). The only diff spikes are the flashes f930/f957 (`mstats.txt`). |
| 2 | Camera rises past the TV cameraman's back (box head) | **FIXED** | 29.2-30.2 s | The rise passes over the sofa. The teal husband's blurred head is ~20% of frame at f895-905, a soft foreground pass. There is no box-head camera (`t_payoff.jpg`). |
| 3 | BEERS never land | **PARTLY** | 14.7-15.0 s | The minder sets 2 bottles upright on the desk at f441-450 and they stay through f618 (`g_beers.jpg`, `g_scared.jpg` f585). But on the word they are ~3% of frame width in a medium-wide, and Klaus never looks at or touches them. |
| 4 | Camera through the stairwell wall | **FIXED** | 15.5-16.0 s | The move is a smooth dolly: motion.py pan rises 0.1 → 1.9 %/f over f455-476 with no smear. |
| 5 | SCARED: reaction and cause never in one frame | **PARTLY** | 15.7-19.0 s | The glass door is now in frame top-right behind the men (door_shut_472 box x 0.885-1.0, so only ~4% of the frame). Uwe's face reads worried. Klaus has raised brows and a **smile**. Both look at the lens, not at the door (`g_scared.jpg` f510/f552). |
| 6 | CHILDCARE: occlusion and hand through desk | **FIXED** | 20.6 s | The certificate is clear on the word (~12% of width). No body crosses the lens and no hand goes through the desk (`g_cc_hands.jpg` f618). |
| 7 | Locked medium-wide; FEE and NAME tiny | **FIXED** (holds) | 10.8-13.6 s | The note goes into the jar at ~f335. The KLAUS sticker is pressed on at f387 and readable (`t_fee.jpg`). |
| 8 | VELVET ROPE: the minder and the unhook off-screen | **PARTLY** | 24.5-25.5 s | She is in frame at the post and holds the rope end at f750. But the trio is only ~12% of the frame. The rope reads as a stiff straight red rod running from the bottom edge to her hand, not as a velvet rope on posts (`g_rope.jpg`). |
| 9 | Uwe's open hand at the minder's hip/backside ("groping") | **NOT FIXED** | 24.85-25.7 s (f746-772) | It is smaller and shorter (~1 s), but the navy-cuffed hand still rests on her hip/backside at frame centre while her left arm reaches backwards at shoulder height toward Uwe's chest (`g_hip.jpg` f752/f758/f764, `r_phone_lead.jpg`). |
| 10 | TOY CARS short, whip on the word | **PARTLY** | 26.6-27.7 s | A strong hero frame: BEN grinning with the remote while the Beetle drives at the lens. The whip starts after CARS (f838). But the hold is still ~1.1-1.2 s, under 1.5 s. |
| 11 | Door→garden yaw grazes faces | **NOT FIXED** | 6.1-7.0 s (f183-211) | 0.97 s at mean 13.5 %/f (motion.py), the fastest sustained move in the film. It sweeps Klaus's face (f183-190, ~30%) and the minder's head and ponytail (f195-200, ~35%) (`g_yaw.jpg`). The door click f196 lands mid-whip, off-frame. |
| 12 | Flash sources off-frame | **FIXED** (holds) | 31.0 / 31.9 s | Both flashes come from the photographer in frame. Sync is 0.0 f. |
| N1 | HANDS: A-pose, no hand-hold | **PARTLY** | 22.0-23.6 s | The A-pose is gone. But from behind, the hand-holds can't be seen: the men's hands sit at her hips and the clasps are ~2% of the frame. The trio stands frozen for 1.3 s (pcorr2 still run f674-699) (`g_hands_zoom.jpg`). |
| N2 | Uwe's hand at her hip | **NOT FIXED** | f746-772 | See #9. |
| N3 | Hoodie crosses the lens at 15.1-15.6 | **FIXED** | 15.0-15.6 s | Uwe stays at the right edge (≤10%). |
| N4 | Hoodie fills 80% at 23.7-24.1 | **FIXED** | 23.7-24.5 s | A high side view. Nobody is between the lens and the group (`t_hands_rope.jpg`). |
| N5 | Jeans fill 80% on the drop | **PARTLY** | 26.0-26.7 s | Klaus and Uwe smear past the lens at ~40% for ~0.35 s (f783-792), then a brass rope post smears through the right 20-25% (f792-800) (`g_glide2.jpg`). |
| N6 | Hand through the desk at f618 | **FIXED** | 20.6 s | Clean. |
| N7 | TV camera reads as a box head | **FIXED** | 29-33 s | Not seen. |
| N8 | Card-table corner and magenta blob at the bottom | **FIXED** | 30.8-33 s | The bottom of the frame is floor and sofa. |

**Count (19 distinct defects; #9 and N2 are the same one): FIXED 11 (1, 2, 4, 6, 7, 12, N3, N4, N6, N7, N8) · PARTLY 6 (3, 5, 8, 10, N1, N5) · NOT FIXED 2 (9/N2 hand on her hip, 11 door yaw) · WORSE 0.**

## 2. Scores: r2 (v2) → r3 (v3b preview), 1-10 against the carts reference
| criterion | v2 | **v3b** | one-line reason |
|---|---|---|---|
| Camera path and continuity | 6 | **7** | One room, no cuts, the wall pass and hoodie wipes are gone. Body or blur passes now total ~1.7 s instead of 3.3 s: the door yaw through two heads (0.9 s) and the walkers plus brass post past the lens (0.6 s). |
| Camera energy and speed vs ref | 7 | **8** | Pan median 0.49-0.55 %/f vs ref 0.41; p90 2.3-2.5 vs 3.98; frames > 10 %/f 22 vs 21 (v2 43); still 10-17% vs 21%; longest still 1.57 s (the hook opening) vs 1.13. Close to the ref except one 0.9 s yaw at 13.5 %/f. |
| Framing and hero size per beat | 6 | **7** | The desk, SCARED 2-shot and toy car are hero-sized and centred like the ref. But Klaus is half off the frame edge in the hook (0-1.8 s), the rope beat is ~12% trio, the clock ~25% of width (plan ≥ 45%), and the final hold drifts to 3 husbands + 1 reporter. |
| Action on the stressed word | 6 | **6** | Proven: NAME, FEE, CHILDCARE, TOY CARS, SIX, BEERS (small). Partly: RECEIPT (~5%), SCARED (Klaus smiles), VELVET ROPE (a rod), OUTNUMBERED (~4 reporters vs 3 men at f930, then the hold shows 1 vs 3). Not shown: STRANGER (no husband is handed over; the minder's open palm faces the wife) and **HANDS** (backs only, clasps invisible). |
| Consequence holds (≥ 1.5 s) | 6 | **7** | The beers and sticker persist on screen for 6 s. The toy car holds ~1.2 s and the clock at 6:00 ~0.6 s (f849-867). The final tableau is still for 1.17 s (f957-991) but on the wrong count. |
| Transitions | 7 | **7** | The toy car→clock whip f838-848 is clean and after the word. The door yaw is a 0.9 s smear through faces. The walkers and post passing the lens are motivated but messy. |
| Character motion | 4 | **6** | No A-pose and no straight IK arms in the hero beats. Note, ticket, sticker and beers all make contact. Remaining: Uwe's hand on her hip (f746-772), her shoulder-height backward arm (f758-770), Klaus's flat stacked "nervous" hands held ~5 s (15.7-20.7 s), the trio frozen 1.3 s at HANDS, and Uwe's left forearm sunk into the sofa seat (31.5-33 s). |
| Cadence | 8 | **8** | A new beat every 2-3 s, motion from frame 0, never dead. |
| Sound on picture (motion side) | 7 | **7** | Against the Blender-measured event frames: sticker 0 f, beers 0, door 472 +0.6, unhook 0, clock 0, flashes 0, note +2.9, hands_join +5.5. The door clicks at 6.52 and 11.04 s are still off-screen. sfx_sync's picture detector gives 9/19, but it misfires on low-amplitude moves inside camera motion. |
| **Glitch (GAGS.md: Klaus's feet slide, f748-785)** | 3 | **6** | Present and played straight: Klaus ~10% of frame, feet planted while he travels, no SFX 24.65-26.4 s except the allowed unhook click (24.80). But the camera's own fast orbit masks it, so a re-watch barely finds it. And the frame is not clean: Uwe's hand on her hip sits right beside it, which breaks the "nothing else off-model" rule. |
| **UNCANNY LOUDNESS** (v2d: 9 LOUD) | — | **8** | **1 LOUD** (hand on hip). The GAGS gaffe is present and subtle. See §3. |

Grade (`stills.txt`): beat-still mean luma 0.26-0.49 and warm 41-78%, inside the ref's warm-interior range. Not a motion issue.

## 3. UNCANNY LOUDNESS: every off-model moment (4 fps sheets `u4_*.jpg` + grabs)
| # | t (s) | dur | % frame | what | stressed? | pointed (cam/cap/sfx) | rating |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-1.7 | 1.7 | 3 | The minder's right hand held out palm-up at the wife (greeting hover) | STRANGER | - | SUBTLE |
| 2 | 1.6-1.9 | 0.3 | 3 | Wife's right coat sleeve crumpled or torn at the elbow | STRANGER | - | SUBTLE |
| 3 | 3.6-4.7 | 1.1 | 8 | The minder's left arm straight out, open palm hovering behind Klaus's back at the bottom-right edge | - | - | SUBTLE (edge, §3.8) |
| 4 | 4.0-5.0 | 1.0 | 25 | Klaus from behind walking with both arms held away from his body (A-ish) | - | - | SUBTLE (borderline) |
| 5 | 15.4 | 0.3 | 6 | Klaus's right arm swings out sideways, palm open | - | - | SUBTLE |
| 6 | 15.7-20.7 | 5.0 | 6 | Klaus's two flat, spread-finger hands stacked and hovering at his belly ("nervous"). Held 5 s, longer than any ref accident (max 3.5 s) | SCARED | cap | SUBTLE (the story explains it, but it's long) |
| 7 | 21.8 | 0.3 | 4 | Klaus walking with his right arm straight forward, hand open (blurred) | - | - | SUBTLE |
| 8 | 22.0-23.6 | 1.6 | 2 / trio 40 | Trio frozen from behind; the men's hands sit at the minder's hips, so it reads as hands-on-hips, not hand-holding | HANDS | cap | SUBTLE (but the word isn't proven) |
| 9 | **24.85-25.7** | **~1.0** | hands 2, trio 12 | **Uwe's open hand on the minder's hip/backside at frame centre, with her left arm stretched backwards at shoulder height toward his chest.** It is the same "groping" read the user and r2 flagged | VELVET, ROPE | camera follows the group | **LOUD** |
| 10 | 24.9-26.15 | 1.25 | 10 | **GAGS.md gaffe**: Klaus's feet slide without stepping | (after VELVET) | none | SUBTLE (as intended) |
| 11 | 24.5-25.6 | 1.1 | 1 (60% of height) | The velvet rope is a rigid straight rod from the lens to her hand | VELVET ROPE | cap | SUBTLE |
| 12 | 26.7-27.6 | 0.9 | 25 | BEN's upper body static while the car moves | TOY CARS | cam/cap/sfx | SUBTLE (he is "driving") |
| 13 | 30.9-33.0 | 2.0 | 3 | Photographer's hands are the same blue as her coat (mitten hands) | OUTNUMBERED | sfx (flash) | SUBTLE |
| 14 | 31.5-33.0 | 1.5 | 1 | Uwe's left forearm sunk into the sofa seat; Klaus's beer stands in the cushion | - | - | SUBTLE |
| 15 | 30.8-33.0 | 2.2 | 1 | Boom-mic fur blob at the top-right edge | - | - | SUBTLE |

**LOUD: 1 (#9). SUBTLE: 14. The GAGS gaffe (#10) is present.** Score 10 − 2 = **8**. That is down from 9 LOUD on v2d, a big step. The one LOUD sits inside the gaffe's ±3 s "clean" window and on two stressed words.

## 4. Camera numbers (`mstats.txt`)
| %/f | median | p90 | p99 | max | still % | frames > 10 %/f | longest still |
|---|---|---|---|---|---|---|---|
| Carts (ref), motion.py pan | 0.41 | 3.98 | 17.2 | 33.2 (real cuts) | 21.2 | 21 | 1.13 s |
| v2, pcorr2 pan (r2) | 0.70 | 4.48 | 14.1 | 44.6 | 12.9 | 43 | 1.37 s |
| **v3b, pcorr2 pan** | **0.49** | **2.27** | 11.5 | 13.8 | **16.8** | **22** | 1.57 s (f1-47 hook) |
| **v3b, motion.py pan** | 0.55 | 2.54 | 11.4 | 13.8 | 10.0 | 22 | 1.33 s |
| v3b, motion.py pan+zoom | 1.09 (ref 1.08) | 4.08 (ref 6.77) | 17.0 | 33.4 (f846 whip) | 1.0 | 33 | 0.13 s |

Per line (pcorr2):
- L1: median 0.07, a slow drift that is nearly locked for 1.4 s.
- L2: p90 11.1; the yaw f184-209 runs at mean 11.3 (motion.py 13.5).
- L3: median 0.91, max 5.9.
- L4: median 0.34, still 30%.
- L5: median 0.34, still 20%; the HANDS still run f674-699.
- L6: median 1.04, max 9.6.
- L7: median 0.44; the final still f957-991.

Fast runs: f183-211 (0.97 s, 13.5) and f838-848 (0.37 s, 17.0, the clock whip).

## 5. New defects in v3b (not in r2)
1. **31.6-33.0 s: the payoff hold disproves OUTNUMBERED.** At f930 ~4 reporters (photographer, two TV cameras, a red-haired reporter) face 3 husbands. The camera then drifts until the held frame (f957-991) shows 3 husbands and **1** full reporter, plus fragments at the edge (`g_payoff.jpg`, `g_payoff2.jpg`). The last thing the viewer sees says the opposite of the last line. *Cause: camera (C8 end framing) + staging (reporters bunched off the right edge).*
2. **0-1.8 s, STRANGER: no husband is handed over.** It is a medium 3-shot where the minder greets the wife and takes the €10 note at f57. Klaus stands half outside the right edge, untouched. The hook line's first verb ("handed her husband") has no picture. *Cause: staging/script-picture.*
3. **22.0-23.6 s, HANDS: the hold is invisible from behind**, and the trio stands frozen for 1.3 s. *Cause: camera (straight-behind angle) + mechanics (contacts at the hip line).*
4. **15.7-20.7 s: Klaus's "nervous hands" pose is held for 5 s** across SCARED and CHILDCARE, with a smiling face on SCARED. *Cause: pose/face.*
5. **31.5-33 s: Uwe's forearm clips into the sofa seat** in the final hold. *Cause: mechanics.*

What works: the hook is calm and readable, and the desk beat (fee → sticker → beers landing and staying) is now physical and continuous. SCARED is a clean 2-shot with the door behind. CHILDCARE shows the certificate on the word. The rope beat is seen from the side, with no bodies wiping the lens. TOY CARS is the best frame in the film (BEN + Beetle at the lens), the clock whip is clean and reads 6:00 on SIX, and the flashes fire in frame. The film is one continuous room with energy now matching the ref.

## 6. Top 3 changes that raise the score most
1. **Clean the LED beat, f740-790 (removes the only LOUD and cleans the gaffe window).**
   - Drop Uwe's left-hand contact target entirely. He follows 0.4 m behind with both hands in his hoodie pockets (or arms swinging at his sides).
   - The minder leads Klaus only with her LEFT hand, trailing low at her side: elbow bent ~20°, hand below hip height, never behind her back or above the waist. Klaus's right hand meets it at his hip line.
   - Remove her shoulder-height backward reach toward Uwe (f758-770).
   - Slow the camera's orbit over f748-785 to ≤ 1 %/f so the feet glide is findable on a re-watch.
2. **Re-frame the payoff end, f930-992, so the count proves OUTNUMBERED.**
   - Stop C8 at its f930 framing and hold it (no drift after f930).
   - Move the photographer, both TV cameramen and the red-haired reporter inside the right 35% of the frame, with ≥ 5 reporters fully in frame against 3 husbands. Put the boom pole in from the top.
   - Re-pose Uwe's left hand onto his knee, out of the seat.
   - Final hold ≥ 1.5 s on that framing.
3. **Make HANDS readable, f666-709.**
   - Move the camera to a 3/4 rear-side view at hip height (~1.2 m right of the line, 35 mm, aimed at the minder's hips), so both clasped pairs sit inside the middle 60% of width at 8-12% of frame (UNCANNY §3.2: from the side or behind, never elbows head-on).
   - Give a small swing of the joined hands at f687 and breathing sway on all three, so the 1.3 s hold isn't frozen.
   - *(Next after these: re-route the f183-211 door→garden yaw over the stair wall instead of through Klaus's face and the minder's head, or slow it to ≤ 8 %/f; and give Klaus the scared face on f500-560 instead of the smile.)*

VERDICT: REWORK. Criteria below 8: camera path, framing, action on word, holds, transitions, character motion, sound on picture, glitch.
