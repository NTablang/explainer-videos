# MOTION, CAMERA & CADENCE: preview1 (villain-v1-animatic.mp4, 32.23 s)
Judge: independent, first round (no earlier motion-*.md to check against).
Work files: `judging/motion_work/` holds the 2 fps boards (cand_0-3, ref_0-3), the 10 fps strips (w_*.jpg), the beat-matched ref|ours board (sbs_beats.jpg), cand_motion.csv (motion.py), mstats*.py, and events_sync.json (sfx_sync on a copy of events.json).

## Measurements
| metric | ours | Grilled ice (P) | note |
|---|---|---|---|
| near-duplicate frames | 388/966 | ~0 | Animatic is rendered at 15 fps and each frame is held twice. Not a defect; all stats below are computed per 2-frame step |
| camera still % (<0.05 %/f) | 0.4 | 0.5 (REFS table: 4.7) | OK |
| camera speed median / p90 (%/f) | 0.27 / 2.76 | 1.42 / 7.74 | Our camera moves about 5x less |
| non-camera residual median (subject/world life) | 0.15 | 2.26 | About 15x less in-frame life. The ref figure is inflated by steam and compression, but the gap is real (see strips) |
| fast moves > 4 %/f | 3.97-4.30, 19.97-20.17, 20.9-21.6 (crane), **23.17-23.30 (31 %/f)**, **26.97-27.03 (42 %/f)** | spikes up to 22 %/f, motivated by action | The two yaws are 2 rendered frames each, so they read as hard cuts |
| loop (last vs first / median) | 0.48 | 1.04 | Loops |
| sfx_sync, tol 2 f, sfx_bed | 8/32 pass | n/a | Unreliable on a held-frame animatic: the picture spike is the down-stroke. Re-run on the final 30 fps render |

## Scores (1-10 vs refs)
| sub-criterion | score |
|---|---|
| Hook motion, first 2 s: is the process instantly visible? | 4 |
| Hero action and mechanism shown physically in motion | 3 |
| Camera path: one continuous, readable move | 5 |
| Camera life and energy vs ref | 5 |
| Word-to-picture timing (cadence) | 5 |
| Secondary motion and world life (people, crowd) | 3 |
| Ending and loop | 6 |

## Defects
1. **0.0-5.3 s: the shoe is never readable as an object.**
   - What is wrong: each strike is a 1-2 frame smear crossing the top edge (strips w_open, w_sixbucks). The hand and shoe never fill the frame; the script asked for at least 50%. Grandma's head and cheek never appear on "grandma" (2.2 s). Frame 0 shows a static altar, pot and brick, while ref frame 0 is hands mid-process.
   - Why it matters: a sound-off viewer sees "something flicks past a box" and gets no hook.
   - Root cause: staging and camera (the macro is framed on the brick, not on the hand's arc), plus mechanics (the swing is too fast for its screen size).
2. **The hook and line 2 strike like a metronome, and the impact sits at the frame edge.**
   - What is wrong: strikes come every 0.48-0.5 s (events f8, 23, 38 … 311) with an identical arc.
   - Why it matters: it reads as a mechanical loop, not a person.
   - Root cause: mechanics.
3. **5.9 s "never touches them": no client in any close-up from 5-20 s** (w_mid, w_rip, w_fat).
   - What is wrong: the props sit on an empty tabletop.
   - Why it matters: the "never touches" contrast cannot be seen.
   - Root cause: staging and camera (the frames miss the client-knee anchor required by the script).
4. **10.3 s "rips": the tear is not visible.**
   - What is wrong: the paper man looks the same before and after the strike at 10.35-10.7. The two halves only appear after the 11.5 s slide.
   - Why it matters: the key mechanism beat is missed.
   - Root cause: mechanics (no visible tear or separation animation) and camera (the rip is too small in frame).
5. **11.3-13.3 s: dead time on "Then she rubs pork fat".**
   - What is wrong: nothing moves except a slow slide. The arm enters at 13.35, about 1.2 s after "pork fat" (12.2 s).
   - Why it matters: the picture lags the words.
   - Root cause: timing.
6. **13.7-16.4 s: a frozen, giant, out-of-focus bare arm.**
   - What is wrong: the arm holds in one pose for about 2.7 s with no rubbing motion. The fat strip is never visible and the jaw is never seen jammed open.
   - Why it matters: "too full to bite" is unshown.
   - Root cause: mechanics and staging.
7. **16.8-17.9 s "feeds it your villain": the torn halves are never fed into the jaw.**
   - What is wrong: the tiger is just lifted and dropped into the can.
   - Root cause: mechanics.
   - What works: the burn at 18.95-19.0 lands on the word "burn".
8. **18.3-18.9 s: a short static hold** (minor).
9. **20.9-21.6 s: the crane is a jump.**
   - What is wrong: the camera rises about 3 m in about 0.7 s (5-9 %/f), then holds almost static for 1.6 s (21.6-23.15).
   - Why it matters: the reveal feels like a cut, then the shot stalls.
   - Root cause: camera (easing and duration).
10. **23.17-23.33 s and 26.95-27.07 s: the two yaw whips last 2 rendered frames each (31-42 %/f).**
    - What is wrong: both read as hard cuts. The return whip also lands at a different height and framing.
    - Why it matters: it breaks the one-continuous-camera feel. The refs have 0 cuts.
    - Root cause: camera.
11. **23.4-26.9 s (line 6): a frozen tableau.**
    - What is wrong: the queue, the seated people and the stall grandmas do not move. There is no swing, no fan and no walker (w_line6). The camera only creeps.
    - Why it matters: "hundreds queue for hours" reads as a still diorama.
    - Root cause: mechanics and asset animation (crowd idle and swing loops are absent).
12. **27.1-30.0 s (7a): grandma and client sit idle.**
    - What is wrong: there is no swing in the wide and only the smoke moves.
    - Root cause: mechanics.
13. **30.4-32.2 s (end): the swings read as sideways sweeps at head height** (30.45, 30.95, 31.95), not down-strikes onto a target.
    - Why it matters: the loop strike is unconvincing.
    - Root cause: mechanics and camera framing.
14. **3.9-4.3 s and 5.3-5.6 s: an unmotivated slide right, then back left**, around the note.
    - What is wrong: the note hand appears at the frame edge.
    - Root cause: camera.

Known gap, not scored: the heritage card (867-905) is not composited yet.

## Top 3 changes
1. **Make the hand action the hero in every macro.**
   - Hand and shoe should fill at least 40% of the frame. Each strike should land inside the frame with at least 4 legible frames per swing, and the cadence should vary.
   - Show each mechanism physically and on its word: a visible tear on "rips", a rubbing loop with the fat strip and the jaw jammed open, and the halves stuffed into the jaw before the drop.
   - Keep the client's knees in frame from 5 to 20 s.
2. **Bring the people to life.** Add grandma and stall-grandma swing loops in 5b, 6 and 7a. Add crowd idles in line 6 (fans, phones, a shift of weight, one walker) and a reaction from the client.
3. **Rework the big moves as continuous, readable camera.**
   - Crane: about 1.2-1.5 s with an ease, not a jump plus a 1.6 s hold.
   - Yaws: at least 0.5 s each, or a single continuous arc, instead of 2-frame whips.
   - Fill the 11.3-13.3 and 18.3-18.9 dead spots with action.

VERDICT: REWORK
