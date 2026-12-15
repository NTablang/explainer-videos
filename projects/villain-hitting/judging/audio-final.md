# Judge: AUDIO, CAPTIONS & DELIVERY (FINAL)
Candidate: `renders/villain-v4-final.mp4` (1080x1920, 30 fps, 967 frames, 32.23 s, AAC 48 kHz stereo). Judged 2026-12-13, about 9:10pm.
Side-by-side: `renders/villain-v4-final-sbs.mp4` (grilled ice LEFT | ours RIGHT; its audio matches the candidate, r = 0.9996).
Earlier rounds: `judging/audio-preview1..4.md`. Polish notes: `sound/STATUS.md` "V4 POLISH". Gags: `script/GAGS.md` (G1 only).
Scratch: `judging/_audio_final/`:
- boards: `board2fps_0/1.jpg` (all 65 half-second frames, captions readable), `board_sbs.jpg`
- strips: `s_note`, `s_271`, `s_rub`, `s_bite`, `s_halves`, `s_next` (crane: paper man, coach, far strikes), `s_7b`, `s_card`
- data: `cand.words.json` (ASR), `sep/` (demucs), `parity.py`, `levels.py` → `levels.txt`, `sfx_sync.txt` / `events_sync.json`, `st/` stills

Frame convention: F = director frame; t = (F−1)/30.

## What I measured
- **Mux = the polish master.** Candidate audio vs `sound/master.wav` (md5 a5b69248): lag 0, r = 0.99992, residual −38 dB (AAC).
  - Note: `renders/villain-v4-final-cloud.mp4` carries the OLD V4 master (r = 0.99987 vs `work/v4_deliverables/master.wav`). Do NOT ship that file.
- **Loudness** (ebur128): I −10.7 LUFS, LRA 1.5 LU, TP −1.3 dBFS. Refs −10.65 / LRA 2.15. silencedetect (−45 dB, 0.15 s): no gaps.
- **ASR** (Parakeet, raw on the mux): 87/87 words correct; every onset within 0.08 s of `vo.words.json`. Voice starts 0.00 s.
- **Demucs parity:** VMB 17.9 dB.
  - Worst 0.5 s window is **7.2 dB at 30.0–30.5 s** (p4: 4.5). The next worst are 8.8 (22.5 s) and 10.6 (9.0 s).
  - Flux onsets: 23 = 7.14 per 10 s (ref median 5.52).
  - Per line: L1 5.7, L2 6.7, L3 3.7, L4 12.8, **L5 5.9 (was 0)**, L6 8.0, L7 9.3.
  - Gaps: 4.93 s (12.43–17.36, see the L3 note), 2.74 s, 2.69 s.
- **Per-event levels** from the stems (`levels.txt`; 10 ms RMS peak; rise = over the local bed):
  - hook and L2 strikes: −8.0 to −11.4 dBFS (+21..+25). **F271 is now −8.0 dBFS (+25), the loudest in L2.**
  - banknote F128: −18 (+15)
  - rubs F391–436: −15.3..−15.8 (+9.3..+10.9)
  - bite F470: −13.7 (+16.5); halves F520: −12.3 (+19); can and fire F569–570: −11.8 (+14)
  - fresh paper man F653: −16.4 (+12, but it shares the window with the crane whoosh)
  - **crane-wide strikes F668 / F682: −14.1 / −15.1 (+6.3 / +11.6)**
  - coach F675: −25.7 (−2 vs the local bed)
  - queue accents: −13.8..−17.1 (+11..+13)
  - 7a: −16.0 / −15.3 / −14.8 (+14..+18); stamp −9.4; F897 −11.8; F915 −10.8
- **Sync.**
  - `sfx_sync.py` (director `events.json`, `--audio sfx_bed.wav`, tol 2 f): 33/73 PASS. Every shoe strike passes at ≤ 0.5 f; `note_lands` +0.6 f; `tiger_into_can` −0.1 f.
  - The FAILs are the known detector problem: `events.json` still holds the old pre-polish frames for bus/next_man, and on rubs/bite/halves the detector locks onto camera sway. So I checked those by eye on the final-render strips:

