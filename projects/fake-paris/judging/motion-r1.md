# Judge report: MOTION, CAMERA & CADENCE (round 1)
Candidate: `renders/fakeparis-v1.mp4` (37.67 s, 1080x1920, 30 fps, 1130 frames)
Judge temp dir with all evidence: `/tmp/fpjudge_motion/`
- `motion.csv`: per-frame global motion from the same `motion.py` used for refs/data
- `scene.tsv`: per-frame ffmpeg scene score
- `sheet_01.jpg`, `sheet_02.jpg`: 2 fps contact sheets
- `s_*.jpg`: 10 fps strips around every action; 30 fps strips at the transitions (`s_cut`, `s_flash2`, `s_eng_in`, `s_tower_in`)
- `s_train_crop.jpg`: a 5 fps crop of the track
- `r_*.jpg`: Horse reference strips
- `board_ref_vs_ours.jpg`: Horse reference LEFT | ours RIGHT, matched by beat

## Measurements (ours vs references)
All reference numbers come from `refs/data/<id>/motion.csv`, recomputed with the same thresholds.

| metric | ours | refs | verdict |
|---|---|---|---|
| Hard cuts (scene > 0.3) | 1, at **19.27 s** (0.67). It is not a time or place jump | Horse 2 (both time jumps); core-6 median 0.5 | defect |
| First visual change (frame diff > 2) | **1.2 s** | genre median 0.1 s; Horse frame 1 diff = 11.5 | defect |
| Camera still (pan < 0.05 %/f) | 28.4 % | Horse 26.0, Ninja 10.0, Blank 5.5, Tootsie 10.8 | borderline |
| Camera fully still (pan and zoom) | **16.5 %** | 0.2–8.9 % (Horse 8.9) | 2–80x more static |
| Longest fully-still run | **1.2 s**. Four runs of 0.6 s or more: 0.0–1.2, 1.23–1.83, 2.27–3.37, 25.8–26.97 | Horse max 0.53 s; Ninja, Blank and Tootsie at most 0.1 s | defect |
| In-frame subject motion (median residual after camera motion) | **0.40** | median of the 7 refs 0.91 (0.38–2.26). Horse 1.00, Tootsie 1.22, Ninja 0.73 | among the lowest. The dark grade explains part of this, but not all of it |
| Median frame diff | 4.09 | Horse 8.20, Ninja 6.56 (refs 1.85–16.1) | low activity |
| Glitch frames | 19.27 (single beige flash frame plus ghosted, smeared frames 19.30–19.43); **34.37–34.47** (camera passes through a building: back-faces, then 2 near-black frames, luma 0.10) | none | defect |
| Snap arrivals (pan spike > 3x neighbours) | 12.73 s (5 %/f, onto the engineer); 33.27–33.30 s (17–30 %/f, onto the tower base) | — | crude |

Event sync (from region-luma ramps):
- Paris blackout 7.9–8.6 s, on "dark" (7.76): good.
- Canvas wipes in 16.0–16.4 s, on "canvas" (16.0): good. The roofs brighten 17.0–18.3 s.
- Decoy dims 24.3–25.0 s, on "dimmed" (24.4): good. It then **re-brightens 27.0–28.0 s** on "But it was only ready".
- Decoy switch-off 29.9–30.5 s, on "bomber/ever": good timing.
- Eiffel bulbs come on in one step at 34.0 s, on "lit" (33.76): good.

## Scores (1–10 vs the references; 10 = indistinguishable from the best reference)
| sub-criterion | score |
|---|---|
| Camera life (frame 0 moving, never parked) | 4 |
| Continuity of the single camera and world (hand-offs, no cuts or glitches) | 5 |
| Subject action in frame (things move, not only the camera) | 3 |
| Shot scale and framing (hero readable at phone size, clear of captions) | 3 |
| Actions landing on their stressed words | 7 |
| Mechanism shown as motion (stepping train, dimming, switch-off, bulbs) | 5 |
| Cadence (something new every ~1–2 s, no dead air) | 4 |
| Consequence holds ≥ 1.5 s in focus, and the payoff move | 5 |
| **Overall** | **4.5** |

