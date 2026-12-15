# Judge: AUDIO, CAPTIONS & DELIVERY (preview4, render-synced cut)
Candidate: `renders/villain-v4-preview-rs.mp4` (EEVEE 720x1280, 30 fps, 967 frames, 32.23 s, AAC 48 kHz stereo). Judged 2026-12-13, about 8:45pm.
Side-by-side: `renders/villain-v4-preview-rs-sbs.mp4`. Previous rounds: `judging/audio-preview1/2/3.md`. Plan: `V4_PLAN.md` RC0, RC5. Gags: `script/GAGS.md` (G1 only).
Scratch: `judging/_audio_p4/`:
- boards: `board2fps_0/1.jpg` and `board_sbs.jpg` (grilled ice LEFT | ours RIGHT, 12 beats)
- per-frame strips: `s_*.jpg` (hook8/66/111, l2a/l2c, rip, note, fat + `hr_fat.jpg`, rub, bite, halves, can, pop, inc, crane, next, l6, `s_row_a/b.jpg` (the nearest row grandma, full res), `s_7a/7b.jpg`, card)
- other: ASR `cand.words.json`, demucs stems `sep/`, `parity.py` output, `levels.py` (per-cue SFX level from the stems), `sfx_sync.txt` + `events_sync.json`, `measure_still.txt`

Frame convention: F = director frame; F1 = video frame 0; t = (F-1)/30.

## What I measured
- **Picture.** Identical to `villain-v4-preview.mp4`: the md5 of the 72x128 gray raw stream matches.
- **Mux = `sound/master.wav`** (md5 e29fe485, the render-sync build). Lag 0, r = 0.99992, residual −37.8 dB. The old mux (pre re-sync) differs: r = 0.9977, residual −23 dB, so the re-sync really is in this file.
  - Stem check: master = 0.95 × (sfx_bed + vo_stem) delayed 48 samples (1 ms, the limiter), residual −21.9 dB. So the stems are valid for the per-event levels below.
- **Loudness** (ebur128 on the mux): I −10.7 LUFS, LRA 1.4 LU, TP −1.2 dBFS. Refs: −10.65 / 2.15.
- **Gaps:** silencedetect (−45 dB, 0.15 s) finds none.
- **ASR** (Parakeet `kit/words.py`, raw, on the mux):
  - 87/87 words correct; every onset within 0.08 s of `vo.words.json`.
  - Voice starts at 0.03 s. The tail after the last word is 0.48 s (refs 0.36–0.57).
- **Voice over SFX bed** (from the stems):
  - Per line: 15.6 / 15.8 / 15.0 / 14.8 / 14.7 / 14.3 / 13.7 dB.
  - Per word, the worst means are: "a" 7.52 s 7.3 dB, "a" 13.20 s 8.5 dB, "heritage" 8.8 dB. The stamp peak is 3 dB over the voice at the "her-" onset, but ASR still reads it.
- **Demucs parity** on the mux:
  - VMB 18.5 dB.
  - The local 0.5 s minimum is **4.5 dB at 30.0–30.5 s**: the F897 close strike, then the F911 swish, in the tail of "heritage" before "shoe". It was 7.0 in p3.
- **Onsets** (demucs `no_vocals`, flux): 24 = 7.45 per 10 s (ref median 5.52).
  - Per line: L1 7.6, L2 5.1, L3 9.2, L4 9.6, **L5 0**, L6 10.7, L7 9.3 per 10 s (p3: L7 was 1.9).
  - Longest stretch with no detected onset: **19.57 → 24.95 s (5.4 s)**.
- **Sync, automatic.**
  - `sfx_sync.py` (render vs `events.json`, `--audio sfx_bed.wav`, tol 2 f) gives 32/73. All the hero strikes pass at ≤ 0.5 f.
  - As in p2/p3, its picture detector locks onto approach motion, camera whips and dolly parallax. So I checked every event that matters **by eye** on per-frame strips.
  - Sound onsets come from a 5 ms RMS envelope of `sfx_bed.wav`, steepest rise.
- **Sync, by eye** (picture contact → sound onset):

