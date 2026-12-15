# Judge: AUDIO, CAPTIONS & DELIVERY, preview2 (v2 animatic, 31.1 s)
Judged ~2:30am, 2026-12-12.

## Files judged
- **Primary: `renders/gas-v2-animatic-sync.mp4`.** The coordinator redirected me here mid-review. It has the same picture as `gas-v2-animatic.mp4` (frame 500 pixel diff 0.0), with sound/master.wav re-synced at 2:21am. Its audio matches the current master.wav to −31 dB residual.
- **Also measured: `renders/gas-v2-animatic.mp4`.** This is the planned-frame mix, and the sync judgement differs, so I report both.
- **`side-by-side-v2-animatic.mp4` still has the OLD unsynced audio** (residual −29 dB against the old cut, −14 dB against the sync cut). Re-mux it before the user watches it with sound.
- **Brief line ranges are stale.** The brief's line ranges (L1 f1-115 …) are v1. I used the v2 table in V2_PLAN.md and vo.words.json (VO v2).
- **Not graded,** per the coordinator note: resolution, noise, shadows, motion blur. Look numbers are from director/gates_v2/look_measure.txt.

## Evidence (everything is in `judging/audio_p2_work/`)
- **Boards:**
  - `cand_a..d.jpg`: 2 fps, captions burned in.
  - `ref_all.jpg`: Disney at 2 fps.
  - `sbs_beats.jpg`: reference TOP | ours BOTTOM, matched by beat.
  - `cap_crops.jpg`: caption band on the 18 riskiest frames.
  - `l8splash.jpg`: f893-904 with captions.
- **10 to 30 fps strips** in `strips/`: nozzle, drop, splash (+ zoom), lift_rain, grate_river, whip_gutter, pipe, leak_rust, leak_z, bend, bend_z, xray_rewind, drop2.
- **Audio:**
  - ebur128 and silencedetect on both muxes.
  - demucs two-stem split of both (`sep/`). It mislabels high-band splashes as vocals, so I use `sound/sfx_bed.wav` as SFX ground truth for the sync cut.
  - `onsets.py` (RMS rise in 10 ms hops) on the bed and both stems: `onsets_*.txt`.
  - sfx_sync.py with director/events.json on the old cut: `sync_dir.txt`. The gate's picture detector is unreliable on this always-moving camera (5/22, it fires on camera motion), so every event was checked **by eye on the strips**.
  - Momentary loudness per act on the bed: `bed_M.txt`.
  - Pause count and F0 on vo.wav (v1 and v2).
  - cards.json vs vo.words.json.

## Measured vs reference
| item | ours (sync cut) | ref (Disney / core-6) | verdict |
|---|---|---|---|
| Integrated / LRA / true peak | −10.0 LUFS / 1.4 LU / −1.2 dBFS | core −9.85 / 1.9 | OK |
| Silences > 150 ms (−60/−50/−40/−35 dB) | 0/0/0/0 | bed active 94% | OK |
| Pace / F0 / voice start / tail | 89 w, ~174 wpm / 161 Hz / ~0.0–0.16 s / 0.46 s | 173.9 / 165.8 / 0.04 / 0.36 | OK |
| Pauses ≥ 80 ms at −40 dB (incl. tail) | **15, 2.60 s, max 0.44** (v1: 17, 2.75 s) | Disney 6, 1.03 s | only 2 merged |
| Beat before the payoff "All to keep" | **0.44 s** (27.69–28.13), caption band empty f837–845 | — | FIXED |
| Sentences / words per sentence | 8 / 11.1; every sentence ends on a full fall (94–125 Hz) | Disney 4 / 24; core 16 | list-like read |
| Voice over bed per line, dB (mix-minus-bed power over voiced words) | 12.5, **24.1**, 19.8, 16.6, 17.9, 15.1, 12.2, 15.2 | core 15.65, Disney 10.9 | L2 bed almost absent |
| Bed momentary median per act, LUFS (sfx_bed) | L1 −32.9, **L2 −37.8**, L3 −32.4, L4 −28.2, L5 −32.0, **L6 −29.1**, **L7 pre-buckle 22.5–24.95: −31.1**, L7 post-buckle −24.4, L8 −32.5 | Disney physical act 13.9 SFX / 10 s | storm is quieter than L4/L6 until the buckle |
| Mix level in voice pauses | L1 −31.5, L2 −34.9, L3 −31.4, L5 −29.9, L6 −32.2, **L7 "Rita" −28.8** | — | hurricane only +2.7 dB over ordinary rain |
| SFX onsets | bed > 9 dB rises: 18 per 31 s; L1 ≈ 10.8 / 10 s, L4 ≈ 17 / 10 s | 5.4 (Disney 7.6) | OK |
| Captions | 39 cards, 2.28 w/card, median 0.73 s, max 1.10 s, 0 punctuation, centre 0.77 H, onsets = word onsets (0 f) | 2.44 / 0.77 s / 0.768 | OK |

