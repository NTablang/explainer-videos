# V2 PLAN: root-cause fix pass after preview1 (visual 4, motion 5, audio 6.5; all REWORK)
Written 2:33AM 2026-12-11 by the coordinator from judging/{visual,motion,audio}-preview1.md (read them in full).
Contract changes since v1: **VO v2** (audio/vo/vo.wav, words, lines): intra-sentence pauses merged, 0.42 s beat before "All to keep". N = 933 still.

## New line / word frames (vo.lines.json v2; the BEAT TABLE in COMMON.md §11 is superseded by this table)
| line | frames | key word frames |
|---|---|---|
| L1 When you fill up… | 1-110 | drops 39, hit 80 |
| L2 You'd think this giant roof… | 111-192 | roof 147 |
| L3 But the rules say… | 193-298 | rain 248, drops 275 |
| L4 Rain would wash them… | 299-398 | Rain 299, storm 344, river 380 |
| L5 So the roof's own rain… | 399-554 | roof's 407, rain 433, pipe 476, inside 505 |
| L6 But that pipe can rust… | 555-650 | pipe 565, rust 587, inside 627 |
| L7 After Hurricanes… | 651-845 | Hurricanes 659, collapsed 757, pipes 795, inside 815 |
| L8 All to keep the rain off… | 846-933 | rain 867, drops 894 |

