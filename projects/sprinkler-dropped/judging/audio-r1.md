# Judge report: AUDIO, CAPTIONS & DELIVERY, round r1
Candidate: renders/sprinkler-v1.mp4 (68.87 s, 1080x1920, 30 fps, AAC 48 kHz stereo)
Reference bar: Zack D. Films 5OKnVNMItsM (Z), plus FrameFoundry 6ZaqPGhIjHA (F) and Oak Light 4Khuu-YfoMY (O); genre targets from PLAYBOOK sections 1-2.

## How this was measured (all files in judging/audio-r1-work/)
- Loudness: ffmpeg ebur128 on the delivered mp4. Silences: silencedetect at -45 dB and -35 dB, 150 ms minimum.
- Voice vs bed: the delivered audio matches `sound/master.wav` (ncorr 1.000). The master equals `sound/work/vo_stem.wav` + `sound/sfx_bed.wav` (ncorr 0.9956, residual -20.6 dB), so I measured on those stems with the same formulas `measure2.py` uses for the refs (`stems.py` -> `stems_metrics.json`). The demucs venv is gone, and subtracting the VO blind from the mix was unreliable (ncorr 0.8), so I dropped that method.
- Intelligibility: Parakeet STT on the delivered mix (`stt_transcript.txt`).
- Captions: Vision OCR at 6 fps with the same card rules as `measure2.py` (`caps.py`, `ocr.jsonl`). I also looked at boards `capA/B/C.jpg` and `ref_vs_ours_caps.jpg`, and measured the luma behind the captions against the refs (`bandluma.py`).
- Sync: bed onsets (spectral flux, the same method as the refs) against 30 fps visual-change peaks (`vdiff.py`), with 10 fps strips around the flare, flood and shatter (`strip_*.jpg`) and a profile of bed and voice level every 0.2 s.

## Measured numbers vs reference

| metric | ours | Z | F | O | genre / niche target |
|---|---|---|---|---|---|
| Integrated loudness | **-14.1 LUFS** | -9.8 | -16.2 | -14.1 | -9 to -12 |
| LRA / true peak | 1.7 LU / -1.3 dBTP | 1.9 | 3.0 | 1.5 | 1.2-2.4 |
| Voice start / tail after last word | 0.00 s / 0.47 s | 0.0 | | | <=0.22 / 0.2-0.7 |
| Silences > 150 ms below -45 dB | 0 (only the final 0.21 s) | | | | none |
| Voice minus bed (RMS) | **+9.7 dB** | +11.2 | +12.9 | +9.8 | +17 (>= +13) |
| Voice minus bed per 0.5 s, median / p10 | +14.5 / **+4.2 dB** | | | | |
| Bed active | 99.7 % | 96.3 % | | | ~95 % |
| Bed level 100 ms, p10/p50/p90 | -38.3 / **-34.4** / -22.5 | -36.5 / -28.7 / -20.8 | -53 / -51 / -28 | -35 / -28 / -25 | |
| Bed spectral centroid (median) | **6.9 kHz** (hiss) | 3.3 kHz | 5.0 kHz | 1.4 kHz | |
| SFX onsets / 10 s | **5.52** | 8.75 | 7.23 | 2.61 | 7.4 |
| Music (tonal persistence) | 0.009 (none) | 0.027 | | 0.22 | none |
| Narrator F0 | 139.5 Hz | 172 | 133 | 123 | niche 131 |
| Pace | 177 wpm, 202 words | 160 | 195 | 181 | niche 179 |
| STT word accuracy on the mix | **202/202** | | | | key nouns intact |
| Caption cards (OCR) | 83 (87 authored) | 20 | 42 | 39 | |
| Words per card, mean / max | 2.30 / 3 | 2.45 / 4 | 2.79 / 4 | 2.59 / 4 | 2.3 |
| Caption centre / text height | 0.766 H / 0.060 H | 0.752 / 0.050 | 0.748 / 0.047 | 0.664 / 0.046 | 0.78 / ~0.04-0.05 |
| Card duration mean / coverage | 0.80 s / 96 % | 0.83 s / 77 % | 0.84 / 98 % | 0.90 / 83 % | |
| Luma behind captions, p50 / % frames > 0.6 | 0.43 / 17 % | 0.52 / 19 % | 0.48 / 8 % | 0.44 / 44 % | |

SFX onset timeline (bed stem): 14.88, 15.52, 15.73, 16.91, 17.45, 21.54, 28.63, 34.34, 35.20, 38.07, 40.14, 40.95-41.97 (5), 43.21, 43.34, 44.46-45.67 (10), 58.86, 60.07-61.27 (10), 66.34.
Gaps with no onset: **0-14.9 s (the whole hook)**, 21.5-28.6, 28.6-34.3, **45.7-58.9** and 61.3-66.3. The 52-57 s tower stretch is covered by a continuous rumble.

