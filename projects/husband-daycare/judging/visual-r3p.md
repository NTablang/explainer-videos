# Judge, round 3 preview: VISUAL FIDELITY & OBJECT TRUTH (husband-v3b-preview.mp4, 33.07 s, 720x1280, 16 spp)

Judged on content, staging, contact, props, grade and how loud the uncanny moments are. Resolution and render noise were ignored.
Reference bar: carts_pjuluvda0NU (primary), plus refs/UNCANNY.md §2-§5 and the REFS.md targets.

**Evidence** (all in `judging/work_visual_r3p/`):
- Every frame at 30 fps: `f30/` (file N+1 = frame N).
- 4 fps uncanny sheets of the whole video: `sheet4_0..5.jpg` (6 s per sheet, timestamped).
- Boards: `key/b_hook.jpg`, `b_hook2.jpg`, `b_fee.jpg`, `b_beer.jpg`, `b_scared.jpg`, `b_childcare.jpg`, `b_hands.jpg`, `b_end.jpg`, `garden.jpg`.
- 10 fps strips: `key/st_rope1.jpg`, `st_rope2.jpg`, `st_feet.jpg`, `st_waist.jpg`, `b_swipe521.jpg`, `b_blob.jpg`.
- Crops: `key/crop_receipt.jpg`, `crop_wife_stairs.jpg`, `crop_beers.jpg`, `crop_hands.jpg`, `crop_lead.jpg`, `crop_hip.jpg`, `crop_end.jpg`, `crop_badge.jpg`.
- Beat-matched reference | ours boards: `key/pairs1.jpg`, `key/pairs2.jpg` (carts frames in `ref/`).
- Grade: `measure_still.txt` (stills in `stills/`).
- Flash trace: `luma_end.csv` (YAVG per frame, 28.5-33.07 s).

