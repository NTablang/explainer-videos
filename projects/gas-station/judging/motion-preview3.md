# MOTION, CAMERA & CADENCE: judge report, preview3 (gas-v3-animatic.mp4, 31.1 s, v3 animatic)

Judge: independent, motion lens. Earlier rounds: `judging/motion-preview1.md` (v1, 5/10) and `judging/motion-preview2.md` (v2, 6/10).
I followed the coordinator note. The picture is 15 fps held to 30, so I did NOT grade judder, step motion or the inflated scene-cut count. I also did not grade
resolution, noise, missing shadows or motion blur. Camera stats were measured on the clean `director/animatic_v3/animatic_15fps.mp4`
and halved to per-30 fps-frame units, so they compare directly with v2 and Disney. Picture-change ("novelty") is measured per 0.5 s, which is
independent of frame rate. Every time below was measured on this file. The brief's key-beat list is partly stale for v3: the river lands at 13.07 s,
the roof whip at 14.3 s, the x-ray at 16.6 s and the rewind at 28.13 s.

## Evidence (all in `judging/motion_p3_work/`)
- **10 fps strips, with a timestamp on every tile.** `s_drop` (0-3.9), `s_crane` (3.5-7.4), `s_rainoff` (7-10.9), `s_whatif` (10-13.9), `s_roof` (13.5-17.4),
  `s_rust` (17-20.9), `s_storm` (20.5-24.4), `s_bend` (24-27.9) and `s_end` (27.5-31.1), all `.jpg`.
- **Every-15-fps-step strips.** `f15_crane.jpg` (3.9-4.8), `f15_lift.jpg` (9.4-10.5), `f15_chain.jpg` (11.9-13.2) and `f15_rewind.jpg` (28.1-29.8).
- **Beat-matched board.** `pairs_board.jpg` puts Disney LEFT and ours RIGHT for hook, whole hero, what-if, chain, turn, mechanism, consequence and payoff.
- **Larger stills.** `bend_cmp.jpg` has 24.9 / 25.3 / 25.8 s plus 10.7, 12.3 and 14.6 s. `grip_check.jpg` and `grip2.jpg` cover the L1 and L8 hand, including `look/L8_f0905`.
- **Camera stats.** `cand15_motion.csv` comes from `gates/motion.py` on the 15 fps file, summarised by `tools/stats3.py`. The v2 and Disney csvs are from round 2.
- **Novelty.** `tools/novelty.py` measures 0.5 s picture change with the caption band masked. A 0.1 s near-static and jump scan sits inline.
- **Sync.** `gates/sfx_sync.py` was run against `director/events.json`, once on the candidate's audio (`ev_dir_sync.json`) and once on the v3 `sound/sfx_bed.wav`
  (`ev_bed_sync.json`). By-eye onsets around the eye frames were checked on cand, bed and `gas-v3-animatic-sync.mp4`.
- **Rust onset.** R-B > 0.25 pixel fraction per 15 fps step, 19.0-20.4 s.

## Measurements
| measure | v1 | v2 | **v3** | Disney (P) | note |
|---|---|---|---|---|---|
| still camera % (motion.py) | 1.2 | 0.8 | **1.9** | 5.3 (24.5 on the playbook measure) | still a camera that never rests |
| pan per frame, median / p90 / max (% W) | 0.49 / 5.2 / 79.8 | 0.29 / 3.4 / 77.4 | **0.33 / 5.3 / 66.7** | 0.40 / 4.3 / 53.4 | |
| zoom p90 (%/frame) | — | 10.4 | **12.0** | 5.8 | |
| **peak seconds (pan / zoom %/frame)** | zoom 21.6 (12 s) | 16.5 / 22.6 (11 s) | **12 s: 9.3 / 18.3; 4 s: 5.7 / 11.8; 10 s: 7.2 / 8.3** | max 8.7 / 10.0 | the worst second is 40 % slower than in v2, but still 1.8x Disney's zoom. A second over-limit second has appeared at the crane (4 s) |
| picture change per 0.5 s, median / share > 40 | 28.2 / — | 40.8 / 0.52 | **41.8 / 0.56** | 27.3 / 0.24 | we change the picture far more than the reference. No better than v2 |
| near-static runs (0.1 s diff ≤ 4) | — | 8.0-9.7, 19-21.4 … | **8.4-9.4 (1.0 s), 25.4-26.1 (0.7 s)** | — | both are intentional holds that carry content (sheen, bend). **Dead air is gone** |
| transit clusters (15 fps scene > 0.3, inflated) | — | — | 17 clusters: 4.07-4.73, 6.87-7.6, 9.67-10.53, 11.27-11.53, 12.13-13.13, 14.27-14.4, 15.13-15.2, 16.07-16.6, 18.2-18.47, 19.13-19.4, 21.33-21.53, 26.4-26.73, 28.27-28.67, 29.47-29.73 | 2 cuts | counts are inflated by the frame hold. The *locations* match the fast transits I see on the strips |
| largest 0.1 s jumps | — | — | **28.7 s (101), 10.1 s (95), 4.1 s (92), 9.8 s (85), 29.5 s (86), 16.3 s (81), 12.1 s (78)** | — | each one reads as a cut or teleport inside the "one take" |

