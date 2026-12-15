# Judge report: AUDIO, CAPTIONS & DELIVERY (round 2)
Candidate: renders/fakeparis-v2.mp4 (1139 f @ 30 fps = 37.97 s, 1080x1920, AAC 48 kHz stereo). Written 4:29am 2026-12-10.
Judge temp dir, with every measurement: /tmp/fpjudge_audio2. It holds:
- sep/ (demucs two-stem split of the mp4 audio)
- aud.json, transcript.txt, lines/ (per-line STT), ocr.jsonl, vis.json (per-frame luma and diff)
- board/ (sheet2fps.jpg, capcrops.jpg, capfull.jpg, spec_*.png)
- strips/ (10 fps: hook, blackout, engineer, roofs, train, gotha, switchoff, eiffel)
- scripts/

Every number below comes from the final mp4, not from cues.json or report.json. Where the mixer's claims were checked, the result is noted.

## Measured: v2 vs v1 vs references
| metric | v2 | v1 | core-6 median (range) / Troy | verdict |
|---|---|---|---|---|
| Integrated / LRA / true peak | -10.0 LUFS / 1.6 LU / **-0.9 dBTP** (the mixer claims -1.4, measured on the wav before AAC) | -10.0 / 2.1 / -1.2 | -8.55 / 1.45 | OK |
| Silent gaps > 0.15 s at -40 and -50 dB | 0 | 0 | 0 | OK |
| Voice minus bed (demucs) | 17.2 dB | 14.9 | 15.0 (9.2-18.7) | OK |
| Bed active / tonal persistence | 96.0 % / 0.0 (no music) | 98.7 / 0.059 | 88.7 % / <= 0.047 | OK |
| SFX onsets per 10 s (strict measure2) | 7.37 (28 onsets) | 10.62 | 6.93 (Troy 10.94) | OK on average, **badly distributed** (see N3) |
| Strict onsets per line (per 10 s) | L1 1.5, **L2 0**, L3 5.6, L4 2.2, L5 24.4, **L6 0**, **L7 0**, L8 29.4, L9 11.6 | | refs ~7, rising in the action beats | FAIL in L1, L2, L6, L7 |
| First SFX onset | **0.34 s** | 7.87 s | 0.39-2.15 s | FIXED (but see N2) |
| Hook: voice minus >300 Hz bed, 0-8 s | 23.8 dB (>300 Hz bed at -35 to -38 dBFS) | 28.4 | 19-28 | OK, at the quiet half |
| **Internal pauses >= 0.12 s, clean VO** | **8 pauses, 1.29 s, none >= 0.4 s**; on the demucs stem of the mix: 0 | 20 / 8.4 s | Troy 4 / 0.98 s, refs 0.2-1.0 s | FIXED |
| Overall pace / articulation | 174 wpm (110 words / 37.97 s) / **~183 wpm** | 175 / ~207 | 167.6 (max 178.5) / Troy ~159 | top of the band |
| Narrator F0 median (clean VO / stem) | 143 / 148 Hz, IQR 125-175 | 121 / 126 | 169.6 Hz house narrator | ~3 semitones low (v1: ~6) |
| STT, per line on the full mix | 110/110 | 110/110 | | OK (see note N9) |
| Voice on / tail | 0.00 s / **0.63 s** | 0.06 / 0.31 | 0.09 / 0.42 (0.31-0.48) | tail longer than any ref |
| Caption cards (OCR) / words per card / max | 43 real cards (cards.json, matched by OCR) / 2.56 / 4 | 50 / 2.22 / 3 | 37.5 / 2.24 (1.91-2.75) | OK |
| Caption centre / OCR box height | 0.769 H / **0.040 H** median | 0.769 / 0.057 | 0.77 / 0.039-0.046 | FIXED |
| Caption face / case | sentence case, bold humanist (Tahoma-Bold-like), white, 2 px outline and soft shadow, **9 yellow emphasis words** | ALL CAPS DIN Condensed | sentence case, white, thicker dark outline, no colour emphasis | close; emphasis colour is ours |
| Min / mean card on screen (OCR) | 0.33 / 0.75 s; spec min 0.40 s | 0.2 flashes | 0.57-0.88 mean | FIXED |
| Card start vs word onset | every card within one OCR frame (1/6 s) of cards.json and words.json | | | OK |
| Caption band (0.74-0.80 H) luma | median 0.27; **> 0.45 on 20 % of frames** (max 0.75) | | night refs 0.31-0.32 | see N5 |

