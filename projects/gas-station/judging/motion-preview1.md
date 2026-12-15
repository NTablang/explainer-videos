# MOTION, CAMERA & CADENCE: judge report, preview1 (gas-v1-preview.mp4, 31.1 s)

Judge: independent, motion lens. Previous rounds: none (first round), so there are no earlier defects to mark FIXED/NOT FIXED.
Per the coordinator note, I did NOT grade resolution, noise, missing shadows, motion blur or the look numbers.

## Evidence (all in `judging/motion_work/`)
- `cand_2fps_a.jpg`, `cand_2fps_b.jpg`: ours at 2 fps. `disney_2fps.jpg`: the primary reference at 2 fps. `pairs_board.jpg`: reference | ours matched by story beat (hook, whole hero, what-if, turn, mechanism, device, consequence, payoff).
- 10 fps strips: `s_drop.jpg` (1.4-3.5 s), `s_crane.jpg` (3.5-7.8), `s_dive.jpg` (10.0-13.2), `s_whip.jpg` (13.9-17.2), `s_rust.jpg` (19.3-23.2), `s_bend.jpg` (24.4-28.2), `s_end.jpg` (28.0-31.0).
- Every-frame strips: `s30_crane.jpg` (3.70-4.57 s), `s30_rewind.jpg` (28.00-28.67). Larger stills: `hr_board.jpg`.
- `cand_motion.csv` and `disney_motion.csv` come from `gates/motion.py`. `tools/stats.py` turns them into per-second numbers, and `tools/novelty.py` measures picture change per 0.5 s with the caption band masked.
- Word onsets come from `audio/vo/vo.words.json`. Event frames come from `director/events.json`.

## Measurements
| measure | ours | Disney (P) | note |
|---|---|---|---|
| scene cuts > 0.3 (ffmpeg, 270x480) | **9**: 11.83, 11.87, 12.13, 12.43, 12.47, 12.60, 14.33, 14.47, 28.23 | 2 (7.94, 11.14) | 6 of ours fall in 0.8 s (grate dive to outfall) |
| scene changes > 0.2 | 18, all in 10.1-12.6, 14.3-14.5 and 28.2 | — | 10.0-12.8 s holds about 13 distinct pictures in 2.8 s |
| still frames (motion.py, same thresholds) | 1.2 % | 4.5 % | we never rest, but see the "dead" windows below |
| pan per frame, median / p90 / max (% of W) | 0.49 / 5.2 / 79.8 | 0.40 / 4.3 / 53.4 | the p90 and max are driven by 10-12.6 s and 14.4 s |
| zoom per frame, peak second | 21.6 % (12 s) | 10.0 % (7 s) | the pipe flight is twice Disney's fastest second |
| picture change per 0.5 s (median) | 28.2 | 27.3 | overall cadence matches; the *distribution* does not |
| low-change windows (diff < 12 per 0.5 s) | 8.5-10.0 s; 19.0-22.0 s | 18 s, 22 s, single steps | ours are 1.5 s and 3 s dead stretches |
| voice end → file end | 0.165 s (last word ends 30.935) | 0.37 s | refs 0.35-0.49 s (cadence of the loop) |