### Word to picture (by eye on the strips)
| beat | picture | word | verdict |
|---|---|---|---|
| drop hangs / lets go | 0.0-1.4 / 1.4 s | "drops" 1.28 | on time |
| splash and sheen | 2.7 s, at about 0.67 H | "hit" 2.64 | on time |
| canopy wide lands | 4.7 s | "roof" 4.88 | on time |
| sheen hero frame | 8.1-9.4 s | "those drops" 8.88-9.12 | on time |
| slab lift | 10.07-10.13 s (visible about 0.1 s) | "Rain" 9.92 | on time, unreadable |
| rain hits the sheen / streak starts | 11.5 / 11.87 s | "wash them down" 10.56-11.04 | **0.5-0.8 s late** |
| grate fills frame | 12.6-12.73 s | "drain" 11.76 | **+0.9 s late**: the grate plays under "into the" |
| river | 13.07 s (settled 13.13) | "river" 12.64 | **+0.45 s late**. The river then plays under "So the roof's" until 14.2 |
| roof whip lands | 14.3 s | "roof's" 13.52 | **+0.8 s late** |
| x-ray pipe | 16.6 s | "pipe" 15.84 / "hidden inside" 16.32 | late on "pipe", on time for "hidden inside" |
| rust colour | first at 19.60-19.73 (frac 0.04 → 0.06), clear at 19.87 (0.13) | "rust" 19.52 | **+0.1-0.2 s**, acceptable (was +0.4) |
| column kinks | 25.13-25.2 s | "collapsed" 25.20 | on time |
| bent-column x-ray | 26.6-26.7 s | "pipes" 26.48 | on time |
| un-bend (rewind) | 28.13-28.40 s | "All" 28.16 | on time |
| L8 drop lands | 29.8 s | "drops" 29.76 | on time, but the fall itself is never on screen |

Result: the hook, the payoff and the consequence beats are on the word. **The entire L4 to L5 block (11.5-14.4 s) now runs 0.45-0.9 s behind
the voice.** In v2 the river was 0.7 s early; it is now 0.45 s late. The fix overshot and dragged the grate and the whip with it.

### Sound-to-picture sync
- **`sfx_sync.py` still cannot judge this cut.** It passed 3 of 21 events on the candidate's audio and 2 of 21 on `sfx_bed.wav`. With a camera that never rests and held frames, its
  "largest frame-diff spike" lands on camera moves. For example, it puts bend at 24.6 s, while the kink is at 25.2 s by eye. Do not use it as pass/fail.
- **`director/events.json` is now eye-measured.** The preview2 errors are corrected: drop_form 43, rust 587, leak 575, no phantom pipe cue.
- **By-eye onsets on the re-synced `sound/sfx_bed.wav`.** The largest RMS rise within ±0.35 s of each eye frame:
  - Within 2 frames: drop_form, drop_splash, deck_lift, rain_hit, gutter, buckle and rewind. splash2 is +1.3 f.
  - Off: grate +5 f, leak +4 f, scupper −4.6 f and x-ray −7.5 f. The window detector may be catching a neighbouring cue, so the audio judge should confirm these.
- **The candidate file carries the pre-resync mix.** In the full mix, drop_form is +6.6 f and drop_splash is +7.6 f against the picture, although voice onsets may mask them. Judge sync on
  `gas-v3-animatic-sync.mp4`, not on this file.

