# Judge report: AUDIO, CAPTIONS & DELIVERY (round 1)
Candidate: renders/fakeparis-v1.mp4 (37.67 s, 1080x1920, 30 fps, AAC 48 kHz stereo)
Judge temp dir with every measurement: /tmp/fpjudge_audio (aud.json, ocr.jsonl, transcript.txt, spec_*.png, strips/, capboard.jpg, refcaps.jpg, scripts/)
Method: ebur128, astats, silencedetect on the mix. demucs two-stem split of the mix, then the same code as refs/tools/measure2.py for voice-minus-bed, bed activity, flux onsets, tonal persistence and F0. Parakeet STT on the full mix. Vision OCR at 6 fps with the measure2 caption rules. 10 fps strips and a 10 fps luma/diff timeline around every action. Caption-band boards: Troy plus the 6 other refs against ours. Pause analysis with silencedetect (-35 dB, 0.12 s) on our VO and on the refs' demucs vocal stems.

## Measured: ours vs references
| metric | ours | core-6 median (range) / Troy | verdict |
|---|---|---|---|
| Integrated loudness / LRA / true peak | -10.0 LUFS / 2.1 LU / -1.2 dBTP | -8.55 / 1.45 (Troy -13.0 / 1.7) | OK |
| Silent gaps > 0.15 s below -40 dB | 0 | 0 | OK |
| Voice minus bed | 14.9 dB | 15.0 (9.2-18.7) | OK |
| Bed active | 98.7 % | 88.7 % | OK |
| Bed tonal persistence (music test) | 0.059, so no music | <= 0.047, no music | OK |
| SFX onsets per 10 s (strict measure2 threshold) | 10.62 | 6.93 (Troy 10.94) | OK on average, badly distributed (see D3) |
| First SFX onset | **7.87 s** (strict: 13.63 s) | 0.39-2.15 s (Ninja 6.3) | FAIL |
| Voice on / tail | 0.06 s / 0.31 s | 0.09 / 0.42 (0.31-0.48) | OK (tail at the low edge) |
| STT of the full mix | 110/110 words correct, incl. canvas, kilometers, Eiffel | n/a | OK |
| Words / wpm / duration | 110 / 177 / 37.67 s | 84 / 167.6 / 30.8 s | top of band (max 178.5 wpm, 38.4 s) |
| **Pauses inside the speech (>= 0.12 s)** | **20 pauses, 8.4 s total** on the clean VO (demucs stem of the mix: 16 pauses, 5.3 s); 10 of them >= 0.4 s | Troy 4 / 0.98 s, Ninja 3 / 0.78 s, Footprints 1 / 0.22 s, Cones 2 / 0.43 s | **FAIL** |
| Articulation rate (words / voiced time) | ~207 wpm | Troy ~159 wpm | FAIL: rushed, then stops |
| Narrator F0 median | 121 Hz (clean VO), 126 Hz (stem) | 169.6 Hz house narrator (157-187) | ~6 semitones deeper |
| Caption cards / words per card / max | 50 / 2.22 / 3 | 37.5 / 2.24 | OK |
| Caption centre y | 0.769 H | 0.77 H | OK |
| Caption text height (OCR box) | **0.057 H** | 0.039-0.046 H (median ~0.043) | ~33 % too big |
| Caption face / case | **ALL-CAPS DIN Condensed Bold**, thin dark outline | **all 7 refs: sentence case ("the Greek soldiers"), bold humanist sans (Verdana-Bold-like), white with soft dark drop shadow** | FAIL vs the craft refs |
| Caption mean duration / coverage | 0.73 s / 97 % | 0.57-0.88 s / 70-96 % | OK |
| Last caption clears before the end | 37.33 s (0.33 s before) | yes | OK |

## SFX vs picture sync (onsets from the bed stem, events from the 10 fps diff/luma timeline and strips)
| event (picture) | visual time | SFX onset(s) | sync |
|---|---|---|---|
| Bomber in frame 0, tilt to the decoy grid | 0-5.7 s | none; only a sub-200 Hz rumble ~20 dB under the voice | **missing** |
| Whip to the moon / Paris | 5.8 s | none (soft bed swell at 5.5 s) | weak |
| Paris blacks out | 7.4-8.0 s | 7.87, 8.20 | good |
| Whip to the fields | 11.0-11.4 s | 11.26 | good |
| Lamps under the roofs, then roofs glow | 15.8-16.4 s | 15.72, 15.93, 16.11, 16.29, 16.40, 16.58 | good |
| Light train stepping | 19.6-25 s | metronomic clicks every 0.30 s, 21.79-24.81 | plausible |
| Dimmed decoy, static wide shot (train is a < 2 %-width dash) | 25.4-27.0 s | clicks continue at 25.72, 26.02, 26.32, 26.62, 26.92 | sound without a readable source |
| Decoy switch-off, row by row | 30.4-30.9 s | 30.07, 30.49 | first clunk ~0.3 s early |
| Whip to 1925 Paris | 31.8-32.0 s | 31.29, 31.67 | OK (lead-in) |
| Eiffel bulbs come on | 33.9-35.4 s | 33.92, 34.32, 34.48, 34.63 ... 35.58 | good |

