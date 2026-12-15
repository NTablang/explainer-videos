# Storyboard judge r0: "Why Does The Gas Station Look Like That?"
Inputs: script_v3.md, CAST.md, board_r0.png (8 panels). No renders or other files were read.

## 1. Panel grades (0-10)
| # | A shot | B sound-off | C continuity | D story | one-line fix |
|---|---|---|---|---|---|
| 1 | 4 | 6 | 4 | 6 | Labelled MACRO but drawn as a medium side elevation of a whole car. Draw a true macro: driver's hand, nozzle leaving the RED car's filler, amber drop mid-fall, sheen on pale concrete, canopy edge and rain BEHIND. Remove the rain falling on the car, which is under the canopy. |
| 2 | 3 | 4 | 4 | 4 | This is a flat front elevation (2 posts and a beam), not a crane-up. Draw a low angle looking UP at a huge glowing white underside with the green fascia, the pump and car in the lower frame for scale, and rain only outside the deck edge. The car vanishes between #1 and #2, and nothing in the panel means "you". |
| 3 | 3 | 3 | 6 | 4 | This is a diagram: the text labels "DRY" and "RAIN" carry the meaning and there is no canopy, pump or car. Draw a low camera at the sheen with the canopy edge overhead and a real wet/dry line on the ground ~3 m away. "The rules say" has no picture at all. |
| 4 | 4 | 5 | 3 | 6 | This is a cross-section with labels, and the script asks for a camera that follows the streak. Split it into 2-3 frames: ghost deck lifts, then the streak runs to the grate, then a fly through the pipe, then the outfall over the river (night). The streak never visibly reaches the grate, and there is no outfall. |
| 5 | 4 | 5 | 3 | 6 | The script says the camera is ON the canopy TOP with water running to a hidden gutter. The board shows a side elevation with no gutter and no water flow. The "X-RAY" word is doing the work. There is also no move from the river (#4) back up to the canopy top: that is a jump. |
| 6 | 5 | 4 | 7 | 5 | The rust spots sit on the column's OUTER face and read as paint stains. Show a cut-open column wall (the steel's thickness visible), the white PVC pipe, and rust blooming on the INNER wall around the pipe at the base slab. A push-in from #5 works. |
| 7 | 5 | 6 | 4 | 4 | It reads as "canopy collapses", but the line's point, "with pipes inside", is missing: there is no x-ray of the bent column. The whole roof tilts, not one corner. Only 2 columns. Calm rain jumps straight to a hurricane with no transition. |
| 8 | 6 | 5 | 5 | 5 | The rain falls on the car again and the sheen/dry pad is gone. Add the canopy edge overhead, a dry pad, and the drop landing on the sheen, so the payoff ("keep the rain off") is visible. There is no named camera move from the wide collapse (#7) to the macro. |

## 2. Board score: 4/10
Biggest problems, root causes first:
1. **The panels are drawn as side elevations and diagrams, not camera views.** #2, #3, #4 and #5 are flat orthographic drawings that lean on text labels (DRY/RAIN/STORM PIPE/RIVER/X-RAY). Shot sizes and angles don't match the picture column: #1 "macro" is a medium shot, #2 has no up-angle, and #5 has no top-of-canopy view. With sound off, the labels do the explaining, not the pictures.
2. **The world and cast are missing.** The board has no night, no red car, no green fascia, no glowing underside, no driver, no store and only 2 of 8 columns. It also draws rain falling under the canopy in #1 and #8, which contradicts the premise the video rests on (dry pad under the roof).
3. **The what-if and payoff devices are incomplete.** #4 crams a 4-stage camera journey into one cutaway. #7 drops the x-ray pipe that IS the line. #8 doesn't show the dry, roofed drop, so the loop doesn't land. The continuous-camera path breaks twice (river to canopy top at #4 to #5, collapse to macro at #7 to #8).

## 3. Lists
**Missing cast:**
- Driver (never appears).
- Red car (drawn uncoloured beige).
- Green fascia and white light bar.
- Glowing white underside.
- FOOD MART store.
- Night lighting.
- 8 columns (only 2 shown).
- Steel grate (only a tiny box).
- Concrete outfall.
- Hidden gutter.
- Inner-wall rust.
- Pumps: only 1, and missing in #1, #3 and #8.

**Script gaps (fix in the SCRIPT):**
- L1/L2: whose hand holds the nozzle, and who is "you" in frame. The driver should be named in the picture column.
- L3: what the picture of "the rules" is (e.g. the dry line itself, or a code plaque?). Where the camera sits relative to the canopy edge.
- L4 to L5: how one continuous camera gets from the river back to the canopy top (reverse fly back up the pipe? crane up through the deck?).
- L5: "camera on the canopy top" and "the pumps stay dry" can't both be in one frame. Pick a framing or add a move.
- L6 to L7: what turns calm rain into a hurricane, and from what shot size. L7 needs both a wide (corner tips) and a close x-ray in ~4.3 s. Say which comes first.
- L8: "rewind" is undefined (reverse playback? time-lapse?). Also state that rain stays OUTSIDE the canopy footprint in L1 and L8.

**Build-risk:**
- #4: grate dive, pipe interior, outfall and river, plus a 1.5 s hold, all in ~3.9 s. Needs underground geometry and terrain. This is the tightest beat.
- #5: canopy-top water flow, gutter, column x-ray and under-slab drain in ~4.7 s.
- #7: fascia peel, base buckle, corner tip and an x-ray in ~4.3 s. Needs a cloth/rigid sim or hand-keyed bend, plus a wind/rain change.
- Rain must be culled under the deck everywhere (the board already got this wrong). A rainbow sheen shader that reads at night. A liquid streak running across the slab into the grate.

## 4. Verdict: **REWORK**
No panel scores 7 or more on all four lenses, and the board is 4 (pass needs 8).