## r2 defects: status in v3
| # | r2 defect | status | v3 evidence |
|---|---|---|---|
| 1 | Wife's coat lapels crumpled (thumbnail) | **FIXED** | f0, f49 (`b_hook.jpg`): clean lapels and buttons. A new coat problem is on the stairs (U1) |
| 2 | Hook hands hover, the hold breaks at 3.4 s | **PARTLY** | The hand-hold was re-staged out, so nothing hovers or breaks. But nothing is handed over either: the minder's open palm is held out toward the *wife* from f0 to f55 and Klaus just stands there. "She handed her husband" is no longer shown (D1) |
| 3 | Receipt hidden behind the note; wife never takes it | **PARTLY** | The ticket is now a separate white card (f85-100, `crop_receipt.jpg`), and the wife holds it at f98-100. Only a partial "7" is legible at f98, and the card is about 4% of frame width. At f92, on RECEIPT, the two palms overlap with the card behind them |
| 4 | Handbag through hands | **FIXED** | No intersection anywhere from 0 to 4 s |
| 5 | NOX sign blank or flickering | **FIXED** | "NOX BAR · HAMBURG" is sharp at f165 and f180 |
| 6 | Grey placeholder exterior, SHOP never shown | **NOT FIXED** | f165 and f180: the same grey facade with white and green blocks. There is no boutique and no shoes. From 7 to 9.6 s, on "could shop in peace", the picture is the garden |
| 7 | Frozen RC man fused to the car | **FIXED** | f800-830: BEN sits on a stool with the remote, and the car drives on the floor |
| 8 | FEE note into the jar | **FIXED** | f335-345: the red note drops into the jar under a readable "10 € Aufbewahrung" sign |
| 9 | Ruler-straight arm on the sticker press | **FIXED** | f375-390: the forearm comes in at an angle with the hand on the sticker. "KLAUS" reads at f405 |
| 10 | BEERS never delivered; one bottle tipped | **PARTLY** | f440-460 (`crop_beers.jpg`): she carries two bottles and sets them upright on the counter. But they are about 2% of frame, behind her arm, not at his elbow, and he never touches them |
| 11 | Uwe's hoodie wipes the lens at f453-468 | **FIXED** | f450-470: Uwe enters at frame right with no wipe |
| 12 | SCARED ambiguous, door not in frame | **PARTLY** | f480-560: the door and glass are now in frame top-right, with Uwe's wife's silhouette at f480-495, and both men wring their hands. But at f510 Klaus has raised brows and a closed-mouth smile, and Uwe is neutral. Klaus only reads as worried from f560 to f600, after the line ends |
| 13 | Body occluding the certificate on "childcare" | **FIXED** | f618: URKUNDE, gold seal and teddy are unobstructed (about 12% of frame width), with no body wipe from 20.5 to 21.0 s |
| 14 | HANDS: A-pose, nobody holds hands | **FIXED (contact) / readability weak** | f670-705 (`crop_hands.jpg`): seen from behind, her bent arms join each man's hand at the hip (the UNCANNY rule-2 staging), and there is no A-pose. Each joined pair is about 1% of frame, so at phone size it reads as "three people standing in a row" |
| 15 | "She led them": no hands, leader unclear | **PARTLY** | f745-780: she holds the unhooked rope end at the post and walks ahead. But Klaus's hand rests on her waist (N1') and the orbiting camera makes the direction of travel unclear |
| 16 | Body over the RC man | **FIXED** | f800-830 is clean. A new double-exposure blur pass of Klaus and Uwe crosses at f786-790 (30% of frame, 0.15 s) |
| 17 | toy CARS on Klaus's back | **FIXED** | Beetle plus grinning BEN for about 1.5 s |
| 18 | Camera flies through reporters | **FIXED** | No fly-through. There is a short blurred pass of Klaus at the sofa at f840 |
| 19 | Lampshade fills the top third | **FIXED** | The lamp is about 8% at the top edge (f900, f985) |
| 20 | Uwe sunk into the sofa | **NOT FIXED** | f960-992 (`crop_end.jpg`): Uwe is perched on the back edge with his left forearm buried in the seat cushion, held for the whole final hold |
| 21 | Reporters vs husbands, flashes | **WORSE** | v2 showed 6 reporters. In v3 at f930 (OUTNUMBERED) only 2 reporter faces are visible (blue-coat photographer, TV cameraman), with extra legs cut off at the right edge. At f985 there is 1 photographer plus a sliver of the minder, against 3 husbands, so the picture says the opposite of the line. There are 2 flash bursts (31.00 s +35.7 Y, 31.90 s +37.3 Y), down from 6 |
| 22 | Teddy ID badge is a blank chip | **NOT FIXED** | f900 (`crop_badge.jpg`): a blank white strip at her waist, with no teddy and no lanyard |
| N1 | Uwe's hand on the minder's backside | **PARTLY** | Uwe's hand is gone. Now **Klaus's** open hand lies flat on her waist and hip from f756 to f764 (25.2-25.5 s, on ROPE f764), then hovers at her back until about f776 (`crop_hip.jpg`, `st_waist.jpg`) |
| N2 | Mirrored "ƎH" lettering outside | **NOT FIXED** | f165 and f180: "ƎH" and "HE" bands behind the wife |
| N3 | Reused rigs in the finale | **PARTLY** | The blue-coat photographer has a different face at f930 (dark hair). At f985 her brown bob still echoes the wife's. Too few reporters are visible to check the rest |
| N4 | Card-table corner in the final hold | **FIXED** | f960-992: no table corner. The sofa is the bottom-left mass |
| N5 | Tipped beer bottle | **FIXED** | The bottles stay upright at f460, f590 and f618 |
| N6 | Dead yaw across a dark panel | **PARTLY** | 6.2-6.6 s is still a blurred sweep across the dark panel and the minder's head, but it now reads as a motion-blurred whip, which is in genre |
| N7 | Black ceiling over 35-40% on SCARED | **PARTLY** | f510: the dark top is about 13% and the door is in frame |

**Count: 15 FIXED, 9 PARTLY, 4 NOT FIXED, 1 WORSE** (29 rows: r2 rows 1-22 and N1-N7; row 14 counted as FIXED).

