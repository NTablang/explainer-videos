# Rivet video v4 — checkpoint / resume file

Goal: recreate `~/Code/downloads/LuIEW21RW0Q.mp4` (ground truth) at near-parity.
Root: `<REPO>/.context/rivet-v4/`
Blender: `/Applications/Blender.app/Contents/MacOS/Blender` (5.1, EEVEE). Run headless only; never touch the user's GUI Blender.

## Ground rules (user feedback)
- Use REAL BlenderKit assets (tools/bk.py = search/download, anonymous free assets) instead of modelling from primitives.
  Only trivially simple machined parts (nail, rivet, nozzle, rivet set) may be modelled, to real dimensions.
- One continuous world: BlenderKit A320-200 cut open just ahead of the starboard wing (build/world.py). Every beat
  happens at that cut edge with wing/engine/sky behind — exactly how the reference is staged.
- Judges grade vs the reference + a first-time viewer, never vs our own checklist. Objects must read in a still frame.
- Checkpoint every step below; update Status column when a step finishes.

## Audit of v3 (done)
`audit/V3_AUDIT.md`, boards `audit/cmp-*.jpg` (reference left, v3 right). Reference keyframes: `ref/ref-board.jpg`.

## Locked inputs
- Narration: `../rivet-full-rebuild/audio/vo.wav` (ElevenLabs, 61.906 s, word-aligned to reference)
- Word timings: `../rivet-full-rebuild/audio/words.json`
- BlenderKit assets: `assets/bk/{models,mat,hdr}` (+ .json metadata/licence per file)
  - A320-200 (world), Airbus A320 (alt), Jet Engine, Claw Hammer, Old Rusty Claw Hammer, Worn Black/Red Steel Hammer,
    Nut, Dirty Bolt with nut, Nail gun, Particle Sparks, Sparks With Collision
  - Materials: Matal solid paint white, Edge Wear Dull Green, Brushed Aluminum 2, Scratched polished aluminium
  - HDRI: Aerial Cloudy Sky Above Clouds Morning (used), Clear sky low sun, Infinite Sky Puffy Low Clouds

## Shot map (from reference; frames @30fps)
| # | time | words | staging |
|---|------|-------|---------|
| S1 | 0.0–4.5 | If you nail two sheets… airplane | OUTSIDE grazing along skin, cut edge left, hole row receding, steel hammer drives nail |
| S2 | 4.5–9.9 | But nails only hold by friction… slide right out | INSIDE: frame w/ lightening holes left, skin edge centre, wing+engine right; shake, nail backs out |
| S3 | 10.0–16.4 | screws with a nut… fall off | same INSIDE framing; bolt+nut, nut walks off and falls |
| S4 | 16.5–26.3 | melt… welding… seam cracks | OUTSIDE grazing; copper MIG nozzle, arc, sparks, glowing bead → cools → crack |
| S5 | 26.3–30.0 | back to the nail, soft one no point | rivet floats above cut edge, engine/wing behind |
| S6 | 30.0–45.0 | push… hammer the tail… marshmallow… second head… rivet | CROSS-SECTION at cut plane (beige cut face), rivet set above, rough bucking bar below |
| S7 | 45.0–50.1 | round heads stick out into the wind… slows | section rivet foreground; wing/top skin with domed heads + air-streak distortion behind |
| S8 | 50.1–55.8 | sink the heads… smooth… flush rivet | countersunk section; then grazing skin w/ flush heads |
| S9 | 55.8–61.9 | thousands in rows… airplane rivet | panel w/ rivet rows round windows → pull back to whole liveried plane over clouds |

## Steps
| step | owner | status | output |
|------|-------|--------|--------|
| 0 audit v3 | main | DONE | audit/ |
| 1 asset download | main | DONE | assets/bk |
| 2 world builder (cut A320, skin, doubler, frames, floor, sky) | main | DONE | build/world.py, tests/w*/ |
| 3a captions (ref style) | agent: captions | DONE (main-agent verified proof-board) | captions/overlay.mov (DIN Condensed Bold, 84 cards) |
| 3b sound design | agent: audio | DONE; main removed gun bursts + 60.88 hit, thunks snapped to S6 strike frames (backup audio/cues.pre-sync.json), remixed -14.0 LUFS | audio/master_v4.wav |
| 3c precise reference shot spec | agent: shotspec | RUNNING | spec/SHOTS.md |
| 2b shared base | main | DONE | base/world-base.blend (build/make_base.py) |
| 4 beats: S1-3 + S9 + S4 APPROVED, S5-8 | agents: beat_* | RUNNING | beats/<ID>/ (prompts agents/beat_*.md + BEAT_BRIEF.md) |
| 5 render native 1080x1920 EEVEE 32spp RT | main | DONE | renders/ |
| 6 assemble + judge loop | main + judge agents | TODO | final/ |

