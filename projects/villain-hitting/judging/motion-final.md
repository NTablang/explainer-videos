# MOTION, CAMERA & CADENCE: FINAL (villain-v4-final.mp4, 1080x1920, real 30 fps, 967 f, 32.23 s, master a5b69248)
Judge: independent. Earlier rounds: motion-preview1/2/3/4.md. Root-cause list: V4_PLAN.md. Gags: script/GAGS.md (G1 only).

Scratch files are in `judging/_motion_final/`:
- `cand_motion.csv` (motion.py on the final)
- `ov_a.jpg` / `ov_b.jpg` (2 fps boards)
- `w_open`, `w_l2`, `w_fat`, `w_feed`, `w_crane`, `w_l6`, `w_end.jpg` (10 fps strips)
- `loop_and_wipe.jpg`: f0, f1, f510-513, f780, f965
- `sbs_beats.jpg`: from villain-v4-final-sbs.mp4, ref LEFT | ours RIGHT, matched by beat
- `noise_crops.jpg`: 100% crops, f760/761 and f950/951
- `sync.txt` / `events_sync.json`: sfx_sync with tol 2 f, on sound/sfx_bed.wav
- NOTE: sfx_sync.py also writes `director/events_sync.json` by default, so that file was overwritten by this run. Its content is equivalent to the copy kept in scratch.

## The final picture is the preview4 animation (measured)
- **Camera stats.** motion.py on the final gives the same camera numbers as preview4 to within estimator noise. The animation, camera and timing are unchanged, and only the render quality differs.
- **Boards.** All 2 fps and 10 fps boards match the preview4 boards frame for frame.
- **Consequence.** Every preview4 picture defect is still present unless the sound pass changed how it reads.
- **Render quality.**
  - At 1080p / 32 spp the image is clean in 100% crops: no visible noise, fireflies or temporal boil on the brick or the cloth.
  - Motion blur is smooth.
  - Quality is no longer a motion-lens issue.

| metric | final | preview4 | ref (grilled ice) |
|---|---|---|---|
| camera speed median / p90 (%/f) | 1.27 / 7.49 | 1.27 / 7.51 | 1.42 / 7.74 |
| frames < 0.3 %/f | 2.1% | 2.2% | 8.8% |
| frames > 4 %/f | 17.1% | 17.1% | 19.6% |
| fast segments (> 4 %/f, ≥ 3 f) | 9 (peaks 7.0, 9.8, 14.0, 4.4, **35.0**, 12.5, 14.2, 12.6, 8.4) | 9 (same) | 12, max 22.5 |
| single-frame jump | f512→513, 35.0 %/f (the forearm wipe, N1) | same | – |
| near-locked runs ≥ 0.4 s | none | none | 2 |
| residual / frame-diff median | 1.12 / 9.30 | 1.17 / 9.17 | 2.26 / 13.79 |
| sfx_sync (tol 2 f) | **33/73** | 32/73 | – |

- **Which strikes are in sync.** All hero strikes (f8, 66, 111, 179, 231, 271, 311, 668, 843, 864, 878, 897, 915) are within 0.5 f, and note_lands is now +0.6 f (was +6.6).
- **What still fails:**
  - fat_on_mouth and fat_rub_1-6 (+3.6 / -6.3 / +3.7 / -2.1 / +2.7 / +5.7 / +2.7 f)
  - bite_jaw_jams (-9.9 f)
  - halves_into_jaw (+6.2 f)
  - crane_up / bus_peak / next_man_laid (+3.5 / +6.5 / +5.4 f)
  - all row strikes
- **Why many fails are detector artefacts.** The row strikes are 2-10k px and the picture detector locks onto noise. The bus_peak/next_man events are scored on the director's planned frames, while the sound team re-timed them by eye to f675/f653.
- **Where the fails are real.** The rubs, bite and feed show a real mismatch: the fist bob in the picture has no clean, readable peak to hit (D3, N1).

## Word to picture
Unchanged from preview4; see motion-preview4.md.
- **Every beat lands within 0.3 s except two:**
  - "hours" (26.0) lands on empty brick (N4).
  - "your villain" (17.6) hides the jaw under the fist (N2).

