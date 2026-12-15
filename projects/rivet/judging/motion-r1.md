# Judge report: MOTION, CAMERA & CADENCE, round r1

Candidate: `final/rivet-v4.mp4` (1080x1920, 30 fps, 61.906 s)
Reference: `~/Code/downloads/LuIEW21RW0Q.mp4` (1080x1920, 30 fps, 61.904 s)

## Method
- Side-by-side boards at 2 fps for the full runtime, reference LEFT and candidate RIGHT (`motion-r1-work/board-01..11.jpg`, 6 s per board). I looked at every board.
- 10 fps strips around every action: 0, 3.5, 8, 10.5, 14.5, 16, 20.5, 24, 26, 28, 31, 33, 39.5, 50, 53 and 55.5 s (`strip-*.jpg`).
- Every frame at 30 fps over the two suspect transitions (`can-2520-2600-allframes.jpg`, `ref-2520-2600-allframes.jpg`, `can-1680-1730.jpg`).
- A per-frame ffmpeg scene score for both files (`ss-ref.txt`, `ss-can.txt`), plus frame-difference energy in local crops: the hammer region from 0 to 4.5 s and the rivet-gun region from 31.5 to 40 s.
- Near-static hold detection (scene score below 0.0015 for at least 0.6 s).

## Key quantitative findings
- **The reference is one continuous take.** Its highest scene score across the whole video is 0.085, so it has no cut or whip anywhere.
- **The candidate has three hard discontinuities:**
  - 25.57 s: score 0.741, plus 0.212 at 25.67 s.
  - 16.97 to 17.37 s: scores 0.11 to 0.20.
  - 55.27 to 55.63 s: scores 0.07 to 0.16.
  - The reference stays at or below 0.045 at the same moments.
- **Hammer strikes (0 to 3.5 s) match well.** Both videos show four strike cycles about 0.85 s apart, with minima at frames 27, 53 and 79 (reference) against 27, 53 and 78 (candidate).
- **Rivet-gun hits (31.5 to 40 s) also match:** about 11 hits in both. The candidate's hits are metronomically regular, while the reference's are slightly irregular.
- **The candidate holds still for longer.** Its near-static holds total 15.2 s against 9.2 s in the reference. The extra stillness falls at 11.9 to 12.8, 27.2 to 27.9, 41.2 to 41.8 and 42.6 to 45.0 s.

## Scores (vs reference, 10 = indistinguishable)
| Sub-criterion | Score |
|---|---|
| Camera continuity and language (the unbroken take) | 6 |
| Action mechanics (does each physical event read and play out) | 7 |
| Beat timing and cadence against the narration | 7 |
| Framing and focus during motion (can the viewer read what moves) | 5 |
| Motion smoothness and easing | 7 |

## What matches (no action needed)
- **0 to 3 s, hammer:** the strike cadence and the accelerate-into-impact profile match the reference almost exactly.
- **6.8 to 8 s, plane shake:** the shake starts about 0.2 s later than in the reference, which actually lands closer to the word "shakes" (7.6 s).
- **8.5 to 10.6 s, nail out and screw in:** the nail slides out at 9.4 to 10.0 s and the screw enters at 10.2 to 10.6 s, both within about 0.2 s of the reference.
- **14.8 to 15.9 s, nut:** it visibly spins while unscrewing and drops at about 15.6 to 15.9 s, the same as the reference.
- **17.3 to 23.5 s, welding:** the torch enters, sparks start at 17.4 s, the torch retracts at 21.0 to 21.3 s and the pan starts at 22.6 s, all within 0.1 to 0.2 s of the reference.
- **30.8 to 40 s, cross-section:** the rivet seats, the bucking bar arrives, the tail squashes and the gun lifts. The squash begins at the first gun hit (about 32.6 s), in time with "squashes" (32.96 s), which is a little ahead of the reference.
- **39.8 to 41.4 s, pullback to the engine:** matches the reference within about 0.1 s.
- **50.5 to 51 s, head sinks:** the timing matches.