## Agent prompts (re-run verbatim if an agent is cancelled)
See `agents/*.md` — each file is the full prompt; status/output in that agent's folder.

## Integration (main)
- `build/assemble.sh` — hard-links beats/*/frames (global numbering) → final/frames, checks 1857 frames, overlays
  captions/overlay.mov, muxes audio/master_v4.wav (falls back to v3 master) → final/rivet-v4.mp4
- Final renders: run each `beats/<ID>/render_<ID>.sh` (sequentially or 2 at a time) after that beat passes the main-agent gate.
- Judges: 3 agents with `agents/judge.md` + lens (VISUAL FIDELITY & OBJECT TRUTH | MOTION, CAMERA & CADENCE | AUDIO, CAPTIONS & DELIVERY),
  reports to judging/. Loop: REWORK → send defects back to the owning beat (fix root cause) → re-render affected range → re-judge.

## Agent roster (re-launch with: "Read your full task brief at ROOT/agents/<file> and execute it exactly. Resume from STATUS.md if it exists.")
captions.md, audio.md, shotspec.md, beat_S1-3.md, beat_S4.md, beat_S5-8.md, beat_S9.md, judge.md (x3 lenses)

## Change log
- base v2: YC moved -7.2 → -11.0 (shotspec: engine must sit 20-35° off-axis, 4-9 m back); motion blur on (shutter 0.5).
  Old base kept as base/world-base-yc7.2.blend.
- Beat ranges re-aligned to reference whips/rolls (spec/SHOTS.md): S1-3 1-512 | S4 513-767 | S5-8 768-1663 | S9 1664-1857.
  Joins are fast whip pans with motion blur (last/first ~6 frames of each beat) — no camera hand-off coordination needed.
- UPDATE_2: shared build/look.py (navy camera sky + clean olive frames). S1-3 approved; look applied to S1-3.blend (backup S1-3.pre-look.blend).
- S1-3 final render DONE: bash beats/S1-3/render_S1-3.sh (resumable: skips existing frames) -> beats/S1-3/frames
- S9 APPROVED (gate/pairs.jpg). Queue: build/render_queue.sh S9 (waits for running renders).
- S4 APPROVED (gate/pairs.jpg). Queue now: build/render_queue.sh S9 S4
- 19:41 internet drop killed S5-8 agent at final gate; resumed with 3 fixes (unthreaded soft nail f840-930, larger section rivet f1290-1450, hold on csk section f1560-1630). S1-3 frames DONE 512/512. Queue S9->S4 running.
- 20:11 S9 (194) + S4 (255) final frames DONE. Review cut final/review-0-25s.mp4 (S1-3+S4 + captions + audio). Waiting on S5-8 agent.
- COORDINATION: session budapest-01 (portfolio) paused its GPU jobs for us. MUST SendMessage budapest-01 when S5-8 final render finishes, and announce any further re-render plan.
- 20:22 S5-8 APPROVED (gate/pairs.jpg 14 ts, fixes verified). Final render: beats/S5-8/render_resumable.sh (resumable, waits for other Blender jobs)
- 22:16 ALL BEATS RENDERED (1857). final/rivet-v4.mp4 assembled. budapest-01 notified GPU free. Judges r1 launched (visual/motion/audio) -> judging/*-r1.md
- budapest-01 resumed GPU work. Before ANY re-render: SendMessage budapest-01 and allow up to ~12 min for them to pause.
- 13:22 Higgsfield L40S RENTED session 347d4763-4fc4-4401-8dae-bb13c4f2917e (71 cr/h, auto-pause 10 min). Bench bundle media 428bf103 (cloudfront .../428bf103-7fa3-402c-b381-c49304f1182c.zip). Blender mirror: mirrors.ocf.berkeley.edu/blender/release/Blender5.1/blender-5.1.1-linux-x64.tar.xz. MUST gpu_rental_stop when done.
- 13:25 benchmark paused, box stopped; see ../RESUME.md