## preview4 defects: status in the final
| # | preview4 defect | status | evidence (final) |
|---|---|---|---|
| p3-D3 | Fat strip is a fixed white "muzzle" bar; the fist bobs beside it | **STILL PRESENT** | w_fat.jpg 12.3-15.3: the white bar runs straight across the tiger's face and pokes out on both sides. The fist floats at its right end, and its strokes are ~5-10% of the width. The rub sound is now a soft wash (-19 dB strokes), so it no longer fights the picture, but the 7 fat/rub sync points still fail by 2-6 f |
| p3-D8 | Hook: no ≥ 40% hand+shoe macro | **STILL PRESENT** | w_open.jpg: hand+shoe is ~12-20% of the frame at f9/66/111. A medium-shot push |
| p3-D11 | Sync clusters (halves_into_jaw +6 f) | **PARTLY** | note_lands fixed (+0.6 f). halves_into_jaw is still +6.2 f, because the picture peak is the arm wipe |
| N1 | Forearm wipes across the lens on "feeds" (f509-513) | **STILL PRESENT** | loop_and_wipe.jpg: f511 and f512 are ~75-85% out-of-focus skin. motion.py: 35.0 %/f jump f512→513 |
| N2 | "your villain": the jaw is hidden under the fist | **STILL PRESENT** | w_feed.jpg 17.3-18.4: the fist sits on the tiger's head with white halves fanned beside it. The open jaw holding the halves is never seen |
| N3 | Tiger flung up out of the frame top | **STILL PRESENT** | f555-563: the tiger dangles at the top edge with no hand (f558-561), then drops into the can f564. The flame on "burn" f570 still saves the beat |
| N4 | Line 6 "for hours" lands on empty brick | **STILL PRESENT** | w_l6.jpg 25.5-26.9: the bottom ~45-50% of the frame is pavement. The queue is a far band ~5% of the frame height and the seated waiters are tiny. The ref's crowd beat is one person in medium close-up (sbs_beats.jpg 26.0) |
| N5 | Shoe leaves the frame 0.5-0.7 s between macro strikes | **STILL PRESENT** | w_open/w_l2: 2.9-3.6, 7.1-7.6, 8.4-8.9 and 9.6-10.25 s show only the static paper man. In the ref the process never leaves the frame |
| N6 | "Highway bridge" wide is small | **STILL PRESENT** (minor) | The stall people are ~10-13% of the frame height. The crane-wide strikes are now audible (-17/-18 dB), which helps them read |
| N7 | No client in frame on "never touches them" | **STILL PRESENT** | w_l2 5.3-6.6: brick, can, note, shrine. No knee or cuff |
| N8 | Banknote already lying on the cloth on "six bucks" | **PARTLY** | The sound now lands on the note's settle (f128, +0.6 f). The picture is unchanged: no client hand lays the note down, and the camera arrives on a note already lying (f126) |
| N9 | Loop seam: props change state f966→f0 | **STILL PRESENT** | loop_and_wipe.jpg f965 vs f0 has identical framing. But at f0 the tiger appears at the right edge, the banknote is gone, and the incense jumps from stubs + smoke back to tall sticks |
| N10 | 7a stall seen front-right; grandma ~25% of the frame height; static 27.5-28.5 | **STILL PRESENT** (minor) | w_end 27.5-29.4 |
| V4 RC0 | Any trace of the T-pose or the queue stare | **NONE** | Confirmed on all boards |

- **New defects:** none in the motion lens. The final adds no new motion problem; it is a clean, higher-quality render of preview4.
- **Minor note (visual lens to judge):** 27.5-29.4 s, dark smudge-like smoke wisps drift across the sky/building behind the column in the 7a wide.

## Scores (1-10 vs refs)
| sub-criterion | v3 | p4 | final |
|---|---|---|---|
| Hook motion, first 2 s (process instantly visible) | 7 | 7 | **7** |
| Hero action and mechanism shown physically in motion | 7 | 6 | **6** |
| Camera path: one continuous, readable move | 6 | 8 | **8** |
| Camera life and energy vs ref | 7 | 8 | **8** |
| Word-to-picture timing (cadence, incl. picture-sound hits) | 8 | 8 | **8** |
| Secondary motion and world life | 6 | 6 | **6** |
| Ending and loop | 7 | 8 | **8** |
| Glitch (G1, house style) | 5 | 7 | **7** |
| **Mean** | | 7.25 | **7.25** |

**Why the scores stand where they do:**
- **Word-to-picture timing stays at 8.** The sound polish fixed the note landing and made the crane-wide strikes audible. That raises confidence in the score, not the score itself.
- **The resolution gain does not move any motion score.**
- **Glitch G1: 7.**
  - Still quiet: the floral forearm comes off her knee at f0 and 29.6-32.2, with no sound and nothing pointing at it.
  - The same risk as preview4: the end push lands with the raised shoe in front of her face, which at thumbnail size can read as her own kicked-up leg.

## Top 3 changes (if another round were allowed)
1. **Re-stage the line 3-4 hand mechanics** (D3, N1, N2, N3).
   - The fat lives in the fingers and makes 3-4 visible lip strokes.
   - The feeding hand comes from behind/above the tiger, never across the lens.
   - Hold the open jaw with both zigzag halves visible for ≥ 1 s.
   - Lower the tiger into the can with the hand in frame.
2. **Line 6 "for hours"** (N4). Pitch up / track along the kerb so the queue stays ≥ 15-20% of the frame height, and end on a near seated waiter (fan or phone) in medium close-up.
3. **Hook / line 2 framing** (D8, N5, N7, N8).
   - A real ≥ 35-40% hand+shoe macro by 3.7 s.
   - Keep the shoe in frame through the backswing.
   - The client's hand lays the note down, and his untouched knee is in frame on "never touches them".

VERDICT: REWORK (3 of 8 criteria below 8: hook 7, hero mechanism 6, world life 6; glitch 7). It is shippable as a best-effort under the round cap, but by this lens's bar it does not meet SHIP.
