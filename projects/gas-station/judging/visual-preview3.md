# VISUAL FIDELITY & OBJECT TRUTH: gas-v3-animatic (preview3)

Judge: independent, lens = visual fidelity and object truth. Round 3. Earlier rounds: `judging/visual-preview1.md` (v1) and `judging/visual-preview2.md` (v2).
Candidate: `renders/gas-v3-animatic.mp4` (31.1 s, 933 f, 360x640 upscaled, 8 spp, shadows OFF, no motion blur, 15 fps held to 30 fps).
Reference: `refs/videos/disneycastle_UgP7_6_i1J4.mp4`. Side-by-side `renders/side-by-side-v3-animatic.mp4` present.

Per the COORDINATOR NOTE I did NOT grade resolution, noise, missing shadows, motion blur or 15 fps step motion.
Look numbers are from:
- the director's shadowed stills (`director/gates_v3/look_measure.txt`, `look_board.jpg`, which I looked at)
- my own `measure_still.py` run on 36 animatic stills (`judging/visual_p3_work/measure_still_animatic.txt`)

## Evidence (all in `judging/visual_p3_work/`)
- `c1..c4.jpg`: every frame at 4 fps, 0-31 s, timestamped, with caption-band ticks at 0.72/0.82 H.
- `z1..z9.jpg`: 540x960 key frames at 36 times (nozzle/grip, drop, sheen, L3, lift, streak, grate, pipe, river, roof, gutter, x-ray, elbow, leak, rust, storm, bend, rewind, payoff, L8 lock, loop frame).
- `zx.jpg`: full-res crops of the bent-column x-ray (27.5 s) and the column during the rewind (28.3 s).
- 7.5 fps strips (the unique picture rate):
  - `lift1.jpg` (9.3-11.9 s)
  - `rust1.jpg` (19.0-21.6 s)
  - `bend1.jpg` (24.6-27.2 s)
  - `rew1.jpg` (28.0-29.7 s)
- `pbA/pbB/pbC.jpg`: reference | ours, matched by beat (hook macro, night hero, mechanism, reveal, payoff).
- I watched it as a first-time viewer at phone size, sound off. At every beat I asked: what am I looking at, what changed, and why?

## Scores (1-10 vs the Disney reference; 10 = indistinguishable)
| sub-criterion | v1 | v2 | v3 | one-line reason |
|---|---|---|---|---|
| Hero readability (still test, sound off) | 4 | 5 | **6** | **Now read:** nozzle and drop, the rainbow sheen, the night wide, grate, river with plume, the roof with fascia and pumps below, the x-ray pipe, rust at the joint.<br>**Still unreadable:** the what-if (cream void, then navy "warp", then a top-down snowstorm), the collapse, and the payoff wide. |
| Object truth / asset fidelity | 4 | 5 | **6** | **Fixed:** the nozzle is now a real cast-metal nozzle with trigger guard, spout and hose, and the hand grips it.<br>**Still wrong:** the fuel flap is closed while he "fills up"; the leak beads are opaque white pearls; the grate leaves look like origami; the plume is an opaque tie-dye rug; the bent column's x-ray shows no pipe; the deck stays rigid while the column kinks. |
| Mechanism shown physically | 3 | 5 | **6** | **Shown:** pipe inside the column, the elbow out of the base, rust radiating from the leaking joint, fuel reaching the river.<br>**Not shown:** "the roof is removed so rain hits the drops", the collapse, and the pipe inside the collapsed column. |
| Story clarity for a first-time viewer | 3 | 5 | **6** | L1, L2, L4b-d, L5 and L6 now say their line in pictures.<br>L3 still has no rain line in the hold. The L4a what-if and L7 "collapsed" still do not say their lines. |
| Staging and composition (incl. caption band) | 5 | 6 | **6** | **Good:** the roof opener has context and the loop frame echoes 0.0 s.<br>**Problems:**<br>• The payoff wide is a thin band with about 45% empty asphalt.<br>• The under-deck shots are 40-50% flat cream ceiling.<br>• At 9.6 s the sheen sits under the caption. |
| Look / grade (shadowed numbers) | 4 | 5 | **5** | **Near band:** L2 (mean .364, p95 .879, sat .437, but warm 41) and L8a (.312 / .747 / .472).<br>**Off target:** every under-deck mechanism beat is over-bright and over-warm: L6 .596 / .941 / warm 50; L7 .527 / .914 / 68.5; L7b .444 / .850 / 67.9; L1 .462 warm 70; L3 .442 warm 65. The targets are mean .39-.47, p95 .66-.72, warm 25-35.<br>L4a is .219 and L4c .244 (p95 .49). |
| **Overall (visual lens)** | **4** | **5** | **6** | |

