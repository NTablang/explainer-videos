# Explainer Shorts Playbook — READ THIS BEFORE MAKING ANY VIDEO

Who this is for: every human or AI agent that scripts, builds, renders, reviews or ships a video in this repo.
What it is: (A) the measured DNA of the genre's 30 most-viewed Shorts, (B) how our engineering niche differs,
(C) everything we learned the hard way making "How a Nail Becomes an Airplane Rivet" (5 versions, 4 rejections, 1 "I really
really love it"), and (D) the production process that finally worked.
Evidence lives in `references/` (this skill) (per-video measurements + links: `TOP30.md`; raw lessons with citations: `LESSONS_RAW.md`).
Measurement tools: `templates/tools/measure/` (see §8). Numbers below are MEASURED unless marked *inferred*.

---

## 0. The job to be done (why any of this exists)

We make vertical 3D explainers about surprising realities, from unusual services to engineering. [Absurd Reality](IDENTITY.md) sets the house style. Sections 1 and 2 describe other channels. Their measured craft informs our pacing and clarity.
A viewer scrolling at 1 swipe/second must (1) stop in the first ~0.5 s, (2) never find a moment where swiping is
tempting, and (3) feel the payoff was worth it — so they rewatch/loop and the algorithm keeps serving it.
Every choice (topic, frame 0, sentence, camera move, sound, caption) either serves those three or it is noise.

The genre leader is not subtle about this: **the #1 Short (255M views, "How Stitches Work") is one continuous camera move,
77 words, no captions, no "But", no music, no numbers.** A strong visual transformation that literally shows the answer can
carry everything. Rhetoric and decoration are secondary to *showing the mechanism*.

---

### Performance and staging

Use the new production defaults in SKILL §3 unless the brief says otherwise. Check these in the composite.

- **Show the cause.** Put the actor, contact and result in one readable composition where possible. Keep related props together so the camera can follow a gesture. Preserve label context in close-ups. Show dated evidence when a surprising claim needs grounding. Separate illustrative arithmetic from documented outcomes.
- **Fit the wardrobe.** For a changed silhouette, fit the sleeves, seams and fasteners independently. Check at both ends of the gesture. Test captions on the first and last frames of each card and whenever a face, hand, price or source crosses the text band.
- **Color by material.** Plan a focal color, a separating hue and a restrained accent with the approved look sheet. Check readability, neutral skin and texture in deep shadows before increasing saturation. Compare similar shots at matching scale with captions excluded. A global saturation average can conceal dull character shots.
- **Time reactions to acting.** In playful scenes with adult characters, try a distinct, sultry voiced breath or moan on a committed turn, glance or effort. Start with one in the opening eight seconds and roughly three in a 30-second comedy. These are starting points, never quotas. Keep routine motion physical. Use ordinary reactions for children, serious or distressing scenes.
- **Listen locally.** Keep reactions separate from object effects and the quiet visual glitch. Check against neighboring words in mono and stereo. Match the level of each remaining cue after cuts, since normalizing the entire shortened track can boost every survivor. A transcript cannot establish tone.

## 0b. House style: ONE quiet "Blender-short" glitch, never a gag reel (user direction 2026-12-13, revised the same night)
An optional wink works only when it feels incidental. The visual identity must stand on its own without a gag. On odd-business, v2 had one accidental glitch: a floating forearm swinging the shoe while grandma's real arm rested on
her knee. The user loved it ("it wasn't trying too much"). v3 then planted 3 loud gags (that arm sharpened, plus a fan prop, a
T-posing client and a whole queue staring at the lens), and the user called it **tacky**. The lesson: the charm is that it looks
almost accidental.
- **At most ONE glitch per video, usually in the hook.** It is played completely straight: no sting, no fan or prop that points
  at it, no camera push onto it, no caption about it, never framed as the subject. It just happens, and the story carries on.
- **It should read as "wait... did I just see that?"** on a second look, not "look at this joke". Rig and anatomy slips are best
  (a detached limb doing the work, a hand clipping a prop); never T-poses, synchronized stares or copy-paste crowds as jokes.
- Everything else stays clean and serious: grade, real assets, sync, a clear mechanism. The deadpan quality is what makes it funny.
- It never hides the fact, and it is never gross or mean.
- List it in script/GAGS.md (one row). Any glitch that is NOT listed is a defect. Judges grade the listed one only on whether it
  feels unforced and doesn't distract from the line; a loud, staged or repeated gag scores low.

---

## 1. The genre DNA — top 30 by views (all Zack D. Films, 97–255M views)

Median [interquartile range] across 30 videos; full table with links in `references/TOP30.md`.

| dimension | measured target | notes |
|---|---|---|
| Length | **30 s** [26.8–32.5], max 45.5 | 25/30 are under 33 s |
| Words | **80** [72–89] | |
| Pace | **166 wpm** [155–174] | brisk, never rushed; range 144–211 |
| Sentence length | **16 words** [14–18] | flowing sentences, not fragments |
| Reading level | **FK grade 7.2** [6.2–8.4] | plain words, one technical term max |
| Voice starts | **0.08 s** median (max 0.22 s, from vocal stem) | no intro, title card, logo or silent open — ever |
| Tail after last word | **0.33 s** [0.18–0.41], max 0.72 | tight ending; NOT zero (STT end-times are misleading) |
| Opening words | "If you…" 12/30, "When…" 6/30, "Have you…" 4/30 | 24/30 address the viewer as "you" |
| Turn words | **19/30** use "but" (1.1 per 100 words); "so" 0.4/100 w | "but" flips a stated belief at **5–9 s** (group A) |
| CTA | **1/30** ("Watch it again") | the answer *is* the ending; no recap, no "follow for more" |
| Hard cuts (scene>0.3) | **0** median; 19/30 have zero | edits hide inside whip-blurs, page-flips, dives, morphs |
| First visual change | **0.1 s** median | frame 0 is already moving |
| Camera still | **30%** of frames [10–41] | the camera is almost always travelling |
| Captions | **29/30** have burned-in captions | the exception is #1 |
| Caption grouping | **2.3 words/card** [2.1–2.6], max ~3–4 | centred at **78% of frame height**, text height ≈4% of H |
| Caption style | white bold condensed sans, dark outline/shadow, no box, **no keyword colour** | emphasis is done on the OBJECT (glows, highlights), not in text |
| Music | **0/30 have a music bed by our rule** (1/30 borderline, live footage) | a continuous ambience/drone bed (active ~95% of the time) + SFX |
| SFX density | **7.4 onsets / 10 s** [5.3–10.8]; gross-out body topics densest (11–15) | sound punctuates every physical event |
| Voice over bed | **+17 dB** [13–21] | voice is king |
| Narrator | male, F0 median **170 Hz** [162–179] (*inferred*: one house narrator) | calm, curious, slightly amused |
| Loudness | about **−9 to −12 LUFS**, LRA 1.2–2.4 | loud and flat-compressed for phone speakers |
| Colour | saturation **0.45**, luma 0.52, sky-blue studio/sky backdrops in most | bright, clean, photoreal-leaning 3D |

### Topics that win (titles of the top 30, classified by us)
- **Your body / medical procedure** (13/30): stitches, splinters, blood vessels, blown veins, bone graft, bee sting, uvula,
  derma roller, skin tag, cyst, hair strength, cactus spines. Universal, slightly uncomfortable, instantly relatable.
- **Weapons / war / history oddities** (7/30): armor vs bullets, blank round, Tootsie Rolls in war, indestructible sword,
  bells on graves, cartridge traps, Washington's teeth.
- **Everyday object with a hidden reason** (5/30): McFlurry spoon, SawStop, expensive wood, cheating dice, no "E" grade.
- **Danger scenario you could be in** (2/30): stuck in a water slide, escaping a car trunk. Plus nature/story (2) and a magic trick (1).
The common thread: **an everyday thing the viewer already has a mental picture of, plus a hidden mechanism or a surprising
consequence they never saw.** Titles are plain questions or "How X Works" + one emoji.

### The script engine (how they hook and hold)
1. **Hook = put the viewer inside a situation in the first sentence** ("If you get a splinter…", "When you get stitches…").
   Frame 0 already shows that situation *in progress* (needle in a wound, hand grabbing a cactus, bullet under a boot).
   In 5/6 of the bottom group frame 0 shows a threat to a body.
2. **State the common belief / default, then flip it with "But"** around 5–9 s (5/6 of the top group). Often the wrong
   belief is *shown as true on screen* first, so the flip is felt, not just heard.
3. **Mechanism chain, each sentence one literal picture**: problem → attempted fix → why it fails → real mechanism.
   Turn words: But (reversal), So (consequence), Then/And (progression).
4. **Escalate** — a ladder of bigger comparisons (pennies → SUV → whale; field → New York → around the world) or stacked
   "But what if…" rule changes. Something new must arrive every few seconds.
5. **Pay off late and end on the payoff.** No recap, no CTA. The last line *is* the answer or the biggest number.
6. **Close the loop**: **19/30** end on a shot that echoes frame 0 (same object/framing), several exactly (bees, magic trick,
   blown veins), so the replay feels seamless.

### Visual and camera grammar
- **One continuous camera.** Push-in to macro → cutaway/x-ray/cross-section of the hidden mechanism → pull back out to the
  same world. Transitions are whip-blurs, 3D page-flips (landing on the turn word), dives into the body, zoom morphs.
- **Show the invisible**: cross-sections, x-ray layers, glowing signals, colour-coded process stages, arrows for force.
- **Hero subject large and clear**, in a bright clean world; heavy DOF only on background, never on the noun being spoken.
- **Real-world context in every frame** (a leg, a hand, an aircraft), never a void.

---

## 2. Our niche: engineering explainers (OddFrame, Aviontra; incl. our two references)

Measured on 6 top niche Shorts (15–46M views) vs the Zack top 30:

| | niche median | Zack top 30 | implication |
|---|---|---|---|
| Length | **84 s** (56–98) | 30 s | engineering chains need more steps; still keep every second earning its place |
| Pace | **179 wpm** (176–188) | 166 | faster |
| Sentence length | **9 words** | 16 | short punchy sentences, one picture each |
| Reading level | **FK 3.2** | 7.2 | even simpler words for harder topics |
| "So" per 100 words | **1.7** (all 6 use "but", 1.6/100 w) | 0.4 ("but" 1.1/100 w) | problem → "So you…" → "But…" chains |
| Narrator F0 | **131 Hz** | 170 Hz | deeper, documentary male voice |
| Saturation / luma | **0.33 / 0.37** | 0.45 / 0.52 | darker, more realistic, less candy-coloured |
| Caption cards | **~100** (2.4 words/card) | ~35 | denser because longer |
| Music | 2/6 have a music bed | 0/30 | a low drone/music bed is acceptable here |
Still shared: voice from frame 0, no CTA, near-zero hard cuts (5/6; the #1 niche video is the exception with 28), captions at
~77% height, answer built as a chain of failed attempts ("nail → screw → weld → rivet").

Niche-specific engine (group N analysis; source notes not bundled):
- **Length is not punished here**: the niche #1 (46M, "Why Air Force One Never Has to Land") is also the longest (98 s).
- **"But <problem>. So <fix>." cycles drive everything**: 1–6 "but" and 2–6 "so" per video (Zack: 0–2 "but").
  - Aviontra template (3/3): "If you <absurd household thing>… But… So you… This is <real term>." (nail→rivet, fan→jet engine,
    ceiling fan→helicopter).
  - OddFrame template (3/3): stack ever-bigger problems and drop in one real, dated incident (1962, 1991, 2022) as proof.
- **The core answer can come early** (11–61% of runtime) as long as NEW problems keep arriving after it (Zack holds the
  answer to ≥84%).
- **Frame 0 = the machine/object** (5/6), not a human body.
- **Endings**: OddFrame returns to the exact opening frame (3/3, measured near-identical) with a short callback line — once an
  unfinished sentence completed by the opening line, a perfect loop. Aviontra restates the title.
- **Extra on-screen text is allowed**: OddFrame uses big stat cards for numbers; Aviontra labels part names. Zack uses captions only.
- **Transitions**: continuous camera plus 0.4–1.0 s dissolves.

Recipe that won 35M views for the rivet reference: second-person hook ("If you nail two sheets of aluminum together, you have
the skin of an airplane"), then a **failure ladder** (nail slides out → screw nut unwinds → weld cracks → soft nail squashed
= rivet), then a **refinement twist** (round heads cause drag → flush rivets), then a **scale reveal** (thousands in rows →
whole airliner) and a final line that calls back to the first word ("…and your nail is an airplane rivet").

---

## 3. Lessons learned making the rivet video (ranked by cost of ignoring them)

Full evidence for each rule: `references/LESSONS_RAW.md` (R1–R34, ~60 failures with root causes and quotes).

**The four rejections and why**
- v1 (Three.js procedural cartoon kit): "egregious mistakes". Wrong pipeline for the fidelity target.
- v2 (Blender, primitives patched by 1,377 lines of fix scripts; our judges passed it at 4/5): *"the most bad and poorest
  implementation I've ever seen"*. Judges graded our checklist, not the viewer experience.
- v3 (rebuilt mechanics, still primitives in a teal void): *"the items in the visuals are very poor representation of what
  they're supposed to represent."*
- v4 (real BlenderKit A320 as one continuous world, reference-measured captions/sound): *"I really really love it."*

**The rules**
1. **Pick the pipeline by fidelity target before building.** Realistic mechanical topics = Blender + real assets, not a
   procedural cartoon kit. (R1)
2. **Assets first, from real libraries (BlenderKit via `templates/tools/measure/bk.py`).** Keep real dimensions on machined parts. Author the character sculpt, silhouette, hinges and material detail in Blender where the shot requires it. **Preview every asset in a still and LOOK** — a "weld cutter" was an anvil; "sparks" rendered as blobs. (R2–R3)
3. **Still-frame recognition gate:** with sound off, a stranger must name every key object from one still. (R4)
4. **Props must carry the script's contrast**: a nail must not have threads if the line is "nails hold by friction, screws by
   threads"; "screws" means a screw, not a hex bolt. (R5)
5. **One continuous world.** Build ONE shared set where every beat happens (our cut-open airliner: skin edge, frame, wing,
   engine, sky in every frame). Voids and mini-stages killed v1–v3. Frame 0 must already show the world + the stakes. (R7–R8)
6. **Show every mechanism physically**: real holes, two separable sheets, threads that turn the nut on its own axis,
   volume-preserving deformation, fracture as geometry separation. Never fake change with visibility/scale swaps. (R9)
7. **Copy the reference's explanatory device** (e.g. flat beige cross-section for the rivet squash). (R10)
8. **Earn the payoff spatially**: pull back continuously from the macro detail to the whole object in the same world. (R11)
9. **Measure the reference's cut structure first.** If max scene score < 0.1 it is one continuous take: build one camera
   path; parallel beats must hand off on a shared pose — invented whips were our worst motion defects. (R12)
10. **Hold every consequence ≥ 1.5 s in sharp focus** (our crack was on screen 0.2 s vs ~2 s in the reference). (R13)
11. **Focus on the noun being spoken**; DOF must never blur the subject of the current sentence. (R14)
12. **Land every action on its stressed word**; then **re-sync every SFX to the rendered event frame after picture lock**
    (our crack sound was 0.6 s early). (R17–R18)
13. **End the voice ~0.3–0.7 s before the file ends**; clear the last caption shortly before the end. (R19 + measured §1)
14. **Audio**: loud short real SFX on every visible physical event (real recordings: Epidemic Sound via Higgsfield, or ElevenLabs SFX; never synthetic sines), a continuous bed
    (no silent gaps > 150 ms), voice clearly on top, master to the reference's loudness. Match narrator timbre; STT-check key
    nouns ("seam" must not be heard as "scene"). (R20–R22)
15. **Captions**: measure the reference system and adapt the caption band for the action (rivet used DIN Condensed Bold to match its reference; fake Paris matched Tahoma Bold; cap-height ~3-5% H, centre 77% H,
    1–3 words per card, never across a sentence end); verify with a proof board composited on reference frames. (R23)
16. **Grade to measured project art targets**; kill reflections that recolour metals (blue chrome, sky-mirroring paint). (R24)

### 3b. Lessons from the fake Paris video (2026-12-10; night history topic; v1 → v2)

Evidence: `examples/fakeparis/` (V2_PLAN.md and the round-2 judge reports). v1 scored 4 / 4.5 / REWORK. v2 scored 6.5 / 7.0 / REWORK, with sound-effect sync at 6.

**Topic and script**
17. **Run the novelty check before scripting.** We dropped the sprinkler Short, fully rendered, because it was too close to a Zack D. Films video.
18. **Fix the length at the script stage.** Word budget = speech seconds × spoken wpm ÷ 60. Our approved script had 110 words, so it ran 38 s against the references' ~31 s. Once the voice is recorded, every downstream timing depends on it and the length can no longer change cheaply.

**Voice (lock it first: it sets every frame range)**
19. **Measure the take before using it:**
    - total pause (references: 0.2–1.0 s; our v1 had 8.4 s)
    - wpm between pauses
    - F0: war and history narrators sit at ~170 Hz; ours were 120–143 Hz

    Never speed up a take full of pauses with `atempo`. Close the gaps on word boundaries instead (`templates/audio/tighten_vo.py`).

**Night scenes**
20. **Use the two-colour night recipe and gate it on stills:**
    - warm practicals (~#f0bf99) against a navy sky
    - per beat, measured: warm ≥ 20%, p95 ≥ 0.6, mean 0.25–0.35
    - the brightest region must be a practical, never the sky

    v1 had 3% warm pixels; v2 had 26% (on target).
21. **"Dark by design" beats still need the lamps to beat the sky.** Show a blackout or dimming by contrast: a few warm survivors against a darker world, not an overall dim grade. In v2 we waived the gate for the decoy act (19–32 s, 1–9% warm, the sky brighter than the lamps). All three judges named it the biggest failure.

**Camera and motion**
22. **Build the camera plan around a hero in every beat** (≥ 25–40% of frame width, above the caption band), never as a tour of the geography. v1 was more than 80% extreme wide shots.
23. **Run automatic camera gates on the animatic.** v2 measured 0 collisions and 1.8% still frames.
    - Ray-cast against the scene BVH, with a minimum clearance of 2 m.
    - Still frames ≤ 5%.
    - First visual change by frame 3.
    - No unintended scene cuts.
24. **Don't lock the camera to a moving subject whose motion is the point.** Our light-train "glided" because the camera followed it. Hold the frame still against the world so the stepping reads.
25. **Treat a time jump ("Seven years later") as a hard cut or a whip of 0.3 s or less**, not a 1 s smeared transit.
26. **Introduce identity beats facing the camera.** "The same man" was only seen from behind, so the payoff didn't land. Hold it ≥ 1.5 s.

**Sound and captions**
27. **R18 broke again**: the switch-on and switch-off sounds landed 0.27–0.33 s early. They were timed to the planned frames, not the rendered ones. Make it a mechanical gate before delivery: detect brightness events in the final mp4 and require every light or impact sound within 2 frames of them.
28. **Night captions need a thicker dark outline.** Never place a caption over the brightest region (the Eiffel bulbs).

**Process (the most expensive lesson)**
29. **The preview judge predicts the final score.** A cloud preview at 720p/low samples (~16 credits) plus one judge scored 6.5 / 7 / 8. The final render (~145 credits) then scored 6.5 / 7.0 / REWORK.
    - **If the preview judge says < 8 on any lens, fix and re-preview. Do not start the final render.**
    - The preview gate itself worked: it turned v1 → v2 into +2.5 points per lens.
30. **Generated period people work.** Higgsfield image → `image_to_3d` with rigging and an animation clip gives a 24-joint rig in minutes. There are no finger bones, so stage hands away from close-ups.

### 3c. Cost rules (user-approved 2026-12-11)
Fake Paris cost **468 credits** (GPU 252, 3D 190, voice 21, images 4.5). The same video under these rules is about **295** (−37%), and a
video that reuses the library is about **180–220**. On the Ultra plan ~2¢/credit; top-up packs ~5.5¢/credit.

31. **Asset ladder: free BlenderKit → our library → generate new.** The library is LIB (`<repo>/assets/library/`, SKILL.md §3b) (GLBs in Git LFS, LIBRARY.md
    manifest, preview stills; `blenderkit/BLENDERKIT.tsv` holds vetted free-asset IDs and a re-download script, not the .blend files).
    Every generated model is added to it right away. Move down a rung only when a still of the rung above looks bad.
32. **One character + variants.** One rigged base per look; crowds come from `LIB/tools/variants.py` (tint, scale,
    clip offset, accessories). All Meshy rigs share one 24-joint skeleton, so clips are interchangeable (verified on 3 rigs).
    **Generate rigged in one job**; the static-then-rigged engineer wasted 38 cr.
33. **Narration.** Use the warm house preset in HIGGSFIELD.md unless directed otherwise. Audition alternatives on one or two short lines only if requested or unavailable. Check the last sentence by itself. A falling phrase can still have a tiny upward flick at the end. The CareerExcuse listener caught it after two clean transcription passes. A separate closing take and room for the final consonant helped. Normalize curly apostrophes before counting contractions. Play each edited sentence with its neighbors. A slower playback rate deepened Dylan’s price line enough that the listener thought the voice had changed. A second read at a closer pitch and separate tempo adjustment brought that line from 136 to 171 Hz against 186 Hz in the previous sentence (median voiced frames above −35 dBFS).
34. **Preview gate before any full render** (rule 29). It costs ~16 cr and saved a ~145 cr render.
35. **Assemble on the last render box** (~5 cr vs ~18 for a separate box).
36. **Partial re-renders via `SKILL/templates/tools/gates/scene_diff.py`.** It runs a per-frame scene-state hash diff (camera, object matrices, visibility,
    deforming geometry, materials, lights, world, plus a global render/colour/compositor hash). PARTIAL ranges (±2-frame margin) or FULL.
    Trade-offs: global changes (grade, lights, camera, materials) correctly come out FULL; render-time settings (render.py) and the Blender
    version must be identical; check the seams. Fake Paris v2's fixes were mostly global, so this would have saved little there.
37. **Buy credits through the plan, not packs**, when the balance runs low (~2¢ vs ~5.5¢).
38. **Who makes new 3D models (tested 2026-12-11):** people = Higgsfield Meshy rigged (an open-source Hunyuan3D-2 engineer had a
    broken face, mitten hands and no rig). Props and far-background figures = Hunyuan3D-2 on a rented L40S, ~2 cr/model warm + ~8 cr
    setup, so batch 4+ per box. Evidence: `.context/fakeparis/assets/oss3d_test/compare.jpg`.

### 3d. Lessons from the gas-station canopy video (2026-12-11/12; engineering topic; v1 → v3, run unattended)

Evidence: `<repo>/.context/gas-station/` (V2_PLAN, V3_PLAN, V4_PLAN, judging/*-preview{1,2,3}.md, CHECKPOINT.md).
Preview means: v1 5.17 → v2 6.1 → v3 6.5 (visual 6, motion 6, audio 7.5). The loop stopped at the plateau rule (+0.4 < 0.5).

39. **Every new transparent material is a render-cost decision.** v3 switched the rain streak/ripple shaders from DITHERED to
    BLENDED to kill a "TV-noise" speckle. Cloud cost went from 10 to **29 s/frame** (a ~535 cr film, over budget). BLENDED is
    per-TAA-sample overdraw, so its cost scales with spp × instance count. Fix: keep DITHERED but give the surface real opacity
    (`Mix(Transparent, Emission, clamp(strength))`, emission `max(strength, 1)`) → **6 s/frame**, same look
    (`.context/gas-station/director/rain_render_fix.py`). An additive "Transparent + Emission" shader is INVISIBLE when dithered (alpha 0).
    **Gate:** count BLENDED materials at build (`surface_render_method`) and benchmark one heavy frame on the cloud after ANY material
    change, before renting the fleet.
40. **The local animatic is a cost canary.** The director logged "4.4 s/frame vs 1.6 s in v2" at 360p. That 2.8x was the
    same blended-rain cost and would have saved a wasted box. Any >1.5x rise in animatic s/frame → find the cause before the final.
41. **The what-if beat is the hardest shot.** Three rounds failed on "a roof section lifts away": the camera flew through the
    ceiling, then a flip, then a top-down "blizzard". Plan it as ONE elevated wide that holds while the part moves. Never fly the camera
    through the part.
42. **Re-key the camera to the measured VO, not to the plan.** After a VO retime, the whole 11.5-14.4 s block ran 0.5-0.9 s late
    (grate on "river", river on "So the roof's"). After any voice change, regenerate the stressed-word frame table and re-key.
43. **Collapses must be filmed from outside, with the structure ≥ 20% of frame width.** A bent column at ~5% width behind a car reads as nothing.
44. **Payoff wide ≥ 1.3-1.5 s, high enough to show the whole idea** (all see-through columns at once). 0.75 s at a low angle didn't land.
45. **Meshy rigs have no finger bones.** For a hand on a nozzle: add 2 finger bones under the hand, split the hand weights by distance,
    give them a constant curl, and solve the hand orientation per frame against grip anchors on the prop. It read as gripping in judging.
46. **Historical plateau practice.** For current work deliver the strongest full-length preview if the final gate remains closed. Budget
    one final (~130-200 cr) from the start, and keep the planned next fixes in V<N+1>_PLAN.md for the user.

---

### 3e. Lessons from the villain-hitting video (2026-12-13; odd-business topic; v1 → v4, AFK after the storyboard)

Evidence: `<repo>/.context/odd-business/` (V2-V4 plans, judging/*-preview{1..4}.md, CHECKPOINT.md).
Preview means: v1 animatic 4.8 → v2 6.3 → v3 ~7.1.

48. **The sound must be synced to the RENDER, not to the scene.**
    - "63/63 PASS" twice meant only that the declared scene frames agreed with themselves, which is circular.
    - On the render the fat squish was +4 f late and halves_into_jaw +9 f.
    - Fix: the director measures events on its own animatic of the final camera. After the preview,
      follow [Foley](../../foley/SKILL.md), rebuild master.wav and remux locally (`ffmpeg -c:v copy`). That costs no box time.
49. **Gain comes from how readable the shot is, not from box-area classes.**
    - Five clear medium-shot strikes were classed WIDE (−16 dB), then ducked 6 dB under the VO, so the payoff build was silent.
    - Accents chosen by stall index landed on a raised arm.
    - The director must publish `visible_px` per event, and sound picks its accents from that.
50. **Gags over-reach fast** (§0b). Three planned gags scored 5-7 with the judges, and the user called them tacky. The accidental v2 version was the one they loved.
    - A judge will happily suggest "add a beat that shows the gap". Reject anything that points at the glitch.
51. **A snap-out pose leaves the IK target behind**, so the arm stretches ~3x and grabs a head.
    - Clamp IK stretch on every rig.
    - Run a bone-length gate (every deform bone ≤ 1.05x rest on every frame).
52. **Frame 0 is the thumbnail.** Motion blur at f0 samples the pre-roll pose jump and leaves a ghost limb.
    - Key every action from f-20.
    - The last frame's camera key = frame 0's for the loop.
53. **A hand-held prop needs a collide check against its target.** The fat strip went through the tiger's head for 3.7 s, and the rub strokes were 3-5% of the frame, too small to see or to measure.
    - Gate: 0 frames of intersection, and each stroke ≥ 10% of the frame width.
54. **Clone crowds expose themselves in wides**: floating umbrellas with no hand, merged bodies, mid-stride walk poses in a queue.
    - Parent the props to hand bones, run a capsule check, and use waiting idles.
    - Keep crowds out of the wide unless they pass a still test.
55. **Measure the jitter, not the config.** "Jitter 12-22 f" in the people config still came out 14-15 f in events.json, because the director's re-keying flattened it.
    - The gate is the measured interval spread (≥ 5 f).
56. **Camera speeds need hard caps in the director gate.**
    - Crane ≤ 20 %/f over 1.2-1.5 s.
    - Yaws ≤ 25 %/f.
    - No 1-frame pops > 25 %/f.
    - No locked stretches > 1 s in the hook.
    - A 44 %/f "crane" read as a smash cut.
57. **The capped camera worked.** With lesson 56's caps, v4 motion measured a median of 1.27 %/f and a p90 of 7.5 %/f; the reference is 1.42 and 7.7. The motion judge scored camera path, energy and loop 8. Keep the caps.
58. **The final render shards well across 4 boxes, one chunk each** (967 f at 1080p/32 spp, 1.5 s/f on an L40S, about 10 min, 47.9 cr).
    - Each box runs `go.sh` = render, then `chunk.sh`.
    - The slowest box runs `fin.sh` in the background from the start (`templates/cloud/fin.sh`).
    - fin.sh waits for its own render, pulls the other chunks from the CDN (retrying until they exist), uses its OWN lossless PNGs for its range, then runs asm.sh. No hand-off polling is needed.
    - Stop each box the moment its chunk.log shows `PUT 200`.
59. **Historical exception for the original villain cut.** The current preview gate takes precedence. A stop rule does not authorize a final render.
    - Any mix-only defects the audio judge finds after that are fixed in a sound polish pass. Remux the result onto the final with `ffmpeg -c:v copy` (0 cr), and keep the cloud-assembled mp4 as the fallback.
60. **A sound "PASS" against the director's frame is not truth on the render.** The banknote landed 6-7 f off, and a coach peak was 19 f off.
    - Eye-check every non-strike cue on the rendered frames.
    - Never set hit loudness by word stress: an unstressed-word rule made the biggest close-up hit 12 dB quiet. Loudness follows on-screen size (visible_px) only.


### 3f. Lessons from the husband-daycare video (2026-12-14; odd-business topic; overnight run, 2 judged rounds)
61. **Probe the stressed frames first on the final render.** Each cloud process renders its stressed-word frames before its range, and
    a probe sheet (hstack jpg) is uploaded. LOOKING at them 10 min in confirmed 13 of 14 words and caught the one failure (HANDS).
62. **Hand-to-hand contact is a mechanism: test it at 270x480 BEFORE the freeze.** The Meshy rigs have no finger bones, so a "clasp"
    reads only if both arms reach ~0.6 m out at ~1.05 m high, seen side-on (camera perpendicular to the men-her line). From behind the
    men, IK'd arms foreshorten into "hanging" arms. A late fix (v2b) failed for exactly this reason. Put contact beats into the storyboard
    as a side-on panel.
63. **Don't start a fix that can't be checked before its deadline.** On a loaded shared Mac (load 200-380) a Blender check still took
    20+ min, and scene_diff ran at ~8 s/frame. Do contact and pose checks on a cloud box (Blender is already in /workspace) or at
    270x480 locally.
64. **The overnight budget ran nearly dry** (39.7 cr left by 6:07a). Check `balance` before each render, and keep enough for one
    PARTIAL re-render (~25 cr).

65. **Uncanny loudness is a TONE problem, not a defect list** (user on v2d: "you're forgetting to think about how subtle the comedic
    gaffes (uncanny valley like things) are"). v2d had ~12 LOUD uncanny moments:
    - an A-pose holding nobody
    - backward-bent and straight IK arms
    - a bald, faceless extra
    - clone reporters in identical poses
    - a frozen crouch
    - a hand hovering on a backside

    Meanwhile the one planned gag couldn't be seen. Judges scored them one by one, and nobody asked "does this read as deadpan
    Blender humour, or as a broken video?"
    - Gate: an uncanny audit on a 2 fps 270x480 sheet before any 1080p spend. 0 loud moments and at most 1 subtle, planned gaffe
      (GAGS.md).
    - Contact beats that can't be proven clean are RE-STAGED so they need no contact.
    - Every visible person idles, and no two extras share a pose.
    - Judges get an "uncanny loudness" row.
    - Reference bar: refs/UNCANNY.md (husband-daycare).

66. **Pipeline review after 5 projects (2026-12-15).** Story, facts and sound are reliable (audio is the only lens that ever
    shipped >= 8). Visual and motion plateau at ~7. Root causes, measured across rivet, fake Paris, villain-hitting and husband-daycare:
    - **Picture defects were found AFTER renders that cost 75-160 cr.** Most were countable from the scene: props at 1-4% of the frame,
      1-2 reporters on "outnumbered", a hand on a hip, a hoodie through a sofa, 2-frame pose pops. -> the LINE-TRUTH gate
      (director.md) runs before any cloud render.
    - **The user's taste reached the judges only after a rejection** (villain v3 "tacky", husband v2d "bad"). -> USER_TASTE.md,
      read first by every judge, with score caps.
    - **Body contact and crowds caused most loud moments** (no finger bones in the rigs). -> scripts never stress contact; use the
      fewest people; plan the shot behind every count claim (PIPELINE Phase 3).
    - **Cloud setup ate hours**: 6 bespoke box scripts on one video, self-matching pgrep, lagging /workspace, a slow uplink, ~144 cr
      lost in one outage. -> templates/cloud/patch/ (one tested kit) + the outage rule in PIPELINE Phase 0.

---

### 3g. Absurd Reality in the Hong Kong remake

Read [the identity guide](IDENTITY.md) and use the [look sheet](../templates/LOOK.md). The [version record](../../../projects/villain-hitting/carved-remake.md) separates the director's choices from measurements and user feedback. Numbers below are findings for this film.

67. **Match structure before color.** In the rejected opening, mean saturation was within 0.026 of target. The client was missing and the shoe was 18% of frame width against 62%. Compare the actual first frame, a two-shot and the hardest contact before spending on the full range.
68. **Carry the same build through the story.** The opening earned 8 while the film earned 6 on visuals. The older middle changed the shoe, set and grip. Check every shared asset and screen edge across handoffs. A clean cut detector missed a storefront vanishing.
69. **Give the second person a decision.** A bill already on the ground obscured who paid. A finger lands at frame 128 and clears by 138. A later release of tension completes the performance. Ask a silent viewer to identify the roles.
70. **Test both sides of contact.** A 31° jaw turn left the strip stationary. Move and deform the recipient, follow its ownership and key its end independently. The withdrawing hand used to hide the strip at 589. Keep a consumed prop in view until its fate reads.
71. **Show time without reversing consequences.** The next customer and a differently marked paper enter during the calendar move. The queue advances. Check identities and prop states on both sides of each occlusion. The replay returns on an action.
72. **Recheck the composite.** Removing three obsolete sound events required five layers. The final seal moved 153 px after a one-frame eye overlap. Test the whole overlay interval, the first and last frame of each retake and all nearby contacts. Retime to visible events and listen again.
73. **Keep the gaps visible.** The two torn pieces were clear for 36 frames at 30 fps, short of 1.5 s. Start the clock when the result is first clear. The viewer's praise for more life does not certify every technical gate.

### Viewer questions

At the script, storyboard and preview stages, record what viewers can infer, what question remains and what changes in the next shot. Compare the first readable frame of each reveal against the spoken word. Look for stray clues in signs and reflections. End on the last new consequence. [Hotel case study](../../../projects/hotel-ostfriesland/production.md)

## 4. Review each delivered cut

- **Judges grade against the reference and a first-time viewer, never against our own checklist.** They must not have seen
  the build; score 1–10 vs reference; every defect gets timestamp + why it matters to a viewer + root-cause class. (R25)
- **Judge motion with motion evidence** (10 fps strips around every action, every frame at transitions, scene scores,
  hold detection, watch with audio / muted / audio-only), not sparse still boards. (R26)
- **Fix root causes, not lists**: before reacting to a judge list, answer for every beat "what am I looking at, what force
  acts, what changed, why keep watching?" Send failures back to assets/staging/mechanics; never stack `fix_v*` scripts. (R27–R28)
- **Never call a gap "polish" without a paired-frame check** (reference | ours at the same story beat). (R29)
- **Gate a fully finished ~10 s segment** (model, material, light, camera, sound, captions) before the full render. (R30)
- **Calibrate the judges**: the user loved v4 while three judges said REWORK at 4–7/10, and hated v2 which our judges passed.
  Use scores as a priority list anchored to the reference; the user's first-viewer reaction is the real bar.
- **Never make the user wait for the judges** (standing user instruction): send the assembled cut + side-by-side the moment
  it exists, then run the judges in parallel; repeat for every re-cut.
- **Ship review artefacts early**: give the user the assembled cut as soon as it exists (while judges run) plus a
  **side-by-side reference|ours video** (`ffmpeg hstack`, labelled) — the user explicitly values both. (R31)

---

## 5. Production process that works

- **Pre-production (measure the reference before building anything):** shot spec with frame-accurate event list and cut
  structure; caption system; audio cue list + loudness; material/sky colours. Use `templates/tools/measure/` and the measure-first rule:
  every claim about a reference must come from saved measurements, never from impressions. (R34)
- **Shared foundations for parallel work:** one base `.blend` world, one read-only geometry API (`world.py`), one shared look
  module (sky + materials), global frame numbering, per-beat builders in parallel. (R33)
- **Checkpoint everything** (user requirement): `CHECKPOINT.md` step table, every agent prompt saved verbatim in `agents/`,
  per-agent `STATUS.md`, resumable renders (skip existing frames). Any cancelled agent must be re-runnable verbatim. (R32)
- **Use multiple agents** for anything parallelisable (captions, audio, shot spec, beats, judges, research groups).
- **Subagents cannot write `.md` report files in this harness** — have them write JSON or return content; the coordinator saves it.

---

## 6. Hard-won tooling gotchas (Mac M2, Blender 5.1)

- Blender headless only (`--background`); never touch the user's open GUI Blender. Wait loops must match
  `MacOS/Blender --backgroun[d]` (a bare `pgrep -f 'Blender --background'` matches the waiting shell itself, and `pgrep -x Blender`
  matches the user's GUI Blender — both deadlocked our render queue).
- EEVEE 1080×1920, 32 spp, raytracing ≈ 2.5–5 s/frame on the M2; heavy glossy/streak shots hit ~20 s/frame. Render natively
  at 1080×1920 (upscaled 540p read as soft). Run final renders one at a time; resumable via `use_overwrite=False`.
- Exact booleans: join all cutters into one object and apply once (hundreds of sequential exact booleans hung for >10 min).
- The machine is shared with other Claude sessions (e.g. a GPU-benchmarking portfolio session): announce heavy GPU/CPU batches,
  serialise with lock dirs, and ping when done.
- **Cloud rendering (Higgsfield GPU, measured 2026-12-09):** L40S (71 credits/GPU-h) renders our EEVEE scenes at **1.32 s/frame
  vs 5.98 s on the M2 (4.5x)**, pixel-identical (SSIM 0.9988, mean diff 0.09/255). First frame pays ~28 s shader compile.
  Avoid H100/H200/B200 for EEVEE (AI GPUs without RT cores). Setup per box: Blender 5.1.1 lives in persistent `/workspace`
  (mirror: mirrors.ocf.berkeley.edu, download.blender.org blocks scripts); each new box must `apt-get install` X11/GL libs
  (libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libegl1 libvulkan1 …, ~60 s, run with nohup). Transfer: pack the .blend
  (`bpy.ops.file.pack_all()`), zip, Higgsfield `media_upload` → curl PUT → `media_confirm`, curl the URL on the box; results
  back the same way (python zipfile — no `zip` binary on the box). `gpu_rental_exec` calls time out at 90 s. Always
  `gpu_rental_stop` when done. ElevenLabs is on the FREE plan: premade voices only, max 2 concurrent requests,
  `speed` voice setting barely changes pace on eleven_v4. Do NOT fix pace with `atempo` either (lesson 19): pick a voice whose natural pace fits, then shorten silences on word gaps (tighten_vo.py).
- **Cloud render lessons from the sprinkler video (2026-12-09, measured):**
  - **Never upload a beat for final render until its agent reports DONE.** Then check the .blend mtime inside the zip
    (`unzip -l`) against the agent's final save. Uploading early drafts of B and C cost a ~950-frame re-render (~95 credits, ~20 min).
    Verify the sha256 on the box after `cat`-ing the parts.
  - **EEVEE world volumes dominate render time.** Tile 1, 256 volume samples and 64 shadow samples ran at 15–20 s/frame on an
    L40S. Tile 2, 128 and 32 ran at 4.8 s/frame, with a mean diff of 0.9/255 and no pixel off by more than 10. Benchmark one heavy
    frame before a full run.
  - **Use parts of 140 MB or less**: a single PUT over ~700 MB returns HTTP 413.
  - **`/workspace` syncs between live boxes with a lag.** A box may not see another box's frames until later, and a frame-skip
    script will re-render or miss them. Give each box disjoint ranges and separate output dirs for re-dos.
  - **Assemble on a box** (`apt-get install ffmpeg`), not locally. 2,066 PNG frames are ~5 GB; the final MP4 is ~50 MB.
  - **Watch out for self-matching kills.** `pkill -f` inside `gpu_rental_exec` kills its own shell if the pattern appears
    literally in the command. Use a bracket pattern (`'blende[r] -b'`).
  - **Boxes stop on their own after `auto_pause_minutes` idle.** Keep them busy or stop them; an idle tower box wasted ~10 min.
- **Cloud lessons from fake Paris (2026-12-10, measured):**
  - **Per-frame cost varies 3× between scenes** (2.7–7.6 s/frame on an L40S). Split box ranges by the measured animatic cost, not
    by equal frame counts.
  - **Hand the slowest box's tail to boxes that finish early.** Render the tail range on them, then stop the slow box once it passes the
    split point. This saved ~5 min. Duplicate frames are harmless: the renders are identical.
  - **Use a new output dir per version** (`/workspace/fp2/out`). render.py skips existing frames, so v2 would silently keep v1 frames.
  - **Assembly that reads 1,139 PNGs straight from `/workspace` took ~14 min** (17.65 credits). Copy the frames to the box's `/tmp` first,
    or encode on the last render box before stopping it.
  - **Ground layers stacked < 0.5 m apart z-fight and flicker** in EEVEE. Space them ≥ 0.55 m apart.
  - **Camera clip_start causes see-through "collisions".** Use explicit focus plus a clamped near plane.
- Laptop lid closed = sleep = everything pauses unless `sudo pmset -a disablesleep 1` (user's call) or clamshell mode.
- Parakeet word end-times stretch the last word to the clip end — measure speech end from the demucs vocal stem instead.
- BlenderKit: free assets download anonymously via the API (`bk.py`); most airliners are paid, but "A320-200" is free.
  There is no official BlenderKit MCP.

---

## 7. Pre-flight checklist (copy into every new video's CHECKPOINT.md)

- [ ] LOOK.md records the true surprise, approved cast, body and prop geometry, material roles, camera and display settings.
- [ ] Decoded opener, contact, aftermath, widest reveal and replay compared on mute. Separate the opening verdict from the full cut.
- [ ] LAYOUT.md tracks every important transfer, reaction, support and lasting change. Show each side of the action on a phone.
- [ ] Review whole caption spans, visibility changes, local frame edges and Foley after every edit. Record unresolved issues.
- [ ] Novelty check passed against existing Shorts, especially Zack D. Films (original topics only).
- [ ] Five paired variations reviewed. Budget spoken words over speech time, excluding the end tail.
- [ ] Topic = everyday thing + hidden mechanism/surprising consequence; title makes the surprise or mechanism clear.
- [ ] Script opens immediately. Use SCRIPT_ENGINE timing for people and business stories, or a 5–9 s flip for mechanism explainers. failure ladder or escalation;
      one picture per sentence; FK ≤ 8 (≤ 4 for engineering); last line = payoff (callback to the first words); no CTA.
- [ ] Duration matches the brief. Check the selected voice at the planned pace (normally about 192 spoken wpm). Listen for consistent tone across edits and a complete final word.
- [ ] Reference measured (cuts, events, captions, loudness, colours) and saved before building.
- [ ] One continuous world from real assets; every asset previewed; still-frame recognition gate passed.
- [ ] One continuous camera; consequences held ≥ 1.5 s in focus; focus on the spoken noun; use a spatial pull-back when it reveals the payoff.
- [ ] Captions 1–3 words/card, start near 77% H and move to a clear band as needed; SFX on every physical event, re-synced after picture lock;
      continuous bed; voice ≥ +13 dB over bed; loudness to reference; voice ends 0.2–0.7 s before the end.
- [ ] Voice measured (total pause ≤ 1 s, wpm, F0) and locked before any picture timing.
- [ ] Night scenes: warm/p95/mean gates pass on stills in EVERY beat, dark beats included (lamps brighter than the sky).
- [ ] Animatic gates: 0 camera collisions, ≤ 5% still frames, first change by frame 3; a hero fills ≥ 25% of width in every beat.
- [ ] Foley on preview and final. Every interaction accounted for, impacts within two frames, reviewed contact evidence saved and reactions checked separately.
- [ ] A fresh visual judge identified what feels distinctive or generic without branding, citing a frame and action.
- [ ] 10 s gate segment passed; independent judges (visual / motion / audio) vs reference; root causes fixed.
- [ ] Preview judge ≥ 8 on every lens BEFORE the full final render (otherwise fix and re-preview at preview cost).
- [ ] User gets the assembled cut + side-by-side as soon as they exist.

---

## 8. Tools (in `templates/tools/measure/` and `templates/tools/gates/`)

| tool | what it measures / does |
|---|---|
| `measure.sh <video> [out_dir]` | Parakeet word timings + transcript, scene cuts, loudness, silences, camera motion, contact sheets |
| `measure2.py <video> [out_dir]` (skill venv python) | demucs voice/bed split → SFX onsets/10 s, music evidence, narrator F0; 10 fps visual-change events, palette, saturation; macOS Vision OCR captions (cards, words/card, position); script stats (FK, turn words, "you" rate) |
| `ocr.swift` | compile with `swiftc -O ocr.swift -o ocr`; Vision text + boxes per frame |
| `aggregate.py` | genre statistics across a study set |
| `bk.py search|get` | BlenderKit search + anonymous free-asset download |
| `preview_asset.py` | auto-framed still render of any downloaded asset (LOOK before using) |
| `../check_novelty.py` | novelty check: Zack titles + YouTube-wide search (>= 3 phrasings) -> COVERED / BORDERLINE / CLEAR |
| [compare_look.py](../templates/tools/gates/compare_look.py) | Compare a matched pair using [native marks](../templates/LOOK.md#measure-the-pair) and save image and measurements |
| `gates/measure_still.py <png>` | mean, p95, saturation, warm%, cool%, highlight colour (night recipe gate) |
| `gates/gate_collide.py` | camera clearance vs scene BVH, every frame (Blender) |
| `gates/gate_motion.py` + `gates/motion.py` | still %, longest still run, first change, hard cuts on the animatic |
| `gates/sfx_sync.py <mp4> events.json` | picture event vs sound onset per event, PASS within 2 frames (run on the FINAL render) |
| `../../audio/meas_vo.py`, `tighten_vo.py` | narration F0 / pauses / wpm per take; shorten silences on word gaps |

Dependencies: yt-dlp (venv), ffmpeg, Blender 5.1 python (numpy), `~/claude-animation-skills/kit/.venv` (numpy/scipy/soundfile,
Parakeet), `/tmp/demucs-venv` (demucs; recreate with `python3.12 -m venv /tmp/demucs-venv && /tmp/demucs-venv/bin/pip install demucs`).

### Lesson 47 (storyboard, 2026-12-13): judge the board blind, before anything is built
The first storyboard was diagrams (elevations, cross-sections, text labels) with no night, no driver and rain under the roof.
The user only caught it by comparing with V3. A fresh judge that saw ONLY the script, a 1-page CAST.md and the board
screenshot scored it 4/10 and named the same faults, so the loop works with no video. Rules: every panel is a camera
view; the cast is drawn as CAST.md says; split a busy line into a/b/c panels; the judge's "script gaps" go back into the script.
The board's weak beats predicted the final video's weak beats (L4 what-if, L6-7 x-ray payoff).

### CareerExcuse · check what the hook gives away

The user picked “Your next boss wants a reference? Hire a fake one.” over a founder backstory. It puts the audience in the buyer’s position and makes the transaction clear in ten words. It also answers the later question about who takes the call. A first-time reviewer felt the story slow around 11.5 seconds. When changing the hook, read the middle again. Mark what the audience already knows and spend the next beat on a demonstration, a price or a consequence they cannot predict yet.

Test the first eight seconds at phone size with sound off. Ask who is buying, who is selling and what changes hands. The worried seller initially looked like a customer. Matching his portrait to the offer card is an idea to test. The user approved two jokes in the feed. Both played while the camera and narrator kept going. Check that the main action makes sense even when the small print is unreadable. See the [review](../../../projects/career-excuse/review.md) for the cut and the untested edits.

### The Alibi Network · test the read separately

After the first cold viewing, ask the same reviewer to listen to the narration alone. Ask what the character thought they were doing, what actually happened and which spoken line the picture already gave away. Record the first urge to swipe with a time and a reason. Check the gap between recognizable action and its spoken reveal before adding more animation.

In the first cut the boyfriend was visible at 6.3 seconds and named at 10.7. A simulated viewer would have swiped near 9 seconds. Moving the reveal and naming the intended destination in the hook made the call easier for a second reviewer to explain. They still lost interest over the price slip. The original inventory ran at 172 wpm while the transfer ran at 251. Always measure the pace of the explanation separately from the overall read. These are editorial tests. There are no audience retention measurements yet.
