# Motion, camera and cadence judge: husband-v1-preview (round 1)

Candidate: `renders/husband-v1-preview.mp4` (720x1280, 33.07 s, 992 f @30). Primary reference: `refs/videos/carts_pjuluvda0NU.mp4`.
Judged as a first-time viewer at phone size, sound off and then on. Render noise and softness are ignored (preview).

## Evidence (all in `judging/work_motion/`)
- 2 fps sheets of the whole film: `s_00_11.jpg`, `s_11_22.jpg`, `s_22_33.jpg`
- 10 fps strips around every action and transition: `t1`..`t10`; 30 fps strips: `u1_beers.jpg`, `u2_pop.jpg`; `u3_walker.jpg`
- Beat-matched board, reference LEFT | ours RIGHT: `board_pairs.jpg`
- Camera stats: `motion_ours.csv` (gates/motion.py), summary `mstats.txt` (script `mstats.py`), compared against `refs/measure/carts_pjuluvda0NU/motion.csv`
- Scene scores per frame: `scene_ours.txt`
- Picture vs sound sync: `events_judge_sync.json` (full mix) and `events_judge_bed_sync.json` (against `sound/sfx_bed.wav`)
- Grade on beat stills: `stills.txt`

## Measured camera numbers (speed = |pan| + 100·|ln zoom|, % of frame per frame)
| | median %/f | p90 | p99 | max | still % | frames > 10 %/f | longest still | scene > 0.3 |
|---|---|---|---|---|---|---|---|---|
| Carts (ref) | 1.08 | 6.77 | 22.0 | 52.4 (its real cuts) | 9.4 | 65 | 1.13 s | 5 deliberate place cuts |
| **Ours** | **1.68** | **8.02** | 13.6 | **47.1 at f855** | 9.4 | 59 | **2.33 s (f351-420)** | **1 unintended (f856, 0.515)** |

Per line: line 3 (f289-471) is 41% fully still, including a 2.33 s lock; line 6 has the fastest sustained yaw (f820-835, 13-16 %/f) right on TOY CARS; f855 is a one-frame pop (47 %/f against a neighbourhood of 0.8). Apart from f856 (0.515), no scene score in the film tops 0.078, so f855 reads as a hard cut.

