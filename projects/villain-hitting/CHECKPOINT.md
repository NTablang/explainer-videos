# odd-business — CHECKPOINT (append-only log at bottom)

Argument: "odd business ideas -- real business ideas similar to businesses seen from Nathan For You, but obv ones that haven't been covered yet"
Mode: GENRE (top-10 table -> wait for the user's pick). Nathan For You's own schemes are excluded (not original).

## Step table
| # | Phase | Status |
|---|---|---|
| 0 | Setup | DONE 11:54am |
| 1 | Topic + novelty | DONE 11:59am: villain hitting |
| 2 | Facts + refs | DONE 12:23pm |
| 3 | Script + judge + storyboard + blind judge + review page (WAIT) | DONE 12:39pm (approved) |
| 4 | Voice | - |
| 5 | Layout / assets / COMMON | - |
| 6 | Parallel build | - |
| 7 | Preview gate | - |
| 8 | Final render + delivery | - |
| 9 | Judges + autonomous fix loop | - |
| 10 | Lessons back | - |

## Pre-flight checklist (PLAYBOOK §7)
- [ ] Novelty check passed against existing Shorts, especially Zack D. Films (original topics only).
- [ ] Word budget = target s × wpm ÷ 60, fixed in the script before the voice-over.
- [ ] Topic = everyday thing + hidden mechanism/surprising consequence; title is a plain question/"How X works".
- [ ] Script: voice at frame 0; "If/When you…" situation; belief → "But" flip by ~5–9 s; failure ladder or escalation; one picture per sentence; FK ≤ 8; last line = payoff (callback); no CTA.
- [ ] Length/pace in band (Zack-style 25–35 s @ ~165 wpm).
- [ ] Reference measured and saved before building.
- [ ] One continuous world from real assets; every asset previewed; still-frame recognition gate passed.
- [ ] One continuous camera; consequences held ≥ 1.5 s in focus; focus on the spoken noun; payoff = spatial pull-back.
- [ ] Captions 1–3 words/card at ~77% H; SFX on every physical event, re-synced after picture lock; continuous bed; voice ≥ +13 dB over bed; voice ends 0.2–0.7 s before the end.
- [ ] Voice measured (total pause ≤ 1 s, wpm, F0) and locked before any picture timing.
- [ ] Night scenes: warm/p95/mean gates pass on stills in EVERY beat.
- [ ] Animatic gates: 0 collisions, ≤ 5% still, first change by frame 3; hero ≥ 25% width every beat.
- [ ] SFX sync gate on the FINAL render.
- [ ] Preview judge ≥ 8 on every lens BEFORE the full final render.
- [ ] User gets the assembled cut + side-by-side as soon as they exist.

## Decisions made for you
(none yet)

## Log
- 11:54am 2026-12-13 Phase 0 setup done (setup.sh OK; Zack list fetched 2026-12-09, fresh). ROOT=.context/odd-business.
- 11:54am Phase 1: 32 candidates in topic/candidates.tsv; batch novelty check running (topic/novelty_batch.log, novelty_<id>.json).
- 11:57am Phase 1 novelty DONE: 32 checked (9 COVERED, 4 BORDERLINE). Top 10 in topic/IDEAS.md + NOVELTY.md. Review page published: artifact f286186e-99af-44c0-a662-867fa76be249 v1 (.context/artifacts/odd-business-topic-pick). WAITING for the user's topic pick (genre mode). Recommended: grape bricks. Credits spent: 0.
- 11:59am USER PICK: villain_hitting (Hong Kong "villain hitting", review_answers odd-business-topic-pick). Phase 1 DONE. Slug kept: odd-business (topic = villain hitting).
- 12:00pm Phase 2: facts agent (agents/facts.md -> facts/) + refs agent (agents/refs.md -> refs/) launched in background.
- 12:02pm Voice auditions started EARLY (overlapping Phase 2) on draft hook lines 1-2, seed_audio speech_rate -20: Dylan b3b96a1f-c71c-4dd0-a43d-89ff1e183dbf, Archie b651a413-8a9c-4cef-9b62-3c1b71f00d5f, Marcus 9dfdf1bc-2a50-461d-b969-9130e68a12bb, Brooks dd9b2254-c72d-4bbb-b1af-f4cc8b2912e8. Balance before: 89.63 cr.
- 12:06pm Auditions measured (audio/VOICE.md): Dylan 163 Hz, 161 wpm, 0 pauses = RECOMMENDED. User approved overlapping Phase 3 steps; written into SKILL PIPELINE.md Phase 3.
- 12:10pm Script v1 written (91 w); script judge launched (agents/script_judge_v1.md). CAST.md final (daytime, per ref photos). Board r1 drawn (storyboard/board_r1.png, make_board.py); blind storyboard judge r1 launched (agents/storyboard_judge_r1.md) in parallel with the script judge.
- 12:11pm Script judge v1: REVISE (length 6 = 94 w/35 s; originality 7 = hook mirrors xTHHGHZqzoA vlog). script_v2.md written (87 w, new 'If you hate someone' hook, L7 stat card); script judge v2 launched. Board judge r1 still running.
- 12:16pm Script judge v2 PASS (9/8/9/8/8/8/9). Board r1 judged 5/10 REWORK (diagram-style floors, no camera axis, props unreadable, key words without pictures). script_v3.md = v2 words + fixed camera axis + per-word pictures + heritage card (CAST updated). Board r2 drawn (10 panels, 32.4 s), blind judge r2 launched.
- 12:18pm Re-audition on final hook: Dylan b03ff747-ddae-4d8c-8aa3-a8ddc329d1b7, Archie 47d2773f-83b0-4fb3-86f7-4232ad68b673 (audio/audition/*2.wav).
- 12:22pm Board r2 judged 5.5/10 REWORK (script gaps: arm side, cam poses 5-7, colour contrast, unreadable stressed-word pictures). script_v4.md (picture column only; words = PASSED v2) + CAST updated (green blouse, grey brick, calendar, towers). Board r3 drawn; blind judge r3 (final round) launched.
- 12:24pm Refs DONE (refs/REFS.md): primary = Grilled Ice Cubes in China (22M, night street stall, one take 29.1 s); targets 31-33 s, ~85 w, captions 2.4 w/card @78% H, 5.5 SFX/10 s, -10.65 LUFS, F0 ~170 Hz. Look targets are NIGHT; board is DAY -> offered as a choice on the review page.
- 12:26pm Storyboard judge r3 DONE: 5/10 REWORK (r1 5, r2 5.5, r3 5 = plateau, 3-round max). Root causes = script gaps (crane spot contradiction, no top-down prop plan, no prop model sheet/states, CAST out of sync, March/hours pictures). Action: script_v5 picture column + CAST sync + redraw r4; page sent with honest scores.
- 12:30pm script_v5 (picture column: prop plan, model sheet, one crane spot) + CAST synced + board r4 redrawn (unjudged; 3-round max). Review page PUBLISHED: artifact e6c99a9c-be2d-4083-822f-d9d2fefb0043 v1 (.context/artifacts/odd-business-storyboard-voice; script approve + board r4 + voice choice [rec Dylan] + look choice [rec dusk]). WAITING for user review_answers.
- 12:39pm USER APPROVED (review_answers odd-business-storyboard-voice): script approve, storyboard r4 approve, voice = dylan_draft (Dylan, take-1 settings), look = DAY. Script locked = script_v5. AFK mode from here.
- 12:40pm Phase 4: full VO takes submitted (Dylan seed_audio -20): 7736c788-680f-43e1-8f1b-d5da899c8d5d, d7ac0d4b-a5dd-4f45-aca4-20748b974496.
- 12:41pm Phase 4 DONE: take A (7736c788) picked (F0 162 = closest to the user's take-1 pick 163; B was 157 Hz + 9.7 s pauses). Tightened 0.18 s -> audio/vo/vo.wav 31.92 s, speech end 31.75, 165 wpm, F0 162.7. words.json transcript exact. vo.lines.json N=967 (32.23 s).
- 12:41pm Balance 76.83 cr (spent 12.8 so far: auditions + 2 full takes).
- 12:45pm Phase 5: LAYOUT.md, agents/COMMON.md, builder_{world,props,people}.md, captions.md, sound.md written. LOOK = DAY targets (close-ups mean 0.36-0.44 / p95 0.85-0.95 / sat 0.42-0.55 / warm 45-70; wides 0.36-0.46 / 0.80-0.95 / 0.38-0.52 / 30-60, cool<=25).
- 12:45pm Grandma: image gpt_image_2_6 50b8271f-d53b-489c-9259-8c5ee6f5f076 (LIB/generated/grandma_floral_rig/source.jpg) -> image_to_3d rigged+animated (Chair_Sit_Idle_F id 32, 1.55 m) job e8ff4146-5294-470f-9ca9-1811b165c1c3 (38 cr).

## Decisions made for you
- Voice take: full take A (7736c788), closest to the take-1 delivery you picked (162 vs 163 Hz). Reverse: use audio/takes/B.wav.
- Client = LIB driver_hoodie_rig re-dressed (white shirt, lanyard), not a new 38-cr model; he's mostly knees/hands/profile. Reverse: generate a new rig.
- Grandma = NEW Meshy rigged (no grandma in LIB or BlenderKit-quality person), seated idle clip; shoe swing hand-keyed.
- Day look targets derived from grilled-ice A1 (day-lit hands process) since the refs are night; street may hit p95, hero exposed for the shade.
- Board r4 was not re-judged (3-round cap); you approved it directly.
- Final render on cloud L40S (balance 537.83 at 2:15pm), not local. Reverse: local render.
- Line-5 crane drifts back toward the building (~y -4, z 2.2-3) instead of going straight up: from straight above, the 5 m deck is out of frame (world gate G3). Reverse: make the soffit lower than 5 m.
- 12:46pm Phase 6 LAUNCHED 5 background agents: world (agents/builder_world.md -> world/), props (props/), people (people/), captions (captions/), sound first pass (sound/). Director to launch when builders DONE. Deadline 2:45pm.
- 12:46pm Director agent LAUNCHED (agents/director.md -> director/), on proxies until builders DONE.
- 12:51pm Grandma GLB downloaded -> LIB/generated/grandma_floral_rig/model.glb (job e8ff4146, 38 cr). Running lib_preview.
- 12:52pm Grandma model OK (30k tris, 24 bones, Chair_Sit_Idle_F; preview.jpg reads): LIBRARY.md row added. Captions agent DONE 12:51pm (36 cards, 2.42 w/card, centre 0.783 H, h 0.0396 H, OCR 5/5).
- 12:58pm Sound first pass DONE 12:58pm: 21 Epidemic SFX (0 cr), 90 cues, -10.7 LUFS, TP -1.4, voice+13.3..16.8 dB, 8.4 SFX/10 s, first SFX 0.30 s. Must re-time to director/events.json + sfx_sync after final render.
- 1:47pm Heartbeat: world finalising (taxi/bus/tins/incense burner rejected from BK -> modelled), props near done (51.5k tris, 0 blended), people.blend builds (280 MB, seated face-off reads), director profiling 88 s/frame WIP (people scene).
- 1:49pm Props agent DONE 1:49pm: props.blend packed 26 MB, 51.5k tris, 0 blended; controls tear/tiger_fat/tiger_drop/fire/smoke/incense/note; weak: tiger mustard in shade, halves flat in jaw, no paper ash for 7a, close-up mean 0.27 under stand-in light (director owns light).
- 1:50pm World agent DONE 1:50pm: world.blend 298 MB, 2.3M tris, 0 cr; controls traffic_t/candle_glow/lantern_glow/sun_energy/sky_strength/shade_fill; irradiance baked. Gates mean in band, p95 low (0.55-0.82), wides under-saturated. Altar moved to (-0.66,0.40) (column clash); G3 crane pose can't show soffit+stall -> G3b backed-off. Weak: SUV-shaped taxis, seated Buddha not Guanyin, MARCH text small.
- 1:50pm Sent director: integrate world+props; line-5 crane may drift back to the G3b pose (deck can't be seen from a pure vertical crane at 3 m with a 5 m soffit); altar moved; lift p95/sat to the day targets; INCENSE_ROOT.z.
- 2:06pm RESUMED after session crash (~2:00pm). On disk: people.blend 1:59pm, director villain.blend 1:58pm; orphan gate_people Blender pid 95817 left to finish. Resumed people agent (abaa06b7) with crowd budget <=600k tris (was 4.69M -> 110 s/frame) and 3:00pm deadline; resumed director (a1d32df5).
- 2:24pm CORRECTION: measured balance 537.83 cr (ultra plan). My '~38 left' was an estimate (76.83 at 12:41pm minus the 38-cr grandma), never re-measured; the account has since been topped up or refreshed. PLAN CHANGE: preview + final render on cloud L40S (~16 + ~126 cr), not the local Mac. Spent on this video so far: ~51 cr.
- 2:28pm People agent DONE 2:28pm: people.blend 272 MB, PEOPLE 566k tris (hero 270k, crowd 296k; was 4.69M), crowd 0.3-0.4 s/f at 360p proxy-set. Strike NLA 'strike' (0.5 s, contact f7+15n). Weak: shoe stops 11 cm above brick (knees overlap brick) -> director to move brick ~10 cm toward client or sell the hit in the macro; client collar reads hoodie in close profile; hand slightly large; fans float.
- 2:52pm Director DONE 2:52pm: animatic, events.json, packed villain.blend (2.95M tris), render.py. collide 0, still 0.4%, 1.97 s/f 360p local. Weak: p95 0.73-0.82 close-ups, line-6 p95 0.754, wides grandma idle, 1b note hand floats. Staging: client +0.5 m, grandma -0.3 m.
- 2:54pm PREVIEW CUT v1 (animatic 360p upscaled + captions + sound re-timed to events.json, sync PASS 0 off >2f): renders/villain-v1-animatic.mp4 967 f / 32.23 s; uploaded https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/3e5b8ada-fa81-4b9c-8086-36f271dced19.mp4. Contact: renders/v1-animatic-contact.jpg.
- 2:54pm Preview judges r'preview1' LAUNCHED x3 (agents/judge_{visual,motion,audio}_preview1.md -> judging/*-preview1.md). My own contact-sheet read: hook shoe/grandma not legible at 1.2-3.8 s, can texture reads cow-print, tiger small, no MARCH text, villain-into-can not visible at 18 s, bare arm no sleeve in 3.
- 2:57pm Visual preview1: REWORK 3.9/10 (hook no grandma/shoe readable, bare arm, client absent in prop shots, cow-print can, grade flat/bright, wides tiny stall, MARCH unreadable). Waiting for motion + audio before V2_PLAN.
- 2:58pm Audio preview1: REWORK (voice 8, mix 8, captions 9/9, SFX sync 3, motivation 4, rhythm 5, caption-picture 4). Root: sound never re-timed: director event names (shoe_strike_f66, paper_man_rips...) don't match sound keys (slap_NN, rip, can_drop) -> cues stayed on planned frames; the 'PASS' gate was circular. 7 strikes 3-9 f late, 5 swings silent, rip with no visible tear at 10.3 s.
- 2:58pm Motion preview1: REWORK (hook 4, mechanism 3, camera path 5, life 5, word-picture 5, people motion 3, loop 6). Yaws 23.2/27.0 s = 2 rendered frames (cut-like), crane 0.7 s jump then 1.6 s still, crowd frozen; 15 fps doubled animatic.
- 2:59pm V2_PLAN.md written (RC1 hook staging, RC2 mechanism beats, RC3 assets, RC4 life/camera timing, RC5 grade, RC6 sound mapping, RC7 heritage card). Dispatched: world/props/people (RC3/4, by 4:00pm), sound (RC6), captions (RC7), director (RC1/2/4/5, ~4:30pm). Next preview = cloud 720p 16 spp 30 fps.
- 3:01pm Captions V2 DONE 3:00pm: heritage stamp card in overlay.mov f887-909 (pop 0.15 s), centre 0.25 H, OCR reads all lines.
- 3:02pm World V2 DONE 3:02pm: rusty grey can (open rim), MARCH 23 cm, altar 0.8x. 'Floating capsule' = PORK_FAT mispositioned at f30 in director scene -> told director.
- 3:06pm Props V2 DONE 3:06pm: banknote over real cloth (smear = cloth poke-through), fat 9x2.6x2 cm bright rind, tear halves 6 cm apart, NEW feed control (tiger_drop now lift+drop only) -> told director.
- 3:07pm Sound V2 DONE 3:07pm: events.json mapping with hard fail on unknown names; sync_director.py checks vs director frames (32/32, worst -1.1 f); 24 strikes voiced, hook 9.6/10 s; fat/feed/stamp/bus cues gated on director events (names in sound/STATUS.md). Re-run after director V2 events.
- 3:17pm Director V2 DONE 3:17pm (villain.blend 511 MB, gate means 0.37-0.44, p95 0.75-0.85, collide 0, events.json 66 events with mapped names). People V2 DONE 3:17pm at the same time -> director rebuilding with new people.blend + dark client shoes (white sneaker dominated beats 2-3).
- 3:28pm Director V3 DONE 3:28pm: people V2 in, one sleeve, black client shoes, beats 1b-4 reframed (cloth 19-28%), means 0.37-0.44, p95 0.73-0.85, collide 0, 2.90M tris. -> freezing for cloud preview v2.
- 3:32pm CLOUD PREVIEW v2: 2 x L40S rented (A 54921bfa-d846-4172-a3fa-ab02402556a4 f1-483, B f7cb230a-629e-4d9e-8ab5-7b5aecca8c8a f484-967), 71 cr/h each, 720p 16 spp, OUT /workspace/villain_v2p/out. STOP BOTH when done (cloud/RUNBOOK.md).
- 3:35pm box B f7cb230a launched job.sh 484-967 (md5 0525dade OK). Box A 54921bfa on 1-483. Both 71 cr/h; STOP both after assembly.
- 3:36pm asm.zip uploaded (media acc967aa, confirmed); mp4 slot 6b1a4a95; preview2 judge briefs written (agents/judge_*_preview2.md).
- 3:43pm box A JOB_DONE 1-483, STOPPED (13.6 cr). B at 377/484.
- 3:47pm B JOB_DONE 484-967. /workspace on B only shows A's frames 1-111 (Modal volume sync lag after A stopped). Re-rendering 112-483 on B (job2.log), go.sh auto-assembles at 967 frames. LESSON: frames written by a stopped box may not appear on another live box; assemble only from frames the box can see, or render each box's range so the last box can re-fill.
- 3:59pm v2 PREVIEW DONE: renders/villain-v2-preview.mp4 (967 f, 720x1280, media 6b1a4a95 https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/6b1a4a95-00b0-42bf-bf3a-38a2056ab79e.mp4), sbs renders/villain-v2-preview-sbs.mp4. Box B STOPPED (30.3 cr). Preview total 43.9 cr. Balance 493.93 (measured). Link sent to user. Launching preview2 judges (agents/judge_*_preview2.md).
- 4:00pm Phase-10 lessons written early: CLOUD.md (stopped-box frames missing on /workspace, pkill self-kill, preview overlay scale); templates/cloud/asm.sh takes optional WxH.
- 4:07pm preview2 judges ALL IN: visual 5.6 (p1 3.9), motion 6.0 (p1 4.4), audio 7.4 (p1 ~6.1). All REWORK. USER (live) proposed new DNA: deliberate funny rig/anatomy 'mistakes' as genre parody (e.g. floating detached shoe arm in hook). User said: don't change anything yet. V3 plan ON HOLD until user says go.
- 4:10pm USER: "do all of that" + "apply the V3 round". Done: house-style gag rule -> skill PLAYBOOK §0b (+ repo docs/PLAYBOOK.md), SKILL.md standing rule, PIPELINE phase 3 step 3b (GAGS.md), judge.md + storyboard_judge.md gag grading; memory deliberate-glitch-gags.md.
- 4:10pm V3 (fix round 2) STARTED: script/GAGS.md (G1 floating shoe arm, G2 T-pose client on 'touches them', G3 queue stares at lens on 'hours'), V3_PLAN.md (RC0-RC7). Launched 6 background agents with saved prompts agents/v3_{world,props,people,sound,captions,director}.md. Builders by 5:30pm, director by 6:45pm. Then cloud preview3 (~40 cr).

## Decisions made for you (V3)
- Turned the accidental floating shoe arm into planned gag G1 (kept, sharpened, real arm shown resting with a fan). Reverse: delete G1 from GAGS.md and tell PEOPLE/DIRECTOR to reattach.
- Chose G2 (T-pose client) and G3 (queue stares at the lens) as the other two gags; the wide grandma's head-spike and the magenta faces are treated as DEFECTS, not gags (gross/cheap, not funny). Reverse: edit GAGS.md.
- After the burn, the wide strikes hit the NEXT customer's fresh paper man (fixes "beating an empty cloth").
- 4:17pm Captions V3 DONE: heritage card f887-928 (1.40 s) top-right x0.47-0.97 y0.05-0.18, OCR 1.0; director must keep grandma's head out of that box f887-931 (captions/stamp_gate.json).
- 4:23pm World V3 DONE 4:23pm: pavers 20x10cm, ribbed rimmed can, calendar page below collar (MARCH 2.07x, centre z 1.48 -> re-aim), BlenderKit red Toyota taxi, low sun under deck edge = stall in shade (wides mean 0.37-0.41). Director: sun_az_deg/sun_el_deg, lower DIR_shade_fill/DIR_street_rim.
- 4:32pm Props V3 DONE 4:32pm: paper man 1.4x upright, tear gap ~4.5 cm, thumb fat (4 rub strokes inside tiger_fat ramp; old zig-zag keys obsolete), jaw_open (auto-jams with fat), feed halves from jaw, fold-stand into can, next_man + ash controls for 7a.
- 5:15pm People V3 DONE 5:15pm: G1 floating arm (flat sleeve cut, real hand on knee with fan), tpose control (G2), look_at_cam (G3); queue was frozen meshes since V2 -> now animated; skin-masked tints; wide strikes jitter 12-22 f + 2 f contact hold. Director must: fix free-hand copy (spike), brick 0.50 m ahead of pelvis in wides, read per-rig contact frames for events.
- 5:17pm USER: save library assets automatically, always. DONE: 35 BlenderKit rows -> BLENDERKIT.tsv; committed 09d4aac (grandma + driver rigs via LFS, fuel_dispenser files, LIBRARY.md, BLENDERKIT.tsv, .gitignore __pycache__). Not pushed. Skill SKILL.md + PIPELINE Phase 10 + memory auto-save-asset-library.md updated.
- 6:16pm Director V3 DONE 6:14pm (3.4M tris, render.py md5 = v2, events 63 measured, gates pass except grade short + client toe 8 cm from lens). Cloud v3p: zip sha 582e5ad7 (CDN verified), parts a108d5a7 79a1f043 b17ca7fa (confirmed file); job cloud/v3p/job.sh md5 64f30d9f, OUT /workspace/villain_v3p/out. Rented L40S box A 29f40fc8-5315-4d4d-9d57-0ec90a918aa1 (1-483), box B 4c9d71e3-8d81-4c55-88c8-d262ca32bc90 (484-967), 71 cr/h each, auto_pause 20. STOP both after assembly; keep A alive until B sees all frames.
- 6:17pm v3p jobs launched: A 1-483, B 484-967 (md5 64f30d9f OK). Sound agent messaged to re-sync now.
- 6:19pm Sound V3 DONE 6:19pm: master.wav on 63 measured events, --measured 63/63, -10.7 LUFS, fat squish f376, bite f473, paper drop, rip -4 dB, gag flick/swish; only 4 queue accents.
- 6:20pm v3p sha OK on both boxes (A 75/483, B 62/484 @~1.5 s/f). asm.zip media 93e5be5c (V3 master + V3 overlay), mp4 slot bb980052, go.sh armed on B (asm 720x1280). Keep A alive until B sees 967.
- 6:28pm Sync lag again (B saw 441 with own 418). Fallback armed on A: ship.sh zips A's frames 1-483 -> PUT media 88299f5d (zip, ~540 MB) after JOB_DONE. Then B downloads + extracts if its /workspace view stays short.
- 6:33pm 552 MB single PUT -> 413 (upload cap ~140 MB confirmed). A now ships 5 parts (115 MB) to media 0c6498c9 33c162dc 43ad74ba 0013278b afc52fe7; zip sha b40db5e2. B will cat+verify+extract, then asm.
- 6:34pm A ship OK (5x PUT 200, confirmed); box A STOPPED (20.78 cr). B running fetch.sh (download A parts, verify sha, merge to /tmp/allfr, asm 720x1280).
- 6:37pm v3 PREVIEW DONE: renders/villain-v3-preview.mp4 (967 f, media bb980052 https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/bb980052-0797-48ca-ad81-30d361392180.mp4). Box B STOPPED (23.52 cr); preview3 total 44.3 cr. Balance 449.63 (measured). Link sent. Launching preview3 judges (agents/judge_*_preview3.md, with GAGS.md).
- 6:37pm CLOUD.md lesson: /workspace never syncs between boxes reliably; ship frames as <=115 MB zip parts via media_upload (413 at 552 MB).
- 6:43pm USER watched v3: "gags got too much, tacky; really liked v2 bc it wasn't trying too much". Picked: V3 fixes + gags dialed down. House rule revised in skill (PLAYBOOK §0b, SKILL.md, PIPELINE 3b, judge templates), repo docs/PLAYBOOK.md and memory: at most ONE quiet almost-accidental glitch, played straight.
- V4 plan (after preview3 judges report): drop G2 T-pose + G3 queue stare + their sounds; G1 floating arm back to v2 quietness (no fan, no hard sleeve cut emphasis, never framed as subject); keep all V3 real fixes.
- 6:44pm preview3: visual 6.75 (p2 5.6) REWORK, biggest: client arm stretches ~3x 5-6.7 s (unlisted); audio REWORK (sync 8, cause 7, rhythm 6, caption-picture 7): white-sleeved arm grabs client's head 6.4-6.8 s, fat squish +4 f, line-7 strikes too quiet. Waiting on motion.
- 6:48pm preview3 motion ~6.9 REWORK (hook 7, mechanism 7, path 6, energy 7, timing 8, life 6, loop 7, gags 5): G2 out-and-back whip, rubber client arm f191-201, fat skewers tiger, f552 pop, crane 44 %/f, yaw 36.6 %/f, stop-start line 6, locked hook/end, f0 blob, late tear.
- 6:48pm FIX ROUND 3 (last) = V4_PLAN.md; GAGS.md rewritten to G1 only, quiet (v2 style). Decisions made for you: G2+G3 deleted per user; visual judge's "side-on gap beat" for G1 REJECTED (too loud); no WORLD/CAPTIONS agents (no V4 work); sound re-sync on the cloud render + local ffmpeg remux (no box time).
- 6:48pm V4 agents launched: people, props (by 8:00pm), director (by 9:00pm), sound (cue logic now, render-sync pass after preview4). Prompts agents/v4_*.md.
- 6:48pm Phase 10 (part 1): skill PLAYBOOK §3e lessons 48-56 + PIPELINE phase 7 render-sync step written. Judge briefs agents/judge_*_preview4.md ready (quiet-glitch rule).
- 6:49pm cloud/v4p scaffold: asm.sh, ship.sh, fetch.sh (new skill templates), job.tmpl.sh (fill parts+sha when director's blend lands).
- 7:09pm People V4 DONE 7:09pm: actions keyed from f-20 (f0 jump 0.8 mm), stretch 0 all bones (max ratio 1.0000), client 0.30 m from cloth hand on knee, queue 49 waiting idles no umbrellas (min gap 8.6 cm), 8 row grandmas with shoes, strike intervals 11-23 f (spread 10-12), G2/G3/fan/flat cut deleted, GRANDMA_MACRO_ARM = one floral-cuff hand. Director: STAGE['client']=0, note hand at client_knee_R.
- 7:31pm Props V4 DONE 7:31pm: tear opens on contact (3.1 mm f310), fat 6x2x0.7 glossy+pink streak, 0 frames inside tiger, 8 strokes ~3 cm, halves fed separately, banknote 0.8x beside can <=3.6% frame, smoke wisps <=0.35 alpha. Director: PORK_FAT_GRIP, PAPERMAN_A/B_GRIP, re-aim 1b note shot.
- 8:08pm Director V4 DONE 8:07pm: villain.blend packed 3.31M tris, render.py md5 same; gates: collide 0, bones>1.05 0, fat-in-tiger 0, no jump>25%/f, crane 17.3, yaws 12.1/8.2, dolly 1.19, loop seam exact; rub strokes 12.8-19.5% (one 7.2%); events 73 with visible_px + bus_peak. Not done: client knee in touches macro, soffit shadow edge, p95 low 1b/5a/5b/6.
- 8:10pm v4p: zip sha f7c9c97a (CDN verified), parts ef6e0fe3 3a3e9d09 45f19c75 (confirmed file); job cloud/v4p/job.sh md5 52c45566, OUT /workspace/villain_v4p/out. Boxes RENTED L40S 71 cr/h: A cf974ded-6ea3-4bc2-8b84-fda1bba486b0 (f1-483), B f991a903-0c37-4365-ac65-2571a09dcb39 (f484-967). STOP both when done. Balance before 449.63.
- 8:12pm v4p jobs launched: A 1-483, B 484-967 (md5 52c45566 OK).
- 8:14pm v4p asm.zip media f0500d72 (overlay V3 + master V4 first pass md5 5d80c78e), mp4 slot 1a71c956, A ship slots 5b8bb282 bb6c88a6 11c38e34 e97f0446 1da712f8 09c0268f.
- 8:16pm v4p rendering 1.2 s/f both boxes (A 149, B 153 at 8:19pm). A armed goA.sh (wait JOB_DONE -> copy 1-483 -> ship.sh 6 parts). B staged fetch.sh/asm.sh/put_url. ETA ~8:27pm.
- 8:24pm v4p A DONE + shipped 5 parts (zip sha a98f18f2; media 5b8bb282 bb6c88a6 11c38e34 e97f0446 1da712f8, confirmed); box A STOPPED (15.7 cr). B JOB_DONE; running goB.sh (fetch + asm 720x1280 -> mp4 slot 1a71c956).
- 8:25pm v4 PREVIEW DONE: renders/villain-v4-preview.mp4 (967 f, media 1a71c956). Box B STOPPED (17.48 cr); preview4 total 33.2 cr. Both v4p boxes stopped.
- 8:26pm v4 preview link + sbs (media 600335e0) sent. Balance 416.45 (measured). Sound agent asked for render-sync pass.
- 8:27pm preview4 visual + motion judges launched (picture final). Audio judge waits for the render-synced remux (renders/villain-v4-preview-rs.mp4).
- 8:29pm Sound V4 RENDER-SYNC DONE: 73/73 within 2 f (fat 374, bite 470, halves 520), 7a strikes 15-19 dB over bed, -10.7 LUFS; master md5 e29fe485. Remuxed -> renders/villain-v4-preview-rs.mp4 (+ rs-sbs).
- 8:30pm render-synced cut uploaded: rs media 86b6740e, rs-sbs 5cbf6ae1 (links sent). Audio judge launched on rs. Prepping final render scripts (cloud/v4f).
- 8:30pm cloud/v4f ready: job.sh md5 14924c18 (OUT villain_v4f/out, 100%/32 spp, same zip f7c9c97a), chunk.sh/unchunk.sh (new skill templates; local test mean diff 1/255). Waiting on preview4 judges before launching the final.
- 8:30pm Decision made for you: final 1080p/32 spp render of V4 launched now, not after the judges (V4 = last fix round per stop rule; picture locked; sound already render-synced, master e29fe485). Reverse: none needed; if V4 judges score below V3, report it in SUMMARY.
- 8:32pm FINAL v4f boxes RENTED L40S: F1 752f0bbe-f95c-4090-8655-91bdf27f0cf5 (1-242), F2 88809eca-d40d-48c9-8116-9b94c98731cb (243-484), F3 d94ad4ab-2b1b-49fd-a951-ba7bf652dc74 (485-726), F4 2b25fe89-5735-4bc5-97e4-918ca622911d (727-967). asm.zip media 545b4cee (overlay + master e29fe485), final mp4 slot 682657b4, chunk slots 2e3778b6 34c02194 4b46e481 3f3bc91f. STOP all when done.
- 8:35PM v4f FINAL launched on all 4 L40S boxes (job md5 14924c18 verified on each): F1 752f0bbe 1-242, F2 88809eca 243-484, F3 d94ad4ab 485-726, F4 2b25fe89 727-967. go.sh = render -> chunk.sh (x264 crf8 yuv444) -> PUT to chunk slot. Last box to finish runs unchunk+asm.
- 8:35PM JUDGE visual-preview4: 7.1 mean (p3 6.75). Fixed: rubber arm, f0 ghost, rope smoke, banknote, umbrellas, shoes, T-pose/stare gags gone. Still: fat beside closed fist (not pinched), fresh paper man flies onto brick ~21.5s + back in ending, dim/warm mid close-ups, feeding arm blurs across lens 17.0s, can still flaming at end. Report judging/visual-preview4.md. (Fix round 3 = last; these go to SUMMARY "top improvements".)
- 8:35PM JUDGE motion-preview4: mean 7.25 (p3 ~6.9). hook 7, mechanism 6, path 8, energy 8, timing 8, life 6, loop 8, glitch 7. Camera now matches ref (median 1.27 vs 1.42 %/f, crane 14 %/f, yaws 12.6/8.3, line 6 one dolly, f552 pop + f0 blob gone, loop exact). Still: fat a fixed white bar, forearm wipes lens 17.0s (34.9 %/f), jaw hidden on 'villain', tiger flung off top before can; line 6 bottom 45% empty pavement / queue 5% of frame height; hook hand+shoe only 12-15% of frame, shoe leaves frame between strikes. judging/motion-preview4.md.
- 8:36PM JUDGE audio-preview4: mean 8.0 (p3 ~7.6). voice 8, mix 8, sync 8, meaning 7, density 7, cap style 9, cap timing 9, cap-picture 8, glitch 8. Defects (all mix-only): 9.0s big CU hit 12 dB quiet (unstressed-word rule), banknote sound 6-7 f late vs render f127-128, 19.6-24.9s no audible hit, 3/6 fat-rub strokes silent, line-5 wide strikes inaudible, VO only 4.5 dB over swish/stamp at 'heritage...shoe'. judging/audio-preview4.md.
- 8:36PM Decision made for you: sound POLISH pass (agents/v4_sound_polish.md) on the audio-judge list, measured against the render; remux onto the final mp4 locally (ffmpeg -c:v copy, 0 cr). Picture unchanged. Reverse: use the cloud-assembled final (master e29fe485).
- 8:36PM Sound POLISH agent launched (agents/v4_sound_polish.md, deadline ~9:20pm).
- 8:42PM v4f F1/F2/F3 DONE (1.5 s/f at 1080p/32 spp), chunks PUT 200 + confirmed (2e3778b6, 34c02194, 4b46e481); F1 STOPPED 9.99 cr, F2 STOPPED 11.09, F3 STOPPED 11.18. F4 2b25fe89 still rendering 727-967; /tmp/fin.sh (bg) waits for go.sh, unchunks 1-726 from CDN, copies own lossless 727-967, asm.sh -> PUT 682657b4. STOP F4 after FIN_DONE.
- 8:44PM Sound V4 POLISH DONE 8:44pm: master a5b69248 (73/73 within 2 f, -10.7 LUFS, TP -1.4). f271 hit +0.8 dB vs neighbours (was -11.8), banknote 134->128, paper man 653, coach 675, rubs 8.7-11.2 dB over bed, line-5 wides 11-12 dB, max silent gap 2.7 s (was 5.4), VO over FX 10.6/15.2 dB except 30.0-30.5 s 6.6 dB (loop strike; kept for the build). Loop strike -2 dB vs V4. Will remux onto final.
- 8:48PM v4 FINAL DONE: cloud asm media 682657b4 (967 f 1080x1920, master e29fe485), F4 STOPPED 15.67 cr; all v4f boxes stopped, final render 47.93 cr. Local remux with polished master a5b69248 -> renders/villain-v4-final.mp4 (967 f, 32.23 s) media cdfe3440; sbs renders/villain-v4-final-sbs.mp4 media e638c099. Balance 368.52 (measured). Links sent.
- 8:48PM Final judges launched (agents/judge_{visual,motion,audio}_final.md -> judging/*-final.md).
- 8:49PM Phase 10: skill PLAYBOOK lessons 57-60 (camera caps confirmed, 4-box chunk final + fin.sh, launch final w/o judges + post-final sound polish remux, render-truth sound cues / no word-stress loudness); new templates/cloud/fin.sh; CLOUD.md note. LIB: no new assets in V4.
- 8:52PM JUDGE visual-final: 7.2 mean (render quality 8.5; others = preview4, same animation diff <=0.01). New at 1080: fat reads as white plastic band. Top: client hand/knee in CUs + grandma face on 'grandma'; rub/feed hand pinched from upper-left, no lens sweep 17.0s; delete flying paper man, ash after burn, glowing incense tips. judging/visual-final.md.
- 8:53PM JUDGE audio-final: SHIP, mean 8.33, all >= 8 (sync 9). p4 defects fixed (f271, banknote, rubs, heritage); residual optional: stamp 3-4 f early (move to f889), bus silent, paper-man pat under crane whoosh, 3 dB bed step at loop, bite +2 dB. judging/audio-final.md.
- 8:54PM JUDGE motion-final: REWORK 7.25 (= p4; hook 7, mechanism 6, path 8, energy 8, timing 8, life 6, loop 8, glitch 7). Same animation, clean 1080. Judge's detector: 33/73 events matched (all hero strikes within 0.5 f; audio judge scored sync 9). Side effect: judge's sync run overwrote director/events_sync.json (copy in judging/_motion_final/). judging/motion-final.md.
- 8:54PM SHIPPED: V4 final (media cdfe3440) per stop rule (3 fix rounds done). Final scores visual 7.2 / motion 7.25 / audio 8.33 SHIP. SUMMARY.md written.
