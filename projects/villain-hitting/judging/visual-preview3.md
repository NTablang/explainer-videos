# Judge: VISUAL FIDELITY & OBJECT TRUTH, preview 3
Candidate: `renders/villain-v3-preview.mp4`, EEVEE 720x1280, 16 spp, 30 fps, 967 frames, 32.23 s (checked with ffprobe). Primary ref: Grilled Ice Cubes.
This is a preview, so noise and resolution are not judged. Content, staging, object truth, continuity, gags and grade are.

Evidence (all in `judging/_visual_p3/`):
- Contact boards at 2 fps: `board_a.jpg` (0-15.5 s) and `board_b.jpg` (16-31.5 s).
- Beat grids from full-res stills: `g1.jpg` to `g9.jpg`. The stills themselves are in `beats/`.
- Ref vs ours, matched by beat: `pair.jpg`.
- 10 fps strips:
  - `strip_hook.jpg` (0-2.4 s)
  - `strip_g2.jpg` (5.3-6.9 s)
  - `strip_rip.jpg` (9.6-11.2 s)
  - `strip_feed.jpg` (16.4-18.8 s)
  - `strip_g3.jpg` (25.4-27 s)
  - `strip_loop.jpg` (29.6-32.2 s)
- Crops in `crops/`:
  - `client_6.4.png`: the rubber arm
  - `feed_17.3.png` and `fly_18.6.png`: the paper man is whole
  - `fat_pair.jpg`: pork fat and the halves on the brick
  - `queue_26.0.png`: G3, floating umbrellas
  - `row_24.7.png`: row grandma with no shoe
  - `stall_22.1.png`: the highway-bridge wide
  - `hook0_ll.png` and `f0_vs_last.jpg`: the frame-0 ghost, and the loop
  - `misc.jpg`: client hand on the cloth, pork fat, smoke ropes
- `grade.txt`: measure_still.py on all 43 beat stills.

## Scores (1-10 vs the reference; 10 = as good as Grilled Ice)
| criterion | p1 | p2 | p3 |
|---|---|---|---|
| Hero recognition in one still, sound off | 3 | 6.5 | **7.5** |
| Asset fidelity and materials | 3.5 | 5.5 | **6.5** |
| Mechanism shown physically (strike, never-touches, rip, fat, feed, burn) | 4.5 | 6.5 | **7** |
| Model-sheet and character continuity | 3 | 5 | **6** |
| World context and anchors | 4 | 5.5 | **7** |
| Hero size and composition vs the ref | 4 | 5 | **7** |
| Wides 5b-7a (highway bridge, queue, March, 7a) | 4.5 | 5.5 | **6** |
| Grade vs COMMON §5 | 5 | 5.5 | **7** |
| **Mean** | **3.9** | **5.6** | **6.75** |
| Gags (G1 / G2 / G3, graded separately) | – | – | **5.5** (5 / 7 / 4) |

## First-time viewer, sound off, at phone size
- **0-4 s.** A smiling grey-haired grandma in a floral blouse. A forearm swings a brown leather oxford down onto a grey brick with a paper doll on it. A red flower column, an altar and the concrete deck edge are behind. Strong hook.
- **4-5 s.** A white-cuffed hand lays a green banknote on the cloth. A blurred white pole sweeps across the frame.
- **5.5-6.3 s.** A wide oblique under the flyover: the client sits on a green stool in a perfect T-pose. Funny and clear. Just before and just after, **his arm is a 1-metre white tube stretched down to the cloth.**
- **7-11 s.** A big paper man with the name 陳大文. The shoe slaps him. On "rips" he tears at the waist with a zigzag tear and the legs slide off. Very clear.
- **12-16 s.** A huge smooth fist next to a paper tiger with a **white puck** in its mouth. On "bite" the jaw is open, with red mouth, fangs and the puck across them. It reads as a cookie or soap, not pork fat.
- **16.5-18.6 s.** The hand grabs the tiger. A **whole, un-torn paper man** lies along its flank. Both flip into the can. Fire on "burn".
- **20-21 s.** The brass pot with three short red stubs and three **solid white strings** rising (smoke).
- **22-27 s.** The stall under the deck, then a column with MARCH 5. Then a row of red pedestals with grandmas and clients, and a queue of identical men with **umbrellas hovering over them**, who briefly face the camera.
- **27.5-32 s.** The same grandma rig from behind and above, the heritage card at top right, then the descent back to the hook. The loop matches.

