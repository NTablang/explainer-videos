# Judge: VISUAL FIDELITY & OBJECT TRUTH, preview 1 (husband-v1-preview.mp4, 33.07 s, 720x1280, 16 spp)

Judged on content, staging, contact, props and grade. Render noise and softness were ignored.
Reference bar: carts_pjuluvda0NU (primary) plus REFS.md targets.

**Evidence** (all in `judging/work_visual/`):
- 2 fps boards: `sheet_c0..4.jpg`.
- Full-res stills on the stressed-word frames: `key/k_*.png`, boards `kb1..6.jpg`.
- 10 fps strips (from work_audio/f10): `st_hook.jpg`, `st_receipt.jpg` (hands crop), `st_door.jpg`, `st_garden.jpg`, `st_desk.jpg`, `st_hands.jpg`, `st_end.jpg`.
- Beat-matched reference | ours board: `pairs.jpg`.
- Defect crops: `crops.jpg`.
- Grade: `measure_still.txt`.
- Flash check: the per-frame luma trace from 27 to 33 s (below).

## Scores (1-10 vs the reference; 10 = as good as carts)
| criterion | score | one-line reason |
|---|---|---|
| Object truth: every stressed word proven on screen | **4** | 8 of 15 stressed words are proven (STRANGER partly, HAMBURG, HUSBANDS, NAME, CHILDCARE, TOY CARS, SIX, partly SCARED). RECEIPT, FEE, SHOP, BEERS, HANDS, VELVET ROPE and OUTNUMBERED are missing or contradicted |
| Contact and collision integrity | **4** | Hands hover instead of holding. Men clip into the sofa. The RC car is inside a man's shoe. A handbag sweeps through hands. The camera flies through reporters' bodies |
| Staging and readability for a first-time viewer | **5** | The hero of the line is often hidden behind a foreground back or shoulder, or the camera has already left the action |
| Character performance and expression | **5** | Klaus grins through "stranger". The minder stands in an A-pose with a blank face on HANDS. The reporters wave or facepalm instead of shooting |
| Asset quality and recognisability | **6** | The people rigs and the bar room are good. Against that: the wife's coat crumples in the thumbnail, the "husband" on the end of the sofa has a camo texture, the street outside is a grey placeholder, and the ID badge is a white blank |
| World and set dressing vs the reference | **6** | The warm, coherent bar interior beats a void. It is sparse next to carts' packed shelves: bare walls and small props. The NOX sign flickers blank |
| Grade and light | **7** | Most stills sit inside the interior targets. Some run dark or clip, and the final hold is flat (see Grade) |
| Captions (visual look) | **8** | Style, size and position match the reference (white bold, outline, about 0.78 H, 1-3 words per card) |
| Thumbnail (frame 0) | **6** | A hand-off in close-up reads as an act in progress, but the wife's coat lapels look crumpled and torn |
| Glitch (GAGS.md: Klaus's feet slide, 24.5-25.8 s) | **6** | It is unforced and nothing points at it. But Klaus is mostly hidden behind Uwe, so it barely registers. Several louder unlisted glitches nearby (below) drown it, so it doesn't read as the one deliberate slip |

**Overall about 5.5/10.**

## Stressed words: proven or not (frame at the word)
| word (frame) | on screen | verdict |
|---|---|---|
| STRANGER f49 | Contact happens at f36-42. By f45-140 the minder's and Klaus's hands hover apart, open palms, never holding. Klaus smiles warmly (not "polite confusion") | partial |
| RECEIPT f92 | No ticket "17" in any frame from 1.5 to 3.4 s. A tiny crumpled red sliver (the note?) sits on Klaus's wrist. At f92 the wife has already turned her back | **missing** |
| HAMBURG ~5.5 s | The "NOX BAR · HAMBURG" sign through the door glass is readable at f171-177. It goes blank pink at f159, f162 and f168 | proven (flicker defect) |
| SHOP ~8.3 s | The outside is a flat grey facade with dark rectangles. There is no boutique, no shoes, and the wife is never seen going to a shop | **missing** |
| HUSBANDS ~7.8-9.6 s | Sofa backs, football on the TV and the card table | proven |
| FEE f335 | Her hand is at the jar, but the €10 note can't be seen going in. At f335 the "10 €" on the sign is hidden by her body | weak |
| NAME f387 | The KLAUS sticker is pressed onto his chest and readable | proven (her arm is ruler-straight and robotic) |
| BEERS f450 | She holds ONE bottle behind her back (14.1-14.8 s) and never puts it down. At f450 the camera has already swung to the stairs and her hand is empty | **missing** |
| SCARED f510 | Klaus's face is motion-blurred, with a squinting grin-grimace looking frame-left. The door is not in this frame | weak |
| CHILDCARE f618 | The URKUNDE certificate with its gold seal and teddy is lit and readable. A blurred shoulder covers the left 40% of the frame and the minder is cut off at the edge. The "teddy badge" is a blank white chip at her waist | proven (certificate) |
| HANDS f687 | The minder stands in an A-pose with palms forward. Both men put their hands on her HIPS and waist. She never takes their hands. Reads as two men touching a woman's waist | **contradicted** |
| VELVET ROPE f750/764 | No unhooking can be seen (the rope_unhook event at f739 is hidden behind Uwe's back). The minder is fully hidden in front of the men, and Uwe's arm reaches forward for nothing. The rope only appears as a background line and as posts at 25.7 s | **missing** |
| TOY CARS f817 | A yellow Beetle crosses in front of a grinning man with a remote | proven. At f827 the frame is Klaus's blurred back |
| SIX f851 | The clock reads 6:00 (hands at 12 and 6) at f849-852 and fills about 45% of the width | proven (an extra thin hand clutters it) |
| OUTNUMBERED f930 | At the word: 4 reporters (2 TV cameras, 2 photographers) against 3 husbands. In the held end frame (f945-990) only 2 reporters are in frame against 3 husbands, so it **contradicts the line**. No flashes: the luma trace from 30.8 to 31.4 s has no bursts, and the p99 rise at 30.8 s is a ceiling lamp entering the frame | **contradicted** |

## Defects (timestamp, what's wrong, why it matters, root cause)
1. **0.0-1.9 s (f0-57). The wife's coat lapels are crumpled or torn**, and they pop clean at 2.1 s. This is the thumbnail and the first second, so it reads as a damaged model. Root cause: **asset** (cloth or shape-key).
2. **1.5-4.5 s. Klaus and the minder never hold hands after the hand-off**: two open palms hover 5-10 cm apart. The hook's image is "left holding a stranger's hand", and right now it reads as two people gesturing. Root cause: **mechanics** (no hand-to-hand constraint).
3. **1.6-3.4 s. No receipt and no visible €10 note.** The note is a sub-1% red sliver, and the ticket doesn't exist on screen. RECEIPT is a stressed word in the hook. Root cause: **asset/staging** (prop too small or missing).
4. **3.0-3.3 s. The red handbag sweeps through the minder's and Klaus's hands.** Root cause: **mechanics** (collision).
5. **5.3, 5.4 and 5.6 s. The NOX BAR sign renders blank pink, then the text comes back.** It flickers at the moment HAMBURG is meant to be read. Root cause: **asset** (sign behind door glass: z-fight, alpha or refraction).
6. **5.0-6.6 s. The exterior through the door is a grey placeholder facade.** "Could SHOP in peace" has no shop picture anywhere in the video. Root cause: **asset/staging**.
7. **7.5-10.3 s. The olive-sweater man is frozen mid-stride for about 3 s, with a yellow RC car fused to his raised foot.** His stool is hidden, so he hovers. This is the "minded husbands" establishing shot, and a frozen hovering man reads as a broken crowd (lesson 54). Root cause: **staging/mechanics**.
8. **10.6-11.3 s. FEE: the note isn't visible going into the jar, and the sign's "10 €" is blocked.** Root cause: **staging** (prop scale and the body blocking).
9. **12.7-13.1 s. The minder's arm is ruler-straight and horizontal** for the sticker press. It reads as a mannequin. Root cause: **mechanics** (IK, no elbow bend).
10. **14.0-15.0 s. BEERS never happens.** One bottle is held behind her back, and the camera leaves for the stairs at 14.9 s, before the thump. Root cause: **timing/camera** (the swing starts before the event).
11. **15.4-16.1 s. A whip across a blank wall fills about 90% of the frame for 0.5 s.** It is dead picture on the "But" flip. Root cause: **camera**.
12. **16.5-18.9 s. SCARED is ambiguous.** The face reads as a strained grin, it is motion-blurred at f510, and the cause (the door) isn't in frame. Root cause: **staging** (expression plus framing).
13. **20.4-21.2 s. A blurred grey shoulder covers the left 40-60% of the frame on "childcare assistant".** Root cause: **camera** (foreground occluder).
14. **21.0-23.6 s. HANDS.** The minder is in an A-pose with a blank stare, and the men's hands land on her hips. This is wrong on fact and wrong in tone. Root cause: **mechanics/staging**.
15. **23.6-25.6 s. "She led them": the leader is invisible.** Uwe's back fills the frame from 23.9 to 24.3 s, the rope unhook is hidden, and Uwe's arm reaches forward at nothing. Root cause: **camera** (behind the men instead of to the side).
16. **26.3 s (f790). A passing leg or hand overlaps the RC man's head** (body-through-head). Root cause: **staging/collision**.
17. **27.5-27.8 s (f827). "Raced toy CARS" lands on Klaus's blurred back.** Root cause: **camera/timing**.
18. **28.5-29.6 s. The camera flies through reporters' bodies.** About 1.1 s of a full-frame green jacket, then a blue jacket. It reads as an error, right on the payoff line's opening. Root cause: **camera** (no collide gate on this path).
19. **30.8-30.9 s. A ceiling lampshade fills the top third of the frame** (p95 0.92). Root cause: **camera** (path too close to the lamp).
20. **30.0-33.07 s (final hold). Sofa contact is broken.** Uwe sits inside the sofa back, with a cushion through his torso. The left "husband" stands inside the armrest. That husband is a different, younger character in a blue-white camo cap and fleece, whose pattern reads at phone size as a texture smear on his face. Root cause: **asset/mechanics**.
21. **30.0-33.07 s. The reporters' poses are a wave, a salute and a hand over the face**, not shooting. In the held frame there are only 2 reporters against 3 husbands, and there are no flashes. The last line's claim is contradicted by its own picture. Root cause: **staging/asset** (crowd poses, framing, missing flash FX).
22. **21-24 s. The minder's "teddy ID badge" is a blank white chip at her waist**, with no lanyard. It doesn't support "trained childcare". Root cause: **asset**.

Unlisted glitches (defects): 7, 9, 16, 18, 20. Together they make the video look buggy rather than winking. Because the listed foot-slide sits among them, it scores lower than it would alone.

## Grade (gates/measure_still.py; interior target: mean 0.30-0.42, p95 0.71-0.85, sat 0.44-0.56, warm 38-56 %)
| still | mean / p95 / sat / warm % | vs target |
|---|---|---|
| f49 hook | 0.347 / 0.708 / 0.380 / 46.8 | ok (sat a little low) |
| f240 garden | 0.304 / 0.627 / 0.584 / 66.3 | p95 low, warm high |
| f387 desk | 0.271 / 0.713 / 0.428 / 45.0 | slightly dark |
| f618 certificate | 0.239 / 0.740 / 0.501 / 33.8 | **dark** |
| f687 hands | 0.301 / 0.709 / 0.389 / 33.7 | ok |
| f851 clock | 0.470 / 0.877 / 0.492 / 55.3 | ok |
| f930 reporters | 0.400 / **0.920** / 0.374 / 53.7 | lamp clips |
| f975 end hold | 0.329 / **0.601** / 0.438 / 67.2 | flat, no highlight |

Flash trace (mean luma at 10 fps): 30.7-31.0 s holds 0.405 → 0.370, with no +0.1 spikes. No flash fires.

## Top 3 changes that would raise the score most
1. **Hero props at the word, with the camera held** (fixes RECEIPT, FEE, SHOP, BEERS):
   - f60-100: a white ticket "17" (≥ 8% of frame width) torn off the pad and held up between the wife's fingers, in the frame centre.
   - A red €10 note (≥ 5% of width) visible in the minder's hand from f300 and dropped into the framed jar at f335, with the "10 €" sign unblocked.
   - Delay the C4→C5 swing until after f460, so that two big bottles thump onto the desk in the foreground at f445-452.
   - Replace the grey exterior with a lit boutique window (shoes and bags), and have the wife walk to it from f165 to f200.
2. **Rebuild the hand contacts and the "led them" camera:**
   - Parent Klaus's hand to the minder's hand from f43 to f140 (closed grip, no hover).
   - From f660 to f760, the minder's own hands close on each man's hand: a child-of constraint, not men's hands on her hips. She smiles, bends her arms, and drops the A-pose.
   - Move C6 to the south-west side so the minder is visible AHEAD unhooking the rope at f739, at the frame centre.
   - Add a collide gate on the camera: no foreground occluder over 30% of the frame from f600 to f760.
3. **Rebuild the final tableau so it proves OUTNUMBERED** (f900-990):
   - 6 reporters inside the held frame: 2 shoulder TV cameras, a boom mic, and 3 photographers with cameras raised to their eyes (no waves or facepalms).
   - 3 husbands seated on the cushions. Fix Uwe through the sofa back, and replace the camo character with a plain-sweater husband seated properly.
   - Add 3-4 flash bursts (+0.15 luma, 2 frames each) between f925 and f945, aimed at the sofa.
   - Route C7→C8 from f855 to f890 above head height, so the camera never passes through bodies or the lamp.

VERDICT: REWORK
