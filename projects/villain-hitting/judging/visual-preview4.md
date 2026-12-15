# Judge: VISUAL FIDELITY & OBJECT TRUTH, preview 4
Candidate: `renders/villain-v4-preview.mp4`, EEVEE 720x1280, 16 spp, 30 fps, 967 frames, 32.23 s (checked with ffprobe). Primary ref: Grilled Ice Cubes.
This is a preview, so noise and resolution are not judged. Content, staging, object truth, continuity, the glitch and the grade are.

Evidence (all in `judging/_visual_p4/`):
- Contact boards at 2 fps: `board_a.jpg` (0-15.5 s) and `board_b.jpg` (16-31.5 s).
- Beat grids from full-res stills: `g1.jpg` to `g12.jpg`. The stills are in `beats/`.
- Ref vs ours, matched by beat: `pair.jpg`.
- 10 fps strips:
  - `strip_hook.jpg` (0-2.4 s)
  - `strip_note.jpg` (3.6-5.2 s)
  - `strip_rub.jpg` (11.8-16.2 s, 5 fps)
  - `strip_feed.jpg` (16-19.2 s)
  - `strip_stubs.jpg` (19.6-21.4 s)
  - `strip_crane.jpg` (21.2-22.6 s)
  - `strip_loop.jpg` (27.4-32.3 s, 6 fps)
- Crops in `crops/`:
  - `toss.jpg`: the note flies in with no hand
  - `clientcheck.jpg`: no client in lines 1-4
  - `rub_feed.jpg`: fist vs fat, bite, feed
  - `lenspass.jpg`: f508-515
  - `clientblur.jpg`: f642-656, the self-flying paper man
  - `wides.jpg`, `rows.jpg` and `rowzoom.jpg`: the stall wide, the row shoes, the queue
- `grade.txt`: measure_still.py on 55 beat stills.

## Scores (1-10 vs the reference; 10 = as good as Grilled Ice)
| criterion | p1 | p2 | p3 | p4 |
|---|---|---|---|---|
| Hero recognition in one still, sound off | 3 | 6.5 | 7.5 | **7.5** |
| Asset fidelity and materials | 3.5 | 5.5 | 6.5 | **7** |
| Mechanism shown physically (strike, never-touches, rip, fat, feed, burn, five minutes) | 4.5 | 6.5 | 7 | **7.5** |
| Model-sheet and character continuity | 3 | 5 | 6 | **6.5** |
| World context and anchors | 4 | 5.5 | 7 | **7** |
| Hero size and composition vs the ref | 4 | 5 | 7 | **7.5** |
| Wides 5b-7a (highway bridge, queue, March, 7a) | 4.5 | 5.5 | 6 | **7** |
| Grade vs COMMON §5 | 5 | 5.5 | 7 | **7** |
| **Mean** | **3.9** | **5.6** | **6.75** | **7.1** |
| Glitch (G1 only) | – | – | 5 | **7** |

## First-time viewer, sound off, at phone size
- **0-2.4 s.** A smiling grey-haired grandma in a floral blouse sits on a blue stool. A forearm swings a brown oxford onto a grey brick with a paper doll on it. The camera pushes into a hand-and-shoe macro. Strong, clear hook. Her face leaves the frame at 0.6 s, so on "a grandma" (2.0-2.4) only the arm and shoe show.
- **3.7-5.2 s.** The shoe slams down. A green banknote **flies in from frame right with no hand** and lands beside a rusty can. I read "money appeared"; nobody paid.
- **5.5-7.7 s.** The same strike macro: shoe, paper man, pot of incense. Nobody else is there to be "not touched".
- **7.7-11 s.** The paper man with 陳大文 on it. The shoe hits. On "rips" he tears at the waist with a zigzag, on contact, and the legs slide off. Excellent.
- **12-16 s.** A paper tiger. A white strip with a pink streak (it reads as pork fat or bacon) is swept back and forth across its mouth by a **closed fist from the upper RIGHT** that never grips it. On "bite" the jaw is open, with red mouth, fangs and the fat wedged in. Reads.
- **16-19 s.** A hand from the upper left picks the torn halves off the brick and pushes them into the tiger's jaw. It flips the tiger into the can, and fire comes on "burn". Reads. At 17.0-17.1 a **giant blurred arm sweeps across the lens**.
- **20-21.3 s.** The brass pot: three tall lit sticks **burn down to stubs on camera** (20.1-20.5), with soft real smoke. "Five minutes" is now shown physically.
- **21.4-22.6 s.** The crane. **A fresh white paper man flies through the air by itself** onto the brick (f644-650). Then the stall wide under the soffit with a coach, a red sedan and railings. Both people are clear, above the caption.
- **23-26.5 s.** The column with MARCH 5. Row stalls at left, where grandmas raise brown shoes (24.9, 25.3). A standing queue along the railings, holding phones. No umbrellas.
- **27.5-32.2 s.** 7a from the client's side: the grandma by the big column, the heritage card top-right, clear of her face. Then 7b, the push back into the hook framing. **An intact paper man is back on the brick** with the same client. The loop is seamless.