## Earlier defects (visual-preview2.md, which carries the p1 list)
| # | p2 defect | p3 status | evidence |
|---|---|---|---|
| 1 | Shoe ghost at 5.9 and 10.3 | **FIXED** | `strip_rip`: the contact at 10.3-10.4 is sharp, with the sole on the paper man. The tear appears at 10.5 and the halves are about 3 cm apart by 10.7, lit white. The hook contacts at 0.3-0.5 and 2.2-2.3 are sharp. Residual: mid-swing smears look like brown fur (4.4, 9.0, 10.2, 31.0; see L12). |
| 2 | Grandma's face smeared at frame 0 and on "grandma" | **PARTLY** | At 2.2 s ("grandma") the face is sharp and smiling, and frames f1-f3 are clean. **But f0 itself has a large translucent ghost** of her knee, leg and shoe-laces over the lower-left 30% (`f0_vs_last.jpg`; f0-f1 L1 = 0.036). See N2. |
| 3 | Arm from the upper left, young hands | **PARTLY** | Hook and line 2 (0-11 s, 16.5 s): a freckled forearm from the upper left. **12.5-18.4 s: a different arm**, smooth and waxy, with no freckles and no sleeve, entering from the top or top-right (`g4`, `g5`; 9.0 vs 13.7). See N3. |
| 4 | Client absent in prop shots | **FIXED, by a bad route** | The T-pose wide shows his whole body at 5.5-6.2. His white cuff is at frame right from 7 to 19 s. But that cuff is the end of a stretched arm resting on the cloth, not on his knee (N1). |
| 5 | Can reads as a cow-print cup | **FIXED** | A ribbed grey tin with a rolled rim and orange rust runs (`g6` 18.6, `misc` 19.3). |
| 6 | Pork fat reads as a pink eraser; jaw closed | **PARTLY** | The jaw now visibly jams open with fangs and a red mouth at 15.8 (good). But the fat is a **white puck with a tan edge** that is already in the mouth from 13.0. The fist pumps next to it and never holds or rubs it (`fat_pair.jpg`, `misc` 14.0). See N4. |
| 7 | Halves not fed into the jaw; grey; stray fold-stand | **PARTLY** | The fold-stand now goes into the can with the tiger (no yellow card left on the cloth at 28.8; FIXED). But the torn halves sit on the brick at 16.5, and a **whole paper man** is glued along the tiger's side from 17.0 to 18.6, not in its jaw (`feed_17.3`, `fly_18.6`). See N5. |
| 8 | Banknote | **FIXED (object)** | A green note with a portrait oval reads as money. It is now over-dominant in frame (N6). |
| 9 | Floating capsule, dominant altar | **FIXED** | — |
| 10 | No flyover shade in close-ups | **PARTLY** | The hook (0-3.7) is now in target, with the soffit edge top-right. The T-pose wide shows the deck. Lines 3-4 (12-16 s) are still evenly lit with no shadow edge, mean 0.44-0.50 (grade table). |
| 11 | Highway-bridge stall tiny; column dominates | **PARTLY** | The column is now at the left edge (FIXED). The soffit fills the top 30%, with a coach and a red sedan beyond the railings. The people are about 17% of frame height, and the "highway bridge" caption sits on top of them (N10). |
| 12 | March and queue unreadable | **FIXED** | "MARCH / 5" is big and unclipped at 24.2. The queue lines the railings. |
| 13 | 7a: no shoe, no ash | **PARTLY** | A brown shoe is in her hand and the strikes land on the brick (28.8-31). There is no ash. **A fresh intact paper man** lies on the brick after the burn, with the same client, so it reads as a continuity reset (N11). |
| 14 | Loop | **FIXED** | f966 vs f0 L1 = 0.082 against a median frame-pair distance of 0.245, a ratio of **0.34** (< 0.5 loops). Same macro composition. |
| N1 | Brown spike through the wide grandma's head | **FIXED** | No spike in 22.1, 24.7 or 27.5-29.5 (`g8`, `stall_22.1`). |
| N2 | Wide grandma is a different model | **FIXED** | The same light-grey perm, floral blouse and face at 27.5-32. |
| N3 | False-colour magenta skin | **FIXED** | Row and client skin is natural (`row_24.7`, `g8`). Only a slight red bounce on the client's cheek at 22.1. |
| N4 | Clone row, no swings | **PARTLY** | The rows vary in pose. But the nearest row grandma waves an **empty raised hand** (24.5-24.8), and the second is slumped face-down into her lap. **No shoe is visible anywhere in the row** (N8). |
| N5 | Pavement noise carpet | **FIXED** | Real paver bricks with grey bands in every wide. |
| N6 | Process small in frame | **FIXED** | The paper man spans 45-60% of frame width (7.7-11). The tiger is about 45% (13-16). The can and fire are about 35% (19). Comparable to the ref's process (`pair.jpg`). |
| N7 | Face smear on frame 0 and "grandma" | **PARTLY** | See row 2: "grandma" is fixed, f0 is not. |
| N8 | "Five minutes" stubs tiny | **PARTLY** | The pot is about 40% of frame width with three short red stubs. **The smoke is three solid white ropes**, not smoke (N7). |
| N9 | Flat facade; SUV taxi | **PARTLY** | The taxi is now a red sedan. The facades are still one repeated window grid. The "bus" is a coach, not a double-decker. |
| N10 | Card covers grandma's face | **FIXED** | The card sits top-right at 29.5-31 and her face stays clear (`g9`). |

