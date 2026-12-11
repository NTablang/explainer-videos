# LESSONS_RAW: what the airplane-rivet Short taught us (v0 to v4)

Ground truth: `/Users/hanstablang/Code/downloads/LuIEW21RW0Q.mp4` (Zack D. Films-style, "why airplanes use rivets",
1080x1920, 30 fps, 61.9 s, 183 words, about 177 WPM).

Source keys used below:
- **T** = earlier Codex session transcript, `.context/attachments/6oYFBV/pasted_text_2026-12-07_16-58-18.txt`. Line numbers are given as T:Lnnnn.
- **S4** = v4 Claude session log, `~/.claude/projects/-Users-hanstablang-conductor-workspaces-explainer-videos-pretoria/a68c29b6-*.jsonl`. Timestamps are UTC, 2026-12-08.
- **QA** = `rivet-recreation/QUALITY_AUDIT.md` (audit of v1).
- **FA** = `video-analysis/forensic/FORENSIC_AUDIT.md` (audit of v2).
- **V3A** = `rivet-v4/audit/V3_AUDIT.md`.
- **CP** = `rivet-v4/CHECKPOINT.md`.
- **BB** = `rivet-v4/agents/BEAT_BRIEF.md`.
- **J-vis / J-mot / J-aud** = `rivet-v4/judging/{visual,motion,audio}-r1.md`.
- **RA / RC / SH** = `rivet-v4/audio/REFERENCE_AUDIO.md`, `rivet-v4/captions/REFERENCE_CAPTIONS.md` and `rivet-v4/spec/SHOTS.md`.
- **Gate** = `.cursor/rules/video-quality-gate.mdc`.

---

## 1. Timeline of versions and what the user said each time

| Ver | Pipeline / artifact | What we claimed | User's words (verbatim) |
|---|---|---|---|
| v0 (trial) | `claude-animation-skills/zach-d-films` (three.js procedural cartoon), armor-vs-bullet sample, local Kokoro TTS | e2e pipeline works | "how is narration being done?" then switched to ElevenLabs (T:L586, L603) |
| Study | Reference analysis of both example videos (`video-analysis/NOTES.md`) | 178 WPM, problem→but→solution chain, 2-4 word captions, callback ending (T:L748-765) | "you might want to transcribe the example videos … see their cadence and how that matches frame by frame to keep that retention engine" (T:L825) |
| **v1** | Three.js rivet recreation + Blender-built GLB airplane for the payoff (`rivet-recreation/airplane-rivets-elevenlabs.mp4`). ElevenLabs George, time-stretched with atempo 1.0533 to 61.906 s | "pacing, narrative structure, captions, and mechanical clarity are now quite close to the reference" (T:L1476) | "you should compare our output to the example reference video and find out differences because there are **egregious mistakes**/differences there...." (T:L1478). Then: "there gotta be a way of making these 3d figures a little bit more **true/correct/high fidelity** … find out how they make their videos? maybe there's something there that we missed" (T:L1572) |
| Gate | 10-s Blender "fidelity gate" (`rivet-fidelity-gate/rivet-fidelity-gate-v1.mp4`). The still review went REJECT → NEEDS FIXES ×2 → READY (T:L2074-2235) | "clears the ten-second fidelity gate" | "ok that's definitely way more better. in the future, you should have **judges that grade your output based on certain criteria** and have a **continuous review loop** going before handing it off to me so there's less back and forth" (T:L2447). This became the Gate rule. |
| **v2** | Full Blender rebuild, mostly procedural primitives plus a licensed A320 in a separate payoff scene, white-flash bridge (`rivet-full-rebuild/rivet-full-rebuild-v{1,2}.mp4`). Three judges on a 1-5 scale, pass at ≥4 | "Final v2 passed all three independent judge gates" (T:L4446) | "Oh my god. This is the **most bad and poorest implementation** ive ever seen so far … look at it frame by frame and tell me why its wrong/bad" (T:L4463). Then: "what if all this time all you've been doing is being **reactive to the judges concerns**... what if you took a stepped back and really tried to understand the **root cause** of the issues as if you're **the viewer watching this short for the first time**" (T:L4696) |
| Forensic | FA: viewer-first audit; the scores we gave ourselves were 2-3/10 | "The current video needs a rebuild, not another polish pass" (T:L4925) | "ok fix it then" (T:L5003) |
| **v3** | Blender rebuild with a weld gate first, then asset-first (BoltFactory screw, real countersink, volume-preserving upset); three judges on 1-10 against the reference (`rivet-rebuild-v3/final/rivet-recreated-v3.mp4`) | visual 7.2, motion 8.1, technical 9; "remaining weaknesses are mostly art-direction polish: the teal environments are flatter" (T:L7740-7748) | Mid-build: "i also just generally think that the **items being presented in the visuals are very poor representation of what it is supposed to be representing**" (T:L5424). After delivery: "i really just dont like all of our prior attempts so far … use **blenderkit** … to get **real assets people have alr made** instead of making one from scratch" (S4 01:00) |
| **v4** | One BlenderKit A320 world cut open ahead of the wing. Seven parallel agents: captions, audio, shot spec, and four beat builders. Every beat was gated against paired reference frames. Native 1080x1920 EEVEE (`rivet-v4/final/rivet-v4.mp4`) | judges r1 all REWORK (visual 4-7, motion 5-7, audio 5-9) | Process asks: "make sure to have **checkpoints** … so we can run these multiagents again if they get canceled by the credit limit" (S4 01:1x); "yeah actually you should give me the assembled cut while you're giving it to the three judges" (S4 05:09). Verdict: "**woah, that actually is very very good**" (S4 06:20); "This is actually pretty good and **I really really love it**" (S4 06:28); a side-by-side ref-vs-ours video was requested and liked |
| Study | This lessons pass plus the top-30 study | — | "Be sure to utilize multi-agents"; "Instead of making assumptions please, please, please **measure** all these features" (S4, after 06:28) |