## Preview2 defects: status
| # | preview2 defect | status | evidence |
|---|---|---|---|
| 1 | The what-if chain is unreadable: 8 pictures in 1.0 s, pan 16.5 / zoom 22.6 | **PARTLY** | See below |
| 2 | 8.0-9.7 s, "those drops" never shows the drops | **FIXED** | See below |
| 3 | The "collapse" is a 10° lean of an 11 %-W column under an unmoved roof, and the camera moves | **PARTLY** | See below |
| 4 | The payoff is whoosh-park-whoosh with no rewind | **PARTLY** | See below |
| 5 | The L8 splash slides into the caption band | **FIXED** | Lands at 29.8 s at about 0.69 H. The camera is locked from 29.8 to 31.1 s and the sheen stays at 0.65-0.72 H, clear of the band (0.77). The fall itself is unseen because the camera arrives at 29.73 |
| 6 | 6 s on one pipe cutaway, with a reverse tilt and 2.4 s dead | **FIXED** | 16.6-18.2 s: the x-ray descends to the new elbow exit. 18.3-19.2 s: pull back to the column in context, with no reverse tilt. 19.3-21.0 s: joint, leak beads, then rust. No near-static run remains |
| 7 | The driver never grips the nozzle; it sits at the groin | **PARTLY** (motion side fixed) | See below |
| 8 | The camera skims the car roof 4 times | **NOT FIXED** (5 times now) | See below |
| 9 | Event-file errors (rust 15 f early, drop_form, leak …) | **FIXED** | events.json is eye-measured (17 of 21 by eye). The by-eye check on the re-synced bed is above |
| 10 | Tail 0.21 s | **WITHDRAWN on re-measure** | By word timing the tail is 0.21 s ("gas." ends 30.89). The voice energy, however, falls below −35 dB at about 30.65 s, which leaves about 0.45 s of audible tail, inside the refs' 0.35-0.49 s |

Details for the longer rows:
- **#1, what-if chain (PARTLY).**
  - **Better:**
    - The chain now runs 11.5-13.1 s, about 7 pictures in 1.6 s: sheen hit, car overhead, asphalt, grate, ring, pipe, outfall, river.
    - The peak second (12 s) is pan 9.3 / zoom 18.3, down from 16.5 / 22.6.
    - Rain hitting the sheen and the streak starting hold for 0.6 s (11.5-12.07).
  - **Still wrong:**
    - The grate is readable for about 0.15 s (12.6-12.73).
    - At 12.07-12.13 the camera jumps up and flies over the car roof (12.13-12.27), so the streak path breaks on screen.
    - The grate sits on dark asphalt beside a curb and footpath, so it reads as a street, not the pad.
    - The river hold is 13.13-14.2 = **1.1 s** (target ≥ 1.5 s), and it arrives 0.45 s after "river".
    - The 0.5 s novelty share above 40 is unchanged.
- **#2, "those drops" (FIXED).**
  - **Fixed:** 8.1-9.4 s is one composed frame. The rainbow sheen is about 25 % W at 0.55-0.60 H, there is a slow push, and only the driver's feet are in frame (`s_rainoff`).
  - **Residual:** the rain beyond is a sliver at the top right, behind the car's tail, and the red car fills about 40 % of the frame. The dry-pad-versus-rain-line contrast is weak at phone size.
- **#3, bend (PARTLY).**
  - **Fixed:** the column now kinks into a clear Z of about 30° exactly on "collapsed" (25.13-25.2). The camera is parked for 25.2-26.1 s (near-static 25.4-26.1).
  - **Still wrong:**
    - The framing is from INSIDE the canopy, looking up. The column is about 5 % W (target ≥ 25 %).
    - The ceiling and fascia show no visible drop (`bend_cmp.jpg`). A first-time viewer still sees "a pole kinks under a roof that doesn't care".
    - At 26.3-26.6 s the camera swings across the car hood, which fills 40-50 % of the frame.
- **#4, payoff (PARTLY).**
  - **Fixed:** the column visibly un-bends at 28.13-28.40 s, which is real rewind language.
  - **Still wrong:**
    - The un-bend lasts 0.27 s while the camera pulls back and pans. It skims the car hood at 28.47-28.6.
    - **28.60 → 28.67 is a teleport** to the far wide. It is the largest 0.1 s change in the film (diff 101).
    - The wide holds **0.75 s** (28.67-29.4; target ≥ 1.5 s). It uses the same low, oblique eye-level angle as L2, and the canopy is a thin band at about 0.45 H.
    - The ghost columns (28.8-29.5) are invisible at this size.
    - A 0.27 s swoop follows (29.47-29.73), with the car filling half the frame at 29.53-29.6.
- **#7, grip and nozzle (PARTLY; the motion side is fixed).**
  - **Fixed:** the nozzle is at chest height in every driver frame, never at the hip or groin, and the palm rests on the handle (`grip2.jpg`).
  - **Still wrong:**
    - He never fills the car. The nozzle points at the rear flank in mid-air for the whole film, and the other hand hangs open.
    - So "When you fill up" has no filling action, and the loop frame is "a man aiming a nozzle at a car". This is staging, owned by the visual lens.
