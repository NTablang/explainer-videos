# VISUAL FIDELITY & OBJECT TRUTH: gas-v2-animatic (preview2)

Judge: independent, lens = visual fidelity and object truth. Round 2. Round 1 was `judging/visual-preview1.md` on v1.
Candidate: `renders/gas-v2-animatic.mp4` (31.1 s, 933 f, 360x640 animatic upscaled, 8 spp, light shadows OFF, no motion blur).
Reference: `refs/videos/disneycastle_UgP7_6_i1J4.mp4`. Side-by-side `renders/side-by-side-v2-animatic.mp4` (1080x960, ref | ours) checked.

Per the COORDINATOR NOTE I did NOT grade resolution, noise, missing shadows or motion blur. Look numbers are the shadowed stills in
`director/gates_v2/look_measure.txt` (the file is in `gates_v2/`, not in `gates_v2/look/`) and the 14 stills in `director/gates_v2/look_board.jpg`.
The key-beat times in the brief are v1 times; I used the v2 frames from V2_PLAN.md and events.json.

## Evidence (all in `judging/visual_p2_work/`)
- `c1..c4.jpg`: every frame at 4 fps, 0-31 s, with timestamps.
- `z1..z6.jpg`: full-res crops at 36 key frames (hand/nozzle, drop, sheen, wide, L3, lift, streak, grate, river, roof, x-ray, rust, bend, rewind, L8).
- 10 fps strips:
  - `lift.jpg` (9.6-12.0 s)
  - `rust.jpg` (18.4-20.8 s)
  - `bend.jpg` (24.6-28.2 s)
  - `l1drop.jpg` (2.2-3.4 s)
  - `l8drop.jpg` (29.3-30.5 s)
- `pbA/pbB/pbC.jpg`: beat-matched reference | ours boards (hook wide, night hero, mechanism/x-ray, reveal, payoff, river vs brain cutaway). `sbs5.png`: side-by-side frame.
- `events_sync.json`: sfx_sync.py on the candidate vs `director/events.json`, using a snapshot of `sound/sfx_bed.wav` from 2:20a. That bed is newer than the render (2:16a).
- I watched it as a first-time viewer, sound off, at phone size. At each beat I asked three things: what am I looking at, what changed, and why?

