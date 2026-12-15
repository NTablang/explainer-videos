# Judge report: MOTION, CAMERA & CADENCE (round 2)
- **Candidate:** `renders/fakeparis-v2.mp4` (1139 frames at 30 fps = 37.97 s, 1080x1920).
- **Judged:** 4:29am, 2026-12-10, by an independent judge. I did not read the preview judge's motion scores before measuring.
- **Evidence:** everything is in `/tmp/fpjudge_motion_r2/`:
  - `motion.csv`: motion.py on v2. This is the same tool as `refs/data/*/motion.csv`.
  - `scene.tsv`: the ffmpeg scene score for every frame.
  - `stats.py` and `tl.py`: stillness, residual, spikes, and a breakdown per line.
  - `sheet_01.jpg` and `sheet_02.jpg`: 2 fps contact sheets.
  - `s_*.jpg`: 10 fps strips at every action.
  - `s30_*.jpg`: 30 fps strips at every transition.
  - `s_train_crop.jpg` and `s_train30.jpg`: crops of the train.
  - `traincent.py` and `trainshift.py`: test whether the train steps.
  - `warm.py`: the warm-pixel timeline for the dim and switch-off beats.
  - `r_horse_1fps.jpg`: the Horse reference at 1 fps.

## Measurements
All numbers below were recomputed with the same thresholds for v1, v2 and every ref:
- **Still:** pan below 0.05 % per frame.
- **Fully still:** still, plus |log zoom| below 0.0005 and roll below 0.02°.

| metric | v1 | **v2** | Horse | refs (7) |
|---|---|---|---|---|
| Camera still (pan) | 28.3 % | **11.1 %** | 25.9 % | 5.4–30.7 % |
| Camera fully still | 6.0 % | **1.8 %** | 7.7 % | 0.0–7.7 % |
| Longest fully-still run | 1.10 s | **0.30 s** (31.6 s) | 0.50 s | 0–0.50 s |
| First visual change | frame 36 | **frame 1** | frame 1 | frame 1 |
| In-frame residual (median) | 0.40 | **1.03** | 1.00 | 0.38–2.26 (median 0.91) |
| Median frame diff | 4.09 | **8.42** | 8.20 | 1.85–16.1 |
| Hard cuts (scene > 0.3) | 1 (19.27 glitch) | **0.** The one 0.39 spike at 15.93 is the intended lamps-on event | 2 (time jumps) | 0–4 |
| Single-frame flash or black glitches | 19.27, 34.37–34.47 | **none.** The darkest frame has luma 18 at 15.77, an intended dark interior | none | none |
| Act activity, residual / diff | – | **0–19.4 s: 1.49 / 11.9. 19.4–31.9 s (decoy act): 0.35 / 3.0.** 31.9–38 s: 1.00 / 14.1 | Day 1.11 / 8.8. **Night act 0.95 / 8.0** | – |
| Near-frozen runs (diff < 3, ≥ 0.5 s) | – | **25.27 (0.5 s), 28.17 (0.87 s), 29.70 (0.5 s), 30.23 (1.67 s)** | 1 run (17.5 s, 0.53 s) | – |

**By line (residual / diff / % of frames with pan still):**

| line | time | residual | diff | pan still |
|---|---|---|---|---|
| L1 | 0–6.5 | 1.13 | 11.0 | 4 % |
| L2 | 6.5–11.2 | 1.83 | 15.6 | 0 % |
| L3 | 11.2–14.8 | 1.42 | 6.2 | 7 % |
| L4 | 14.8–19.4 | 1.66 | 8.9 | 0 % |
| L5 | 19.5–23.9 | **0.34** | **3.4** | 0 % |
| L6 | 24–27 | **0.57** | **3.1** | **40 %** |
| L7 | 27–29.4 | **0.32** | 5.3 | 22 % |
| L8 | 29.5–31.1 | **0.26** | **2.5** | **67 %** |
| L9 | 31.2–38 | 0.89 | 12.4 | 12 % |

In short, the whole film now matches the refs' camera life, but the 12.5 s decoy act (33 % of the runtime) runs at about one third of the Horse night act's in-frame activity.

**Event sync against `vo_v2.words.json` (from luma, warm and strip evidence):**

