# Judge report: VISUAL FIDELITY & OBJECT TRUTH, round r1
Candidate: `.context/sprinkler/renders/sprinkler-v1.mp4` (1080x1920, 30 fps, 68.87 s)
Primary reference: Zack D. Films `5OKnVNMItsM` (21.7 s). Secondary refs were not re-boarded; REFS.md beat tables used for them.
Judge had no build context; judged only pixels.

## Evidence (all saved in `judging/visual-r1-work/`)
- 2 fps frames of candidate (138) and Z (43): `c/`, `z/`; timestamped boards `boards/c_00..11.jpg`, `boards/z_00..01.jpg`
- 10 fps strip, shatter -> plug -> deflector (41.0-44.9 s): `boards/strip_shatter.jpg`
- 5 fps strips, myth flood (15.6-18.6 s) and payoff pull-back (47.6-51.8 s): `boards/strip_myth.jpg`, `boards/strip_pull.jpg`
- Full-res key stills 0.5 / 23.2 / 27.6 / 43.8 / 61.6 s: `boards/hi.jpg`
- Grade (HSV median over 2 fps frames, same method for both): **Z sat 0.161 / value 0.526; ours 0.192 / 0.502.**
  Per section: kitchen 0.149/0.593, mechanism 0.193/0.460, **tower 0.473/0.138**, loop 0.066/0.547.

Beats were matched by story, not timestamp: Z 0-1.5 fire under head = ours 0-9; Z 1.5-6 bulb/cutaway = ours 20.5-29.5;
Z 7.5-9.9 expand/crack = ours 33-41.8; Z 9.9-12.5 shatter/cap = ours 41.8-44.3; Z 12.5-16 spray = ours 44.3-47.5;
Z 16-18.5 neighbour heads sealed = ours 47.7-51.8; ours 52-63 (tower) has no Z counterpart.