Time cost:
- v1: about 1 session.
- v2: full render of 1,857 frames in 3 partitions (several hours), then a 764-frame selective re-render (T:L3232-4373).
- v3: multi-hour.
- v4: about 5 h 20 min from the start (01:00) to the judged cut (06:16), including a 1 h internet outage and GPU sharing.

---

## 2. Every distinct failure, with its root-cause class

Classes: pipeline / assets / staging / mechanics / camera / timing / audio / captions / process / review-design / tooling.

### 2a. v1 (three.js), from QA and T:L1804-1830

| # | Failure | Evidence | Class |
|---|---|---|---|
| 1 | Picked a procedural cartoon engine for a high-fidelity mechanical recreation. The skill itself says "cartoon people, props and effects built in Three.js" | QA §Root cause; T:L1620 | pipeline |
| 2 | Fasteners pass through solid plates with no holes modelled | QA #2 | mechanics |
| 3 | Rivet tail is a sphere scaled into a sphere, not a shank mushrooming to fill the bore | QA #3 | mechanics |
| 4 | Flush rivet pushed into an uncut plate (no countersink) | QA #4 | mechanics |
| 5 | Screw is a spring-like tube; nut and hole are cosmetic | QA #5 | assets |
| 6 | Weld doesn't change the metal; the crack is a black line laid on top | QA #6-7 | mechanics |
| 7 | Each beat on a disconnected mini-stage with hard resets at 26.3, 32.8, 40.7, 45.1, 50.2 and 55.9 s | QA #9 | staging |
| 8 | Toy airplane hard-cut in for the payoff, unrelated to the close-ups | QA #11-12 | assets / staging |
| 9 | Pale and flat: saturation 0.12 vs 0.28, luma 165 vs 108 | QA table | grade |
| 10 | Static: 75.1% of frames nearly still vs 59.6%; roll >0.5° in 1.1% vs 7.8% | QA table | camera |
| 11 | Master at -21.6 LUFS vs -14.3; true peak -7.3 vs -1.6 | QA table | audio |
| 12 | Captions: wide Montserrat, longer cards, weak outline | QA #15 | captions |
| 13 | Self-assessment "quite close" was handed off without paired-frame comparison | T:L1476 vs L1478 | review-design |
| NB | Timing was not the problem: mean word-start drift was 0.23 s | QA; T:L1804 | (measured, ruled out) |

### 2b. 10-s gate: still-review findings (T:L2074-2204), useful as an object-readability checklist

- Reads as "nail through a generic white wall": there was no aircraft context. → staging
- The mallet silhouette broke into "disconnected cylinders or giant fingers" and intersected the nail head. → assets / mechanics
- The "two sheets" were invisible as one continuous slab. → staging
- Context rivets looked like "beads hanging on a black wire": edge-on and floating. → assets
- Nail head about 25-35% too large, so it read as a door fastener. → assets (scale)
- Rib caps looked like "oversized silver coins". The nail was cropped before it cleared the bore. → assets / camera

### 2c. v2 (Blender, primitives), from FA and T:L4899-4981

