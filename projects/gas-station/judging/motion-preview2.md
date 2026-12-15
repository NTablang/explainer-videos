# MOTION, CAMERA & CADENCE: judge report, preview2 (gas-v2-animatic.mp4, 31.1 s, v2 animatic)

Judge: independent, motion lens. Previous round: `judging/motion-preview1.md` (v1, motion 5/10). As the coordinator note asks, I did NOT grade
resolution, noise, missing shadows, motion blur or look numbers. Whips are judged as they will play once motion blur is added.
**The brief's key-beat times are v1 times.** In v2 the whip lands at 13.3 s, the x-ray at 15.7 s and the rust at 19.9 s. Every time below
was measured on this file.

## Evidence (all in `judging/motion_p2_work/`)
- **Contact sheets at 2 fps.** `cand_2fps.jpg` (ours) and `disney_2fps.jpg` (the primary reference).
- **Beat-matched pairs.** `pairs_board.jpg` puts reference LEFT and ours RIGHT for 8 beats: hook, whole hero, what-if, chain, turn, mechanism, consequence, payoff.
- **10 fps strips with timestamps.** `s_drop.jpg` (0-3.5 s), `s_crane.jpg` (3.4-6.5), `s_rainoff.jpg` (6.3-9.9), `s_whatif.jpg` (9.6-13.6), `s_roof.jpg` (13.4-18.4), `s_rust.jpg` (18.2-21.8), `s_storm.jpg` (21.5-25), `s_bend.jpg` (24.6-28.2), `s_end.jpg` (27.9-31).
- **Every-frame and 15 fps strips.** `f30_lift.jpg` (9.8-10.4), `f30_splash2.jpg` (29.6-30.2), `f15_rewind.jpg` (28.1-29.5).
- **Larger stills.** `hr_board.jpg` has 20 beat stills with the caption band (0.72-0.82 H) drawn in magenta. `bend_cmp.jpg` shows 24.9 / 25.4 / 25.9 s.
- **Camera motion.** `cand_motion.csv` comes from `gates/motion.py`, and `tools/stats.py` gives the per-second numbers (Disney csv from round 1).
- **Picture novelty.** `tools/novelty.py` measures picture change with the caption band masked, per 0.5 s and per 0.1 s.
- **Scene cuts.** ffmpeg scene detection, run on the clean `director/animatic_v2/animatic.mp4` and on Disney.
- **Sound sync.** `gates/sfx_sync.py` was run against `director/events.json` twice, once on the candidate's audio and once on `sound/sfx_bed.wav`. The outputs are `ev_dir_sync.json` and `ev_dir2_sync.json`.
- **Rust onset.** Measured as R-B on the clean animatic frames 556-614.

## Measurements
| measure | v1 | **v2** | Disney (P) | note |
|---|---|---|---|---|
| scene cuts > 0.3 | 9 | **1** (13.30, the planned whip) | 2 | the cut-grade strobe is gone |
| scene changes > 0.2 | 18 | **3** (13.30, 13.37, 28.17) | 6 | |
| still frames (motion.py) | 1.2 % | **0.8 %** | 4.5 % | the genre median is 30 % on the playbook measure. We never rest the camera; we only park it |
| pan per frame, median / p90 / max (% W) | 0.49 / 5.2 / 79.8 | **0.29 / 3.4 / 77.4** | 0.40 / 4.3 / 53.4 | |
| **peak second, pan / zoom (%/frame, mean over the second)** | zoom 21.6 (12 s) | **pan 16.5 / zoom 22.6 (second 11)** | pan 8.7 / zoom 10.0 | the what-if chain is now **2.3x Disney's fastest second**, and worse than v1 |
| picture change per 0.5 s: median / share > 40 | 28.2 / — | **40.8 / 0.52** | 27.3 / 0.24 | we change the picture far more often than the reference |
| near-static windows (0.1 s diff ≤ 8, rain only) | 8.5-10.0, 19-22 | **8.0-9.7 (1.7 s), 12.4-13.2, 13.5-14.9, 19.0-21.4 (2.4 s), 23.2-23.9, 27.5-28.0** | short single steps | the rhythm is a fast transit then a parked hold, over and over |
| darkest frame (mean luma) | near-black whip frame at 14.40 | **0.196 (11.3 s)** | — | no black frames |
| voice end → file end | 0.165 s | **0.21 s** ("gas." ends 30.89) | 0.37 s | refs 0.35-0.49 s |

