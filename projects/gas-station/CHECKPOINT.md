# gas-station CHECKPOINT (append-only log at bottom)

| # | phase | status |
|---|---|---|
| 0 | setup | DONE |
| 1 | topic + novelty | DONE: canopy, CLEAR |
| 2 | facts + refs | facts DONE, refs RUNNING |
| 3 | script | DONE v3 (judge_v2 + 2 fixes) |
| 4 | voice | DONE vo.wav N=933 |
| 5 | layout + COMMON | DONE |
| 6 | build | DONE (canopy, world, fx, captions, sound); director RUNNING |
| 7-10 | preview..lessons | pending |

## Pre-flight checklist (PLAYBOOK §7)
- [ ] Novelty check passed (topic/NOVELTY.md)
- [ ] Word budget fixed before VO
- [ ] Script: voice f0, you-situation, But flip 5-9 s, ladder, payoff callback, no CTA
- [ ] Reference measured before building
- [ ] Real assets, previewed, still-frame recognition gate
- [ ] One camera, holds >= 1.5 s, focus on spoken noun, pull-back payoff
- [ ] Captions/SFX/bed/loudness/tail
- [ ] Voice measured + locked
- [ ] Animatic gates
- [ ] SFX sync gate on final
- [ ] Preview judges >= 8 before final
- [ ] User gets cut + side-by-side immediately

