# V4 plan: villain hitting (fix round 3 of 3, the LAST under the stop rule)
- **Inputs.** The preview3 judges, all REWORK, all up on p2:
  - visual 6.75 (p2 5.6)
  - motion ~6.9 (6.0)
  - audio ~7.6 (7.4)
  - Reports: judging/{visual,motion,audio}-preview3.md.
- **USER (6:43pm).** The three gags felt tacky; they liked v2 because "it wasn't trying too much". Chosen: keep V3's real fixes and dial the gags down to ONE quiet, almost accidental glitch. New spec: script/GAGS.md.
- **Rule.** Fix ROOT causes in the build_*.py files; no patch scripts. Anything not in GAGS.md that looks like a glitch is a defect.
- **Credits.**
  - Spent ≈ 140 cr; balance 449.63 (measured 6:40pm).
  - V4 preview ≈ 45 cr and final ≈ 126 cr, so about 311 total, under the 600 cap.
- **After this round:**
  - Render the final at full resolution from the best version (V4 unless its judges score lower than V3).
  - Re-sync the sound on that render.
  - Run the final judges, then write SUMMARY.md.
- **Agents:** PEOPLE, PROPS, DIRECTOR, SOUND. WORLD and CAPTIONS have no V4 work.

## RC0: Gags dialed down (everyone)
- **DELETE G2 (T-pose client).**
  - Remove the `tpose` keys and the out-and-back whip at 5.0-7.1 s (motion D1).
  - On "But she never / touches them" (f150-200) the camera stays in the hand-tracking macro. The client's untouched knee and white cuff sit calmly at frame right.
- **DELETE G3 (the queue looks at you).** Remove the `look_at_cam` keys and the unison swish.
- **G1 floating shoe arm: back to v2 quietness.** v2 was the version the user laughed at: an accident nobody points at.
  - Delete the fan.
  - Don't key a showcase "real hand on knee" pose; grandma's real arm just rests naturally.
  - No hard flat sleeve cut lit or framed for display.
  - No side-on "show the gap" beat. The visual judge suggested one; we REJECT it per the user.
  - The camera frames the STRIKE, never the gap. If a viewer notices the arm, it should feel like they caught a mistake.
- **SOUND:** delete the G2 flick and the G3 swish. G1 gets nothing extra.

## RC1: The rubber client arm and the head grab (visual N1, motion D2, audio N1): the worst defect
- **Root cause.** Motion says the client's arm IK target stays keyed toward the note while the T-pose blends to idle. The arm stretches ~1 m and crosses his face at f191-204.
- **PEOPLE:**
  - Clamp IK stretch to the rest length (stretch 0 / use_stretch False) on EVERY rig.
  - The client's hand rests on his knee, or is keyed to the note only as far as a natural reach. Place the stool so his knees are ~0.3 m from the cloth.
- **DIRECTOR gate (new): bone length.**
  - For every armature, every rendered frame, every deform bone: world length / rest length ≤ 1.05.
  - The ONLY exception is G1's detached forearm, which is moved, not stretched.
  - Report the max ratio in STATUS.
  - Also check: no hand of another rig within 15 cm of the client's head on f150-260.

## RC2: Line 3-4 object truth (visual N3-N6, motion D3/D10, audio N2)
- **PROPS fat.**
  - A real glossy white pork-fat strip (~6x2x0.8 cm) with a pink meat streak, held between thumb and fingers.
  - It must NEVER intersect the tiger. Add a collide check: 0 frames with fat vertices inside the tiger mesh.
- **DIRECTOR rub.**
  - 3-4 rub strokes ON the closed lips, each moving ≥ 10% of the frame width (measured), at ≤ 0.6 s each.
  - On "bite" the jaw jams open with the fat wedged across the fangs.
- **One hand.** ONE freckled grandma hand with the green floral cuff in every macro of lines 2-4 (no bare pale arm).
- **Tear timing (D10).** The tear opens ON the contact frame (f310 ±1), while the shoe is still on the paper.
- **Feed.**
  - Feed the TWO TORN halves (zigzag edge visible) into the open jaw, and hold ≥ 1.5 s.
  - No whole paper man is glued in the jaw.
