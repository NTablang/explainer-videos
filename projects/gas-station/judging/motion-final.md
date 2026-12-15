# MOTION, CAMERA & CADENCE: judge report, FINAL (gas-v3-final.mp4, 1080x1920, true 30 fps, 933 f, 31.1 s)

Judge: independent, motion lens. Earlier rounds: `motion-preview1.md` (v1, 5), `motion-preview2.md` (v2, 6), `motion-preview3.md` (v3 animatic, 6).
Per the coordinator note, this is the same edit as the v3 animatic, now at full quality: 32 spp, shadows, motion blur and true 30 fps.
**I verified that it is the same edit.** I compared the final against the v3 animatic at 10 fps with a ±0.2 s best-match search. 295 of 311 samples match best at offset 0. The other 16 are off by 1-2 samples, all on fast transits, which is the 15 fps hold phase. Because the edit is the same, every timing finding from preview3 still applies. This round I graded what the full-quality render changes: the motion blur, true 30 fps, the rain shader and the re-synced sound.

## Evidence (all in `judging/motion_final_work/`)
- **10 fps strips, with a timestamp on every tile:** `s_drop`, `s_crane`, `s_rainoff`, `s_whatif`, `s_roof`, `s_rust`, `s_storm`, `s_bend` and `s_end` (all `.jpg`). I looked at all of them.
- **Every-frame (30 fps) strips:**
  - `f30_a.jpg`: L1 splash f75-90, lift f288-300, rust f592-602
  - `f30_b.jpg`: kink f756-771, rewind f840-852, L8 landing f888-900
  - `f30_bend.jpg`: f740-755
- **Beat-matched board:** `pairs_board.jpg`, Disney LEFT | ours RIGHT. Beats: hook, whole hero, what-if, chain, turn, mechanism, consequence and payoff.
- **Full-resolution frames:** `hr_board.jpg` (f321 overhead hole, f378 grate, f927 final frame).
- **Camera stats:**
  - `cand_motion.csv` comes from `gates/motion.py` on the final at native 30 fps and is summarised by `tools/stats3.py`.
  - Comparison rows: the v3 animatic csv (halved to per-30-fps-frame units), plus the v2 and Disney csvs.
- **Novelty:** `tools/novelty.py` measures picture change per 0.5 s with the caption band masked. `tools/jumps.py` measures 0.1 s jumps and near-static runs.
- **Sharpness and smear:** `tools/sharp.py`, the `sharp` column of motion.py.
- **Sync:**
  - `gates/sfx_sync.py` against `director/events.json` with `--audio sound/sfx_bed.wav`; output in `ev_dir_sync.json`.
  - By-eye onsets: `tools/onset.py`, the largest 30 ms RMS rise within ±0.35 s of each eye frame, run on the bed and on the final's audio track.
  - Rust onset: R-B pixel fraction at every frame from f578 to f602.
- **Grade:** `measure_still.py` on 16 beat stills (the numbers are inline in my log). Grade belongs to the visual lens; I report nothing from it here.

## Measurements
| measure | v2 | v3 animatic | **FINAL** | Disney (P) | note |
|---|---|---|---|---|---|
| still camera % (motion.py) | 0.8 | 1.9 | **3.1** | 5.3 | slightly more rest, still a camera that almost never stops |
| pan per frame, median / p90 (% W) | 0.29 / 3.4 | 0.33 / 5.3 | **0.31 / 5.0** | 0.40 / 4.3 | |
| zoom p90 (%/frame) | 10.4 | 12.0 | **13.1** | 5.8 | 2.3x Disney |
| seconds over Disney's peak (pan > 8.7 or zoom > 10) | 11, 28 | 4, 12 (estimated from 15 fps) | **4 s (13.0/10.8), 10 s (2.7/10.7), 12 s (12.1/27.2), 16 s (6.1/14.1)** | none | Measured at the true frame rate, the whips are harder than the 15 fps estimate suggested. 12 s is 2.7x Disney's peak zoom. Caveat: motion.py fits less reliably on blurred frames, but the novelty measure below agrees |
| picture change per 0.5 s, median / share > 40 | 40.8 / 0.52 | 41.8 / 0.56 | **44.0 / 0.56** | 27.3 / 0.24 | unchanged. We change the picture 2.3x as often as the reference |
| near-static runs (0.1 s diff ≤ 4, ≥ 0.5 s) | — | 8.4-9.4, 25.4-26.1 | **8.3-9.4, 25.3-26.1** | — | both carry content (sheen, bend). No dead air |
| largest 0.1 s jumps | — | 28.7 (101), 10.1 (95), 4.1 (92) | **16.2 (102), 9.8 (98), 29.5 (88), 4.1 (86), 28.6 (81), 12.1 (75), 10.1 (73), 13.0 (73)** | 2 hard cuts | each reads as a cut inside the "one take" |
| frames below 55 % of median sharpness | 15.4 % | — | **6.3 %** | 8.3 % | Motion blur does not over-soften on average. Rain streaks inflate the sharpness metric, so see the by-eye smear table below |

