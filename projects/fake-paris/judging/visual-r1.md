# Judge report: VISUAL FIDELITY & OBJECT TRUTH (round 1)
Candidate: renders/fakeparis-v1.mp4 (37.67 s, 1080x1920, 30 fps). Judged 2026-12-10 by an independent judge (I did not see the build).
Primary bar: QlxA4p88dNc (Horse, night act 22.5-34.7 s), plus GEa29Di3dcE (Ninja, all-night) and jJZuwels7U0 (Cones, WWI planes).

## Evidence (all saved in /tmp/fpjudge_visual)
- 2 fps contact boards with timestamps: `cb_00..04.jpg` (ours), `hb_00..04.jpg` (Horse), `nb_00..01.jpg` (Ninja), `jb_00.jpg` (Cones).
- Half-res key frames + pairs: `k/f_*.jpg`, `k/p0..p8.jpg`. Full-res crops: `k/crop0.jpg` (frame 0), `k/crop74.jpg` (Paris pre-blackout), `k/crop100.jpg` ("lights left on"), `k/crop286.jpg` (last raid bomber), `k/crop336.jpg` (engineer at tower).
- 10 fps strips: `st_roof.jpg` (15.3-16.9), `st_train.jpg` (20.4-22.8), `st_off.jpg` (29.6-31.6), `st_bulbs.jpg` (33.6-35.2). 30 fps strip: `st_clip.jpg` (34.2-34.6).
- Beat-matched board, reference LEFT | ours RIGHT: `sbs_board.jpg` (hook, night city, warm practical, night readability, plane hero, ending).
- Colour measured with the same method as refs/tools/extra.py (4 fps, 135x240): `colour_v1.json`, script `tools/colour.py`.

