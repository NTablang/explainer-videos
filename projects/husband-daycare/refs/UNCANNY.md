# How subtle are the uncanny / comedic "Blender-short" gaffes? (measured)

Method: every ref and v2d was cut to 4 fps contact sheets (270 px wide, 6 s per sheet, caption word stamped on each tile;
`refs/uncanny/<ref>/sheet_*.jpg`, made by `refs/uncanny/tools/sheets.py`). All 68 sheets were looked at. Every stiff,
frozen, clipping, floating, cloned or off-model moment was logged in `refs/uncanny/tools/catalogue.py`, which writes
`refs/uncanny/catalogue.json` (each moment) and `refs/uncanny/stats.json` (the numbers below).
- **% frame** is the share of frame area covered by the offending body or prop. It is eyeballed from the tiles, so treat it as about ±25%.
- **dur** is the number of frames × 0.25 s.
- **sfx** means a measured SFX onset falls between 0.25 s before and 0.5 s after the moment starts (from `refs/measure/*/measured.json`).
- **LOUD** means a first-time viewer would notice it on the first watch at phone size. **SUBTLE** means they would only see it on a re-watch or frame-step.
- **intent**: D = deliberate gag, A = accident-type rig artefact, ? = can't tell.

Grocery is live-action stock footage with no CG people, so it is excluded. The bar uses the 8 CG refs: 311.4 s in total.

## 1. Per-ref table

| ref | dur s | moments | /10 s | LOUD | LOUD that are accidents | accident-type moments | their median dur / % frame | accident-type on stressed word | what the LOUD ones are |
|---|---|---|---|---|---|---|---|---|---|
| carts (primary) | 37.8 | 12 | 3.2 | 2 | 0 | 9 | 1.25 s / 20% | 2 | man hangs mid-air fleeing the cart (D); cart morphs into a stroller in a thought bubble (D) |
| flooded | 36.2 | 8 | 2.2 | 2 | 0 | 4 | 1.6 s / 28% | 0 | shark fin in the flood (D); palms-on-glass A-pose wade (?) |
| goldstar | 49.5 | 15 | 3.0 | 3 | 0 | 6 | 1.5 s / 10% | 1 | snarl, star-pupil grin, crying grimace (all D faces) |
| grilledice | 29.1 | 4 | 1.4 | 1 | 0 | 3 | 1.75 s / 15% | 0 | dead-eyed tourist being spoon-fed (D) |
| mimes | 33.4 | 9 | 2.7 | 2 | 0 | 4 | 1.0 s / 6.5% | 0 | mime crouch-walk, mocking mime CU (D) |
| watertorture | 33.4 | 2 | 0.6 | 0 | 0 | 2 | 2.6 s / 60% | 1 | none (the stiff body is explained: he is tied up) |
| dictatorship | 51.6 | 10 | 1.9 | 3 | 0 | 4 | 1.9 s / 20% | 0 | sneak crouch, tiptoe walk, clothes dissolve into uniforms (D) |
| shed | 39.9 | 8 | 2.0 | 3 | 0 | 4 | 1.25 s / 15% | 0 | egg on a bare foot, juggling 3 phones, tray morphs into a plate (D) |
| **8 CG refs pooled** | 311.4 | **68** | **2.2** | **16** | **0** | **36** | **1.25 s / 15%** | **4 of 36** | 15 D + 1 ambiguous |
| **ours v2d** (12 audited) | 33.1 | 12 | 3.6 | **9** | **9** | 12 | 1.9 s / 15% | **11 of 12** | see section 4 |

Every moment, with its time, size, role and pointers, is in the Appendix and in `refs/uncanny/catalogue.json`.

## 2. The measured bar

- **Uncanny moments are everywhere, and that is fine.**
  - The pooled rate is 2.2 per 10 s; the median ref has 2.1 per 10 s.
  - Our 3.6 per 10 s is not the problem.
- **Accident-type moments: 36, and 0 of them are LOUD.**
  - Duration: median 1.25 s, maximum 3.5 s.
  - Size: median 15% of frame (quartiles 10 / 15 / 30%).
  - Where they sit: 19 hero, 7 mid-ground, 10 background.
  - The large hero ones get away with it because they are explained by the story (tied up, standing at attention, saluting) or hidden by the staging (back to camera, feet behind the cart, studio backdrop with no floor).
  - Only 4 of 36 sit on a stressed word.
  - Only 2 of 36 have the camera or caption pointing at them.