| event | picture (final render) | sound onset | Δ |
|---|---|---|---|
| banknote lands | in the air F125–127, flat on the cloth F128 | 4.24 s = F128.2 | **0** (was +6..7) |
| F271 macro strike | the shoe flattens the paper man F271 | 9.00 s | 0 |
| rub strokes | the fist nudges the tiger 6 times, F391–436 | on the director frames, all six +9..+11 dB | ±2 |
| bite (jaw snaps open on the fat) | F469–470 | 15.58 s = F468.4 | −1.5 |
| halves into the jaw | F517–520 | F520 | 0..+1 |
| fresh paper man | dropped in motion blur F645–653 | F653, inside the crane whoosh | 0 (masked) |
| crane-wide strikes | grandma's shoe down F668 / F682 | 22.24 / 22.70 s | 0 |
| heritage card | faint F887, half F888, full F889–890 | stamp 29.50 s = F886 | **−1 to first pixel, −3..−4 to full card** |
| 7b close / loop | F896–898 / F915–916 | F897 / F915 | 0 |

- **Captions** (36 cards, every card checked on `board2fps_*`): each starts on its word. Same style and size as grilled ice in the side-by-side, and legible at 1080. The heritage card sits top right, clear of her head; F889–928.
- **Grade** (`measure_still.py`, 8 beat stills): mean 0.37–0.44, p95 0.74–0.87, sat 0.35–0.60. Visual lens; noted only.
- **Loop seam:** the bed steps from −28.3 dBFS (last 0.3 s) to −31.1 (first 0.1 s), a 3 dB step. Unchanged from p4.

## Earlier defects (audio-preview4.md): still present in the final?
| p4 # | defect | status | evidence |
|---|---|---|---|
| N1 | F271 biggest macro strike sounds like a tap (−22.5 dBFS) | **FIXED** | −8.0 dBFS peak, +25 dB over the bed, the loudest in L2, 0 f. Sound order now follows on-screen size. |
| N2 | banknote rustle 6–7 f late | **FIXED** | Note flat F128; onset 4.24 s = F128.2; sfx_sync +0.6 f. |
| N3 | L5 5.4 s with no transient; crane strikes inaudible; fresh paper man silent | **MOSTLY FIXED** | L5 flux onsets at 22.26 / 22.71 s (0 before). Crane strikes +6.3 / +11.6 dB at 0 f. Longest L5–L6 gap 2.7 s. **Residual:** the F653 paper pat sits inside the crane whoosh (pat −16.4 vs whoosh −17..−19 in 5 ms bins), so it is not a separable event. |
| N4 | 3 of 6 rubs silent | **FIXED** | All six are +9.3..+10.9 dB, within 1.6 dB of each other. Two squish trims alternate (0.35 s and 0.7 s), so the texture still alternates slightly, but every stroke is heard. |
| N5 | "heritage → shoe" local VMB 4.5 dB | **FIXED (partly)** | Window is now 7.2 dB; per word "heritage" 10.6 / "shoe" 15.2 dB. ASR reads both. Still below 10 in that window because the F915 loop strike (−10.8) lands in the comma pause. |
| p3-N5 | coach crosses in silence | **NOT FIXED (minor)** | The pass-by swell peaks at F675 but measures −25.7 dBFS, 2 dB *under* the local bed. By ear the coach is silent. The coach barely drifts in frame (F663–690), so it costs little. |
| N6 | picture notes (fat slab, can dip, note with no hand) | n/a (visual lens) | The note still arrives with no hand (F124–127). No sound calls any of these out, which is correct. |
| G2/G3 | T-pose, queue stare and their sounds | **still gone** | None in the frames; no flick/swish gag cues in `cues.json`. |

