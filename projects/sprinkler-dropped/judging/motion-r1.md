# Judge report: MOTION, CAMERA & CADENCE (round r1)
Candidate: `.context/sprinkler/renders/sprinkler-v1.mp4` (68.87 s, 1080x1920, 30 fps)
Primary reference: Zack D. Films 5OKnVNMItsM (also checked against F 6ZaqPGhIjHA and O 4Khuu-YfoMY numbers in REFS.md)
Judge saw only the output, never the build.

## Evidence (all files in `judging/motion-r1-work/`)
- 2 fps contact sheets of the whole cut: `sheet_0..5.jpg` (every one looked at).
- 10 fps strips around every action (5 fps for slow moves), plus 30 fps for both dissolves: `strips/s01_tiltdown` (3.8-6.8), `s02_rise` (7.5-13.5),
  `s03_flood` (13.4-19.4), `s04_push` (19.4-23.4), `s05_cut2macro` (23.4-27.4), `s06_outback` (28.6-33.6), `s07_bubble` (33.6-38.6),
  `s08_shatter` (38.6-44.0), `s09_spray` (43.9-48.9), `s10_pull` (48.9-51.9), `s11_diss1` (51.9-52.9 @30fps), `s12_tower` (58.4-63.0),
  `s13_diss2` (62.9-63.9 @30fps); reference strip `strips/z_shatter.jpg` (Zack 9.4-14.4).
- Beat-matched board, reference LEFT | ours RIGHT: `board_beats.jpg` (`board_a/b.jpg`), 11 beats from hook to ending.
- Per-frame camera motion with the same tool the refs were measured with (`motion.py` -> `motion.csv`), and ffmpeg scene scores (`scene.txt`).

## Measurements (ours vs Zack)
| metric | ours | Zack Z | F | O |
|---|---|---|---|---|
| hard cuts (scene > 0.3) | **1** (32.77 s, 0.36) | 1 | 12 | 11 |
| other one-frame pops (scene 0.15-0.22) | 3 (20.67, 22.30, 52.17) | - | | |
| camera still % (shift < 0.05 %/frame) | **30.1** | 30.2 | 57.8 | 80.7 |
| median shift %/frame | 0.204 | 0.141 | 0.037 | 0.010 |
| max shift %/frame | **42.6** (45 s) | 18.9 | | |
| frames with shift > 2 % | 9.9 % | 8.9 % | | |
| dissolves | 52.17-52.43 (0.27 s), 63.10-63.40 (0.30 s) | none | | |
| longest locked/near-still stretch | **52.5-58.8 s (6.3 s, tower)**; 63.4-68.9 slow creep (5.4 s) | ~2 s | | |
Headline numbers (cuts, still %) match the reference. The problems are WHERE the camera is pointed and HOW objects move, not how much.