- **LOUD moments: 16, about 0.5 per 10 s (1 to 2 per Short).**
  - 15 are deliberate gags and 1 is ambiguous. **No ref has an accidental LOUD.**
  - They are faces (grimaces, star eyes, smug looks) or impossible props and morphs (stroller, shark fin, egg on a foot, tray to plate). They are never a broken rig.
  - Size and duration: median 45% of frame, 1.75 s.
  - 13 of 16 sit on a stressed word. 14 of 16 have the camera pushing in or the caption naming them.
- **The rule this gives us:**
  - If the audience is meant to see it, make it a face or a prop, big, on the word, and pointed at.
  - If it is a rig artefact, keep it short (1 to 1.5 s) and small (10 to 15%, or background), off the stressed word, and with nothing pointing at it.
- **Quiet prop gags exist and are what we want to copy.** Examples:
  - pink flamingo float drifting in the flooded hall: 5% of frame, background, 3.5 s, no pointer
  - absurd paintings for sale (goldstar): 25%, 1.25 s, no pointer
  - the treadmill walker who barely moves down the alley (goldstar G15): 4%, background, 3.5 s

## 3. How the refs stage contact and crowds (rules for our Blender director)

1. **Hand-offs are cropped.**
   - Show money, papers, a spoon or a star as a macro close-up of two hands, or as an over-the-shoulder shot from behind the giver.
   - Crop the receiver to hands and torso, or have their back to camera.
   - Examples: carts 21.25 s, mimes 0.25 s, grilledice 16.5 s, goldstar 18 s.
   - A second arm may come in from off-screen (dictatorship cards).
   - Never show a full-body hand-off in a wide shot.
2. **Hand-holding and leading are shown from behind or above the wrists.**
   - Guards are shown from behind holding the boy's arms (dictatorship). The jailer is only hands on the tap and legs on the ladder, head cropped (watertorture).
   - If two rigs must touch, the camera sees the joined hands from the side or from behind, at no more than 15% of frame. It never sees elbows straight on.
3. **Hide feet whenever a body moves.**
   - Use a cart, fence, desk or counter, a waist-up frame, or water (flooded wading).
   - Sliding feet are only ever visible at background size (goldstar G15, 4%) or on a floorless studio backdrop (carts end).
4. **Crowds are chest-up, behind something, out of focus, and far away if they are clones.**
   - Examples: shed's fence crowd at 5% each; mimes' marching clones behind a foreground arm; dictatorship's rally behind the front row.
   - Identical poses are only allowed when sameness is the point (salutes, bribes).
   - Front-row stiffness is explained by the scene ("at attention").
5. **Stillness must have a reason in the story.**
   - Restraints, salutes, standing at attention, deadpan staring at the lens, or a held shocked face.
   - A hero standing still with no reason lasts at most about 1.75 s (carts C10).
   - Background extras can freeze for a long time, but only at 2 to 10% of frame.
6. **Every hold is short and the camera never stops.**
   - Accident-type moments last a median of 1.25 s.
   - Whip pans and close passers-by with motion blur cover each transition (carts, goldstar 39 to 41 s).
7. **Put the deliberate weirdness in faces and props, not limbs.**
   - Every LOUD gag is an expression or an impossible prop or morph, 40 to 60% of frame, on the stressed word, pointed at by camera or caption.
   - Nothing that reads as a bent elbow, A-pose or hand clipping through something is ever pointed at.
8. **Off-model limbs only at the frame edge or in passing.**
   - Hovering hands, clipping groceries and a floating plate all sit at 10 to 20% of frame, at the edge or in mid-ground, for 0.5 to 1.5 s, never under a caption word that names them.
9. **Check before render:** make sure no frame has an off-model limb under a stressed word with the camera or caption pointing at it. The refs score 0 out of 36 on this. We score 11 out of 12.

## 4. Ours (v2d) against the bar

Each of the 12 audited moments (V3_PLAN.md section 5), re-timed on `refs/uncanny/ours_v2d/sheet_*.jpg`:

