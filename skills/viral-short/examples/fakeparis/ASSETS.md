# ASSETS — fake Paris (1918) asset scout (2026-12-09)

ROOT = .context/fakeparis/assets. Every download is in `dl/<name>/` (the .blend plus a `.blend.json` with id, licence and author).
Every preview is `previews/<name>.png`, rendered with EEVEE at 16 spp and 540x540. To compare several at once, use the contact sheets `previews/_sheet1..5.png` and
`previews/_sheet_views.png` (second angles). Stats are in `previews/stats.jsonl`: tris are counted from the evaluated meshes and dims are in metres.
Search logs: `search/*.txt`, which covers about 190 BlenderKit queries plus `search/sketchfab.txt`. Tools: `tools/` (dl_all.sh, preview.py, preview_all.sh and
sheet.py, all resumable).
Licence key: rf = BlenderKit royalty_free (free asset), cc0 = CC0.

## Chosen (item -> asset)

| item | chosen asset (BlenderKit assetBaseId) | lic | tris | dims (m) | file | preview | recognisable? | issues |
|---|---|---|---|---|---|---|---|---|
| **WWI German bomber (Gotha)** | **NONE free on BlenderKit**. See "Missing" below. Stand-in: Farman III Gnome pioneer biplane `4e3be967` | rf | 2.48M | 10.0 x 11.0 x 3.2 | dl/plane_farman3/ | previews/plane_farman3.png, __front | yes as an "early biplane" with a pilot figure; NOT a Gotha | 1909 pusher trainer, single engine, very light. Wrong scale and role for a twin-engine bomber. 2.5M tris, 220 MB |
| WWI biplane (generic) | same Farman III | | | | | | yes | The other candidates are toys: plane_cartoon is a 1930s-style cartoon fighter, plane_toy_biplane is a wooden toy. Rejected |
| Haussmann apartment block | Old European House `d7b44249` (primary) | rf | 317k | 12.2 x 9.6 x 20.1 | dl/bld_old_european_house/ | previews/bld_old_european_house.png, __front | yes, a 5-storey ornate stone facade | Flat roof with a railing and no mansard. Weathered. Needs a mansard roof cap for a "Paris" read |
| Haussmann (mansard roof) | French Style Apartment Building `cd70b9c2` (secondary) | rf | 270k | 45 x 35 x 56 | dl/bld_french_apartment/ | previews/bld_french_apartment.png, __front | yes, a mansard with dormers and chimney pots | 14 storeys, so far too tall. Cut it down to 5 floors plus the mansard, or use only the roof and top floors. Pink plaster tone |
| Eiffel Tower | Eiffel Tower `5337efa9` | rf | 564k | 124 x 124 x 325 (true scale) | dl/eiffel_b/ | previews/eiffel_b.png | yes, instantly | none. NOTE: "Eiffel Tower 1892" `850a2a21` is a TELEPHONE (Ericsson "Eiffel" phone). REJECTED |
| Seine bridge | Victorian arch bridge `c3741627` | rf | 85k | 16.7 x 5.1 x 8.4 | dl/bridge_victorian_arch/ | previews/bridge_victorian_arch.png, __front | yes, a cast-iron arch with stone piers and a railing (Pont-des-Arts / Pont-de-Bir-Hakeim feel) | Single span. Array or extend it for a Seine crossing. The other candidate, Suspension/arch bridge `5358ddd3`, is a modern white bowstring (382 MB, 1M tris). REJECTED |
| Street lamp (Paris) | Vintage Victorian Street Lamp 004 `817afea1` | rf | 55k | 0.8 x 1.4 x 4.0 | dl/lamp_victorian_004/ | previews/lamp_victorian_004.png | yes, an ornate cast-iron post with a globe | none. Alternatives: lamp_victorian_002 `900e0ca6` (twin lanterns, but it has street-sign blades), lamp_gas_on `5847251a` (green post, 35k), lamp_swan_neck `e53a6360` (green, reads more modern) |
| Light bulbs (fake-city lights) | E27 ST64 Squirrel Cage Lamp `3ff27468` | cc0 | 43k | 0.06 x 0.14 | dl/bulb_squirrel_cage/ | previews/bulb_squirrel_cage.png | yes, an Edison filament bulb | Too dense to instance by the hundreds. For the wide shots use emissive points and this bulb for the macro shot. Alternatives: bulb_01 `ea58e2ba` (cc0, 4k tris, classic pear shape: best for instancing), bulb_edison `1ce9d15c` |
| Railway station (Gare de l'Est-like) | **build**. Facade piece: StCharles Facade `246843d1` | rf | 74k | 22.6 x 1.0 x 7.1 | dl/bld_stcharles_facade/ | previews/bld_stcharles_facade.png | partly, an arched arcade frontage | No station on BlenderKit. Arched hangar `16ce132d` is a Quonset hut and reads as military. REJECTED as a train shed |
| Factory (sawtooth / glass roof) | Old Factory `c53cc966` | cc0 | 436k | 31 x 9.9 x 12.2 | dl/factory_old/ | previews/factory_old.png | yes, an industrial block with steel windows | 1930s concrete look and a flat roof, with NO sawtooth. Sawtooth glass roofs must be built (simple extruded profile). factory_industrial_small `d9ffe965` is really a shopfront facade (2.9 m wide). Modular Factory Facade `629a4a69` failed to download (OverflowError) |
| Steam locomotive | Steam Locomotive `469880dd` (continental 2-8-x with tender) | cc0 | 3.2M | 15.1 x 3.4 x 5.0 | dl/loco_steam_generic/ | previews/loco_steam_generic.png | yes | Heavy at 3.2M tris, so decimate. Long axis is X. Plain black. Alternatives: NER Y7 `61bfb8a0` (1888 tank engine, 296k, clean period look) and LBSC E2 `91f76055` (1913, 574k). Both are British liveries (N.E.R./LBSC lettering) |
| Carriages | **build** | | | | | | | None suitable on BlenderKit. Suspended Train Coach `712951a3` is a modern blue monorail car. REJECTED |
| Railway tracks | Train Tracks `aacc8a2b` | rf | 153k | 12.2 x 3.9 | dl/track_train_tracks/ | previews/track_train_tracks.png | yes, rails on wooden sleepers | Straight 12 m piece, so array or curve-deform it. Scan close-up: Rail `448cb1f1` (cc0, 1.4 m scanned section, 129 MB) |
| Countryside / fields | Poplar `c4552e7f` + Split Rail Fence `dca9bba9` + Dry Straw Bale `ce80e2da`; ground **build** (flat field plane) | rf | poplar 4.8M | poplar 20 m tall | dl/tree_poplar/, dl/fence_split_rail/, dl/straw_bale/ | previews/… | poplar: yes, the classic French roadside tree | Poplar has 4.8M tris (171 MB), so instance or decimate it. The straw bale is a modern square bale. Bavarian Landscape `b131dd10` is 3 km of hilly alpine terrain, not flat Île-de-France. REJECTED |
| River (Seine bend) | River Terrain `e0199ee8` (optional) or **build** | rf | 2.1M | 4 km x 4 km | dl/river_terrain/ | previews/river_terrain.png | a river channel, yes | Steep, dark and wild. Building a flat water ribbon along a Bézier is probably better for a Seine bend |
| Wooden scaffolding / frames | Wooden Scaffolding Platform `0d034c7e` + Ramp `5e7737e4` | rf | 30k / 28k | ~2 x 4.5 x 3.4 | dl/scaffold_platform/, dl/scaffold_ramp/ | previews/… | yes, lashed log scaffolds | Rustic rope-lashed poles. For the large decoy "station" or "factory" frames, building sawn-timber frames is more accurate |
| Canvas sheets | Cloth Tent Wooden Frame `a89536dd` | rf | 47k | 2.7 x 4.0 x 2.3 | dl/tent_cloth_frame/ | previews/tent_cloth_frame.png | yes, canvas over a timber frame | Small. Re-use its canvas material on built cloth-sim sheets. Alternative: tarp_logs `fa5233f3` (dark tarp draped over logs) |
| Searchlight | **build**, or the Sketchfab "Flak Searchlight" | | | | | | | The BlenderKit "Portable Searchlight" `3d46add9` is a hand-held lantern 26 cm long. REJECTED. Industrial Light `978112a1` is a modern tripod work light. REJECTED |
| WWI anti-aircraft gun | **missing**. Sketchfab "France M1897 75mm Cannon" (CC-BY) is the real French AA basis | | | | | | | Flak 88 `fa87f2db` is a WW2 German gun on the wrong side. REJECTED. gun_cannon_carriage `34efcbae` is an 1800s cannon. REJECTED. gun_machine `9fb3ae86` is a modern GPMG. REJECTED |
| French soldier / worker | prop: Adrian helmet `d202d3b3` (the real WWI French helmet) | rf | 9k | 0.3 | dl/helmet_adrian/ | previews/helmet_adrian.png | yes | Figures: Lowpoly Smoking Man `48868696` (2k tris, untextured grey jacket and trousers) is OK as a stylised worker in long shots. man_farmer (modern blue overalls) and man_lowpoly_09 (bare base mesh) are REJECTED for close-ups |
| Utility/telegraph pole (optional) | Wooden Power Pole `33739a5d` | rf | 77k | 8.4 tall, with wires | dl/utility_pole_wood/ | previews/utility_pole_wood.png | yes | Crossarm reads as slightly modern. Delete the wires |
| Cobblestones (optional) | Cobblestone road II `3d1f28ec` | rf | 6k (displacement) | 24 x 4 | dl/cobblestone_road/ | previews/cobblestone_road.png | flat strip in the preview | 730 MB of textures. Use only for a street close-up |
| Rejected misc | airship `31f86b4f` is a modern advertising blimp with script text, not a Zeppelin. Also rejected: bld_mediterranean, bld_venetian_res, bld_retro_european (chapel), bld_scan_old_brick (shed), bld_unfinished (concrete frame), landscape_bavarian, hangar_arched | | | | | | | |

## Missing -> must be built, or fetched from outside BlenderKit (needs the user)

1. **Gotha bomber.** The most important gap. Free BlenderKit has none. Options, best first:
   - Sketchfab **"Gotha G.V"**: **CC0**, 164k faces, uid `42597c56181b47a4aa8925fe610d4501`. Also **"Gotha G.IV - Stormworks"**: CC-BY, 193k, uid `0a9b169ee31143e7a3640d9b1d48ac7f`. Also "Gotha G.IV (Red Baron Arcade)": CC-BY, 20k, uid `f1a6b4879ab34a589d95258e17c35f45`.
     Sketchfab downloads need a logged-in account or an API token, and there is none on this machine. **The user must download one of them** (glb), or provide a token.
   - The BlenderKit **paid** asset "Gotha Bomber" `79afdd4e-d004-45eb-a2f3-4be632030623` (62k faces) needs a BlenderKit subscription or API key.
   - Same-era alternative: Sketchfab "Handley Page O/400" (CC0, uid `f069f45b396d442db423276a7085da48`). It is British, so it only works as a generic big biplane bomber.
2. **Railway station shed / Gare de l'Est.** Build it: an arched glass-and-iron shed plus the StCharles arcade facade.
3. **Passenger carriages.** Build them as simple period boxes with clerestory roofs. Sketchfab "Railway Carriage" (CC-BY, 11k, uid `327a137b219d4a0b917a31f8aced79b5`) is an option if a token appears.
4. **Sawtooth glass factory roofs.** Build them from an extruded profile with emissive or glass panes.
5. **Searchlight.** Build it (a drum on a yoke plus a volumetric cone), or Sketchfab "Flak Searchlight" (CC-BY, uid `bc6233051f70457a9a13b38c46fc9cb9`).
6. **WWI AA gun.** Sketchfab "France M1897 75mm Cannon" (CC-BY, uid `eb6c4b6b18324e64992615e04b60d2ab`), or build it.
7. **Flat night fields and the Seine ribbon.** Build: a ground plane with a field texture and a water strip along a curve.
8. **Mansard roofs** to put on the Old European House blocks. Kitbash them from the French apartment roof or build them.
9. **Period figures.** Nothing good is free on BlenderKit. Sketchfab "WW1 french robot solider" is stylised (CC-BY, uid `dbaaf294eb104e8c88c6e4a1fb2a2402`). Otherwise use the Adrian helmet on the Smoking Man mesh.
Higgsfield `generate_3d` (image to 3D) is a further paid option for the Gotha or the AA gun. It costs credits and needs the user's OK.
