# LAYOUT CONTRACT: villain hitting (metres, Z up, ground z=0, 1 BU = 1 m)
Source of truth for the hero stall: script/script_v5.md header (TOP-DOWN PROP PLAN, MODEL SHEET, CAMERA PATH). Look: DAY (user pick).
Origin = centre of the red cloth. +X = east (frame RIGHT in kerb-facing shots). +Y = north, toward the kerb/street. Line 6 looks WEST (-X).

## World (owner: WORLD builder, ROOT/world/, collection "WORLD", control empty "WORLD_CTRL" at origin)
- Pavement: red-brick paving (photo: facts/ref_images/flyover_stalls_2024.jpg), x -60..+30, y -4.5..+2.5, z 0.
- Building facade (south side): y = -4.5, x -60..+30, z 0..5: shopfronts with roller shutters + signs, dim in the shade.
- Kerb: y = +2.5, height 0.15 m. Steel pedestrian railings at y = +2.35 with gaps every ~10 m. Road y +2.5..+15, 4 lanes.
- Far side of the street: pavement y +15..+18, then buildings/tower blocks y +18..+80 with HK hanging shop signs (bright daylight).
- Flyover deck: soffit underside at z = 5.0 (scaled down from life; LOCKED), deck x -70..+40, y -3.0..+8.0; underside slab with
  cross beams every 4 m; thick edge beam along y = +8.0 (z 5.0..6.5). The deck TOP and parapet are never seen.
- Round concrete columns, diameter 1.4 m, z 0..5, at y = +0.9, x = -1.4, -13.4, -25.4, -37.4, -49.4, +10.6.
  Base 0..2.2 m wrapped in red-and-gold folk-mural panels (ref_images).
- Calendar: big tear-off calendar 0.6 x 0.8 m on the EAST face of the column at x = -13.4 (centre z 1.9): red header "MARCH",
  huge "5", small 驚蟄. Must read at phone size from the line-6 camera.
- Stall row (line 6): red altar cabinets (0.6 w x 0.5 d x 0.9 h, gold characters, candles, 2 ROUND red lanterns above) against
  the facade at y = -4.0, x = -6, -10.5, -15, -19.5, -24, -28.5, -33, -37.5. Each has a seated grandma variant (PEOPLE) in front.
- Hero stall static set: red altar box (0.45 x 0.3 x 0.4 m: white porcelain Guanyin, 3 oranges, 2 red candles lit) at
  (-0.95, +0.35); red cloth 0.9 x 0.6 m at (0, 0); GREY concrete brick 0.20 x 0.10 x 0.06 at (-0.15, +0.05);
  rusty tin can (d 0.12, h 0.18) at (+0.15, +0.20); brass incense pot (d 0.10) at (-0.30, +0.22);
  blue plastic stool (h 0.25) at (-0.55, 0); green plastic stool (h 0.25) at (+0.55, 0).
- Traffic (static or simple keyed paths, owner WORLD; director keys timing): red HK taxis + a double-decker bus on the road,
  y +5..+13, driving along X. Buses on the STREET only, never on the deck.
- Daylight: sun + sky (outside the deck); the director owns the final light balance.

## Hero props (owner: HERO PROPS builder, ROOT/props/, collection "PROPS", control empty "PROPS_CTRL")
Model sheet = script_v5 header. Placed at the hero-stall coordinates above. Exposed controls on PROPS_CTRL:
- `tear` 0..1 (paper man on the brick, flat, face up; splits at the waist into two halves),
- `tiger_fat` 0..1 (fat strip slides into the jaw), `tiger_drop` 0..1 (tiger + halves path from stand at (+0.12,-0.05) into the can),
- `fire` 0..1 (flames + sparks in the can), `smoke` 0..1, `incense` 0..1 (full sticks -> stubs + ash), `note` 0..1 (banknote lay path).
- Shoe: old worn brown leather shoe (BlenderKit first), parented later to the grandma's hand by the director.

## People (owner: PEOPLE builder, ROOT/people/, collection "PEOPLE")
- GRANDMA: NEW Meshy rigged (coordinator generates; LIB/generated/grandma_floral_rig). Seated on the blue stool at (-0.55, 0),
  facing +X. Right arm keyable for the shoe swing (pose library: swing_up / swing_down). Grey hair, green floral blouse.
- CLIENT: LIB driver_hoodie_rig re-dressed: white shirt tint, blue lanyard, dark trousers. Seated on the green stool at (+0.55, 0), facing -X.
- MACRO HAND: a separate high-detail aged right hand + green floral sleeve with finger bones (BlenderKit hand or modelled), used
  for 1a/1b/2-4/7b close-ups (Meshy rigs have no fingers). The client's hand + white cuff for 1b likewise.
- Stall-row grandmas (variants of GRANDMA) + clients; queue of 40+ (variants of client/driver + library rigs) along the kerb
  y +1.6..+2.3, x -4..-45, ~40% SITTING on the kerb with fans, phones, umbrellas.

## Camera (owner: DIRECTOR; script_v5 CAMERA PATH)
- Frame 0 / lines 1-4: around (-0.10, -0.75, 0.40), looking +Y; 2-4 tilt down to a 45 deg oblique from ~0.5 m, slides <= 0.3 m in X.
- Line 5: crane straight UP from that spot to z = 3.0, pitch down ~40 deg (stall lower half; soffit top 35%).
- Line 6: pure yaw 90 deg left at z = 3.0 (looking -X). Line 7: yaw back, descend the same crane to frame 0 (loop to frame 1).