| # | t (s) | what | % frame | stressed | pointed | rating vs bar | the ref way |
|---|---|---|---|---|---|---|---|
| 1 | 0-1.75 | wife's crumpled coat lapels, stiff hands in CU | 60 | Y | cam+cap | **LOUD** | hook: a face or prop close-up, hands below the frame |
| 2 | 1.5-4.75 | Klaus's right arm twisted behind his back during the hand-take | 15 | Y | - | **LOUD** (3.25 s, hero) | rule 1/2: macro of the hands, or both from behind |
| 3 | 6.75-10 | sofa extra with a bald white head, dead centre | 4 | Y | - | **LOUD** (centred, 3.25 s, featureless) | rule 4: a real asset, out of focus, off-centre |
| 4 | 10.75-11.5 | minder's arm straight out to the counter | 10 | Y | - | SUBTLE | fine at this size and length |
| 5 | 14.25-14.75 | minder's arm bends backwards holding a beer | 10 | Y | - | **LOUD** (a broken elbow reads instantly) | rule 1: crop to the beer and hand |
| 6 | 14.75-15.75 | beers on a straight arm never land; hoodie wipes the lens | 15 | Y | cam+cap+sfx | **LOUD** | rule 1/6 |
| 7 | 17-19.5 | Klaus grins on "scared" | 20 | Y | - | SUBTLE | (a face against the word is in-genre) |
| 8 | 20-21.25 | straight robot arm, hand through the desk | 10 | - | - | SUBTLE | rule 8 |
| 9 | 21.75-23.75 | A-pose minder holding nobody on "their hands" | 12 | Y | cam+cap | **LOUD** | rule 2: show joined hands, from behind |
| 10 | 24-26.25 | straight arm back on the rope; bodies fill the lens | 15 | Y | - | **LOUD** | rule 2/3 |
| 11 | 26.25-27.75 | toy-car man frozen in a "prayer" crouch on "raced toy cars" | 35 | Y | cam+cap+sfx | **LOUD** | rule 5/7: move the car, show his face; the crouch is fine if he is racing |
| 12 | 29.25-33 | box-head TV camera, clone reporters, reused wife, card-table corner and magenta blob | 30 | Y | cam+cap+sfx | **LOUD** | rule 4: real camera asset, varied reporters out of focus, clean frame edge |

