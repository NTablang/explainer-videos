# Judge report: AUDIO, CAPTIONS & DELIVERY, round r1

Candidate: `final/rivet-v4.mp4` (61.906 s, 1080x1920, 30 fps, AAC 48 kHz stereo)
Reference: `LuIEW21RW0Q.mp4` (61.904 s, 1080x1920, 30 fps, AAC 44.1 kHz stereo)
Evidence: `judging/audio-r1-work/` holds the spectrograms, caption boards, strips and STT JSON.

## Method
- Loudness: ffmpeg `ebur128` (true peak) and `silencedetect` (-40 dB, 0.25 s) on both tracks.
- VO: I transcribed both tracks with faster-whisper small.en, with word timestamps (`ref_stt.json`, `can_stt.json`). I aligned the two transcripts word by word and also checked them against `rivet-full-rebuild/audio/words.json`. That file matches the candidate VO (mean abs delta 0.08 s), not the reference (0.25 s).
- Waveform cross-correlation: about 0.03. The candidate VO is a separate recording, not the reference audio.
- Stems: I split both tracks with htdemucs into vocals and no_vocals. I measured SFX stem level per second and detected onsets (rise of more than 9 dB in 30 ms). I looked at zoomed spectrograms of the stems with reference on top and candidate below (`zsfx_*.png`).
- Voice: pyin F0 and spectral centroid on the vocal stems.
- Captions: I built a text mask from white pixels next to a dark outline in the band y=1300-1700, at 30 fps. I split it into cards by mask IoU, then put the mid-frame of each card in a ref | candidate board (`cappairs_0-2.png`) and looked at every pair. I measured each card's onset against the onset of its first spoken word, in each video's own VO.
- Sync with picture: 10-15 fps strips around the crack, welding, screw, nail slide-out and first hammer hit (`strip_*.png`).

## Measurements
| Metric | Reference | Candidate |
|---|---|---|
| Integrated loudness | -14.3 LUFS | -14.0 LUFS |
| True peak | -1.6 dBFS | -1.2 dBFS |
| LRA | 3.9 LU | **2.3 LU** (more squashed) |
| Vocal stem RMS minus SFX stem RMS | 5.3 dB | **7.5 dB** (SFX sit about 2 dB further back) |
| Voice F0 median | 121 Hz | **143 Hz** (+3 semitones) |
| Spectral centroid (VO) | 1648 Hz | 1843 Hz (brighter, thinner) |
| Pitch range p5-p95 | 14.0 st | 14.0 st |
| Transcript | reference script | Verbatim match, 182/183 words. Whisper heard "seam" as "**scene**" with p=0.89 |
| Word timing vs reference | n/a | mean +0.10 s, mean abs 0.23 s, range -0.38 to +0.92 s |
| Caption cards | 84 cards plus an empty tail from 61.33 s | 84 cards, same text, splits, font and position. No empty tail |
| Caption onset minus word onset | mean -0.08 s, median -0.06 s | mean -0.07 s, median -0.07 s |
| Last word ends / file ends | about 61.0 s / 61.90 s (0.9 s room) | about 61.7 s / 61.90 s (**0.2 s room**) |

## Scores (vs reference, 10 = indistinguishable)
| Sub-criterion | Score |
|---|---|
| VO script fidelity and intelligibility | 8 |
| Voice identity and timbre match | 6 |
| Delivery: pacing, pauses, phrasing | 7 |
| Caption content, typography and placement | 9 |
| Caption-to-VO sync | 9 |
| SFX coverage and sync with on-screen action | **5** |
| Mix balance, dynamics, head and tail | 7 |

## Defects (in time order)

1. **0.0-61.9 s: the voice is a different narrator.** It is about 3 semitones higher (143 vs 121 Hz median F0) and brighter (+200 Hz centroid). Intonation range is the same, 14 st.
   - Why it matters: anyone who knows the reference channel hears a different, lighter and less authoritative narrator right away. It is the biggest single cue that this is not the original.
   - Root: **audio** (voice choice and pitch).
2. **5-6 s and 8 s: the friction and shake beats are thinner.** The SFX stem is 6-9 dB below the reference. The reference has discrete metallic clanks at 8.17 s (-10.9 dB) and 8.79 s. The candidate replaces them with an even, quieter rattle every 0.15 s at about -20 dB, from 7.0 to 9.3 s.
   - The nail pop-out ping at 9.69 s does land on the visual pop at about 9.5-9.7 s.
   - Why it matters: "the plane shakes" has less physical punch.
   - Root: **audio** (SFX selection and level).
3. **10.0-11.0 s: the screw going in is silent.** On screen the screw slides and seats at 10.2-10.6 s. Reference SFX level here is -19.3 dB with a whirr or clack at 10.55 s; the candidate is -39.5 dB, about 20 dB down. The nut thunk at 11.39 s is present.
   - Why it matters: the screw arrives with no sound while everything around it has foley, so it reads as weightless.
   - Root: **audio** (missing cue).
4. **17.0-22.5 s: the welding is underpowered and has no texture.**
   - The arc lights up white with sparks at about 17.4 s. In the candidate, the SFX stem at 17-18 s is -42 dB against -28 dB in the reference.
   - Across 17-22 s the candidate is 10-17 dB under the reference.
   - The reference has three distinct broadband high-frequency arc-crackle bursts, at about 17.5, 18.6-19.0 and 19.5-20.2 s. The candidate has one soft mid-band hiss from about 18.0 to 20.5 s, with no bursts and little energy above 6 kHz.
   - The arc's ignition at 17.4 s, the brightest visual event in the first half, is effectively silent.
   - Why it matters: this is the "this is welding" payoff beat, and the sparks look loud but sound like faint hiss.
   - Root: **audio** (SFX asset and level).
