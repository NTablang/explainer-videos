# LAYOUT CONTRACT (metres, Z up, ground z=0, 1 BU = 1 m, +Y = north). One continuous world: a modern US gas station at
# dusk/night in steady rain. Dimensions from facts/FACTS.md §4 (AAFES standard canopy, H). Draft 12:20a 2026-12-11.

## Forecourt (owner: canopy builder)
- CONCRETE PAD: portland-cement slab 40 x 18 m centred (0,0), top z=0.00 (the rest of the lot is asphalt at z=-0.05, so the pad
  edge reads). Grade break / trench-drain grate along the pad's south edge y=-9.0, x -20..20 (0.3 m wide steel grate).
- CANOPY DECK: 37.0 x 15.0 m out-to-out, centred (0,0). White metal-deck UNDERSIDE at z=4.72 (15'6" clearance). FASCIA band
  1.22 m tall (z 4.72..5.94) all round, brand colour = one bold colour band + thin white LED light bar (NO real brand/logo/text).
  Deck top slopes 2% to an INTERNAL GUTTER that runs just inside the fascia (hidden behind it, z~5.6).
  Underside: flush LED fixtures 0.61 x 0.41 m, ~4.3 m grid (16-26 fixtures), emissive cool white 5000 K, the brightest thing in frame.
- COLUMNS: 8 square steel tubes 0.254 x 0.254 m (10x10 in), wall 6 mm, painted white, at x = -14.6, -4.9, 4.9, 14.6 and
  y = -3.65, +3.65, from z=0.15 (island top) to the deck. Each column is HOLLOW with a 0.10 m PVC DOWNSPOUT inside, which
  must be showable in X-RAY (cutaway/transparent shell) and continues below the slab as a pipe running south under the pad to the
  storm system. Hero column = C2 at (-4.9, -3.65).
- ISLANDS: 8 raised islands 1.2 m (Y) x 3.7 m (X), 0.15 m high, centred on each column, steel-edged, painted to match fascia.
  Two 0.10 m pipe-guard bollards (1.07 m tall, white, yellow reflective band) at each island end.
- DISPENSERS: assets/dispenser/dispenser.glb scaled to 2.2 m tall, one each side of every column at x = column +/- 1.25 m, faces
  toward +/-Y (both lanes). HERO dispenser D2a at (-6.15, -3.65), front facing south (-Y).

## Hero car + fuel drip (owner: canopy builder, animated by director)
- Red Ford Mustang 2015 (assets/bk/Ford_Mustang_Car_2015__*.blend), long axis along X, parked in the south lane: centre
  (-6.4, -5.9, 0), nose toward +X, fuel filler on the island (north) side facing the hero dispenser.
- NOZZLE PROP: a separate modelled nozzle + hose (the GLB's nozzles are baked in): hose from D2a to the filler. Frame 0: nozzle
  leaving the filler; ONE amber fuel drop falls from its spout and lands at DRIP = (-6.1, -4.75, 0.00) on the pad, spreading to a
  0.25 m thin-film RAINBOW SHEEN (iridescent, physically plausible).
- Rain curtain: the canopy edge is at y=-7.5, so the drip is 2.75 m inside the dry zone; rain falls everywhere outside the deck
  footprint (+ ~1 m wind-blown). The fascia edge NEVER drips or overflows: the roof's water is hidden (gutter -> column pipe).

## Lot, street, storm system, river (owner: world builder)
- ASPHALT LOT around the pad (x -30..48, y -14..30), wet, puddles, reflections of the canopy glow.
- STORE: convenience store box x -15..15, y 18..28, z 0..5.5, glass front facing south, warm interior light (~#f0bf99), generic
  "FOOD MART"-style unreadable signage (no brands). Emergency-stop button + sign on the store wall (optional detail).
- STORM INLET: curb-inlet grate at (-4.0, -14.0) at the lot's south edge. The asphalt slopes toward it.
- STORM PIPE: 0.6 m concrete pipe from the inlet sump (-4,-14,-1.5) running EAST under the lot to an OUTFALL headwall at
  (44,-14,-1.0) on the river bank; must be showable in cutaway (ground section) or flown through.
- RIVER: a small river runs north-south at x 44..60 (16 m wide), water z=-1.5, grassy banks, reeds, flowing south; readable as a river at night (reflections of the station glow).
- STREET: 2-lane road y -16..-26 with curbs, wet, 2 streetlights (warm sodium) at y=-15; across the street a grassy lot + low
  building/fence at y -30..-45.
- HURRICANE BEAT (L7): only the HERO column C2 bends at its base and the deck above it sags and tips; fascia panels peel.
  No full fold, no canopy flying (NIST: two-row canopies fared better; judge_v2).
- Sky: navy dusk/night overcast, rain streaks in light; distant tree line; no stars.

## Camera (owner: director)
One continuous camera, no hard cuts. Frame 0 = macro at DRIP looking roughly south (rain curtain + street behind). Ends back at
DRIP (loop). See beat table in agents/COMMON.md once VO is locked.