| event | picture | sound | Δ |
|---|---|---|---|
| hook strikes | F8 / F66 / F111 | F8 / F66.0 / F111.0 | 0 |
| L2 strikes | F179 / F231 / F271 / F311 | same | 0 |
| rip | tear opens F310 (shoe still in the air), contact F311 | F311.6 | +1 |
| **banknote lands** | **lands on the cloth F127–128** | **F134** | **+6..+7** |
| fat reaches the mouth | in motion blur F369–371, settled across the mouth F372–374 | F374.1 | +2 vs settle |
| rubs | 6 small strokes F391–436 | cues on the director frames | ok ±2 (motion is small) |
| bite (jaw jams on the fat) | F467–470 | F470.3 | 0 |
| halves pushed into the jaw | F517–520 | F520–521.5 | +1 |
| tiger lift | F554 | F554–555 | 0 |
| tiger into can / fire | released F567–568, flame F569 | F569.0 | 0 / +1 |
| incense burn-down | F601–608 | F604.3 | 0 |
| fresh paper man | **appears on the brick at F653** (no laying action) | F660, inaudible (+6.6 dB) | n/a |
| queue accents (the nearest row grandma) | arm up 757–761 / 770–775 / 784–787, contacts ~748 / 764 / 777–778 / 789–790 | F749 / 764 / 778 / 790 | 0..+1 |
| 7a strikes | F843 / 864 / 878 | F843.1 / 864.0 / 877.9 | 0 |
| card pop / stamp | card F887 (full F889–928, gone F932) | F885.9–886.3 | −1 |
| 7b close / loop | F897 / F915 | F896.9 / F915.0 | 0 |

- **Levels per event** (10 ms RMS peak, sfx_bed in master dBFS; rise = over the local bed):
  - hook and L2 heavy strikes: −9 to −11 (+21..+24)
  - **F271: −22.5 (+11)**
  - 7a: −16.3 / −15.6 / −14.9 (+14..+18; p3 was +2.6..+8.8)
  - F897: −10.9; F915: −8.5
  - queue accents: −13.7 / −14.7 / −17.1 / −16.5 (+11..+15); queue texture +1..+3
  - **rubs: F391 +3.0, F400 +10.1, F408 +1.8, F421 +15.0, F428 +1.0, F436 +10.9**
  - crane-wide strikes F668 / F682: −0.7 / +2.7 (inaudible)
- **Captions.**
  - `cards.json` is unchanged (md5 71c845e3; 36 cards).
  - Every card was checked on the 2 fps boards and strips; each starts on its word.
  - The style matches grilled ice side by side (`board_sbs.jpg`).
  - Heritage card (`stamp.json`): pops F887, full F889–928, fades to F931, top right, clear of grandma's head.
- **Grade** (`measure_still.py`, 17 beat stills): mean 0.355–0.470, p95 0.74–0.92, sat 0.35–0.56. Line 3 is now 0.39–0.42 (p3 0.49–0.54). Visual lens; noted only.

## Earlier defects — status
| # | earlier defect | status | evidence |
|---|---|---|---|
| RC / N8 | sound never re-synced on the render | **FIXED** | `report.json` sync_director `video = ../renders/villain-v4-preview.mp4`, 0 fails. Eye frames were taken from that render (`work/eye_frames.json`). The mux is the rebuilt master. Residual: `note_lands` was not eye-checked (new N2). |
| p3-N1 | head-grab arm on "touches them" (F192–204) | **FIXED** | F166–211: only the shoe, the paper man and the brick are in frame; no client and no stray arm (`board2fps_0`, `s_l2a.jpg`). |
| p3-N2 | fat squish +4 f | **FIXED** (borderline) | The squish onset is F374.1. The fat is settled across the mouth F372–374 → +2 f, inside the tolerance. It first reaches the head in blur at F369–370. |
| p3-N3 | 7a strikes silent | **FIXED** | 7a is +14..+18 dB over the bed, at 0 f. Demucs finds onsets at 28.07 / 28.77 / 29.25 / 29.87 / 30.46 s. The last 5 s now build (−16 → −11 → −8.5 dBFS). |
| p3-N4 | queue accents on a raised arm | **FIXED** | All 4 accents land on the nearest grandma's real downstrokes (`s_row_a/b.jpg`, 0..+1 f). The 34 texture slaps are +1..+3 dB, which is right for tiny far figures. |
| p3-N5 | coach crosses in silence | **PARTLY** | A soft pass-by exists (cue 21.83 s = F656, −17 dB, low-passed). But it starts at the same instant as the crane whoosh (−13 dB), and the coach drifts across F663–690, after its sound. By ear it will read as part of the whoosh. |
| p3-N6 | "queue here" over the stalls/pan | **FIXED** | From F751 the queue lines both sides of the frame under "queue here". |
| p3-N7 | hook contact behind the caption | **FIXED** | The F8/66/111 contacts sit at ~60–65 % H; the caption is at ~78 % H. |
| p3 gags G2/G3 + their sounds | delete | **FIXED** | No T-pose and no lens stare (F166–211, F772–806). Zero flick/swish cues in `cues.json`. |