| word (time) | what happens | verdict |
|---|---|---|
| "dark" (8.08) | A blackout wave crosses the city, 7.9–8.5 | ✓ |
| "hunted" (9.52) | The bomber has already left frame at 9.4 | ✗ |
| "engineer" (12.96) | Arrival at 12.93–13.0 | ✓ |
| "roofs" / "canvas" (15.68 / 16.32) | Lamps on at 15.93 | ✓ (0.4 s before "canvas") |
| "glowing" (17.04) | The camera rises above the glowing roofs, 16.8–18.5 | ✓ |
| "train" (19.6) | The train is on screen at 19.43 | ✓ |
| "stepping" (21.04) | No stepping (see defect N3) | ✗ |
| "dimmed" (24.64) | Warm pixels fall from 5.3 % to 2.5 % over 24.7–25.3 and stay down; no re-brighten | ✓ |
| "raid" (28.8) | The bomber leaves into cloud, 29.0–29.3 | ✓ |
| "bomber ever" (29.68–30.48) | Switch-off: warm pixels fall from 2.8 % to 0 over 29.9–30.4, in three groups (far roofs, near roofs, train) | ✓ |
| "same man" (32.48–33.04) | The man is readable only from 33.0 | ✗ late |
| "lit" (33.04) | The bulbs cascade up from the base, 33.07–33.33 | ✓ |
| "bulbs" (35.92) | The full lit tower is centred | ✓ |
| "Eiffel Tower" (36.48–37.49) | The tower shrinks to a blurred sliver | ✗ |

## Status of each round-1 motion defect
| # | r1 defect | status | evidence |
|---|---|---|---|
| 1 | Parked opening, first change at 1.2 s | **FIXED** | The first change is at frame 1, and there is a push-in from frame 0 (zoom +0.3–0.4 % per frame). A big swing around the bomber at 2.0–3.4 s gives diff 31–33. Residual: 0–2 s is still the calmest part of L1 (pan 0.07–0.09), and the bomber is fairly small (`s_open.jpg`). |
| 2 | Caption on the bomber fuselage | **FIXED** | The bomber sits at y ≈ 0.35–0.65 and the captions at 0.77 (`sheet_01`). |
| 3 | Bomber never returns as an actor | **PARTLY** | It is on screen at 6.5–9.4 and is a big pass plus chase at 27.1–29.3, which is the "last raid" (`s_raid.jpg`). It still leaves frame at 9.4, during "still hunted for lights left on". |
| 4 | Dead air at 8.6–10.9 | **PARTLY** | The blackout wave at 7.9–8.5 is good. Then 9.4–11.2 (1.8 s) is a slow drift over a dark city. The "lights left on" are pinpricks (`s_blackout.jpg`). |
| 5 | Snap onto the engineer; the engineer a statue | **PARTLY** | The engineer is now animated, with workers carrying lamps (13.0–14.7, `s_eng_roofs.jpg`). The arrival is still a 0.1 s dive: pan 7.6 % per frame at 12.80, and the zoom estimator reads 1.59x in one frame at 12.93. It reads as a whip-in, not a glitch. |
| 6 | Whip, stray orb, static truss wide | **FIXED** | There is no orb. 14.9–15.9 is a slow move under dark trusses that sets up the lamps-on. |
| 7 | 2.5 s drift over roofs already lit | **FIXED** | Dark interior, then lamps on at 15.93, then a rise through the roof to above the glowing roofs, 16.7–17.0. This is the best mechanism beat in the film. |
| 8 | Hard cut with a beige flash and ghosting at 19.27 | **FIXED** | It is now a dive with streaks, 18.7–19.4. Scene max is 0.10, with no flash frame and no luma spike (`s_l4l5.jpg`). |
| 9 | Runway lights, camera parked | **FIXED** | A carriage-pooled light train runs among sheds, and the camera keeps moving (pan 0.5–0.9 % per frame). |
| 10 | Train a 3–5 px bar that glides | **PARTLY** | The scale is fixed: the train is about 60 % of the frame diagonal. It still does not step (see N3). |
| 11 | Parked camera 25.8–27.0 | **PARTLY** | It is never fully still, but 25.0–26.5 is pan 0.02–0.06 plus a slow pull-out, on a dim extreme wide. The diff < 3 runs are at 25.27 and 26.0. |
| 12 | Decoy re-brightens at 27 s | **FIXED** | Warm pixels stay at 2.2–2.6 % from 25.3 to 26.7, with no rise (`warm.py`). |
| 13 | Switch-off all at once; dark held about 0.7 s | **PARTLY** | It now runs in three groups (far roofs, then near roofs, then train) over 29.9–30.4 (`s_off.jpg`). That is still a 0.5 s event in an extreme wide. The dark hold is 30.4–31.55, or **1.15 s**, against a target of 1.5 s or more. |
| 14 | 1.4 s long whip plus zoom blur | **PARTLY** | The heavy radial blur now lasts about 0.25 s (32.5–32.73). But 31.9–32.5 is 0.6 s of motion-smeared fields and empty sky, and 32.73–32.93 is a tilted grey slab with figures that disorients. That leaves about **1.0 s with nothing readable**, on "Seven years later, the same" (`s_whip_tower.jpg`). |
| 15 | Snap under the tower; "same man" on screen 0.6 s | **PARTLY** | There is no snap. The engineer is readable 33.0–34.45 (about 1.45 s) and gestures at the tower, but he is backlit and small at first, and he appears after "same man" has been spoken. |
| 16 | Camera passes through a building at 34.37 | **FIXED** | It is now a fast push past the engineer, 34.47–34.67 (pan 4–6 % per frame, motion blur). There are no back-faces or black frames, and the minimum luma there is 101 (`s30_eiffeljump.jpg`). The move is still abrupt. |
| 17 | Bulbs in one step; tower tiny on "bulbs" | **MOSTLY FIXED** | The bulbs cascade on "lit". The tower fills the frame 34.6–35.4 and is full height and centred on "bulbs". It shrinks again on "Eiffel Tower", 36.6–37.1, during a blurred drop. |
| 18 | 80 %+ of the film in extreme wides | **MOSTLY FIXED** | By my count, the hero fills 25 % or more of the width for about 24 of the 38 s (about 65 %): bomber, engineer, roofs, train, raid, tower. The wides left are 9.4–12.9 and the decoy wides at 23.5–27 and 29.3–32. |
| 19 | Frame 0 bombers over the decoy contradicted the ending | **FIXED** | Frame 0 shows the lit real Paris. |