Word → picture (frames measured by eye on the strips):

| beat | picture | word | verdict |
|---|---|---|---|
| drop hangs | 0.8-1.4 s | "drops" 1.28 | on time |
| splash | 2.6-2.7 s | "hit" 2.64 | on time |
| wide lands | 4.6 s | "roof" 4.88 | on time |
| slab lifts | 9.93-10.3 s | "Rain" 9.92 | on time |
| grate bars fill frame | 11.6 s | "drain" 11.76 | on time |
| **river** | **11.9 s** | **"river" 12.64** | **0.7 s early**: "storm drain" plays over the river |
| whip to the roof | 13.3-13.5 s | "roof's" 13.52 | on time |
| x-ray column | 15.7 s | "pipe" 15.84 | on time |
| **rust colour** | **f597-600 (19.87-19.97 s)** | **"rust" 19.52** | **0.4 s late** |
| column leans | 25.2-25.6 s | "collapsed" 25.20 | on time |
| x-ray of the bent pipe | 26.3 s | "pipes" 26.48 | on time |
| fast pull-back | 28.2 s | "All" 28.16 | on time |
| L8 drop lands | ~29.87 s | "drops" 29.76 | on time |

## Sound-to-picture sync (judged against `director/events.json`, as the coordinator asked)
- **`sfx_sync.py` cannot judge this cut.** It passed 3 of 22 events on the candidate's audio and 6 of 22 on `sfx_bed.wav`.
  - Most of those failures are the tool's fault: with a camera that never stops, its "largest frame-diff spike in the window" lands on camera moves. For example, it puts drop_splash at 2.23 s, mid-fall, and bend at 25.7 s. Do not use it on this cut as a pass/fail.
  - The candidate's audio envelope is almost identical to the re-synced `sound/master.wav` (median |Δ| 0.12 dB, p90 1.07 dB). The re-sync therefore moves cues by only a few frames.
- **Off-cues and wrong event frames, checked by eye against the picture.** Cues sit at `planned_frame`; a cue is off when it misses the picture by more than 2 frames.
  1. **rust.** events.json says f583 (19.40 s), but the measured rust colour onset is **f597-600** (R-B 0.09 → 0.21). At f583 only the wet darkening has started. **A rust cue at 583 lands about 0.5 s before any rust is visible.** Fix the event to ~f598. The planned mix had it at 588, also early.
  2. **drop_form.** events.json says f33, but the drop is still hanging until about f42 and comes free at **f43**. Sound's eye correction (43) is right and director/events.json is wrong.
  3. **leak.** events.json says f563, but the wet stain appears on the wall at **~f568-571**. That is about 6 frames late against the cue.
  4. **gutter.** events.json says f436, but water is already entering the channel at **f412 (13.7 s)**. Treat it as continuous flow from the whip landing (sound has already done this).
  5. **pipe_drop.** No pipe is on screen at f462, where the camera is on the fascia and pumps. Delete the cue (sound has already deleted it).
  6. **Planned frame vs events.json, larger than 2 frames.** That is how far the candidate's cues sit from the picture:
     - nozzle_out: +4 f
     - deck_lift: −5 (−3 against the eye frame 299)
     - rain_hit: +5
     - grate_dive: +4
     - gust_L3: −4
     - gust_L7: +5
     - drop_splash2: +5 against the director, +1 against the eye frame 895
  7. **The L8 drop let-go (drop_form2) is not readable.** The camera arrives at 29.4 s with the drop already falling past the knee, so correctly it has no cue.

