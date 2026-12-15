# Judge report: VISUAL FIDELITY & OBJECT TRUTH (round 2)
Candidate: renders/fakeparis-v2.mp4 (1139 f at 30 fps = 37.97 s, 1080x1920). Judged at 4:25am on 2026-12-10 by an independent judge. I did not see the build.
Primary bar: QlxA4p88dNc (Horse, night act). Night supplement: GEa29Di3dcE (Ninja). Plane bar: jJZuwels7U0 (Cones).

## Evidence (all in /tmp/fpjudge_v2vis)
- 2 fps contact boards with timestamps: `cb_00..04.jpg`.
- Half-res key frames `k/f_*.jpg` and pair boards `k/p0..p3.jpg`.
- Full-res crops:
  - `k/crop0_left.jpg`: frame 0, the tower and the Champ de Mars
  - `k/crop5_top.jpg`: the decoy on the horizon at 5.0 s
  - `k/crop98.jpg`: stray lights at 9.8 s
  - `k/crop138.jpg`: the engineer
  - `k/crop208.jpg`: the train
- 30 fps transition strip `st_trans.jpg`: 14.5-15.3 s, 18.67-19.3 s and 32.07-33.1 s.
- Per-frame luma and a flicker/jump scan at 30 fps: `luma30.npy`. The script is inline in this session, using a thresholded single-frame spike test.
- Beat-matched board, reference LEFT and v2 RIGHT: `sbs_board_v2.jpg`. It covers hook, night city, warm mechanism, night readability, plane hero and ending.
- Colour per line and per second, using the same method as r1 and refs/tools/extra.py (4 fps, 135x240): `colour_v2.json`, script `tools/colour2.py`.

