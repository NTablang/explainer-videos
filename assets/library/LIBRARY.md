# 3D asset library: reuse before you pay

Keep every reusable generated model here, including usable alternates and models made with open-source tools. GLBs are stored with **Git LFS** (see `/.gitattributes`).

## Find a model

Run from the repository root with Python 3. The catalog reads this table and the measured files directly.

```sh
python3 assets/library/tools/catalog.py search --rigged
python3 assets/library/tools/catalog.py search --rigged woman coat
python3 assets/library/tools/catalog.py search flat cap
python3 assets/library/tools/catalog.py check wife_rig
python3 assets/library/tools/catalog.py check
```

Use `search` alone to list everything. Each search word must match the start of a word in the name, description, rig, clip or first-use notes. `--rigged` selects models with measured bones. Open the returned preview under `assets/library/` and consider a wardrobe change, tint or borrowed animation before commissioning another person. A narrow search can miss a good base rig.

## Save each new model

1. Choose a unique descriptive name. Keep the GLB in `generated/<name>/model.glb` with the source image as `source.jpg`. For a model generated directly from text without an image, write `text-to-3d` in the source column.
2. Generate the preview and measurements. Replace `new_model` with the model's name.

   ```sh
   dir=assets/library/generated/new_model
   zsh skills/viral-short/templates/blender/tools_bl.sh -b -P assets/library/tools/lib_preview.py -- "$dir/model.glb" "$dir"
   ```

3. Add a row below with searchable appearance, clothing, role, scale, rig and clip details, generation method, credits, first project and any limitations. Escape literal pipes as `\|`. Record issues with a model even if it never made the final cut. Keep new job IDs in private production logs. Before public distribution, check provenance and rights for both input and output.
4. Run `check <name>` before using the model, then `check` to catch missing rows, folders and unexpected GLBs across the library. Errors return a nonzero exit code. A Git LFS pointer prints the command to fetch the existing model. The legacy `fuel_dispenser/dispenser.glb` keeps its original path.

The checks cover the GLB container, mesh and embedded data, rig presence against measured bones, basic `stats.json` fields and JPEG markers. Inspect the preview and test the rig in the shot. Confirm LFS tracking separately with `git lfs ls-files`.

## The asset ladder (strict order, for every item in a Short)

1. **Free BlenderKit first.** Search with `bk.py search "<q>"`, preview it (`preview_asset.py`), and keep it if it is recognisable in a sound-off still.
   Assets we already vetted are listed in `blenderkit/BLENDERKIT.tsv` (verdict ok/REJECT, tris, dims, notes). Fetch them with
   `blenderkit/fetch.sh <key>` (or `--ok`). Contact sheets are in `blenderkit/sheets/`. The .blend files are **not** committed
   (licence and size); the ID is enough to re-download.