## Preview2 defects: status
| # | preview2 defect | status | evidence |
|---|---|---|---|
| D1 | Look off-target | **PARTLY** | **Better:** the night wides glow against navy (L2, L8a).<br>**Unchanged:** the under-deck beats are still flat cream ceilings, warm 64-72%, p95 .89-.94 (my stills 22.5-28.5 s; shadowed L6 / L7 / L7b above). The mechanism band is missed in every beat. |
| D2 | L8 splash small; L1 nozzle leaves frame | **FIXED** (small residue) | **L1:** the drop hangs at the spout 0.75-1.3 s, framed.<br>**L8:** the drop lands about 29.8 s. The sheen grows to about 15% W at 0.64-0.72 H and is held, locked, to 31.1 s, above the caption.<br>**Residue:** the splash crown itself is about 1% W (2.7 s and 29.8 s). |
| D3 | Grate placement / pipe water mound | **PARTLY** | **Grate FIXED:** 12.75 s, 0.15-0.6 H, an iridescent ribbon pours in.<br>**Pipe flight NOT FIXED** (12.75-12.9 s): the water is still a bundle of black and white cables converging on the vanishing point. |
| D4 | Outfall dark | **FIXED** | 13.25-14.0 s: a pipe in a plain headwall, lit. |
| D5 | Roof gutter / water into column | **PARTLY** | **Reads:** the gutter film reads (15.25-15.75 s, white running water, scupper box at the end).<br>**Missing:** water entering the column is never seen. The scupper shows only a white blob in a black box from above. Then on "a pipe" (16.0 s) the frame is a green fascia wipe, and we land under the deck at 16.25 s. |
| D6 | Fascia peel | **FIXED** (removed) | |
| D7 | Far rain curtain = flat card | **PARTLY** | **Better:** the exterior wides (5.0 s, 29.0 s) have depth streaks.<br>**Still a card:** behind every under-deck shot (16-21 s, 22-28 s; see `zx.jpg`) the curtain is a flat dark wall printed with parallel diagonal streaks, like wallpaper. **asset** |
| v1-1 | Bend impossible | **NOT FIXED** | **Better:** the kink is stronger (about 25°).<br>**Still wrong** (`bend1.jpg`, 25.1-25.9 s): the ceiling and fascia above it stay perfectly flat. The column top slides left along a rigid ceiling. The camera is under the deck behind the car, and the column is about 5% W.<br>R9 asked for an outside framing with the deck corner dropping at least 1.5 m. Neither is in the picture. **mechanics + camera** |
| v1-2 | "That" never shown | **FIXED** | 4.5-6.75 s: the night wide. |
| v1-3 / N1 | Hand never grips | **FIXED** | 0.5, 1.0, 29.8 and 31.0 s: the palm is over the handle and the fingers curl round it.<br>Residue (3.75-4.0 s): while walking, the nozzle swings low at knee or hip height, pointing down. |
| v1-4 | Sheen not fuel | **MOSTLY FIXED** | 3.0-3.9 s and 8.0-9.3 s: a rainbow thin-film patch, about 15% W, with a dark wet core. It reads "oil/fuel" in a still.<br>**Residue:**<br>• It has a uniform-width, hard-edged ring, shaped like a heart, so it reads as a sticker or decal rather than a liquid.<br>• It grows from a dot to about 25 cm in 0.75 s. |
| v1-5 | What-if device | **NOT FIXED (worse)** | `lift1.jpg`:<br>• 9.70-9.97 s: the camera tilts up into a blank cream ceiling (frame mean .789).<br>• 10.10 s: a lit rectangle on navy.<br>• 10.23 s: a full navy frame of radial streaks (mean .197, cool 98%).<br>• 10.37-11.30 s: a straight-down view through rain. The rain falls head-on as a radial white explosion over about 60% of the frame, with the car and pumps small inside a square hole.<br>A first-time viewer sees "warp speed / snowstorm / fireworks over a car", not "this roof was removed, so rain falls on the drops". **camera + staging** |
| v1-6 | Wet/dry line absent | **NOT FIXED** | L3 hold (7.75-9.4 s): the car wheel, a pale dry pad and the sheen. Rain is only a dark strip in the top-right corner (8.5 s), and no wet line is visible on the ground.<br>Only at 9.57-9.70 s (about 0.15 s) does a wider frame show rain beyond the car, and there the sheen is in the caption band. **staging/camera** |
| v1-7 / N3 | Pipe dead-ends | **PARTLY** | **Better:** at 17.75-18.0 s a J-elbow leaves the column base.<br>**Problems:**<br>• The column ends in mid-air above an open dark pit.<br>• The elbow points sideways into air; there is no slab around it.<br>• No water is seen leaving the elbow. |
| v1-8 / N4 | Rust: no cause, wrong material | **MOSTLY FIXED** | `rust1.jpg`:<br>• Leak beads appear at the joint from 19.27 s.<br>• Rust starts behind the coupling at 19.80 s and spreads up and down both inner walls by 20.60 s.<br>• The material reads as corroded steel (orange with dark pits; no glass normal map).<br>**Residue:**<br>• It spreads in 0.8 s (asked: ≥ 1.5 s).<br>• The beads are opaque white pearls, like rivets or marbles, not water. No wet trail runs from bead to wall. |
| v1-9 / N5 | River = void | **MOSTLY FIXED** | 13.0-14.1 s: a bank with grass, stone rocks, a plain concrete headwall, the outfall and one lamp reflection.<br>**Residue:**<br>• The plume is an opaque, saturated tie-dye mat with hard edges. It reads as a floating rainbow rug, not a film on water.<br>• The hold is about 1.1 s (asked: ≥ 1.5 s). |
| v1-12 | Unreadable 11.0-11.3 s frames | **NOT FIXED** | Now the overhead snowstorm (see v1-5). |
| N2 | Nozzle = paddle | **FIXED** | It is a real nozzle in every close-up. |
| N6 | Roof beat has no canopy | **FIXED** | 14.5-15.0 s: canopy top, green fascia edge, pumps and car below. |
| N7 | Space jump pad to street | **MOSTLY FIXED** | 11.6-12.75 s: the streak leaves the sheen, crosses the pad edge and the dark asphalt to the grate.<br>But it starts as a **black brush stroke**: a dark, sooty tail 11.6-12.0 s that reads as a scorch mark or shadow. It becomes iridescent only at the grate. |
| N8 | Unconcerned driver in the storm | **FIXED** | He is hidden for 22-28 s. |
| N9 | Rewind / payoff | **PARTLY** | **Better:** the payoff is now a frontal wide of the whole canopy (28.67-29.4 s), not a repeat of L2.<br>**Problems:**<br>• It is on screen about 0.75 s.<br>• The canopy is a thin band at 0.37-0.45 H, with about 45% of the frame empty wet asphalt.<br>• The ghosted columns (pipes inside every column) are invisible.<br>• The rewind is a 0.13 s snap from bent to straight (28.27 to 28.40 s), not a visible un-bend.<br>Disney's payoff fills the frame with the castle plus its 200 ft marker (pbC). |