## New or remaining defects (timestamp, what, why it matters, root-cause class)

**N1. 9.4–11.2 s: the hunter is gone.**
- The bomber banks out of frame at 9.4, right as "still hunted" begins.
- The "lights left on" are 1–3 px warm points, plus one orb near centre at 10.8.
- A viewer hears "hunted" over an empty, dark, slowly drifting aerial.
- *Class: staging, camera.*

**N2. 12.80–12.93 s: arrival snap.**
- There is a one-frame 1.59x zoom discontinuity into the engineer group.
- It is short and blurred, so it reads as a whip. It is still the crudest arrival in the first half.
- *Class: camera.*

**N3. 19.5–23.9 s: the train glides; it never "steps".**
- The camera is locked to the train. The bright pools stay put on screen while the ground slides (`trainshift.py`: bright-patch shift 0 px in 18 of 20 three-frame steps, against a ground shift of about 4–7 px). The extent of the pools along the track drifts smoothly, with no sawtooth (`traincent.py`).
- The literal word "stepping" (21.04) has no visual.
- This 4.4 s shot is also the stillest picture in the film: residual 0.26–0.37 and diff 2.2–3.9.
- *Class: mechanics, camera.*

**N4. 23.5–24.0 s: the train exits.** It slides into the bottom-left corner and leaves during "fake track" while the camera rises to the decoy wide. The hero leaves on its own noun. *Class: camera.*

**N5. 24.6–26.7 s: the dim is real but tiny.**
- The change is 5 % to 2.5 % warm pixels in an extreme wide, where each roof is about 10 % of the width. At phone size the "city trying to hide" barely registers.
- After it, 25.0–26.5 is a near-parked pull-out (pan 0.02–0.06).
- *Class: camera (scale), cadence.*

**N6. 27.9–29.0 s: the bomber hangs.**
- The chase camera is locked on the bomber, the ground is far below, and there are no clouds passing near. Diff is 1.4–1.5 (refs median about 8). It reads as a model pinned in frame.
- This is the same "parked plane" problem as r1 #1, moved to L7.
- *Class: camera, staging.*

**N7. 29.9–30.4 s, then a 30.4–31.55 s hold: the switch-off and the dark hold.**
- The switch-off is fast and small.
- The dark hold (1.15 s) is short of 1.5 s, and it is a near-frozen frame: diff < 3 for 1.67 s from 30.23, residual 0.21.
- The consequence ("No bomber ever saw it") is a dark, low-contrast wide, so the absence of the bomber is not staged; no bomber flies past the dark decoy.
- *Class: timing, staging.*

**N8. 31.9–32.95 s: the time jump is played as a 1 s smeared transit.**
- The transit is blurred fields, then a radial flash, then a tilted grey slab, while "Seven years later, the same man" is spoken.
- The refs use a hard cut only for time jumps, and this is the one place a cut would be grammatical.
- The man appears after his words.
- *Class: camera (transition construction), timing.*

