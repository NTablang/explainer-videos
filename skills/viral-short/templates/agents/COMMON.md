# {{TITLE}}: common rules for EVERY build agent (read fully first)
ROOT={{ROOT}}            SKILL={{SKILL}}
1. Work from this checkout. Read SKILL/references/USER_TASTE.md and SKILL/references/PLAYBOOK.md in full, including §3g.
   For Miss Ventures, apply the checks for your role from the Miss Ventures Shorts checklist in USER_TASTE.md.
   SKILL/references/IDENTITY.md defines Absurd Reality. ROOT/refs/LOOK.md records the approved look for this production.
   Follow the current brief and that look when applying the canon. Use ROOT/refs/REFS.md for measured craft comparisons.
   Animate and render the physical action in Blender in one continuous world. No AI video, animated concept stills or visibility swaps.
2. Script and picture plan: ROOT/script/ (the newest script_vN.md that a judge_vN.md marked PASS). Facts you must not contradict:
   ROOT/facts/FACTS.md. Match the selected cast and setting in ROOT/storyboard/CAST.md.
3. LOCKED NARRATION: ROOT/audio/vo/vo.wav, word timings vo.words.json, line ranges vo.lines.json.
   Timing: 30 fps, global frame f = round(s*30)+1, N = {{N}} frames. Line ranges and stressed-word frames: {{LINES}}
4. Build in place and follow the acting plan in ROOT/LAYOUT.md (metres, Z up, ground z=0, 1 BU = 1 m).
   What starts the action? How does the character or object respond? Which visible change proves the point on mute?
5. Apply the approved look ({{LOOK}}). Check carved wooden forms, saturated colours, face contrast, lettering and shadow detail at phone size.
   Measure each gate still and matching subject crops free of captions with `SKILL/.venv/bin/python SKILL/templates/tools/gates/measure_still.py <png>`.
   Save the frames, crop coordinates and results (mean, p95, sat, warm% and cool%) in STATUS.md.
   For a matched portrait view, mark visible features and patches as in SKILL/templates/LOOK.md under “Measure the pair”. Run
   `SKILL/.venv/bin/python SKILL/templates/tools/gates/compare_look.py approved.png render.png marks.json --out comparison`.
   Inspect the pair at phone size. Link the marks, report and image in STATUS.md and explain visible differences.
   Night scenes: warm practicals (~#f0bf99) are the brightest things in frame; the sky never outshines them. This holds in "dark"
   beats too: show darkness by contrast, never by an overall dim grade (playbook lesson 21).
6. LOCAL BLENDER: run every Blender call through `SKILL/templates/blender/tools_bl.sh <blender args>`. It is a machine-wide lock:
   one Blender at a time.
   - Always use --background. Never touch the user's GUI Blender.
   - Stills: <= 540x960 at <= 16 spp. At most one <= 90-frame 360x640 8 spp clip per iteration.
   - No cloud rentals. The coordinator renders finals on cloud L40S: 1080x1920, EEVEE or Cycles, 32 spp by default.
     For EEVEE use volumetric tile 2,
     128 samples, 32 shadow samples, shadow_pool_size '1024'. The director saves the approved view transform, look,
     exposure, gamma, compositor and motion blur in the scene. Start with a 0.5 shutter and check fast contacts for smear.
   - Keep the final scene under ~8M evaluated tris: decimate or instance heavy assets.
7. Deliver in your own folder ROOT/<your area>/:
   - a reproducible build_*.py: rebuild from scratch every run, NEVER stack fix scripts
   - a PACKED .blend (bpy.ops.file.pack_all())
   - gate stills plus a gate board
   - STATUS.md: checkpoint after every step so you can resume; its LAST line is "DONE <time>" when you finish
   The coordinator only uses files whose STATUS.md ends with DONE.
8. Judge yourself as a first-time viewer at phone size with the sound off. Would someone instantly know what this is? Iterate until yes.
9. Time-box: first complete pass ~60 min, DONE by {{DEADLINE}}. Final message <= 200 words: what you built, its controls, measured
   checks, honest weaknesses, paths. Times always 12-hour am/pm, taken from `date` (never guessed).
10. If writing a .md fails in this harness, write .txt/.json instead and say so.