## New defects (timestamp / what / why it matters / root cause)
1. **26.3-28.3 s: the x-ray of the collapsed column shows no pipe.**
   - What is wrong: the window is a dark empty slot with an orange stripe on the lower segment (`zx.jpg` left). No white PVC pipe is visible, kinked or otherwise.
   - Why it matters: the line is "collapsed columns *with pipes inside*". The picture shows a bent hollow beam.
   - Root cause: **asset/mechanics.** The pipe does not follow the bend, or it is hidden by the bend deformer or ghost material.
2. **0.0-3.0 s and 29.8-31.1 s: "When you fill up", but the nozzle is in mid-air and the fuel flap is closed.**
   - What is wrong: the spout points at the rear fender at chest height while the round fuel door stays shut (2.7, 29.8, 31.0 s). At 22.5 s the same car shows the flap open with the nozzle in it.
   - Why it matters: in a close-up any driver notices "he isn't filling anything". It is the first and the last frame.
   - Root cause: **staging/asset.** Open the flap; have the spout just withdrawn from the filler neck (the drop forms as it leaves).
3. **15.3-16.0 s: a translucent grey slanted cylinder stands out of the canopy roof** (right of the gutter, `z5.jpg` 15.50 / 16.00).
   - Why it matters: it reads as a ghost pipe or smoke column on the exact words "a pipe", which is confusing.
   - Root cause: **asset** (likely a near-camera rain streak or a hidden helper object; check it).
