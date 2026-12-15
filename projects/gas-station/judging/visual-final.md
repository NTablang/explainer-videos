# VISUAL FIDELITY & OBJECT TRUTH: gas-v3-final (FINAL, full quality)

Judge: independent, lens = visual fidelity and object truth. Final round, after `visual-preview1.md` (v1), `visual-preview2.md` (v2) and `visual-preview3.md` (v3 animatic).
- **Candidate:** `renders/gas-v3-final.mp4` (1080x1920, 30 fps, 933 f, 31.1 s; 32 spp, shadows, motion blur).
- **Reference:** `refs/videos/disneycastle_UgP7_6_i1J4.mp4`.
- **Side-by-side:** `renders/side-by-side-v3-final.mp4` is present.

Graded on everything: noise, shadows, blur and grade.

## Evidence (all in `judging/visual_final_work/`)
- **`c1..c4.jpg`:** every frame at 4 fps, 0-31 s, timestamped, with caption-band ticks at 0.72/0.82 H.
- **`z1..z8.jpg`:** 540x960 key frames at 48 times, covering every beat.
- **10 fps strips:**
  - `strip_lift_1` (9.5-11.5 s)
  - `strip_pipe_1` (12.3-13.5 s)
  - `strip_roof_1` (14.9-16.5 s)
  - `strip_bend_1` (25.0-27.0 s)
  - `strip_rew_1` (27.9-29.7 s)
- **Full-res crops:**
  - `zx.jpg`: noise in the night wide, river and ceiling; the pipe-flight blocks at 13.0 s; the bent-column x-ray at 26.8 s; the roof ghost cylinder at 15.6 s.
  - `zy.jpg`: the streak at 11.9 s and the leak bead at 19.6 s.
- **`pb.jpg`:** reference | ours, matched by beat (hook, night hero, mechanism, x-ray, reveal, payoff).
- **`measure_still_final.txt`:** `measure_still.py` on 31 full-res stills.
- **Viewing:** I watched as a first-time viewer at phone size, sound off. At every beat I asked: what am I looking at, what changed, and why?

## Scores (1-10 vs the Disney reference; 10 = indistinguishable)
| sub-criterion | v1 | v2 | v3 anim | **final** | one-line reason |
|---|---|---|---|---|---|
| Hero readability (still test, sound off) | 4 | 5 | 6 | **6** | **Same edit.** These still read: nozzle and drop, sheen, night wide, grate, river, roof gutter, x-ray pipe, rust.<br>These still do not read: the what-if (cream ceiling, then a navy frame, then a top-down "snowstorm", now also motion-blurred into a radial smear), the collapse, and the payoff. |
| Object truth / asset fidelity | 4 | 5 | 6 | **6** | **Good:** the nozzle, car, pumps and Food Mart are good.<br>**Wrong:**<br>• fuel flap closed while "filling", but open at 8.5 s and 11.75 s<br>• opaque pearl leak beads<br>• origami grate leaves<br>• the plume is a tie-dye rug<br>• the bent-column x-ray shows no pipe<br>• the deck stays rigid while the column kinks<br>• the roof ghost cylinder now casts a hard jagged shadow |
| Mechanism shown physically | 3 | 5 | 6 | **6** | **Shown:** pipe in the column, the elbow, rust from the leaking joint, fuel to the river.<br>**Not shown:** "roof removed, so rain hits the drops"; a physical collapse; the pipe inside the collapsed column. |
| Story clarity for a first-time viewer | 3 | 5 | 6 | **6** | L1, L2, L4b-d, L5 and L6 work.<br>L3 has no rain line in the hold. L4a and L7 do not say their lines in pictures. |
| Staging and composition | 5 | 6 | 6 | **6** | The payoff is a thin band with about 45% empty asphalt, on screen about 0.7 s.<br>The under-deck shots are 35-50% flat cream ceiling.<br>The collapse column is about 5% W, behind the car. |
| Render fidelity (noise / shadows / blur), new this round | n/a | n/a | n/a | **7** | **Clean:** the denoised 32 spp is clean in the night wide, the river and the ceilings (`zx.jpg`). Contact shadows ground the car, pumps and people. The night wides now look like a real render.<br>**Problems:**<br>• the pipe-flight walls break into stepped blocks (12.9-13.0 s)<br>• the dark streak at 11.9 s shows speckle grain<br>• motion blur smears the lift (10.3-11.4 s) and the dives into mush |
| Look / grade (measured) | 4 | 5 | 5 | **5** | **Unchanged from the animatic,** and now confirmed on full-res stills.<br>**On band:** night wides 5.0 s (.343 / p95 .875 / warm 39) and 29.0 s (.300 / .757 / 41).<br>**Off band:**<br>• under-deck: 19.4-20.5 s .55-.60 / p95 .93-.94; 22.5-28.3 s .45-.53 / p95 .87-.92, warm 63-68%<br>• roof/gutter 15.5-16.0 s: warm 83-84%<br>• grate 12.75 s: warm 98%<br>**Disney:** mechanism .435 / p95 .705; payoff .462 / .762. |
| **Overall (visual lens)** | **4** | **5** | **6** | **6** | Full quality made it look more expensive but fixed no visual defect. |

