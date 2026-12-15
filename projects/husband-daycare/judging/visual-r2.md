# Judge, round 2: VISUAL FIDELITY & OBJECT TRUTH (husband-v2.mp4, 33.07 s, 1080x1920, 16 spp)

Judged on content, staging, contact, props and grade. Render noise was ignored. Reference bar: carts_pjuluvda0NU (primary) plus the REFS.md targets.
`renders/side-by-side-v2.mp4` was a 48-byte placeholder when judging started, so I built my own beat-matched reference|ours boards.

**Evidence** (all in `judging/work_visual_r2/`):
- 10 fps frames: `f10/`.
- 2 fps sheets: `sheet_0..3.jpg`.
- Full-res stills on the stressed-word frames: `key/k_*.jpg`, boards `kb1..8.jpg`.
- 10 fps strips: `st_hook.jpg`, `st_fee_beer.jpg`, `st_door.jpg`, `st_hands_rope.jpg`, `st_toy_end.jpg`, `st_feet.jpg`.
- Crops: `crop_coat0.jpg`, `crop_receipt.jpg`, `crop_f110.jpg`, `crop_door.jpg`, `crop_beers.jpg`, `crop_hands.jpg`, `crop_end.jpg`.
- Beat-matched reference|ours boards: `pairs1.jpg`, `pairs2.jpg`. The carts frames are `work_visual/ref2`.
- Grade: `measure_still.txt`.
- Flash trace: `luma_end.csv` (per-frame YAVG from 28.5 to 33.07 s).

## Preview-1 defects: status in v2
| # | preview1 defect | status | v2 evidence |
|---|---|---|---|
| 1 | Wife's coat lapels crumpled or torn, f0-57 (thumbnail) | **NOT FIXED** | `crop_coat0.jpg` at f0: the lapels are still folded and torn. Also visible at f20 and f49 |
| 2 | Klaus's and the minder's hands hover, never holding (1.5-4.5 s) | **PARTLY** | Hands touch from f43 to about f100 (`kb1`, `kb2` f49/f60/f75/f92). From 3.4 s they are apart: open palms about 10 cm apart at f110 (`crop_f110.jpg`) through 4.5 s (`st_hook.jpg`), right on "and walked out" |
| 3 | No receipt and no visible €10 note | **PARTLY** | The €10 note is now big and readable ("10 EURO", about 20% of the frame width, f92 `crop_receipt.jpg`). The white ticket ("NOX BAR") is stacked *behind* the note, so its number can't be seen. The wife never takes it: she has already turned by f96 |
| 4 | Handbag sweeps through hands at 3.0-3.3 s | **FIXED** | `st_hook.jpg` 3.0-3.6 s: no intersection |
| 5 | NOX sign blank or flickering at 5.3-5.6 s | **FIXED** | Every 10 fps frame from 5.2 to 5.9 s reads "NOX BAR · HAMBURG" (`st_door.jpg`, `crop_door.jpg`) |
| 6 | Grey placeholder exterior: SHOP never shown | **NOT FIXED** | f175 `crop_door.jpg`: a flat grey facade, white and green blocks, and a band of **mirrored** lettering ("ƎH", "HE"). There are no shoes, no lit boutique window, and the wife is still inside the door |
| 7 | Frozen olive-sweater man with the RC car fused to his foot (7.5-10.3 s) | **FIXED** | The garden at 7-10 s reads as seated men watching TV and playing cards. The RC man sits on a stool with the car on the floor (26.3-27.7 s) |
| 8 | FEE: note not seen going into the jar; "10 €" sign blocked | **FIXED** | 11.0-11.2 s (`st_fee_beer.jpg`): the red note drops into the jar. At f335 the "10 € Aufbewahrung" sign is unblocked and readable |
| 9 | Ruler-straight arm on the sticker press | **NOT FIXED** | 12.6-13.0 s and f387: the arm is dead-straight and horizontal, entering from the frame edge, with no elbow bend |
| 10 | BEERS never happen | **PARTLY** | f435-450: two bottles appear, but one lies **tipped on its side** on the counter. Both sit behind her straight arm, her visible hand is empty, and nothing is set by Klaus's elbow (`crop_beers.jpg`). Then a foreground wipe hits (row 11) |
| 11 | Whip across a blank wall, 15.4-16.1 s | **NOT FIXED** (moved) | It is now Uwe's navy hoodie back, filling 80-95% of the frame from 15.1 to 15.6 s (f453-468), **on the words "two beers"**. Then from 16.0 to 16.6 s the top 35-40% of the frame is black ceiling |
| 12 | SCARED ambiguous | **PARTLY** | f510: Uwe's face reads as worried (brows knit, mouth tight). Klaus, beside him, is smiling. The cause (the door) is not in frame |
| 13 | Shoulder over 40-60% of the frame on "childcare" | **PARTLY** | f618: the occluder is now about 12% and the certificate is readable. But from 21.1 to 21.6 s Klaus's back crosses and fills about 60% of the frame on "assistant" |
| 14 | HANDS: minder in an A-pose, men's hands on her hips | **NOT FIXED** | 21.7-23.6 s and f687 (`crop_hands.jpg`): still a rigid A-pose with palms forward and a near-blank face, and **nobody holds anyone's hand**. The hip touch is gone, so the line is now unproven rather than contradicted |
| 15 | "She led them": leader invisible, unhook hidden | **PARTLY** | The minder is visible walking ahead from 24.1 to 25.6 s, with the rope and brass post in frame and an arm reach to the rope at 24.1-24.4 s. But Uwe's hoodie fills about 90% of the frame from 23.8 to 24.0 s, nobody is led by the hand, and there is a new defect N1 |
| 16 | Body overlapping the RC man (26.3 s) | **PARTLY** | f789-790: a foreground forearm crosses his chest. From 26.0 to 26.2 s, blurred jeans fill about 80% of the frame |
| 17 | "toy CARS" lands on Klaus's back (f827) | **FIXED** | f817 and f827: the yellow Beetle and the grinning man with the remote are in frame for 1.5 s |
| 18 | Camera flies through reporters (28.5-29.6 s) | **PARTLY** | It is shorter: from 29.2 to 29.7 s a dark-hoodie cameraman's back fills 50-80% of the frame (0.5 s, down from 1.1 s). There is also a blurred pass behind Klaus and the minder at 27.8-28.1 s |
| 19 | Lampshade fills the top third at 30.8 s | **FIXED** | The lamp is about 10% of the frame width. f930 p95 is 0.861 (was 0.920), and that is a flash frame |
| 20 | Sofa contact broken; camo husband | **PARTLY** | The camo character is gone. **Uwe is still sunk into the sofa**: torso out of the cushion, arms through the seat (`crop_end.jpg`) |
| 21 | Reporters wave or facepalm, 2 vs 3, no flashes | **FIXED** | f975 holds 6 reporters with cameras raised (TV camera, boom, 3 stills, woman with camera) against 3 husbands. 6 flash bursts, +29 to +37 Y (+0.11 to 0.14 luma), 2 frames each, at f924, 930, 936, 942, 957 and 971, within 1 frame of the events |
| 22 | Teddy ID badge is a blank chip | **NOT FIXED** | `crop_hands.jpg`: a blank white sliver on her chest, with no lanyard and no teddy |