## Earlier defects (visual-preview3.md; that report carries the p1/p2 list)
| # | p3 defect | p4 status | evidence |
|---|---|---|---|
| N1 | Rubber client arm, hand on the cloth | **FIXED** | No stretched limb in any frame. The client's arms are natural in the wides (22.3, 27.5, 28.5). But he has been removed from every close-up instead (see V1). |
| N2 | Frame-0 motion-blur ghost | **FIXED** | f0-f1 L1 = 0.0414, the same as f1-f2 (0.0413). f0 is visually clean (`g1` f0). |
| N3 | A second grandma-hand asset (waxy, no freckles) | **PARTLY** | Every macro hand is now the same freckled arm (`g5`, `g7`). But in line 3 it enters from the upper RIGHT, the client's side (12.4-16.0, `strip_rub`), while the strike and feed arms come from the upper left. No floral cuff is visible in lines 3-4. |
| N4 | Pork fat a white puck, no rub | **PARTLY** | It is now a glossy white strip with a pink streak, swept 5-6 strokes across the mouth, then wedged in the open jaw at 15.4-16.8 (`rub_feed.jpg`). But the "hand" is a closed fist hovering 1-3 cm to its right, never holding it, so lying across the mouth it reads like a gag or a bandage. |
| N5 | Torn halves reassemble; whole man glued to the flank | **FIXED** | The halves are lifted off the brick (16.1-16.9) and pushed into the jaw (17.1-18.3); half A with the name and face shows at the mouth at 18.3. Residual: at f508-510 the halves read as chunky white blocks, and the hand covers the jaw for most of the feed. |
| N6 | Banknote fills the bottom third | **FIXED** | About 4% of the frame, next to the can (4.2-5.2, 13-19). |
| N7 | Rope smoke | **FIXED** | Soft drifting wisps at 20.1-21.0 (`g8`). Grey wisps rise from the can in 7a. |
| N8 | Row stalls with no shoe | **FIXED (small)** | Brown shoes are raised overhead at 24.9 and 25.3 and held in the lap at 25.9-26.4 (`rowzoom.jpg`). Each is only about 1-2% of the frame height. |
| N9 | Floating umbrellas, merged clones, walking queue | **PARTLY** | No umbrellas and no merged bodies. The queue stands along the railings with phones. But it is one male model in hoodie-colour swaps (`rows.jpg` q24.2), and the nearest men at 26.4 look mid-stride. |
| N10 | Caption over the stall in 5b | **FIXED** | The stall is at about 0.55-0.6 H and the caption at 0.78 H, below it (22.3). |
| N11 | Fresh intact paper man in 7a after the burn | **NOT FIXED, now worse** | Still intact on the brick at 27.5-32.2, with no ash, served to the same client. It now arrives by **flying in on its own** during the crane (V5). |
| N12 | Shoe smears look like brown fur | **NOT FIXED (minor)** | 1.2, 5.9 and 10.3 still smear into a brown brush. The contacts are sharp. |
| p3 #10 | No shade in line 3, mean too high | **PARTLY** | The mean is in target now (0.39-0.44), but there is still no soffit-shadow edge, and warm is 75-84% (cap 70). |
| p3 N9 | Flat facades, coach not a double-decker | **NOT FIXED (minor)** | The same repeated window grid; a single-deck coach at 22.3. |
| G2 / G3 / fan (deleted per GAGS.md) | | **FIXED** | No T-pose: 5.0-7.1 stays on the strike macro. Queue heads don't track the lens (static facings 23.4 → 26.4). No fan at f0-1.3 or 29-32. No trace found. |