4. **16.0 s: on the word "pipe" the frame is a full green fascia panel** (the descent passes through the fascia).
   - Why it matters: a meaningless frame on a key noun.
   - Root cause: **camera.**
5. **11.5-12.4 s and 22-25 s: the rain impacts on the ground are white outline circles.** They read as bubbles or decals printed on the pad, not splashes.
   - Root cause: **asset (fx).**
6. **12.75 s: the grate leaves are faceted orange origami cones.**
   - Root cause: **asset** (minor; they are in the hero frame of the grate).

## Top 5 root-cause defects (ranked)
1. **The what-if lift is unreadable** (9.7-11.4 s). The camera looks straight down through rain, and there is never a station-with-a-hole wide. **camera/staging**
2. **The collapse is not physical and is shot from the wrong place** (25.1-28.3 s):
   - the deck stays rigid
   - the column top slides along the ceiling
   - the column is about 5% W behind the car
   - the x-ray shows no pipe

   **mechanics + camera + asset**
3. **L3 never shows drops and rain together** (7.75-9.4 s). There is no wet/dry line and no lit rain curtain in the hold. **staging/camera**
4. **Under-deck grade** (16-28 s, plus L1/L3/L8 lock):
   - over-bright, flat cream ceilings at 40-50% of the frame
   - warm 64-72%, p95 .89-.94, against the mechanism target warm 25-35 and p95 .66-.72

   **grade**
5. **The payoff wide does not deliver the answer** (28.67-29.4 s): 0.75 s, the canopy a thin band, the ghost columns invisible, and a snap rewind. **staging/camera**

## The 3 changes that would raise the score most (ranked, estimated gain on the visual overall)
1. **Rebuild L4a as one readable what-if wide** (+0.7).
   - Use an elevated 3/4 exterior view of the whole canopy (never straight down through rain).
   - The bay slab lifts or slides away. Rain then pours through the hole onto the lit pad, the driver and the sheen. Hold ≥ 0.8 s.
   - Tilt down onto rain hitting the sheen.
   - Make the streak an iridescent film from its first frame (no black brush).
   - Fixes v1-5, v1-12 and the N7 residue.
2. **Make the collapse true and visible, and rebuild the payoff** (+0.7).
   - **Collapse:**
     - frame the C2 corner from OUTSIDE the canopy edge, column ≥ 25% W, not behind the car
     - the deck corner and fascia drop with the column
     - the x-ray of the bent column shows the white pipe kinked inside
   - **Rewind:** a visible un-bend (≥ 0.4 s).
   - **Payoff:**
     - a higher, closer frontal wide with the canopy ≥ 35-40% of frame height
     - all columns ghosted so every pipe shows, on "that"
     - hold ≥ 1.5 s
3. **L3 drops-vs-rain frame plus the under-deck grade** (+0.5).
   - **L3:** one composed hold ≥ 1.5 s with the sheen in the foreground above 0.70 H and the lit rain curtain plus a wet line on the pad a few metres beyond, in the same frame.
   - **Under-deck beats:**
     - grade to mean .40-.47, p95 ≤ .80, warm ≤ 45%
     - pull navy into the ceiling falloff
     - replace the far curtain card with depth streaks

   Smaller fixes in the same pass:
   - open the fuel flap and withdraw the spout from the filler in L1/L8
   - translucent leak beads with a wet trail
   - a translucent plume film
   - remove the 15.5 s ghost cylinder

VERDICT: REWORK