| # | Failure | Evidence | Class |
|---|---|---|---|
| 1 | The script was treated as "a checklist of nouns" instead of "a continuous sequence of physical revelations" | FA §Verdict; T:L4929 | process (interpretation) |
| 2 | Sheets were cubes, fastener heads stretched spheres, the weld arc a pink sphere, the crack a toggled polyline, airflow static curves. Flush conversion was a visibility/scale swap | FA §Root cause | assets / mechanics |
| 3 | 1,377 lines of `polish_v*` / `judge_fixes_v*` patch scripts sat on top of that foundation | FA; T:L4899 | process |
| 4 | Viewer had to "reinterpret a beige cylinder as a nail, a helix as a screw…". Captions carried the explanation | FA §First-time-viewer | assets / staging |
| 5 | Opens on a generic fixture, not aircraft and stakes (hook 4/10) | FA scorecard | staging |
| 6 | Weld beat (the reference's highest-energy beat) became "a pink dot moving along magenta rails" | FA 0:16.5-0:26.3 | assets / mechanics |
| 7 | About 8 s on the same frontal fixture (0:04-0:10) | FA | camera |
| 8 | Payoff was an editorial cut through a white bridge to a generic plane in a separate lighting world | FA 0:55.8; T:L3160 | staging |
| 9 | Saturation 42% lower, 19% softer, 20% brighter; reference has about 5x more roll energy | FA metrics | grade / camera |
| 10 | Mean motion looked "high" only because of abrupt resets (0.975% vs 0.143%) | FA | camera (and a metric trap) |
| 11 | 23 silence gaps totalling 8.97 s vs zero in the reference; mono; LRA 2.1 vs 3.9 | FA audio | audio |
| 12 | One whole-script ElevenLabs take gave a uniform contour, with no sentence-level direction on "slide right out", "marshmallow", "airplane rivet" | FA audio | audio |
| 13 | Auto 3-word caption grouping made "A MARSHMALLOW FATTER", "ALUMINUM IN AN", "HEAD PINCHING" | FA captions | captions |
| 14 | **Judges passed it at 4/5.** They "graded whether elements existed, not whether a viewer believed them". Sparse still boards hid dead holds, teleports and fake deformation | FA §Why the loop failed; T:L4979 | review-design |
| 15 | Judges graded against our own rubric and checklist instead of the reference; a 1-5 scale with a ≥4 floor was too coarse | T:L4469; Gate | review-design |
| 16 | Camera-binding bug: payoff camera active before its marker, so earlier shots rendered through the wrong camera | T:L2813 | tooling |
| 17 | Nut mesh origin off-axis, so "rotation" made it orbit out of the scene | T:L4128 | mechanics / tooling |
| 18 | Chained ffmpeg white fades turned the whole pre-transition segment white | T:L3715 | tooling |
| 19 | Camera transitions passed through solid structure; licensed A320 texture too soft for macro | T:L2846 | camera / assets |

### 2d. v3 (asset-first Blender, teal voids), from V3A and T:L5146-7748

| # | Failure | Evidence | Class |
|---|---|---|---|
| 1 | **No airplane for about 70% of the video.** Fasteners float in a flat teal void, "so every fastener reads as a hardware-store demo" | V3A §1 | staging |
| 2 | World, colour and scale change every beat, so there is no spatial memory | V3A §2 | staging |
| 3 | Toy tools: a rubber mallet on a dowel, a "glossy teal toy" rivet gun, a weld that is a "blurry glow blob", a nut metres from its screw | V3A §3 | assets |
| 4 | Subjects small in dead space. Reference keeps the fastener at 25-40% of frame width, camera inches from the skin | V3A §4 | camera |
| 5 | No flat beige cross-section for the rivet squash (reference uses one; instantly readable) | V3A §5 | staging |
| 6 | Flat teal ambient light with no sun direction | V3A §6 | grade |
| 7 | Payoff cuts to a separate plane on teal | V3A §7 | staging |
| 8 | Captions: 3-4 words, small, too high, break mid-phrase ("THE SKIN OF AN") | V3A §8 | captions |
| 9 | Our handoff called the void "art-direction polish" when it was the #1 failure | T:L7748 vs V3A §1 | review-design |
| 10 | Handmade props "still read as approximate symbols" (hammer as an oversized ball, spring screw, generic green slab rib, skin implausibly thick) | T:L5397, L5434, L5793 | assets |
| 11 | Mallet child meshes leaked into later shots; nut again orbiting instead of rotating on its threads | T:L5946 | tooling / mechanics |
| 12 | Rivet gate failed 3/10 on "mechanical shape language": mushroom head, cone/pancake tail, tool crop made the gun and bar "anonymous press blocks" | T:L6181 | assets / camera |
| 13 | Payoff rivet rows read "like giant dark windows", then "decorative dots"; they were only fixed by modelling them as a panel-joint system | T:L7035, L7269 | assets |
| 14 | v3 audio: "flat, synthetic sine/noise SFX" | `agents/audio.md` | audio |

### 2e. v4 (the one the user loved). Residual defects from the r1 judges

| # | Failure | Evidence | Class |
|---|---|---|---|
| 1 | The nail has ring/thread grooves, so it reads as a screw. That undermines the script's nails-vs-screws contrast. It happened in v4 S1-3 (a "ring-shank nail" was modelled on purpose) and before that in the S5 gate | J-vis #2; S1-3 STATUS; S4 03:3x "our nail has threads and reads as a screw" | assets (semantic) |
| 2 | Claw hammer instead of the reference's club hammer; hex bolt instead of a slotted screw; blue chrome tint | J-vis #1, #3, #16 | assets |
| 3 | "Two sheets" read as one thick plate | J-vis #4 | staging |
| 4 | **The crack, the beat's consequence, is on screen about 0.2 s.** The camera whips away on "cracks"; reference holds about 1.5-2.5 s. Then the seam disappears in the next view | J-mot #1; J-vis #10, #14 | camera / timing |
| 5 | Three whips/discontinuities (scene score 0.74 at 25.57 s; 16.97-17.37; 55.27-55.63) vs a reference max of 0.085, which is one continuous take. These are artifacts of splitting into beat agents joined by "whip pans" | J-mot key findings; UPDATE_1 §3 | process / camera |
| 6 | DOF far too shallow at 41-50 s: domed heads and wind streaks are a blur on "round heads stick out into the wind". The flush-rivet beat at 54.5 s is a white-grey smear | J-vis #12-13; J-mot #4-5 | camera (focus target) |
| 7 | Rivet hangs mid-air for 1.5 s; "no point" is never acted out | J-mot #6 | mechanics / timing |
| 8 | Near-static holds total 15.2 s vs 9.2 s in the reference | J-mot | camera |
| 9 | Hammer yanked out of frame in about 3 frames; interior push starts about 1 s early | J-mot #7 | timing |
| 10 | Narrator is about 3 semitones higher (F0 143 vs 121 Hz) and brighter | J-aud #1 | audio (voice choice) |
| 11 | Whisper hears "seam" as "scene" (p=0.89) | J-aud #6 | audio (TTS diction) |
| 12 | **Crack SFX fires about 0.6 s before the visual crack**, which itself is silent. Cue placed against pre-lock timing | J-aud #5 | timing |
| 13 | Weld SFX 10-17 dB under the reference with no HF crackle bursts; arc ignition silent; screw insertion silent (20 dB down) | J-aud #3-4 | audio |
| 14 | LRA 2.3 vs 3.9; SFX 2 dB further under the VO than the reference | J-aud #14 | audio (mix) |
| 15 | VO ends 0.2 s before the file end (reference leaves 0.9 s); last card held to the final frame | J-aud #12 | timing |
| 16 | Sky/paint mismatch between beats until a shared `look.py` was forced (UPDATE_2) | CP change log; S1-3 STATUS | process |

---

## 3. What finally worked (v4) and why

1. **A real asset world, not modelled props.**
   - BlenderKit A320-200 (free, anonymous download via our own `tools/bk.py`; there is no official BlenderKit MCP), plus a Claw Hammer, Nut, Dirty Bolt, Cast Iron and Black Anodized materials, and HDRIs (CP; S4 01:34).
   - Only trivially simple machined parts were modelled, to real proportions (BB §Assets).
   - Why it worked: the user's two strongest complaints ("poor representation", "use real assets") both target object recognition. Real assets fixed recognition before any animation existed.
2. **One continuous set.**
   - The fuselage is cut open just ahead of the starboard wing, and every mechanism happens at that cut edge with the frame, skin edge, wing, engine and sky in frame (CP §Ground rules).
   - This copies the reference's staging. V3A §1-2 found the *absence* of that world was the #1 failure across v1-v3.
3. **Reference measured before building.**
   - The shot-spec agent found "no hard cuts", exact event frames (hammer contacts f7/39/63/89, nut fall f468, arc on f521 / off f629, crack f748-766) and sampled RGB for skin, frame and sky (SH; UPDATE_1).
   - The measurement also exposed a world-geometry error: at the original cut (y=-7.2) the engine sat about 75° off-axis. The base was rebuilt at y=-11.0 so the engine sits 20-35° off-axis, 4-9 m back (SH §2; CP change log).
4. **Captions copied by measurement, not taste.**
   - Every reference frame was scanned and 84 cards found.
   - Style: DIN Condensed Bold with GPOS kerning, cap height 93 px (4.84% of H), centred at 76.8% of H, 6 px black outline plus soft shadow, hard cuts, no keyword colour, 1-3 words, never crossing a sentence (RC).
   - Proof board: our overlay composited on reference frames matched within 1-2 px on 71/84 cards. The audio judge scored typography 9 and sync 9 (J-aud).
5. **Audio copied by measurement.**
   - Analysis method: demucs split; no music; a continuous wide LF drone at about 48.5 Hz at -36 dBFS; SFX as loud, short punctuation; zero gaps >150 ms; -14.3 LUFS (RA).
   - The v4 master landed at -14.0 LUFS, 0 gaps, L/R correlation 0.977 vs 0.974.
   - Rivet-strike thunks landed within 0.07 s of the reference on all 11 hits (J-aud #8).
6. **Per-beat gates with paired frames.**
   - Each builder produced a `gate/pairs.jpg` (≥10 matched timestamps, reference left) and a low-res preview before any final render (BB §Deliverables).
   - The main agent rejected and sent back concrete fixes, e.g. S5-8's unthreaded soft nail, larger section rivet, and hold on the countersunk section (CP 19:41).
7. **Checkpointed multi-agent execution.**
   - `CHECKPOINT.md`, every agent prompt saved verbatim in `agents/`, and a `STATUS.md` per agent.
   - The internet outage that killed the S5-8 agent at its final gate cost minutes, not the beat (CP 19:41).
8. **Judges independent of the build.** "You have NOT seen how this video was made" (`agents/judge.md`). Scored 1-10 against the reference, with a cause class per defect, plus 10-fps action strips, scene scores and STT.
9. **Review cut plus side-by-side video handed over immediately.** The user explicitly preferred seeing the cut while judges ran, and loved the ref-vs-ours side-by-side (S4 05:09, 06:20).

Calibration note: the user "really really loved" v4 while all three judges said REWORK (visual 4-7, motion 5-7). So a threshold of 8/10 against a pro reference is a *stretch target*, not the user's acceptance bar. The step change the user perceived came from world, asset truth and reference-matched captions and sound, not from closing the last points of the judge scores. Treat judge scores as a priority list. Remember that v2's 4/5 "pass" was the worst-received version: a lenient scale lets bad work through, and a strict, reference-anchored scale is the one to trust.

---

## 4. Distilled rules (imperative, testable, tied to evidence)

### Pipeline and assets
- **R1. Pick the pipeline by fidelity target, before building.**
  - Read the skill or engine's own description. If it says "procedural cartoon props", don't use it for realistic mechanical recreation.
  - Test: name the reference's production method (Zack D. Films = Blender artists) and show that ours can reach it.
  - Evidence: v1 (QA §Root cause; T:L1620).
- **R2. Assets first.**
  - Search BlenderKit (`rivet-v4/tools/bk.py`) or another licensed library for every named object, the environment and the HDRI before modelling anything.
  - Model only trivially simple machined parts, and only to real dimensions.
  - Evidence: v2/v3 primitives (FA; V3A §3); the user's BlenderKit request; v4 success.
- **R3. Preview every downloaded asset in a still render and LOOK before using it.**
  - Evidence: the BlenderKit "weld cutter" was an anvil (S4 01:08); BlenderKit spark assets rendered as round blobs and needed baking (S4 STATUS).
- **R4. Still-frame recognition gate.**
  - Every key object must be named correctly by a viewer from one still with the sound off, before it is animated.
  - Test: a judge lists the objects in a muted still board, with no narration.
  - Evidence: T:L5434, L5724; memory `video-review-loop-feedback.md`.
- **R5. The prop must carry the script's contrast.**
  - If the narration contrasts A with B (nail = friction vs screw = threads), A must not show any feature of B. Use a smooth-shank nail, not ring-shank.
  - Use the object the narration names: "screws" means a slotted or Phillips screw, not a hex bolt.
  - Evidence: J-vis #2-3; the threaded nail recurred in v3 and v4.
- **R6. Fastener and tool scale.**
  - Keep the hero subject at 25-40% of frame width, camera inches from the surface.
  - Hero-scale cheats of about 2-3x real are fine (BB), but never as large as "a door fastener".
  - Evidence: V3A §4; gate #7 (T:L2088).

### Staging and world
- **R7. Build ONE continuous world (a shared base `.blend`) where every beat happens.**
  - Never stage in voids or disconnected mini-stages.
  - Test: every frame contains world context (here: skin edge, frame, wing, engine or sky).
  - Evidence: V3A §1-2; QA #9; FA timeline.
- **R8. Frame 0 shows the world and the stakes.** It must be recognisable as the topic (an airplane), not a fixture.
  - Evidence: FA hook 4/10; T:L4565 ("strongest image on frame 0, motion within five frames").
- **R9. Show every mechanism physically.**
  - Show real holes and bores, two visibly separate sheets, threads that turn the nut on its own axis, deformation that conserves volume, a real countersink, and fracture as geometry separation.
  - Never use visibility or scale swaps for a physical change.
  - Evidence: QA #2-7; FA root cause; v3 rivet rebuild (T:L6439).
- **R10. Use the reference's explanatory device when it has one.** Here: a flat beige cross-section for the rivet squash.
  - Evidence: V3A §5; J-vis praised the v4 squash progression.
- **R11. Make the payoff a spatially earned reveal.**
  - Pull back continuously from the macro detail to the whole object in the same world.
  - No white bridge, no editorial cut to a separate scene.
  - Rivet rows must read as a panel-joint system, not decorative dots.
  - Evidence: QA #12; FA 0:55.8; T:L7269.

### Camera
- **R12. Measure the reference's cut structure first.**
  - Use ffmpeg scene scores and numpy frame-diff. If the max score is below 0.1, the reference is one continuous take: build ONE continuous camera path with no whips the reference doesn't have.
  - Parallel beat splits must hand off on a shared pose, not with an invented whip.
  - Evidence: SH §0; J-mot (0.74 at 25.57 s vs 0.085 max).
- **R13. Hold every consequence in sharp focus for at least 1.5 s before the camera leaves** (crack, nut falling, nail sliding out, flush seat).
  - Evidence: the crack was visible 0.2 s vs about 2 s in the reference (J-mot #1).
- **R14. Focus on the noun being spoken.**
  - Never let DOF blur the subject of the current sentence.
  - Test: a sharpness metric on the subject region during its words is at least the reference's.
  - Evidence: J-vis #12-13 (41-50 s, 54.5 s).
- **R15. Keep total near-static holds at or below the reference's** (here 9.2 s per 62 s; ours were 15.2 s).
  - Never "fix" stillness with resets: mean motion inflated by jumps is fake energy.
  - Evidence: J-mot; FA metrics; QA (75% still vs 60%).
- **R16. Match the reference's rotational energy** (frames with roll >0.5°: reference 7.8%, ours 1.1-1.5%).
  - Evidence: QA; FA.

### Timing
- **R17. Land actions on their stressed word, with impacts on the word.**
  - Use the exact event frames from the reference spec.
  - Evidence: BB §Timeline; v4 hammer and rivet strikes within 0.07 s matched (J-mot; J-aud #8).
- **R18. Re-sync every SFX cue to the rendered event frame after picture lock.**
  - Test: |SFX onset − visual event| ≤ 2 frames for every listed event.
  - Evidence: crack SFX 0.6 s early (J-aud #5); RA "Re-sync once picture is final" list.
- **R19. End the VO at least 0.7 s before the end of the file, and clear the last caption about 0.5 s before the end** (reference: VO ends about 61.0 s of 61.9 s; card clears at 61.33 s).
  - Evidence: J-aud #12; RC.

### Audio
- **R20. Master to the reference.**
  - About -14 LUFS, true peak ≤ -1 dBTP, LRA about 3.5-4 LU (don't over-compress), stereo.
  - Zero gaps >150 ms below -35/-40 dB: keep a continuous bed (reference: wide LF drone at about 48.5 Hz, -36 dBFS).
  - Evidence: QA (-21.6 LUFS); FA (23 gaps, mono, LRA 2.1); RA.
- **R21. SFX are loud, short punctuation**, reaching close to narration level (reference 10 ms peaks of -7 to -10 dBFS; non-vocal stem -17.6 LUFS).
  - Every visible physical event gets a cue, including quiet ones (screw insertion, arc ignition).
  - Use real recorded or ElevenLabs SFX, not synthetic sine/noise.
  - Evidence: J-aud #2-4, #11; v3 "flat, synthetic sine/noise".
- **R22. Match the narrator to the reference voice** (F0 median about 121 Hz). Generate or direct per sentence, not one whole-script take.
  - STT-check the key nouns: Whisper must hear "seam", not "scene".
  - Evidence: J-aud #1, #6; FA (single George take).

### Captions
- **R23. Measure and copy the reference caption system.**
  - Scan every frame; record card groupings and timings, font (DIN Condensed Bold), cap height (4.84% H), centre (76.8% H), outline and shadow, and animation (none).
  - Use 1-3 words, never crossing a sentence end, and never automatic N-word grouping.
  - Verify with a proof board compositing our overlay on reference frames.
  - Evidence: FA ("A MARSHMALLOW FATTER"); V3A §8; RC; J-aud caption 9/9.

### Grade
- **R24. Match the measured grade.** Use reference-sampled RGB for materials and sky, and match median saturation and luma to the reference.
  - Remove reflections that recolour metals (blue chrome tint; skin metallic flake mirrored the sky).
  - Evidence: QA (sat 0.12 vs 0.28); FA (-42% saturation); J-vis #16; S5-8 STATUS.

### Review design
- **R25. Judges grade against the reference and a first-time viewer, never against our own checklist.**
  - Judges must not have seen the build.
  - Scale 1-10 against the reference. Every defect gets a timestamp, why it matters to a viewer, and a root-cause class.
  - Evidence: v2 1-5 scale "passed" (T:L4446 vs L4463); FA §Why the loop failed; `agents/judge.md`.
- **R26. Judge motion with motion evidence, not sparse still boards.**
  - Use 10-fps strips around every action, every frame at transitions, scene scores, hold detection, and a 1x watch with audio, then muted, then audio-only.
  - Evidence: FA §Replacement loop #4; J-mot method.
- **R27. Send failures back to storyboard, assets or mechanics. Never stack patch scripts.**
  - Test: no file named `polish_v*` or `judge_fixes_v*`; each fix changes the asset, staging or rig that owns the defect.
  - Evidence: FA (1,377 patch lines); T:L4704.
- **R28. Before reacting to judge lists, ask the viewer question for every beat:** "what am I looking at, what force acts, what changed, why keep watching?" Fix the top root cause, not the longest list.
  - Evidence: user T:L4696; FA §First-time-viewer.
- **R29. Never self-describe a gap as "polish" without a paired-frame check.**
  - Evidence: v1 "quite close" (T:L1476); v3 "teal … art-direction polish" vs V3A §1.
- **R30. Gate a fully finished representative segment before the full render.**
  - Include model, material, light, camera, sound and captions, at about 10 s.
  - Evidence: Gate rule; T:L1856; the v3 weld gate passed first (T:L5323).
- **R31. Hand the user the assembled review cut as soon as it exists**, clearly labelled, while judges run. Include a side-by-side ref-vs-ours video.
  - Evidence: user requests T:L3789, T:L4350, S4 05:09; side-by-side praised S4 06:20.

### Process
- **R32. Checkpoint everything for cancellation.**
  - `CHECKPOINT.md` with a step table; every agent prompt saved verbatim in `agents/`; per-agent `STATUS.md`; resumable renders.
  - Evidence: user request S4 01:1x; the internet drop at 19:41 was recovered (CP).
- **R33. Parallelise independent work across agents.** Examples: captions, audio, shot spec, beats.
  - Give all beats one shared base, one shared geometry API (`world.py`, read-only), one shared look module (`look.py`) and global frame numbering.
  - Evidence: CP; UPDATE_1/2 (look mismatch fixed only after S1-3 diverged).
- **R34. Measure, don't assume.**
  - Every claim about the reference (cuts, WPM, colours, loudness, caption metrics, event frames) must come from ffmpeg/numpy/STT measurements saved to disk.
  - Evidence: user "please, please, please measure"; v1 timing drift measured 0.23 s, which ruled timing out (QA); the shot spec found the engine-angle error.

---

## 5. Process and tooling gotchas

### Blender headless
- **Always headless.**
  - Run `/Applications/Blender.app/Contents/MacOS/Blender --background [--factory-startup] --python …` for every build and render.
  - Never touch the user's GUI Blender. It had been open for 4 days; the user said "idk if you opened a blender or not, but it is now open" (T:L2840; S4 04:30).
- **Camera markers.** Bind each camera to a timeline marker, with an explicit marker at the first frame of the range. Without the frame-1 marker the payoff camera was active too early, so the earlier shots rendered through the wrong camera (T:L2813). v4 beats bind `Cam_S13` to marker "S1-3" at f1.
- **Mesh origins.** Set the pivot on the real rotation axis before animating rotation. An off-axis origin made the nut orbit out of frame in both v2 and v3 (T:L4128, L5946).
- **Parent visibility.** Key visibility on the parent and its children. Mallet child meshes leaked into later shots (T:L5946).
- **Booleans.**
  - About 255 sequential EXACT booleans for lightening holes stalled the world build. Merge all cutters into one object and apply one boolean per target (S4 01:22; `world.boolean_cut`).
  - Apply booleans *before* the weighted-normal modifier (S5-8 build comment).
  - A countersink cutter once broke the skin mesh: check the gate after every cutter change (S5-8 STATUS g3).
- **Particles must render standalone.** Use deterministic, analytic Geometry Nodes sparks (no sim, no bake) so any frame can render on its own, which partitioned and resumed renders require. BlenderKit spark assets needed baking (S4 STATUS).
- **Lighting vs background.** Separate the lighting HDRI from the camera-visible sky: camera-ray-only navy sky, lighting still from the HDRI. Remove metallic flake from paint, since it mirrored the sky (S5-8 STATUS; UPDATE_2).
- **Clip start.** Use `clip_start = 0.005` for macro cameras inches from the skin (BB).
- **Deprecation.** `World.use_nodes` is deprecated in 5.1 (warning only) (T gate builds).

### EEVEE render timings (M2-class, 10-core GPU, 16 GB)
- **Settings.** Final: 1080x1920, 32 TAA samples, raytracing, motion blur 0.5, AgX Medium High Contrast. `build/bench.py` measured about 4.4 s/frame.
- **Measured averages.** S1-3 about 5.6 s/frame and S9 about 4.4 s/frame.
- **Heavy frames.** S5-8 went from 2.5 s to 6.3 s to about 19 s/frame on its heaviest frames: the countersink close-up with glassy airflow streaks and dozens of ray-traced rivet heads (S4 04:3x-05:4x).
- **Contention.** Gate stills ran 20-80 s/frame at quarter-to-half resolution while other agents shared the GPU. Frames spiked to about 2 min when builder agents test-rendered during a final render. Don't overlap final renders with agent test renders.
- **Parallelism.** Two Blender processes on one M2 GPU don't speed things up; they share it. Queue renders sequentially (`build/render_queue.sh`).
- **PNG save cost.** About 0.5 s/frame is PNG compression (uncompressed is about 5-8% faster).
- **Faster options.** 24 samples gives about a 1.3x speed-up and is usually indistinguishable; A/B test first. 720p plus upscale is 2x faster but visibly softer, and was part of why v3 looked soft.
- **Cloud GPU.** About 5-10x faster, but 20-30 min of setup.
- **Budget.** A 1,857-frame final costs about 2.3 h of GPU time; plan selective re-renders by frame range.

### Resumable rendering
- Use `render.use_placeholder=True` with no overwrite, so re-runs skip existing frames. Number frames globally (`frame_%04d.png` = global frame).
- Build assembly by hard-linking (`ln -f`) beat frames into `final/frames`, which avoids duplicating GBs. Enforce an exact frame-count check (1857) before encoding.
- Track progress by counting finished frames on disk, not by process status (T:L3547).

### pgrep self-match
- `pgrep -f 'MacOS/Blender'` matched the user's GUI Blender, so the S5-8 render waited on it, sat stuck for minutes, and the task ended with exit 144 (S4 04:30).
- A bare pattern also matches the waiting shell's own command line.
- Fix: `pgrep -f 'MacOS/Blender --backgroun[d]'`. The bracket stops self-match and only counts headless jobs (`build/render_queue.sh`, `beats/S5-8/render_resumable.sh`).

### GPU sharing with other sessions
- Another Claude session (budapest-01, portfolio) paused its GPU jobs at the owner's request. It must be messaged when renders finish and before any re-render, with up to about 12 min for it to pause (CP 20:11-22:16).
- Record this in CHECKPOINT so it survives context loss.

### Internet drops and credit limits
- ENOTFOUND killed the S5-8 agent at its final gate (CP 19:41). Recovery: the saved prompt in `agents/` plus `STATUS.md`.
- The user also warned agents can be cancelled by the credit limit. Every agent must write STATUS as it goes.

### Mac sleep
- `caffeinate -dimsu` does NOT prevent lid-close sleep (T:L4289).
- `sudo pmset -a disablesleep 1` does (undo with `0`; check `pmset -g | grep SleepDisabled`). Use a hard surface for heat.
- iPhone hotspots drop idle links and Low Power Mode kills them; keep the phone plugged in (S4 03:0x).
- `replayd` activity is macOS screen capture, which is harmless.

### ffmpeg
- The local build has **no `drawtext` filter** ("Filter not found", T:L1501). Render labels and captions with Pillow and overlay them (qtrle/argb `.mov`, or PNG sequence).
- Chained `fade` to white over a whole stream whitewashed everything before the transition. Trim the segments and fade each separately (T:L3715).
- Detect cuts with `select='gt(scene,0.20)'` / scene scores; measure audio with `ebur128` and `silencedetect`; split stems with demucs (`/tmp/demucs-venv`).

### Environment
- `rg` is not installed (T: "command not found: rg"); use grep.
- System Python 3.9 on Apple Silicon has no `onnxruntime` wheel (Kokoro TTS install failed). Use Homebrew `python@3.12` venvs (T:L251).
- `python3` with Pillow and numpy is available for boards and metrics.

### ElevenLabs
- The key is in `pretoria/.env`; never print it.
- George voice in one whole-script take was too uniform and about 3 semitones above the reference.
- Fitting to the reference length with `atempo=1.05331` worked for duration but is still one take.
- The SFX API (`/v1/sound-generation`) was capped at 25 generations; 20 were used. Prompts are logged in `audio/sfx/generations.json`.

### BlenderKit
- There is no official MCP (only an unofficial community server, and a new MCP wouldn't load until a new session).
- `rivet-v4/tools/bk.py` calls the API directly; free assets download anonymously; most airliners are paid.
- Keep the `.json` licence metadata next to each asset. Free A320-200 plus HDRIs were enough (CP §Locked inputs).

### Multi-agent seams
- Separate beat agents produced visible seams. Mitigations: a shared look module, a shared `world.py` (read-only), global frame numbering, and fixed beat ranges aligned to the reference's camera events.
- Whip joins between agents created the discontinuities the motion judge ranked #1-#3.
- Better next time: one continuous camera path authored first in the base, with beat agents animating content only (J-mot; UPDATE_1 §3).