2. **This library second.** If no free asset passes the still test, [search the catalog](#find-a-model) and check previews of plausible matches. For people, also see "Variants" below. One rigged model gives a whole crowd.
3. **Generate new last.** People (anything seen up close): Higgsfield Meshy rigged, 38 cr. Props and far-background figures:
   open-source Hunyuan3D-2 on a rented L40S (~2 cr each + ~8 cr setup; batch 4+), recipe in the viral-short skill's HIGGSFIELD.md. People: generate **rigged + animated in ONE job** (never static first, then rigged).
   [Save each new model](#save-each-new-model) as soon as it downloads.

Start with free BlenderKit and library assets. Adapt the base sculpt, hands, rig and clothing to the selected look. Test a still and the hardest moving pose. Before commissioning a replacement, save the failed view and explain the limitation in the project’s ASSETS.md.

## Generated models

| name | what | path | tris / tex | imported size → real scale | rig / clips | source | credits | first used |
|---|---|---|---|---|---|---|---|---|
| engineer_1918_rig | 1910s gentleman engineer: bowler hat, long dark overcoat, waistcoat, moustache | generated/engineer_1918_rig/model.glb | 40k / 2048² | rigged to 1.75 m (bbox reads larger because of the rig) | 24-joint humanoid, a-pose; `Armature\|Discuss_While_Moving\|baselayer` | img GPT Image 458daff3 → image_to_3d f825791b | 38 | fake Paris (2026-12) |
| engineer_1918_static | same engineer, static mesh (superseded by the rig; kept for props/background) | generated/engineer_1918_static/model.glb | 60k / 2048² | 1.90 m tall → scale 0.92 for 1.75 m | none | img 458daff3 → meshy_v7 | 38 (sunk) | fake Paris |
| worker_flatcap_rig | 1910s labourer: flat cap, waistcoat, rolled sleeves, boots | generated/worker_flatcap_rig/model.glb | 30k / 2048² | rigged to ~1.76 m | 24-joint; `Armature\|Male_Bend_Over_Pick_Up\|baselayer` | img 58ca77ba → image_to_3d ee483be9 | 38 | fake Paris |
| worker_beret_rig | 1910s electrician: work coat + beret | generated/worker_beret_rig/model.glb | 30k / 2048² | rigged to ~1.78 m | 24-joint; `Armature\|Discuss_While_Moving\|baselayer` | img 23afc160 → image_to_3d 0638acf8 | 38 | fake Paris |
| gotha_bomber | WWI German Gotha G.V twin-engine biplane bomber, grey lozenge camo, iron crosses | generated/gotha_bomber/model.glb | 100k / 2048² | span 1.90 → **scale ×12.5** for the real 23.7 m span | none (spin the props by hand) | ref img → meshy_v7_image_to_3d | 38 | fake Paris |
| fuel_dispenser | modern US multi-product fuel dispenser (gas pump), white/steel, red stripe, yellow/blue/red grade buttons, 2 hoses + nozzles baked in (not separable) | fuel_dispenser/dispenser.glb (80K tris, 10.5 MB; imports 1.073 x 0.664 x 1.903 m -> scale ~1.15 for 2.2 m) | — | — | static, no rig | src img gpt_image_2_6 621b2cfb-51dd-487f-b91b-175e0b6e0924 -> meshy_v7_image_to_3d 6da49093-c271-464f-b014-2ddea8dee135 | 38 | gas-station Short, 2026-12-11 (preview fuel_dispenser/prev_disp.png) |
| driver_hoodie_rig | modern man (30s): dark grey zip hoodie, white tee, blue jeans, white sneakers, short dark hair, stubble | generated/driver_hoodie_rig/model.glb | 30k / 2048² | rigged to 1.78 m (bbox 1.90x2.00x2.71 reads larger because of the rig) | 24-joint humanoid, a-pose; `Armature\|Idle\|baselayer` (clip 0) | img gpt_image_2_6 0212e1cc-63ae-43e3-9dc9-135cddb325b2 → image_to_3d rigged+animated e730ebfb-3a39-4ed7-8299-4018e44bb1ef | 38 (+~1 img) | gas-station Short, 2026-12-11 (driver at the pump) |
| grandma_floral_rig | elderly HK Chinese grandmother: short curly grey hair, green floral short-sleeve blouse, black trousers, black flats | generated/grandma_floral_rig/model.glb | 30k / 2048² | rigged to 1.55 m (bbox 1.90x2.00x2.30 reads larger because of the rig) | 24-joint humanoid, a-pose; `Armature\|Chair_Sit_Idle_F\|baselayer` (seated, hands on knees) | img gpt_image_2_6 50b8271f-d53b-489c-9259-8c5ee6f5f076 → image_to_3d rigged+animated e8ff4146-5294-470f-9ca9-1811b165c1c3 | 38 (+~1 img) | villain-hitting Short, 2026-12-13 |
| klaus_rig | German man (~45): short dark hair, clean-shaven, grey crew-neck sweater, beige chinos, brown leather shoes | generated/klaus_rig/model.glb | 30k / 2048² | rigged to 1.80 m (bbox 1.90x2.00x2.72 reads larger because of the rig) | 24-joint humanoid, a-pose; `Armature\|Idle\|baselayer` (clip 0) | img gpt_image_2_6 2478d009-67bd-4283-ad9a-4b90e2bd584f → image_to_3d rigged+animated 1fac7253-2971-4c94-b6c0-cad223f86d1a | 38 (img 0) | first used: husband-daycare Short 2026-12-13 (Klaus; base for tinted sweater husbands) |
| wife_rig | German woman (~40): brown bob, long camel wool coat (knee length, 4 buttons), dark grey trousers, brown ankle boots; no bag baked in | generated/wife_rig/model.glb | 30k / 2048² | rigged to 1.68 m (bbox 1.90x2.00x2.73 reads larger because of the rig) | 24-joint humanoid, a-pose; `Armature\|Walking_Woman\|baselayer` (clip 1, walk cycle) | img gpt_image_2_6 9311cedc-0e60-461c-8076-23a91984f632 → image_to_3d rigged+animated bd46765d-0be1-4dab-a63c-525a961254d8 | 38 (img 0) | first used: husband-daycare Short 2026-12-13 (the wife). Coat front creases a little at the waist mid-stride; fine at mid distance |
| bianca_rig | young woman (~20): bright red ponytail, plain black tee (no print), black jeans, white sneakers | generated/bianca_rig/model.glb | 30k / 2048² | rigged to 1.65 m (bbox 1.90x2.00x2.64 reads larger because of the rig) | 24-joint humanoid, a-pose; `Armature\|Idle_02\|baselayer` (clip 11, idle with an open-hand gesture) | img gpt_image_2_6 4b303584-26aa-454d-b907-e1cef3dbdf34 → image_to_3d rigged+animated 84b54b7f-8de8-4517-8159-7bcddf2f2c6e | 38 (img 0) | first used: husband-daycare Short 2026-12-13 (Bianca the minder; tee print/lanyard = decals) |
| tourist_boxers_rig | Fictional adult hotel guest, brown moustache, loose red dotted boxer shorts and striped white socks | generated/tourist_boxers_rig/model.glb | 40,080 / 2048² | target 1.78 m, rig bounds 1.902 × 2.000 × 2.707 m | 24 joints, Idle 0 | GPT Image → Meshy via Higgsfield | 39 incl. image | Hotel Ostfriesland, Dec 2026 |

Clips: any rig's clip can drive any other library rig, because all of them share the same 24-joint Meshy skeleton. Higgsfield `animation_actions` lists more
clips; adding one is a new rig job, so prefer authoring simple poses (point, look up, carry) by hand on the existing rig.

## Variants: one character → a crowd (no new generation)

`tools/variants.py` makes N variants of one imported rig inside your scene: a tinted copy of each material (hue/sat/value), ±4% scale, a different or
time-offset animation clip (so nobody moves in lockstep), and optional accessories (e.g. the BlenderKit Adrian helmet) parented to the head bone.
Example: `tools/variants_example.jpg` (5 workers from worker_flatcap_rig). Usage is in the file's docstring. For strong silhouette changes, add accessories,
and mix in a second base rig (e.g. flat cap plus beret) rather than generating a third.

## Rules

- Never commit BlenderKit .blend files or anything from `.env`. GLBs only through LFS (`git lfs ls-files` must list them).
- Keep rows honest: real job ids, real credits, measured tris and dims (from `stats.json`).
- If a library model looked bad in a video, say so in its row, so the next video doesn't reuse it blindly.