Word → action sync (rendered events vs word onsets; this is the cut's strongest point):
- drop splash 2.83 on "hit" 2.80
- ghost 10.13 on "Rain" 10.08; rain hit 10.60 on "wash" 10.64
- grate dive 11.83 on "drain" 11.92; river 12.80 on "river" 12.88
- whip 14.47 on "own" 14.40
- x-ray 16.1 on "pipe" 16.16
- rust 19.80 on "rust" 19.84
- bend 25.40 on "collapsed" 25.52
- x-ray 26.87 on "pipes" 26.80
- rewind 28.27 on "All" 28.24
- splash2 29.77 on "drops" 29.76

Only the storm gust (22.9) comes late, 0.8 s after "After" (22.08). It lands on "Katrina", which is acceptable.

## Scores (1-10 vs the references; 10 = indistinguishable from Disney)
| sub-criterion | score | one-line reason |
|---|---|---|
| Camera continuity and grammar (one world, transitions disguised) | 5 | One world and mostly continuous, but there are 9 cut-grade jumps (Disney has 2), an unmotivated 180° whip at 3.9 s and a rewind that reads as a cut |
| Hero framing and readability of each action | 4 | The canopy is never seen whole. The drop is about 3 px. Both splashes land under the caption. The grate is in the caption band. The roof-to-column water is never visible |
| Cadence (new info every few s, holds ≥ 1.5 s, no strobe, no dead air) | 5 | 10-12.8 s is a strobe, while 8.5-10 s and 17.5-22 s are near-static with nothing new |
| Word-to-action sync | 8 | Almost every event lands within 0.1 s of its word (table above) |
| Explanatory devices in motion (what-if, x-ray, bend, rewind) | 4 | The deck dissolves instead of lifting away, the bend leaves the canopy untouched, the x-ray never follows the water, and the rewind has no "rewind" language |
| Payoff / loop staging | 4 | It ends on a car door with an invisible drop. Disney ends on the whole hero with the number. The loop echo itself works |
| **Overall motion lens** | **5** | |

## Director's known weaknesses: confirm / reject
1. Look numbers are off target. **Not graded in this lens.** Per the coordinator note, the director's shadowed-still measurements stand. The visual judge owns this.
2. The L8 splash is small and low near the caption band. **CONFIRMED and worse.** At 29.8 s the splash sits directly under the text "a few drops" (`hr_board.jpg`). The director **missed the same defect in L1**: at 2.9-3.1 s the splash lands inside "often hit". "L1 nozzle leaves top of frame 70-86" is **CONFIRMED**: the nozzle exits at 2.3-2.7 s, and the falling drop is a ~3 px dot (2.5 s), invisible on a phone.
3. Grate in the caption band, inlet-fall tube, pastel pipe mound. **CONFIRMED.** The grate sits at the bottom edge and under the caption at 11.5 s. The pastel tube fills the frame at 11.8 s. The cream mound fills the lower half at 11.9-12.5 s and reads as a blob, not as running water.
4. Dark outfall exit, headwall fills the frame. **CONFIRMED.** At 12.5 s there is a black disc, and at 12.7 s the headwall wall fills the frame. Both are counted among the 6 cut-grade jumps.
5. Roof gutter water is hidden. **CONFIRMED, and it is a story hole**, not polish. From 14.5 to 15.5 s the roof top is white noise plus rain, with no visible water moving to a gutter or into a column. The camera then drops over the fascia (15.6-16.0 s) past the place where the hand-off should be. "Sneaks down a pipe" has no physical picture of the sneaking.
6. The L7 fascia peel is small at the top left; the bend reads well side-on. **Peel: CONFIRMED.** The green strip at 22.9-24.4 s is not readable as panels peeling. **Bend: REJECTED.** From 25.4 to 26.4 s the column tilts like a rigid stick, but the ceiling and the canopy corner do not move at all (`s_bend.jpg`). The script's "that corner of the canopy tips" is absent. A first-time viewer sees a pole lean under an unmoved roof, which is physically impossible and not a "collapse".
7. Rain streaks render as thick sticks without motion blur. **PARTLY CONFIRMED, and the root cause is wrong.** Motion blur will soften them, but at 23-28 s the slanted streaks are foreground sticks spanning 30-60 % of the frame and crossing the hero column (25.0, 26.6, 27.8 s). The emitter volume reaches right up to the lens, so this is staging, not blur.

## Defects (timestamp, what is wrong, why it matters, root cause)
1. **Whole run: the hero is never seen. No establishing shot and no payoff pull-back to the whole canopy or station.** The only partial look is the fascia at 15.6-16.0 s. The title promises "why the gas station *looks like that*", but the viewer never sees "that". Disney shows the whole castle at 1.0 s, again at 24-26 s, and at the end (`pairs_board.jpg`). REFS.md recommends a wide pull-back for the payoff. → **camera** (plan) / **staging**
2. **10.0-12.8 s: the what-if is a strobe.** It holds about 13 pictures in 2.8 s: ceiling, wireframe, blob dissolve, rain-on-sheen (0.3 s), black frame (10.9), slab, wide car, streak (0.4 s), grate, pastel tube, pipe mound, black disc, headwall, then the river. There are 6 cut-grade jumps in 0.8 s, and zoom peaks at 21.6 %/frame (Disney 10 %). The beat carries the main causal chain (drops → drain → river), and a first-time viewer cannot read it: they hear it but cannot see it. → **camera** / **timing**
3. **10.2-10.5 s: the deck "lifts away" as a wireframe dissolving into blotchy noise.** Nothing physically lifts. It reads as a render glitch, not as "imagine there were no roof". → **mechanics**
4. **1.4-3.1 s and 28.5-29.8 s: the drop is about 3 px (~1 % W), and both splashes land under the caption.** Frame 0's story object, "a few drops of gas", is never visible falling. The payoff line plays over about 1.2 s of a static car door with nothing visible happening. → **staging** (scale and framing) / **captions** (band)
5. **3.87-4.20 s, "You'd think": an unmotivated 180° whip around the car's rear quarter.** It lands on a wall of rain, with the underside a thin strip at the top for about 0.4 s. There is no turn word, so it feels like a mistake, and it hides the "crane past the pump to the giant roof" that should sell scale. → **camera**
6. **8.3-10.0 s, "keep rain off those drops": the camera is dead still** (pan 0.04-0.11 %/frame; 0.5 s change 6-11). The wet/dry line is not near the sheen in frame: the rain is a far backdrop behind the car. The contrast this line needs (dry drop vs rain a few metres away) is not composed. → **staging** / **camera**
7. **14.5-17.1 s: the water path roof → gutter → column top → pipe is never followed in one move.** The roof shows rain on a slab. The x-ray at 16.1 s reveals a thin white line, and water in the pipe is speckle. Nothing travels down to the slab ("away under the slab" is absent). This is the second answer of the video, and it is told, not shown. → **mechanics** / **camera**
8. **17.5-22.0 s: about 4.5 s locked on the frame-filling translucent column** (0.5 s change 6-19). The rust bloom at 19.7-20.3 s is the only event. A consequence needs a ≥ 1.5 s hold, but not 4.5 s of the same framing with nothing new, and the "from inside" (rust inside the steel around the pipe) never gets a framing that shows inside vs outside. → **timing** / **camera**
9. **25.4-26.4 s: the bend is rigid-body and the canopy doesn't respond** (see director item 6). → **mechanics**
10. **28.23-28.47 s: the rewind reads as a hard cut with a garbled middle frame.** At 28.30-28.37 the nozzle hangs in mid-air away from the car, and the storm and the bent column vanish instantly. There is no rewind language (reverse motion, speed ramp), so the viewer is unsure whether this is the same station after the collapse. → **camera** / **timing**
11. **14.40 s: a near-black whip frame.** It is minor, since the whip itself lands on "own" correctly. → **camera**
12. **7.4-7.8 s and 10.6-10.9 s: the camera grazes the car flank, then passes through rain streaks inches from the lens.** These read as near-collisions with blurred frame-filling surfaces. → **camera**
13. **23-28 s: foreground rain sticks cross the hero** (director item 7). → **staging**
14. **30.94-31.10 s: 0.165 s tail after the last word** (refs 0.35-0.49 s). The loop restart feels clipped. → **timing**

## Strengths to keep
- Word-to-action sync is excellent. Re-sync it after the fixes, but keep the method.
- One continuous world, and the loop echo (the nozzle back in the filler at 30.6-31.0, matching frame 0) works.
- Real, readable props: the car, pumps, columns and underside lights.
- The river hold is 12.8-14.3 s (1.5 s) as briefed. The rust bloom and the "pipes inside" x-ray land on their words.

## The 3 changes that would raise the score most
1. **Re-plan the camera around the canopy as the hero.**
   - On "this giant roof" (4.4-6.0 s), crane up and OUT past the fascia so the whole canopy over the pumps in the rain is in frame. This replaces the 3.9 s whip.
   - For the payoff line (28.2-30.9 s), start wide on the whole station in calm rain and push down to the nozzle and the drop. That keeps the loop echo and gives the Disney-style whole-hero payoff.
   - Show the bend wide enough that the canopy corner visibly drops with the column.
2. **Rebuild 10.0-13.0 s as 4 readable holds of ≥ 0.6-0.8 s on one smooth path**, with no black or wall frames:
   - the deck physically lifts away
   - rain hits the sheen
   - one dolly follows the streak across the slab to a grate that sits above the caption band
   - one clean dive and pipe flight that exits straight at the river
   Budget the zoom to ≤ 10 %/frame, as Disney does. Do the same for the roof-to-column-to-slab water path (14.5-18 s): one move that follows the water down the x-rayed column to the slab. Use it to cut the dead 4.5 s column hold.
3. **Make the drop a hero and clear the caption band.**
   - Scale and light the amber drop to ≥ 2-3 % of W with a specular highlight. Keep the nozzle tip, the fall path and the landing spot in frame above 0.65 H, and use a short slow-mo on the fall.
   - Land both splashes (2.83 s and 29.77 s) clear of the caption band, which spans about 0.72-0.82 H.
   - Give "keep rain off those drops" (8.4 s) a composed contrast: the drop in the foreground, the rain line visibly a few metres away in the same frame, and a slow move rather than a dead hold.

VERDICT: REWORK (motion lens 5/10; criteria below 8: camera 5, hero/readability 4, cadence 5, devices 4, payoff 4; sync 8)