### SFX-to-picture sync, by eye (tolerance 2 f). Global frame = t·30 + 1.
| event | picture (my strips) | OLD cut onset | SYNC cut onset (sfx_bed) | sync verdict |
|---|---|---|---|---|
| nozzle clunk | nozzle starts moving f5–7. It is never shown in the filler. | f2 | f7 | OK |
| drip lets go | free of the spout at f43 | **f37–38 (−6 f)** | f42 (−1) | PASS |
| splash 1 | touches f80, crown f81–86 | f79–80 | f80 (0) | PASS |
| deck lift | slab enters f299–300 | f299 / f304 | f298 (−1/−2) | PASS |
| rain hits pad | rings build from f326 with no single onset | f330 / f335 | f334 | plausible |
| grate clank | bars fill the frame f350 | f351 | f350 (0) | PASS |
| river / outfall | exits the pipe f358–360; the flow is continuous after that | **f379–384 (+20 f, on an unchanging hold)** | f359 (0) | PASS |
| whip whoosh | whip f399–406, lands f406 on "roof's" | f403 | f396 pre-roll | OK |
| gutter | water front runs along the channel f412–422; nothing new at f441 | **f441, −22.5 dBFS lip transient on nothing** | flow only, small onsets f412/417 | FIXED |
| pipe-bend hit | never visible | **f506, still present** | deleted | FIXED |
| leak drip 1 | the camera is still settling on the joint at f560–562; no drip is ever drawn; the stain blooms f569–574 | f567 | **f562, −15 dBFS bed (the loudest L6 transient)** | **OFF (−8 f, invisible drip)** |
| leak drip 2 | stain appears f571 | — | f571 | PASS |
| rust creak (soft) | grey stain f572+, **orange rust only from f596–600** | f576 (−22.5 dBFS) | f583 | **OFF (−14 f vs the colour)** |
| buckle (loudest storm hit) | lean starts f751–753, clear by f756 | f756 (+3..+5) | f750 (−1..−3) | PASS (edge) |
| x-ray creak | window opens f786–790 | f793 | f788 | PASS |
| rewind | fast move f848–856 | f847 | f847 | PASS |
| drop 2 "drip" | the let-go is never readable (wide) | f884, drip on nothing | deleted | FIXED |
| splash 2 | touches f894, crown f895–900 | **f911 (+17 f, plays over the hand)** | f895 (0) | PASS |

Result:
- **Sync cut:** 10 of 12 gated impacts within 2 f. Two cues are off (leak drip 1, rust creak). No cue plays for a deleted invisible event any more.
- **Old cut:** 5 big misses (drip −6, river +20, buckle +4, splash2 +17, x-ray +5), plus 3 cues on invisible events (gutter lip, pipe hit, drip 2).

## Earlier defects (audio-preview1.md): status
1. **Hero drop invisible, splash in the caption band — PARTLY FIXED.**
   - L1: the drop hangs, amber, about 3% W, at the spout on "drops" (f33–42) and falls from f43. The splash crown lands at f80 on "hit", at ~0.66 H, out of the band (`strips/drop.jpg`, `splash_z.jpg`).
   - L8: the crown (f895–900) sits at ~0.68–0.72 H, just above the band. It is tiny (≈2% W) and tucked against the white shoe. From f901 the tilt carries the sheen **into the band behind "a few drops"/"of gas"** (`l8splash.jpg`, `cap_crops.jpg` f902). The loop payoff is still the weakest picture of a sounded event.
