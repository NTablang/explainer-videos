# Timing a footstep on a moving camera

A 30-second hotel short used a single moving camera. At 7.8 seconds, a guest steps onto a scale. The foot, floor and platform all move through the frame. Which moment should the sound designer use?

The first detector looked for the largest change in brightness or pixel motion near a planned action and the largest rise in the effects track. It flagged three of nine checked cues. Stepping through the footage and measuring the animated meshes showed why.

| Action | Peak image change | Observed event | Sound onset | How I checked |
|---|---:|---:|---:|---|
| Shirt lands | 21 | 25 | 25.3 | Closest approach to the floor before the bounce, with 10 mm clearance |
| First foot plants | 208 | 213 | 212.8 | Sole within 1 mm of the scale pad |
| Second foot loads the scale | 240 | 236 | 235.9 | First downward movement of the pad |

Frames start at 1 at 30 fps. The audio detector uses 10 ms hops. Once the three events were checked, all nine cues were within two frames. This was a spot check. A loud nearby sound can still fool the detector, and a cue list alone cannot establish whether the right material is audible.

The [Foley workflow](../../skills/foley/SKILL.md) now retains the raw result and the observed frame with supporting evidence. The [integration tests](../../skills/foley/tests/test_foley.py) generate small audio and video fixtures locally so the checks can run without the production footage.

## Moving the props changed the shot

I sampled 50 Shorts from a saved view ranking to compare camera movement and background detail. Each frame was scaled to 216 × 384. The analysis used rows 73–245 to avoid both caption bands. Travel includes both camera and subject motion. The [measurements](fidelity/band_metrics.csv) use the same title IDs as the [source list](fidelity/sources.csv).

| Measure | First US cut | Final cut |
|---|---:|---:|
| Median travel from cup to bill, 23.5–24.0 s | 25.04% | 4.37% |
| Whole-cut 90th percentile travel | 8.36% | 11.05% |
| Tracked intervals out of 299 | 284 | 294 |
| Strong edges at the sides in indoor acting shots | 21.03% | 15.50% |

Travel is the typical displacement of tracked features over 100 ms as a percentage of frame width. Moving the bill beside the coffee cup let both fit in one shot. That [specific transition](fidelity/band_scenes.csv) became easier to follow, even though the fastest moves across the entire cut grew faster. [Indoor comparisons](fidelity/band_groups.csv) cover selected windows, with seven reference sequences drawn from five videos. None of these measurements establishes audience retention.

## What went back into the tools

- The director checks the first readable frame of an important label and both ends of each caption. The year in the closing shot covered the actor’s mouth as the camera rose. Clearing that card six frames earlier fixed it without another 3D render.
- The mixer separates actor reactions from object sounds. Trimming sixteen reactions to three made the opening less busy. Matching levels locally kept the remaining three from getting louder.
- The [asset catalog](../../assets/library/LIBRARY.md) keeps the guest rig with a preview, reference image and measurements. For a character whose silhouette changes, preserving the size of buttons and cuffs required a separately fitted garment.