- **v2d has 9 LOUD accidents against a bar of 0.**
- 11 of 12 sit on a stressed word (refs: 4 of 36), and 7 of the 9 LOUD ones are pointed at by camera, caption or SFX.
- We put rig failures exactly where the refs put deliberate face and prop gags. The number of uncanny moments is not the problem: 3.6 per 10 s against 2.2.
- Meanwhile the planned quiet gaffe (Klaus's sliding feet, about 24.5 to 25.8 s) is lost: Klaus is at about 10% at the frame edge, sandwiched between LOUD #9 and #10, with SFX cues at 24.6 and 24.78 s.

## 5. Recommendation: the ONE subtle gaffe

**Keep the GAGS.md idea, Klaus's feet sliding without stepping while the minder leads him through the velvet rope, but re-stage it to the accident-subtle profile of the refs.**
It is a direct copy of a measured ref pattern: the treadmill walkers in goldstar G15 and carts C11.

- **When:** 24.9 to 26.15 s (1.25 s, 5 frames at 4 fps).
  - Start it after "velvet" is spoken, so the stressed word "rope" lands on the rope and not on the feet.
  - End it before "grown men".
- **How big:** Klaus full body at 10 to 15% of frame area, mid-ground, a little off-centre.
  - The feet must be readable on a re-watch, at about 3 to 4% of frame height.
  - The minder walks normally beside him, holding his hand from behind or the side (rule 2).
- **Played straight:**
  - No SFX onset from 24.65 to 26.4 s, so move or remove the v2d cues at 24.6, 24.78 and 26.03.
  - No push-in.
  - No caption naming it.
  - The camera continues its own move and frames the rope.
- **Clean surroundings:** nothing else off-model on screen from 22.9 to 29.2 s (about ±3 s).
  - This is the only off-model thing in that window, so judges and a first-time viewer meet it as a "wait, did his feet...?" on the second watch.
  - If a first-time judge flags it at phone size on the first watch, shrink it to 8% or cut it to 1.0 s. Do not add more.

## Appendix: every catalogued moment

**carts_pjuluvda0NU**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 1.5-2.5 | 1.0 | 25 | hero | - | - | D | **S** | puffed-lips 'blowing' face while juggling groceries (deadpan face) |
| 1.5-2.75 | 1.25 | 35 | hero | Y | - | A | **S** | grocery pile intersects arms/chest/scarf (clipping) on 'too many items' |
| 5.0-7 | 2.0 | 30 | hero | - | - | A | **S** | checkout woman static, fixed stare, no idle |
| 11.0-11.75 | 0.75 | 25 | hero | - | sfx | A | **S** | wire basket passes in front of/through the old man's head as he lifts it |
| 13.5-14.5 | 1.0 | 15 | bg | Y | - | A | **S** | thought-bubble extras frozen mid-point/laugh at the man ('too weak') |
| 14.75-16 | 1.25 | 25 | hero | - | sfx | D | **L** | man leaps off the cart and hangs mid-air, stiff flailing arms (comic flee) |
| 16.75-18.75 | 2.0 | 20 | hero | Y | cam/cap | D | **L** | cart morphs into a baby stroller inside a thought bubble |
| 20.25-21 | 0.75 | 10 | mid | - | - | A | **S** | two walking men overlap/pass through each other |
| 23.25-24.5 | 1.25 | 8 | bg | - | - | A | **S** | woman extra with bag frozen behind the actor |
| 30.25-31.25 | 1.0 | 10 | hero | - | sfx | A | **S** | hands hover beside the basket without gripping |
| 33.25-35.25 | 2.0 | 20 | hero | - | - | A | **S** | shopkeeper's open-palm gesture and the old man held frozen 1.75 s |
| 36.5-37.75 | 1.25 | 30 | hero | - | - | A | **S** | end man walks in place behind the cart on a floorless studio backdrop (treadmill) |

**flooded_OQzmcva3_BI**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 0.0-0.5 | 0.5 | 40 | hero | - | - | A | **S** | owner stands stiff, hose is a rigid looping tube |
| 2.0-5.5 | 3.5 | 5 | bg | - | sfx | D | **S** | pink flamingo pool float drifting down the flooding corridor (prop gag, 3-20% as camera passes) |
| 13.0-14.5 | 1.5 | 10 | mid | Y | sfx | D | **L** | shark fin cruising in the muddy flood water by the window |
| 14.5-18 | 3.5 | 30 | hero | - | - | A | **S** | hosing owner's body frozen; shown from side/back only |
| 25.25-27.25 | 2.0 | 2 | bg | - | - | A | **S** | tiny white figure standing still in the flooded room |
| 31.25-33 | 1.75 | 50 | hero | - | cam | ? | **L** | owner palms-on-glass then arms-out A-pose wading in the water (reads as 'fish tank') |
| 34.0-34.75 | 0.75 | 50 | hero | Y | cam | D | **S** | owner looks into the lens with a smug deadpan grin on 'saving him' |
| 35.0-36.25 | 1.25 | 25 | hero | - | - | A | **S** | mop slides but body rigid |

**goldstar_9x2G3-ncCaU**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 1.0-2.75 | 1.75 | 10 | bg | - | sfx | A | **S** | background kids frozen while one draws |
| 3.0-5.75 | 2.75 | 30 | hero | Y | cam/cap/sfx | D | **S** | giant rigid fist dangles a star that never swings; kids frozen in the same gape |
| 6.0-10 | 4.0 | 35 | hero | - | cam | D | **S** | man's fist held rigid by his face 3.75 s while the star slowly grows |
| 17.0-17.75 | 0.75 | 20 | hero | - | - | A | **S** | kid's arms dead-straight holding the papers out |
| 18.0-19.25 | 1.25 | 30 | hero | Y | cam/cap/sfx | A | **S** | macro hand-to-hand star pour; stars clump into one merged pile |
| 19.5-20.75 | 1.25 | 30 | hero | Y | sfx | D | **S** | man frozen with empty palms out ('ran out') |
| 21.5-22.5 | 1.0 | 10 | mid | - | sfx | A | **S** | kid's open hand hovers over the bin; kid behind frozen |
| 24.0-27.25 | 3.25 | 50 | hero | - | cam | D | **L** | boy's snarling grimace held 3 s |
| 28.25-30.25 | 2.0 | 60 | hero | Y | cam/cap | D | **L** | star pupils + creepy toothy grin, camera pushes in ('wanting the reward') |
| 33.25-36 | 2.75 | 50 | hero | Y | sfx | D | **S** | star eyes fade, gape turns to pout |
| 36.0-37.75 | 1.75 | 50 | hero | - | sfx | D | **S** | girl's cross-eyed sneer at her paper |
| 37.75-39 | 1.25 | 25 | mid | - | - | D | **S** | absurd paintings for sale (man wrestling an alligator, grinning heads) |
| 40.5-42.25 | 1.75 | 8 | bg | - | - | A | **S** | seller frozen holding a painting |
| 42.5-45.5 | 3.0 | 60 | hero | Y | cam/sfx | D | **L** | seller's crying grimace held 2.75 s |
| 46.0-49.5 | 3.5 | 4 | bg | - | - | A | **S** | man walking away down the alley barely progresses (treadmill) |

**grilledice_RLshmRQ4sCw**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 1.5-3.25 | 1.75 | 30 | hero | - | sfx | A | **S** | cook's dead mannequin stare; free gloved hand floats curled |
| 16.5-17 | 0.5 | 10 | mid | - | - | A | **S** | cook's gloved hand hovers by the paper boat in the hand-off |
| 17.5-19.75 | 2.25 | 50 | hero | Y | cam/cap | D | **L** | tourist eating: fixed wide eyes, rigid open mouth, a second hand feeds her the spoon |
| 22.25-24.25 | 2.0 | 15 | bg | - | - | A | **S** | cook frozen staring between the chatting women; dangling stiff arms |

**mimes_Po4lyr05cfM**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 4.5-5.25 | 0.75 | 5 | bg | - | - | A | **S** | cop frozen as the car drives off |
| 5.25-7.25 | 2.0 | 15 | mid | Y | cap | D | **S** | montage: cop clones in the identical bribe pose at 3 cars |
| 8.25-11.25 | 3.0 | 30 | hero | Y | cam/cap/sfx | D | **S** | mayor's pointing arm held rigid over a marching clone crowd ('fired almost 2000 cops') |
| 11.25-13.75 | 2.5 | 40 | hero | Y | cam/cap/sfx | D | **L** | mimes' identical goofy crouch-walk toward camera |
| 15.5-16 | 0.5 | 30 | hero | - | - | D | **S** | jaywalker bends with head almost in the mime's lap (near-contact) |
| 16.5-17.75 | 1.25 | 60 | hero | Y | cam | D | **L** | mime mocking pose CU (hand on head, gasp) |
| 18.75-20 | 1.25 | 10 | mid | - | sfx | A | **S** | two women flanking the mime in near-identical pointing poses |
| 23.75-24.25 | 0.5 | 5 | hero | - | sfx | A | **S** | hand hovers above the sign before the pick-up |
| 26.25-29.25 | 3.0 | 8 | mid | - | - | A | **S** | sign pole floats by a woman's shoulder, no grip; stiff extras in the wide |

**watertorture_-tx8rzj6RXE**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 11.0-14 | 3.0 | 60 | hero | Y | cap/sfx | A | **S** | prisoner held in a stiff surrender pose (justified: he is tied) |
| 31.0-33.25 | 2.25 | 60 | hero | - | sfx | A | **S** | final top-down hold, body frozen |

**dictatorship_dnLpJNwTXfU**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 0.0-2.25 | 2.25 | 50 | hero | Y | cap | D | **S** | teacher stands stock-still full body, salute arm highlighted (demonstration) |
| 3.25-7.5 | 4.25 | 50 | hero | Y | cap | D | **S** | students in identical salute poses with glassy stares (uniformity is the point) |
| 10.0-11.5 | 1.5 | 40 | hero | Y | cam/cap | D | **L** | cartoon sneaking crouch with claw hands |
| 18.5-19.25 | 0.75 | 10 | hero | - | - | A | **S** | card tucked into the pocket clips through the shirt |
| 20.25-21.5 | 1.25 | 5 | bg | - | - | A | **S** | seated extras frozen |
| 27.0-28.5 | 1.5 | 35 | hero | Y | cap | D | **L** | new students' tiptoe-sneak walk (gold highlight) |
| 30.0-32.5 | 2.5 | 60 | hero | Y | cam/cap | ? | **S** | rally: rigid front row + clone crowd raising hands ('over 200', graphic points at it) |
| 44.0-46.5 | 2.5 | 30 | hero | - | - | A | **S** | teacher holds an open-palm gesture rigid |
| 46.5-49.75 | 3.25 | 40 | hero | - | - | A | **S** | front row stands rigid, arms down, 3 s (reads 'at attention') |
| 49.75-51.5 | 1.75 | 70 | hero | Y | cam/cap | D | **L** | clothes dissolve into uniforms; red hands, shocked faces |

**shed_eDzUcKLUJYM**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 0.75-2.5 | 1.75 | 40 | hero | Y | cam/cap | D | **L** | fried egg 'plated' on a bare foot with parsley (premise gag) |
| 12.0-13 | 1.0 | 25 | mid | - | - | A | **S** | friend's frozen grin while typing |
| 19.75-21 | 1.25 | 50 | hero | Y | cam | D | **L** | owner juggling three phones |
| 23.25-24.75 | 1.5 | 5 | bg | - | - | A | **S** | crowd behind a fence (legs hidden), frozen stares |
| 32.0-33 | 1.0 | 20 | hero | - | - | A | **S** | host's welcoming arm stiffly out; seated diners frozen |
| 33.25-35 | 1.75 | 10 | mid | - | - | A | **S** | waiter's plate floats with no hand under it |
| 34.5-35.5 | 1.0 | 40 | hero | Y | cam/cap | D | **L** | microwave tray morphs into a fancy plate |
| 37.75-39.75 | 2.0 | 50 | hero | - | - | D | **S** | host waves stiffly with an awkward deadpan grin |

**ours_v2d**

| t (s) | dur | % frame | role | stressed | cam/cap/sfx | intent | loud | what |
|---|---|---|---|---|---|---|---|---|
| 0.0-1.75 | 1.75 | 60 | hero | Y | cam/cap/sfx | A | **L** | #1 wife's coat lapels crumpled; stiff CU hands (f45 pop, ghost hands) |
| 1.5-4.75 | 3.25 | 15 | hero | Y | sfx | A | **L** | #2 Klaus's right arm twisted behind his back while the minder takes his hand |
| 6.75-10 | 3.25 | 4 | bg | Y | - | A | **L** | #3 sofa extra with a bald white featureless head, dead centre, 3 s |
| 10.75-11.5 | 0.75 | 10 | hero | Y | sfx | A | **S** | #4 minder's arm straight out to the counter at 'storage fee' |
| 14.25-14.75 | 0.5 | 10 | hero | Y | - | A | **L** | #5 minder's arm bends backwards holding the beer ('and brought him') |
| 14.75-15.75 | 1.0 | 15 | hero | Y | cam/cap/sfx | A | **L** | #6 beers held out on a straight arm never land; Uwe's hoodie wipes the lens |
| 17.0-19.5 | 2.5 | 20 | mid | Y | - | A | **S** | #7 Klaus grins on 'scared' |
| 20.0-21.25 | 1.25 | 10 | mid | - | sfx | A | **S** | #8 minder's straight robot arm, hand through the desk |
| 21.75-23.75 | 2.0 | 12 | hero | Y | cam/cap | A | **L** | #9 A-pose minder holding nobody on 'their hands' |
| 24.0-26.25 | 2.25 | 15 | hero | Y | sfx | A | **L** | #10 straight arm back on the rope; bodies fill the lens |
| 26.25-27.75 | 1.5 | 35 | hero | Y | cam/cap/sfx | A | **L** | #11 toy-car man frozen in a crouch 'prayer' on 'raced toy cars' |
| 29.25-33.25 | 4.0 | 30 | hero | Y | cam/cap/sfx | A | **L** | #12 box-head TV camera, clone reporters in one raised-arm pose, reused wife, card-table corner + magenta blob in bottom 20% |
