# Fake Paris Short — common rules for EVERY build agent (read fully first)
ROOT=<REPO>/.context/fakeparis
REPO=<REPO>
1. Read REPO/skills/viral-short/references/PLAYBOOK.md IN FULL (it is the law): real assets first, preview and LOOK, every object recognisable in a still
   with sound off, show mechanisms physically (no visibility pops for physical change), ONE continuous world, measure never assume.
2. Script + picture plan: ROOT/script/ (newest script_vN.md that a judge_vN.md marked PASS; until then script_v2.md). Facts you must
   not contradict: ROOT/facts/FACTS.md (esp. §3 mechanism: canvas roofs painted like DIRTY factory glass lit from below with a double
   row of lamps, one row dimmed "air-raid" lighting; steam lit in sequence by white/yellow/red lamps; tracks = canvas strips on the
   ground; signals = coloured lamps on 2 m posts; parked carriages = low wooden shelters lit sideways from below; moving train = a
   train-length patch of light stepping along a 2 km dummy line; NO model monuments, NO fake people; it is 1918 France at night).
3. Craft references (measured): ROOT/refs/REFS.md when it exists (incl. how top Shorts keep NIGHT scenes readable). Genre colour
   targets: PLAYBOOK §1/§2. Night must stay READABLE: moonlit blue-grey key, visible horizon, silhouettes against a lighter sky,
   warm practical lights; never crushed black.
4. Assets: ROOT/assets/ASSETS.md (downloaded BlenderKit .blends in ROOT/assets/dl/, previews in ROOT/assets/previews/). Gotha bomber:
   ROOT/assets/gotha/gotha_meshy.glb (Higgsfield image->3D, 100k tris, PBR; spans 1.9 m as imported -> scale to the real 23.7 m span).
5. LAYOUT CONTRACT (metres, Z up, ground z=0, 1 Blender unit = 1 m) — ROOT/LAYOUT.md. Build in place at these coordinates.
6. LOCAL BLENDER: run EVERY Blender call through REPO/.context/sprinkler/tools_bl.sh <blender args> (a lock: one Blender process at a
   time across all agents). Always --background; never touch the user's GUI Blender. Stills <= 540x960 at <= 16 spp; at most one
   <= 90-frame 360x640 8 spp clip per iteration. Keep calls short. No cloud rentals (the coordinator renders finals on cloud L40S:
   1080x1920, EEVEE 32 spp, motion blur, volumetric tile 2 / 128 samples / 32 shadow samples; set scene.eevee.shadow_pool_size='1024').
   Decimate/instance heavy assets (poplar 4.8M tris, loco 3.2M): keep the whole final scene well under ~8M evaluated tris.
7. Deliver in your own folder: reproducible build_*.py (rebuild from scratch each run; NEVER stack fix scripts), your .blend saved
   PACKED (bpy.ops.file.pack_all; no external paths), gate stills + a gate board, STATUS.md (checkpoint after every step; resume-safe).
   When finished, write "DONE <time>" as the LAST line of STATUS.md. The coordinator only uses files whose STATUS ends with DONE.
8. Judge yourself as a first-time viewer at phone size with sound off: would someone instantly know what this is? Iterate until yes.
9. Time-box: first complete pass ~60 min, DONE by ~12:15 am. Final message <= 200 words: what you built, controls, measured checks,
   honest weaknesses, paths. Times always in 12-hour am/pm.
10. Subagent note: if writing a .md fails, write .txt/.json instead and mention it.
