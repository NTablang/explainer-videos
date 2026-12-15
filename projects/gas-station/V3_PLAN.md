# V3 PLAN: fix round 2 (after preview2: visual 5, motion 6, audio 7.3; mean 6.1, +0.9 over v1)
Written 2:35AM 2026-12-12 by the coordinator from judging/{visual,motion,audio}-preview2.md (read them in full; they have timestamps,
measurements and "3 changes" lists). VO, N = 933, and the V2_PLAN frame table are unchanged.
BUDGET: credits ~231; the one final 1080p render costs ~200 (cloud/RUNBOOK.md benchmark). So v3 is LOCAL only (0 credits): no new
generations, no cloud previews. Judging stays on the local animatic + shadowed stills.

## Root causes (owner in brackets; fix at the source)
R1 **Grip + nozzle** (visual N1/N2, motion 7). The rig has NO finger bones (24 joints). [canopy] Rebuild NOZZLE so it reads as a real
   pump nozzle in a still: rounded cast-aluminium body, black rubber hand-guard + hose boot, a clear trigger lever under the body, a
   bent steel spout with a ring collar, a hose leaving the back; real PBR materials (brushed metal, rubber), no flat grey slab.
   [director] Grip: palm wrapped on the handle in EVERY frame the nozzle is visible. Curl the fingers with a SimpleDeform BEND (or a
   lattice) on a vertex group of the right hand's finger vertices (select from the RightHand bone weights, beyond the palm), bend axis =
   the handle axis. The nozzle is never at the groin/hip: L1 hand at chest/filler height; L3 he holds it at the filler (nozzle in the car),
   or put it back in the pump. Close-ups: hand mostly cropped or soft (DOF), spout + drop sharp.
R2 **Sheen does not read as fuel** (visual #4, motion 2). [fx] L1/L8: iridescent rainbow film ~8-10% of frame width in the director's
   framing, darker wet patch inside, colour bands clearly visible (not a grey ring, not an orange donut), held >= 1 s.
R3 **L3 "keep rain off those drops" never shows drops + rain line** (all 3). [director] ONE composed frame for f193-298: sheen in the
   foreground (>= 10% W, above 0.70 H), the drip edge of the canopy with a lit rain curtain hitting the pad a few metres beyond, slow
   push. Driver small/out of the way.
R4 **10-13 s strobe** (motion 1: 8 pictures in 1.0 s, pan 16.5%/f). [director] Start the L4 move earlier (use part of L3's time) and
   rebuild f299-398 as: slab lifts + hold "no roof, rain pours here" >= 0.8 s (WIDER: the station with a hole in its roof over the hero
   bay); tilt onto rain hitting the sheen >= 0.6 s; one dolly along the streak across the PAD to the station's own drain grate (no jump to a
   street; the streak path must be continuous on screen) >= 0.7 s; dive + pipe flight <= 0.5 s; arrive at the river ON "river" f380 and
   hold >= 1.5 s. Pan/zoom <= 10%/frame. Route the camera AROUND the car, never over its roof (also at 22.5, 25.8, 28.3 s).
R5 **River = black void, paper rocks, camo headwall, no plume** (visual N5). [world] Water surface that reads (sky/bank reflections,
   current ripples, lit by the sodium lamps but not two blown hotspots); rock material = wet dark stone (not crumpled paper), moss muted;
   headwall plain weathered concrete (no camo blotches); a visible bank with grass/reeds IN the director's river framing. [fx] a clearly
   visible rainbow fuel plume spreading from the outfall on the water. [director] frame it so bank + outfall + plume read; exposure.
R6 **Roof beat has no canopy context** (visual N6). [director] Open L5 on the canopy top showing the green fascia edge and the glowing
   station/pumps below, THEN push to the gutter; show the water dropping into C2's scupper/top before going down the x-ray.
   [fx] roof water = thin reflective film with highlights, not a flat blue paint stripe.
R7 **Pipe dead-ends in a sealed cap** (visual N3). [canopy] elbow through the base plate into the slab; [fx] water visibly exits/turns away.
R8 **Rust has no cause, wrong material, wrong timing** (visual N4, motion 6, audio 3). [fx] leak drip + wet trail AT the joint first
   (from ~f565 "pipe"); [canopy] rust radiates FROM the joint over >= 1.5 s (f587 "rust" -> ~f640), flat painted-steel material (no
   hammered-glass normal map); [director] key rust to start ON f587; no reverse tilt; after the column base pull back to column-in-context;
   cut the 2.4 s near-static.
R9 **Bend = 10° lean under an unmoved roof** (all 3). [canopy] stronger: the column buckles at the joint (>= 25° kink) and the deck corner
   + fascia above C2 drop clearly (>= 1.5 m at the corner). [director] a STILL camera, framed from OUTSIDE/below the C2 corner so the fascia
   and deck corner are in frame and the column >= 25% W, parked for f750-780; then push to the x-ray. Driver hidden during the storm
   what-if (motion: unconcerned driver), or reacting.
R10 **Payoff = whoosh-park-whoosh, no rewind** (motion 4, visual N9). [director] f846-~860 real rewind: the column visibly un-bends, slanted
   rain straightens, storm fades (camera mostly still or slow pull-out); then a HIGHER, more frontal wide of the whole canopy over the pumps
   held >= 1.5 s ("All to keep" -> "rain off"), x-ray ghosting ALL columns briefly (pipes inside every column = the answer on the "that");
   then push down to the gripping driver, drop on "drops" f894, LOCK the tilt after the landing (splash stays above 0.70 H).
R11 **Far rain curtain = flat speckle card** (visual D7). [fx] replace the far curtain with lit streak layers (depth, sizes vary).
R12 **Audio balance** (audio 1-2). [sound] act-by-act: the L2 wide must have rain level comparable to L3/L4 (not the quietest moment);
   hurricane >= 5 LU over the drain and rust acts; lighter duck (voice still >= 13 dB over the bed). Re-sync to director v3 events.json
   (fix: rust ~f598->on-picture, drop_form f43, leak f569 etc. -- measure by eye, as sound did in events_eye.json).
R13 **Fact label** (audio 5). [captions] a small upper-third label "Hurricanes Katrina & Rita, 2005" during L7 (~f660-760), and
   optionally "NIST" credit; style consistent with captions, above the hero, never over it.
Not changing: VO (narration 7; re-generation costs credits), caption style (8).

## Owners and order
1. Now in parallel: canopy v3 (R1 nozzle, R7, R8 rust material/timing, R9 sag), fx v3 (R2, R5 plume, R6 water, R7 exit, R8 leak,
   R11), world v3 (R5), captions v3 (R13).
2. Director v3 starts now on camera/keys/grip (R1 grip, R3, R4, R6, R8 framing, R9 camera, R10) with current components; re-runs
   build_director.py as each v3 component lands DONE. -> animatic -> gates -> sound v3 (R12) -> preview3 cut to user -> judges.
3. If preview3 is >= 8 on all lenses (or plateau / round 3 reached): ONE final 1080p cloud render (~200 cr), final_sync, assemble.
