# Judge: AUDIO, CAPTIONS & DELIVERY, preview1 (gas-v1-preview.mp4, 31.1 s)
Judged ~2:50am, 2026-12-11. This is the first round, so there are no earlier defects to re-check.
Per the coordinator note, I did not grade resolution, noise, missing shadows, motion blur or look numbers. For the look, director/STATUS.md (LOOK) is the source.

## Evidence (everything is in `judging/audio_p1_work/`)
- Boards:
  - `cand_a/b/c.jpg`: candidate at 2 fps, captions burned in.
  - `ref_a/b.jpg`: Disney at 2 fps.
  - `strip_*.jpg`: 10 fps around every SFX event (drop, rainhit, river, whip, pipe, flaps, bend, drop2).
  - `drop_zoom.jpg`: nozzle tip at 10 fps.
  - `bend30.jpg`: the bend at 30 fps.
  - `cap_crops.jpg`: caption band at the 8 riskiest moments.
- Gate runs:
  - `sync_bed.txt` + `ev_dir_sync.json`: sfx_sync.py run with the director's events.json against sound/sfx_bed.wav, tolerance 2 f.
  - ebur128, silencedetect and astats on the muxed track (`cand.wav`).
  - Voice-over-bed per line: master = 3.0·vo + bed fit, lag 1 ms.
  - Pause and F0 (autocorrelation) on vo.wav and on Disney's demucs vocal stem.
  - Band-luma comparison against Disney.

## Measured vs reference
| item | ours | ref (Disney / core-6) | verdict |
|---|---|---|---|
| Integrated loudness / LRA / true peak | −9.9 LUFS / 1.4 LU / −1.0 dBFS | core −9.85 / 1.9 | OK |
| Silences > 150 ms (−60/−50/−40/−35 dB) | 0 / 0 / 0 / 0 | bed active 94% | OK |
| Voice start / tail after last word | 0.00 s / 0.41 s (voice ends 30.69 s) | 0.04 / 0.36 | OK |
| Pace / F0 | 89 w in 30.69 s = 174 wpm / 163 Hz | 173.9 / 165.8 | OK |
| STT check | exact on every noun ("Katrina", "Rita", "roof's own rain") | | OK |
| Pauses (−40 dB, ≥ 80 ms) | **17 pauses, 2.75 s total, max 0.25 s** | Disney 6 pauses, 1.03 s, max 0.36 | choppier |
| Sentences / words per sentence | 8 / 11.1 | Disney 4 / 24; core 16 | list-like read |
| Voice over bed per line (dB) | 12.4, 15.8, 15.4, **11.4**, 13.2, 15.2, 12.4, 12.7 | core 15.65 (Disney 10.9) | L1/L4/L7 a little low |
| SFX onsets | 27 per 31 s (sound report: 8.7 / 10 s) | 5.4 (Disney 7.6) | OK, dense |
| First SFX | 0.17 s (nozzle clunk) | 1.28 (Disney 0.56) | OK |
| Bed short-term loudness, calm L2 (4–6 s) vs hurricane L7 (23–28 s) | **−23.3 vs −22.5 LUFS (+0.8 dB)** | Disney hook act 13.9 SFX / 10 s | storm does not escalate |
| Captions | 35 cards, 2.54 w/card, median 0.80 s, centre ≈ 0.77 H, Tahoma Bold white, outline + shadow | 2.44 / 0.77 s / 0.768 | OK |
| Caption onset vs word onset | 0–1 f on all 35 (cards.json vs vo.words.json; the gaps check against silencedetect) | | OK |
| Caption band background luma, median of frames | 0.49 (13 of 62 frames > 0.6) | 0.53 (14 of 71) | OK; every card legible in `cap_crops.jpg` |

### SFX-to-picture sync
The automatic gate passes 5 of 21. Its picture detector is unreliable on a camera that moves 99.8% of the time, so it picked camera motion, not the event. I checked every event by eye on the 10 and 30 fps strips:

| event | picture (seen) | sound onset (sfx_bed) | delta | note |
|---|---|---|---|---|
| nozzle clunk | nozzle leaves the filler 0.0–0.4 | 0.17 | plausible | |
| drip "drops" | **no visible drop at 1.37** (`drop_zoom.jpg`) | 1.37 | n/a | **sound for an invisible event** |
| splash 1 | sheen appears 2.90 | 2.88 | −0.6 f | PASS, but it lands **inside the caption band** under "often hit" |
| rain hit | rain on the sheen 10.60 | 10.66 | +1.8 f | PASS |
| grate | dive 11.83 | 11.81 | −0.6 f | PASS |
| river splash | plume 12.80 | 12.82 | +0.6 f | PASS |
| whip L5 | dark whip frame 14.40 | whoosh peak-synced | OK | |
| gutter (gain −7 dB, the loudest cue) | no gutter or lip spill readable; the roof is a white noise sheet | 14.94 | n/a | sound for an unreadable event |
| pipe water hits bend | pipe bottom and bend not in frame 16.8–17.4 | 17.19 | n/a | **sound for an invisible event** |
| rust creak | rust visible 19.5+ | 19.80 (on "rust") | OK | |
| fascia slap 1 (L7's loudest transient, −11 dB rms) | no readable panel tearing; a green edge sits at the top-left corner | 22.97 | n/a | **loudest storm sound on an invisible event** |
| fascia flap 2 | not readable | 24.14 | n/a | |
| column bend | buckle starts **25.35**, ends 25.60 (`bend30.jpg`) | **25.55** | **+6 f** | **FAIL**, and quiet (−19 dB rms, 8 dB under the slap) |
| rewind | 28.27 | 28.29 | +0.6 f | PASS |
| drip 2 | **nozzle out of frame at 29.16** | 29.16 | n/a | sound for an invisible event |
| splash 2 | sheen 29.80 | 29.77 | −1 f | PASS, but tiny, in the caption band, and gone by the tilt-up at 30.1 |

The audio was mixed at 12:40am to PLANNED frames (sound/STATUS.md: "final re-sync pending"). It was never re-run on the director's events.json (2:09am) or on this render.

## Sub-scores (1–10 against Disney / core refs)
| criterion | score | why |
|---|---|---|
| Narration: timbre, pace, clarity | **7** | F0, pace, start, tail and STT are all on target. The cadence is staccato: 17 micro-pauses, 8 short sentences, and every sentence ends on the same full fall (85–105 Hz; the comma "drain," too). The payoff "All to keep…" gets the same 0.18 s gap as every line, so it does not land as the payoff. |
| Mix, loudness, bed | **8** | Loudness and LRA match the core medians. The bed is continuous with no gaps. Voice sits 11–16 dB over the bed. There is no music, which matches the refs. |
| SFX design and dynamics | **6** | Real recordings at good density. The hurricane is only +0.8 dB over calm rain. The climax (column collapse) is 8 dB quieter than a fascia slap nobody can see. |
| SFX-to-picture sync | **6** | 8 of 9 visible impacts are within 2 f. The bend is +6 f late. 5 cues (drip ×2, gutter, pipe bend, fascia slap) sound for events that are not visible. |
| Captions: style, timing, legibility | **8** | Tahoma-like white with outline and shadow, ~0.77 H, 2.5 w/card. Every card is legible, even over the white roof and pastel tube. Onsets are 0–1 f off the words. Weak points: hero splashes land under the text at 2.9 s and 29.8 s, there are trailing commas the refs don't use, and the text is ~10% bigger with a thicker outline (deliberate). |
| Word ↔ picture sync (noun on screen when spoken) | **6** | "drops" (1.36) has no drop. "So the roof's" plays over the river (13.52–14.33). "a pipe" (16.16) shows only faint x-ray lines. "drops" at 29.76 shows for ~0.4 s and is tiny. |

**Lens score: 6.5. VERDICT: REWORK.**

## Defects (timestamp, what, why it matters, root cause)
1. **1.0–3.1 s and 28.9–30.1 s: the hero drop is invisible.** It is about 9 px wide, and the nozzle leaves the frame. The splash lands inside the caption band. We hear "drops", a drip and a splash but see a red car door. The hook and the loop both hang on a drop nobody sees, so the hook fails sound-off. Root cause: **staging**, with **captions** as a secondary cause.
2. **22.9–25.6 s: the storm act's sound does not tell the story.**
   - The bed is only +0.8 dB over calm rain, so "Hurricanes" sounds like the same rain.
   - The loudest storm transient (the fascia slap at 22.97) is tied to a peel that is not visible.
   - The column collapse, the climax, is 8 dB quieter and lands 6 f after the buckle starts (25.35 → 25.55).
   - Effect: the viewer hears the wrong event as the big one, and the collapse feels soft.
   - Root cause: **audio** (mix hierarchy and sync) plus **staging** (the peel is not visible).
3. **Whole film: the audio was never re-synced to the rendered events** (mixed to planned frames). That gives the +6 f bend and the cues on events that moved or stayed off-screen: the pipe bend at 17.13, the gutter at 14.63, and drip 2 at 29.16 with the nozzle out of frame. Sound without a picture reads as noise, and stops reading as cause and effect. Root cause: **audio** process (lesson 27: final_sync.sh must run on the render).
4. **13.52–14.33 s: "So the roof's own…" is spoken and captioned over the river.** The whip to the roof lands about 0.6 s after "roof's" (13.76). The noun is on screen only after it is said, which blurs the act turn ("So") that hands over to the second layer. Root cause: **timing** (camera break key vs word).
5. **16.0–17.4 s: "a pipe hidden inside the columns".** The pipe and its water are not readable: only faint double lines. The water-hits-bend splash plays for an off-frame bend. This is the central reveal, and you hear it without seeing it. Root cause: **staging** (x-ray contrast and framing).
6. **Delivery cadence.** 17 pauses vs Disney's 6, and 11-word sentences each ending on a full fall. There is no extra beat before the payoff at 28.24 (0.18 s, the same as every gap). The result sounds like a list of facts, not one flowing reveal, and the last line lands flat, which weakens the loop. Root cause: **script/audio** (TTS take and tighten settings).
7. **Minor:**
   - Trailing commas in cards ("When you fill up,", "the storm drain,", "Katrina and Rita,"). The refs drop punctuation.
   - Cards held 1.5–1.6 s ("Katrina and Rita,", "with pipes inside") against the ref median of 0.77 s.
   - Voice over bed is 11.4 dB in L4 (rain burst and culvert) against the target of ~15.7.
   - Root cause: **captions/audio**.

## Director's known weaknesses: confirmed or rejected (audio/caption/delivery view)
1. Look numbers off: not my lens. Caption band luma is no worse than Disney's, and every card stays legible. **No caption impact.**
2. L8 splash small and low, and L1 nozzle leaves the top of frame: **CONFIRMED.** The director missed that the L1 drop is also invisible at "drops" (1.36) and that the L1 splash (2.9 s) lands inside the caption band too.
3. Grate in the caption band at f346, and the pastel tube: **CONFIRMED but harmless for captions**. "the storm drain," stays legible (`cap_crops.jpg`).
4. Outfall dark at f377–378: **CONFIRMED** (12.5 s). The audio gush covers it, so it is minor for sound.
5. Roof gutter hidden: **CONFIRMED**, and worse for audio. The loudest cue in the mix (gutter_metal, −7 dB gain) belongs to it.
6. L7 fascia peel small at the top-left: **CONFIRMED and under-rated**. It carries L7's loudest transient, so the sound points at nothing.
7. Rain streaks as sticks: visual. Not graded.

The director missed four things in my lens:
- The audio was never re-synced: the bend is +6 f late.
- The hurricane has no loudness escalation (+0.8 dB) and its sound hierarchy is inverted.
- "So the roof's" plays over the river.
- The narration is choppy, with a flat payoff.

## The 3 changes that would raise the score most
1. **Stage every sounded event so it can be seen, above the caption band (< 0.70 H), on its word.**
   - Make the drop large and in frame at "drops", both at 1.36 and at 29.76, with each splash held ≥ 0.5 s.
   - Show the fascia peel in frame, and show the pipe water hitting the bend in the x-ray.
   - Otherwise delete those cues.
2. **Rebuild the L7 sound hierarchy and re-sync to the render:**
   - Swell the storm bed +6–8 dB from 22.1 s, with sidechain ducking under the voice.
   - Start the column groan at the buckle (25.35 s) and make it the loudest transient of the act.
   - Bring the fascia slap down ~6 dB.
   - Run sound/tools/final_sync.sh on the final render so every visible impact lands within 2 f.
3. **Fix the word ↔ picture handoffs and the delivery:**
   - Land the L5 whip on "roof's" (13.76).
   - Re-tighten the voice: merge micro-pauses inside sentence pairs and give "All to keep the rain off a few drops of gas" a 0.35–0.45 s lead-in beat, keeping total length by stealing time from inner gaps.
   - Remove the trailing commas from the cards.

VERDICT: REWORK