## Log
- 11:55p 2026-12-10: setup done (ROOT=.context/gas-station). Novelty: Zack "How Gas Stations Work" 8.9M covers tank->pump->meter; auto-stop 88M; mid-grade blending TikTok (millions). Design/safety angles CLEAR (best 24K-307K). Verdict BORDERLINE as phrased -> asked user to pick angle. Note: skill venv yt-dlp 2025.10.14 fails; use .context/tools/ytdlp-venv (2026.12.06), patched copy in ROOT/tools/check_novelty.py.
- 12:03AM 2026-12-11: user picked THE CANOPY. Canopy novelty CLEAR (best 124K). Facts + refs agents launched (agents/facts.md, agents/refs.md).
- 12:06AM 2026-12-11: balance 366.63 cr. BK 'Gas station' asset rejected (box store + slab, 9.7M tris; prev assets/bk/prev_gasstation.png). Dispenser: 2 gpt_image_2_6 images, picked disp_a (red); meshy_v7 3D job 6da49093. Canopy itself = modelled to real dims (simple structure).
- 12:08AM 2026-12-11: cars previewed (assets/bk/prev_cars.png): pick Ford Mustang 2015 (159K tris, 7 MB) over Volvo S90 (669K, 593 MB).
- 12:08AM 2026-12-11: dispenser GLB PASS (assets/dispenser/prev_disp.png). assets/ASSETS.md started.
- 12:12AM 2026-12-11: user asked how we differ from Simply Explained (124K). Audit in topic/NOVELTY.md: theirs = height/light/sign/vapour/self-service; zero stormwater/downspout. Our spine = stormwater + columns.
- 12:13AM 2026-12-11: FACTS.md DONE (12:12a). Core: stormwater cover rule + roof water must not drain on pad + PVC downspout in columns (AAFES H); twist NIST internal-drain columns corroded/failed, Katrina 2 canopies across streets (H). Writing script v1.
- 12:15AM 2026-12-11: voice audition (audio/VOICE.md): ElevenLabs presets all 203-250 wpm; PICK Dylan via seed_audio speech_rate -20 (F0 165 Hz, 161 wpm). Script judge v1 running.
- 12:17AM 2026-12-11: judge_v1 REVISE (length 6, accuracy 5: L6->L7 implied causation). script_v2 written (87 w). Re-judge running.
- 12:19AM 2026-12-11: judge_v2 REVISE (clarity 7, accuracy 7; others 8-9) -> 2 word-level fixes applied = script_v3 FINAL (89 w): 'Katrina and Rita'; world creek->river. LAYOUT fixed. vo.txt written.
- 12:23AM 2026-12-11: USER COST RULES received (asset ladder BK->library->generate; one rigged character + variants; auditions on 1-2 lines only; preview gate; assemble on last render box; partial re-renders; plan credits > top-ups). Dispenser GLB copied to pretoria/assets/library/fuel_dispenser + LIBRARY.md row (re-check row survives the library creation). Note: 5 full-script VO takes were already spent before the rule.
- 12:24AM 2026-12-11: VO LOCKED audio/vo/vo.wav = take3 (seed_audio Dylan rate -5, job 3cb50ffc) tightened 0.18 s: 30.68 s speech, 174 wpm, F0 163 Hz; STT exact. N=933 @30fps; vo.lines.json + vo.words.json written.
- 12:26AM 2026-12-11: COMMON.md (beat table, look, cost rules) + briefs agents/{canopy,world,fx,captions,sound}.md written; 5 build agents LAUNCHED (bg). Peers pretoria-51/podgorica-64 told about local Blender batch. Balance 302.03 cr. Next: refs DONE -> push REFS look/caption spec to agents; builders DONE -> director brief + launch.
- 12:31AM 2026-12-11: REFS.md DONE (12:31a). PRIMARY ref = refs/videos/disneycastle_UgP7_6_i1J4.mp4 (Zack 46M). COMMON §12 updated with measured look (canopy warm-white #efd8c7, warm>=18%). Builders + captions notified.
- 12:32AM 2026-12-11: captions DONE (overlay.mov 933 f, 35 cards, 2.54 w/card, OCR 5/5; proof.jpg LOOKED: size/position overlay the refs' own captions exactly). Pending: band_check on animatic; director to keep canopy underside above ~0.70 H in L2 crane.
- 12:40AM 2026-12-11: sound first pass DONE (12:40a): master.wav 933 f, -9.9 LUFS, TP -1.4, voice +13.1..16.8 dB/line, 41 cues, 22 Epidemic SFX (0 cr). Needs events.json from director, then final_sync.sh after render. Director must use event names in sound/events_planned.json.
- 12:50AM 2026-12-11: ~12:47a all 3 builders hit the weekly usage limit (429); limit reset; RESUMED canopy/world/fx via SendMessage with gate feedback (nozzle readability, x-ray pipe vs rust, outfall framing, sheen realism). Captions+sound already DONE. Cost-rule docs landed (skill commit a0d2819).
- 12:57AM 2026-12-11: WORLD DONE (12:56a): world.blend packed 114 MB, ~3.0M tris; board_v3 LOOKED: grate, pipe, outfall+river (now reads), store OK. Open: d dark (mean .205; rainbow spill/fill must lift), pipe plain, sign pseudo-letters look garbled (director: keep sign soft/out of focus), delete proxy canopy on merge.
- 1:02AM 2026-12-11: FX DONE (1:01a): fx.blend 1.38M tris, 35 simple drivers, no bake; gate_board LOOKED: drop, sheen (now thin swirled film), rain edge, streak, outfall sheen, column water all read. Open: streak looks like a raised ribbon (flatten), outfall dark, rain self-lit.
- 1:02AM 2026-12-11: CANOPY DONE (1:02a): BOARD.png LOOKED: nozzle reads (55% width), pipe clearest in x-ray, rust band, bend 18 deg + deck sag, peel, ghost bay. 1.53M tris. All 3 builders DONE -> launching DIRECTOR (agents/director.md).
- 1:03AM 2026-12-11: DIRECTOR launched (~1:04a). Prepared: agents/judge_{visual,motion,audio}_preview1.md, cloud/{job.tmpl,asm.sh,sbs.sh}, cloud/preview_local.sh (animatic+captions+sound composite, 0 cr). Plan: when director DONE -> local preview cut to user immediately + preview judges, and in parallel a cloud 720p/16spp preview (render.py 67 16, ~16 cr) on 2 L40S.
- 2:22AM 2026-12-11: DIRECTOR DONE (2:18a). Local preview cut (animatic 360p shadows-off + captions + sound, 0 cr) renders/gas-v1-preview.mp4 -> https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/ae5d22b1-4828-4c96-bfd9-364b63e12628.mp4 ; side-by-side renders/side-by-side-v1-preview.mp4 -> https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/2f666b00-07fa-4dc6-b527-086b3dd635de.mp4 . Launching 3 preview judges + world terrain fix.
- 2:24AM 2026-12-11: WORLD v2: terrain faces skipped inside outfall pipe mouth (build_world.py; v1 kept as world/world_v1.blend). Rebuilt OK. Preview judges running.
- 2:30AM 2026-12-11: PREVIEW JUDGES: visual 4/10 REWORK, audio 6.5/10 REWORK (judging/*-preview1.md); motion pending. Balance 274.46. Generating rigged driver (img 0212e1cc-63ae-43e3-9dc9-135cddb325b2 -> image_to_3d rigged+Idle clip 0, job e730ebfb-3a39-4ed7-8299-4018e44bb1ef, 38 cr) for 'you' at the nozzle (BK search: no usable person; LIB only 1910s outfits).
- 2:31AM 2026-12-11: VO v2 (audio judge #6): audio/retime_vo.py merged intra-sentence pauses + 0.42 s beat before 'All to keep'; pauses 12->9, speech 30.63 s, 174 wpm, F0 163, STT exact. Installed in audio/vo/ (v1 in audio/vo_v1/). N stays 933. New line frames in vo.lines.json (shifts 3-12 f).
- 2:34AM 2026-12-11: motion judge 5/10 REWORK. All 3 preview1 judges REWORK (visual 4, motion 5, audio 6.5). Wrote V2_PLAN.md (RC1-RC20). Launched v2 agents: canopy_v2, fx_v2, world_v2, captions_v2, director_v2 (briefs in agents/, shared rules agents/V2_COMMON_HEADER.md). Next: driver GLB -> LIB + assets/ASSETS.md; sound v2 after director events; cloud 720p preview ~5am.
- 2:36AM 2026-12-11: DRIVER rig DONE (job e730ebfb, 38 cr): assets/driver/driver.glb, preview LOOKED OK; copied to LIB generated/driver_hoodie_rig + LIBRARY.md row; notes in assets/ASSETS.md for the director. Sound v2 launched (agents/sound_v2.md).
- 3:23AM 2026-12-11: CANOPY V2 DONE: lift slab, x-ray cut window, rust bloom from joint z1.6, bend folds at joint + 1 m deck sag, glow, gutter/scupper; board canopy/gates_v2/BOARD.png LOOKED (good: x-ray/rust/lift; weak: scupper, ext wide canopy small, car-outside-canopy in roof view, sign glyphs). Notes sent to director.
- 3:50AM 2026-12-11: WORLD V2 DONE 3:50am: natural bank outfall (headwall+pipe end+rocks+reeds), basin/pipe rebuilt, navy sky, FOOD MART sign; 4.90M tris. Board LOOKED. Light changes forwarded to director.
- 1:02AM 2026-12-12: ~3:50am 12-11 the WEEKLY USAGE LIMIT (429) stopped fx v2, director v2, sound v2, captions v2 mid-work (canopy v2 + world v2 had finished). Limit reset 1am 12-12; resuming each agent via SendMessage (their work is saved). AFK addenda (SKILL §0/§3b, PIPELINE phase 9) now applied: autonomous fix loop (stop at SHIP all>=8, 3 rounds after v1, plateau <0.5, or ~600 cr total), decisions logged below, SUMMARY.md at the end.

## Decisions made for you
| when | decision | why | how to reverse |
|---|---|---|---|
| 2:28AM 12-11 | Generated a rigged modern driver (Meshy, 38 cr) | judges: no "you" at the pump; no free BK person; LIB only 1910s outfits | drop the driver from director/build_director.py |
| 2:31AM 12-11 | Re-timed the VO (fewer micro-pauses, 0.42 s beat before the payoff line) instead of a new TTS take (0 cr) | audio judge: choppy read, flat payoff | restore audio/vo_v1/ |
| 2:33AM 12-11 | Dropped the fascia-peel beat (peel kept at 0) | invisible in every judge's view, but carried the loudest storm sound | key CANOPY_CTRL.peel again in camera_plan.py |
| 2:33AM 12-11 | Full v2 rebuild (V2_PLAN.md, RC1-RC20) instead of a cloud render of v1 | all 3 preview judges REWORK (4/5/6.5); a cloud render of v1 would waste ~16-130 cr | n/a |
- 1:17AM 2026-12-12: FX V2 DONE 1:17am: 8 mm hero drop + crown, thin-film sheen, dark pipe water, outfall gush, roof->gutter->scupper->PVC stream, leak, 3-layer rain + rain_clear; 1.53M tris. Board LOOKED; notes forwarded to director (delete v1 FX offsets, key column_water/leak off before f757, drop framing vs red car).
- 2:18AM 2026-12-12: DIRECTOR V2 DONE 2:16am (gas_v2.blend, 7.75M tris, 8 shadow lights). CAPTIONS V2 DONE 2:17am (39 cards, 18/18 flagged cards OCR-exact; risk: L8 splash f902-906 in caption band). v2 animatic cut renders/gas-v2-animatic.mp4 -> https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/ce8cc426-dac6-42d6-b58a-4a35ddf769f3.mp4 ; SBS -> https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/0b1d8f64-8e15-40a8-b013-023468c39c99.mp4 . Balance 235.21. Launched preview2 judges (agents/judge_*_preview2.md). Sound v2 re-sync running.
- 2:20AM 2026-12-12: uploaded v2 scene zip (2 parts, verified); rented L40S B1 e3cd1f60 for a render-cost benchmark (cloud/RUNBOOK.md).
- 2:22AM 2026-12-12: SOUND V2 DONE (storm +6.3/+9.7 LU, buckle loudest at f751, invisible cues deleted, 12/12 within 2 f; voice/bed >= 13 dB all lines). Re-cut renders/gas-v2-animatic-sync.mp4 with the synced master.
- 2:25AM 2026-12-12: BENCHMARK (cloud/RUNBOOK.md): 10 s/frame at 1080p/32 (720p/16 8.3 s: cost is per-frame scene eval, not pixels) -> final ~200 cr, cloud 720p preview ~155 cr. Balance ~231 after bench (4.11 cr). Visual judge preview2: 5/10 REWORK (was 4).
## Decisions made for you (cont.)
| 2:25AM 12-12 | NO cloud 720p preview: judge on the local animatic + shadowed stills; spend the remaining credits on exactly ONE final 1080p render | benchmark: preview ~155 cr, final ~200 cr, balance ~231 | rent boxes and run job.sh 1 933 67 16 p720 |
- 2:29AM 2026-12-12: AUDIO judge preview2 7.3 REWORK (was 6.5). Synced v2 cut https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/a2f12da6-31e3-40d8-947f-0e631996a7cb.mp4 ; SBS (synced) https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/95782e97-0544-4bce-a9be-cd166ad6e173.mp4 . Motion judge pending.
- 2:31AM 2026-12-12: MOTION judge preview2 6 REWORK. Round 1 result (v2): visual 5, motion 6, audio 7.3, mean 6.1 (+0.9 vs v1 5.2) -> continue. Wrote V3_PLAN.md (R1-R13, local only, 0 cr). Launched v3 agents canopy/fx/world/captions/director/sound (agents/*_v3.md, V3_COMMON_HEADER.md).
| 2:31AM 12-12 | v3 grip: curl fingers with a deformer (rig has no finger bones) + rebuild the nozzle procedurally (no free BK nozzle; a Meshy nozzle = 38 cr we can't spare before the ~200 cr final) | judges: hand never grips, nozzle reads as a paddle | generate a nozzle with Meshy (38 cr) and swap NOZZLE |
| 2:31AM 12-12 | No new TTS take (narration scored 7; list-like cadence remains) | credits reserved for the final render | new seed_audio take with merged sentences (~3 cr) + retime |
- 3:04AM 2026-12-12: CANOPY V3 DONE 3:04am (nozzle rebuilt + ref compare, pipe elbow + xray_pit, rust from joint on painted steel, kink 30 deg + corner drop 1.6 m). Board LOOKED; notes to fx (column water path, leak stain over rust, R11) and director.
- 3:09AM 2026-12-12: WORLD V3 DONE 3:08am (camo = bank grass texture, fixed; BK rocks wet stone; glitter lamp reflections; reeds/grass bank; plume lane; 5.0M tris). Framing note to director.
- 3:31AM 2026-12-12: FX V3 DONE 3:31am (rainbow sheen + sheen_size, river plume, deck film, elbow exit, leak_start drips, rain speckle fixed). Board LOOKED; notes to director (sheen size/shoe, scupper from above, plume framing). All v3 components DONE; director integrating.
- 4:55AM 2026-12-12: DIRECTOR V3 DONE 4:52am, CAPTIONS V3 DONE 4:54am (Katrina & Rita label). v3 cut https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/535b4bed-99bf-47af-a8bb-6383c5a0ae8e.mp4 ; SBS https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/a3921ba4-481d-4428-8cc3-7eb02685d032.mp4 (sound = v3 rebalanced, pre-resync). Visual + motion preview3 judges launched; audio judge after sound v3 re-sync.
- 4:58AM 2026-12-12: SOUND V3 DONE 4:58am (L2 bed -32.6, hurricane +5.4..+8.7 LU over L4/L6, duck -8 dB, voice/bed 13.3-16.7, 12/12 within 2 f, -9.9 LUFS). Synced cut renders/gas-v3-animatic-sync.mp4; audio judge preview3 launched.
- 5:01AM 2026-12-12: VISUAL preview3 = 6 (v2 5). Synced v3 uploaded: cut 26218a07-80c6-45f5-a9ff-1ffa8adb978f, side-by-side 47896ac8-98c4-4b3e-9423-c728f49646dd. Waiting motion+audio preview3.
- 5:03AM 2026-12-12: AUDIO preview3 = 7.5 (v2 7.3). Its 'old mix in side-by-side' note = the pre-sync a3921ba4 sbs; synced sbs 47896ac8 already uploaded.
- 5:03AM 2026-12-12: MOTION preview3 = 6 (v2 6). PREVIEW3 MEAN = (6+6+7.5)/3 = 6.5 vs v2 6.1 -> +0.4 < 0.5 = PLATEAU (AFK rule) -> stop the fix loop, freeze gas_v3.blend, single final 1080p cloud render of v3, then final judges + SUMMARY.

| Decision (5:05AM 12-12) | Why | How to reverse |
|---|---|---|
| Stopped the fix loop after v3 (no round 3); final-rendering v3 as-is | AFK rule: preview mean rose only +0.4 (6.1 -> 6.5) = plateau; credits (~231) cover exactly one ~200 cr final | V4_PLAN.md lists the round-3 fixes (est. +0.5-0.7); needs another ~200 cr final render -> buy plan credits (~2c/credit) and run V4_PLAN |
- 5:06AM 2026-12-12: FINAL v3: zip/parts/asm uploaded + verified; job v3 md5 b02b4614; B1 07340c19 rented (measure first). Credits 231.1 before.
- 5:12AM 2026-12-12: B1 MEASURED v3 = 29 s/frame at 1080p/32 (v2 was 10.2) -> full 933 f = ~535 cr > 231 available. B1 STOPPED after frames 1-3 (kept in /workspace/gas_v3/out_final). Profiling locally why v3 is 2.9x heavier.
- 5:29AM 2026-12-12: ROOT CAUSE of 29 s/f: FX_rain_streak + FX_rain_ripple were BLENDED (additive emission over a fully transparent BSDF) -> per-TAA-sample overdraw (+9.4/+5.9 s at f870 local). Fix (director/rain_render_fix.py, C=1): Mix(Transparent,Emission, clamp(S)) + emission max(S,1), DITHERED. Look: f340 same, f700 slightly softer rain (cloud/v3/look/rf1_*.jpg); local 50%/32spp 61-74 s -> 35-40 s. Saved director/gas_v3r.blend (gas_v3.blend untouched).
- 5:31AM 2026-12-12: v3r uploaded (3 parts verified), job md5 435becf4; B1 12c7e8ad launched 1-155 (calibration vs 29 s/f).
- 5:35AM 2026-12-12: v3r cloud bench 6.0 s/f (was 29). 6 boxes launched (B1 1-155, B2 156-311, B3 312-467, B4 468-623, B5 624-779, B6 780-933). Est ~16 min + boot, ~120-140 cr.

| Decision (5:29AM 12-12) | Why | How to reverse |
|---|---|---|
| Final renders gas_v3r.blend = v3 + rain streak/ripple shaders switched from BLENDED to DITHERED-with-opacity (director/rain_render_fix.py) | v3 as-is measured 29 s/frame on the cloud = ~535 cr for the film (only ~225 left); fix = 6 s/frame, f340 identical, f700 rain slightly softer/hazier (cloud/v3/look/rf1_*.jpg) | render gas_v3.blend instead (cloud/v3/ zip+job ready; ~535 cr) |
- 5:52AM 2026-12-12: ALL 6 render boxes JOB_DONE + STOPPED (B1 22.2, B2 22.34, B3 19.5, B4 19.99, B5 19.99, B6 20.13 = 124.15 cr; + v3 B1 5.9). B2 (last box) saw only 245/933 frames: /workspace did NOT sync from other boxes within 2+ min -> stopped it; renting fresh box A1 for assembly (files persist to new boxes).
- 6:04AM 2026-12-12: FINAL ASSEMBLED on fresh box A1 668827a2 (11.42 cr, STOPPED). 933 f, 1080x1920, 31.1 s. final_sync gate PASS (12/12 impacts within 2 f); re-muxed with the re-synced master at -1 dB (I -10.9 LUFS, peak -1.8). FINAL renders/gas-v3-final.mp4 -> https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/28cc17f1-415f-4573-956c-3961a4bbb176.mp4 ; SBS renders/side-by-side-v3-final.mp4 -> https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/e8dea84f-335a-4b5a-b0f1-116a0756f6df.mp4 . Final-phase credits 141.47 (v3 B1 5.9 + 6 boxes 124.15 + asm 11.42). Balance 89.63 (start 366.63 -> 277.0 spent total). Launching final judges.
- 6:08AM 2026-12-12: VISUAL final = 6 REWORK (render fidelity 7; new: roof cylinder shadow 15.2-15.9 s, blocky storm-pipe walls 12.9 s, fuel flap open/closed continuity, heavy blur in dives). Added to V4_PLAN.
- 6:08AM 2026-12-12: AUDIO final = 7.5 REWORK (mix/sfx/sync/captions 8; narration 7; word-to-picture 6). Waiting motion final.
- 6:12AM 2026-12-12: MOTION final = 6 REWORK. FINAL SCORES 6/6/7.5 (mean 6.5). Loop stopped (plateau). SUMMARY.md written; lessons 3d written to skill PLAYBOOK + repo docs/PLAYBOOK.md, CLOUD.md gotchas, NOVELTY made-by-us. All boxes stopped. DONE.

## Storyboard loop (user request 2026-12-13, 11:42am)
- User: the first storyboard didn't match V3 and "we wouldn't have caught it without a V3". Built a BLIND storyboard judge
  (skill templates/agents/storyboard_judge.md): sees only script + storyboard/CAST.md + board screenshot, no renders.
- r0 (old diagram board): 4/10 REWORK, named the same faults the user saw vs V3. r1 (camera views): 5/10 REWORK
  (no roof edge when raining, no night, middle panels still diagrams, drop too small). r2: night, roof edge, macro, a/b split.
- r2: 6/10 REWORK (no driver, L4 overstuffed). r3 (11 panels, driver, pipe flight): 6.5/10 REWORK = plateau, stopped.
  Remaining faults are script gaps (underground camera path, x-ray rule, hero column marker): same beats V3's judges failed.
  Published r3 page with V3 frames beside each sketch (artifact 15a85bd0). Skill: storyboard_judge.md, PIPELINE Phase 3,
  PLAYBOOK lesson 47, examples/storyboard_gas/, short-review template v3. 11:46am
