# VISUAL FIDELITY & OBJECT TRUTH: gas-v1-preview (preview1)

Judge: independent, lens = visual fidelity and object truth. First round, so there are no earlier defects to re-check.
Candidate: renders/gas-v1-preview.mp4 (31.1 s, 933 f, animatic upscaled from 360x640). Reference: refs/videos/disneycastle_UgP7_6_i1J4.mp4.
Per the COORDINATOR NOTE I did NOT grade resolution, noise, missing shadows or motion blur. I took the look and brightness numbers from
director/STATUS.md (LOOK table, shadowed stills) and director/gates/look_board.jpg.

## Evidence (all saved in judging/visual_work/)
- `c1..c4.jpg`: every frame of the candidate at 4 fps, 0-32 s, with timestamps. `r_all.jpg`: the reference at 2 fps.
- `pb1..pb7.jpg`: beat-matched boards (reference | ours) at 540x960: hook, hero wide, night, mechanism, reveal, payoff.
- `bend.png`: crop of the column bend at 25.5 s. `sbs13.png`: side-by-side at 13 s. Plus the shadowed look_board.
- I watched every board at phone size and asked at each beat: what am I looking at, what changed, why?

## Scores (1-10 vs the Disney reference; 10 = indistinguishable)
| sub-criterion | score | one-line reason |
|---|---|---|
| Hero readability (still test, sound off) | 4 | car, pumps and column read; drop, ghost deck, pipe interior, outfall and roof water do not |
| Object truth / asset fidelity | 4 | car and dispensers are real; nozzle is a low-poly beige blob, sheen reads as a soap bubble, river reads as a canal or pool |
| Mechanism shown physically | 3 | roof water entering the column is never shown, the column bend is physically impossible, rust has no cause |
| Story clarity for a first-time viewer | 3 | the station/canopy is never seen whole, so "why it looks like that" has no "that" |
| Staging and composition (incl. caption band) | 5 | one continuous world and a good loop echo; heroes sit in the caption band at 11.6 and 29.8 s |
| Look / grade (director's shadowed numbers) | 4 | off-target in 8/10 beats; the canopy is never the glowing hero; under the deck it reads as a lit garage |
| **Overall (visual lens)** | **4** | |

## Director's listed weaknesses: confirm or reject
1. Look numbers off-target: **CONFIRMED, and worse than stated.** The real problem is the picture, not the numbers. Disney's night act
   (9.0 s) is a glowing hero against navy. In ours the canopy underside is a flat grey-beige office ceiling (5.0 s, 22.5-25 s) and
   nothing glows. Warm% is high (50-81%) only because the beige pad and red car fill the frame, not because practicals glow.
2. L8 splash small and low; L1 nozzle leaves frame while the drop falls: **CONFIRMED.** At 2.5 s the drop is a ~5 px dot (about 1% of width),
   visible for 2-3 frames, with no splash at 2.8 s. At 29.8-30.2 s the second sheen sits under the caption "a few drops" / "of gas".
3. Grate in caption band; pastel inlet tube; pipe water mound: **CONFIRMED.** 11.6 s: the grate fills the lower half, with a pastel tongue above it.
   11.75-12.25 s: the "storm pipe" reads as a **sink or toilet bowl seen from above** (curved grey bowl, central chrome drain ring, iridescent tongue).
4. Outfall exit dark; headwall fills frame: **CONFIRMED (mild).** 12.5 s: a ring and dark disc, then the headwall. Separately, the outfall mouth on the
   headwall reads as a white wall-mounted ring fixture (towel-ring or toilet-roll-holder look), not a pipe end.
5. Roof gutter water hidden: **CONFIRMED, and it breaks the core line.** 14.5-15.5 s shows a speckled grey roof in rain with two trenches.
   No water visibly runs anywhere, and the camera jumps to ground level (15.75 s) without showing water entering the column top.
6. L7 fascia peel small: **CONFIRMED, and it does not read at all.** 22.75-24.5 s: a green band sits in the top-left corner. No panel visibly
   separates or flies. Only the slanted rain says "storm".
7. Rain as thick sticks: not graded (motion blur is in the final). However, the background **rain curtain** beyond the deck (0-1 s, 4-6 s,
   16-18 s, 22-28 s) is a flat static-like wall that reads as TV noise on a backdrop card. Motion blur will not fix that. Class: asset.

## Defects they missed (timestamp / what / why it matters / root cause)
1. **25.5-28.0 s, the column bend is physically impossible.** The column pivots at its base, but its **top leaves the ceiling**,
   which stays perfectly flat and intact. The canopy is not touched and nothing tips. The x-ray pipe **stays vertical and attached to the
   deck** as a separate glass rod beside the bent column (see `bend.png`, 25.5 and 26.6 s).
   - Why it matters: the payoff image ("collapsed columns with pipes inside") shows a pole falling out of a roof that floats on its own.
     The pipe visibly is NOT inside the column. A viewer sees a glitch, not a failure.
   - Root cause: **mechanics** (the deck corner is not parented or deformed with the column; the pipe is not bound to the column).
2. **Whole video, the "that" is never shown.** There is no exterior wide of the glowing canopy, the station or its roof as an object, at the hook
   or at the payoff. Disney shows the whole castle at 1.0 s and ends wide on it with a height bar (34.5 s). Our widest frames are a low
   under-deck view (22.5-25 s) and a partial roof top (14.5 s).
   - Why it matters: the title promises "why does the gas station look like that". A first-time viewer never gets the iconic silhouette
     (big flat glowing slab on thin columns), so the answer has nothing to attach to. There is no spatial payoff.
   - Root cause: **staging/camera** (the script also asks for the macro to return to the nozzle, but the playbook rule 8 / R11 pull-back is missing).
3. **0-2.3 s and 28.3 s, there is no "you".** "When you fill up" is shown with a nozzle that is in the car and then drifts out by itself. At 28.3 s it
   **hovers in mid-air** beside the car at waist height with no hand or person.
   - Why it matters: an object floating on its own breaks object truth in the first second (the swipe moment). Disney uses people and hands in
     most acts. The hook loses the "you are here" situation.
   - Root cause: **asset/staging** (needs a hand or arm; a rigged person from the library is enough).
4. **2.3-3.5 s, the fuel drop and sheen do not read as gasoline.** The drop is about 1% of the frame width and on screen for about 0.1 s, with no splash.
   The sheen then grows into a pastel pink-green **disc that looks like a soap bubble or sticker** lying on dry beige tile.
   - Why it matters: "a few drops of gas" is the noun the whole video protects. The viewer must see the drop fall and land.
   - Root cause: **asset** (drop scale and hold) + **grade** (sheen material: it needs a thin film with an iridescent edge, not a saturated opaque disc).
5. **10.0-10.5 s, the "what-if" deck removal reads as a mouldy ceiling or blueprint.** The deck shows a grid of white lines with white blotchy
   holes eaten out of it (a noise-mask dissolve). It is on screen about 0.3 s and is never shown being lifted away.
   - Why it matters: this is the one device that tells the viewer "imagine there were no roof". If it fails, the rain hitting the pad at 10.5 s
     looks like a leak, and the rest of the line-4 chain looks like a random tour.
   - Root cause: **staging/mechanics** (copy the reference's single clean device: the section lifts away whole, or one clean ghost fade held ≥ 1 s).
6. **6.5-10.0 s, the "wet/dry line" is absent.** On "it must keep rain off those drops" the frame is the car flank, dry tile and the sheen. Rain is
   only a slit at the far corridor end (8.4 s still).
   - Why it matters: the core contrast (the drop is dry here, rain is right there) is never in one frame. "Keep rain off" is heard, not seen.
   - Root cause: **camera/staging**.
7. **15.75-19.5 s, the hidden pipe doesn't "sneak" anything.** The x-ray column is a clear glass prism with white edges and a frosted rod inside.
   No falling water or flow direction is visible, and there is no link from roof to gutter to column top.
   - Why it matters: this is the reveal line ("sneaks down a pipe hidden inside the columns"). The pipe is shown, but the water's path, which is
     the mechanism, is not.
   - Root cause: **mechanics** (water FX inside the pipe, shot continuous from the gutter) + **asset** (the column should read as painted
     steel with an x-ray cut window, not a glass box).
8. **19.75-22.0 s, the rust is a decal, not corrosion.** A uniform orange speckle texture fills both glass walls of the column at once, top to bottom.
   It does not bloom from the pipe and there is no leak, drip or condensation as a cause.
   - Why it matters: "that pipe can rust the column from inside" needs cause → effect. What the viewer sees is "the column turned orange".
   - Root cause: **mechanics/asset**.
9. **12.75-14.25 s, the river reads as a canal or swimming pool.** It is a concrete channel with a handrail, dark green flat water, a bright yellow
   lamp reflection, and an unidentified white floating object (fish? leaf?) at the bottom right. The purple plume is the only readable hero.
   - Why it matters: "into the river" should land as nature being polluted, which is the stakes. Right now it is an urban drain basin.
   - Root cause: **asset/staging** (riverbank, vegetation, a wider view of the outfall into a real river).
10. **4.25-6.25 s, "this giant roof" has no giant.** The camera looks up at a flat grey ceiling with one square light panel and a white post. There is
    no edge, no fascia, nothing to give scale, and no glow. Compare Disney 1.0 s, where the castle fills the frame from a low angle.
    - Root cause: **camera/staging + grade**.
11. **14.5-15.5 s, possible continuity error.** Seen from the roof, the red car appears beyond the fascia edge (outside the deck, in the rain), even though
    it is parked under the canopy in every other beat. Please verify in the scene.
    - Root cause: **staging**.
12. **11.0 s and 11.25 s, unreadable frames during the streak-to-grate run.** At 11.0 s: a dark slab with a glow and big white rain sticks. At 11.25 s:
    the car seen through a cage of white lines (the ghost deck wireframe still on).
    - Why it matters: in ~0.5 s the viewer cannot follow the streak to the grate.
    - Root cause: **camera/staging**.

What works: it is one consistent world (car, dispensers, columns, pad), the car and dispensers are real and recognisable, the storm act reads
as a storm, and the end (30.5-31.0 s) echoes frame 0 closely, so it loops well.

## The 3 changes that would raise the score most
1. **Make the mechanism chain physically true and continuous.**
   - Show water running on the roof → into the gutter → dropping into the column top → visibly falling down the pipe inside a steel
     column with an x-ray window.
   - Bloom the rust outward from the pipe or a leak.
   - Rig the bend so the deck corner tips with the column and the pipe bends inside it. No column top leaving the ceiling.
   - Fixes #1, #7, #8 and director #5.
2. **Rebuild the hero props and devices so a still reads with sound off.**
   - A hand or person on the nozzle.
   - A drop ≥ 3-5% of frame width, held ≥ 0.5 s, with a splash, and a thin oily film sheen (not a pastel disc) on concrete.
   - One clean deck-lift what-if device, held ≥ 1 s.
   - A concrete storm pipe and a real river outfall (bank, plants).
   - Keep every hero above the caption band.
   - Fixes #3-#6, #9, #12 and director #2-#4.
3. **Show "that": an exterior wide of the big glowing canopy at night in the rain**, early (on "this giant roof") and as the payoff pull-back
   before the return to the nozzle. The canopy underside must be the brightest warm region against a navy sky (night recipe). This also
   fixes the look gate. Fixes #2, #10 and director #1.

VERDICT: REWORK