## New defects
| # | time | what is wrong | why it matters to a viewer | root cause |
|---|---|---|---|---|
| N1 | 4.9-5.4, 6.3-6.7 (visible); 7.0-8.0, 13-15, 18.5-19.5 (cuff on the cloth) | **The client's right arm stretches to about 3x its length.** A white tube runs from his shoulder down to the cloth by the can (`client_6.4.png`). Afterwards his white-cuffed hand rests ON THE CLOTH in the work area: by the can at 7-8 s and gripping the burning can at 19.3. It is not on his knee. | It is NOT in GAGS.md. It sits right next to the T-pose, so G2 reads as "the rig is broken", not as a planted joke. He also seems to reach into the ritual, which muddies "she never touches them". | staging (his stool is about 1.1 m from the cloth while his hand target is on the cloth) + asset (the IK has no reach or stretch clamp) |
| N2 | f0 (0.000 s) only | **Frame 0 carries a motion-blur ghost**: a translucent smear of her knee, leg and gold laces over the lower-left 30%. f1 is clean. | Frame 0 is the thumbnail and the first impression. It looks like a render glitch. | mechanics (the motion-blur sample at f0 includes a pre-roll pose from f-1 or f-0.5 that differs) |
| N3 | 12.5-18.4 | **A second grandma-hand asset.** The rub, feed and drop hand is smooth, waxy and freckle-free, with no sleeve, entering from the top or top-right. The strike arm is freckled with a floral cuff, from the upper left. | Model-sheet break. The rub fist is as big as the tiger and looks like a doll's arm. | asset |
| N4 | 12.2-16.0 | **The pork fat is a white puck or cookie** with a tan rim. There is no white-fat-and-pink-meat read and no gloss. It sits in the mouth from 13.0 while the fist pumps beside it, so no rub is shown. | "Pork fat" is the line's oddest fact. The viewer sees "a fist punches a tiger that holds a biscuit". | asset (fat material and shape) + mechanics (fat not parented to the fingers; no rub strokes) |
| N5 | 16.5-18.7 | **The torn halves reassemble.** The two halves are on the brick at 16.5. A whole, un-torn paper man (head, arms, name, both legs, no zigzag) then appears glued along the tiger's flank and flips into the can whole (`feed_17.3`, `fly_18.6`). | The rip was the payoff of line 2. Undoing it on "your villain" is a visible continuity error, and the feed doesn't go into the jaw. | mechanics / asset (the feed uses the intact paper-man mesh, not halves A and B) |
| N6 | 12.0-18.0 | **The banknote fills the bottom 25-35% of the frame**, defocused green, under the tiger for about 6 s (`g4`, `g5`). | It competes with the hero. The caption sits on a green blob. A first-timer's eye goes to the portrait oval. | camera / staging |
| N7 | 20.0-21.2, 27.5-32.2 | **Incense smoke is solid white ropes** (opaque emissive curves) rising from the pot and the stubs (`misc` 20.4, `g9`). | It reads as white strings or noodles on the "five minutes" proof beat and through the payoff. | asset (curve geometry, not an alpha or volume wisp) |
| N8 | 24.3-25.2 | **Row stalls show no shoe-hitting.** The nearest row grandma holds up an empty open hand (a wave). The second is folded face-down into her lap. No shoes anywhere in the row (`row_24.7`). | "Hundreds" should show the ritual multiplied. It reads as people chatting beside red pedestals. | asset / mechanics (the row rig has no shoe prop; the swing pose is broken) |
| N9 | 23.0-26.9 | **Queue assets.** The umbrellas hover above heads with no hand on the handle. Clones interpenetrate (a seated and a standing man merge at frame right at 26.0). Everyone is in a mid-stride walk pose, not a waiting idle (`queue_26.0`). | "For hours" reads as "a crowd walking past". The floating umbrellas look like sloppy glitches (not listed) and weaken G3. | asset / staging |
| N10 | 22.0-22.6 | The "highway bridge" caption sits over the stall: both people's legs, the cloth and the can. | The one wide that proves "under a highway bridge" has its people half covered. | captions / layout (or camera: put the stall at 0.55-0.65 H) |
| N11 | 27.5-32.2 | A **fresh intact paper man** is on the brick in 7a/7b, served to the same white-shirt client, with no ash. | A first-timer reads "the burned villain is back", a continuity reset. The V3-plan intent (the next customer) isn't shown. | staging / script (a different client, or ash plus a fresh sheet being laid down) |
| N12 | 4.4, 9.0, 10.2, 31.0 | Mid-swing shoe smears render as a **brown fur or brush** shape. | Minor: the contacts are sharp. But the smears are big at 4.4 and 31.0. | mechanics (angular speed vs shutter) |