## Preview3 defects: status in the final
| # | preview3 defect | status | evidence |
|---|---|---|---|
| Top-1 / v1-5 / v1-12 | What-if lift unreadable | **NOT FIXED (slightly worse)** | `strip_lift_1`:<br>• 9.8-10.0 s: blank cream ceiling (mean .790).<br>• 10.2 s: full navy frame.<br>• 10.4-11.3 s: straight-down view, with rain as a radial white explosion over about 60% of the frame. The car and pumps are small inside a square hole.<br>Motion blur now smears the explosion and the 11.3-11.4 s descent, so it reads even more as "warp speed / snowstorm". |
| Top-2 / v1-1 | Collapse not physical, wrong place | **NOT FIXED** | `strip_bend_1`, 25.2-25.9 s:<br>• a 25° kink appears mid-column<br>• the ceiling and fascia stay flat; the column top slides along a rigid ceiling<br>• the column is about 5% W, behind the car |
| New-1 (p3) | Bent-column x-ray shows no pipe | **NOT FIXED** | `zx.jpg` (26.8 s): a dark empty slot with an orange stripe. There is no white pipe on "with pipes inside". |
| Top-3 / v1-6 | L3: no drops + rain line together | **NOT FIXED** | 7.75-9.4 s: the wheel, a dry pad and the sheen. Rain is only a corner strip at the top right (8.5 s), with no wet line. |
| Top-4 / D1 | Under-deck grade over-bright and over-warm | **NOT FIXED** | Numbers above; the final is within ±.03 of the animatic. |
| Top-5 / N9 | Payoff weak; snap rewind | **NOT FIXED** | `strip_rew_1`:<br>• bent at 28.2 s, straight at 28.4 s: a snap of about 0.2 s<br>• the wide is 28.7-29.4 s (about 0.7 s), with the canopy at 0.40-0.48 H<br>• the ghost pipes are invisible |
| New-2 (p3) | Fuel flap closed while filling | **NOT FIXED, plus a continuity error** | **Flap closed:** 0.5-3.0 s and 30.0-31.0 s; the spout points at the fender, not into a filler.<br>**Flap open:** 8.5 s and 11.75 s (red flap hinged open). 22.5 s has the nozzle in the filler.<br>One car, three flap states. |
| New-3 (p3) | Ghost slanted cylinder on the roof | **WORSE** | 15.2-15.9 s (`strip_roof_1`, `zx.jpg` lower right): with shadows on, it now casts a large dark shadow with a jagged sawtooth edge onto the white roof beside the gutter, on "sneaks down / a pipe". |
| New-4 (p3) | Green fascia frame on "pipe" | **NOT FIXED** | 16.0-16.1 s: a full green fascia panel, then a cream roof. |
| New-5 (p3) | Rain impacts = white outline circles | **NOT FIXED** | 11.25-12.0 s on the pad (`zy.jpg` left) and 23.5 s on the asphalt: thin white rings, like printed bubbles. |
| New-6 (p3) | Origami grate leaves | **NOT FIXED** | 12.5-12.7 s: faceted orange shards around the grate. |
| N7 residue | Black brush streak | **NOT FIXED** | 11.6-12.0 s: a sooty dark band leaves the sheen across the pad. At full res it is grainy (`zy.jpg`). It reads as a scorch mark or shadow, not fuel. |
| v1-8 residue | Leak beads opaque pearls | **PARTLY** | 19.3-20.0 s: still two opaque white marbles at the coupling. There is now a faint translucent trail below them (`zy.jpg` right). |
| v1-9 residue | Plume = tie-dye rug | **NOT FIXED** | 13.0-14.1 s: an opaque saturated psychedelic mat with hard edges. The river, rocks, outfall and lamp reflection around it are good. |
| D3 pipe flight | Water as cables | **CHANGED, still wrong** | 12.8-13.0 s: a grey tunnel with a striped water cone. The walls break into stepped pixel blocks (see N-A). |
| D7 | Far curtain = flat card | **NOT FIXED** | 26.8 s (`zx.jpg` centre): behind the under-deck shots there is a flat dark wall printed with parallel diagonal streaks. |
| D2 residue | Splash crown tiny | **NOT FIXED** (minor) | 2.25 s: an orange dot of about 1% W. |