## Scores (1-10 vs Zack 5OKnVNMItsM)
| criterion | score | why |
|---|---|---|
| One continuous world / camera | 5 | Kitchen world is continuous 0-20 s and 29-52 s, but the hero macro lives in a grey studio void reached by a background pop (20.67), a cutaway snap (22.30), a scale-jump pop back (25.97) and a hard cut (32.77). |
| Framing on the spoken noun | 4 | "the liquid expands" frames smoke; "the bubble is gone" frames a sliver of bulb at the edge under the 68 C card; "this toothed disc" never shows the disc; "just one" shows no dry neighbours. |
| Motion quality (easing, blur, speed) | 5 | Two ~1 s featureless grey tilt smears (4.3-5.3, 30.0-30.4); the fastest move of the film (42.6 %/frame, 2.3x Zack's max) sits on the deflector line. |
| Mechanism motion / physics timing | 4 | Glass disappears in one frame into hovering red dots; plug hangs unsupported 1.3 s; flood appears in 0.4 s; flame dies off-beat; tower fire never visibly stops. |
| Consequence holds (>= 1.5 s in focus) | 4 | Bubble vanishing ~0 s framed; shards ~0 s; plug fall 0.5 s; deflector 0 s; flame out ~0.5 s. Zack holds the spray from the head for ~1.5 s (12.9-14.2). |
| Cadence / dead stretches | 6 | Still % right on target and something new arrives every 2-3 s for 0-52 s; but 6.3 s locked tower, 2.4 s frozen cracked bulb, 5.4 s creep on a near-empty grey frame at the end. |
| Transitions | 5 | Both dissolves are 0.27-0.30 s (niche norm 0.4-1.0 s) with no shared shape, so they read as soft cuts. |
| Loop (end echoes frame 0) | 8 | 68.5 s re-lands on the frame-0 framing of the head; works. |
| **Overall (motion lens)** | **5** | |

## Defects (timestamp | what is wrong | why it matters to a viewer | root cause)
1. **44.7-45.9 "Water hits this toothed disc"**: the camera dives straight into the water stream at the fastest move in the video (shift 7.8 %/frame mean, peak 42.6 %; zoom about -400 %/s). The deflector is in frame only 44.3-44.7, out of focus and half covered, and is never shown during "this toothed disc". Water-hits-plate-then-spray, the last link of the mechanism, is HEARD, not SEEN. Zack and O both lock off on the head while the umbrella forms. | **camera** (+ staging)
2. **35.9-38.1 bubble payoff**: the bubble shrinks nicely 33.6-35.9 in a centred macro. Then on "At sixty-eight degrees" the camera pulls back and slides the bulb to the left edge, and the 68 C card covers its side. At "the bubble is gone" (37.5-38.1) the bubble is a sub-pixel dot on a sliver of bulb. The single most important visual of the video (the bubble running out of room, which is also the last line) is not framed at the moment it happens. | **camera** (+ captions/overlay placement)
3. **29.0-33.4 round trip during "As the fire heats the ceiling, the liquid expands"**: zoom out from the macro, a 1 s grey smear tilt-down (30.0-30.4), a hold on the pan fire, a whip back up through orange haze ("expands" at 32.16 lands on haze with a ghosted head), then the only hard cut (32.77, scene 0.36) into the grey void and a fast push back in. That is 4.4 s and two direction changes, and the noun being spoken (liquid) is off screen for all of it. | **camera / staging**
4. **41.85-43.9 shatter + plug drop**: the glass vanishes in one frame and becomes a cloud of red dots and white glints that **hover without gravity** for 2 s. The plug stays up for about 1.3 s with nothing holding it (its support is gone), then drops 43.3-43.7 without being pushed by the water. Compare Zack 9.9-12.5: shards fall, liquid splashes, the cap tilts and is shoved out by water over about 1 s, then the camera holds. Ours breaks cause and effect: the bulb was "holding the plug shut", but its removal changes nothing for 1.3 s. | **mechanics / timing**
5. **20.60->20.67 and 22.27->22.30 pops; 25.8->26.0 pop**: the push to the head is continuous until the peach kitchen ceiling behind it is swapped for a grey void in one frame. The cutaway then snaps in in one frame at a different scale. At 25.97 the cutaway fades in 0.2 s to an intact head at a smaller scale that immediately rushes back in. Three one-frame world and scale jumps inside one "continuous" macro make it feel assembled from parts. | **camera / staging**
6. **4.3-5.3 (and 30.0-30.4) grey smear**: the tilt down from the head to the fire passes about 1 s of featureless defocused wall (sharpness 750 vs 1500 on the hold). The flame is first readable at about 6.1 s, 1.8 s after "But" (4.32) and while the caption already says "KNOWS EXACTLY". Frame 0 to 4.2 is a slow push on the head with no fire anywhere in frame. Zack's frame 0 already contains the flames. | **camera**
7. **15.8-16.4 flood / 17.8-18.6 rewind**: spray erupts while the camera is on the toaster, and by 16.4 the floor is already flooded (0.4 s). Only one drop is spraying, not "every pipe" across the "whole building". The "rewind" is a 0.8 s mushy cross-fade where tiles, the water plane and the leftover spray all overlap (spray still visible at 18.2 on "a valve"). It does not read as a rewind, and the smoke source jumps from toaster back to the pan. | **staging / timing**
8. **46.0-47.6 "rains down on the fire"**: the flame in the pan is gone by about 46.7 with no beat on it, while full-strength black smoke keeps billowing. The camera then whites out up through spray (47.7-48.2). The consequence (the fire goes out) is not held, and the smoke says the fire is still burning. | **mechanics / timing**
9. **48.9-52.1 "only the heads that get hot open... just one"**: the pull-back to a wide of the kitchen and dining area never shows a second, dry head with an intact bubble. The spraying head becomes a faint smudge at wide. The flip ("not like the movies") has no visual proof. O's neighbour-bulb shot is the bar. | **staging / camera**
10. **52.17-52.43 and 63.10-63.40 dissolves**: 0.27 s and 0.30 s, with no matched shape (kitchen wide to night tower; burning facade to blank grey ceiling). The second lands on an almost empty grey frame with a speck of a head, so "No wires" opens on nothing. | **camera / timing**
11. **52.5-58.8 tower**: 6.3 s with the camera locked (shift 0.01-0.02 %/frame). The only motion is the fire band slowly growing, with stat text on top. This is the longest dead stretch of the cut, landing at 76 % of runtime where retention is most fragile. | **camera / timing**
12. **59.0-63.1 "ten of these little bulbs stopped it"**: the spray appears in the upper window band at 61.0 (on "and 10", well synced), but flames keep burning in and below that band through "stopped it" (62.3-63.1). The video says the fire stopped and shows it still burning. No head or bulb is visible ("these little bulbs"). | **mechanics / staging**
13. **39.4-41.8**: the cracked bulb holds 2.4 s with no change in cracks, glow or camera. It is a good build-up beat but is frozen. A slow push or crack growth would carry it. | **timing**
14. **63.4-68.9 ending**: a 5.4 s slow creep from a speck to the frame-0 framing. The loop lands, but the first 2 s are a near-empty low-contrast frame. | **camera**

## What works (keep)
- Camera still % (30.1) and hard-cut count (1) match Zack exactly. The film travels.
- 7.5-13.5 rise from the fire to the ceiling and the ceiling going transparent onto the red pipe grid: smooth, motivated, readable.
- 33.6-35.9 bubble shrink in a centred macro. 39.4 cracks appear before "shatters", and the shatter frame is on the word (41.85 vs 41.84).
- 23.4-25.6 cutaway pull-back with water filling down to the plug: clear and calm.
- 59.0-61.0 push into the facade with the spray arriving on "and 10".
- Ending re-lands on the frame-0 composition (loop).

## The 3 changes that would raise the score most
1. **Lock the camera on the payoff beats and stage the deflector shot.** From the shatter to "rains down", do: hold the macro on the shatter (shards fall with gravity) -> water shoves the plug out (it falls because of the water, on "drops") -> cut-free pull to a 3/4 view of the head with the deflector sharp in frame while the water column hits it and the umbrella forms. Hold 1.5-2 s ("this toothed disc"), then tilt down along the spray to the pan and HOLD the flame going out (with the smoke thinning). This fixes defects 1, 4 and 8.
2. **Keep the macro on the bulb from 29 s to 41 s.** Show heat with a shimmer/plume arriving at the head INSIDE the macro (or a picture-in-picture-free rack from the ceiling plume up to the head without leaving it). Keep the bulb centred and large through "the bubble is gone". Move the 68 C card off the bulb. Remove the 32.77 hard cut and the 4.4 s round trip. This fixes defects 2 and 3, and those are the video's core and its last line.
3. **Make the macro part of the kitchen world and fix the transitions.** Push from the kitchen ceiling into the head without the one-frame background swap (keep the ceiling plane, defocused). Open the cutaway with an animated section wipe instead of a snap, and return at a matched scale. Stretch both dissolves to 0.5-0.8 s on a matched shape (head -> tower window grid; facade sprinkler -> the frame-0 head). Give the tower a slow push instead of 6.3 s locked, and show the fire actually stopping at the sprinklered floor. Add a dry neighbour head with an intact bubble on "just one". This fixes defects 5, 9, 10, 11 and 12.

VERDICT: REWORK