## Round-1 defects: status
| r1 | status | evidence |
|---|---|---|
| D1 choppy narration (20 pauses, 8.4 s) | **FIXED** | 8 pauses of 0.13-0.17 s, 1.29 s in total, on vo_v2.wav (silencedetect -35 dB, 0.12 s). There are 0 pauses on the demucs stem of the final mix. The longest gap is 0.17 s, against 0.5-0.8 s in v1. Articulation fell from ~207 to ~183 wpm. That is still faster than Troy's ~159, so the read is fluent but quick (D8). |
| D2 timbre (F0 121 Hz) | **PARTLY** | F0 is 143 Hz on the clean VO and 148 Hz on the stem, with a wide IQR of 125-175. The house narrator is 169.6 Hz, so we are 2.9 semitones low (v1 was 5.9). |
| D3 silent hook | **PARTLY** | The first onset is now at 0.34 s, and the engine layers start at frame 1. But the 0.31 s whoosh has no visible cause: in strips/hook.jpg the camera is almost still from 0 to 2.0 s (frame diff 0.017-0.023). The one fast move in the hook, the wing swing and reveal at 2.0-3.4 s (diff 0.08-0.12), gets only a soft swell, with a band jump of -2.2 dB at the 3.17 cue and no onset. In L1 there is 1 onset in 6.5 s, even with a loose detector (median + 1.5 SD). |
| D4 train clicks with no source | **FIXED** | 21 clicks run from 19.80 to 23.80 s (5 per s), and the train rises at 19.53 s (luma jump 0.145 to 0.170) with the train-circuit clunk on the same frame. The train streak is large in frame the whole time (strips/train.jpg). The clicks stop at 23.8 s, before the wide shot at 24.0 s. |
| D5 caption style | **FIXED** (one minor deviation) | Sentence case, a Tahoma-Bold-like face, white with an outline and shadow, OCR height 0.040 H, centre 0.769 H (board/capcrops.jpg; ref comparison in board/capfull.jpg). The refs use no colour emphasis, and their outline is heavier (N5). |
| D6 flash cards | **FIXED** | "lit up" is on screen 33.00-33.67 s (0.67 s by OCR) and lands on the switch and the first bulbs. "on the Eiffel Tower" is on for 1.17 s. No real card is shorter than 0.33 s by OCR (0.40 s in the spec). |
| D7 switch-off clunk early | **NOT FIXED** | The picture first drops below its peak warm-pixel level at 29.87 s (1.90 % to 1.70 %), then steps down at 29.93, 30.07, 30.27 and 30.33 s, and is fully dark at 30.33 s. The six clunks are at 29.60, 29.80, 30.01, 30.21, 30.41 and 30.56 s. The first is **0.27 s early** and the last two come after the decoy is already dark. Sound spreads over 0.96 s while the picture switches off in 0.46 s. |
| D8 length (110 words, 37.7 s) | **NOT FIXED** (accepted constraint) | 110 words in 37.97 s at 174 wpm, near the top of the ref band (max 38.4 s / 178.5 wpm). The refs' median is 30.8 s. |