## New defects
| # | time | what is wrong | why it matters to a viewer | root cause |
|---|---|---|---|---|
| V1 | 0-21.4 (key beats 4.1-5.2 and 5.5-6.6) | **The client is never in a close-up.** "Six bucks": the note flies in from frame right with no hand (`toss.jpg`). "But she never touches them": only the shoe and the paper man; no knee, no cuff, no person (`clientcheck.jpg`). He first appears in the crane wide at 21.6. | The line's whole contrast is person vs paper. Without "them" on screen, "never touches them" is just words, and the payment is a self-flying bill. This was "FIXED" in p3 via the rubber arm; removing the arm also removed the client. | staging / camera (client seated 0.8 m from the brick, outside the macro; the note hand withdrew out of frame) |
| V2 | 0.6-2.4 ("a grandma" 2.0-2.4) | The push-in drops her face. On "grandma" there is only a forearm and a shoe. Her cheek is in the top-left only at 0-0.5 and 31.5-32.2. | The noun lands on a hand, not on the grandma. The script's 1a wants her grey head and cheek top-left on "grandma". | camera |
| V3 | 12.4-16.0 | **The rub arm enters from the upper right**, the client's side, as a closed fist that never grips the fat (`strip_rub`, `rub_feed.jpg`). | It breaks the "her arm always from the upper left" axis. A viewer can read the client doing the rub. A fist pushing a bar isn't fingers rubbing fat. | staging / mechanics (pinch-arm placement; fat parented beside the fist, not inside the fingers) |
| V4 | 17.0-17.1 (f510-513) | The pinch arm passes about 5-9 cm from the lens and fills about 60% of the frame as a blurred pink mass (`lenspass.jpg`). | A 4-frame flash of "something hit the camera" mid-feed, right on "She feeds it". | camera / staging (the arm path crosses the lens; the gate measured it and let it through) |
| V5 | 21.5-21.7 (f644-650), then 27.5-32.2 | **A fresh paper man flies through the air by itself** from grandma's knee onto the brick during the crane (`clientblur.jpg`). Then it sits intact through 7a/7b (N11). | A self-moving prop not in GAGS.md: a second accidental glitch that competes with G1. It also undoes the burn ("the villain is back"). | mechanics (the next_man key animates the prop with no hand) / script (7a should show ash, or a hand laying the new sheet) |
| V6 | 21.4-22.6 | The can is still in full flame after the stubs prove "five minutes" have passed. | Small continuity slip; it also makes the wide read "still burning now". | mechanics (fire key) |
| V7 | 20.1-21.3 | The empty brick fills the bottom 30-35% of the "five minutes" proof shot, defocused grey. | It competes with the pot. Minor. | camera |
| V8 | 27.5-29.5 | In 7a the mural column fills about 45% of the width. The stall is about 20% and grandma about 12% of the height. | The heritage line's hero is small next to the ref's tight single-person mid-shots. The director knows. | camera |
| V9 | lines 1b-5a | **Close-up p95 is short**: 0.70-0.83 at 4.6-5.2, 7.7, 9.0, 12.2-15.8, 16.8-19.0 and 20.2-20.6 (target 0.85-0.95). Warm is 73-84% through line 3 and 5a (cap 70). | No hot practical. The ref's coals and steam give every frame a bright point; ours goes flat red-on-red mid-film. | grade |
| V10 | 23.4-25.0 | Line-6 sat is 0.337-0.362 (target ≥ 0.38). | Slightly washed wides. | grade |

## Glitch (G1, GAGS.md)
**Score 7.**
- **Quiet and unforced.**
  - No fan, no showcase pose, no lit sleeve cut, no side-on reveal. The camera frames the strike every time, and nothing points at it.
  - In the hook (0.3-1.3) a short floral sleeve sits in front of her knee. Read fast, it is her arm.
  - In 7b (31.0-32.2) the forearm grows out of her lap and lifts the shoe high. At phone size this reads as "she's kicking her leg up". It's slightly confusing, and probably funny if noticed.
- **Doesn't distract from the line's fact.** The strike is always readable.
- **Marked down because** V5 (the self-flying paper man) adds a second, unlisted "rig accident". The film now has two glitches, which dilutes the "caught a mistake" feeling of G1.