## Scores, v2 → v3 (1-10 vs the reference)
| criterion | v2 | v3 | one-line reason |
|---|---|---|---|
| Object truth: every stressed word proven | 6 | **6** | 7 proven (HAMBURG, HUSBANDS, FEE, NAME, CHILDCARE, TOY CARS, SIX). 6 partial (STRANGER, RECEIPT, BEERS, SCARED, HANDS, VELVET ROPE). 2 missing: SHOP and **OUTNUMBERED** (the payoff line now shows fewer reporters than husbands) |
| Contact and collision integrity | 5 | **7** | No A-pose, no ruler arm, no tipped bottles, real hand joins. Left: palm merge at f92, Klaus's hand on her waist at f756-764, Uwe's arm in the cushion (final hold), sofa extra merged into the backrest (7-9.6 s) |
| Staging and readability | 6 | **6** | Lens wipes are mostly gone. But proof props are tiny (bottles 2%, joined hands 1%, ticket 4% of width; carts holds its hero prop at 15-40%). Klaus walks after his wife and his head crosses the lens bottom-left (5.0-6.0 s). The rope beat's direction is unclear, and reporters are cropped out |
| Character performance and expression | 5 | **6** | Hand-wringing and Klaus's late worry (f560-600) work. Faces are mostly mild smiles, and on SCARED f510 Klaus smiles. 16.5-19 s is a static two-man line-up facing the lens |
| Asset quality and recognisability | 6 | **6** | Coat fixed. Still: blank badge and mirrored exterior lettering. The wife's coat shades to skin on the stairs (reads as a bare back). There is a chevron seam mark on the minder's back (f666-705) |
| World and set dressing vs the reference | 6 | **6** | The desk and garden are nicely dressed. The exterior is a placeholder, and the room is sparse next to carts' packed aisles |
| Grade and light | 7 | **7** | Most stills are in range. f618 is still dark (mean 0.260). f750 and f817 are flat and very warm (p95 0.654 / 0.642, warm 78% / 75%). The end hold's p95 is 0.661, below the 0.71 floor and lower than v2's 0.683 |
| Captions (visual look) | 8 | **8** | Unchanged: white bold, outline, about 0.78 H, 1-3 words |
| Thumbnail (frame 0) | 6 | **5** | The coat is clean now, but frame 0 is a static wide of three standing people with an open palm. It has no act in progress and no hero prop (carts' frame 0 is mid-action at 40% of frame) |
| Glitch (GAGS.md: Klaus's feet slide, 24.9-26.15 s) | 6 | **7** | `st_feet.jpg`: Klaus (about 12-15% of frame, mid-ground) holds a fixed stance while translating. It is unforced and no caption names it. But the orbiting low camera partly masks the slide, and Klaus's own hand on her waist (25.2-25.5 s) breaks the "nothing else off-model" window |
| **Uncanny loudness** | (v2d: 9 LOUD) | **9** | **0 LOUD accidents.** 11 SUBTLE moments, 3 of them borderline (U1, U5, U9). By the formula that is 10. I take 1 off because the gaffe window (22.9-29.2 s) contains a second off-model touch on the stressed word ROPE |

**Overall: about 6.6/10 (v2 about 6.1).** The tone problem the user flagged is solved: nothing reads as a broken rig at phone size.
What's left is object truth and readability:
- The payoff (OUTNUMBERED) regressed.
- SHOP and the hook's hand-off are still not shown.
- The proof props are too small to read at phone size.

## Uncanny loudness: every off-model moment (4 fps sheets `sheet4_0..5.jpg`)
| # | time (dur) | what | % frame | on stressed word | camera / caption / SFX pointing | rating |
|---|---|---|---|---|---|---|
| U1 | 4.3-5.0 s (0.7) | The wife's camel coat shades to skin tone on the stairs, with a spine crease and shoulder blades: it reads as a bare back (`crop_wife_stairs.jpg` f142, f150) | 5 | no ("walked out") | no | SUBTLE (borderline: a "wait, is she…?" on re-watch) |
| U2 | 0.0-1.8 s | Minder's open palm held out in the air toward the wife, no contact | 3 | STRANGER f49 | caption | SUBTLE (reads as a "this way" gesture) |
| U3 | 3.07 s (0.2) | Minder's and wife's palms overlap or merge at the receipt hand-off | 3 | RECEIPT f92 | caption | SUBTLE |
| U4 | 7.2-9.6 s (2.4) | Navy-hoodie sofa extra's torso merges down into the sofa backrest (`garden.jpg` f240-285), out of focus | 4 | HUSBANDS / SHOP | no | SUBTLE |
| U5 | 17.37-17.43 s (2 frames) | **Pop:** Uwe's arms snap from chest-wringing to straight down (f521-523, motion-smeared arm), then stand stiff at his sides to 19 s | 8 | 11 frames after SCARED f510 | no | SUBTLE (borderline: hero, centred) |
| U6 | 15.6-19.0 s | Both men's hands wring or hover in front of the chest with no beer in them | 4 | SCARED | caption | SUBTLE (reads as nervous wringing) |
| U7 | 19.8-20.3 s | Minder's crooked hand-on-hip and arm-behind-back pose | 6 | no | no | SUBTLE |
| U8 | 21.0 s (0.2) | Klaus's and Uwe's hands interlock as they walk past each other (`crop_hands.jpg` f630) | 2 | CHILDCARE (assistant) | no | SUBTLE |
| U9 | 25.2-25.9 s (0.7) | **Klaus's open hand flat on the minder's waist** (f756-764), then hovering at her back, instead of holding her hand | 1-2 | **ROPE f764** | no | SUBTLE (borderline in tone: it echoes v2's N1) |
| U10 | 24.9-26.15 s (1.25) | **GAGS.md gaffe**: Klaus's feet glide without stepping | 12-15 (body) | after VELVET, before "grown men" | no | SUBTLE (intended) |
| U11 | 30.0-33.07 s (3.0) | Uwe perched on the sofa back edge, left forearm sunk into the seat cushion. The minder stands frozen among the reporters in the background | 3 | OUTNUMBERED / "the husbands" | flash SFX at 31.0 | SUBTLE (borderline: it is the last frame) |

**LOUD: 0. SUBTLE: 11 (3 borderline). GAGS.md gaffe present and subtle.**
Off-model moments on a stressed word: 6 of 11 (refs: 4 of 36). They are all small (1-8%), so none of them reads loud.

## Stressed words at the frame
| word (frame) | v3 on screen | verdict |
|---|---|---|
| STRANGER f49 | Wide 3-shot: minder in a plain black top offers her palm to the wife. Klaus smiles. Nothing is handed over | partial |
| RECEIPT f92 | White ticket between overlapping palms. A partial "7" at f98; the wife holds it at f100 | partial |
| HAMBURG ~5.5 s | "NOX BAR · HAMBURG" sharp | proven |
| SHOP ~8.3 s | Garden. No shop anywhere | **missing** |
| HUSBANDS ~7 s | Sofa backs, TV football, card table | proven |
| FEE f335 | Note into the jar, sign readable | proven |
| NAME f387 | KLAUS sticker pressed on, natural arm | proven |
| BEERS f450 | Two upright bottles on the counter, about 2% of frame | partial |
| SCARED f510 | Door in frame, hand-wringing. Klaus smiling, Uwe neutral | partial |
| CHILDCARE f618 | URKUNDE with seal and teddy, clean | proven |
| HANDS f687 | Joined hands from behind at the hip, about 1% each | partial (correct but small) |
| VELVET ROPE f750/764 | Red rope on the floor, she holds the end at the brass post. Klaus's hand on her waist | partial |
| TOY CARS f817/827 | Beetle plus BEN with the remote | proven |
| SIX f851 | Clock at 6:00, about 40% of frame width | proven |
| OUTNUMBERED f930 | 3 husbands vs 2 visible reporters. Only 2 flashes in the whole finale | **missing (contradicted)** |

## New defects (timestamp, what's wrong, why it matters, root cause)
- **D1. 0-1.8 s: the hook no longer shows her handing over her husband.**
  - The minder's palm reaches toward the wife, and Klaus is never touched.
  - Why it matters: the first-line verb has no picture, and frame 0 has no act in progress.
  - Root cause: **staging**. Re-staged to avoid hand contact instead of cropping to a macro, which UNCANNY rule 1 allows.
- **D2. 3.8-6.0 s: Klaus turns and follows his wife to the stairs.**
  - His blurred head then crosses the bottom-left 10-15% of the frame at 5.0-6.0 s, looking at the lens.
  - Why it matters: it reads as "the husband leaves too", which contradicts "she walked out" and leaves him behind. It is also a foreground occluder on HAMBURG.
  - Root cause: **staging** (Klaus's walk path).
- **D3. 30.0-33.07 s: reporters are cropped out of the payoff frame** (see row 21). WORSE than v2.
  - Root cause: **camera** (C8 aim and FOV), plus **staging** (reporters placed east and off-frame).
- **D4. 4.3-5.0 s: the wife's coat reads as bare skin on the stairs** (U1).
  - Root cause: **asset/grade**. The coat albedo and SSS are too close to skin under the warm stair light.
- **D5. 26.2-26.35 s: Klaus and Uwe pass the lens as a double-exposure blur**, covering 30% of frame.
  - Root cause: **camera** (the low follow passes through their path).
- **D6. f800-830: a blurred brass-post knob sits in the bottom-right corner** on "raced toy cars", about 5%.
  - Root cause: **camera/occluder**.
- **D7. 22.3-23.4 s: HANDS is shown from behind at hip height with the camera at standing height.**
  - The joined hands are about 1% of frame, so a sound-off viewer sees three backs.
  - Root cause: **camera** (too high and too wide for the proof).

## Grade (gates/measure_still.py; interior target: mean 0.30-0.42, p95 0.71-0.85, sat 0.44-0.56, warm 38-56 %)
| still | mean / p95 / sat / warm % | vs target |
|---|---|---|
| f0 thumb | 0.385 / 0.762 / 0.359 / 51.5 | ok (sat low) |
| f49 | 0.359 / 0.753 / 0.371 / 46.6 | ok (sat low) |
| f92 | 0.353 / 0.725 / 0.373 / 47.2 | ok (sat low) |
| f165 door | 0.366 / 0.832 / 0.489 / 41.4 | ok |
| f240 garden | 0.319 / **0.620** / 0.562 / 62.5 | p95 low, warm high |
| f335 fee | 0.324 / 0.817 / 0.369 / 43.1 | ok (sat low) |
| f387 name | 0.434 / 0.801 / 0.311 / 41.0 | mean slightly high, sat low |
| f450 beers | 0.300 / 0.734 / 0.396 / 51.4 | ok |
| f510 scared | 0.326 / 0.760 / 0.500 / 42.5 | ok (improved from v2's 21% warm) |
| f618 certificate | **0.260** / 0.746 / 0.474 / 41.7 | **dark** (v2 0.248) |
| f687 hands | 0.310 / **0.670** / 0.398 / 47.3 | p95 low |
| f750 rope | 0.396 / **0.654** / 0.309 / **78.1** | flat, very warm |
| f817 toy car | 0.358 / **0.642** / 0.406 / **75.3** | flat, very warm (v2 0.601 / 78%) |
| f851 clock | 0.410 / 0.863 / 0.481 / 54.4 | ok |
| f930 flash | 0.488 / 0.840 / 0.321 / 60.6 | flash frame |
| f985 end hold | 0.304 / **0.661** / 0.493 / 56.2 | p95 below the floor (v2 0.683) |

## Reference | ours, by beat (`pairs1.jpg`, `pairs2.jpg`)
- **Hand-off.** Carts "hired actors" (21.3 s) is a chest-up two-shot with the cash at about 10% of frame, held in a hand.
  - Our RECEIPT f92 is a full-body wide with the ticket at about 1% of frame.
- **Problem beat.** Carts "too weak" (14 s) puts one hero at 50% of frame with an expression.
  - Our SCARED f510 is two full-body men at about 15% each with mild faces.
- **Prop.** Carts "more items" (30.5 s) fills 40% of frame with the hero prop.
  - Our HANDS f687 shows three backs, with the proof at 1%.
- **End.** Carts ends on the hero and cart at 60% of frame.
  - Our end hold is a high wide with the subject (reporters) cropped out.
- **Pattern:** ours is now clean in tone, but the camera stays at "room" distance. Carts cuts in to the prop on every proof word.

## Top 3 changes that would raise the score most
1. **Rebuild the OUTNUMBERED payoff (f880-992).**
   - Widen C8 to 24 mm and pull the camera about 1 m further east (or yaw about 15 deg right) so that at f930 and f985 at least 5 reporters are fully in frame around 3 husbands: 2 on the north end of the sofa, 2 behind it, and the TV camera and boom at the south end.
   - Fire 4 or more flashes between f924 and f975 (currently 2).
   - Seat Uwe on the cushion with both hands on his knees, out of the seat (f900-992).
   - Re-texture the minder's waist chip as a teddy badge on a lanyard.
   - Lift the end-hold key light so p95 is at least 0.72.
2. **Make the proof props read at phone size by moving the camera, not adding objects.**
   - Push to 60-70 mm or dolly in on:
     - RECEIPT f85-100: ticket "17" at 8% or more of frame width, in the wife's fingers, over the shoulder from behind the minder.
     - BEERS f440-462: bottles at 6% or more of frame, set by Klaus's elbow, Klaus's hand closing on one.
     - HANDS f670-705: camera at hip height (0.9 m), 3/4 from behind, joined hands at 5% or more each.
   - On SCARED f500-520, drive Klaus's worried brows-up/mouth-tight shape on the word (it currently lands at f560).
   - At f745-785, replace Klaus's hand on her waist with his hand in hers (Child-of to her left hand), so the gaffe window is clean apart from his sliding feet.
3. **Finish the exterior and the hook.**
   - Replace the grey "ƎH/HE" facade band (seen f150-190) with an unmirrored lit boutique window (shoes on pedestals, bags), and have the wife turn toward it from f175 to f195 (SHOP).
   - Open on a macro at f0-50: the wife's camel sleeve with ring places Klaus's limp wrist into the minder's palm, cropped at the forearms (UNCANNY rule 1). Then pull out.
   - Keep Klaus planted at the stair foot looking up from f110 to f190, instead of walking after her (D2).
   - Darken the coat albedo or add a fabric normal on the stairs (f125-160) so it can't read as skin.

VERDICT: REWORK