2. **Storm sound does not tell the story — PARTLY FIXED.**
   - Hierarchy fixed: the fascia slap/flaps are gone, and the buckle is the loudest L7 transient (−20 dBFS stem, 20 dB rise), on the lean.
   - Escalation not fixed. During "Hurricanes Katrina and Rita, engineers found" (22.5–24.95) the bed's momentary median is −31.1 LUFS. That is **quieter than L4 (−28.2) and L6, the inside-the-column rust beat (−29.1)**, and only ~1 dB over L1/L3/L5.
   - The sound agent's "+6.3 LU" is measured against L2, which was turned down to −37.8.
   - Cause: the dynamic-EQ duck (−15 dB in 300–3 kHz) eats the storm under the voice. In the one voice pause (after "Rita") it is only +2.7 dB over ordinary rain.
   - A first-time listener hears the storm arrive only when the column buckles.
3. **Never re-synced to the render — FIXED on the sync cut** (table above).
   - final_sync.sh must still run on the final render.
   - The old cut and the side-by-side still carry the unsynced mix.
4. **"So the roof's" over the river — FIXED.** The whip lands on the roof top at f406. "roof's" is at 13.52 (f406), and the water channel fills on "own rain".
5. **"a pipe hidden inside the columns" unreadable — FIXED (for audio and captions).**
   - The white PVC pipe with blue water shows in the cut window from f476 (on "pipe").
   - The flow sound starts there, and the pipe-bend cue is gone.
6. **Delivery cadence — PARTLY FIXED.**
   - The 0.44 s beat before "All to keep" works, and the payoff lands.
   - Otherwise the delivery is the same as v1: 15 pauses, 2.60 s (v1: 17, 2.75 s). There are still mid-sentence stops after "fill up," (0.08), "drain," (0.08), "sneaks" (0.08), "pipe" (0.14), "rust" (0.09), "column" (0.10) and "Rita," (0.24). There are still 8 short sentences, each ending on a full fall to ~95–125 Hz, so it still reads as a list.
7. **Trailing commas / 1.5 s holds / L4 voice over bed — FIXED.**
   - 0 punctuation and max hold 1.10 s.
   - L4 voice over bed went from 11.4 to 16.6 dB.

## New defects (timestamp, what, why it matters, root cause)
1. **22.2–25.0 s: the hurricane sounds smaller than the storm drain and the rust close-up.**
   - Storm bed −31.1 LUFS momentary median, against L4 −28.2 and L6 −29.1.
   - The word "Hurricanes" arrives with no sonic weather change, so the climax lands cold until the buckle.
   - Root cause: **audio** (duck depth and bed balance, measured against the wrong baseline, L2).
2. **3.7–6.4 s: the reveal wide is the quietest moment in the film (−37.8 LUFS bed, voice over bed 24 dB) while the picture is a downpour over the whole station.**
   - Picture and sound disagree on the "this giant roof" money shot, and it feels like the sound dropped out.
   - The cause is the deliberate "L2 calm bed lowered" patch used to make the storm look bigger.
   - Root cause: **audio**.
3. **18.70 s (f562): the loudest L6 transient (drip tick, −15 dBFS bed) plays while the camera is still settling on the joint.**
   - No drip is ever drawn; the leak reads as a stain bloom from f569.
   - **19.4 s (f583):** the rust creak plays ~14 f before the orange appears (f596–600). The word "rust" (19.52, f586) also lands on a grey stain, ~0.4 s before any rust colour.
   - Effect: sound without picture, and the key noun is spoken before its picture.
   - Root cause: **staging** (leak and rust timing) plus **audio** (cue on an invisible event).
4. **8.24–9.92 s: "keep rain off those drops", but no drop or sheen is readable.**
   - The frame is the driver and car with rain beyond, and the band sits over blank floor (`cap_crops.jpg` f280).
   - The rule's object is never shown when it is named.
   - Root cause: **staging**.
5. **22.6–27.1 s: "Katrina and Rita, engineers found collapsed columns with pipes inside" has no on-picture anchor.**
   - There is no year or place label and no engineer.
   - "with pipes inside" (26.3–27.1) sits over a narrow x-ray slot about 4% W.
   - The refs label their key facts on picture ("270 Feet", "6 Miles", "under 200 feet", keyword underline). We have zero labels, so our only hard fact (NIST, 2005 hurricanes) goes by as words.
   - Root cause: **captions/script** (graphics) and **staging**.