## Grade (measure_still.py; COMMON §5 targets)
| shot | mean | p95 | sat | warm% | verdict |
|---|---|---|---|---|---|
| Hook 1a (0-3.7) | 0.398-0.426 | 0.865-0.893 | 0.449-0.543 | 58-71 | **In target.** Matches ref A1. |
| 1b note (4.2-5.2) | 0.364-0.441 | **0.745-0.848** | 0.46-0.58 | **66-80** | p95 low, warm high |
| "Touches" (5.9-6.6) | 0.402-0.466 | 0.852-0.870 | 0.41-0.46 | 64-70 | 6.6 mean over |
| Line 2 (7.7-10.8) | 0.352-0.421 | 0.746-0.934 | 0.41-0.52 | 51-78 | 7.7/9.0 p95 low; rip in target |
| Line 3 (12.2-15.8) | **0.371-0.437** | **0.781-0.813** | 0.45-0.60 | **73-84** | Mean FIXED (was 0.44-0.50); p95 low, too warm |
| Line 4 (16.3-19.0) | 0.358-0.448 | **0.696-0.835** | 0.44-0.59 | 62-74 | p95 low |
| 5a pot (20.2-20.6) | 0.444-0.455 | **0.728-0.749** | 0.445 | 70-77 | p95 low |
| 5b bridge (22.3) | 0.418 | 0.794 | 0.392 | 50 | Borderline p95 |
| Line 6 (23.4-26.4) | 0.316-0.437 | 0.789-0.901 | **0.337-0.49** | 47-60 | Sat low 23.4-25.0 |
| 7a (27.5-29.5) | 0.420-0.435 | 0.865-0.920 | 0.45-0.47 | 59 | In target |
| 7b (30.5-32.2) | 0.438-0.454 | 0.890-0.907 | 0.41-0.46 | 58-63 | Mean just over 0.44 |

## Loop
- f966 vs f0 L1 = 0.038, against a median 2 fps pair distance of 0.165: ratio **0.23**, better than p3's 0.34.
- Same framing. Only the ritual state differs: stubs vs tall sticks, and the tiger at bottom-right in f0. Seamless.

## Ref vs ours (pair.jpg)
- **Close-ups are at the ref's scale and material level.** Shoe leather, brick grain, tin rust, paper edges, the tiger cut-out and the fire are comparable to the ice-on-grill macros.
- **Two gaps remain:**
  - **No hot practical.** The ref always has glowing coals and steam, so its p95 sits at about 0.94; ours drops to 0.70-0.81 mid-film.
  - **The ref's people beats are tight mid-shots of one well-made person** (the tourist at 17 s, the vendor at 21 s). Ours puts the client only in wides, and 7a frames grandma at about 12% of the height behind a column.

## Top 3 changes (largest score gain)
1. **Put the client in the close-ups (V1, V2).** Staging and camera; lifts recognition, mechanism, continuity and anchors.
   - On "six bucks", his white-cuffed hand lays the note inside the frame.
   - On "never touches them" (5.5-6.6), frame his knee and resting hand at frame right in the same shot as the strike. Slide or widen to a medium; or seat him closer for the close-ups (it's a cheat no viewer will check).
   - Hold her face top-left through "a grandma" (2.0-2.4), e.g. finish the push at 2.5 s.
2. **Fix the line 3-4 hand (V3, V4).** Mechanics and camera.
   - The rub arm comes from the upper LEFT like every other grandma hand.
   - The fat sits IN the pinched fingers (contact visible), not beside a fist.
   - Show the floral cuff once.
   - Re-path the feed arm so it never comes within 25 cm of the lens.
3. **Ritual-state continuity and the hot practical (V5, V6, V9, N11).** Mechanics, script and grade.
   - Delete the self-flying paper man.
   - In 7a, show ash on the brick, or have her hand lay a fresh sheet on camera. Let the can die to smoke once the sticks are stubs.
   - Lift close-up p95 to ≥ 0.85 in lines 1b-5a with a real hot point (candle flame, glowing incense tips or a specular on the tin) and trim line-3 warm to ≤ 70%.

VERDICT: REWORK (no criterion ≥ 8; mean 7.1, up from 6.75; glitch 7)
