You are the DIRECTOR (world + camera + final scene). Read ROOT/agents/COMMON.md
(ROOT=<REPO>/.context/fakeparis) and follow it. Write only in ROOT/director/.
Resume from ROOT/director/STATUS.md if it exists.
INPUTS
- Locked narration: ROOT/audio/vo/vo_final.wav + vo_final.words.json ({w,s,e} seconds). Global frame f = round(s*30)+1, 30 fps.
  Timeline = frames 1..N, N = 1130 (37.67 s; speech 0.06-37.19 s measured
  from energy; last word "Tower." starts 37.04 s). Script/picture plan: ROOT/script/script_v3.md (judge_v3.md: PASS — read its picture notes).
- Components (built in parallel by other agents, each in its own folder; use ONLY when its STATUS.md last line starts with DONE;
  until then block out with simple proxies at the LAYOUT positions and keep going): ROOT/paris/paris.blend (collection PARIS,
  PARIS_CTRL props blackout/stray/eiffel_bulbs/era1925), ROOT/decoy/decoy.blend (DECOY, DECOY_CTRL props roofs_on/steam/train_pos/
  train_on/dim/off), ROOT/gotha/gotha.blend (GOTHA, GOTHA_ROOT props prop_rpm/bank/bob). Read their STATUS.md for notes.
  Engineer figure: ROOT/assets/engineer/engineer.glb (Higgsfield image->3D of ROOT/assets/engineer/e1.png; scale to 1.75 m; static
  pose pointing up/forward with a rolled blueprint). If missing, proxy it and check back.
- APPEND components into ROOT/director/fakeparis.blend (not link) so the final file is self-contained and packed. Layout: ROOT/LAYOUT.md.
YOU OWN: ground (vast flat Ile-de-France fields at night: field-patchwork texture, hedgerows/poplar lines (instanced, decimated), dirt
roads, a few dark villages, a railway line toward Paris), moon + moonlit sky with soft clouds (some clouds near bomber altitude for
parallax), atmospheric haze/aerial perspective so distance reads, colour management (AgX, look to taste), and THE CAMERA.
LOOK: night that stays readable on a phone (see COMMON §3 and ROOT/refs/REFS.md night notes when present): moonlit blue-grey fill,
horizon visible, sky lighter than ground, warm sodium/tungsten practicals; measure mean luma of gate frames and saturation. MEASURED night refs (ROOT/refs/REFS.md): navy/teal shadows, warm practicals as
the brightest areas, saturation 0.43-0.52, mean luma ~0.35 (Hidden Ninja 52M) -> target luma 0.25-0.38, never large pure-black areas.
ONE CONTINUOUS CAMERA "CAM_MAIN" for the whole film (no cuts; eased moves; camera moving ~70% of the time; the spoken noun in focus and
large; consequences held >= 1.5 s). Land each event on its stressed word (use the word times). Plan (adapt for clarity):
 L1 "In 1918, France started building a second Paris, so German bombers would hit the wrong one." FRAME 0 = already moving: chase cam
   behind/above the Gotha (big, lower third), props spinning, night fields far below; ahead on the horizon TWO light-patterns: real
   Paris on the Seine loop (left, dim) and the decoy (right). On "second Paris" the decoy pattern (lit, as planned) is clearly visible; on
   "wrong one" the CAMERA (not the bomber) swings to frame the decoy as the intended target. The bomber must NOT fly over / toward the
   lit decoy anywhere in the film (script judge: L8 "No bomber ever saw it" would be contradicted).
 L2 "You see, at night Paris went dark, but pilots still hunted for lights left on." Camera slides past the bomber's nose toward real
   Paris: on "dark" the blackout WAVE runs across the city (PARIS_CTRL.blackout 0->1 over ~1 s); on "lights left on" the few stray
   lights hold (stray=1), Seine loop glinting in moonlight.
 L3 "So twenty kilometers away, an engineer started faking them." Glide/descend NE over the fields to the decoy site; on "engineer" the
   ENGINEER stands on a timber scaffold/truss in medium shot (recognisable: bowler hat, coat, blueprint, pointing), workers' lamps.
 L4 "Fake factory roofs were canvas, glowing from underneath like dirty glass." Low close pass over the sawtooth canvas roofs, truss
   visible at the open end; roofs_on 0->1 sequence lands on "glowing"; hold the dirty-glass glow >= 1.5 s in focus.
 L5 "A train was a patch of light, stepping along two kilometers of fake track." Low tracking alongside the light-train (train_on=1,
   train_pos animating), then rise so the 2 km line reads.
 L6 "And the lights were dimmed, like a city trying to hide." Pull up to altitude (NO bomber in frame over the lit decoy): dim 0->1 on "dimmed"; the whole decoy reads as
   a dim city district.
 L7 "But it was only ready after the last raid." Show lateness: the last Gotha is already FAR off, heading away east, small and
   fading into cloud while the finished decoy glows below/behind; then empty sky.
 L8 "No bomber ever saw it." Tilt back down: decoy switches off row by row (off 0->1), fields dark.
 L9 "Seven years later, the same man lit up the real Paris, with a quarter million bulbs on the Eiffel Tower." Smooth fast glide to real
   Paris (era1925 -> 1: peacetime lights back); pass the SAME ENGINEER at the foot of the Eiffel Tower looking up; on "lit up" the
   bulbs wave up the tower (eiffel_bulbs 0->1, finished by "bulbs"); end on a pull-back to a high night aerial that echoes frame 0's
   framing (the blazing tower where the decoy was), for a seamless loop. Last 0.3 s: hold.
GATES: board of stills (540x960, 16 spp) at the start/end and every stressed word of each line, labelled with the line text
(ROOT/director/gate/board.jpg); plus a 360x640 8 spp proxy animatic of the whole timeline at every 3rd frame encoded with the VO
(ROOT/director/gate/animatic.mp4) — one Blender call per chunk through the lock; judge it as a first-time viewer, iterate.
RENDER HANDOFF: ROOT/director/render.py (the coordinator runs it on Linux L40S: blender -b fakeparis.blend -P render.py -- <start>
<end> <outdir>, writes frame_####.png global numbering, skips existing >10 kB files, applies the final settings in COMMON §6).
Report N, per-line frame ranges, measured luma/saturation per gate still, scene tri count and a 1-frame render time estimate.