- **#8, car skims (NOT FIXED; 5 now).** The camera skims the car at:
  - 12.13-12.27 (roof, 40-50 %)
  - 22.0-22.4 (hood, about 35 %)
  - 26.3-26.6 (hood, 40-50 %)
  - 28.47-28.6 (hood)
  - 29.53-29.6 (body, about 50 %)

## Director's v3 open risks: confirm / reject
| risk | verdict | note |
|---|---|---|
| The scene > 0.3 list is inflated by the 15 fps hold | **AGREED** | My cadence measures are frame-rate independent |
| drop_splash at 81 is small | **REJECTED for motion** | The L1 splash and sheen read at 2.7-3.6 s |
| Ghost columns barely read | **CONFIRMED** | Invisible |
| The streak runs partly under the car | **CONFIRMED, and worse** | The streak leaves frame while the camera crosses the car roof |
| The river is on screen after the word | **CONFIRMED** | +0.45 s |
| The L8 wide is shorter than 1.5 s | **CONFIRMED** | 0.75 s |
| The grip is a hold pose | **CONFIRMED** | No filling |
| The fascia drop gives a green wipe | **CONFIRMED** | 16.07-16.3 s. The wipe hides the hand-off from the scupper to the column we land on |

## New defects (timestamp, what is wrong, why it matters, root cause)
- **N1. 4.07-4.73 s: the "crane" starts with a teleport.**
  - What is wrong:
    - At 4.07 → 4.13 the frame jumps from a driver mid-shot to a close-up of an island top (0.1 s diff 92, the third-largest in the film).
    - Then comes a 0.6 s flight across the bay at pump-top height, with a column passing the lens (4.33-4.40), before it settles on the wide.
    - Second 4 has zoom 11.8 %/frame, above Disney's maximum of 10.
  - Why it matters: it reads as a cut plus a whoosh, not a motivated crane up "this giant roof". v2's version was smoother.
  - Root cause: **camera** (keyframes too far apart, path through the island).
- **N2. 9.47-10.33 s: the lift is unreadable.**
  - What is wrong:
    - The camera flies up into the canopy ceiling: 9.80-10.0 s is a featureless beige field.
    - The slab is seen lifting for about 0.1 s (10.07-10.13). Then come 0.13 s of plain blue sky (10.20-10.27).
    - Then the view flips about 180° to straight down in one step (10.27 → 10.33).
    - The overhead "hole" hold (10.33-11.2, 0.9 s) is dominated by radiating rain-spray streaks over a tiny car and pump. The roof's cut edges barely read (`bend_cmp.jpg` 10.7 s).
  - Why it matters: "the roof is gone, so rain pours here" is the setup of the what-if. A first-time viewer sees "camera hits the ceiling, flash, blizzard".
  - Root cause: **camera** (path through or into the deck, a hidden-cut flip) **and staging** (the hole is shown only from directly above, with a dense splash layer).
- **N3. 11.5-14.4 s: the L4 to L5 block runs 0.45-0.9 s behind the voice.** See the sync table: the grate plays on "into the", the river on "So the roof's", and the roof on "own rain".
  - Why it matters: in Zack-style pacing the picture lands *on* the noun. Here the viewer hears "drain" over a car, then "roof" over a river.
  - Root cause: **timing** (the chain was slowed without moving its start earlier).
- **N4. 16.0-16.5 s: a fascia wipe and teleport hand off the scupper to the column.**
  - What is wrong: the fascia passes as a green wipe (0.1 s diffs 64-81), and the camera lands under the canopy at a column.
  - Why it matters: the water path "this scupper feeds *this* column" is broken at its key joint. The scupper pour itself (15.2-15.8) is good.
  - Root cause: **camera**.
- **N5. 21.0-25.2 s: the hurricane act is transit then a long, flat hold.**
  - What is wrong:
    - 21.0-22.4 s is a 1.4 s dolly past a pump and across the car hood.
    - 22.5-25.2 s is a 2.7 s wide under the dry canopy where only slanted rain changes. There is no wind event on the structure (panels, sway) before the kink.
  - Why it matters: "After Hurricanes Katrina and Rita" gets a calm interior with slanted rain. The escalation is carried by the label and the sound alone.
  - Root cause: **staging / cadence**.

## Strengths to keep
- The L1 drop: it hangs, a tracked fall, then the splash on "hit" above the band. The L8 landing is locked above the band.
- The L3 sheen hero frame: it finally shows "those drops".
- The roof gutter to scupper pour (15.2-15.8). The x-ray descent to the elbow exit (16.6-18.2). The pull-back to the column in context, then leak beads, then rust from the joint, which arrives 0.1-0.2 s after "rust".
- The kink lands exactly on "collapsed" with a parked camera, and the column now visibly un-bends on "All".
- There is no dead air: both near-static runs carry content.