## Scores (1-10 vs the Disney reference; 10 = indistinguishable)
| sub-criterion | v1 | v2 | one-line reason |
|---|---|---|---|
| Hero readability (still test, sound off) | 4 | 5 | The wide, drop-at-spout, grate, concrete pipe and x-ray pipe now read. The sheen, the lift, the roof, the river and the bend still do not. |
| Object truth / asset fidelity | 4 | 5 | Car, pumps, driver body, grate and canopy are real. The hand never grips the nozzle, the nozzle is a flat cardboard-like paddle, the rocks look like paper, the headwall has a camo texture, and the pipe dead-ends in a cap. |
| Mechanism shown physically | 3 | 5 | The pipe inside the column now reads. Roof water entering the column, rust caused by the pipe, and the deck tipping with the bend are not shown. |
| Story clarity for a first-time viewer | 3 | 5 | "That" is now shown (night wide). The L3 "keep rain off those drops" and the L7 "collapsed" pictures do not say their line. |
| Staging and composition (incl. caption band) | 5 | 6 | No hero is in the caption band. The roof beat has no context, the streak jumps from the concrete pad to a street, and the payoff wide is a repeat of the L2 wide. |
| Look / grade (director's shadowed numbers) | 4 | 5 | The canopy glows against a navy sky in the wides. 1-2 of 14 stills are inside the target band. Mechanism beats are under-saturated (0.22-0.32) and over-warm (49-72%). The river and grate are dark. |
| **Overall (visual lens)** | **4** | **5** | |

## Preview1 defects: status
### Director's v1 weaknesses (confirmed in round 1)
| # | v1 defect | status | evidence |
|---|---|---|---|
| D1 | Look off-target; nothing glows; grey office ceiling | **PARTLY** | **Better:** at 4.5-6.75 s and 28.5-29 s the underside and green fascia band glow against navy rain (L2: p95 .874, warm 39.7 / cool 38.4). That is the right image and is close to Disney's night hero.<br>**Still off:** the under-deck shots (22-28 s) are still a flat cream ceiling. Only L4a, and almost L8a, are in band. Mechanism targets (sat .40-.49, warm 25-35) are missed in every case: L5a sat .220 / warm 62.8, L5 .303 / 49.3, L6 .322 / 72.4. L4c/L4d means are .21 and p95 is .42/.59. L7 p95 is 1.0 (fascia LED clips). |
| D2 | L8 splash small/low; L1 nozzle leaves frame | **PARTLY** | **L1 fixed:** the drop hangs at the spout 0.75-1.4 s, framed, about 3.5% W, amber with a specular. It lands at ~0.63 H at 2.6 s.<br>**L8 not fixed:** the drop lands at ~0.70 H at 29.8 s and is about 1.5% W. It is visible about 0.3 s, then the camera tilts up and the sheen exits the bottom of frame (0.93-0.97 H at 30.1 s) behind "of gas". |
| D3 | Grate in caption band; pastel inlet tube; pipe water mound | **FIXED** | Grate at 0.33-0.62 H (11.5 s). No tube. The pipe is round concrete with receding joints (11.75 s).<br>Residue: at 11.8-11.9 s the pipe water reads as a bundle of black and white cables converging to the vanishing point. |
| D4 | Outfall dark; towel-ring outfall | **FIXED** | 12.0-13.1 s: a concrete pipe end with visible wall thickness, water pouring out. No black frames. (The river itself is a new defect, N5.) |
| D5 | Roof gutter water hidden | **PARTLY** | 13.7-15.1 s: a channel with blue water flowing to a dark outlet is visible. But nothing says "canopy roof" (N6). Water entering the column top is never shown: the move cuts via the fascia (15.25 s) to mid-column (15.75 s). |
| D6 | Fascia peel invisible | **FIXED** | Removed. The storm reads through slanted rain. |
| D7 | Rain curtain = TV-noise card | **PARTLY** | Foreground streaks in the wides now have depth (5.0 s). The far curtain behind the car and store is unchanged: a flat speckle "Matrix" wall at 3.75, 7.25-9.75, 15.75 and 22-28 s. Motion blur will not change a static-looking card. **asset** |

### My v1 defects
| # | v1 defect | status | evidence |
|---|---|---|---|
| 1 | Bend impossible; pipe outside column | **PARTLY** | The column top now stays at the ceiling, and the x-ray (26.3-28 s) shows the pipe following the column with a kink at the joint.<br>But the deck and ceiling stay perfectly flat. The corner that should sag is never in frame: the camera is under the deck middle (25.0-26.0 s). The column top slides sideways along a rigid ceiling. The lean is about 10°. A viewer reads "a pole tilted", not "collapsed". **mechanics + camera** |
| 2 | The "that" never shown | **MOSTLY FIXED** | Exterior night wide on "this giant roof" (4.5-6.75 s) and again at 28.5-29.0 s. FOOD MART, pumps, car, glowing underside and green fascia vs navy sky.<br>Remaining: the canopy is never seen whole as an object (flat slab on thin columns, both ends). The payoff wide is a near-identical repeat of 5.0 s, so it adds no new information (see N9). |
| 3 | No "you"; nozzle floats | **PARTLY** | There is now a driver. But **the hand never grips the nozzle** in any frame:<br>• 0.0 s: palm flat on top of the nozzle head.<br>• 0.5-1.4 s and 3.7 s: the open hand sits beside a nozzle that moves on its own.<br>• 30.7-31.1 s: two open hands, fingers spread through the nozzle body.<br>Details in N1. |
| 4 | Drop invisible; sheen = soap bubble | **PARTLY** | The drop is FIXED (hang, amber, specular, framed). The sheen is NOT readable:<br>• L1 (3.0-3.5 s): a faint grey ring/outline beside the shoe. It reads as chalk or a damp ring, with no iridescence and about 5% W.<br>• L8 (30.0-30.2 s): an **orange donut ring**, like a cereal hoop.<br>• The splash crown is a few orange specks.<br>**asset (fx) + camera (size)** |
| 5 | What-if device = blotchy dissolve | **PARTLY** | The dissolve is gone. The slab rises out of the top-left in about 0.3 s (9.9-10.2 s), then 0.8 s of open sky and rain. The viewer sees "camera tilts up at a ceiling edge, then the sky", not "the roof over this pump was removed". There is never a frame with the station and a hole in its roof. **staging/camera** |
| 6 | Wet/dry line absent | **NOT FIXED** | 7.25-9.75 s ("it must keep rain off those drops"): the driver beside the car on a dry pad. The sheen is invisible, or a faint smudge at 0.67 H by the shoe. Rain appears only as the speckle wall above the car roof. There is no lit rain line on the ground near the drop, so the core contrast is still heard, not seen. **camera/staging** |
| 7 | Hidden pipe doesn't "sneak" | **MOSTLY FIXED** | 15.75-18.25 s: a painted column with a clean vertical x-ray window, a white PVC pipe, and blue water falling inside. It reads.<br>Remaining:<br>• Entry at the top is not shown.<br>• The water is a flat blue gradient stripe.<br>• At 17.5-18.25 s the pipe **ends in a sealed rounded cap floating above the column base**, so the water goes nowhere. "Away under the slab" is not shown (N3). |
| 8 | Rust is a decal | **PARTLY** | It now animates: the back wall goes wet grey (18.9-19.3 s), then orange (19.75-20.3 s). But:<br>• It spreads from the left edge and covers the whole wall in about 1 s.<br>• The pipe joint shows no leak or drip; the white crust sits above it.<br>• The wavy "hammered" texture reads as shower glass or copper, not corroded steel.<br>Cause → effect is still not shown (N4). |
| 9 | River = canal/pool | **PARTLY** | The handrail and concrete channel are gone. But the hold (12.0-13.1 s) shows the river as a **flat black void**:<br>• two blown lamp reflections like flashlights<br>• rocks that look like crumpled paper with lettuce-green moss<br>• a headwall with a camouflage/leopard blotch texture<br>• no bank, grass or current visible in the hold (trees only flash by at 11.97 s)<br>• **no fuel plume on the river**, so the stakes are not visible (N5) |
| 10 | "Giant roof" has no giant | **FIXED** | 4.5-6.75 s: a low exterior view along the glowing fascia. |
| 11 | Car outside fascia from roof | **FIXED** | The car is no longer in the roof shot. |
| 12 | Unreadable 11.0 / 11.25 s frames | **PARTLY** | Rain hitting the sheen by the shoe reads (11.0-11.1 s). Problems:<br>• 11.1-11.2 s: tight car wheel/hood frames.<br>• 11.1-11.3 s: the streak starts as a dark grey stripe from the shoe that reads as the shoe's shadow or a skid mark, then becomes a pale lilac worm on black asphalt.<br>• It only reads as iridescent fuel at the grate (11.5 s). |

## Director's V2 open risks: confirm or reject
1. Sheen small: **CONFIRMED, and worse than stated.** Size is not the only problem: it does not read as fuel at all (grey ring in L1, orange donut in L8).
2. Grate and river dark; rocks papery: **CONFIRMED.**
   - The grate (11.5 s) reads well despite the low numbers.
   - The river is the problem: black void, paper rocks, camo headwall and no plume.
3. L4a lift weak in a still, "reads in motion": **REJECTED for motion.** At 10 fps the slab is visible about 0.3 s as a beige panel leaving the top-left. A first-time viewer does not get "imagine there were no roof".
4. L7 p95 1.0: **CONFIRMED numerically**, visually minor (the fascia LED strip clips). Not a priority.
5. Whips rely on motion blur: not graded.

## New defects (timestamp / what / why it matters / root cause)
**N1. 0-3.7 s, 7.3-10.7 s, 29.3-31.1 s: the hand never holds the nozzle, and the hand is a mannequin.**
- What is wrong:
  - The fingers are always straight and open, with no curl around the grip.
  - At 0.0 s the palm lies flat on top of the nozzle head.
  - At 0.5-1.4 s the nozzle moves by itself next to an open hand.
  - At 31.07 s (the loop frame) fingers pass through the nozzle body.
  - The hands are smooth, plasticky cartoon hands on an otherwise realistic body.
- Why it matters: the first second and the loop frame both show the "you" not doing the thing the line says ("When you fill up"). On a swipe-decision frame the object-truth error is obvious.
- Root cause: **asset/mechanics.** A wrist-ride arm solve with no finger pose. The grip contact must be the palm on the handle with the fingers curled, not the wrist near the grip.

**N2. Whole video: the nozzle asset reads as a cardboard cut-out or frying pan.**
- What is wrong: a flat, low-poly grey octagonal "paddle" head with a ribbed slab (0.0, 0.5, 30.7, 31.07 s). At mid-distance (8-10 s, 29.3 s) it reads as a white disc or ping-pong paddle in the driver's hand. Round 1 already flagged this nozzle as "a low-poly beige blob".
- Why it matters: it is the first object and the last object of the video.
- Root cause: **asset.** Use a real fuel-nozzle model (BlenderKit), recognisable in a still.

**N3. 17.5-18.25 s: the PVC pipe dead-ends in a sealed cap inside the column.**
- What is wrong: the pipe stops above the column base in a closed rounded end, and the water pools in it. No outlet, no elbow into the slab.
- Why it matters: the line says the water "sneaks down" and away. The picture shows a closed tube, which is physically wrong.
- Root cause: **asset/mechanics.** Add an elbow through the base plate into the slab, with water exiting.

**N4. 18.9-20.3 s: rust has no visible cause and the wrong material.**
- What is wrong: the stain starts at the left edge, not at the joint, and the joint stays clean and dry. The whole visible back wall turns orange in about 1 s. The "hammered glass" normal map does not read as steel.
- Why it matters: "that pipe can rust the column" needs a leaking pipe causing the rust. The viewer sees "the wall changed colour".
- Root cause: **mechanics/asset.** A drip or wet trail from the joint first, then rust radiating from that point over at least 1.5 s, on a flat painted-steel material.

**N5. 12.0-13.1 s: the river reads as a black void with debris and does not show pollution.**
- What is wrong: see v1 #9 above (void water, paper rocks, camo headwall, no bank). Also, the only iridescence is a sliver by a rock at 12.5 s; the "fuel into the river" plume does not read.
- Why it matters: this is the stakes image of the whole first half.
- Root cause: **asset (world) + grade.** River exposure +0.5 EV is not enough; the water needs a lit surface or sky reflection and current.

**N6. 13.5-15.1 s: the roof beat has no canopy.**
- What is wrong: a beige plane with a raised trough and a flat blue stripe running to a black square. It reads as a concrete ramp, a skate park or an aqueduct. There is no fascia edge, no "we are on top of the canopy you just saw", and no sheet water crossing the deck. The rain on the deck renders as grey streak texture.
- Why it matters: "the roof's own rain" needs the viewer to know this is the roof.
- Root cause: **staging/camera.** Open the beat on the canopy top with the green fascia edge and the pumps glowing below, then push to the gutter. Plus **asset**: water as a thin reflective film with highlights, not a blue paint stripe.

**N7. 11.3-11.5 s: space jump from the pad to the street.**
- What is wrong: the sheen is on pale concrete beside the car. The streak then runs across dark asphalt to a street grate beside a tiled sidewalk and kerb (look still L4c), and the path between the two is never seen.
- Why it matters: the viewer cannot tell that this grate is the station's drain (or a street drain). It feels like a cut to another place.
- Root cause: **staging.**

**N8. 25.8-26.3 s: the driver stands at the pump, unconcerned, while a column buckles a few metres away in a hurricane.**
- Why it matters: the scene reads as calm, and "collapsed" loses its weight.
- Root cause: **staging** (hide or remove him during the storm what-if, or have him react).

**N9. 28.3-29.0 s: rewind and payoff.**
- What is wrong:
  - At 28.33 s the centre column still shows its dark x-ray slot during the rewind.
  - The payoff wide (28.5-29.0 s) is the 5.0 s shot repeated, with no added meaning. Disney's payoff adds the height bar.
- Root cause: **staging.** Hold the wide with the columns ghosted to show the pipe inside every column, so the answer sits on the "that".

## Sync vs events.json (my lens only notes picture truth; the audio judge owns this)
The `sfx_sync.py` gate (tol 2 f) gives 6/22 in sync, but its picture-side detector mislocates small events. Example: drop_splash is found at 2.23 s, but the drop lands at about 2.6-2.7 s in the 10 fps strip.

Compared against **events.json frames and my eye** instead:

| status | cues |
|---|---|
| In sync | nozzle_out, drop_splash (2.67 s), rain_hit, river_splash, leak, bend_buckle (25.0 s), pipes_xray, drop_splash2 (~29.8 s by eye) |
| Off | drop_form (sound 1.40 vs 1.07 s, +10 f); gutter (14.77 vs 14.50 s, +8 f); rust (19.02 vs 19.40 s, −11 f); gust_L7 (22.39 vs 22.20 s, +6 f); bend (25.0 vs 25.2 s, −6 f); pipe_drop (15.23 vs 15.37 s, −4 f) |
| Ambiguous (the sound window catches the neighbour cue) | grate_dive, grate_clank, pipe_race, rewind |

Caveat: the bed I measured (2:20a) is newer than the render's mux (2:16a). The re-sync is in progress.

## The 3 changes that would raise the score most
1. **Fix the hand, the nozzle and the sheen, the three objects in the first and last second.**
   - A real nozzle asset.
   - A posed grip: palm on the handle, fingers curled, in every frame the nozzle is visible.
   - A sheen that reads as fuel in a still: a thin iridescent film about 8-10% W with a darker wet patch, held at least 1 s in L1 and L8.
   - Re-stage L3 so the sheen and a lit rain line on the pad share one frame.
   - Fixes N1, N2, v1 #3, #4, #6, D2.
2. **Make each mechanism causal on screen, start to end:**
   - Roof: open on the canopy top with the fascia and the glowing station below, show the gutter, then water dropping into the column top. One move down the x-ray, out through an elbow into the slab.
   - Rust: a drip at the joint first, then rust radiating from it on a steel material.
   - Bend: frame the canopy corner from outside so the deck visibly drops with the column.
   - Fixes N3, N4, N6, v1 #1, #7, #8, D5.
3. **Rebuild the stakes and the what-if:**
   - A river with banks, grass and a visible current, real rock assets, a plain concrete headwall, and a rainbow fuel plume spreading on the water.
   - A lift seen from a wider angle: the canopy over the hero bay visibly missing while rain falls onto the pad, held at least 1 s.
   - Replace the far rain-curtain card with lit streak layers.
   - Fixes N5, N7, v1 #5, #9, D7.

VERDICT: REWORK