- **Banknote.** Out of the bottom third: next to the can at frame left, ≤ 10% of the frame.
- **Smoke (PROPS).** Replace the opaque emissive rope curves with soft wisps: a volume or low-alpha planes, ≤ 0.35 opacity, slowly drifting. They must read as smoke in a still.
- **Grade.** Line 3 mean ~0.40 with a visible soffit-shadow edge (the DIRECTOR lowers exposure or the sun; WORLD's sun_az_deg/sun_el_deg controls exist).

## RC3: Camera (motion D4-D9, visual N2, audio N6/N7)
- **Hook 0-2 s.** A push from the medium shot to a ≥ 40% hand+shoe macro (≥ 1 %/f).
  - The contact sits ABOVE the caption band: raise the brick ~5% H or tilt down.
  - G1 is just there, not featured.
- **Frame 0 must be clean.**
  - Key every action from f-20, so motion blur at f0 samples a continuous pose (no pre-roll jump).
  - The f966 framing must equal f0 (same camera key) for the loop.
- **Kill the f552→553 pop:** find the keyframe or constraint switch and remove it. The gate is no frame-to-frame jump > 25 %/f outside the planned whips.
- **Crane (21.3-22.3 s).** A 1.2-1.5 s eased rise peaking ≤ 20 %/f and landing on "bridge" (22.3 s), then a slow push instead of a hold. It must clear heads (gate_collide 0).
- **Yaws** ≤ 25 %/f; the near column must never fill > 30% of the frame mid-move.
- **Line 6 (23.4-27.0 s).**
  - ONE continuous lateral dolly at 1-2 %/f; no stop-start.
  - The queue is in frame by "queue here" (≈ 25.0 s).
- **End (30.0-32.2 s).** A slow push (≥ 0.5 %/f) that lands exactly on the frame-0 framing.

## RC4: Wide-life assets (visual N7-N9)
- **PEOPLE queue.**
  - Umbrellas parented to a hand bone (the hand closed on the handle), or removed.
  - Zero interpenetration between queue/row people (bounding-capsule check).
  - Waiting idles (weight shift, phone, fan), never a mid-stride walk.
  - Keep the variety from LIB/tools/variants.py.
- **Row grandmas.** The 2 nearest row grandmas hold shoes and swing visibly.
- **Wide strikes.**
  - Intervals truly jittered 12-22 f; the measured spread must be ≥ 5 f (now about 1 f).
  - The DIRECTOR verifies this in events.json, not just in PEOPLE's config.
- **Hero grandma off-screen in line 6:** no wide-strike events are published for her while she is out of frame.

## RC5: Sound synced to the RENDER (audio N2-N5, N8, motion D11)
- **The DIRECTOR publishes events.json measured on its own animatic of the final camera** (as in V3), plus:
  - a `visible_px` per event: the box area at that frame
  - a `bus_peak` event for the coach in the crane wide
- **SOUND:**
  - **Gain by readability, not by box-area class.**
    - 7a strikes (f830/846/861/879) are MEDIUM: about −8 to −10 dB, a light slap + thump, and the VO duck ≤ 2 dB.
    - F897 is CLOSE.
    - The last 5 s must build into the loop strike.
  - **Queue accents** are chosen by on-screen size at that frame:
    - The nearest row grandma's real downstroke gets the accent.
    - Tiny or far contacts stay texture.
    - No accent ever lands on a raised arm.
  - A soft coach pass-by on `bus_peak`.
  - Delete the G2/G3 gag sounds.
- **COORDINATOR (me):**
  - The preview mp4 comes back from the cloud box.
  - SOUND runs `sync_director.py --measured --video renders/villain-v4-preview.mp4` and rebuilds master.wav.
  - I remux the audio locally (`ffmpeg -c:v copy`) before sending the link. No box time is spent on the re-sync.

## Order and deadlines (12-hour clock)
1. PEOPLE and PROPS start now and finish by 8:00pm. SOUND builds its tools and cue logic now.
2. The DIRECTOR starts the camera work (RC3) and the gates at once on the current components, integrates the builders' V4 .blends when their STATUS says "V4 DONE", and finishes by 9:00pm.
   - Deliverables: villain.blend (packed), render.py byte-identical, events.json, and gate/board.jpg.
3. Cloud preview4 (720p/16 spp, 2 boxes).
   - Ship the frames as ≤ 115 MB parts to the last box and assemble there.
   - Download the mp4, re-sync the sound on the render, remux, then send the link and the side-by-side.
4. Run the preview4 judges, then the final render.