## Scores (1-10 vs Z; 10 = as good as the best reference)
| # | sub-criterion | score | one-line why |
|---|---|---|---|
| 1 | Hero asset: sprinkler head + bulb | **7** | Real-looking chrome pendant head with brass cap and red bulb, readable from frame 0 with sound off (as good as Z's head). Points lost: the bubble reads as an opaque pink pearl, there is a seam line across the bulb, and you cannot see a glass wall |
| 2 | Cutaway (plug held against the water) | **6** | Same device as Z, with force arrows (an improvement). But the water is an opaque pastel-blue rod, the plug is the same beige as the section, and the load screw turns into a copper tube that is not in the exterior model |
| 3 | Bubble/expansion beat | **7** | The shrinking bubble is visible and new compared with Z, which has no bubble. But nothing shows the liquid expanding (Z uses outward arrows), and the 68 °C card is cropped by the frame edge |
| 4 | Shatter -> plug drops -> water hits deflector | **3** | Z's best 3 s (bulb bursts into shards, gold cap tumbles, water bulges) shrinks here to a 1-frame swap, floating red bokeh dots, a cap that hangs on nothing, an unreadable "plug" and a deflector you never see |
| 5 | Spray on the fire + "only one head" payoff | **3** | The spray reads as generic vertical rain, the fire is never seen going out, and no neighbouring head exists anywhere, so "just one" is unproven (Z shows the neighbours with a sealed-bulb cut-away) |
| 6 | Setting truth (kitchen, fire, smoke, myth, heat) | **5** | The kitchen assets are good and real. But the pan fire is small and buried in smoke, there are two fire sources (pan, then toaster), the "heat" is orange smog, and the "whole building floods" myth is one bare pipe-end over one kitchen |
| 7 | 1991 tower segment (10.5 s) | **3** | Procedural box towers with random dot windows and a flat orange-noise "fire" texture, crushed dark (value 0.138). The "ten little bulbs" are never shown |
| 8 | Grade / render cleanliness | **6** | Mechanism and kitchen grade sit close to Z (sat 0.19 vs 0.16, value 0.50 vs 0.53), and the macro DOF is good. Points lost: the tower is near-black, the water column shows blocky noise, and the loop open is cold grey |
| 9 | Still-frame recognition, sound off | **5** | You can name the head, bulb, kitchen and tower. You cannot name the plug, the deflector, the heat or the burst at their beats |
| | **Overall (mean)** | **5.0** | |

## Defects (timestamp, what, why it matters to a viewer, root-cause class)
1. **41.9-44.3 shatter beat (worst defect in the video)** (strip_shatter.jpg):
   - At 41.8 -> 41.9 the intact cracked bulb is swapped in one frame for a cloud of soft red bokeh dots and a few thin white outline curves. There is no visible glass fragmentation; the bulb simply disappears.
   - The red dots then **float in place for ~2.4 s** (42.0-44.3) instead of falling.
   - The viewer never sees glass break, and the red "confetti" reads as a particle overlay, not as liquid and glass. Z holds a readable shard burst for ~1 s.
   - Root cause: **mechanics** (fracture done as a visibility swap, particles without gravity).
2. **42.0-43.4 the plug hangs on nothing, then the "plug" that falls is unreadable**:
   - After the bulb is gone, the brass cap stays seated for **1.3 s** with nothing holding it, which contradicts the line "it holds a plug shut" told 20 s earlier.
   - When it finally drops (43.2-43.7) the cap tumbles out of focus and a separate **white washer with a hole** (reads as a donut or tape roll) falls through the frame.
   - Z's tumbling gold cap is the most readable shot in its video.
   - Root cause: **mechanics + staging** (the water pressure should eject the cap the instant the bulb fails; the falling part needs focus and a clear shape).
3. **43.4-44.3 the water jet is a frosted, blocky, translucent rod** that reads as an ice or glass pillar, not as a pressurised jet. Low-sample noise is visible inside it. Root cause: **asset/FX + render**.
4. **44.4-45.9 "Water hits this toothed disc": the toothed disc is never visible**:
   - The deflector sits cropped at the bottom edge (44.0-44.3).
   - From 44.5 to 45.4 the whole frame fills with huge out-of-focus grey petals (water sheets in front of the lens).
   - The noun being spoken is literally blurred out. The script names the deflector as a gap we own (Z never shows it), and it is lost.
   - Root cause: **camera/staging** (PLAYBOOK rule 11: focus on the noun being spoken; hold the consequence for 1.5 s or more).
5. **45.9-47.5 "rains down on the fire"**:
   - Seen from above, the spray reads as straight vertical rain streaks, not an umbrella pattern from a head.
   - The pan flame is hidden by grey smoke, so the fire going out is never seen.
   - The payoff consequence is not visible. Root cause: **staging/FX**.
6. **47.7-51.8 "Only the heads that get hot open. In most fires it's just one": no other sprinkler heads exist in the shot** (strip_pull.jpg):
   - The camera pulls back to a blank white drop ceiling with one tiny head.
   - The spray fades out by ~50 s, so at "it's just one" nothing is visibly open and nothing is visibly closed.
   - The video's key myth-flip (counter to the 12-18 s myth) is asserted, not shown. Z shows sealed neighbours plus a close-up of a neighbour's intact bulb.
   - Root cause: **staging** (missing neighbour heads in the world; no intact-bulb proof shot).
7. **52.5-63.0 tower segment is low-fidelity and too dark**:
   - Box towers with random white dot windows and an untextured slab facade.
   - The "fire" behind the windows is a flat orange cloud-noise texture with billboard flames; median value is 0.138 against Z's 0.526.
   - At "ten of these little bulbs stopped it" (61.1-62.7) no bulb is shown: only spray streaks inside windows and flames still licking up the facade of the "stopped" floor.
   - It reads as a placeholder next to the photoreal kitchen and head, and the climax claim has no picture.
   - Root cause: **asset** (procedural city instead of a real building asset) **+ grade + staging**.
8. **30.0-32.5 "As the fire heats the ceiling"**:
   - The heat is an orange-tinted smoke volume mixed with black smoke. There is no shimmer or plume spreading along the ceiling to this one head, which the script promises.
   - At 32.5 the head is lost in orange fog. The viewer cannot see heat as distinct from smoke.
   - This also muddles the earlier point that smoke must NOT trigger it (12-17 s). Root cause: **staging/FX**.
9. **0.0-4.2 frame 0 has no stakes**:
   - A sprinkler head sits in the top third; the bottom two-thirds is a blurred grey wall. The fire the script calls for ("below, out of focus, a pan just catching fire") is not visible until ~5 s.
   - Z's frame 0 has flames in shot. Root cause: **staging**.
10. **5.0-9.0 the pan fire is small and buried under heavy smoke**:
    - The fire is a wisp of flame in a pan, while the smoke covers about 70 % of the frame.
    - "If you want to stop a fire" is said over mostly smoke, and the fire never reads as a threat (compare Z's large bright flames).
    - Root cause: **staging/FX balance**.
11. **12.0-18.4 the myth is under-built**:
    - "Every ceiling" shows one red pipe with 2-3 drops behind a dark-grey "transparent" ceiling, which reads as a dark ceiling, not an x-ray.
    - "Floods the whole building" is one bare pipe end spraying, plus a flat water plane that rises to counter height in ~0.6 s (16.2-16.8).
    - At 18.0 the spray still runs while the water drains, then the black smoke stays during the "rewind".
    - Root cause: **staging/mechanics**.
12. **13.5-18.4 versus 5-9 / 31 s: the fire source keeps changing**:
    - The fire starts on a pan, the myth beat switches to a smoking toaster, and the heat beat returns to the burning pan.
    - A first-time viewer may think these are different fires. Root cause: **staging/continuity**.
13. **26.5-36.0 a horizontal seam line crosses the bulb** at ~55 % of its height in every macro (most visible at 27.0, 33.5-36.0). It looks like a modelling join on the hero object at its largest on screen. Root cause: **asset**.
14. **27.0-35.5 the bubble reads as a solid pearl**: it is opaque pinkish-white with a hard specular dot, and you cannot see a glass wall or a gap between glass and liquid. You can tell it is "a ball", but not that it is air in liquid inside glass. Root cause: **asset/material**.
15. **36.5-41.5 the 68 °C card**:
    - It is placed over the frame arm, and as the camera moves it drifts off the right edge ("68°" -> "6(" at 39.5-41.4).
    - At 41.4 -> 41.5 it pops from full size to a tiny chip, then vanishes.
    - The key number is cropped while it is being said. Root cause: **staging/captions-layout**.
16. **39.5-41.8 the cracks are thick white "stained-glass" lines with a white halo glow**. It is legible but cartoon-overlay-like compared with the realistic head (Z uses fine cracks). Root cause: **asset/FX (minor)**.
17. **22.5-25.5 cutaway material and geometry**:
    - The water is an opaque light-blue solid and the plug is not colour-separated.
    - The load screw becomes a copper tube that does not match the chrome exterior model at 21-22 s.
    - The viewer has to work to find "the plug". Root cause: **asset/staging**.
18. **63.5-65.5 the loop opening is cold grey** (sat 0.066) before it warms to match frame 0 by ~67 s. The world also changes: the ceiling is smooth plaster at 0-4 s and 66-69 s, but a tile grid at 9-51 s. Root cause: **grade/world continuity (minor)**.

## What works (keep)
- The hero head asset and its macro DOF at 20.5-22 s and 26-29 s are at or near Z's quality.
- The shrinking bubble (33.5-38 s) is a real visual idea Z lacks.
- The cutaway with force arrows (23-25.5 s) is clearer on *why the plug stays shut* than any reference.
- The kitchen is built from real assets and is consistently lit.
- The loop end frame matches frame 0.

## The 3 changes that would raise the score most
1. **Rebuild 41.8-47.5 as one physically driven event, held in focus.**
   - The bulb fractures into real glass shards plus falling red liquid under gravity, and the bulb's failure instantly releases the cap.
   - The cap is ejected by a real water slug and tumbles in focus, as one recognisable brass cap.
   - The camera then settles for 1.5 s or more, sharp, on the deflector with water fanning off its teeth, and only after that pulls down to the pan flame visibly going out.
   - Fixes defects 1-5.
2. **Put neighbour heads in the world and prove "just one".**
   - Add 3-6 identical heads on a visible grid in the kitchen/office ceiling from the start.
   - At 47.7-51.8 one head sprays while the others stay dry, with a push-in to a neighbour's intact bulb (bubble still there).
   - Use the same heads to make the heat beat legible: shimmer travelling along the ceiling to the nearest head only.
   - Fixes defects 6, 8 and part of 11.
3. **Replace the procedural tower with a real building asset at a readable exposure (value 0.35 or more), and show the bulbs.**
   - Use a real high-rise model with lit interiors and proper volumetric fire; do not use noise planes.
   - At "ten of these little bulbs" cut inside the 30th floor: a row of heads bursting in sequence, spray, and the flame front stopping at that line.
   - Fixes defect 7, which is 10.5 s (15 %) of runtime at 3/10.

VERDICT: REWORK
