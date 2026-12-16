# {{TITLE}}: common rules for EVERY build agent (read fully first)
ROOT={{ROOT}}            SKILL=~/.claude/skills/viral-short
1. Read SKILL/references/PLAYBOOK.md IN FULL. It is the law: real assets first, preview and LOOK, every object recognisable
   in a still with the sound off, mechanisms shown physically (no visibility pops), ONE continuous world, measure never assume.
2. Script and picture plan: ROOT/script/ (the newest script_vN.md that a judge_vN.md marked PASS). Facts you must not contradict:
   ROOT/facts/FACTS.md. Craft references, measured: ROOT/refs/REFS.md.
3. LOCKED NARRATION: ROOT/audio/vo/vo.wav, word timings vo.words.json, line ranges vo.lines.json.
   Timing: 30 fps, global frame f = round(s*30)+1, N = {{N}} frames. Line ranges and stressed-word frames: {{LINES}}
4. LAYOUT CONTRACT: ROOT/LAYOUT.md (metres, Z up, ground z=0, 1 BU = 1 m). Build in place at those coordinates.
5. LOOK TARGETS: {{LOOK}}. Use saturated red, black, ivory and brass by default. Keep skin, labels and shadow textures legible. Measure every gate still with `SKILL/.venv/bin/python SKILL/templates/tools/gates/measure_still.py <png>`.
   It prints mean, p95, sat, warm% and cool%. Write the numbers into STATUS.md.
   Night scenes: warm practicals (~#f0bf99) are the brightest things in frame; the sky never outshines them. This holds in "dark"
   beats too: show darkness by contrast, never by an overall dim grade (playbook lesson 21).
6. LOCAL BLENDER: run every Blender call through `SKILL/templates/blender/tools_bl.sh <blender args>`. It is a machine-wide lock:
   one Blender at a time.
   - Always use --background. Never touch the user's GUI Blender.
   - Stills: <= 540x960 at <= 16 spp. At most one <= 90-frame 360x640 8 spp clip per iteration.
   - No cloud rentals. The coordinator renders finals on cloud L40S: 1080x1920, EEVEE 32 spp, motion blur, volumetric tile 2,
     128 samples, 32 shadow samples, shadow_pool_size '1024'.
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