## Scores (1-10, where 10 = indistinguishable from the best reference)
| sub-criterion | score |
|---|---|
| Narration delivery (rhythm, pace, timbre vs house narrator) | **5** |
| Voice intelligibility and voice/bed balance | 9 |
| Loudness and mastering | 8 |
| SFX coverage and sync to picture | **6** |
| Ambience bed (continuity, night feel, no music) | 8 |
| Caption system match (face, case, size, position, grouping) | **6** |
| Caption timing and readability | 7 |
| Start/end delivery (voice on, tail, last card) | 9 |
| Length and word budget delivered | 6 |

## Defects
1. **0.0-37.3 s, choppy narration.** The VO has 20 internal pauses totalling 8.4 s (22 % of the speech span), with gaps of 0.5-0.8 s at every sentence end (5.14-5.87, 7.94-8.49, 10.54-11.06, 14.10-14.80, 18.60-19.14, 23.11-23.78, 26.43-27.25, 29.23-29.71, 31.22-31.98). The refs' narrator has 1-4 pauses totalling 0.2-1.0 s. Because the time-stretch was applied to the whole file, the words between the gaps run at ~207 wpm against Troy's ~159 wpm. To a viewer this sounds rushed, then stalled, then rushed again. The refs' continuous storyteller flow is what keeps a thumb from swiping in the gaps. Root cause: **audio** (VO generation and atempo applied with the pauses kept) plus **script** (110 words vs 84).
2. **Whole video, narrator timbre.** F0 is 121 Hz against the genre's house narrator at 170 Hz, a deep documentary voice rather than the light, curious "Zack" read. It is clear and pleasant, but it doesn't feel like this genre in the first second. Root cause: **audio** (voice choice). Lower priority than D1.
3. **0-7.8 s, silent hook (no SFX).** Frame 0 is a Gotha bomber over a lit decoy, yet the first transient lands at 7.87 s. The engine is only a sub-200 Hz rumble ~20 dB under the voice, which is nearly inaudible on a phone speaker (in the 0-8 s window, voice minus the >300 Hz bed is 28.4 dB, at the quiet end of the refs' 19-28 dB). The refs fire their first SFX at 0.4-2.2 s. The tilt reveal of the decoy at 4-5.7 s and the whip at 5.8 s have no whoosh or flyby either. This matters because the hook is where the swipe decision happens: a bomber you can't hear reads as a still picture. Root cause: **audio** (cue list missing the opening events).
4. **25.4-27.0 s, clicks with no readable source.** The train "step" clicks keep going over a nearly static, dimmed wide shot in which the train is a tiny dash on the right. A first-time viewer hears ticking and can't see what makes it. Root cause: **audio/staging** (cue not tied to a visible event, or the train is too small in this framing).
5. **Whole video, caption style differs from every craft reference.** We use ALL-CAPS DIN Condensed Bold at an OCR box height of 0.057 H. All 7 refs (see /tmp/fpjudge_audio/capboard.jpg and refcaps.jpg) use sentence case in a wide bold humanist sans with a soft drop shadow, at ~0.043 H. Ours reads louder and more "documentary/meme" than the Zack look the video is benchmarked against. Root cause: **captions** (the system was copied from the engineering-niche rivet reference, not from these craft refs).
6. **33.76-34.08 s "LIT UP" and 36.32-36.56 s "ON THE", flash cards (~0.2-0.3 s).** "LIT UP" carries the payoff verb ("the same man lit up the real Paris") and flashes too briefly to read at phone speed, and it lands while the bulbs ignite. Root cause: **captions** (no minimum card duration; merge into "lit up the" / "real Paris" or "the same man" + "lit up").
7. **30.07 s, switch-off clunk ~0.3 s before the first row goes dark (30.4 s).** Small but noticeable on the key "No bomber ever saw it" beat. Root cause: **audio** (re-sync after picture lock).
8. **37.67 s total, 110 words.** This is at the top edge of the reference band (max 38.4 s / 178.5 wpm). Cutting the pauses (D1) would let the same script run at a natural ~165 wpm in about the same length, or let a ~95-word script land at 32-34 s. Root cause: **script/timing**.

Positives (keep): STT is 100 % on the full mix. Voice over bed is +14.9 dB with no masking. There are no dead-air gaps. The night ambience bed is continuous, with a cricket-like 5-5.7 kHz texture from 11 s, and has no music. The big physical beats are SFX-synced: blackout, roof lamps, switch-off rows, Eiffel bulbs. Voice starts at 0.06 s, the tail is 0.31 s, and the last caption clears 0.33 s before the end. Caption grouping (2.22 words/card) and centre (0.769 H) match the refs, and cards hit word onsets within one OCR frame.

## Top 3 changes that would raise the score most
1. **Re-time the narration to the refs' flow.** Close the sentence gaps to <= 0.2 s (refs total 0.2-1.0 s; ours 8.4 s), then lower the atempo so articulation drops from ~207 to ~165 wpm. Trim the script toward ~95 words so the cut lands at 32-34 s. If re-voicing, prefer a lighter narrator nearer 160-175 Hz F0. Then re-sync captions and SFX to the new word times.
2. **Adopt the craft refs' caption system.** Use sentence case in a bold humanist sans (Verdana-Bold-like), white with a soft dark drop shadow, height ~0.043 H, centre 0.77 H, and a minimum card length of ~0.35 s (no "LIT UP" / "ON THE" flashes).
3. **Give the hook sound.** Add an audible (mid-band, not just sub-bass) Gotha engine drone/flyby from frame 0 with a transient inside the first ~0.5 s, plus a whoosh on the 4-5.8 s tilt/whip. Tie the train clicks to a visible train or end them at 25.3 s, and move the 30.07 s clunk to 30.4 s.

VERDICT: REWORK