## Scores (1-10 vs the best reference)

| sub-criterion | score | why |
|---|---|---|
| Narration delivery and intelligibility | **8** | Voice starts at 0.00 s, ends 0.47 s before the end, 177 wpm, F0 139.5 Hz (on the niche's 131 Hz documentary register), and STT gets 202/202 words from the full mix. Not quite 9-10 because sentences run on with only 0.15-0.45 s of breath, and the act break at 51.6 to 52.2 s ("one." to "In 1991") gets no extra beat. |
| Mix balance and masking | **6** | Overall +9.7 dB is in the refs' range (Z +11.2), but in 10 % of half-seconds the voice is only +4 dB or less over the SFX, and in six windows the bed reaches or beats the voice on a stressed word (list below). |
| Loudness and mastering | **6** | -14.1 LUFS, which is 4.3 LU under Z and 2 LU under the genre's quietest target. On a phone after a Zack Short this sounds noticeably weaker. LRA is fine. True peak -1.3 dBTP leaves no headroom, so raising the level needs a limiter, not plain gain. |
| SFX coverage and sync | **5** | 5.5 onsets per 10 s vs Z 8.75. The first 14.9 s (hook, flame, rising camera) has no transient at all. The biggest camera moves are silent. The flood lands about 1 s late. Done well: the bubble-shrink ticks on "smaller, and smaller" (34.34 and 35.20 vs words 34.32 and 35.20), "gone" (38.07 vs 38.08), the shatter peak at 41.9 s on the visual shatter at 41.9 s, the plug drop (43.21 vs plug moving at about 43.3), and ten pops for "ten bulbs" (60.07-61.27). |
| Bed and ambience | **5** | It is continuous (99.7 %), but between events it is a thin high hiss: median -34.4 dB at a 6.9 kHz centroid, against Z at -28.7 dB and 3.3 kHz. A burning pan, a hot ceiling plume and a spraying head all sound like air conditioning. |
| Caption system (font, size, position, grouping, sync) | **8** | This is the measured system: 2.3 words per card, centre at 0.766 H, white condensed bold with a dark shadow, cards starting within 1 frame of the word (for example "SHATTERS" at 41.83 vs the word at 41.84), no card across a sentence end, and contrast behind the text in line with the refs. It loses points for 11 flash cards of 0.4 s or less and some split noun phrases. Text is about 20 % taller than Z (0.060 vs 0.050 H), which is acceptable. |
| Other on-screen text (68 °C card, stat card) | **6** | The 68 °C readout runs off the right edge for about 2 s. The tower stat card repeats the caption word for word at the same moment. |

## Defects (timestamp, what is wrong, why it matters, root cause)

1. **0.0-14.9 s, the whole hook has no SFX transient.** The flame "flares" visually at 5.8-6.3 s and is heard only at 6.4 s. From 1.2 to 3.8 s and again from 8.0 to 13.5 s the bed sits at -36 to -38 dB of hiss while a pan burns, smoke pours up and the camera climbs to a ceiling of red pipes. For the swipe decision in the first seconds the audio says nothing is happening. Z has onsets at 1.35, 3.38, 5.1 and 7.09 s. **Root cause: audio** (no cue list for the fire's life, and no ambience layer with body).
2. **Loudness is -14.1 LUFS against Z's -9.8.** Across the whole file, the Short plays about 4 dB quieter than the genre leader in the feed, and the voice loses presence on phone speakers. **Root cause: audio** (master target; needs a true-peak limiter at -1 dBTP to gain about 4 dB).
3. **SFX mask stressed words** (bed level vs voice level in dB, 0.2 s windows):
   - 6.4-6.8 s "fire": -17/-16, then -21/-20.
   - 17.0-17.6 s, the flood whoosh peaks on "So you need": -19/-15, then -20/-21.
   - 41.7-42.3 s "shatters": -18/-16, then -25/-23.
   - 56.0-56.6 s "nineteen hours": -21/-15, then -22/-18.
   - 59.1-60.7 s "reached a floor with sprinklers, and ten": -18/-16, -22/-23, then -18/-19.

   STT still gets every word, but these are the payoff nouns and on a phone they blur into the effect. **Root cause: audio** (no sidechain ducking or keyword carve-out; SFX were not re-balanced after picture lock).
4. **15.9-17.4 s, the myth punchline (the building floods) is weak and late.** Spray appears at 15.9 s and water covers the floor by 16.4 s, but the flood sound sits at -24 to -30 dB and only peaks at 17.4 s (-19 dB), about 1 s late, on the next sentence. There is also an unexplained transient at 14.8 s (-22 dB) with no visible event in the 10 fps strip; no toast pops. **Root cause: audio/timing** (cues not re-synced to the rendered frames).
5. **Fast camera moves and transitions are silent.** The largest visual change in the video, the whip from the wide ceiling shot back into the macro at 32.6-33.3 s (frame diff 0.186), has the bed at -36 dB. So do the jump at 26.2 s (0.093) and the dive at 20.7 s (0.097). The whoosh at 28.6 s is about 0.5 s early for the pull-back at 29.1-29.3 s. The genre hides every transition inside a sounded whip. **Root cause: audio/timing.**
6. **29.8-32.6 s, "As the fire heats the ceiling", has no heat or fire sound** (bed -35 to -37 dB) while the plume rises. 47.5-51.5 s, a head is still spraying in the pull-back (visible at 49.5 s) but the bed drops to -37 dB, so the water goes silent. **Root cause: audio** (ambience not tied to what is on screen).
7. **The 68 °C readout runs off the right edge at about 39.2-41.2 s.** It is fully on screen from 36.5 to 39.0 s (x 0.48-0.84), then only "68°", then just "6", is visible at the edge until it leaves at about 41.2 s. It reads as a layout error during the build-up to the shatter. **Root cause: captions/overlay** (card anchored to a moving 3D or screen position with no safe-area clamp; it should exit by fading, not slide off the edge).
8. **55.8-58.8 s, duplicated text.** The stat card "1991 · 19 HOURS / 8 FLOORS" at the top and the caption "19 HOURS" / "8 FLOORS" at the bottom show the same words at the same time, so the viewer reads every number twice and the eye ping-pongs. Neither Z nor O does this. **Root cause: captions** (stat-card and caption layers not coordinated).
9. **Flash and orphan cards.** 11 cards last 0.4 s or less. "OF THESE" at 61.28 s lasts 0.27 s, splitting "ten / of these / little bulbs" into three flashes. "JUST A" at 66.00 s (0.33 s) is a dangling article on the final payoff line. "WAITING" at 24.64 s and "COULD RUN" at 10.88 s last 0.33 s. These are unreadable at a glance, and on the loop line they weaken the last image. **Root cause: captions** (grouping rule should merge cards under ~0.5 s into the next one and never end a card on an article).
10. **Bed character.** Between events the bed is a bright hiss (6.9 kHz centroid, against 3.3 kHz for Z and 1.4 kHz for O) rather than a room or fire ambience, so the world sounds empty and slightly digital. **Root cause: audio** (wrong bed source; needs a low-mid room tone plus a fire layer that follows the flame's life).

Things that are right and should not regress: voice at frame 0, 0.47 s tail, no silent gaps, no music, a narrator in the niche's register, 100 % STT accuracy, the caption font, position and grouping, word-accurate card timing, sync on the bubble, shatter, plug and ten-bulb cues, and a clean loop (the last 0.3 s fades out with no caption on the frame-0 composition).

## The 3 changes that would raise the score most
1. **Rebuild the SFX and ambience pass against the locked picture.** Use a fire or room ambience with body for 0-14 s and 29-33 s, a spray loop wherever water is visible (44-51 s), a sounded whoosh on every whip or dive (20.7, 26.2, 29.2 and 32.8 s), the flood rush landing at 15.9 s, and nothing on a non-event at 14.8 s. Target at least 8 onsets per 10 s with no 5 s or longer gap in transients, and especially none in the first 3 s. (Fixes 1, 4, 5, 6 and 10.)
2. **Duck the SFX under the voice and master louder.** Sidechain the bed 6-8 dB under the VO, with an extra carve-out on the stressed words at 6.4, 17.4, 41.8, 56.0 and 60.0 s, so the voice-minus-bed p10 is +10 dB or more. Then master to -10 LUFS with a true-peak limiter at -1 dBTP. (Fixes 2 and 3.)
3. **Clean up the on-screen text.** Clamp the 68 °C card to the safe area and fade it out. Do not duplicate stat-card words in the captions; hide the caption while a stat card shows the same words, or reduce the stat card to "1991". Merge cards under 0.5 s and never end a card on "a" or "the". (Fixes 7, 8 and 9.)

VERDICT: REWORK (Narration 8, Mix 6, Loudness 6, SFX 5, Bed 5, Captions 8, Overlays 6; five criteria below 8)