## SFX vs picture sync (picture events from vis.json, 30 fps warm-pixel timelines and the 10 fps strips)
| event | picture | SFX | sync |
|---|---|---|---|
| Hook: bomber over lit Paris, camera almost still | 0-2.0 s | engines from frame 1 + a "camera rush" whoosh at 0.31 | **sound with no visible move** |
| Wing swing and reveal (the fastest hook move) | 2.0-3.4 s | soft swell (cue 3.17, no onset) | **under-voiced** |
| Paris blackout wave | 7.6-8.6 s (luma 0.31 to 0.13) | 4 clunks at 7.62, 7.96, 8.31, 8.65 + siren | good, but soft: band jumps of 0.0-4.3 dB, with no strict onset in L2 |
| Whip to the farmland | 11.2-11.4 s | 11.27 / 11.45 | good |
| Workers' test lamps | lamps already lit from 12.9 s onward | switch clicks at 13.47 and 14.13 | **sound with no visible switching** (N4) |
| **Roof lamps switch on under the canvas** | **single step at 15.93 s** (luma 0.066 to 0.293 in one frame) | knife switch + clunk at **15.60**, 8 tinks at 15.70-16.30 | **0.33 s early**; 3 tinks land before any light (N1) |
| Light train | 19.53-23.8 s | circuit clunk at 19.53, clicks 19.80-23.80 | good |
| Dimmed | ramp 24.6-25.3 s (p99 red 0.86 to 0.74) | dimmer thunk at 24.63 | good |
| Last Gotha passes close and fills the frame | ~27.2 s (strips/gotha.jpg) | pass apex at 27.07; bed only +4-5 dB (-33 to -28 dBFS), no strict onset | **muted** (N3) |
| Decoy switch-off | 29.87-30.33 s | 29.60-30.56 s | first clunk 0.27 s early (D7) |
| Whip to 1925 Paris | 32.4-32.9 s | 32.57 / 32.87, bed -36 to -23 dBFS | good |
| Eiffel switch and bulb cascade | whip lands 33.07, bulbs climb 33.13-35.0 s | switch at 32.97, swell from 33.07, 18 tinks speeding up 33.17-35.96 | good |
| Pull-back | 36.6-37.9 s | whoosh at 37.10 | good |

## Scores (1-10, 10 = indistinguishable from the best reference)
| sub-criterion | r1 | r2 |
|---|---|---|
| Narration delivery (rhythm, pace, timbre) | 5 | **7** |
| Voice intelligibility and voice/bed balance | 9 | 9 |
| Loudness and mastering | 8 | 8 |
| SFX coverage and sync to picture | 6 | **6** |
| Ambience bed (continuity, night feel, no music) | 8 | 8 |
| Caption system match (face, case, size, position, grouping) | 6 | **8** |
| Caption timing and readability | 7 | **7** |
| Start/end delivery (voice on, tail, last card) | 9 | 8 |
| Length and word budget | 6 | 6 |