### By-eye smear runs (transit frames where nothing is identifiable at phone size)
| run | s | what the viewer sees |
|---|---|---|
| 4.0-4.5 | 0.5 | Driver → beige smear → column past the lens → wide |
| 7.3-7.5 | 0.2 | Blurred dive past the car hood to the sheen |
| 9.4-10.3 | 0.9 | Car smear, then featureless beige ceiling (9.8-10.0), a 1-frame slab glimpse (10.1), plain blue (10.2) and a blurred flip down (10.3) |
| 11.3-11.5 | 0.2 | Overhead → car roof smear |
| 12.1-12.5 | 0.4 | Sheen → red car body smear → rain-blurred asphalt. **The rainbow streak's path to the grate is never visible** |
| 13.0-13.1 | 0.2 | Pipe → river smear |
| 14.2-14.3 | 0.2 | River → roof whip |
| 15.9-16.3 | 0.4 | Scupper → green fascia wipe → under-canopy pan. This is the longest low-sharpness run in motion.py (15.67-16.23) |
| 28.5-28.7 | 0.2 | Rewind → wide teleport |
| 29.5-29.7 | 0.3 | Wide → car smear → driver |
| **total** | **≈ 3.5 s (11 % of runtime)** | Disney spends 2 cuts and a few short whips on the same job |

At full quality the blur is a net plus. The animatic's teleports now read as deliberate whooshes rather than strobes. But the blur hides the camera's problems rather than fixing them: the whips still land on the wrong word, and 3.5 s of the film is unreadable transit.

### Word to picture (same edit; re-checked on the final, word times from `audio/vo/vo.words.json`)
| beat | picture (final) | word | verdict |
|---|---|---|---|
| drop forms / lets go | 1.4 s | "drops" 1.28 | on time |
| splash and sheen | f80 = 2.67 s | "hit" 2.64 | on time |
| canopy wide | 4.6-4.7 s | "roof" 4.88 | on time |
| sheen hero frame | 8.0-9.4 s | "those drops" 8.88 | on time |
| slab lift | f297-300 is the ceiling only. The slab is seen at about 10.1 for 1 sample | "Rain" 9.92 | unreadable |
| rain hits the sheen / streak starts | 11.5-11.6 / 11.6-12.0 | "wash them down" 10.56-11.04 | **0.5-0.9 s late** |
| grate in frame | 12.5-12.7 (full-res `hr_board` f378: readable, under the caption "into the river") | "drain" 11.76 | **+0.8 s late**. The "the storm drain" caption plays over the sheen close-up (11.3-12.2) |
| river settles | 13.2 | "river" 12.64 | **+0.55 s late**. The river holds under "So the roof's" until 14.1 |
| roof lands | 14.4 | "roof's" 13.52 | **+0.9 s late** |
| x-ray pipe | 16.5-16.6 | "pipe" 15.84 / "hidden inside" 16.32 | late on "pipe" |
| rust | grows from f586 (19.53), readable from f595-596 (19.83-19.87) | "rust" 19.52 | +0.3 s to readable. Acceptable |
| column kinks | f752-755 (25.07-25.17) | "collapsed" 25.20 | on time |
| un-bend | f844-849 (28.13-28.30) | "All" 28.16 | on time |
| L8 sheen appears | f893-894 (29.77-29.80) | "drops" 29.76 | on time. **The fall itself is still never on screen**: the camera is mid-swoop until 29.73 |

### Sound-to-picture sync (re-synced final mix)
- **`sfx_sync.py` still cannot judge this cut: 5 of 21 events pass.**
  - Its "picture event" is the largest frame-difference spike, and that lands on camera moves.
  - Examples: it puts drop_splash at 3.13 (the eye says 2.67), bend at 24.57 (the eye says 25.1) and rewind at 28.63, which is the teleport, not the un-bend.
  - Do not use it as pass/fail.
