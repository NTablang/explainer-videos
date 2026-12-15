# V3 plan: villain hitting (fix round 2; from the preview2 judges: visual 5.6, motion 6.0, audio 7.4, all REWORK)
- **Inputs.** Reports: judging/{visual,motion,audio}-preview2.md. NEW house style: script/GAGS.md (3 planned gags, PLAYBOOK §0b).
- **Rule.** Fix ROOT causes in the build_*.py files; no patch scripts.
- **Credits.** Spent so far ≈ 95 cr. V3 preview on cloud (720p/16 spp, 2 boxes) ≈ 40 cr, final ≈ 126 cr, so the total stays well under the 600 cap.
- **Deadlines.** Builders by 5:30pm, sound and captions by 5:30pm, director by 6:45pm, then the cloud preview3 and the judges.

## RC0: House-style gags (NEW, all agents; script/GAGS.md is the spec)
- **G1 floating shoe arm.** PEOPLE builds it and the DIRECTOR stages it in lines 1-2 plus the loop end.
  - A detached forearm in the floral sleeve, with a clean flat sleeve cut. Grandma's real right arm rests on her knee, holding a fan, in the same frame.
  - Make it SHARP: no ghost smear at contact.
- **G2 T-pose client on "touches them".** PEOPLE adds a `tpose` control (0→1); the DIRECTOR keys it.
  - Hold it f165-~190, then snap to idle in 1-2 frames.
  - Frame the client's whole seated body in a slightly wider oblique on that beat.
- **G3 the queue looks at you on "hours".** PEOPLE adds a `look_at_cam` head-turn control on the queue; the DIRECTOR keys it.
  - f770-800: a turn of 4-6 frames, a hold of ~0.8 s, then turn back.
- **SOUND:** G1 is played straight. G2 gets silence or one tiny cloth flick. G3 gets one soft unison cloth swish.

## RC1: Lines 2-4 are a small tabletop seen from 60 cm (motion N1-N3, visual N6; the biggest score drag)
- DIRECTOR: re-stage f159-594 as a **hand-tracking macro**.
  - Camera 25-35 cm from the working point; hand + prop >= 40-45% of the frame.
  - Railings at most in the top 20%.
  - A continuous push or drift with median camera speed >= 1 %/f (ref 1.42).
  - The arm always enters from the upper left.
  - After G2, keep the client's knee and white cuff at frame right through line 4.
- Fill the 10.7-12.4 s near-freeze with a slow push onto the torn halves.
- PROPS: paper man 1.4x and propped more upright (contrasted white on the grey brick) so "a paper man" reads, not "block".

## RC2: Mechanisms not shown on their words (motion N4/N5, visual mechanism, audio N4)
- **Sharp contacts.** Every strike has a sharp contact frame: a 2-frame hold at contact, and lower the shutter at contacts if needed. Grandma's face is sharp on frame 0 and on "grandma" (f66).
- **RIP (311):** a big tear, with the halves pulled >= 3 cm apart, lit white (not grey).
- **FAT (368-474):**
  - PROPS: a thumb-sized pork-fat strip with a clear white rind.
  - DIRECTOR: 3-4 visible rub strokes on the tiger's mouth.
  - PROPS adds a `jaw_open` control; on "bite" (474) the jaw visibly JAMS OPEN with the fat across the fangs.
- **FEED (500-545):** the hand is in frame on "feeds" (505). It pushes the torn halves into the OPEN jaw from the side (not under the palm), and they are held >= 1.5 s.
- **CAN AND FIRE:** PROPS makes the tiger's fold-stand go into the can with the tiger (no stray yellow card left on the cloth). Fire on "burn" 570.
- **"Five minutes" (608-618):** hold the incense-stub pot >= 0.8 s at >= 25% of the frame BEFORE the crane starts.

## RC3: Big moves and wide life (motion N6-N10, visual N4)
- **Crane:** must clear grandma's head (gate_collide: 0 frames inside a character). The column sits at the frame EDGE, not the centre, and the deck overhead reads as a bridge. End on a slow push, not a 1.2 s hold.
- **Line 6:** a slow lateral dolly along the queue (G3 lives here).
  - The 2 nearest row grandmas are big enough to read their swings.
  - Seated idlers fan and check phones.