## NEW defects (all minor)
**M1. 29.50 s (F886) · the stamp sound leads the card.**
- What's wrong: the card is first faintly visible at F887 and full at F889–890. The stamp transient comes 1 f before the first pixel and 3–4 f before the card lands.
- Why it matters: a "stamp press" should hit when the card slams full. 100–130 ms of audio lead is at the edge of what a viewer notices.
- Root cause: **timing** (the stamp was deliberately set to lead "heritage" by 1.9 f, not timed to the card's full frame). Fix: move the stamp to F889, or make the card pop in 1 f.

**M2. 12.4–17.4 s · L3 is the softest stretch (flux 3.7 per 10 s; p4 9.2).**
- What's wrong: the level-matched rubs (+9..+11) and the greasy wash are now even and soft, so the flux detector finds no onset between the fat squish (12.43 s) and the halves (17.36 s).
- Why it matters: every stroke IS audible (per-cue rise ≥ 9 dB, bite +16.5). This is a quieter, steadier texture, not a hole. It's the price of fixing N4.
- Root cause: **audio** (trade-off). Optional: +2 dB on the bite squelch for one clear peak in the line.

**M3. Delivery hygiene.** `villain-v4-final-cloud.mp4` has the pre-polish mix. Ship only `villain-v4-final.mp4` (and its sbs).
- Root cause: **delivery**.

## Glitch (G1, the floating shoe arm)
**Score: 8.**
- Played straight, with no extra sound, no caption, and nothing pointing at it.
- At 1080 in the 7b full-body shot (F886–916), the floral forearm rises from her lap and briefly reads like a kick. It stays deadpan: her calm smile, and the strike on "shoe" is frame-exact.
- It doesn't distract from the fact.

## Scores (1–10 vs refs)
| sub-criterion | p3 | p4 | final | evidence |
|---|---|---|---|---|
| VO delivery and intelligibility | 8 | 8 | 8 | ASR 87/87, ±0.08 s. Per line 14–16 dB. Worst window 7.2 dB (was 4.5); payoff words 10.6 / 15.2 dB. |
| Mix: loudness, bed, no music | 8 | 8 | 8 | −10.7 LUFS / LRA 1.5 / TP −1.3; no gaps. Loop-seam bed step 3 dB (unchanged). |
| SFX-to-picture sync | 8 | 8 | **9** | Every strike ≤ 0.5 f; banknote now 0 f; bite −1.5, halves +1. Stamp −3..−4 f vs the full card (M1). |
| SFX meaning (cause ↔ sound) | 7 | 7 | **8** | F271 heavy, all six rubs heard, crane strikes audible, banknote on its landing. Coach still silent; the paper pat is masked by the whoosh. |
| SFX rhythm and density vs refs | 6 | 7 | **8** | 7.14 / 10 s overall; L5 hole closed (longest L5–L6 gap 2.7 s); L7 build intact. L3 is soft and even (M2). |
| Caption style, size, position | 9 | 9 | 9 | Matches grilled ice in the side-by-side; legible at 1080. |
| Caption timing | 9 | 9 | 9 | Every card starts on its word. |
| Caption-to-picture agreement | 7 | 8 | 8 | "queue here" shows the queue; "Every March" shows the MARCH 5 calendar. "rubs pork fat" plays over a fist nudging a tiger that already has the fat in its mouth (visual lens). |
| Glitch G1 | 7 | 8 | 8 | see above |

Mean = 8.33.

## The 3 changes that would raise the score most
All are optional and mix-only.
1. Time the stamp to the card's full frame (F889), or make the card pop in 1 f (M1).
2. Make the coach audible (≈ −20 dBFS swell, +6 over the bed, F663–690). Move the fresh paper-man pat 2–3 f ahead of the whoosh rise, or dip the whoosh under it.
3. Smooth the loop-seam bed step (3 dB, −28 → −31) and give the bite squelch +2 dB for one clear L3 peak.

VERDICT: SHIP (every criterion is ≥ 8. Ship `villain-v4-final.mp4`, not the `-cloud` file.)
