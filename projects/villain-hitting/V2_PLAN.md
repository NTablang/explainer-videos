# V2 plan: villain hitting (from preview1 judges: visual 3.9, motion ~4.4, audio REWORK with SFX sync 3)
Reports: judging/visual-preview1.md, motion-preview1.md, audio-preview1.md. Rule: fix ROOT causes in the build_*.py files, no patch scripts.
Next preview = CLOUD 720p 16 spp at full 30 fps (~16 cr), so the judges see real motion (the v1 animatic was 15 fps shown double).

## RC1: The hook doesn't stage grandma + shoe as the hero (all 3 judges; it's the title object)
Evidence: grandma is first readable at 28.6 s; the shoe is a 2-3 frame smear at the top edge and a grey slab at contact.
Fix (DIRECTOR + PEOPLE):
- 0-4.2 s: the grandma's face (grey hair, cheek) in frame from frame 1, plus her green floral sleeve and aged hand gripping a
  clearly BROWN leather shoe. Shoe + hand fill >= 40% of the frame.
- Swing timing: a 4-6 frame HOLD at the top of every swing, the shoe side-on to the lens, then a fast down-stroke onto the
  paper man (contact in frame, never at the edge). Fewer strikes, aimed at the stressed words: grandma 66, shoe 111, touches 179,
  paper man 231, rips 311, shoe 915, plus at most 2 more.
- The shoe material must read as brown leather at contact (check that the rendered colour isn't grey; check the light on it).

## RC2: Mechanism beats aren't shown on their words (visual + motion)
Fix (DIRECTOR, with PROPS controls):
- RIP: `tear` animates IN FRAME on 300-320; the two halves separate visibly and are held >= 1.5 s.
- CLIENT: his knees/shins + white cuff stay in frame through lines 2-4 ("never touches them"). Undo the 0.5 m push-away, or
  frame wider/lower, so he is in the oblique.
- PORK FAT: the hand brings the fat into the jaw over 368-474; the fat is visible >= 1.5 s (PROPS: fat 2x larger, brighter rind).
  No 2.7 s freeze: the hand rubs the fat (small oscillation).
- FEEDING: 505-545, the two torn halves visibly go into the tiger's jaw, then the tiger drops into the can; fire on "burn" 570.
- Fill the dead spots at 11.3-13.3 s and 18.3-18.9 s with this action.

## RC3: Asset faults (visual)
- PEOPLE: the macro arm is bare and mannequin-like, so add the GREEN FLORAL short sleeve over the upper arm and an aged skin
  tone. Same side every time (from upper LEFT).
- WORLD: (a) the tin can material reads as cow-print/marble, so make it dull grey tin with orange-brown rust streaks; the
  fire-blackened rim is fine. (b) Delete the floating white capsule left of the altar. (c) Calendar: a 'MARCH' header 2.5x
  bigger (readable at phone size from 3 m), keep the huge '5'. (d) The altar box is too dominant in the hook, so scale it 0.8x.
- PROPS: banknote: remove the red smear; white border + portrait oval + guilloche lines on a green face; no number.
  Pork fat 2x.
- PEOPLE: the queue must read as a QUEUE: >= 40 visible people in a line along the kerb from the 3 m line-6 view, mostly
  STANDING in line, with ~30% sitting on the kerb.

## RC4: No life in people + camera timing (motion)
- PEOPLE/DIRECTOR: grandma swings in the wides (5b, 7a); the stall-row grandmas swing (time offsets); the queue idles (sway,
  fan waving, phone looks) via clip offsets; the client shifts or nods.
- DIRECTOR: the crane is an eased ~1.3-1.5 s move (no 0.7 s jump + 1.6 s hold); each yaw >= 0.5 s with ease; camera speed
  closer to the ref (median 1.42 %/frame vs ours 0.27): add a gentle push or drift in every beat.

## RC5: Grade (visual, measured)
- Close-ups: mean 0.49 -> 0.38-0.44, p95 >= 0.85 from candle/incense practicals and specular, not overall exposure. Shade
  under the flyover: a darker ambient, warm key from the altar side.
- Frame tighter so the red cloth is < 35% of the frame (lines 2-3 were 89-94% warm because of it).

## RC6: Sound never synced to the picture (audio)
- SOUND: map director/events.json names to the cue keys in build_cues.py (shoe_strike_fNNN -> slap, paper_man_rips -> rip,
  tiger_into_can -> can_drop, ...), and FAIL loudly on any unmapped name. Validate against director/events.json, never the
  own plan. Every SFX needs a visible cause (rip only when the tear shows; fat sounds only while the fat is in frame; slaps
  only on visible contacts; stamp only with the card). Hook strikes 8.6-14 per 10 s, heavy hits on the stressed words.
  Queue-area slaps +4-6 dB louder. Re-run after the new events.json.

## RC7: The heritage card is missing
- CAPTIONS: build the stamp card (HONG KONG INTANGIBLE CULTURAL HERITAGE INVENTORY · 2014, red seal style) into overlay.mov,
  popping in on 'heritage' f887 (scale pop 0.15 s) and held to ~f905, in the upper third, not overlapping the caption band.

Order: builders (world, props, people) and sound/captions in parallel, then the director integrates, then a cloud 720p
preview (~16 cr), then the 3 preview judges. Credit estimate for V2 up to the final: preview 16 + final ~126 + assembly ~5 = ~150.
