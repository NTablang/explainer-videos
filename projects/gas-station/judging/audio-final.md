# Judge: AUDIO, CAPTIONS & DELIVERY, FINAL (v3 final render, 31.1 s)
Judged ~6:10am, 2026-12-12. Candidate: `renders/gas-v3-final.mp4` (1080x1920, 30/1 fps, 933 f, h264 + AAC 48 kHz stereo 332 kb/s).
Side-by-side: `renders/side-by-side-v3-final.mp4` (1080x960, AAC 200 kb/s).
Evidence: `judging/audio_final_work/` (all/ = every frame at 360x640; strips/*.jpg; onsets_bed9.txt / onsets_bed5.txt;
events_gate_sync.json; vmb.py; bed.M.raw / final.M.raw; rb/ beat frames; hi/ full-res crops).
Boards I looked at: strips/hook_drop, drop_zoom, splash_zoom, lift_grate_river, gutter_pipe, leak_rust, leak_zoom,
storm_bend, buckle_zoom, label_crop, xray_rewind, pipes_hi, ref_vs_ours_beats (Disney top | ours bottom, matched by beat),
blur_animatic_vs_final, sbs_25s.

## File checks
- Final audio = `sound/master.wav` at −1 dB: residual −35.7 dB at lag 0 (gain-matched). The VO (`audio/vo/vo.wav`, Dec 11 2:31am)
  and `vo.words.json` are unchanged since preview3.
- Bed vs preview3: 17 of the 18 onsets with a >9 dB rise are identical to the frame. The only change is the leak tick: f578 → f576
  (it now lands on the first bead, see below).
- **Side-by-side now carries the final mix**: residual −28.7 dB vs the final mux, at lag 0. The difference is AAC 200k re-encode
  noise; the 19.15–19.30 s leak energy is identical (74.1/66.6 vs 74.1/66.7 dB) and differs from the old animatic mix (69.7).
  FIXED.
- The gate `sfx_sync.py` scored 8/12. All 4 FAILs are false picture-detector times; I checked each by eye:
  - drop_splash "picture 3.133": the contact is at f81 = 2.67 s.
  - rain_hit "12.133": the sheen/rain cut is at f348–350.
  - deck_lift "9.767": the deck moves at f298–304.
  - splash2 "29.567": that frame is the whip; the sheen appears at f894.
  Ignored. Output was written to my work folder only.

## Measured vs reference
| item | final | preview3 | ref (Disney / core-6) | verdict |
|---|---|---|---|---|
| Integrated / LRA / true peak (final AAC mux) | **−10.9 LUFS / 1.3 LU / −1.8 dBTP** | −9.9 / 1.3 / −0.7 | −9.85 / 1.9 | OK. TP headroom FIXED; 1 LU under the core median (no issue on a normalising platform) |
| Silences > 150 ms at −60/−50/−40/−35 dB | 0/0/0/0 | 0 | bed active 94% | OK |
| Bed momentary median per line (LUFS) | L1 −33.0, L2 −32.6, L3 −32.2, L4 −34.7, L5 −32.1, L6 −31.5, **L7 −26.3**, L8 −34.5 | same | — | balanced; storm act loudest |
| Storm (Hurricanes→buckle) vs L4 / L6 | −25.5 vs −34.4 / −31.6 → **+8.9 / +6.1 LU** | +8.7 / +6.1 | — | OK |
| Voice over bed per line (broadband / 200–5k Hz) | 15.9/15.6, 19.8/20.0, 18.8/20.8, 19.0/19.6, 19.4/20.0, 19.0/18.5, **14.7/16.6**, 15.1/16.8 | same | core 15.65, Disney 10.9 | OK, every word clear |
| VO pauses ≥ 80 ms at −40 dB | **15** (2.60 s) | 15 | Disney 6 (1.03 s) | NOT FIXED |
| Bed onsets > 9 dB rise | 18 / 31 s (5.8 per 10 s) | 18 | core 5.38, Disney 7.6 | OK |
| Captions | 39 cards; cards.json unchanged (Dec 11) | same | 2.44 w/card, 0.77 s, 0.768 H | OK: style, size and position match Disney (see board) |
| Fact label | "Hurricanes Katrina & Rita, 2005", 32 px cap, 0.12 H, f660–756, halo, over the cream underside and fascia | same | Disney "4 Feet": large, blue, on the object with a measuring bar | PARTLY |

### SFX vs picture, by eye at true 30 fps (tolerance 2 f; frame = t·30+1)
| event | picture | bed onset | verdict |
|---|---|---|---|
| hook clunk | static hand and nozzle, f1–15. Nothing moves; the nozzle is not in the filler | f3 (−15 dBFS) | sound on nothing (as before) |
| drop lets go | drop hangs at the spout to f42, detached f43–44 | f42 | PASS |
| splash 1 | drop above the ground f80, first sheen f81–82 | f80 | PASS |
| deck lift | underside panels move f298–304 | f301 | PASS |
| rain hits sheen | sheen + rain streak f348–350 | f349 | PASS |
| grate clank | grate first readable f378–380, sharp f382 | f382 | PASS |
| pipe race / river | pipe f386–390, river + plume f392–396 | f387, 393 | PASS |
| whip | f428–434 | f427 | OK (pre-roll) |
| leak tick 1 / 2 | first bead at the collar f576 (clear f578); 2nd drop f585 | f576 / f585 | **PASS** (moved from 578) |
| rust creak | orange first at the frame edge f589–590 (crop); readable at phone size ~f592; clear f597 | f585 ("rust" f586) | −4…−7 f (PARTLY, ~2 f better) |
| storm swell | calm close-up f651–676; slanted rain first in the sky band f678–680 | swell from f659, hit f675 | sound ~0.6 s ahead of the picture |
| buckle | f751 straight; lean starts f752–753; kink f754–755 | f752–753 | **PASS** (cleaner at 30 fps) |
| x-ray creak | slot opens f790–795 | f792 | PASS |
| rewind | column straightens f849–855 | f845 | OK (whoosh pre-roll) |
| splash 2 | first sheen f894, clear f897 | f895 | PASS |
Result: 14/15 impact or light cues within 2 f. The rust creak is 4–7 f early vs the readable colour. The storm bed leads the slanted rain by ~20 f.

## Preview3 defects (my lens): status
1. **Picture lags the words in L4–L5 ("storm drain", "river", "roof's", "pipe"): NOT FIXED, and WORSE for readability.**
   The timings are identical:
   - "storm" f344, "drain" f353: the sheen close-up and two whips. The grate is first readable at f378–380, on "river" (f380).
   - The river appears at f392–396, after the word.
   - "So the roof's" (f399–406) plays over the river hold, which lasts to f426. The canopy only lands at f434.
   - "pipe" (f476) plays over the gutter channel, then the green fascia wipe (f484–487) and a pump wide (f488–498). The x-ray pipe
     only appears at f500, on "inside".

   New at full quality: the true motion blur smears the dive. These frames are unreadable radial streaks:
   - f340–347 and f363–374, under "storm drain"
   - f384–395 (the pipe race), under "into the river"

   That is ~32 f ≈ 1.1 s of the 2.0 s phrase. The animatic showed a sharp car, pump and pipe at the same frames
   (strips/blur_animatic_vs_final.jpg). Root: camera/timing (+ render blur shutter on fast moves).
2. **VO delivery reads as a list: NOT FIXED.** Same take: 15 pauses / 2.60 s (Disney 6 / 1.03 s), and 8 sentences that each end on
   a full fall. Root: audio/script.
3. **"with pipes inside" shows no pipe: NOT FIXED.** In the full-res crops of f800/815/830 (strips/pipes_hi.jpg), the kink slot
   shows only orange rust on a dark wall. No white PVC is visible. Root: staging.
4. **"After Hurricanes" over a calm, dry close-up: NOT FIXED.** f651–676 is the warm pump/column close-up; slanted rain only starts
   at f678–680, in the dark band behind. With the softer dithered rain, the storm picture is now carried by a thin strip of
   streaks under a bright cream underside, while the bed is +6–9 LU louder: we hear a hurricane bigger than we see.
   Root: timing/staging.
5. **Rust colour late vs "rust" and its creak: PARTLY** (was −6…−8 f, now −4…−7 f). The orange shows at the frame edge on f589–590
   but reads only from ~f592. Root: staging (rust key).
6. **"wash them down" (10.0–11.3 s): NOT FIXED.** The word "Rain" (f298–310) plays over a near-empty navy frame (f306–310). "Them"
   (the drops) cannot be found in the top-down bay full of splashes. Root: camera/staging.
7. **Fact label style: PARTLY (unchanged).** Legible, but a small white credit line on cream that repeats the VO. Root: captions.
8. **Side-by-side with the old mix: FIXED** (see file checks).
9. **AAC true peak over −1: FIXED** (−1.8 dBTP).
10. **Hook clunk on a nozzle that never moves: NOT FIXED** (f3). The picture also shows the nozzle in the air beside the car body,
    not in the filler, under "When you fill up". Root: staging/audio.
11. **Leak tick on nothing: FIXED** (f576 on the first bead).

## NEW defects (final render only)
1. **11.4–13.2 s: motion blur makes the dive unreadable** (see 1). The two most important nouns of the drainage half, "storm drain"
   and "river", play over ~1.1 s of streaks. A first-time viewer hears where the fuel goes and cannot see the route.
   Root: camera (whip speed through the grate and pipe) + render shutter.
2. **20.0–21.0 s: "the column from inside" caption over white PVC.** White text on a white pipe (f597–627). The outline and shadow
   carry it, so it stays legible, but it is the weakest caption contrast in the cut at phone size. Minor. Root: captions/staging.
3. **The storm reads quieter on picture than on the speaker** (see 4). The dithered rain is softer than in the animatic, but the
   mix is unchanged, so the audio-to-picture intensity mismatch in L7 grew. Root: grade/staging (rain opacity) vs audio.

## Sub-scores (1–10 vs Disney / core refs)
| criterion | final | p3 | why |
|---|---|---|---|
| Narration: timbre, pace, clarity | **7** | 7 | Same VO: pace and pitch on target, clean diction, payoff beat lands; still 15 pauses and 8 full falls (a list read). |
| Mix, loudness, bed | **8** | 8 | Balanced acts, storm +6–9 LU, voice ≥14.7 dB over the bed, TP −1.8, no gaps. |
| SFX design and dynamics | **8** | 8 | Clear escalation into the buckle (the largest L7 hit). The hook clunk is still on nothing; the storm is bigger than its picture. |
| SFX-to-picture sync | **8** | 8 | 14/15 within 2 f at true 30 fps (buckle and leak cleaner). Rust creak −4…−7 f; storm swell ~20 f ahead. |
| Captions: style, timing, legibility | **8** | 8 | Cards match the reference style exactly and are clean. The label is a small credit line, not a ref-style graphic. |
| Word ↔ picture sync | **6** | 6 | Same lags on "storm drain", "river", "roof's" and "pipe", now also blurred. No pipe on "pipes inside", and a calm frame on "After Hurricanes". |

**Lens score: 7.5** (p3 7.5, v2 7.3, v1 6.5). **VERDICT: REWORK** (narration 7, word↔picture 6).

## Top 5 root-cause defects
1. In L4–L5 the picture lags the words by 0.5–1.0 s, and the fast whips are now motion-blurred into unreadable streaks
   ("storm drain", "river", "roof's", "pipe"). Root: camera/timing.
2. The VO delivery is a list: 15 pauses / 2.6 s, 8 full falls. Root: audio/script.
3. "with pipes inside" has no visible pipe in the kink. Root: staging.
4. "After Hurricanes" plays on a calm close-up, and the storm picture (soft dithered rain) is much weaker than the storm sound.
   Root: timing/staging.
5. Smaller misses:
   - rust colour 4–7 f after "rust" (staging)
   - small credit-style fact label (captions)
   - hook clunk on a static nozzle (audio)

## The 3 changes that would raise the score most (ranked)
1. **Re-key the L4–L5 camera to the words and slow the whips enough to read.**
   - Grate readable by "storm" f344 and dive by f370.
   - River on screen by "river" f380; hold it f380–404 only.
   - Canopy top on screen by "roof's" f406.
   - Pipe x-ray on "pipe" f476 (drop the fascia pass-through f484–487).
   - Cap the angular speed or halve the shutter on the 3 whips so each has ≥ 4 readable frames.
   - Re-run final_sync.sh after.

   **+2 on word↔picture (6→8) ≈ +0.35 lens.**
2. **Fix the L7 storm/pipe picture to match the words and sound.**
   - Slanted rain visible on "Hurricanes" f659: start the camera pull-out earlier, or delay the swell to f676.
   - Raise the rain opacity in the storm only.
   - Light a white PVC run in the kink slot on "pipes" f795.
   - Push the visible rust bloom ~6 f earlier.

   **+1 word↔picture (with change 1 → 9), +0.5 SFX design ≈ +0.25 lens.**
3. **Re-tighten the VO.** Splice-close the mid-sentence gaps after "fill up", "drain", "sneaks", "pipe", "rust" and "column"
   to ≤ 0.04 s, and keep the 0.44 s payoff beat; or do one TTS re-take with merged sentences. Target ≤ 8 pauses, ≤ 1.3 s.
   Re-time the cards and cues after. **+1 narration (7→8) ≈ +0.2 lens.**

Together: ≈ 8.2–8.3 lens, with every criterion ≥ 8.

VERDICT: REWORK