## Measured night grade (v2 line windows; captions included, as in r1)
| line | mean luma | p5/p50/p95 | % < 0.1 | sat | highlight (top 3 %) | shadow (bottom 30 %) | warm / cool % | v1 warm |
|---|---|---|---|---|---|---|---|---|
| L1 bomber over lit Paris 0-6.47 | 0.331 | .08/.29/**.76** | 7.0 | 0.35 | #f6d7c3 warm | #232023 | **47.1** / 18.6 | 0.1 |
| L2 blackout 6.47-11.2 | 0.210 | .05/.14/**.65** | 26.6 | 0.42 | #ebc8b1 warm | #0d121c navy | **27.0** / 22.7 | 0.0 |
| L3 glide + engineer 11.2-14.8 | 0.242 | .05/.20/.54 | 16.3 | 0.34 | #ceb9a7 | #15161a | 24.6 / 23.6 | 1.3 |
| L4 roofs 14.8-19.43 | 0.267 | .04/.22/**.73** | 17.1 | 0.41 | #e5d3c4 | #131419 | **39.1** / 19.7 | 9.8 |
| **L5 train 19.43-23.93** | 0.199 | .06/.17/**.48** | 17.6 | **0.28** | #efddcf | #171619 | **8.7** / 21.5 | 1.3 |
| **L6 dim 23.93-27.03** | 0.199 | .08/.18/**.33** | 7.8 | **0.29** | #a68f7f | #1a1c22 | **3.4** / 27.5 | 0.9 |
| **L7 last raid 27.03-29.43** | 0.252 | .12/.24/**.42** | 0.9 | 0.32 | **#9094a0 (sky / plane)** | #23272c | **2.0** / 45.9 | 0.2 |
| **L8 lights out 29.43-31.13** | 0.189 | .07/.17/**.33** | 9.9 | 0.28 | **#6f7581 (sky)** | #171a20 | **1.0** / 24.7 | 0.1 |
| L9 Eiffel 31.13-37.97 | 0.324 | .07/.22/**.87** | 9.6 | 0.38 | #fdeee1 | #1b1c22 | **35.0** / 31.7 | 10.1 |
| **ALL** | 0.260 | .06/.20/.73 | 13.1 | 0.35 | #f3dccb | #17191f | **26.3 / 25.2** | 3.2 / 83.5 |
| Target (REFS.md) | 0.25-0.35 | p95 ≥ 0.6 | | 0.40-0.50 | warm ~#f0bf99 | navy/teal ~#142835 | ~22-30 % warm, cool:warm ~1.4:1 | |

**What this means.**
- The film as a whole now meets the two-colour rig. Warm pixels went from 3.2 % to 26.3 %, and the cool:warm ratio from 26:1 to 1:1.
- Lines L1, L2, L4 and L9 meet the target, and in all four the brightest region is a practical light.
- The decoy act still fails. That is L5-L8, 19.4-31.1 s, 11.7 s or **31 % of the runtime**:
  - Warm pixels are 1-9 % and p95 is 0.33-0.48.
  - Saturation is 0.28-0.32.
  - In L7 and L8 the highlight is the grey sky.
- The darker L6 and L8 are an accepted constraint, but **L5 (the train) is not a dim beat** and still fails: p95 is 0.36 at 22-24 s.
- Shadows are neutral grey-black (#17191f), not navy or teal. The exception is L2 (#0d121c), which is the best night picture in the film.
- Per second:
  - s15 (15.0-16.0 s) has luma 0.12, 46 % of pixels under 0.1 and **0 % warm**. This is the unlit truss shot.
  - s02 and s37 have p95 of 0.83 and 0.91, with caption-band luma of 0.51 and 0.57. The lit city blooms toward beige.

## Scores (1-10 vs the references; 10 = indistinguishable from the best reference)
| sub-criterion | v1 | v2 | one-line reason |
|---|---|---|---|
| Asset fidelity & still-frame recognisability | 5 | **6.5** | The Gotha, the engineer (moustache, bowler, blueprint), the workers with bulbs, the canvas truss roofs and the bulb-covered Eiffel Tower all read instantly. Paris is a field of identical glowing cubes. The decoy houses are untextured black gable boxes. The tower base stands on a featureless grey slab. |
| Object truth (each mechanism SHOWN) | 4 | **7** | Shown: blackout wave, workers with lamps, glow from under the canvas, a light-patch train on twin rails, lit roofs dimming, row switch-off and the tower bulb cascade. Weak: "a second Paris" is a faint smudge on the horizon, "lights left on" is hundreds of evenly spread windows with no hunter, and "the same man" is seen from behind. |
| Night grade & readability (REFS recipe) | 4 | **5.5** | Excellent in L1, L2, L4 and L9. The decoy act (31 % of runtime) is still a grey-blue wash with the sky as the brightest region. Shadows are neutral, and saturation is 0.35 against 0.40-0.50. |
| Hero scale & framing | 4 | **6.5** | The bomber fills 50-65 % of the width at 3.5-6 s and 27.3-28.7 s. The engineer is medium at 13-14.5 s. The tower is full frame. But 22-27 s and 29.5-32 s are extreme wides with 10-px houses. |
| World/set quality & continuity | 4 | **6.5** | There is real patchwork farmland with roads, poplar rows, suburbs and a decoy town, all in one continuous world. Against that: the fields are flat colour tiles at 27-32 s, the horizon is a hard, featureless dark band, the ground around the engineer is bare beige, and the tower base is a floating stage slab. |
| Render cleanliness | 5 | **7** | The teal flicker is gone (no single-frame spikes 27-32 s), and so is the building clip (luma smooth 34.0-34.8 s). Remaining: a grey quad at 15.1-15.3 s, a lamp-streak hard jump at 14.83-14.87 s, and a dark slab foreground at 32.8-33.1 s. |
| Characters / human presence | 3 | **7** | The engineer gestures among workers carrying glowing bulbs, and there are onlookers at the tower. But the engineer is blocked by a worker's back at 14.3-14.8 s, and he is never seen face-on in L9. |

**Overall visual: 6.5/10** (v1 was 4). This is a large, real improvement. It is not ship quality: the decoy act, which is the story's subject, is still the weakest-looking third of the film.

## Round-1 defects: status
1. **Hook doesn't picture "a second Paris… the wrong one" (0-5.5 s): PARTLY.**
   - Frame 0 is now a lit Paris with the bomber (story-correct, strong).
   - At 4.5-6.0 s a dim lit patch sits on the horizon (`k/crop5_top.jpg`: about 380x40 px of 1080 wide, low contrast). It reads as a distant village, not "a second Paris", and it is not in frame during "a second Paris" (2.3-3.7 s).
2. **Black specks and cropped moon at 0 s: FIXED.**
3. **Parquet placeholder ground: FIXED.**
   - There are fields, roads, poplars and villages (`k/crop5_top.jpg`).
   - Residue: flat-colour tiles at 27-32 s, and a uniform dark horizon band in every aerial.
4. **Blackout as a hue shift: FIXED.** A dark wave crosses the city at 7.5-8.5 s. Warm falls from 59.6 % (s07) to 5.5 % (s09), and luma from 0.30 to 0.13.
5. **"Lights left on" was a moon glint: PARTLY.**
   - The moon glint is gone, and the lights are now real warm windows and lamps (`k/crop98.jpg`).
   - But they are spread evenly at about 10 % density over the whole city, so the city reads "dimmed", not "dark with a few lights left on".
   - The bomber (the hunter) is out of frame from 9.4 to 11 s.
   - p95 is 0.26 at 9-11 s.
6. **Glide over a void: FIXED.** Fields lead to the decoy (11.5-12.5 s).
7. **Engineer alone and pointing at nothing: FIXED.** At 13.0-14.5 s he is medium in frame, pointing, with a blueprint, and two workers hold glowing bulbs, with a crate of bulbs beside them (`k/crop138.jpg`).
8. **Roofs read as solar panels: FIXED.** The roofs are timber sawtooth trusses.
9. **Glow not shown from underneath: FIXED.** This is the best beat in the film:
   - Under the canvas at 16.0-16.5 s: warm 88 %, sat 0.52.
   - Rising above at 17-18.5 s: p95 0.79.
   - Bulbs are visible beneath the canvas.
10. **"A train" was a smear at 18.9 s: FIXED.** The whip at 18.7-19.3 s carries thin white, red and green streaks (minor, see N9).
11. **Train read as runway lights: FIXED.** It is now a row of light patches lying on twin rails among sheds (`k/crop208.jpg`), and it reads as "a patch of light on a track".
12. **No rails, and the train glides: rails FIXED** (stepping belongs to the motion lens). The train shrinks to under 20 % of the width by 23 s.
13. **Decoy never looks like a city: PARTLY.**
    - At 24-26.5 s it reads as a small town, with street lights and big lit factory roofs.
    - It is an extreme wide with houses about 10 px across.
    - "Dimmed" reads as the roofs turning from cream to orange and the street lights thinning (warm 5.5 % at s24, 2.0 % at s26). That is subtle, but legible.
14. **Last bomber a speck: FIXED for the key moment.** At 27.3-28.7 s the bomber is head-on at about 65 % of the width, with prop discs. It recedes into cloud at 29.0 s, which is intended.
15. **Switched-off roofs turn light blue: FIXED.** At 29.5-30.5 s the roofs go dark and the town goes black-grey.
16. **Paris a pancake disc: FIXED.** Suburbs feather the edge. The flat horizon band remains (N7).
17. **Engineer small at the tower, with a floating orb: PARTLY.**
    - The orb is gone.
    - The man is 30-35 % of the frame height at 33.4-34.4 s.
    - But he stands **with his back to camera**: we see the bowler and coat, never the moustache or face that sold him at 13.6 s. "The same man" depends on recognising him.
18. **Camera passes through a building at 34.33 s: FIXED.** Luma rises smoothly from 83 to 110 over 34.0-34.8 s, with no dip.
19. **Ending toy-like and not echoing frame 0: FIXED.**
    - The film ends on the lit Paris aerial with the tower, which echoes frame 0.
    - The last/median diff is 1.22, inside the refs' 0.81-1.87 and not a loop, which is fine.
    - The Champ de Mars is still a black slab at phone size, at 0-2 s and 37-38 s (N6).

## NEW or remaining defects (timestamp · what's wrong · why it matters · root cause)
- **N1. 19.4-31.1 s · decoy act ungraded.**
  - **What's wrong:** warm 1-9 %, p95 0.33-0.48, sat 0.28; in L7 and L8 the brightest region is the sky (#9094a0, #6f7581); shadows are neutral.
  - **Why it matters:**
    - Side by side with the Ninja and Horse night frames (`sbs_board_v2.jpg`, panel 4), ours is a murky blue-grey diorama.
    - The decoy, which is the subject of the story, looks worse than Paris in every shot.
    - L5 (the train) is a lit beat and has no excuse.
  - **Root cause:** grade / light rig. The decoy aerial is ungraded, which is the same root cause the preview judge found as N2.
- **N2. 14.3-14.87 s · engineer hidden, then a hard jump.**
  - **What's wrong:** a worker's back covers the engineer from 14.3 s, during "faking them". Then there is a hard jump with a white lamp streak at 14.83-14.87 s (frame diff 26 and 30 against a median of 4.8).
  - **Why it matters:** the last image of the hero is a stranger's back, and the cut looks like an error.
  - **Root cause:** staging / camera.
- **N3. 15.0-15.9 s · unlit truss shot with a stray quad.**
  - **What's wrong:** the trusses are near-black (luma 0.12, 46 % of pixels under 0.1, 0 % warm), and a grey quad sits at the lower left at 15.1-15.3 s (`st_trans.jpg` row 2).
  - **Why it matters:** this is 0.9 s of almost nothing, on the noun "Fake factory roofs", and the stray quad looks like a render bug.
  - **Root cause:** grade / asset (stray geometry). Preview N5 is **NOT FIXED**.
- **N4. 32.8-34.4 s · Eiffel Tower base on a floating stage.**
  - **What's wrong:** the man and the onlookers stand on an untextured grey slab with a hard front edge and a black void or block below it. At 32.8-33.0 s it appears as a small tile floating in darkness (`st_trans.jpg` last row). At 33-34.4 s the slab fills the lower 35 % of the frame (`k/p3.jpg`).
  - **Why it matters:** the payoff set looks like a tabletop model. The references' ending (Troy) has a fully dressed set.
  - **Root cause:** asset / set dressing: the tower platform has no ground, lawn or paving.
- **N5. 1.8-3.2 s and 36.5-37.97 s · lit Paris over-bright.**
  - **What's wrong:**
    - Every building is a uniformly glowing cube.
    - At s02 and s37, p95 is 0.83 and 0.91 and warm is 54-59 %. The bloom turns the blocks into a beige sheet at 2.5-3.0 s.
    - The caption band reaches luma 0.51-0.62 at 2 s, 35 s and 37 s, so white captions lose contrast, for example "with a quarter" over the bulbs at 35.0 s.
  - **Why it matters:**
    - It reads as a "lego field of lamps" rather than a 1918 city at night.
    - The real city out-glows the tower payoff, so the "lit the real Paris" moment has nothing darker to rise from.
  - **Root cause:** grade / asset (facade emission too uniform and too strong).
- **N6. 0-2.3 s and 37-38 s · Champ de Mars is a black slab.**
  - **What's wrong:** at phone size the lawn is a pure dark rectangle, and the unlit tower is a thin silhouette at the left edge (visible at full resolution, `k/crop0_left.jpg`).
  - **Why it matters:** a black "hole" sits next to the hero landmark in the first and last frames.
  - **Root cause:** grade / asset. Preview N6 is **NOT FIXED**.
- **N7. All aerials · flat, featureless horizon band.**
  - **What's wrong:** the horizon is a uniform dark strip between the fields and the sky, with no tree or skyline silhouette.
  - **Why it matters:** it reads as the edge of the world.
  - **Root cause:** asset (world edge).
- **N8. 19.5-23.9 s and 24-31 s · placeholder-looking decoy houses.**
  - **What's wrong:** the decoy houses are identical untextured black gable boxes with 2-3 lit windows.
  - **Why it matters:** they read as placeholders at medium distance (20-21 s), even though the town reads fine in the wide.
  - **Root cause:** asset / material.
- **N9. 18.6-19.3 s · whip streaks look like falling sparks.**
  - **What's wrong:** the whip from the roofs to the train paints thin white, red and green streaks falling across the frame.
  - **Why it matters:** minor; they read as sparks or glitches.
  - **Root cause:** camera (motion blur on point lamps).
- **N10. 9.4-11.0 s · no hunter in frame.**
  - **What's wrong:** no bomber is on screen during "pilots still hunted for lights left on".
  - **Why it matters:** "hunted" has no subject on screen.
  - **Root cause:** staging.

## What works (keep)
- Frame 0: Gotha over lit Paris.
- The blackout wave and the navy-river L2 grade, the best night frame.
- The engineer with workers and bulbs.
- **Under the canvas, then rising over the glowing sawtooth roofs** (the film's signature shot).
- The light-patch train on twin rails.
- The head-on bomber at 27.3-28.7 s.
- The dark switch-off.
- The bulb cascade up the tower with the engineer in the foreground.
- One continuous world.

## The 3 changes that would raise the score most
1. **Grade and rig the decoy act (19.4-31.1 s) to the REFS recipe.**
   - Lamp, train and roof emission up 2-3x; sky and world ambient down about 40 % in this range only.
   - Lift saturation toward 0.4, with navy shadows.
   - Gate L5 at warm ≥ 15 % and p95 ≥ 0.6.
   - In L6 and L7 the dimmed practicals must still be the brightest region, not the sky.
   - For the L8 dark hold, the sky must be darker than the ground.
2. **Dress the payoff and the roof-intro sets.**
   - Give the tower base real ground (lawn, paths, lamps, ground continuing to the horizon) and delete the floating slab edge.
   - Turn the engineer 3/4-front for ≥ 1 s on "the same man", so we see his face and moustache.
   - Delete the grey quad at 15.1 s and give the unlit trusses a few warm work lamps.
   - Stop the worker blocking the engineer, and replace the 14.83 s lamp-streak jump.
3. **Make the hook picture two Parises, and tame the lit city.**
   - At 2.3-6.4 s, put the decoy on the horizon larger (≥ 40 % of the width) and as warm as Paris, with the bomber banking toward it.
   - Cut the facade emission about 30-40 % and randomise window occupancy, so Paris reads as windows and streets, not glowing cubes, and the tower payoff out-shines the city.
   - Give the Champ de Mars lawn bounce light and lamps.

VERDICT: REWORK