## Preview1 defects: status
| # | v1 defect | status | evidence |
|---|---|---|---|
| 1 | The hero is never seen: no establishing shot and no payoff pull-back | **PARTLY** | See below |
| 2 | 10.0-12.8 s what-if strobe | **NOT FIXED (changed form)** | See below |
| 3 | The deck "lifts" as a noisy dissolve | **FIXED (fast)** | `f30_lift.jpg`: the slab physically rises and slides out of frame at the top left (9.93-10.33 s) while the camera tilts up, then rain falls onto the car. It reads as "the roof moved away". It is quick (0.4 s), and the result is held only about 0.6 s before the camera tilts down |
| 4 | The drop is 3 px and both splashes land under the caption | **PARTLY** | See below |
| 5 | Unmotivated 180° whip at 3.9 s | **FIXED** | Replaced by a crane up and out past the fascia, motivated on "this giant roof". It is fast: about 15 m in 0.9 s, with zoom 9.6 %/frame in second 4 |
| 6 | 8.3-10 s dead hold; wet/dry line not composed | **PARTLY / key element NOT FIXED** | See below |
| 7 | The roof → column → slab water path is never followed | **PARTLY (mostly fixed)** | See below |
| 8 | 4.5 s locked on the column | **NOT FIXED (longer)** | See below |
| 9 | The bend is a rigid stick and the canopy does not respond | **NOT FIXED** | See below |
| 10 | The rewind reads as a hard cut with a floating nozzle | **PARTLY** | See below |
| 11 | Near-black whip frame at 14.40 s | **FIXED** | The darkest frame in the cut has mean luma 0.196 |
| 12 | The camera grazes the car and passes through rain at the lens | **PARTLY** | Rain at the lens is fixed. Car-roof grazes, where the red body fills a third to half of the frame for 0.1-0.3 s, remain at **11.1-11.2, 22.5-22.7, 25.8-26.6 and 28.3-28.35 s**. The 0.3 m gate passes, but a viewer reads them as near-collisions |
| 13 | Foreground rain sticks cross the hero | **FIXED** | 23-28 s: the rain is at depth. Some bokeh splash blobs near the lens remain in the wides (4.6-6.4, 23-25 and 28.5-29.1 s) |
| 14 | 0.165 s tail | **NOT FIXED** | 0.21 s, against refs of 0.35-0.49 s |

Details for the longer rows:
- **#1, hero shots (PARTLY).**
  - **Fixed:** 4.6-6.4 s is a real wide of the glowing canopy over the pumps in the rain, held 1.8 s on "this giant roof / is there for you". This is the biggest improvement in the cut.
  - **Still wrong:**
    - The wide is a very low, oblique, eye-level look along the front edge. The roof's form (a flat slab on columns) never reads the way Disney's centred, whole castle does (`pairs_board.jpg`).
    - The payoff wide is on screen only **0.6 s (28.5-29.1)**, between a 0.3 s reverse dolly and a 0.4 s forward swoop.
    - The video still ends on a hand and jeans.
- **#2, what-if strobe (NOT FIXED).**
  - **Fixed:** the 6 cut-grade jumps are gone (no scene > 0.3 in 10-13 s).
  - **Still wrong:** the cut-strobe has become a speed-strobe.
    - Second 11 is the fastest second in the video: pan 16.5 and zoom 22.6 %/frame, against Disney's 8.7 / 10.0.
    - 10.9-11.9 s holds **8 pictures in 1.0 s**: shoe and sheen (0.1 s), wheel (0.1), car roof graze (0.1), streak on the asphalt (0.1), grate (0.2), grate bars (0.1), pipe (0.2), then the river.
    - RC7 asked for "4 readable holds ≥ 0.6-0.8 s". The real holds are about 0.6 s of rain after the lift and 1.35 s on the river; everything between them is transit.
    - "Rain hits sheen" lasts 0.1 s. The streak-to-grate dolly lasts 0.3 s.
    - Motion blur in the final will make this window *less* readable, not more.
- **#4, drop and splashes (PARTLY).**
  - **L1 fixed.** The drop hangs at the spout for 0.8-1.4 s at about 3 % W, amber, readable. The camera tracks the fall with a slow-mo, and it lands at about 0.62 H, clear of the band, on "hit".
  - **L8 not fixed.**
    - The drop is about 2 % W and lands at about 0.67 H at 29.87 s.
    - The camera then keeps tilting, so in 0.2 s the splash and sheen are carried to **0.85-0.95 H**, under "of gas" (`f30_splash2.jpg`). It confirms the captions agent's flag.