5. **24.25-24.50 s: the crack SFX fires about 0.6 s before the crack appears, and the crack moment itself is silent.**
   - Zoomed 15 fps strip: the crack line in the candidate first appears at about 24.9 s.
   - The candidate's broadband crack burst (high-pass level -22 dB) sits at 24.25-24.50 s. That is over the tail of "heat." and the pause, while the caption still reads THAT HEAT.
   - At 24.8-25.1 s the only high-frequency energy is the "s" of "seam". The SFX stem at 25 s is -43 dB against the reference's -21 dB, where the reference crack at 24.96 s hits at -9.4 dB, on frame.
   - Why it matters: the viewer hears a crack, sees nothing, then sees the seam split in silence. Cause and effect come apart on a key story beat.
   - Root: **timing** (SFX cue placed against the old VO or animation timing, not the rendered crack).
6. **24.68-25.1 s: "The seam" is open to mishearing.** Whisper confidently transcribes the candidate as "The **scene** cracks" (p=0.89); on the reference it gets "seam". The THE SEAM caption covers for it, but the spoken word is weak.
   - Why it matters: it is the noun the whole crack beat hangs on.
   - Root: **audio** (TTS diction on "seam").
7. **24.26-24.68 s: a new pause.** The candidate pauses 0.42 s between "heat." and "The seam"; the reference runs straight on. Combined with defect 5, the crack sound falls into that dead gap.
   - Root: **timing** (VO phrasing).
8. **30-40 s, hammer and squash series: no defect.** All 11 main hits land within 0.07 s of the reference (32.63/32.61, 33.01/32.99 ... 39.53/39.48).
   - Every candidate hit has a secondary transient about 0.2 s later at about -16 dB (for example 30.44 then 30.65, 31.83 then 32.04, 32.63 then 32.85). The reference has single hits. It reads as a bounce or flam on each strike. Minor.
   - The first strike at 30.44 s lacks the reference's bright, long-ringing metallic clang at 30.59 s; it is a dull thump.
   - Root: **audio** (SFX asset).
9. **40.7-43.6 s and 47 s: lighter "can't unscrew / no heat" and "into the wind" beats.**
   - The 40.77 s accent is -18 dB in the candidate against -11 dB in the reference.
   - 42-43 s is 8-10 dB under the reference, and 47 s is 10 dB under.
   - Root: **audio** (level).
10. **45-61 s: the VO runs 0.3-0.6 s later than the reference.** At 53.4-54.0 s a 0.6 s gap before "This is a flush rivet" has grown (reference 0.34 s). At 57.0 s the pause after "rows" is gone: "rows so each one" runs together where the reference breathes.
    - Captions follow the candidate's own VO correctly, so they are not desynced.
    - Why it matters: the closing runs faster than the reference and loses its cadence.
    - Root: **timing** (VO pacing).
11. **55.8 s and 56.9 s, flush-rivet set and rows.** The reference has a dry click-clack at 55.49 s (-12 dB) and a low thud at 56.87-57.03 s. The candidate has a tonal "ding" at 55.79-55.98 s (-20 to -23 dB, a different character) and no thud; 57 s is 14 dB under.
    - Root: **audio** (SFX asset and missing cue).
12. **61.3-61.9 s: the ending is cramped.** "rivet." ends at about 61.7 s with 0.2 s before the file ends. The reference finishes at about 61.0 s with about 0.9 s of low tail, and its caption clears at 61.33 s. The candidate holds the RIVET card to the last frame.
    - Why it matters: the payoff line has no room to land, and the cut feels abrupt.
    - Root: **timing** (VO length vs fixed duration).
13. **Caption timing nits, each 0.2-0.33 s late against the spoken word:**
    - TOGETHER: 2.00 s card, word 1.68 s.
    - RIGHT OUT: 8.97 s card, word 8.74 s.
    - INTO ONE: 18.33 s card, word 18.00 s.
    - SO EACH ONE: 57.60 s card, word 57.34 s.
    - SET THOUSANDS is 0.23 s early.
    - These are all within the reference's own spread (-0.52 to +0.20 s). Cosmetic.
    - Root: **timing**.
14. **Global: dynamics are squashed.** LRA is 2.3 LU against 3.9 LU, and SFX sit about 2 dB further under the VO. Beats that should spike (crack, arc, first hammer clang) don't rise above the bed the way they do in the reference.
    - Root: **audio** (mix and bus compression).

## What already matches the reference
- Script: verbatim.
- Captions: all 84 cards have the same wording, splits, condensed bold caps, outline and screen position.
- Caption sync: as tight as the reference.
- Integrated loudness: within 0.3 LU.
- No silences or dropouts, and no clipping.
- The hammer and squash sequence: excellent.

## Priority fixes
1. Move the crack SFX onto the visual crack (about 24.9 s) and give it the reference's weight: a sharp broadband snap with a low body, about 10 dB louder than now.
2. Rebuild the welding bed. Add an ignition zap at 17.4 s, two or three crackle bursts with energy above 6 kHz, and bring it up 10-15 dB.
3. Add a screw-insertion whirr or clack at about 10.2-10.6 s, and restore the 56.9 s thud and a dry clack at the 55.8 s set.
4. Pitch the narrator down about 2-3 st, or use a deeper voice. Re-render "seam" with a clear long "ee" and a closed "m".
5. Tighten the closing VO so "rivet." ends by about 61.2 s, and let the last card clear.
6. Relax the bus compression (target LRA of about 3.5-4 LU) so accents rise above the bed.

VERDICT: REWORK