## Defects
| # | Time | What is wrong | Why it matters to a viewer | Root cause |
|---|---|---|---|---|
| 1 | 25.43–25.77 | The camera whips away from the weld seam in the middle of "cracks". The crack flecks are on screen for only about 6 frames (25.27–25.43 s). Next come a swing through the frame interior, 3 frames of an unrelated engine/wing view (25.57–25.63 s) and a fuselage sliding in, before the camera settles on a wide edge-on view where the seam is no longer visible. The reference keeps a slow continuous push on the cracking bead from 24.6 to 27 s. | This is the payoff of the welding act. The viewer hears "the seam cracks" but never gets time to see a crack, and an engine flashes past for no reason. It is the only real cut in an otherwise one-take film, so it reads as a glitch. | camera (unplanned whip / shot change); timing (crack shown for 0.2 s instead of at least 1.5 s) |
| 2 | 55.27–55.63 | A second whip during "a flush rivet". The frame rolls fast and clouds and an engine flash through (55.4–55.5 s) before it settles on the window row. The reference does a smooth continuous roll here. | Another jarring jump at the summary beat. It breaks the calm, continuous camera style the reference keeps from start to finish. | camera |
| 3 | 16.90–17.27 | The bolts → welding transition is a double move. The tumbling bolt stays on screen (16.9 s) while the white welding skin pops in for 2 frames (17.03–17.07 s). The camera then whips again through the blurred green frame interior (17.1–17.2 s) before it settles. The reference does a single clean fast pan. | It is hard to follow which object belongs to which scene, and a bolt appears to float in front of the welding panel. | camera / staging (transition overlap) |
| 4 | 42.5–50.2 | During "round heads stick out into the wind / every bump slows the plane" the row of domed heads and the airflow streaks are heavily defocused into one blurry blob, and only the foreground cross-section is sharp. In the reference the heads are sharp and the wind streaks visibly flow over every bump. | This beat's whole argument is the visual of bumps breaking the airflow. The viewer cannot see it, so "slows the plane" has no visual support. | camera (depth of field / focus target) |
| 5 | 53.6–54.8 | The glide along the skin (the flush-rivet reveal) starts about 0.4 s late. The frame is then mostly blurred white streaks, with the flush rivet rings barely legible. In the reference the rings stay crisp along the whole glide. | The "smooth again / flush rivet" result is not clearly shown, and the move reads as a smear. | camera (focus, motion blur, start time) |
| 6 | 29.0–30.5 | The rivet stops in mid-air and hangs motionless for about 1.5 s (a near-static hold from 29.43 to 30.17 s). In the reference it keeps descending, and its pointed tip dissolves on "with no point" (29.0–29.3 s). The candidate never shows a point being removed, because the rivet arrives already blunt. | Dead air on screen, and the "soft one with no point" change from nail to rivet is never acted out. | mechanics / timing (plus an asset gap, for the visual judge) |
| 7 | 3.10–3.50 | The hammer is yanked out of frame upward in about 3 frames (the largest frame-difference spike of the opening, 325), and the camera pushes into the interior about 1 s before the reference does (reference starts at about 4.3 s). The cut-in happens on "of an airplane", so the outside-skin shot is cut short. | It feels abrupt and rushed, and the viewer gets less time on the "skin of an airplane" image. | timing / mechanics (easing) |
| 8 | 26.5–27.9 | After the whip in defect 1, the camera sits static and wide (27.2–27.9 s) before swooping to the rivet. The reference rotates continuously from the crack to the rivet. | The momentum stalls, and the shot holds on a frame that shows nothing relevant. | camera / timing |
| 9 | 11.9–12.8, 41.2–41.8 | Extra fully static holds where the reference keeps a subtle drift. | Small loss of life and flow. Combined with the long static stretch from 42.6 to 50 s, the second half feels flatter than the reference. | camera |
| 10 | 57.5–61 | The AVIONTRA livery reveal and the final pullback run about 0.5 to 1 s ahead of the reference. The plane is fully framed by "and your nail" (about 60 s), not on the last line. | The final payoff image lands before the closing words, which slightly weakens the ending. | timing |

## Priority fixes
1. **Remove the whip at 25.4 s.** Replace it with a slow continuous push on the bead, hold the crack in frame for at least 1.5 s (25.28 to 26.8 s), then rotate continuously to the rivet with no static hold.
2. **Replace the whip at 55.3 s** with a smooth roll from the skin glide to the window row, and start the glide at 53.4 s.
3. **Re-target focus for 42.5 to 50 s** so the row of domed heads and the airflow streaks are sharp. Do the same for the flush-ring glide at 53.6 to 55 s.
4. **Make the bolts → welding transition a single whip,** and drop the bolt before the pan starts.
5. **Keep the rivet descending from 29 to 30.8 s,** and add the point dissolving on "with no point".
6. **Opening:** ease the hammer out over 8 to 10 frames and start the push into the interior at about 4.2 s.

VERDICT: REWORK