## Gags (GAGS.md, graded separately)
| gag | score | evidence |
|---|---|---|
| G1 floating shoe arm (0-11 s, 30-32 s) | **5** | The detached forearm with a hollow, cleanly cut floral sleeve ring is there (f1, 0.4 s, 1.2 s). Her real hand rests on her knee and the fan is at her chest. But the cut end sits in front of her knee and her shoulder is out of frame, so at phone size it reads as "her arm crossing behind her knee". In line 2 (7.7-10.4) the cut is never shown, and it is just an arm from the top-left. It needs one beat where the gap between the cut and her real shoulder is unmistakable (≥ 0.5 s, side-on). |
| G2 T-pose client (5.5-6.2 s) | **7** | Sharp, his whole body in a wide oblique under the deck, held about 0.75 s, a clean snap at 6.3. It reads instantly and is funny. It is marked down because the rubber arm (N1) bookends it, so it looks like part of a broken rig rather than one deliberate joke. |
| G3 queue stares (25.8-26.7 s) | **4** | The heads do turn to the lens (`queue_26.0`). But the faces are about 2% of frame height, the camera is still settling from a whip, and the floating umbrellas and merged clones (N9) make the whole shot look broken. A first-timer at phone size probably misses the stare. |

## Grade (measure_still.py; COMMON §5 targets)
| shot | mean | p95 | sat | warm% | verdict |
|---|---|---|---|---|---|
| Hook 1a (0.0-3.7) | 0.393-0.423 | 0.834-0.899 | 0.455-0.468 | 55-58 | **In target.** Matches ref A1 (0.391 / 0.941 / 0.466 / 54). |
| 1b note (4.4-5.2) | 0.478-0.484 | 0.88-0.91 | 0.30-0.42 | 53-75 | Mean over 0.44. Sat 0.30 at 5.2. |
| G2 wide (5.9-6.4) | 0.352-0.423 | 0.86-0.87 | **0.25-0.44** | 48-49 | Sat 0.25 at 6.4 (grey soffit plus a washed street). |
| Line 2 paper man (7.7-11.0) | 0.330-0.391 | 0.76-0.91 | 0.41-0.56 | 46-78 | Mean under 0.36 at 9.0 and 10.3, and p95 0.76 at 7.7 and 9.0. Close. |
| Line 3 tiger (12.2-15.8) | **0.441-0.498** | 0.81-0.86 | 0.40-0.47 | 59-74 | **Too bright and flat**: the mean is over the 0.44 cap at every beat. No shade edge. |
| Line 4 feed and burn (16.5-19.0) | 0.365-0.470 | 0.73-0.88 | 0.44-0.55 | 56-73 | OK. p95 is low at 18.6 (0.73). |
| 5a pot (20.4-21.0) | 0.360-0.411 | **0.74-0.77** | 0.52-0.61 | 65-72 | p95 is low. Sat is high at 21.0. |
| 5b bridge (22.1-22.5) | 0.420-0.433 | **0.77-0.81** | **0.378-0.379** | 47-48 | p95 is borderline and sat is just under 0.38. |
| Line 6 (23.4-26.4) | 0.361-0.451 | 0.755-0.917 | 0.38-0.45 | 43-59 | **FIXED** (p2 was 0.30). p95 0.755 at 24.2. |
| 7a (27.5-29.5) | 0.394-0.423 | 0.88-0.89 | 0.43-0.49 | 47-53 | In target. |
| 7b (30.2-32.1) | 0.404-0.436 | 0.88-0.91 | 0.43-0.48 | 51-55 | In target. |