## Defects (new or remaining)
1. **N1, 15.60-16.30 s, the roof-lamp switch-on is 0.33 s early. Cause: audio sync / process.** The lamps under the canvas come on in a single frame at 15.93 s. The knife switch and clunk hit at 15.60 s, and 3 of the 8 row tinks play over darkness. This is the core-trick beat ("canvas roofs lit from below"), and an audio lead of 330 ms is well past what viewers notice (~45-90 ms). The same cause sits behind D7: sound was keyed to the planned decoy-law keys (roof rows f472-490, off bands f889-918), never to the rendered frames. sound/v2/STATUS.md confirms that the final animatic was not re-measured.
2. **N2, 0-3.4 s, hook sound and hook motion do not line up. Cause: audio + camera.** The only hook transient (0.31 s) plays over a near-still frame. The visible wing swing at 2.0-3.4 s has no onset. The engine drone is present but sits 23-26 dB under the voice above 300 Hz, so on a phone the first 2 s sound like narration over a faint hum. A first-time viewer hears a whoosh with nothing moving, then sees the big move happen quietly.
3. **N3, 6.5-11.2 s and 23.9-29.4 s, SFX drop out in the night and raid beats. Cause: audio (gains/ducking).** Strict onsets: 0 in L2 (blackout), 0 in L6 and 0 in L7 (the raid). The closest bomber of the film fills the frame at ~27.2 s, but its pass lifts the bed only ~4-5 dB and stays ~17 dB under the voice. The refs push sound up in action beats (Troy's night act: 23.7 onsets per 10 s). Ours is busiest in L5 and L8 (clicks and clunks), while "the last raid" is our quietest stretch.
4. **N4, 13.47 and 14.13 s, test-lamp switch clicks with no visible switching. Cause: audio/staging.** The workers' lamps are already lit from 12.9 s. This is minor, but it repeats the r1 pattern of "sound with no readable source".
5. **N5, captions over bright warm backgrounds. Cause: captions/staging.** The caption band has luma > 0.45 on 20 % of frames: 1.37-3.40, 6.1-6.7, 13.2-14.8, 34.6-36.0 and 36.5-37.9 s, peaking at 0.75. The night refs sit at 0.31. At full resolution every card is still legible, but "with a quarter" and "the real Paris" over the bulbs, and the yellow (#ffd27a) "Paris" and "Eiffel Tower" over the warm city, lose contrast at phone size (board/capcrops.jpg, capfull.jpg). The refs' heavier dark outline holds even over snow. The refs use no colour emphasis.
6. **N6, 37.34-37.97 s, voice tail of 0.63 s. Cause: timing.** The refs run 0.31-0.48 s. This is within the playbook's 0.2-0.7 s, but longer than any ref. Minor.
7. **N7, true peak -0.9 dBTP after AAC. Cause: mastering.** The mixer's -1.4 was measured before encoding. Leave about 0.5 dB more headroom. Minor.
8. **N8, delivery rhythm is uniform. Cause: audio (tighten.py clamps every gap to 0.16 s).** Every sentence break is 0.13-0.17 s, including the turn into the payoff ("...saw it. | Seven years later", 0.17 s). Together with ~183 wpm articulation, the read is fluent but has no breath before the twist. One 0.3-0.4 s beat before "Seven years later" would mark the time jump. Minor, and it costs length.
9. **N9 (measurement note, not viewer-facing).** Full-file Parakeet drops "Fake factory roofs were canvas," on both vo_v2.wav and the mix. STT per line and on clips recovers all 110 words. The audio is intelligible. This is a long-context ASR artefact, not a mix defect.

Positives (keep): the narration no longer stalls (8.4 s of pauses down to 1.3 s). The voice is closer to the house narrator, with good pitch range. Mix levels are clean, with voice +17 dB over the bed, no gaps and no music. The caption system now matches the craft refs, with no flash cards and timing exact to the word. Train clicks are tied to a visible train. Blackout, dimmer, train-on, whips and the Eiffel cascade are all in sync.

## Top 3 changes that would raise the score most
1. **Re-sync event SFX to the rendered picture, not the planned keys.** Measure light on/off frames from the final mp4 with a warm-pixel timeline:
   - Move the roof knife switch to 15.93 s and pack the tinks into <= 0.1 s after it, or use one switch plus a buzz swell.
   - Move the switch-off clunks to 29.87, 29.93, 30.07, 30.27 and 30.33 s.
   - Delete or re-stage the 13.47 and 14.13 s test-lamp clicks.
   - Add a post-render gate: every light-event cue within +/- 2 frames of its picture event.
2. **Give the hook and the raid sound weight.**
   - Hook: put the opening transient on a visible event, either by moving the 0.31 s whoosh to the 2.0 s wing swing (a real prop-wash or flyby onset) or by moving the camera from frame 0. Lift the engines' 300 Hz-3 kHz band so the 0-8 s phone-band voice-minus-bed is ~19-21 dB.
   - Raid: make the 27.2 s Gotha pass a loud close flyby (+8-10 dB peak, voice briefly ducked) and add distant flak or engine layers in L6-L7.
   - Make the L2 blackout clunks audible as onsets.
3. **Harden caption contrast.** Use a 3-4 px dark outline like the refs, keep emphasis white (the refs use none) or use yellow only over dark bands, and keep the 34.6-36.0 s bulb glare out of the caption band. Optionally, add one 0.3-0.4 s beat before "Seven years later" and trim the tail to ~0.45 s.

VERDICT: REWORK (SFX sync 6, length 6, caption readability 7, narration 7; every other criterion is >= 8)