- **#6, "keep rain off those drops" (PARTLY; the key element is NOT FIXED).**
  - **Fixed:** the rain line is now visible a few metres beyond the car.
  - **Still wrong:**
    - "Those drops" are **not in frame**. At 8.0-9.8 s the frame is the driver, the car and a curb corner, and the sheen is not visible at phone size (`hr_board.jpg` 8.8 s).
    - It is still a dead hold: 8.0-9.7 s is 1.7 s with only rain changing.
    - The confirmed director risk 1 (sheen too small) is the cause.
- **#7, water path (PARTLY, mostly fixed).**
  - **Fixed:** this is the best mechanism beat now.
    - 13.5-15.1 s: the roof gutter fills and flows to the outlet.
    - 15.7-17.4 s: the camera follows the blue water *down* inside the x-ray pipe, past a coupling.
    - 17.4-18.4 s: the camera reaches the column base.
  - **Still wrong:**
    - The hand-off from the outlet into the column top is never in frame: the camera drops outside the fascia for 15.1-15.7 s.
    - The column we arrive at is not shown to be the one the outlet feeds.
    - "Away under the slab" is not shown; the pipe simply ends in the floor.
- **#8, column hold (NOT FIXED, longer).**
  - 15.8-21.7 s is **6 s of the same frame-filling white pipe in a cutaway**.
  - Inside that, 19.0-21.4 s is **2.4 s near-static** (0.1 s diff 5-8, which is rain alone).
  - At 18.4-18.6 s the camera tilts back up the same pipe it has just descended.
  - The rust bloom (19.9-20.2 s) is the only event in the last 3 s.
