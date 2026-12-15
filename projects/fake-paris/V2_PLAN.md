# Fake Paris v2: consolidated root-cause plan
Written 12:20am 2026-12-10. Sources: judging/visual-r1.md (4/10), judging/motion-r1.md (4.5/10), judging/audio-r1.md (REWORK).
Rule: fix the 6 root causes below. Do not patch symptoms frame by frame.

## Scoreboard v1
- **Visual 4/10.** Warm pixels 3.2% (refs 22-30%). p95 brightness under 0.6 in 7 of 9 beats. The brightest thing on screen is the sky.
- **Motion 4.5/10.**
  - The camera is fully still 16.5% of the time (refs 0.2-8.9%), and the first visual change is at 1.2 s (refs 0.1 s).
  - Movement inside the frame is 0.40 (refs median 0.91).
  - More than 80% of the runtime is extreme wide shots.
- **Audio: REWORK.** The narration has 8.4 s of pauses (refs 0.2-1.0 s), and speech runs at 207 wpm between pauses. F0 is 121 Hz (war refs ~170 Hz). The first sound effect lands at 7.87 s (refs 0.4-2.2 s).
- **What works (keep):**
  - one continuous world, with whips instead of cuts
  - every light action lands on its stressed word
  - the canvas roof glow, the engineer asset and the Eiffel bulbs
  - mix levels, and speech-to-text 110/110

## Root causes and fixes

### RC1. Narration timing (it drives everything downstream, so it goes first)
- **Cause:** the TTS take has 20 pauses; we then sped it up with atempo 1.054.
- **Fix:**
  - Re-voice with a slower setting and no atempo.
  - Close every sentence gap to ≤0.2 s by editing the waveform on word boundaries (words.py timings).
  - Targets: ~165-175 wpm including pauses; total pause 0.2-1.0 s.
- **Voice:** audition 3 lighter voices nearer 160-175 Hz F0 against Fraser. Measure F0 and wpm in audio/VOICE.md, then pick by measurement plus a listen.
- **Length:** 109 words at 170 wpm is about 38.5 s; the refs average 30.8 s. Optional trim to ~95 words, which needs the script judge re-run (agents/script_judge.md). Candidate cuts:
  - "You see,"
  - "an engineer started faking them" → "an engineer faked them"
  - fold "No bomber ever saw it" into the line before
- **Output:** a new vo_final.wav and words.json, which define the new frame ranges for every line.

### RC2. Wrong night recipe (grade and light rig)
- **Cause:** ambient sky and ground light dominate, and the lamps are neutral, not warm.
- **Fix:** build the two-colour rig from REFS.md.
  - Every practical is warm (~#f0bf99): Paris windows and street lamps, decoy lamps, train pools, Eiffel bulbs.
  - Sky and ground ambient drop; the upper sky goes navy.
  - Remove the moon glint on the Seine.
  - Unlit decoy roofs go dark, not light blue.
- **Gate (measured on stills before any render):** in every beat, warm pixels ≥ 20%, p95 ≥ 0.6, mean luma 0.25-0.35, and the brightest region is a practical.

### RC3. World reads as a map, not a place
- **Cause:** an infinite tiled ground plane, a Paris that ends in a hard disc, and a decoy that is a dot grid.
- **Fix:**
  - **Farmland:** real fields, hedgerows, trees, roads and villages (BlenderKit first).
  - **Paris edge:** suburbs that feather out from the city.
  - **Decoy:** a district with building masses, a station shed, streets, earth ground and canvas-strip rails.
  - **Clean-up:** delete the floating hexagon and orb emissives and the black specks near frame 0.
  - **Workers:** a few people with lamps near the engineer (Higgsfield image → meshy, as for the engineer).

### RC4. Camera plan was an aerial tour
- **Cause:** camera_plan.py framed the geography, not a hero.
- **Fix:** rewrite camera_plan.py around a hero in every beat. Heroes fill ≥ 25% of frame width (target 40%) and sit above the caption band (y < 70%).

| Line | Picture |
|---|---|
| L1 | The camera moves from frame 0: a Gotha flies over **lit 1918 Paris** (not over the decoy; v1 contradicted the ending). The ground scrolls and the props turn. |
| L2 | Blackout block by block on "dark". The bomber returns as the hunter, and a few stray warm windows stay on for "lights left on". |
| L3 | A medium shot of the engineer, animated (gesture, head turn), with workers switching lamps on. Hold ≥ 1.5 s. Arrive by a matched move, not the 12.73 s snap. |
| L4 | Camera under the canvas: lamps switch on, the glow comes through, then the camera rises above the glowing roofs. |
| L5 | Medium shot from above: a carriage-length light patch visibly **steps** along the fake track (not runway lights). Clicks stop when the train stops. |
| L6 | The district dims and **stays dim** (v1 re-brightened at 27 s). |
| L7 | A large bomber turns away over the unfinished decoy and leaves into cloud. |
| L8 | Switch-off row by row. Hold the dark decoy ≥ 1.5 s. |
| L9 | A matched whip (no zoom-blur > 0.5 s) to the engineer, older, at the tower, held ≥ 1.5 s. Bulbs cascade up the tower, held close ≥ 1.5 s, then the pull-back after "bulbs" (not during it). |

- **Transitions:** rebuild 12.73, 19.27 (flash cut plus ghosting), 31.6-33.0, 33.3 and 34.37 (passes through a building) as shared-pose whips.
- **Gates (automatic, on the animatic, before any cloud render):**
  - collision check: the camera ray versus scene BVH per frame, with a minimum clearance of 2 m
  - camera fully still ≤ 5% of frames, with no run > 0.5 s
  - first change by frame 3
  - zero hard cuts above scene score 0.3 unless intended

### RC5. Caption spec was wrong
- **Fix:** match the craft refs.
  - Sentence case, bold humanist sans (Verdana-Bold-like), white with a soft drop shadow.
  - Height ~0.043 H, centre 0.77 H.
  - Minimum card length 0.35 s: merge the "LIT UP" and "ON THE" flashes.
  - Re-cut from the new words.json.

### RC6. Sound hook
- **Fix:**
  - A mid-band Gotha engine drone and flyby from frame 0, with a transient inside 0.5 s.
  - A whoosh on every whip.
  - Train clicks tied to the visible train only.
  - The switch-off clunk on the first row going out.
  - Rebuild from build_cues.py against the new VO and the new camera keys. Keep −10 LUFS and voice ≥ +13 dB.

### Process gap (why v1 shipped these)
We sent the full render to the cloud without measuring the animatic for warm %, stillness, collisions or card length.

**v2 rule:** a low-res cloud preview (540x960, 16 spp) plus all of the RC2, RC4 and RC5 gates, plus a quick judge pass, must clear before the full render.

## Order and parallelism
1. **RC1 voice** (me): ~30 min. This locks the timeline.
2. **In parallel, from the new timeline:**
   - World/light agent: RC2 + RC3, on paris.blend and decoy.blend
   - Director agent: RC4 camera_plan, animation, transitions, gates
   - Captions agent: RC5
   - Workers asset: Higgsfield
3. Assemble director/fakeparis.blend, then the preview render on the cloud (~10 credits), then gates and a preview judge.
4. Full render on 6 L40S boxes (~85 credits) and assembly (~10 credits). Sound (RC6) is rebuilt against the locked picture.
5. Deliver v2 and the side-by-side immediately, then run the 3 judges.

**Estimated spend:** ~120-150 credits (balance ~655). **Estimated time:** about 4-6 h wall clock.