## New defects (visible at full quality)
**N-A. 12.85-13.0 s: blocky "staircase" geometry inside the storm pipe** (`zx.jpg` lower left, `strip_pipe_1` 12.90 s).
- What is wrong: the tunnel walls render as stepped white and grey squares, like a low-res voxel or texture mipmap, around the outfall circle.
- Why it matters: it is a broken-render look in the middle of the payoff of the what-if, and it looks like a glitch.
- Root cause: **asset** (pipe-interior texture or geometry resolution; possibly displacement at low subdiv).

**N-B. 15.2-15.9 s: the ghost cylinder's hard dark sawtooth shadow on the roof.**
- What is wrong: the largest dark shape in the frame, on the key words "sneaks down a pipe".
- Why it matters: it reads as a burn mark, a hole or a second pipe.
- Root cause: **asset** (a stray or helper object, or a near-camera rain mesh casting shadows; delete it or set it to not cast shadows).

**N-C. Fuel-flap continuity** (closed 0-3 s and 30-31 s; open 8.5 s and 11.75 s).
- Why it matters: in a single continuous world, the viewer's eye is on the car in L1/L3/L8.
- Root cause: **staging/asset.**

**N-D. 10.3-11.4 s and 12.6-12.9 s: motion blur at full strength turns the lift and grate dives into abstract smears.** Disney's moves stay readable under blur because the subject is large and centred.
- Root cause: **camera** (angular speed too high for the shutter).

**N-E. 11.9 s: visible speckle grain in the dark streak band.**
- Root cause: **grade/render** (dithered transparency at 32 spp; the denoiser misses it). Minor.

Not defects: noise elsewhere is clean; the shadows ground every object; and the rain at full quality reads as rain in the night wides (5.0 s and 29.0 s), despite the softer dithered shader.

## Top 5 root-cause defects (ranked)
1. **What-if lift unreadable** (9.7-11.4 s). It goes cream ceiling, then navy, then a straight-down blurred snowstorm, and never shows a station with a hole in its roof. **camera/staging**
2. **Collapse not physical and not readable** (25.1-28.4 s):
   - the deck is rigid while the column kinks
   - the column is about 5% W, behind the car
   - the x-ray has no pipe
   - the un-bend is a snap of about 0.2 s

   **mechanics + camera + asset**
3. **Under-deck grade off band** (16-28 s): mean .45-.60, p95 .87-.94, warm 63-84%, against Disney's mechanism .435 / .705. Flat cream ceilings fill 35-50% of the frame. **grade**
4. **L3 never shows the drops and the rain together** (7.75-9.4 s), so "keep rain off those drops" is never pictured. **staging/camera**
5. **Object-truth errors that a car owner spots:**
   - flap closed while filling, plus three flap states
   - a stray roof cylinder with a jagged shadow
   - blocky pipe interior
   - pearl leak beads
   - tie-dye plume
   - black brush streak

   **asset**

## The 3 changes that would raise the score most (ranked, estimated gain on the visual overall)
1. **Rebuild L4a as one readable what-if wide** (+0.7).
   - Use an elevated 3/4 exterior of the whole canopy. The bay slab lifts or slides away, and rain pours through the hole onto the lit pad and the sheen.
   - Hold ≥ 0.8 s, then tilt down to rain on the sheen.
   - Make the streak an iridescent film from its first frame.
   - Slow the grate dive so motion blur does not smear it.
2. **Make the collapse physical and visible, and rebuild the payoff** (+0.7).
   - **Collapse:**
     - frame from outside the canopy edge, column ≥ 25% W
     - the deck corner and fascia drop with the column
     - the x-ray shows the white pipe kinked inside
   - **Un-bend:** visible, ≥ 0.4 s.
   - **Payoff:** the canopy ≥ 35-40% of frame height, with every column ghosted to show its pipe; hold ≥ 1.5 s.
3. **Grade the under-deck beats and fix the object-truth list** (+0.5).
   - **Grade:**
     - under-deck to mean .40-.47, p95 ≤ .80, warm ≤ 45%
     - pull navy into the ceiling falloff
     - replace the curtain card with depth streaks
   - **Object truth:**
     - open the flap consistently and withdraw the spout from the filler in L1/L8
     - delete the roof ghost cylinder and its shadow
     - fix the blocky pipe interior
     - translucent beads; a translucent plume film
   - **L3:** a sheen-plus-rain-line hold ≥ 1.5 s.

VERDICT: REWORK