## Scores (1-10 against the references; 10 = indistinguishable from Disney)
| sub-criterion | v1 | v2 | **v3** | one-line reason |
|---|---|---|---|---|
| Camera continuity and grammar | 5 | 6 | **6** | Still one take, and the peak speed dropped. But there are new teleports (4.07, 10.27 flip, 28.6), 5 car skims and 17 transit clusters, and the novelty share is 0.56 against Disney's 0.24 |
| Hero framing and readability of each action | 5 | 5 | **6** | The sheen hero frame, L8 lock, x-ray exit, rust cause and kink all read. The lift, the grate (0.15 s), the payoff wide and the bend scale do not |
| Cadence (holds, no strobe, no dead air) | 5 | 5 | **6** | Dead air is gone and there are real holds (1.3-1.7 s). But it is still whoosh-park, whoosh-park, and two seconds exceed Disney's maximum |
| Word-to-action sync | 8 | 7 | **6** | The hook, consequence and payoff are on the word. The whole L4-L5 block lags 0.45-0.9 s |
| Explanatory devices in motion | 4 | 6 | **6.5** | The x-ray, rust and un-bend improved. The lift got worse, the bend is too small with an inert roof, and the ghost columns are invisible |
| Payoff / loop staging | 4 | 5 | **6** | There is a real un-bend and a locked landing. The wide is 0.75 s and low, reached by a teleport and left by a 0.27 s swoop past the car |
| **Overall motion lens** | 5 | 6 | **6** (6.1) | |

## The 3 changes that would raise the score most (ranked, with estimated gain)
1. **Re-path and re-time L4 (9.4-14.4 s) on the words.** Estimated **+0.7 overall** (sync 6→7.5, hero 6→7, camera 6→6.5, cadence 6→6.5).
   - Drop the fly-into-the-ceiling move. From the L3 sheen frame, tilt up and back so the slab is seen lifting off the canopy (≥ 0.5 s, 9.4-9.9). Hold the
     open bay plus the rain curtain from a ¾ angle, not straight down, with a lighter splash layer, over "Rain would" (9.9-10.5).
   - Rain hits the sheen on "wash" (10.56).
   - Do ONE ground-level dolly that keeps the rainbow streak in frame the whole way, routed beside the car (never over it), so the grate fills the frame ON "drain" (11.76) on the pad's
     own surface.
   - Dive and pipe flight ≤ 0.5 s (11.9-12.4), river ON "river" (12.64), hold to about 13.4. The whip then lands on the roof on "roof's" (13.52).
   - Budget ≤ 10 %/frame for pan and zoom. The scupper-to-column hand-off at 16.0 should follow the water down the outside of C2, not wipe through the fascia.
2. **Rebuild the payoff (27.6-31.1 s) as un-bend, then one slow reverse crane, then a held high wide, then a push to the drop.** Estimated **+0.5 overall** (payoff 6→7.5, camera +0.5, devices +0.5).
   - Start the rewind about 0.5 s earlier: trim the bent-x-ray hold to 26.6-27.6.
   - Un-bend on a still camera (0.4 s), then ONE continuous reverse crane around the car (no hood skim, no teleport).
   - Land a HIGHER, more frontal wide where the canopy is ≥ 40 % W tall-and-wide, with the ghost columns readable (closer or more opaque). Hold it ≥ 1.3-1.5 s, from "keep" to "off".
   - Push down to the driver, arriving ≥ 0.4 s before the L8 drop lets go so its fall is seen. Keep the landing lock.
3. **Re-stage the hurricane act (21-26.6 s) around an outside view of the C2 corner.** Estimated **+0.4 overall** (hero +0.5, devices +0.5, cadence +0.5).
   - Replace the 1.4 s pump and hood dolly and part of the 2.7 s flat interior wide with a slow push toward the C2 corner from outside and below, as R9 asked.
   - Put a visible wind event on the structure before the kink.
   - At the kink, frame the column at ≥ 20-25 % W with the deck corner and fascia in frame, and make the 1.6 m corner drop readable.
   - Then push to the x-ray *around* the car.
   - While there, smooth the 4.07 s crane teleport. It is the same class of fix.

VERDICT: REWORK (motion lens 6/10: camera 6, hero/readability 6, cadence 6, sync 6, devices 6.5, payoff 6; every criterion is below 8)
