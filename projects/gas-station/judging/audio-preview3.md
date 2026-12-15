# Judge: AUDIO, CAPTIONS & DELIVERY, preview3 (v3 animatic, sync cut, 31.1 s)
Judged ~5:05am, 2026-12-12. Candidate: `renders/gas-v3-animatic-sync.mp4` (1080x1920, 933 f, 48 kHz stereo).
Not graded (coordinator note): resolution, noise, shadows, motion blur, 15 fps step motion.
Evidence: `judging/audio_p3_work/` (boards cand_a/cand_b/ref_all.jpg, strips/*.jpg, *.M.txt momentary loudness, onsets_bed*.txt,
vmb.py, vo_pauses.txt, sync_dir.txt, events_sync_gate.json).

## File checks
- Sync cut audio = sound/master.wav: residual −32.2 dB at lag 0. OK.
- **`side-by-side-v3-animatic.mp4` carries the OLD pre-sync mix again** (residual vs master −17.5 dB; vs `gas-v3-animatic.mp4` −28.5 dB).
  Same defect as preview2. Re-mux it from the sync cut before the user hears it.
- sfx_sync.py (gate detector) 2/21: its picture detector fires on camera motion and held 15 fps frames (e.g. "grate_clank picture 12.13 s"
  while the grate appears at 12.6 s). Ignored; every event checked by eye on strips. NOTE: the tool wrote `director/events_sync.json`;
  I moved it to `audio_p3_work/events_sync_gate.json` so it does not pollute the director's folder.

## Measured vs reference
| item | ours v3 | v2 | ref (Disney / core-6) | verdict |
|---|---|---|---|---|
| Integrated / LRA / true peak (AAC mux) | −9.9 LUFS / 1.3 LU / **−0.7 dBTP** | −10.0 / 1.4 / −1.2 | −9.85 / 1.9 | OK; TP over −1 after AAC (master −1.4) |
| Silences > 150 ms at −60/−50/−40/−35 dB | 0/0/0/0 | 0 | bed active 94% | OK |
| Bed momentary median per line (LUFS) | L1 −33.0, L2 −32.6, L3 −32.2, L4 −34.4, L5 −32.1, L6 −31.5, **L7 −26.3**, L8 −34.5 | L2 −37.8, L7 pre-buckle −31.1 | — | balanced |
| L2 reveal wide 3.7–6.4 s | −32.4 (L3 −32.2) | −37.8 | — | FIXED |
| Storm "Hurricanes"→buckle 22.4–25.1 s | **−25.5** M median; L4 drain −34.2, L6 rust −31.6 → **+8.7 / +6.1 LU** | −31.1 (under L4/L6) | — | FIXED |
| Mix level in the "Rita," pause (23.89–24.13) | −27.0 dBFS rms vs −31.4…−33.5 in L1–L5 pauses (**+5 dB**) | +2.7 dB | — | storm audible between words |
| Voice over bed per line (mix−bed, voiced words; broadband / 200–5k) | 15.9/15.6, 19.8/20.0, 18.8/20.8, 18.9/19.5, 19.4/20.0, 19.0/18.6, **14.7/16.6**, 15.1/16.8 | 12.5…24.1 | core 15.65, Disney 10.9 | OK (L7 tightest, still clear) |
| VO pauses ≥ 80 ms at −40 dB | **15, 2.60 s** (unchanged VO) | 15, 2.60 s | Disney 6, 1.03 s | NOT FIXED |
| Bed onsets > 9 dB rise | 18 / 31 s (5.8 / 10 s) | 18 | 5.38 core, Disney 7.6 | OK |
| Captions | 39 cards, cards.json unchanged (0 f off word onsets, 0 punctuation, ≤1.10 s, centre 0.77 H) | same | 2.44 w/card, 0.77 s, 0.768 H | OK |
| Fact label | "Hurricanes Katrina & Rita, 2005", 32 px cap (0.6× cards), 0.12 H, f660–756, halo, over cream underside | none | Disney: "270 Feet", "5/6/4 Feet", "6 Miles", "164/189 Feet": large, coloured, anchored to the object with a measuring bar | PARTLY |

### SFX-to-picture, by eye (tolerance 2 f; global frame = t·30+1)
| event | picture (strips/) | bed onset | verdict |
|---|---|---|---|
| hook clunk | hand holds a static nozzle f1–15; nothing moves | f3 (−15 dBFS, rise 21.8) | sound on nothing (minor, as v2) |
| drop lets go | detached from spout f43 (hangs to f41) | f42 | PASS |
| splash 1 | drop at ground f79–81, sheen forms f83–91 (no crown) | f80 | PASS |
| deck lift | underside panel moves f298–304, sky by f307 | f301 | PASS |
| rain hits sheen | cut to sheen+rain f349 | f349 | PASS |
| grate clank | grate on screen f379, dive f383 | f382 | PASS |
| pipe race / river | pipe f385–391, river + plume f394–397 | f387, cue 393 | PASS |
| whip | whip f427–433, lands on fascia f433 | f427 (pre-roll) | OK |
| gutter / scupper | channel f457, scupper pour f466–478 | flow, small onsets | OK |
| leak drips | beads at the collar from f579, second ~f585 | f578, f585 | PASS (FIXED) |
| rust creak | **first orange f593–595**, clear f597–599 | f585–587 | **−6…−8 f (PARTLY)** |
| storm swell | **slanted rain only from f678–682**; f659–675 is a calm close-up | swell from f659, hit f675 | sound 0.6 s ahead of picture |
| buckle | column straight f754, bent f758 | f752 (largest L7 rise, 13.1 dB) | PASS |
| x-ray creak | kink slot opens f792–799 | f792 | PASS |
| rewind | un-bend / rain straightens f848–856 | f845 (−16.4 dBFS) | OK (pre-roll) |
| splash 2 | sheen appears f895–896 | f895 | PASS |
Result: 13/14 impact cues within 2 f; rust creak −6…−8 f vs colour; storm bed leads its picture by ~20 f.

## Preview2 defects (my lens): status
1. **Storm smaller than drain/rust acts — FIXED.** Storm bed +8.7 / +6.1 LU over L4 / L6 (momentary median), +5 dB in the "Rita," pause,
   buckle still the largest L7 transient (13.1 dB rise, f752). Residual: the swell starts f659 on a calm close-up (picture storm from f678).
2. **L2 reveal sonically empty — FIXED.** −32.4 LUFS bed (L3 −32.2), voice over bed 19.8 dB (was 24.1).
3. **Leak tick on nothing, rust creak early, "rust" on grey — PARTLY FIXED.** Leak ticks f578/f585 now land on drawn beads (f579+). But the
   word "rust" (f587) and the creak (f585–587) still precede the first visible orange (f593–595) by 6–8 f (was 14). The director's
   "first orange 0.15 on f587" does not read at phone size; the colour reads from ~f595.
4. **"keep rain off those drops" without drops — FIXED.** Rainbow sheen big in the foreground at ~0.6 H on "rain off"/"those" (8.0–9.0 s).
5. **Katrina/Rita no anchor; "with pipes inside" unreadable — PARTLY FIXED.**
   - Label added f660–756: legible at 360 W, but small (32 px cap) and white-on-cream (box luma median 0.72): a credit line,
     not a Zack-style graphic. It repeats the VO; only "2005" is new.
   - "with pipes inside" (26.3–28.1 s): the kink slot shows dark + orange (rust). **No white pipe is visible** (strips/xray_zoom.jpg).
     NOT FIXED for that phrase.
6. **Delivery reads as a list — NOT FIXED.** Same VO: 15 pauses / 2.60 s (Disney 6 / 1.03 s); mid-sentence stops after "fill up,",
   "drain,", "sneaks", "pipe", "rust", "column", "Rita,"; 8 sentences each ending on a full fall.
7. **Minor: hook clunk on a nozzle that is never in the filler — NOT FIXED** (f3, −15 dBFS, static hand; re-cast as auto shut-off but nothing
   on picture marks it). L8 sheen into the caption band — FIXED (sheen ~0.65 H f896–912).
- (v2 file note) side-by-side with old audio — NOT FIXED (again).

## NEW defects (timestamp, what, why it matters, root cause)
1. **11.4–13.3 s: "the storm drain" / "into the river" land before their pictures.** "storm drain" (11.44–12.32, f344–370) plays over the
   sheen + streak on the pad; the grate first appears f379 — on the word "river" (12.64). The river appears f394 (13.1 s), as the word ends.
   v2 had the grate on "storm drain" and the river before "river". A first-time viewer hears "storm drain" while looking at a puddle, then
   hears "river" while looking at a grate. **Root: timing/camera** (R4 rebuild pushed the dolly ~1 s later than the words).
2. **13.5–14.4 s: "So the roof's own rain" over the river.** "roof's" (13.52, f406) plays on the river hold (f394–427); the whip lands on the
   canopy at f433 ("own rain" ending). **Regression of preview1 defect 4** (fixed in v2). The "So" pivot of the explanation lands on the
   wrong object. **Root: timing** (river hold f394–427 sits over the next sentence; it should be ~f380–404).
3. **15.8–16.6 s: "a pipe" over a gutter, then a green fascia wipe (f483–487) and a pump wide.** The pipe x-ray appears only at f499
   ("hidden inside"). v2 showed the pipe on "pipe" (f476). The key noun of the whole mechanism is spoken over a green blank.
   **Root: camera/timing** (R6 roof-context move added the fascia pass-through).
4. **21.7–22.6 s: "After Hurricanes" over a calm, dry close-up of the pump**; slanted rain starts f678 ("Katrina"). The storm sound swells from
   f659, so for 0.6 s we hear a hurricane while seeing a still evening. **Root: timing/staging** (sky_storm 655–690 ramps too slowly; the
   camera is still in the L6 close-up).
5. **26.3–28.1 s: "with pipes inside" shows no pipe** (see 5 above); the payoff fact of NIST has no picture. **Root: staging** (x-ray slot
   too narrow/dark at the kink; PVC not lit).
6. **10.0–11.3 s: "Rain would wash them down" over an abstract sky (f304–310) then a top-down bay full of rain splashes** — "them" (the
   drops/sheen) is not identifiable in the overhead. **Root: camera/staging.**
7. **Fact label style (22.0–25.2 s).** Too small and low-contrast vs the refs' big coloured on-object labels; reads as a subtitle credit.
   **Root: captions.**
8. **Side-by-side carries the old, unsynced mix** (−17.5 dB residual vs master). The user would judge sync on the wrong audio.
   **Root: audio (delivery/mux step).**
9. Minor: true peak −0.7 dBTP on the AAC mux (master −1.4). Final mux should leave ≥1 dB AAC headroom (master to −2 dBTP or limit after
   encode). **Root: audio.**

## Sub-scores (1–10 vs Disney / core refs)
| criterion | v3 | v2 | why |
|---|---|---|---|
| Narration: timbre, pace, clarity | **7** | 7 | Same VO: pace/F0 on target, payoff beat works, still 15 pauses and 8 full falls (list read). |
| Mix, loudness, bed | **8** | 7 | Acts balanced (L2 fixed), storm +6–9 LU over L4/L6, voice ≥14.7 dB over bed everywhere. TP −0.7 after AAC; storm swell leads picture. |
| SFX design and dynamics | **8** | 7 | Storm escalates before the buckle, buckle is the biggest L7 hit, leak ticks on drawn drips. Hook clunk still on nothing. |
| SFX-to-picture sync | **8** | 8 | 13/14 within 2 f by eye; rust creak −6…−8 f vs colour; storm bed ~20 f ahead of slanted rain. |
| Captions: style, timing, legibility | **8** | 8 | Cards unchanged and clean; label added but small, low-contrast, not ref-style. |
| Word ↔ picture sync | **6** | 7 | Fixed "those drops", "rust" nearly. Regressed: "storm drain", "river", "roof's", "pipe"; still weak: "After Hurricanes", "with pipes inside", "wash them". |

**Lens score: 7.5** (v2 7.3, v1 6.5). **VERDICT: REWORK** (3 of 6 criteria at 8, word↔picture 6, narration 7).

## Top 5 root-cause defects
1. Picture lags words through L4–L5 by 0.5–1.0 s ("storm drain", "river", "roof's", "pipe") — timing/camera (director keys).
2. VO delivery still a list (15 pauses, 8 falls) — audio/script (VO take).
3. "with pipes inside" / "Hurricanes" have no matching picture (no visible PVC in the kink; calm frame on "After Hurricanes") — staging/timing.
4. Rust colour 6–8 f after "rust" and its creak — staging (rust key) + audio.
5. Side-by-side muxed with the old mix (and AAC TP −0.7) — audio delivery step.

## The 3 changes that would raise the score most (ranked)
1. **Re-key the L4–L5 camera to the words (director, local, 0 credits).** Grate on screen by "storm" f344 and dive by f370; river on screen
   by "river" f380 and hold f380–404 only; whip so the canopy top is on screen by "roof's" f406; pipe x-ray window on "pipe" f476 (drop
   the fascia pass-through f483–487); slanted rain on "Hurricanes" f659; light the white PVC in the kink slot for "pipes" f795. Then
   re-run final_sync on the new eye frames. **+2 on word↔picture (6→8), ≈ +0.35 lens (+0.5 with the Hurricanes/pipes parts).**
2. **Re-tighten the VO (free: splice-close the 0.08–0.14 s mid-sentence gaps after "fill up", "drain", "sneaks", "pipe", "rust", "column"
   to ≤ 0.04 s, keep the 0.44 s payoff beat; or one TTS re-take with merged sentences).** Target ≤ 8 pauses ≤ 1.3 s.
   **+1 on narration (7→8), ≈ +0.2 lens.** Re-run word timings + cards after.
3. **Ref-style fact label + rust on the word + clean delivery mux.** Label at caption size or larger, coloured underline/bar anchored by
   the bending column (not a top credit line), dark backing over the cream underside; start the visible rust bloom ~8 f earlier so the
   orange reads on f587; re-mux the side-by-side from the sync cut and leave ≥1 dB true-peak headroom after AAC.
   **+0.5 captions, +0.5 sync, ≈ +0.2 lens.**
Together: ≈ 8.2–8.4 lens, all criteria ≥ 8.

VERDICT: REWORK