## Measured night grade vs the REFS.md recipe
| window | mean luma | p5/p50/p95 | % < 0.1 | sat | highlight (top 3 %) | shadow (bottom 30 %) | warm / cool px % |
|---|---|---|---|---|---|---|---|
| L1 bomber + decoy + Paris 0-5.9 | 0.271 | 0.17/0.24/0.44 | 1.2 | 0.37 | **#979ca6 (grey-blue)** | #20303a | **0.1 / 96.3** |
| L2 Paris blackout 5.9-10.9 | 0.279 | 0.12/0.25/0.47 | 4.0 | 0.39 | #9ea4af (grey-blue) | #1a2a38 | 0.0 / 95.7 |
| L3 glide + engineer 10.9-14.3 | 0.253 | 0.02/0.25/0.43 | 9.6 | 0.42 | #a5a4a9 | #17232b | 1.3 / 80.0 |
| L4 roofs 14.3-18.9 | 0.266 | 0.03/0.24/**0.63** | 18.2 | 0.46 | **#ddcbbf (warm)** | #0d171c | 9.8 / 58.9 |
| L5 train 18.9-23.6 | 0.290 | 0.17/0.25/0.51 | 1.6 | 0.36 | #c8c4c3 (neutral) | #233344 | 1.3 / 88.3 |
| L6 dim 23.6-26.9 | 0.266 | 0.16/0.24/0.44 | 0.7 | 0.36 | #b5b1b3 | #1e2e36 | 0.9 / 89.5 |
| L7 last raid 26.9-29.4 | 0.307 | 0.18/0.26/0.54 | 0.4 | 0.38 | #b3b8c2 (sky) | #243547 | 0.2 / 88.7 |
| L8 lights out 29.4-31.8 | 0.282 | 0.16/0.24/0.46 | 0.8 | 0.37 | #acb2bd | #20303a | 0.1 / 92.0 |
| L9 Eiffel 31.8-37.67 | 0.304 | 0.11/0.27/**0.61** | 4.6 | 0.37 | #e2d7cb (warm-ish) | #182535 | 10.1 / 69.4 |
| **ALL** | 0.280 | 0.10/0.25/0.50 | 4.9 | 0.39 | #cac0b9 | #1b2a35 | **3.2 / 83.5** |
| Target (REFS.md) | 0.25-0.35 | p95 >= 0.6 | | 0.40-0.50 | warm ~#f0bf99 | navy/teal ~#142835 | cool:warm ~1.4:1 (refs 22-30 % warm) |

What this means: mean luma and shadow colour are on target, but **the two-colour light rig is missing**. In 7 of 9 beats the brightest pixels are the grey moonlit sky, not the practicals (warm pixels 0-1.3 %). Our cool:warm ratio is about 26:1, against the target of 1.4:1. The p95 reaches 0.6 only in the roof and Eiffel beats. The image reads as an overcast dusk, a uniform blue-grey wash, rather than night lit by lamps. The decoy lamps render white or neutral, not warm. The sky, especially at the horizon, is lighter than the ground in every aerial (for example 0-5 s and 22-31 s), so the eye goes to the empty sky and not to the lights.

## Scores (1-10 vs the references; 10 = indistinguishable from the best reference)
| sub-criterion | score | one-line reason |
|---|---|---|
| Asset fidelity & still-frame recognisability | 5 | Bomber (WWI biplane, crosses), engineer (bowler, coat, plans) and lit Eiffel Tower read well. Paris is a sugar-cube disc, the decoy is a dot grid, and the ground is a procedural "parquet" with polygon seams. |
| Object truth: is each mechanism SHOWN physically | 4 | Roof glow and lights-out read. "Lights left on" is a moon glint, the "train" looks like runway lights or a fuse, "a city trying to hide" never looks like a city, "never finished" isn't shown at all, and the last bomber is a 30 px speck. |
| Night grade & readability (REFS recipe) | 4 | Luma is in band but the image is monochrome blue-grey: no warm practicals as key light, p95 < 0.6 in 7/9 beats, and the sky is brighter than the subject. |
| Hero scale & framing (subject large, clear) | 4 | References fill the frame with the hero (horse, soldiers, guard, biplane). Ours spends about 60 % of runtime on wide aerials where the subject is under 15 % of the frame. |
| World/set quality & continuity | 4 | One continuous world is a real strength. But it is an infinite flat tiled plane: Paris ends in a hard-edged disc, there are no villages, hedges or trees, and the decoy site's ground reads as water. |
| Render cleanliness (glitches/artefacts) | 5 | The camera passes through a building at 34.33-34.47 s, emissive hexagon "lamp" orbs float in the air, the moon is cropped at frame 0, and a cluster of black specks sits by the bomber. |
| Characters / human presence | 3 | References have characters acting in nearly every beat. Ours has only the engineer, twice, pointing at nothing, and none of the workers or lamps the script promises. |

**Overall visual: 4/10.**

## Defects (timestamp · what's wrong · why it matters to a viewer · root cause)
1. **0.0-5.5 s, frame 0** · Paris (left) is the brightest, most legible object: a white-beige disc with a tower. The decoy (right) is a smaller, fainter grid of white dots and beige rectangles that reads as an airfield. Nothing shows that the dot grid is "a second Paris" or that real Paris is dark. · The hook's whole claim ("a second Paris… hit the wrong one") is unreadable with sound off. The viewer sees two blobs on a grey plain. · staging / grade
2. **0.0 s** · A cluster of black specks (about 20) sits at ground level left of the bomber's lower wing, and the moon is cut in half by the top-left frame corner. · They look like dirt or render noise in the first 0.5 s, when the viewer decides whether to stay. · asset / camera
3. **0-12 s, 19-31 s (all aerials)** · The ground is a repeating striped "parquet" texture with straight polygon seams, there are no hedges, trees, roads or villages, and the horizon is the hard edge of a flat plane. · It reads as a video-game placeholder, not 1918 France. The references never show a void. · asset
4. **7.3-8.2 s, "Paris went dark"** · Before the blackout, Paris is only a beige tint with no visible window or street lights (`k/crop74.jpg`). The blackout is a hue shift from beige to blue-white. Region luma falls only about 0.34 to 0.24, and afterwards the moonlit white roofs are as bright as the fields. · The viewer doesn't see lights go out. They see a city change colour, so "went dark" is told, not shown. · mechanics / grade
5. **9.5-10.9 s, "pilots still hunted for lights left on"** · The only bright point is a specular moon glint on the Seine next to the tower (`k/crop100.jpg`). There are no stray lit windows or street lamps the pilot could aim at. · The key "why" of the story (lights are what bombers navigate by) has no picture. The glare looks like a reflection or a glitch. · staging / grade
6. **11.0-12.3 s** · The glide to the decoy is a blur over a featureless plane, with a pale rectangle on the ground. · There is no sense of "20 km away" and no landmark. · staging
7. **12.5-13.8 s, engineer** · The engineer is recognisable, but he stands alone on what reads as a wooden pier over dark water, pointing at nothing. The script promises "directing workers' lamps": there are no workers (the facts say mostly women) and no lamps being placed. A white emissive hexagon floats in the air at left. · There is no action, so the viewer can't connect "engineer" with "faking lights". The hexagon looks like a bug. · staging / asset
8. **14.0-15.9 s, unlit roofs** · Dark-blue tilted roof panels on steel-look trusses read as **solar-panel arrays or greenhouses**, not 1918 timber trusses with canvas. · Object truth: the "fake factory roof" object is misread before it lights. · asset / material
9. **15.9-18.8 s, roofs glow** · The glow is the strongest beat (the only warm key light, p95 0.63), but the canvas reads lit from the front and top. The camera never shows the underside, the lamps beneath lighting the canvas, or light passing through it. The "dirty" grime is faint at phone size, and the ground below looks like water (soft light pools on flat teal). · "Glowing from underneath like dirty glass" is the one physical trick in the script. It reads as "beige roofs, lit", not as translucent canvas lit from below. · camera / staging / material
10. **18.9-19.4 s, "A train"** · The frame is a smear of white dashes and a blurred band (`k/f_19.2.jpg`). Nothing is identifiable. · The noun "train" lands on an unreadable image. · camera
11. **19.5-21.4 s** · The "train" is a dashed row of white lamps on bare ground at the horizon, which looks exactly like runway edge lights. · The viewer thinks "airport". · staging / asset
12. **21.5-23.5 s** · The moving lit segment on a black line with red and green signals is the clearest train beat. But the "track" is a thin black line with dots (no canvas-strip rails), and the segment glides rather than steps in carriage-spaced pools. · The mechanism half-reads ("a light moves along a line"), but "a train made of light" needs carriage-length windows or pools and rails. · asset / mechanics
13. **23.6-26.9 s, "like a city trying to hide"** · The decoy is a sparse orthogonal grid of white dots with a few pink rectangles on empty fields. There are no dark building masses, no station shed, no rooftops between the streets. The dimming is a modest thinning of the dots. · It never looks like a city, so "a city trying to hide" has no visual referent. This is the reveal beat (about 65 % of runtime) and it's the weakest image. · asset / staging
14. **26.9-29.4 s, "only ready after the last raid"** · The last bomber is a speck of about 30x10 px at full res (`k/crop286.jpg`), lost in a cloud. Below, the decoy is fully lit, which looks finished and working. · The irony (ready too late, the sky already empty) needs a large bomber clearly leaving, or an empty sky over a decoy that is just switching on. Compare the Cones reference: its biplane fills about 60 % of the frame (`sbs_board.jpg`). · camera / staging
15. **30.4-31.5 s, lights out** · The lights-out reads (dots fade, roofs go from pink to blue). But the switched-off roofs turn into **light-blue rectangles** (solar panels or swimming pools) instead of going dark. · Off should look darker than on. Here the turned-off roofs stay visible and change colour. · material / grade
16. **32.0-33.3 s** · The "7 years later" zoom shows the Paris disc again with the moon. It's fine as a transition, but Paris is still a hard-edged pancake on an empty plain. · Minor. Same asset root cause as defect 3. · asset
17. **33.5-34.0 s** · The engineer is small (about 10 % of the frame height) at the tower foot, and an emissive orb floats on the tower's leg. At 33.9-34.2 s he smears into a blur and shrinks to a dark speck as the bulbs climb. · "The same man" is the payoff link, so he must be held readable for at least 1.5 s while the tower lights. The orb reads as a moon or glitch. · camera / asset
18. **34.33-34.47 s** · **The camera passes through a building**: a beige wall slab, then 2 frames of dark interior (frame mean luma drops 0.28 to 0.10, `st_clip.jpg`). · It's a visible render glitch on the payoff word "real Paris". · camera
19. **34.5-37.67 s, ending** · The lit Eiffel Tower is the best asset in the film (warm, dense bulbs, clear silhouette). But the final aerial is a field of identical white boxes with lit windows, a very wide Seine that looks like a lake, a moon, and a flat horizon plane. The final frame doesn't echo frame 0 (no bomber; last/median diff 1.15, so it is not a visual loop). · The payoff image is strong close up and toy-like wide. · asset / staging

## What works (keep)
- One continuous world and camera, with a clear story order (bomber, Paris, decoy, roofs, train, off, tower).
- The bomber asset at frame 0 reads instantly as a WWI German biplane bomber.
- The engineer asset is distinctive and the same costume both times.
- The roof light-up at 15.9-16.4 s, and the Eiffel bulbs climbing the tower at 33.8-34.5 s, are real "something changed" moments with warm light.
- The low train shot at 21.5-23 s does show a lit segment travelling along a line with signal lamps.

## The 3 changes that would raise the score most
1. **Rebuild the night as the REFS two-colour rig.** Make every practical warm (about #f0bf99): decoy lamps, train pools, Paris windows and street lamps. Drop the sky and ground ambient, and darken the upper sky to navy, so the practicals are the p95 (>= 0.6) and warm pixels reach 20 % or more. Kill the moon glint on the Seine. Give pre-blackout Paris visible point lights that go out block by block (and keep a few stray ones for "lights left on"). Switched-off roofs must go dark, not light blue.
2. **Stage each mechanism close and with people, hero filling 40 % or more of the frame.** Show workers placing lamps around the engineer. Put the camera under the canvas to see the lamps light it from below, then rise above. Show the train as carriage-spaced light pools on canvas-strip rails, stepping. Make the decoy read as a district (dark building masses, a station shed, streets) before dimming it. For "only ready after the last raid", show a large bomber turning away over an unfinished or just-lighting decoy (scaffolds, unlit sections). Hold the engineer for at least 1.5 s while the tower lights.
3. **Replace the placeholder world and fix the glitches.** Use real farmland with hedgerows, trees, roads and villages. Add suburbs that feather Paris's edge. Give the decoy site earth ground (not teal "water"). Remove the floating hexagon and orb emissives and the black speck cluster at 0 s. Frame the moon properly. Fix the camera passing through the building at 34.33-34.47 s.

VERDICT: REWORK