- **Wide strikes:** jittered intervals of 12-22 f, never every 15 f. After the burn she beats the NEXT customer's fresh paper man on the brick (gives the wide slaps a target). The 7a strikes come down ONTO the brick, with paper ash on it.
- **Heritage card (887+):** the camera is settled or slow (< 1.5 %/f) while the card is up, and still lands on the frame-0 macro by 915. The loop must match frame 1.

## RC4: Asset faults (visual N1-N5, N9, can)
- PEOPLE:
  - **The wide grandma = the SAME macro rig** (light grey perm, smiling face, brown shoe). Delete the brown spike parented to her head; check what it is (a mis-parented shoe?).
  - **False-colour skin:** the line-6 row and the 7a client faces render neon red or magenta. Find the material or emissive root cause and fix it at source.
  - **Row variety:** use LIB/tools/variants.py (tints, clip offsets, accessories) to make the row varied. The queue itself stays copy-paste on purpose for G3.
- WORLD:
  - **Pavement:** a real paver texture scale in the wides, not a red noise carpet.
  - **Can:** a rolled rim and ribs, with grey tin showing between the rust streaks.
  - **Calendar:** the MARCH header 2x larger, not clipped by the grey band.
  - **Taxi (only if cheap):** a red sedan read (Toyota Crown-like) rather than an SUV with a roof rack.

## RC5: Grade (visual, measured)
- **Lines 2-4:** in the SHADE of the flyover, with the soffit shadow over the cloth and the bright street behind. Use a warm candle or incense practical plus specular on the brass pot and the can.
  - Targets: mean ~0.40, p95 >= 0.85, sat >= 0.42.
  - Now: 0.46-0.49 / 0.72-0.81 / 0.33-0.41.
- **Wides 5b and line 6:** mean >= 0.36 (now 0.30-0.33).
- **Hook:** add a hot highlight to reach p95 >= 0.85 (the ref reaches 0.94).

## RC6: Sound synced to the RENDER, not to declared frames (audio N1-N3, N5, N7)
- DIRECTOR: events.json is MEASURED on its own render of the final camera, not declared. Include the contact boxes for fat_on_mouth, rub strokes, bite, halves_in_jaw, the G2 snap and the G3 turn.
- SOUND:
  - `sync_director.py` FAILS when a cue's frame differs from a render-measured frame by more than 2 f.
  - Squish only on fat-on-mouth CONTACT; the entry gets a soft rustle at most.
  - The bite squish lands on the measured bite frame.
  - Replace `tin_can_fall` with a paper-into-tin brush or drop.
  - Last third: 6-8 distinct audible queue slaps (2 nearest stalls, about −10 dBFS stem peak) placed in voice gaps (24.6-24.8, 25.5-25.7, 26.0-26.9 s); the rest becomes a −30 dB texture.
  - Whips and the stamp lead their words by 2-3 f.
  - Duck the rip 3-4 dB under "rips".
  - Gag sounds per RC0.
- COORDINATOR: after the V3 preview renders, run sfx_sync on it and have SOUND re-sync any event > 2 f off before assembly.

## RC7: Captions
- Heritage stamp card: hold >= 1.3 s (f887-926), placed up and right so it does not cover grandma's face during the descent.
- cards.json stays (timing 9/9).

## Order
1. WORLD, PROPS, PEOPLE, SOUND and CAPTIONS run in parallel (agents/v3_*.md).
2. The DIRECTOR starts its camera re-stage on the current components right away, then integrates the builders' V3 .blends when their STATUS says V3 DONE.
3. The director runs the gates (collide, motion, measure_still on every beat, gag stills) and writes events.json measured on its own render.
4. Cloud preview3 (720p, 16 spp, 2 boxes; keep box A alive until B sees all frames).
5. Sound re-sync, assembly, send the link, then the preview3 judges (who also get GAGS.md).