6. **Whole film: delivery is still a list** (see earlier defect 6). Root cause: **audio/script** (TTS take, re-tighten).
7. **Minor:**
   - The nozzle clunk "out of the filler" (f7) plays for a nozzle that is never in the filler; the open hand hovers over it and never grips (also f915–933).
   - The x-ray creak and all the L7 creaks are fine, but the rewind whoosh sits under "All to" (voice over bed 13.5 dB there, OK).
   - Root cause: **staging**.

## Director's V2 open risks, from my lens
1. **Sheen small: CONFIRMED.** It matters most at "those drops" (defect 4). The L1 splash reads only at zoom, and the sound carries it.
2. **Grate and river dark: CONFIRMED but harmless here.** Captions are legible on both (`cap_crops.jpg` f346), and the grate and outfall cues are in sync.
3. **L4a lift reads weakly: CONFIRMED.** It reads as a white slab sliding off the top of frame for ~6 f (f300–306). The hydraulic cue is on it (f298), which helps.
4. **L7 p95 clip: not my lens.**
5. **No motion blur: not graded.** The whip whoosh is correctly pre-rolled.

The director missed:
- the storm is not louder than L4/L6 (defect 1)
- the L2 reveal is sonically empty (defect 2)
- rust colour arrives after "rust" (defect 3)
- the side-by-side has the old audio

## Sub-scores (sync cut; 1–10 against Disney / core refs)
| criterion | score | why |
|---|---|---|
| Narration: timbre, pace, clarity | **7** | Pace, F0 and STT on target. Payoff beat fixed. Cadence is still staccato: 15 pauses, 8 falls. |
| Mix, loudness, bed | **7** | Loudness, LRA and continuity are spot on. The L2 reveal is empty, and the storm bed sits under L4/L6. |
| SFX design and dynamics | **7** | Real recordings. The buckle is now the loudest hit, and the invisible cues are deleted. The storm does not swell before the buckle, and the L6 leak tick is loud on nothing. |
| SFX-to-picture sync | **8** | 10/12 within 2 f by eye. Leak drip 1 is −8 f and invisible; the rust creak is −14 f. (Old cut: 5.) |
| Captions: style, timing, legibility | **8** | 0 punctuation, ≤ 1.1 s holds, 0 f off the words, legible on every risk frame (white PVC, fascia, river). The L8 sheen drifts into the band. There are no ref-style fact labels or emphasis. |
| Word ↔ picture sync | **7** | "drops", "hit", "roof", "storm drain", "river", "roof's", "pipe", "collapsed" and "drops" (L8) all land. "those drops", "rust", "Katrina and Rita / engineers" and "with pipes inside" are weak. |

**Lens score: 7.3** (preview1: 6.5). **VERDICT: REWORK** (no criterion below 7, but 4 of 6 are under 8).

## The 3 changes that would raise the score most
1. **Re-balance the bed by act, measured with momentary LUFS per act rather than against L2.**
   - Raise the L2 rain to about −32 so the downpour wide sounds like a downpour.
   - Make 22.2–25.0 at least +5 LU over L4/L6: halve the speech-band duck (−15 → ~−8 dB) and push the wind and low rumble.
   - Pull L6's pipe-flow bed down ~3 dB.
   - Re-check that the buckle stays the loudest hit.
2. **Make the L6 leak and rust physical and on the word.**
   - Draw a visible drip at the joint from ~f565, or move drip tick 1 to the stain bloom at f569–571.
   - Start the orange rust bloom on "rust" (f586) and put the creak on it.
   - Stage the sheen readable in the "keep rain off those drops" frame (8.9–9.9 s).
   - Then run final_sync.sh on the final render, and re-mux the side-by-side with the synced master.
3. **Re-tighten the delivery and anchor the facts.**
   - Merge the mid-sentence stops ("fill up," "drain," "sneaks", "pipe", "rust", "column") to reach ≤ 8 pauses, keeping the 0.44 s payoff beat.
   - Add one ref-style on-picture label on the climax ("Katrina & Rita, 2005"), or a keyword emphasis like Disney's underline.
   - Hold the L8 sheen above 0.70 H until "of gas" clears.

VERDICT: REWORK