## Defects (timestamp · what · why it matters · root-cause class)
1. **0.0–3.9 s: a parked opening.** The camera is locked (still runs of 1.2 s, 0.6 s and 1.1 s), the bomber hangs motionless in frame, and the ground does not scroll. The first visual change is at 1.2 s against a genre median of 0.1 s. The Horse opens with a continuous push into the horse that reveals the soldiers by 1.4 s. A scroller sees a still image during the 0.5 s stop window. *Class: camera, staging.*
2. **0.0–3.9 s: the "IN 1918 / FRANCE STARTED…" caption sits on the bomber fuselage.** The hero is framed in the caption band (y ≈ 75–80 %). *Class: camera framing.*
3. **4.0–4.6 s: the bomber banks out of frame and never returns as an actor.** During "pilots still hunted for lights left on" (8.6–10.9) and "only ready after the last raid" (27.1–29.7) no plane is on screen. The hunter and the "last raid" are told, not shown. Script v3 line 7 intends the last bomber flying off into cloud. Instead we get a tilt up to an empty sky, almost static from 28.6 to 29.7. *Class: staging.*
4. **8.6–10.9 s: dead air.** A slow push over the dark city with no event, and no "lights left on" appear. The brightest thing is a white moon glint on the river, which reads as a searchlight rather than a stray window light. *Class: staging, mechanics.*
5. **12.73 s: the snap onto the engineer.** A 5 %/frame pan spike plus a zoom jump dives through truss geometry. *Class: camera.* **12.7–14.0 s: the engineer is a frozen statue**: same pointing pose for 1.3 s, no workers, no lamp switched on, during "started faking them". The reference characters move in every frame. *Class: mechanics (no animation).*
6. **14.0–14.8 s: a lateral whip, then a stray glowing orb that floats through frame (14.5–14.7 s).** It reads as an artefact. **14.8–15.9 s: a near-static wide of unlit trusses** during "Fake factory roofs". *Class: camera, staging.*
7. **16.4–18.9 s: a 2.5 s slow drift over roofs that are already lit.** Nothing changes after the canvas appears. The lamps "underneath" are never seen switching on, because canvas and glow arrive as one wipe. *Class: mechanics, cadence.*
8. **19.27 s: a hard cut with a one-frame beige flash, then ghosted, double-exposed frames to 19.43.** Scene score 0.67; pan 38 %/f; zoom estimator +0.345. This is the single worst motion artefact: on a phone it reads as a render glitch on the word "train". The hand-off is not on a shared pose. *Class: camera (transition construction).*
9. **19.5–21.0 s: a ground-level view along a fully lit line of lamps with red and green markers.** It reads as an airport runway, and the camera is nearly parked (pan 0.10/f at 21 s). The "patch of light" is not distinguishable from the track. *Class: camera, staging.*
10. **21.2–23.6 s: the "train" is a thin bright bar, roughly 3–5 px wide at phone size.** It glides away from the camera rather than "stepping", in an extreme wide shot. The core mechanism is legible only on a frame-by-frame crop (`s_train_crop.jpg`). *Class: camera (shot scale), mechanics.*
11. **25.8–27.0 s: a fully parked camera for 1.17 s** on a dim, low-contrast wide. *Class: camera, cadence.*
12. **27.0–28.0 s: the decoy lights brighten again (p98 0.50 → 0.66) right after "dimmed".** The viewer sees the lights come back on during "But it was only ready", which contradicts the dim beat and confuses the story. *Class: mechanics, staging.*
13. **30.4–30.9 s: the switch-off happens almost all at once, not row by row,** and the dark consequence is held only ~0.7 s before the whip at 31.6. The rule is ≥ 1.5 s. *Class: timing, mechanics.*
14. **31.6–33.0 s: a long whip plus heavy radial zoom-blur.** The lit city turns to beige streaks for ~1.4 s and a moon-glint flash crosses it at 32.7. Little is readable for 1.4 s. *Class: camera.*
15. **33.27–33.30 s: a snap arrival under the tower (pan 17–30 %/f).** **33.3–33.9 s: "the same man" is on screen 0.6 s, small, and covered by the "THE SAME MAN" caption.** The callback to the engineer, which is the emotional payoff, does not land. *Class: camera framing, timing.*
16. **34.37–34.47 s: the camera passes through a building.** Back-faces appear, then 2 near-black frames (luma 0.10) inside a whip on "the real Paris". *Class: camera (collision).*
17. **34.0–35.0 s:** the lit tower is held close for only ~1 s, with the glitch in the middle. **35.0–36.3 s:** the pull-back shrinks the tower to a few pixels *while* "quarter million bulbs" is spoken. The consequence is smallest on its own noun. The bulbs also switch on in one step instead of cascading up the tower. *Class: camera, timing, mechanics.*
18. **Overall shot scale:** 80 %+ of the runtime is in extreme wide aerials with the subject under ~15 % of the frame (`board_ref_vs_ours.jpg`). The Horse lives in medium and close shots with characters filling the frame. At phone size our night world reads as a map, not a place. *Class: camera.*
19. **Staging and logic (noted for the coordinator):** frame 0 shows bombers flying over the fully lit decoy, but the payoff is "No bomber ever saw it". A first-time viewer is shown the opposite of the ending. *Class: script, staging.*

## What already works
- Transitions are mostly whips inside one world. Apart from 19.27 there is no hard cut, which matches the reference grammar.
- Every light action lands on its stressed word: dark, canvas, dimmed, saw, lit.
- The pacing is one sentence per picture (~4.2 s per beat).
- The final pull-back to an aerial gives a spatial payoff.

## The 3 changes that would raise the score most
1. **Re-stage the camera around a moving hero at closer scale.** Make it a real chase on a bomber that moves from frame 0 (ground scrolling, props turning). Bring the bomber back as the hunter (8.6–11 s) and as the last raider leaving (27–29.7 s). Frame heroes (bomber, train, engineer, lit tower) at 25 % of frame width or more and above the caption band. This fixes defects 1–4, 10, 11, 15 and 18.
2. **Rebuild the three broken hand-offs as shared-pose whips.** These are 19.27 (flash cut and ghosting), 34.37 (clip through a building) and the snaps at 12.73 and 33.3. Also cut the 31.6–33.0 zoom-blur to ≤ 0.5 s. This fixes defects 5, 8, 14, 15 and 16.
3. **Give every beat in-frame action and hold each consequence ≥ 1.5 s:**
   - animate the engineer (gesture, plus workers or lamps switching on)
   - show the train-length lamp patch visibly *stepping* in a medium shot from above
   - keep the decoy dim (no re-brighten at 27 s)
   - switch off row by row and hold the dark decoy 1.5 s
   - cascade the Eiffel bulbs up the tower and hold them close ≥ 1.5 s before the pull-back

   This fixes defects 5, 7, 9, 10, 12, 13 and 17.

VERDICT: REWORK