## Root causes (each fixed ONCE at its source; owner in brackets)
RC1 **The "that" is never shown** (all 3 judges #1). [director] Exterior night wide of the whole glowing canopy over the pumps in rain:
  on "this giant roof" (crane up and OUT past the fascia, replaces the 180° whip at 3.9 s) and as the payoff (L8 starts wide on the
  whole station, pushes down to the nozzle and the drop). The canopy underside + fascia light band = brightest warm region vs navy sky.
RC2 **No "you"** (visual #3). [coordinator: rigged driver assets/driver/ -> director] A modern driver (hoodie, jeans) holds the nozzle at the
  filler in L1 and L8; the nozzle never floats. Arm posed by hand on the rig (right hand on the nozzle grip).
RC3 **Drop invisible, splashes in the caption band** (all 3). [fx: drop scale/form/hang/splash; director: framing]
  Drop >= 3% frame width (amber, specular highlight), hangs at the spout >= 0.5 s before "drops" 39, falls with a short slow-mo,
  splash crown at "hit" 80; nozzle tip, fall path and landing spot ALL above 0.65 H. Same for L8 (drops 894). Caption band = 0.72-0.82 H.
RC4 **Sheen reads as a pastel soap bubble/sticker** (visual #4). [fx] Thin oil film on concrete: mostly transparent, a slightly darker wet
  patch, irregular outline, iridescent fringes only at the edge and in thin swirls, low saturation. Not an opaque disc.
RC5 **No wet/dry line on "keep rain off those drops"** (visual #6, motion #6). [director] One composed frame: the sheen dry in the foreground
  under the canopy, the rain falling a few metres away beyond the drip edge (lit by the canopy), with a slow move (no dead hold). Car must
  not block it (move camera, not the car).
RC6 **What-if device is a blotchy dissolve** (visual #5, motion #3). [canopy: new `lift` control; director: hold] The deck section over the
  hero bay LIFTS AWAY whole (rises + slides up out of frame, clean, no noise mask), held >= 1 s with rain falling onto the pad, then the
  chain plays. Retire the noise-dissolve ghost.
RC7 **10-13 s strobe** (motion #2: 13 pictures, 6 cut-grade jumps in 2.8 s). [director] Four readable holds >= 0.6-0.8 s on ONE smooth
  path: deck lifts -> rain hits sheen -> one dolly follows the streak to a grate ABOVE the caption band -> one clean dive + short pipe flight
  that exits straight at the river (no black frames, no wall frames, zoom <= 10 %/frame). River hold >= 1.5 s to ~f398.
RC8 **Storm pipe reads as a sink/toilet; pastel tube + cream mound** (visual #3, motion #3). [fx + world] Remove the iridescent inlet tube;
  pipe water = thin dark water with highlights flowing; the pipe interior = round concrete pipe seen along its axis (joints receding).
RC9 **River reads as a canal/pool; outfall reads as a towel ring** (visual #9, #4). [world] Natural river: earth banks, grass/reeds/shrubs,
  dark moving water with reflections, no handrail/concrete channel, remove the white floating object; the outfall = a concrete pipe end with
  visible wall thickness and dark interior, flow pouring out, set in the bank/headwall.
RC10 **Roof water never reaches the column** (all 3). [fx: flow; canopy: gutter/leader geometry; director: ONE move]
  Visible sheet water flowing across the deck top to the gutter, the gutter spilling into the leader/downspout at C2's top, then the camera
  follows it DOWN the column (x-ray window) as water visibly falls inside the PVC pipe, out at the base "away under the slab". The whip from
  the river must LAND on "roof's" 407 (audio #4). One move from roof to slab; this also kills the dead 4.5 s column hold (motion #8).
RC11 **X-ray column reads as a glass box; pipe faint** (visual #7, audio #5). [canopy] Painted steel column with an x-ray CUT WINDOW (front
  face cut away in a vertical window with a clean edge), so the white PVC pipe inside reads with high contrast against the dark interior.
RC12 **Rust is a flat decal with no cause** (visual #8). [canopy + fx] Rust blooms OUTWARD from a leak at a pipe joint inside the column
  (wet stain + drip at the joint first, then rust spreading on the steel's inner wall from that point), visible through the window,
  on "rust" 587, in focus; framing shows inside vs outside.
RC13 **Bend is a rigid stick under an untouched roof; pipe stays upright beside it** (all 3). [canopy] The column top stays attached: the
  deck corner above C2 sags/tips WITH the column (shape key / lattice on the deck near C2, driven by `bend`), and the PVC pipe deforms WITH
  the column (same deformer/parent), visibly bent inside it. Nothing flies. [director] frame wide enough to see the corner drop.
RC14 **Fascia peel invisible but carries the loudest storm sound** (all 3). [canopy + sound] Drop the peel (keep it at 0). The storm reads
  via rain/wind escalation and the bend. Sound: remove the fascia slap/flap cues.
RC15 **Rain curtain = flat TV-noise card; foreground rain sticks cross the hero** (visual #7, motion #13). [fx + director] Real streak
  layers with depth (sizes vary, lit by the canopy near it, darker beyond); keep the emitter >= ~2 m from the camera path (no
  frame-filling sticks).
RC16 **Look: the canopy never glows; under-deck = grey office ceiling** (visual look 4). [canopy lights + director grade] LED panels
  and the fascia band visibly emissive with bloom; underside the brightest warm region; night recipe (COMMON §12) per beat; mechanism beats
  mean 0.39-0.47.
RC17 **Storm audio flat (+0.8 dB) and the hierarchy inverted; never re-synced** (audio #2, #3). [sound] Storm bed +6-8 dB from
  "Hurricanes" with ducking under the voice; column groan/buckle at the director's measured bend frame as the loudest storm transient;
  delete cues for events not visible (fascia slap/flaps, any off-screen pipe hits); re-sync to director v2 events.json; coordinator runs
  final_sync on the final render.
RC18 **Captions: trailing commas; 1.5 s holds** (audio #7). [captions] No trailing punctuation; cap card length ~1.1 s (split long cards
  by word); rebuild from VO v2.
RC19 **Rewind reads as a hard cut with a floating nozzle** (motion #10). [director] Rewind language: a fast reverse speed-ramp (storm and
  bend un-happen) into the wide (RC1), then the push down to the driver's nozzle; no frame where the nozzle hangs alone.
RC20 **Camera grazes the car/passes through rain near the lens; near-black whip frames** (motion #11, #12). [director] Clearance >= 0.3 m
  from every surface except the planned grate dive; whips never pass through black.

## Owners and order
1. In parallel now: canopy v2 (RC6, RC11-14, RC16 lights, gutter/leader), fx v2 (RC3 drop, RC4, RC8, RC10 flow, RC12 leak/drip, RC15),
   world v2 (RC8 pipe interior, RC9; terrain-in-pipe-mouth already fixed 2:24a), captions v2 (RC18), coordinator: driver asset (RC2).
2. Director v2 starts now on camera/keys with the v1 components and re-runs build_director.py as each component v2 lands DONE.
   Animatic (local, shadows off) -> gates -> preview cut to user -> cloud 720p preview with shadows (~16-25 cr) -> preview2 judges.
3. Sound v2 (RC17) on director v2's events.json.
Credits: 274.46 at 2:28a. Driver 38 cr. Cloud preview ~20 cr, final ~130 cr.