Bottom line: hot highlights now reach p95 0.87-0.92 in the hook, 7a and 7b (p2 peaked at 0.85). The line-3 tabletop is still over-lit at mean 0.44-0.50, with no flyover shadow. The 5a and 5b wides lack a p95 highlight.

## Ref vs ours (pair.jpg)
- **Close-ups are now at about the ref's scale.**
  - Paper man, tiger, can and fire each fill 35-60% of the frame, like the ref's ice-on-grill.
  - Material richness (shiny tin, paper edges, brick grain) is near the ref.
  - The ref's continuous smoke and steam plus glowing coals give every frame a hot practical. Ours has one fire beat and rope smoke.
- **Wides fall behind.** The ref's crowd and twist beats are tight on one well-made person. Ours go wide onto clone crowds whose flaws show (floating umbrellas, merged bodies, no shoes in the row).

## Top 3 changes (largest score gain)
1. **Kill the rubber client arm at source** (staging + rig). Fixes N1 and lifts G2 and continuity.
   - Place his stool so his knees are about 0.3 m from the cloth (as in the script's prop plan), or move his hand target to his knee.
   - Clamp IK stretch to the rest length.
   - Have his cuff rest on his knee, never on the cloth or the can.
   - Then G2 is the only body glitch in the scene and reads as a joke.
2. **Make line 3-4 object truth match the words** (asset + mechanics + camera). Fixes N3-N6 and the line-3 grade.
   - Use ONE freckled, floral-cuffed grandma hand for every macro.
   - Make the pork fat a real glossy white strip with a pink meat streak, held in her fingers and rubbed 3-4 strokes on the closed mouth, then wedged as the jaw opens.
   - Feed the two TORN halves (zigzag visible) into the open jaw, not a whole paper man.
   - Move the banknote out of the bottom third.
   - Drop line-3 exposure to a mean of about 0.40, with a visible soffit-shadow edge.
3. **Clean up the wide-life assets and the gags around them** (asset + staging). Fixes N7-N9, N2, N11 and G1/G3.
   - Parent the umbrellas to hands, remove clone interpenetration, and give the queue waiting idles. Frame G3 so faces are ≥ 5% of frame height when they turn.
   - Give the 2 nearest row grandmas shoes and visible swings.
   - Replace the rope smoke with soft alpha or volume wisps.
   - Render f0 with no pre-roll pose jump.
   - Give G1 one side-on beat that clearly shows the gap between the cut sleeve and her shoulder.
   - In 7a, show ash plus a new client, or drop the fresh paper man.

VERDICT: REWORK (no criterion ≥ 8; mean 6.75, up from 5.6; gags 5.5)