## Scores (1-10 against the carts reference; 10 = as good as the best reference)
| criterion | score | one-line reason |
|---|---|---|
| Camera path and continuity (one world, readable geography) | 6 | One room and one rig, a real plus. But for ~3.8 s (11% of the film) the lens grazes heads, walls or backs, and >40% of the frame is blurred foreground |
| Camera energy and speed vs ref | 7 | Still % matches the ref (9.4). Median and p90 run a little hot. There is a 2.33 s dead lock in line 3 and a 47 %/f pop at f855 |
| Framing and hero size per beat | 5 | The ref keeps its hero and prop at 40-70% of frame width. Our desk beat holds a medium-wide with tiny props, and line 6 frames Uwe's back while the minder is out of frame |
| Action on the stressed word (picture proves the word) | 5 | 5 of 12 words fail: BEERS, SCARED, CHILDCARE and VELVET ROPE (details below), and FEE is unreadable |
| Consequence holds (≥ 1.5 s) | 5 | Toy car 1.0 s; the clock at 6:00 is clean for ~0.6 s, then the pop; beers 0 s. The final wide hold (30.0-33.0 s) is good |
| Transitions | 5 | An unintended hard cut by visibility pop at f855; a camera pass through a wall (16.0-16.6 s); a fly-through of reporters (28.5-29.9 s) |
| Character motion | 6 | The hand-off and the hand-holds read. Sticker on a rigid straight-arm reach. Uwe's locked arm points at an invisible leader for 24.3-25.8 s |
| Cadence (something new every few s) | 8 | Voice from 0.16 s, first visual change at f1, a new beat every 2-3 s (ref median 5.4 s). Never boring |
| Sound on picture (motion side) | 6 | Visible events sit in sync by eye on the SFX bed: sticker 0 f, ticket +1 f, flashes 0-2 f. But the beer thump (14.96 s), rope unhook (24.60 s) and a door shut (11.1 s) are sounds for events that are OFF-SCREEN |
| **Glitch (GAGS.md: Klaus's feet slide, 24.5-25.8 s)** | 6 | Unforced and played straight. But Klaus is half hidden behind Uwe, and the frame's louder oddity is Uwe's stiff arm reaching for no one (unlisted). The listed glitch is drowned out |

## Defects (timestamp, what, why it matters, root cause)
1. **28.47→28.50 s (f854→f855): reporter pop = an unintended hard cut.** The camera is still on the clock at 6:00. In one frame a green-jacket reporter appears, filling ~60% of the frame (scene score 0.515, the only cut-level score in the film). A viewer reads it as a jump cut or a glitch on the SIX payoff. *Cause: staging (visibility switch) + camera.*
2. **28.5-29.9 s: the camera flies through the reporter crowd.** For 1.4 s the frame is filled by a green sleeve, a blue coat and the backs of heads, out of focus, under "And in the first weeks". The viewer loses the room just as the payoff line starts. *Cause: camera (no clearance from the crowd).*
3. **14.6-15.0 s, BEERS (f450): the beers leave frame before they land.** The minder swings the bottles out of frame left at f448, and the camera is already yawing to the stairs. The thump sound at 14.96 s plays over nothing. Klaus is first seen holding a beer at 16.8 s, in a different shot. *Cause: camera timing (the C4→C5 yaw starts ~20 f too early) + staging (bottles never put down in the foreground).*
4. **15.9-16.6 s: camera passes through the stairwell wall.** For ~0.5 s the frame is an orange wall smear, then it lands on Klaus at the bar back. *Cause: camera path (collision).*
5. **16.7-18.9 s, SCARED (f510): the reaction and its cause are never in the same frame.** Klaus faces the lens with open hands and a smile-like face, while the door that "scared" him is behind the camera. Sound off, nothing reads as scared. *Cause: camera (the reverse angle loses the door) + staging (expression).*
6. **19.3-21.1 s, CHILDCARE (f618): an occlusion pass on the word.** The camera pans across Klaus's back. At f618 the certificate is at the frame edge, and by 20.8-21.1 Klaus's grey back fills ~80% of the frame. The proof of training is never held. *Cause: camera.*
7. **11.7-14.0 s (f351-420): 2.33 s locked medium-wide; FEE and NAME are tiny.** The note into the jar (~11.2 s) is ~2% of frame width and the red note is unreadable. The sticker is ~3%. The ref pushes to big props (cash register, items in arms). *Cause: camera (no push) + staging.*
8. **23.6-25.9 s, VELVET ROPE (f739-764): the minder and the rope unhook are off-screen.** We see Uwe's hoodie from behind. The unhook sound at 24.60 s plays over his back. The rope is first legible lying on the floor at 26.0-26.9 s. "Then she led them" never shows her leading. *Cause: camera (follow-from-behind framing) + staging.*
9. **24.3-25.8 s: Uwe's arm is locked straight forward, gripping nothing.** It is an unlisted second glitch, and louder than the listed feet slide. *Cause: mechanics (hand target off-screen, or no hand-hold).*
10. **26.3-27.3 s, TOY CARS (f817/f827): the car is on screen 1.0 s, then a 13-16 %/f yaw (f820-835) whips to the clock.** The fastest sustained move in the film sits on the consequence word. *Cause: timing + camera.*
11. **6.6-7.4 s: the door→garden yaw grazes Klaus's face and the minder's head** at ~10-13 %/f (heads fill 40-60% of the frame, blurred). It is readable as a whip, but it cuts through faces. *Cause: camera path.*
12. **30.7-32.1 s: the flash sources are off-frame.** The room luma flickers +8-11 at f921/929/939/951/962, but the photographers firing are at or beyond the frame edge (event boxes x 0-0.02). The flashes read as a light flicker, not "reporters shooting". *Cause: staging and camera.*

What works: frame 0 is a hands close-up already in motion; the 0-4.7 s hook pull-back is smooth (median 0.65 %/f) and readable; the HANDS beat (21.2-23.4 s) is cleanly framed, with the minder centred between both men; the clock fills the frame at SIX on time; the final high wide (30.0-33.0 s) holds ~3 s and shows the crowd round the sofa; and the whole film is one continuous room with no place cuts.

## Top 3 changes that would raise the score most
1. **Fix the SIX→reporters transition (f840-900).** Have the reporters exist (or walk in) from ≥ f800, never as a visibility switch at f855. Then either route C8's rise from the clock with ≥ 1 m clearance from every reporter capsule, or make the time jump a deliberate ≤ 0.3 s whip landing on "And" (f867), per lesson 25. Hold the clock at 6:00, clean, f845-870. Frame the 2-3 photographers' flash bodies inside the frame for f920-965.
2. **Re-stage line 6 from the front (f709-830).** Put the camera east of the rope post looking back west at the desk. The minder unhooks the rope in frame at f739-764 and walks toward the lens with one man's hand in each of hers, all three full-length. That removes Uwe's reach-to-nothing, and the feet slide stays visible but quiet. Then drop low for the RC car and hold it ≥ 1.5 s (f800-850). Cap the f820-835 yaw at ≤ 8 %/f, or start it after CARS (f835+).
3. **Re-time and re-route lines 3-5 (f330-630).**
   - Replace the f351-420 lock with a slow push from 35 to 50 mm so the jar plus note (FEE f335) and the sticker (NAME f387) are ≥ 10% of frame width.
   - Put the two beers down in the foreground at f450 and hold to ~f462. Only then yaw to the door for the f472 click.
   - Route C5 to keep ≥ 0.5 m from the stair wall (no 16.0-16.6 s smear). Frame Klaus 3/4 with the glass door visible over his shoulder for SCARED (f480-560).
   - Keep Klaus's back out of the lens f600-635, so the certificate is held clear on CHILDCARE (f618).

VERDICT: REWORK
