# Storyboard judge r1: gas station (board_r1.png vs script_v3 + CAST)

Inputs read: storyboard_judge brief, script_v3.md, CAST.md, board_r1.png (plus 2x crops of it). Nothing else.

## 1. Panel table
| panel | A shot | B sound-off | C continuity | D story | one-line fix |
|---|---|---|---|---|---|
| 1 | 4 | 6 | 5 | 5 | Script says a MACRO on the nozzle leaving the filler. The board shows a medium full-body shot of the driver and car, so the drop is a few px on the car body. Redraw as a macro: nozzle tip and the drop in mid-air, sheen below, canopy edge and rain BEHIND, and no rain falling on the driver. |
| 2 | 7 | 6 | 6 | 6 | Underside drawn pale yellow with no glow, and rain seems to fall between the columns, under the deck. Make it white and glowing, put the rain only outside the fascia edge, and add the white light bar. Show the driver or car small at frame bottom to sell "giant" and "for you". |
| 3 | 6 | 5 | 6 | 6 | "dry" and "wet line ~3" are text labels, not pictures. The canopy edge isn't in frame, so the rain looks like it falls on the slab. Frame it with the deck edge overhead, a visible wet/dry line on the concrete and rain hitting the wet side only. |
| 4 | 4 | 5 | 4 | 6 | A split screen (top plan view plus bottom outfall) is two shots and reads like a diagram. Rain isn't shown hitting the sheen, and the grate, pipe and outfall journey is skipped. Draw it as 2-3 linked camera beats on one path: high-angle slab with ghosted deck, then dive through the grate, then out the outfall and HOLD on the river. |
| 5 | 5 | 4 | 5 | 5 | Roof-top, column and pump are stacked in one side elevation (cross-section). The gutter-to-column entry and the outflow under the slab are missing. Show a camera on the deck top watching water run into a scupper, then a tilt down the x-rayed column to the pipe exiting under the slab. |
| 6 | 4 | 3 | 5 | 5 | Flat vertical strips with brown blobs read as an abstract diagram. The green band at the base reads as grass. Draw a perspective push-in on a translucent column base with the white pipe and rust spreading on the inner wall, and drop the green band. |
| 7 | 6 | 6 | 5 | 4 | The line's payoff, "pipes inside" the bent column, is absent (no x-ray), and the column bends mid-height, not at the base. The car is a boxy hatch, not the red coupe, and it's daylight. Add the x-ray of the bent base with the pipe, keep the coupe, keep it night. The jump from the P6 interior needs a pull-out. |
| 8 | 5 | 6 | 6 | 6 | Copy of P1 including rain falling on the driver, which contradicts the payoff. Make it a macro on the nozzle and drop on a DRY pad, matching the new P1 framing exactly. |

## 2. Board score: 5/10
Three biggest problems, root causes first:
1. **The world contradicts the thesis.** The canopy is never drawn in P1, P3 or P8, so the rain falls on the driver and the slab, under the roof (P1, P8, arguably P2). The core claim, "roof keeps rain off the drops", is visually false. No panel is night, and the underside never glows. Root cause: rain is drawn as a panel texture instead of being placed relative to the deck edge.
2. **The mechanism panels are diagrams, not camera views.** P4 is a split screen and plan, P5 a side elevation, P6 a flat cross-section, and the camera path between them is undefined (grate to pipe to outfall skipped; P6 interior to P7 exterior wide is a jump). Every hard-to-picture step falls back on labels ("drain", "X-RAY", "dry", "wet line").
3. **The hero drop is not a hero.** P1 and P8 are medium shots, so the "few drops of gas" (the subject, hook and loop) are invisible sound-off. P7 also drops its stressed picture (pipe inside the collapsed column).

## 3. Lists
**Missing cast:**
- Night, the glowing white underside and the fascia's white light bar (all panels are grey daylight).
- Store / FOOD MART (never).
- 8 columns, and pumps on each side of a column (never established).
- Storm grate (only a black box labelled "drain") and the underground pipe (never).
- Red sports coupe: generic in P1, P3 and P8, a boxy hatch in P7.
- Amber drop: near-invisible.
- The sheen splashing on landing (never shown).

**Script gaps (fix in SCRIPT):**
- P1/P3: camera position relative to the canopy edge, so that the rain line is in frame.
- P5: where the "hidden gutter" is and how water enters the column (scupper/leader); how the camera gets from the canopy top to the x-ray to under the slab.
- P4: which deck section lifts, and how the camera travels grate → pipe → outfall in one move.
- P7: what picture says "engineers found"; whether the x-ray is in the same shot; camera route from the P6 interior.
- P8: what "rewind" looks like.
- Light sources at night.

**Build-risk:**
- P4: the underground pipe fly-through and the outfall/river set (2 extra sets and a continuous camera).
- P5-P7: a translucent x-ray column shader with the internal pipe, plus animated rust growth.
- P7: column bend, fascia peel and roof tip (rig/sim), all at night in the rain.
- Rain particles must be culled under the deck everywhere.
- Macro amber drop plus a thin-film rainbow sheen shader.
- Ghosted deck lift.

## 4. Verdict: REWORK
Every panel has at least one lens below 7; board 5 < 8.