- **#9, bend (NOT FIXED).** See `bend_cmp.jpg`, 24.9 / 25.4 / 25.9 s.
  - The column leans about 10° from a collar near its base.
  - The fascia band and the ceiling above it are unchanged; no corner sag is visible at phone size.
  - The camera is pushing and panning during the bend, so parallax eats part of the lean (playbook lesson 24: don't move the camera when the motion is the point).
  - The bent column is about 11 % W. A first-time viewer sees "a pole tilts a bit under a flat roof", not "collapsed".
- **#10, rewind (PARTLY).**
  - **Fixed:** there is no hard cut and no floating-nozzle frame.
  - **Still wrong:** there is no rewind language either (`f15_rewind.jpg`).
    - At 28.2 s the column is still bent; by 28.5 s we are outside and everything is fine.
    - Nothing visibly un-bends or reverses. It reads as a fast pull-back, not as time running backwards.
    - The camera also passes low over the car roof at 28.3 s.

## Scores (1-10 against the references; 10 = indistinguishable from Disney)
| sub-criterion | v1 | **v2** | one-line reason |
|---|---|---|---|
| Camera continuity and grammar (one world, disguised transitions) | 5 | **6** | One take, one planned whip, no black frames and no 180° whip. But transits run up to 2.3x Disney's speed, the camera grazes the car roof 4 times, and the rewind has no reverse language |
| Hero framing and readability of each action | 4 | **5** | Big gains: the L1 drop, the canopy wide, the roof gutter, the pipe water and the rust. But the L3 drops are absent, the grate and streak get 0.1-0.3 s, the bend is small and the roof doesn't respond, the L8 splash slides into the band, and the nozzle is never gripped |
| Cadence (new info every few s, holds ≥ 1.5 s, no strobe, no dead air) | 5 | **5** | The cut-strobe became a speed-strobe at 10.9-11.9 s. There are 6 s on one pipe with 2.4 s dead, a 1.7 s dead hold at 8-9.7 s, and a 0.6 s payoff between two swoops |
| Word-to-action sync | 8 | **7** | Most beats land within 0.1-0.2 s. The river lands 0.7 s early on "drain". The rust lands 0.4 s late, and its event frame is 15 f early, so the cue is off. Several cues are off by 4-5 f |
| Explanatory devices in motion (what-if, x-ray, bend, rewind) | 4 | **6** | The lift is physical, and the x-ray follows the water down the pipe. The rust grows from the joint inside the steel. The bend and the rewind are still unconvincing |
| Payoff / loop staging | 4 | **5** | The whole-canopy wide now exists but gets 0.6 s. The cut ends on hands, and the loop echo works |
| **Overall motion lens** | 5 | **6** | |

## Director's V2 open risks: confirm / reject
1. **Sheen is small.** **CONFIRMED and worse than stated.** In L3 (8.0-9.8 s) the sheen is not visible at all at phone size, so "those drops" has no picture. In L1 it is a faint ring by the shoe (3.0-3.6 s).
2. **Grate and river are dark; rocks look papery.** **CONFIRMED.** Brightness and the rocks belong to the visual lens. For motion, the grate is readable for only about 0.2 s (11.4-11.6). The river hold is 11.9-13.25 = **1.35 s** (RC7 asked ≥ 1.5 s), and it arrives 0.7 s before the word "river".
3. **The L4a lift reads weakly in a still but reads in motion.** **PARTLY CONFIRMED.** In motion it does read as a slab sliding away, but it takes 0.4 s while the camera tilts, and the "no roof, rain falls here" result is held only about 0.6 s.
4. **L7 wide p95 clips.** Not graded in this lens.
5. **The whips depend on motion blur.** **ACCEPTED for the 13.3 s whip only.** The 10.9-11.9 s transit carries story content (sheen → streak → grate → pipe), so blur will hide that content. That window is a timing and camera fault, not a blur issue.

## Defects (timestamp, what is wrong, why it matters, root cause)
1. **10.9-11.9 s: the what-if chain is still unreadable.**
   - What is wrong: 8 pictures in 1.0 s, pan 16.5 %/frame and zoom 22.6 %/frame (Disney's maximum is 8.7 / 10.0). The streak gets 0.1 s, the grate 0.2 s, and the camera grazes the car roof on the way. The river then arrives 0.7 s before "river".
   - Why it matters: this is the video's core causal chain (drop → drain → river). A first-timer hears it but sees a smear.
   - Root cause: **camera / timing**.
2. **8.0-9.7 s: "keep rain off those drops" never shows the drops.**
   - What is wrong: the frame is the driver, the car and a curb, with the camera parked for 1.7 s.
   - Why it matters: the rule's object (the drops on a dry pad, with the rain a few metres away) is the whole contrast of the line.
   - Root cause: **staging** (sheen scale and camera composition).
3. **25.2-25.8 s: the "collapse" is a roughly 10° lean of a column about 11 % W wide.**
   - What is wrong: the fascia and deck corner do not move, and the camera pushes and pans through the bend.
   - Why it matters: the line "collapsed columns" gets a pole leaning under an unmoved roof. A first-time viewer sees something physically impossible, and not a collapse.
   - Root cause: **mechanics** (no corner sag reaches the screen) **plus camera** (moving during the action).
4. **28.2-29.5 s: the payoff is a whoosh-park-whoosh.**
   - What is wrong: a 0.3 s reverse dolly with no un-bend, a 0.6 s wide, then a 0.4 s swoop of about 20 m.
   - Why it matters: Disney ends on the whole hero, held, with the number. We give the "that" 0.6 s.
   - Root cause: **camera / timing**.
5. **30.0-30.2 s: the L8 splash and sheen are carried into and under the caption band by the continuing tilt.**
   - What is wrong: the splash lands at 0.67 H, but within 0.2 s it sits at 0.85-0.95 H, under "of gas".
   - Why it matters: the last visible consequence of the video sits under the caption.
   - Root cause: **camera** (tilt not locked after the landing).
6. **15.8-21.7 s: 6 s of the same frame-filling pipe cutaway.**
   - What is wrong:
     - 18.4-18.6 s: the camera tilts back up the pipe it has just descended.
     - 19.0-21.4 s: 2.4 s near-static.
     - The rust appears 0.4 s after "rust".
   - Why it matters: dead air on the longest single subject in the video.
   - Root cause: **timing / camera**.
7. **0.0-4.0 s and 29.4-31.0 s: the driver never grips the nozzle.**
   - What is wrong:
     - At 0.0-0.4 and 30.5-31.0 s the palm rests on top of the nozzle body.
     - At 0.5-1.4 s and 3.8-4.0 s the nozzle hangs at his hip while the hand is open beside it.
     - At 7.8-9.8 s the white nozzle sits at his groin.
   - Why it matters: RC2 said "the nozzle never floats". On a macro hero it reads as broken, and the groin position risks an unintended laugh.
   - Root cause: **mechanics** (arm solve / grip pose) and **staging**.
8. **11.1-11.2, 22.5-22.7, 25.8-26.6, 28.3-28.35 s: the camera skims the car roof, which fills a third to half of the frame.**
   - What is wrong: the camera paths run low over the car.
   - Why it matters: it reads as a near-collision, and the red blur masks the move's destination.
   - Root cause: **camera** (path routed over the car instead of around it).
9. **Event-file errors that will mis-sync cues.**
   - What is wrong: rust f583 should be about f598. drop_form f33 should be f43. leak f563 should be about f569. The planned-frame cues are 4-5 frames off for nozzle_out, deck_lift, rain_hit, grate_dive, both gusts and drop_splash2.
   - Why it matters: a sound arriving before its picture feels fake, and the rust one is 0.5 s early.
   - Root cause: **audio / timing** (the director's event measurement on a moving camera).
10. **31.1 s: the tail is 0.21 s** (refs 0.35-0.49 s). The loop restart feels clipped. Root cause: **timing**.

## Strengths to keep
- The canopy wide on "this giant roof" (4.6-6.4 s): the "that" finally exists.
- The L1 drop: it hangs, a slow-mo tracked fall, and a splash on "hit" above the band.
- Roof gutter → x-ray pipe descent with visible water: one continuous move.
- Rust grows outward from the joint, inside the cut window.
- No cut-grade jumps besides the planned whip, no black frames, and the loop echo (nozzle back in the filler at 30.6-31.0 s, matching frame 0).

## The 3 changes that would raise the score most
1. **Rebuild 9.9-13.3 s as readable holds on one slower path, routed around the car, never over it.**
   - Lift the slab and hold "no roof, rain pours here" for at least 0.8 s.
   - Tilt down onto the sheen as rain hits it (≥ 0.6 s, sheen ≥ 10 % W above 0.70 H).
   - Do one dolly that follows the streak to the grate (≥ 0.7 s), then the dive and pipe flight (≤ 0.5 s).
   - Arrive at the river on "river" 12.64 and hold ≥ 1.5 s.
   - Budget ≤ 10 %/frame for pan and zoom.
   - Fund the time by moving the move start into the 8.0-9.7 s dead hold. That hold must itself be recomposed with the sheen in the foreground and the rain line beyond, on a slow push (this also fixes defect 2).
2. **Re-stage the payoff (28.16-31.1 s) as a real rewind plus a held whole-canopy wide.**
   - In the first 0.4-0.5 s the column visibly un-bends and the slanted rain straightens. Disguise the reverse dolly with that, not with the car roof.
   - Hold a higher, more frontal wide that shows the whole canopy over the pumps for ≥ 1.5 s, from "All to keep" to "rain off".
   - Then push down to a driver who actually grips the nozzle.
   - Lock the tilt once the L8 drop lands so the splash stays above 0.70 H.
   - Extend the tail to about 0.4 s.
3. **Make the bend a physical event shot by a still camera.**
   - Frame the C2 corner wide enough to see the fascia and deck corner, with the column ≥ 25 % W, and park the camera for the bend at 25.0-25.8 s.
   - The deck corner and fascia visibly drop with the column.
   - Then push to the x-ray.
   - Take the time from the 6 s pipe stretch: after the column base, pull back to column-in-context and start the rust on "rust" 19.52 (event about f598, not f583), with no reverse tilt.

VERDICT: REWORK (motion lens 6/10; camera 6, hero/readability 5, cadence 5, sync 7, devices 6, payoff 5; all criteria below 8)