**Count: 7 FIXED, 9 PARTLY, 6 NOT FIXED, 0 WORSE.** Row 15 carries a new defect that is worse in tone: N1.

## Scores, preview1 → v2 (1-10 vs the reference)
| criterion | preview1 | v2 | one-line reason |
|---|---|---|---|
| Object truth: every stressed word proven | 4 | **6** | 8 proven: HAMBURG, HUSBANDS, FEE, NAME, CHILDCARE, TOY CARS, SIX, OUTNUMBERED. 5 partial: STRANGER, RECEIPT, BEERS, SCARED, VELVET ROPE. 2 missing: SHOP, HANDS. HANDS is the line-5 payoff |
| Contact and collision integrity | 4 | **5** | The RC car, handbag and camo man are fixed. Still broken: Uwe in the sofa, the hook hold breaks at 3.4 s, a tipped bottle clips her arm, no hand-holding at all, and Uwe's hand on her rear |
| Staging and readability | 5 | **6** | The leader, toy car, clock and final tableau now read. Four foreground body-wipes remain (15.1-15.6, 21.1-21.6, 23.8-24.0, 29.2-29.7 s) |
| Character performance and expression | 5 | **5** | Uwe's worry works. The minder is still a blank A-pose mannequin on HANDS, with a ruler arm on NAME. Klaus grins through "stranger" |
| Asset quality and recognisability | 6 | **6** | Coat crumple on the thumbnail, blank badge, mirrored shop lettering, and reused rigs in the finale (N3) |
| World and set dressing vs the reference | 6 | **6** | The desk is now well dressed (teddy, jar, sign, URKUNDE). The exterior is still a placeholder, and the room is sparse next to carts' packed aisles |
| Grade and light | 7 | **7** | Most stills sit in the interior targets. f618 is still dark (mean 0.248). f817 is flat (p95 0.601, 78% warm). The end hold p95 is 0.683, just under the 0.71 floor |
| Captions (visual look) | 8 | **8** | Unchanged and matching: white bold, outline, about 0.78 H, 1-3 words |
| Thumbnail (frame 0) | 6 | **6** | A good act-in-progress hands close-up, but the coat crumple is still there |
| Glitch (GAGS.md: Klaus's feet slide, 24.5-25.8 s) | 6 | **6** | `st_feet.jpg`: his brown shoes glide flat under the caption with nothing pointing at them, so it is unforced and deadpan. But they sit at the frame edge, get covered by Uwe's jeans from 25.5 s, and N1 and the A-pose nearby are louder, so it still doesn't read as the one slip |

**Overall about 6.1/10 (preview1 about 5.5).**

## Stressed words at the frame
| word (frame) | v2 on screen | verdict |
|---|---|---|
| STRANGER f49 | Hands in contact, minder centre-left, Klaus grinning warmly | partial (expression, and the hold breaks at 3.4 s) |
| RECEIPT f92 | A big €10 note held out. The ticket is hidden behind it and its number can't be seen | partial |
| HAMBURG ~5.5 s | The sign reads cleanly | proven |
| SHOP ~8.3 s | A grey facade with mirrored text | **missing** |
| HUSBANDS ~8 s | Sofa backs, football on TV, card table | proven |
| FEE f335 | Note into the jar, sign readable | proven |
| NAME f387 | KLAUS sticker readable (robot arm) | proven |
| BEERS f450 | Bottles in frame, one tipped over, not delivered. Hoodie wipe at f453 | partial |
| SCARED f510 | Uwe looks worried. No door in frame | partial |
| CHILDCARE f618 | URKUNDE with gold seal and teddy, lit | proven |
| HANDS f687 | A-pose, nobody holding hands | **missing** |
| VELVET ROPE f750/764 | Rope and post in frame, minder ahead. No hands held; Uwe's hand on her rear | partial |
| TOY CARS f817/827 | Beetle plus grinning man | proven |
| SIX f851 | Clock at 6:00, about 40% of the frame width | proven |
| OUTNUMBERED f930 | 6 reporters vs 3 husbands, flashes | proven (dense at phone size; the teal husband is mostly hidden) |

## New defects (timestamp, what's wrong, why it matters, root cause)
- **N1. 24.4-25.3 s (f732-760): Uwe's open hand rests on the minder's backside** as she walks ahead (`kb6` f739, f750).
  - Why it matters: on "led them behind a velvet rope" it reads as groping. That is worse in tone than v1's hip touch, and it sits right where the hand-holding should be.
  - Root cause: **mechanics/staging**. His reach target is her hip, not her hand.
- **N2. 5.2-6.0 s: mirrored lettering ("ƎH") on the exterior band behind the door glass.**
  - Why it matters: it reads as a texture error, in the shot meant to show SHOP.
  - Root cause: **asset** (flipped UV or sign facing the wrong way).
- **N3. 30.0-33.07 s: reused rigs in the finale.**
  - The TV cameraman at upper right wears the RC husband's grey flat cap and olive sweater (compare f817 with f975).
  - The blue-coat photographer has the wife's bob haircut and face.
  - Why it matters: a husband turning up as a reporter muddles the OUTNUMBERED count, and the wife reappearing confuses the story.
  - Root cause: **asset**.
- **N4. 30.0-33.07 s (whole final hold): a green card-table corner with a purple pentagon fills the bottom 20%** (`kb8`).
  - Why it matters: it is meaningless foreground clutter under the caption in the frame the viewer looks at longest.
  - Root cause: **camera/staging**.
- **N5. 14.6-15.0 s, then later at f618 and f750: a beer bottle lies tipped on the counter beside the jar and teddy.** At f450 the bottles clip her forearm (`crop_beers.jpg`).
  - Why it matters: it reads as spilled props, not "brought him two beers".
  - Root cause: **mechanics** (bottle constraint released or rotated on hand-off).
- **N6. 6.2-6.6 s: the C2→C3 yaw sweeps across a dark wall panel and the minder's blurred head.** That is 0.4 s of dead picture.
  - Root cause: **camera**.
- **N7. 15.9-18.9 s (f480-570): the top 35-40% of the frame is black ceiling**, while the faces sit low in the frame (`kb5` f480, f510).
  - Why it matters: it wastes the SCARED beat's frame, and the door that causes the fear is excluded.
  - Root cause: **camera** (aim too low, or the frame needs a tilt-up to the door).

## Grade (gates/measure_still.py; interior target: mean 0.30-0.42, p95 0.71-0.85, sat 0.44-0.56, warm 38-56 %)
| still | mean / p95 / sat / warm % | vs target |
|---|---|---|
| f0 thumb | 0.339 / 0.687 / 0.511 / 75.6 | warm high, p95 slightly low |
| f49 hook | 0.370 / 0.745 / 0.375 / 47.8 | ok (sat low) |
| f92 receipt | 0.365 / 0.740 / 0.389 / 48.1 | ok (sat low) |
| f175 door | 0.424 / 0.853 / 0.418 / 41.5 | ok |
| f240 garden | 0.321 / 0.631 / 0.556 / 62.1 | p95 low, warm high |
| f335 fee | 0.323 / 0.825 / 0.357 / 39.1 | ok (sat low) |
| f387 name | 0.419 / 0.777 / 0.336 / 43.3 | ok (sat low) |
| f450 beers | 0.310 / 0.796 / 0.367 / 42.8 | ok |
| f510 scared | 0.317 / 0.774 / 0.419 / 21.1 | warm low (dark ceiling) |
| f618 certificate | **0.248** / 0.802 / 0.517 / 32.8 | **dark** |
| f687 hands | 0.317 / 0.721 / 0.372 / 41.0 | ok |
| f750 rope | 0.314 / 0.715 / 0.397 / 63.6 | warm high |
| f817 toy car | 0.352 / **0.601** / 0.438 / 78.3 | flat, very warm |
| f851 clock | 0.464 / 0.869 / 0.522 / 59.0 | ok (bright wall) |
| f930 flash | 0.498 / 0.861 / 0.305 / 53.0 | flash frame, ok |
| f975 end hold | 0.319 / 0.683 / 0.414 / 53.2 | p95 just under the floor |

Reference: carts r_005 0.542/0.836, r_029 0.468/0.900, r_067 0.344/0.745 (its cool store grade is not our target).

## Reference | ours, by beat (`pairs1.jpg`, `pairs2.jpg`)
- Carts keeps one hero centred, with the hero prop big in her arms and a strong expression ("too many items", "too weak").
- Ours now matches that on FEE, NAME, TOY CARS, SIX and the finale.
- It still loses on the interaction beats: carts' "hired actors" handshake is a clear hand-to-hand contact, while our HANDS frame is an A-pose with no contact.
- It also loses on expression, and on clean hero frames, because bodies keep wiping across the lens.

## Top 3 changes that would raise the score most
1. **Rebuild the hand-holding, f640-800 (fixes HANDS, "led them", N1, the glitch read):**
   - Replace the minder's A-pose with a bent-arm reach.
   - Child-of constraints: her L hand to Klaus's R hand and her R hand to Uwe's L hand, from f675 to f800, with closed grips.
   - Delete Uwe's reach to her hip (f730-770).
   - Smile shape key on her.
   - Place the camera side-on (about 3/4 front, south of the trio) so both grips are mid-frame at f687, and Klaus's sliding feet are full-length in frame from 24.5 to 25.8 s.
   - Also re-attach Klaus's hand to hers from f100 to f140 in the hook.
2. **Gate out foreground body-wipes across the whole timeline:**
   - Enforce an occluder gate of ≤ 30% per frame, including characters, at f450-470, f630-650, f711-720, f780-786 and f876-890.
   - Route Uwe's entry (f450-470) behind the desk, not past the lens.
   - Hold the camera on the desk to f465, with two upright bottles set down in front of Klaus at f445, constraints kept on and none tipped.
   - Raise the C5 aim so the door is in frame top-right on SCARED (f480-570).
   - Lift C8 so the card-table corner leaves the final hold.
3. **Asset pass on the thumbnail and the proof props:**
   - Fix the wife's coat lapels (f0-60) by swapping the coat or removing the cloth shape-key.
   - Make the ticket "17" a separate prop the wife takes in her own fingers at f85-100, ≥ 8% of the frame width, not stacked behind the note.
   - Put a teddy badge on a lanyard on the minder.
   - Replace the exterior band with a lit boutique window (shoes on pedestals, unmirrored text) and have the wife cross toward it from f165 to f200.
   - Bend the minder's elbow on the sticker press (f375-390).
   - Seat Uwe on the cushion (f900-990).
   - Give the finale's cameraman and the blue-coat photographer distinct rigs from the RC husband and the wife.

VERDICT: REWORK