**N9. 16.70–16.85 s: the camera rises through the canvas roof.**
- The near clip slices the canvas and truss for about 5 frames (`s30_roofpass.jpg`).
- It is brief and mostly reads as "rising through", but it breaks the 2 m clearance rule from V2_PLAN.
- *Class: camera (collision).*

**N10. 14.80–14.87 s: a hand-off by foreground wipe.**
- A worker's body and lamp smear across the lens, then a jump to a different dark location (luma 71 to 37).
- It is acceptable as a wipe, but it is not a shared pose, and it lands on an empty dark interior for about 1 s (14.9–15.9).
- *Class: camera.*

**N11. 34.47–34.67 s: an abrupt lurch past the engineer.** It is a 0.2 s push at 4–6 % per frame that smears him out of frame on "real Paris". It cuts short the "same man" hold, which lasts about 1.45 s. *Class: camera, timing.*

**N12. 36.6–37.3 s: the tower shrinks on its own noun.**
- A fast, motion-blurred drop and pull-back (diff about 27, residual 2.2) runs during "Eiffel Tower" and ends with the tower as a small sliver in the corner.
- The payoff aerial (37.3–37.97) is fine, but it starts 0.8 s too early.
- *Class: camera, timing.*

## Scores (1–10 against the refs; 10 = indistinguishable from the best ref)
| sub-criterion | v1 | **v2** |
|---|---|---|
| Camera life (frame 0 moving, never parked) | 4 | **8** |
| Continuity of the single camera and world (hand-offs, no cuts or glitches) | 5 | **7** |
| Subject action in frame | 3 | **6** |
| Shot scale and framing | 3 | **7** |
| Actions landing on their stressed words | 7 | **8** |
| Mechanism shown as motion | 5 | **6** |
| Cadence (something new every 1–2 s) | 4 | **7** |
| Consequence holds of 1.5 s or more, and the payoff move | 5 | **7** |
| **Overall** | 4.5 | **7.0** |

Notes on the scores:
- **Mechanism, 6:**
  - The canvas glow seen from underneath, the blackout wave and the bulb cascade are excellent.
  - The stepping train, the dim and the switch-off are, respectively, not shown, tiny and fast.
- **Subject action, 6:**
  - The film-wide residual of 1.03 matches the Horse's 1.00.
  - It is carried by L1–L4 and L9. The decoy act runs 0.35 against the Horse night act's 0.95.

## What works (keep)
- Camera life is at reference level: 1.8 % fully still, no run longer than 0.3 s, and the first change at frame 1.
- No hard cuts and no glitch frames. The three broken hand-offs from r1 (19.27, 34.37 and the 31.6–33.0 blur) are gone or much reduced.
- L4 is the best beat in the film: dark trusses, lamps on, the camera rises through to the glowing roofs.
- The engineer is animated with workers. The bulbs cascade up the tower on "lit". The raid pass at 27.1–27.5 is big and strong.
- Light events still land on their words (dark, roofs, dimmed, bomber, lit).

## The 3 changes that would raise the score most
1. **Re-energise the decoy act (19.4–31.9 s, a third of the film), where residual is 0.35 and diff 3.0 against the Horse night act's 0.95 and 8.0.**
   - Make the train step: lamp groups snap on ahead and off behind in discrete hops, with the camera slower than the train or holding, so the hops read. Keep the train in frame through "fake track".
   - Show the dim as a visible wave at medium scale.
   - Give the 27.9–29.0 chase relative motion: bank, clouds or flak passing near, ground scroll.
   - Switch off row by row over 1 s or more in a closer shot, then hold the dark decoy for 1.5 s or more with a slow push.
   - These fix N3–N7.
2. **Rebuild the "Seven years later" hand-off as a clean hard cut (the one time jump, so it is ref grammar) or a whip of 0.3 s or less.**
   - Put the engineer on screen by "same" (32.48) and hold him for 1.5 s or more, without the 34.5 lurch.
   - Hold the full lit tower through "Eiffel Tower" (to about 37.2) before the pull-back.
   - These fix N8, N11 and N12.
3. **Keep the hunter in frame through "still hunted for lights left on" (9.4–11.2).** Have it circle over the dark city, with a few stray warm windows big enough to read. Then smooth the remaining snaps: the 12.93 zoom jump, the 16.7 roof clip-through and the 14.85 wipe into a dark interior. These fix N1, N2, N9 and N10.

VERDICT: REWORK