## NEW defects
**N1. 9.00 s (F271) · the biggest close-up strike in line 2 sounds like a tap.**
- What's wrong:
  - The shoe fills ~45 % of the width and slams the paper man (visible_px 583 k = 28 % of the frame, the largest of any L2 strike).
  - Its slap is −22.5 dBFS peak (+11 dB over the bed). Its neighbours F179/F231/F311 are −9..−11 dBFS, so it is 12 dB quieter.
  - Cause in `build_cues.py`: it is not within 6 f of a stressed word, so `is_heavy` is False → the "light" path: −8 dB, no smack, VO duck 6.
- Why it matters: the viewer sees the hardest-looking hit of the sequence and hears the softest one, right on "name". It breaks the one-to-one sound↔hit contract the hook set up with three identical strikes.
- Root cause: **audio** (the gain is chosen by word stress, not by readability; V4's readability tiers were only applied to the wides).

**N2. 4.20 → 4.43 s (F127 → F134) · the banknote lands silently and its rustle comes 6–7 f later.**
- What's wrong:
  - The note flies in from the left (no hand in frame) and is flat on the cloth by F127–128. The `banknote_handle` cue fires at F134, as the camera is already panning away.
  - The director's `note_lands` = 134 is wrong. The sound agent's eye check covered only 8 events and missed this one, so the gate "PASS" is scene agreement, not proof on the render.
- Why it matters: it's the only sound on the "six bucks" beat, and it's late on an isolated, clearly visible landing.
- Root cause: **timing** (an event frame that wasn't measured on the render). Also **staging**: a note that floats in by itself (visual lens).

**N3. 19.57 → 24.95 s · 5.4 s with no transient (line 5 has 0 onsets).**
- What's wrong:
  - Incense "fwip", crane whoosh, coach and yaw whip are all swells.
  - The two hero strikes in the crane wide (F668/F682, the grandma is visible swinging) are −0.7 / +2.7 dB over the bed: inaudible.
  - The fresh paper man pops onto the brick at F653 with no laying action and no audible sound (its cue is at F660, +6.6 dB).
- Why it matters: it's the longest dead stretch in the film, right on the "highway bridge" reveal. Grilled ice keeps a tick every ~2 s through its wide shots.
- Root cause: **audio** (FAR tier −12 dB plus the crane whoosh masking). Also **staging** (the paper man appears instead of being laid).

**N4. 13.0–14.5 s · three of the six rub strokes are silent.**
- F391 / F408 / F428 are +1..+3 dB over the bed. F400 / F421 / F436 are +10..+15.
- The picture shows six near-identical strokes, so the rhythm reads as uneven/random rather than "rub, rub, rub".
- Root cause: **audio** (squish variants with different trims at one gain; not level-matched).

**N5. 30.0–30.5 s · "heritage → shoe" local voice-minus-bed is 4.5 dB (was 7.0).**
- F897 (−10.9 dBFS, slap + smack) lands in "-tage", and the F911 swish (−8.5 dBFS window) lands just before "shoe". The stamp also peaks 3 dB over the voice on the "her-" onset.
- ASR still gets every word, and the word mean is 8.8 dB, so it's minor. But it's the payoff word.
- Root cause: **audio** (the build was calibrated for loudness, not checked for local VMB).

**N6 (picture, noted for the other lenses; not in GAGS).**
- F557–562: the tiger and halves dip into the can mouth, then rise back out above it before the real drop at F563–567 (`s_pop.jpg`).
- F368–376: the fat slab is wider than the tiger's head and rides in front of its face, not across the lips (`hr_fat.jpg`).
- F125: the banknote flies in with no hand.
- None of these has a sound calling it out, which is correct.

## Glitch (G1, the floating shoe arm)
| row | score | evidence |
|---|---|---|
| G1 | 8 | Played straight: no fan, no extra sound, no caption pointing at it. The strikes are frame-exact, and her calm smile F1 / F946–967 reads as deadpan. One slight tell: in the hook backswing F3–6 the arm is bare and pale, and the floral sleeve appears only from the contact F8. It's quiet enough to feel like a mistake you caught, and it doesn't distract from "beat them with a shoe". |

## Scores (1–10 vs refs)
| sub-criterion | p2 | p3 | now | evidence |
|---|---|---|---|---|
| VO delivery and intelligibility | 8 | 8 | 8 | ASR 87/87, ±0.08 s; per line 13.7–15.8 dB; word means ≥ 7.3 dB; tail 0.48 s; local min 4.5 dB at the payoff (N5) |
| Mix: loudness, bed, no music | 8 | 8 | 8 | −10.7 LUFS / LRA 1.4 / TP −1.2; no gaps; continuous bed; the loop seam bed differs 3 dB (−29 → −32) |
| SFX-to-picture sync | 7 | 8 | **8** | Every strike 0 f (19 hero + 4 accents); fat +2, bite 0, halves +1, can/fire ≤ 1, card −1. Banknote +6..7 f (N2). |
| SFX meaning (cause ↔ sound) | 6 | 7 | **7** | 7a audible, accents on real downstrokes, G2/G3 sounds gone, coach present. But F271 full-frame hit = a tap (N1), 3 of 6 rubs silent (N4), crane-wide strikes and the paper-man set-down inaudible (N3). |
| SFX rhythm and density vs refs | 6 | 6 | **7** | 7.45 / 10 s; L7 now 9.3 (was 1.9) with a real build. L5 still 0, with a 5.4 s hole (N3). |
| Caption style, size, position | 9 | 9 | 9 | Unchanged spec, legible on every plate, matches grilled ice in the side by side |
| Caption timing | 9 | 9 | 9 | Every card starts on its word; heritage card F887–931 |
| Caption-to-picture agreement | 6 | 7 | **8** | The head grab is gone, and "queue here" now shows the queue. "a grandma" (F61–90) sits over a hand-only macro, but she was seen at F1. |
| Glitch G1 | – | 7 | 8 | see above |

## The 3 changes that would raise the score most
All three are mix-only. They need no re-render and can be done in the final render's re-sync pass.

1. **Score every strike by readability, macros included (N1).**
   - F271 gets the same slap + thump (+ smack) as F179/F231/F311 (≈ −10 dBFS peak), with the VO duck ≤ 3 dB.
   - Rule: any hero strike with visible_px ≥ 10 % of the frame is CLOSE/HEAVY whatever the word stress.
   - Level-match the six rub squishes to within 3 dB (N4).
2. **Eye-check EVERY non-strike event on the final render, not just the detector disagreements (N2, N3).**
   - `note_lands` → F127–128, with a light paper flap.
   - The fresh paper man → F653, with a soft paper pat.
   - Coach pass-by → peak in its move F663–690, after the crane whoosh decays.
3. **Fill the L5 hole and protect the payoff word (N3, N5).**
   - Lift the crane-wide strikes F668/F682 to an audible distant slap (≈ −18 dBFS, +8 dB over the bed, with a short duck of the whoosh tail).
   - Trim the F911 swish by 3–4 dB and the stamp by 2 dB, so "heritage→shoe" keeps ≥ 7 dB local VMB.

VERDICT: REWORK (two criteria at 7: SFX meaning and rhythm/density. The fixes are mix-only, so the cut is close to SHIP on this lens.)