- **By-eye check on `sound/sfx_bed.wav`** (it correlates with the final's audio at −1 ms lag, so it is the mix that shipped):

  | event | eye frame (s) | sound onset (s) | offset |
  |---|---|---|---|
  | drop_form | 1.40 | 1.40 | 0 f |
  | drop_splash | 2.67 | 2.67 | 0 f |
  | deck_lift | ≈10.07 | 10.01 | −1.8 f |
  | rain_hit | 11.5-11.6 | 11.60 | 0 to +3 f |
  | grate_clank | grate fills frame 12.6-12.7 | 12.74 | +1 to +4 f |
  | river_splash | settle 13.2 | 13.18 | within 1 f |
  | whip | 14.25 | 14.25 | 0 f |
  | gutter | 15.2 | 15.23 | +0.9 f |
  | leak | 19.1-19.2 | 19.19 | within 3 f |
  | rust | first growth 19.53 | 19.50 | −1 f (about 9 f before rust is *readable*) |
  | buckle | kink starts 25.07-25.1 | 25.07 | within 1 f |
  | rewind | 28.13-28.15 | 28.12 | within 1 f |
  | splash2 | 29.77-29.80 | 29.80 | within 1 f |

  **The impacts are now on the picture.** The preview3 candidate carried the pre-resync mix, and that defect is gone. The full-mix onsets on the final's own track (±5-7 f) are masked by the voice and are not evidence of drift.

## Preview3 defects: status
| # | preview3 defect | status | evidence on the final |
|---|---|---|---|
| p2#1 | What-if chain unreadable / too fast | **NOT FIXED** (same edit; worse measured peak) | See below |
| p2#3 | Bend: column about 5 % W, inert roof, camera swings | **PARTLY** (unchanged) | See below |
| p2#4 | Payoff: whoosh-park-whoosh, short low wide | **PARTLY** (unchanged) | See below |
| p2#7 | Grip / no filling action | **PARTLY** (unchanged, staging) | Nozzle at chest height, palm on the handle. He never fills the car, and the free hand swings open in the L8 loop frame (30.0-31.0) |
| p2#8 | Camera skims the car (5) | **NOT FIXED** (7 counted at true 30 fps) | See below |
| N1 | 4.07 crane teleport | **NOT FIXED** (masked by blur) | See below |
| N2 | 9.47-10.33 lift unreadable | **NOT FIXED**. Full quality makes the hold *busier* | See below |
| N3 | L4-L5 block 0.45-0.9 s behind the voice | **NOT FIXED** | Grate +0.8, river +0.55, roof +0.9 s (table above). On screen, the "storm drain" caption sits over the sheen and "into the river" sits over the grate |
| N4 | 16.0-16.5 fascia wipe hands the scupper to the column | **NOT FIXED. It is now the single largest 0.1 s jump in the film** | 16.2 s diff 102. It is also the longest low-sharpness run (15.67-16.23). The water path "this scupper → this column" breaks at its key joint |
| N5 | Hurricane act: transit, then a flat hold | **NOT FIXED** | See below |
| sync | Candidate carried the pre-resync mix | **FIXED** | By-eye impacts within 0-3 f (table above) |

Details for the longer rows:
- **p2#1, what-if chain (NOT FIXED).**
  - Second 12 now measures pan 12.1 / zoom 27.2 %/frame. The 15 fps estimate was 9.3 / 18.3, and Disney's maximum is 8.7 / 10.
  - From 12.1 to 12.5 the camera smears over the car body, so the streak's route to the grate is never seen.
  - The grate is readable for about 0.2 s (12.5-12.7).
  - The river hold is 13.2-14.1 = 0.9 s (target ≥ 1.5 s).
- **p2#3, bend (PARTLY, unchanged).**
  - Good: the kink lands at 25.07-25.17, on "collapsed", with the camera parked from 25.3 to 26.1.
  - Still wrong:
    - The column is about 5 % W, seen from inside, looking up.
    - The ceiling and fascia do not visibly drop.
    - The hood swing at 26.3-26.6 fills 40-50 % of the frame.
- **p2#4, payoff (PARTLY, unchanged).**
  - Good: the column un-bends at 28.13-28.30.
  - Still wrong:
    - The un-bend plays while the camera pulls back and pans.
    - 28.5 → 28.7 is a teleport to the far wide (diff 81).
    - The low, oblique wide holds 28.7-29.4 = 0.7 s, with the canopy a thin band at about 0.45 H.
    - The ghost columns are invisible.
    - A 0.3 s swoop past the car follows (29.5 diff 88).
- **p2#8, car skims (NOT FIXED; 7 at true 30 fps).**
  - Skims: 7.4-7.5 (hood), 9.5-9.7 (body smear filling the lower half), 11.3-11.5 (roof), 12.1-12.3 (body, about 60 %), 21.9-22.4 (hood), 26.3-26.6 (hood), and 28.4-28.6 plus 29.5-29.7 (body).
  - 9.5-9.7 and 7.4-7.5 were hidden by the 15 fps hold in the animatic.
- **N1, crane teleport (NOT FIXED, masked by blur).**
  - 4.0-4.5 is now a 0.5 s blur whoosh: driver, beige smear, a column through the lens at 4.4-4.5, then the wide.
  - It reads as "whip transition", which is better than the animatic's hard jump. But it is still a jump (diff 86, 4th-largest), and second 4 is pan 13.0 / zoom 10.8, over Disney's maximum.
- **N2, lift (NOT FIXED; the hold is busier at full quality).**
  - Path: the camera still dives past the car (9.4-9.7), flies into a featureless ceiling (9.8-10.0), glimpses the slab for 1 sample (10.1), shows blue sky (10.2), then flips straight down (10.3).
  - Rain at full quality: the dithered rain, with motion blur, reads as a radiating white blizzard covering about 60 % of the overhead hold (10.4-11.2). The hole's cut edges are visible at full resolution (`hr_board` f321) but faint at phone size.
  - Note: the coordinator's "rain may look softer" did NOT help here.
- **N5, hurricane act (NOT FIXED).**
  - 21.0-22.4 is a dolly past a pump and the car hood.
  - 22.5-25.1 is a 2.6 s fixed wide under a dry ceiling where only slanted rain moves. There is no wind event on the structure before the kink.

## New defects (visible only at full quality)
- **F1. About 3.5 s (11 %) of the runtime is unreadable motion-blur transit** (table above).
  - What is wrong: the blur turns each teleport into a whoosh, but every one of those whooshes still starts and ends on the wrong word in L4-L5.
  - Why it matters: at phone size the first-time viewer gets "blur, picture, blur, picture" at a rate of one change every 0.5 s (novelty share 0.56 against Disney's 0.24). The mechanism beats between the whooshes are good. The connective tissue is noise.
  - Root cause: **camera** (path through geometry, keyframes too far apart). Blur is a symptom carrier, not the cause.
- **F2. 10.4-11.2 s: the dithered rain plus motion blur makes the overhead "hole" hold read as an explosion or blizzard.**
  - What is wrong: radiating white streaks cover the pumps and car.
  - Why it matters: this is the frame that has to say "no roof → rain lands on the pad".
  - Root cause: **staging / fx**. A straight-down camera through a dense rain layer, with no ¾ view.
- **F3. The true-30-fps measure shows the whips are harder than the animatic estimate.**
  - Four seconds now exceed Disney's peak (4, 10, 12 and 16 s). It was two.
  - Root cause: **camera**.
- **F4. Captions and picture disagree in L4** ("the storm drain" over the sheen, "into the river" over the grate).
  - This is the visible symptom of N3. The captions are correctly on the voice; the picture is late.
  - Root cause: **timing**.

## Strengths to keep (confirmed at full quality)
- **The L1 hook.** A hanging drop, a clean fall at 1.4-1.7 and the splash at f80 exactly on "hit", with the sheen held above the caption band. Motion blur on the fall looks real.
- **The sheen hero frame (8.0-9.4)** and the gutter-to-scupper pour (15.2-15.8), which reads very well at full resolution.
- **The x-ray descent to the elbow exit (16.6-18.2)**, then the pull-back to context, the leak beads and rust growing from the joint.
- **The kink lands on "collapsed" with a parked camera.** The un-bend lands on "All".
- **SFX impacts sit on the picture within 0-3 f.**
- **The L8 landing is locked**, with the sheen at about 0.6-0.67 H, clear of the band.

## Scores (1-10 against the references; 10 = indistinguishable from Disney)
| sub-criterion | v1 | v2 | v3 anim | **FINAL** | one-line reason |
|---|---|---|---|---|---|
| Camera continuity and grammar | 5 | 6 | 6 | **6** | Blur turns the teleports into whooshes (+), but there are 4 seconds over Disney's peak, 7 car skims and 8 jumps of 0.1 s diff ≥ 73 |
| Hero framing and readability of each action | 5 | 5 | 6 | **6** | Hook, sheen, pour, x-ray, rust and kink read. The lift, the grate (0.2 s), the overhead hole (blizzard), the bend scale (5 % W) and the payoff wide do not |
| Cadence (holds, no strobe, no dead air) | 5 | 5 | 6 | **6** | No dead air and no strobe now (true 30 fps). Still whoosh-park, with novelty 0.56 against 0.24 and about 3.5 s of transit smear |
| Word-to-action sync (incl. SFX on picture) | 8 | 7 | 6 | **6.5** | SFX is now on the picture (+0.5). The L4-L5 block still lags 0.55-0.9 s |
| Explanatory devices in motion | 4 | 6 | 6.5 | **6.5** | The x-ray, pour and rust work. The lift device is unreadable, the ghost columns are invisible and the roof is inert at the bend |
| Payoff / loop staging | 4 | 5 | 6 | **6** | The un-bend is real. The teleport, the 0.7 s low wide, the swoop past the car and the unseen L8 fall remain |
| **Overall motion lens** | 5 | 6 | 6 | **6** (6.2) | |

## Top 5 root-cause defects
1. **9.4-14.4 s: L4 camera path and timing.** A fly into the ceiling, a 1-sample slab, a flip to a blizzard overhead and a smear over the car. Grate, river and roof land 0.55-0.9 s after their words. Root cause: **camera + timing**.
2. **28.4-29.8 s: payoff.** Un-bend under a moving camera, a teleport (diff 81), a 0.7 s low wide, a swoop past the car, and the L8 drop's fall never on screen. Root cause: **camera + staging**.
3. **15.9-16.3 s: the scupper-to-column hand-off.** A green fascia wipe, the largest 0.1 s jump in the film (102) and the longest smear. Root cause: **camera**.
4. **21.0-25.2 s: hurricane act.** A 1.4 s dolly past the hood, then a 2.6 s flat interior hold. No wind event on the structure. The hero column is about 5 % W when it kinks. Root cause: **staging + cadence**.
5. **Whole film: whoosh-park grammar.** 7 car skims, the 4.0-4.5 crane teleport, novelty 0.56 against 0.24, and 4 seconds over Disney's peak. Root cause: **camera** (keyframe spacing and paths through geometry).

## The 3 changes that would raise the score most (ranked, with estimated gain)
1. **Re-path and re-time L4 (9.4-14.4 s) on the words.** Estimated **+0.7 overall** (sync 6.5→7.5, hero 6→7, camera 6→6.5, cadence 6→6.5).
   - From the sheen frame, tilt up and back so the slab is seen lifting (≥ 0.5 s, 9.4-9.9). Hold a ¾ view of the open bay with a lighter rain layer over "Rain would". Never go straight down through the dense layer.
   - Rain hits the sheen on "wash" (10.56).
   - One ground-level dolly beside the car, never over it, keeping the rainbow streak in frame, so the grate fills the frame ON "drain" (11.76).
   - Dive plus pipe in ≤ 0.5 s, the river ON "river" (12.64) and held to about 13.4, then the whip lands on the roof ON "roof's" (13.52).
   - Budget ≤ 10 %/frame for pan and zoom.
   - Render cost: about 150 frames at the measured ~10 s/frame, roughly 30 cr at the benchmark's ~0.21 cr/frame. Re-sync the sound for 9-15 s afterwards.
2. **Rebuild the payoff (27.6-31.1 s).** Estimated **+0.5 overall** (payoff 6→7.5, camera +0.5, devices +0.5).
   - Trim the bent x-ray hold so the rewind starts about 0.5 s earlier.
   - Un-bend on a still camera (0.4 s), then ONE continuous reverse crane around the car (no hood skim, no teleport).
   - Land a higher, more frontal wide with the canopy ≥ 40 % W and readable ghost columns. Hold it ≥ 1.3-1.5 s.
   - Push to the driver, arriving ≥ 0.4 s before the drop lets go, so its fall is seen and the loop mirrors L1.
   - About 100 frames, roughly 20 cr.
3. **Fix the two hand-offs and the hurricane act.** Estimated **+0.4 overall** (camera +0.5, hero +0.5, cadence +0.5).
   - Replace the 15.9-16.3 fascia wipe with the camera following the water down the outside of C2.
   - Replace the 21.0-22.4 hood dolly and half of the 2.6 s flat hold with a slow push to the C2 corner from outside and below. Put a visible wind event on the structure (fascia shudder or sway) before the kink. Frame the column at ≥ 20-25 % W with the deck corner dropping.
   - Smooth the 4.0-4.5 crane so it does not pass through a column.

VERDICT: REWORK (motion lens 6/10: camera 6, hero/readability 6, cadence 6, sync 6.5, devices 6.5, payoff 6; every criterion is below 8)
