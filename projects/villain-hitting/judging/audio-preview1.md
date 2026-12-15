# Judge: AUDIO, CAPTIONS & DELIVERY (preview1)
Candidate: `renders/villain-v1-animatic.mp4` (32.23 s, 1080x1920, 30 fps, AAC 48 kHz stereo). Judged 2026-12-13, about 3:00pm.
Previous rounds: none (first round), so there is nothing to mark FIXED or NOT FIXED.

## What I measured (all working files in /tmp/jaudio)
- **Loudness** (ebur128 on the muxed audio): I −10.7 LUFS, LRA 1.5 LU, TP −1.2 dBFS. Refs: −10.65 / 2.15 median.
- **Gaps** (silencedetect, −45 dB, 0.15 s): none.
- **ASR** (Parakeet `kit/words.py` on the muxed track): 87/87 words correct, with every word onset within 0.08 s of `vo.words.json`.
  - 162 wpm (refs: 152 median, grilled ice 169).
  - The tail after the last word is about 0.31 s (refs 0.36–0.57).
- **Captions** (`cards.json` vs the ASR, plus visual checks of 2 fps boards and full-res crops):
  - 36 cards, 2.42 words per card, max 4, median 0.867 s on screen.
  - Each card starts on its first word, with 0 lead or lag.
  - White, bold, sentence case, outline plus shadow, centre at about 0.78 H.
  - Legible on the red cloth, the grey brick, the banknote and the dark pavement (crops at 3.8 s, 4.6 s and 25.0 s).
- **Sync**:
  - I ran `sfx_sync.py` against `director/events.json` with `--audio sound/sfx_bed.wav`: **8/32 events in sync** (tolerance 2 frames).
  - Its picture detector is noisy under a moving camera, so I also checked every strike by hand. I compared the director's `shoe_min_z` contact frames to the cue times in `sound/cues.json`, and confirmed the contacts on 10 fps strips.
- **SFX density** (onsets per 10 s from report.json, cross-checked with demucs flux):

  | window | A_rms_jump | demucs flux |
  |---|---|---|
  | 0–10.4 s | 30.8 | 18.3 |
  | 10.4–19.8 s | 19.1 | 9.6 |
  | 19.8–23.1 s | 3.0 | 3.0 |
  | 23.1–26.9 s | **0** | **0** |
  | 26.9–end | 9.4 | 3.8 |

- **Distant-slap prominence** on the SFX stem: 1–3 dB above the bed. The hook slaps are 20 dB above it.

## ROOT-CAUSE FINDING: the "re-time to the measured animatic" did not happen
- `sound/work/keys_used.json` says `source: director/events.json (measured animatic)`, but every key still holds its PLANNED frame:
  - slaps 10, 25, 40, 55, 72, 90, 111 | 150 … 311
  - banknote 130, can_drop 529, burn 570
- **Why:** none of the director's event names match the sound keys.
  - The director writes `shoe_strike_f8 … f960`, `note_lands`, `paper_man_rips`, `fat_wedged_bite`, `tiger_into_can`, `fire_whoomph`, `incense_burns_down`, `whip_yaw_*`.
  - `build_cues.py` only accepts `slap_NN`, `banknote`, `rip`, `fat_wedge`, `can_drop`, `burn`, `yaw6_peak` and similar.
  - Zero overrides were applied, and the label is set anyway.
- **The "PASS 24/24, 0 off > 2 f" self-sync check is circular.** It tests the cues against `events_plan.json`, which is generated from the same planned keys.
- **The strike counts also differ.** The animation has 8 strikes in line 1, 12 in line 2 and 4 in the closing loop (24). The sound has 7 + 11 + 1 (19).

**Strike sync** (director contact frame vs cue; + means the sound is late):

| line | strike frames → frames off |
|---|---|
| L1 | f8 +2, f23 +2, f38 +2, **f52 +3**, **f66 +6**, **f81 +9**, **f96 SILENT**, f111 0 |
| L2 | f150 0, f164 +1, f179 +1, f194 +2, **f209 +6**, **f220 SILENT**, f231 0, f246 +2, **f261 +4**, **f276 +5**, **f291 +5**, f311 0 |
| Loop | f915 0, **f930 SILENT, f945 SILENT, f960 SILENT** (all three swings are visible at 30.95, 31.45 and 31.95 s on the 10 fps strip) |

- **Strikes: 12/24 in sync, 7 late by 3–9 frames, 5 silent.**
- **Tin can:** the tiger drops into the can at about 17.95 s (strip), but `tin_can_fall` sounds at about 17.69 s, roughly 8 frames early.

## Defects (timestamp · what · why it matters · root cause)
1. **0.0–10.4 s and 30.4–32.2 s · strikes drift off the shoe and 5 swings are silent** (table above).
   - Why it matters: the hook's only promise is "you hear every hit". Late or missing slaps make the shoe feel weightless, and the visible ending swings play in silence.
   - Root cause: **audio** (re-time key mismatch, plus a false "measured" label and a circular gate).
2. **10.33 s "rips" · the paper-rip SFX plays, but the paper man is still whole** on the 10.3–11.5 s frames.
   - Why it matters: sound and caption promise a tear the viewer cannot see, which breaks trust in the mechanism.
   - Root cause: **mechanics** (no tear animation). The audio is correct to the script.
3. **12.2–12.9 s "pork fat" · squish and greasy-rub SFX with no hand and no fat in frame** (only the tiger, brick and can are visible).
   - Why it matters: sound for an invisible action reads as noise. The fat itself is never shown, so "too full to bite" is unexplained.
   - Root cause: **staging/mechanics**.
4. **4.97–10.3 s (line 2) · 11 slaps are heard, but the paper man is visibly hit only about 3 times.** Most swings land at the frame-left edge or above the frame, and the paper man stays untouched.
   - Why it matters: you hear a beating you don't see, and the line "she beats a paper man" isn't shown landing.
   - Root cause: **staging** (the strike lands outside the hero), with audio stacked on top.
5. **0–10.4 s · hook SFX density is 18–31 per 10 s** (one slap every 0.5 s for 10 s). Refs: hook acts 8.6–14, densest 14.4.
   - Why it matters: an unbroken metronome of identical slap+kick+swish layers turns into wallpaper by second 5. There are no accents on the stressed words beyond 4 smack layers.
   - Root cause: **audio** (cue design).
6. **23.1–26.9 s "hundreds queue here for hours" · 0 detectable onsets.** The 6 "distant slaps" sit 1–3 dB above the bed and are effectively inaudible. The row of grandmas is too small to read as swinging.
   - Why it matters: refs do drop to 0–4 per 10 s in calm acts, so this is fine as a calm act. But the one sound that ties the queue to the ritual is lost.
   - Root cause: **audio** (gain) and **staging**.
7. **29.53 s · the stamp_press plus thud_deep (the loudest SFX peak on the stem, −7.8 dB) fires over a plain street with no card.**
   - Known gap. If the card isn't composited before the final, this becomes a sound with nothing on screen. Mute it or tie it to the card.
   - Root cause: **captions/composite**.
8. **Caption-to-picture agreement.** These cards name something the frame does not show:
   - "a grandma" (2.0–2.7 s): only an arm blur; her head is off-frame
   - "touches them" (5.9–6.9 s): no client in frame
   - "pork fat" (12.2 s)
   - "rips" (10.3 s)
   - "Every March" (23.1–24.2 s): whip blur, and the calendar shows only "5", with no readable MARCH

   The captions themselves are correct. The words land on empty picture.
   - Root cause: **staging** (other lenses own the fix; it's noted here because the captions underline the mismatch).

Not verified (no playback on this machine): the slap timbre by ear. The cue notes say a "newspaper slap + shoe kick" layer may read as paper more than leather.

## Scores (1–10 vs refs; 10 = indistinguishable from the best ref)
| sub-criterion | score | evidence |
|---|---|---|
| VO delivery and intelligibility | 8 | ASR 87/87, 162 wpm, per-line voice over bed +13.3–16.8 dB, tail 0.31 s |
| Mix: loudness, bed continuity, no music | 8 | −10.7 LUFS / LRA 1.5 / TP −1.2, 0 gaps, the bed runs throughout |
| SFX-to-picture sync | **3** | 12/24 strikes within 2 frames, 5 silent, 7 late by 3–9 frames; tin can about −8 frames; "measured" label false |
| SFX meaning (every sound has a visible cause, and every visible event has a sound) | **4** | rip and pork fat with no event; slaps with no visible hit in line 2; 3 silent visible swings; inaudible distant slaps; stamp with no card |
| SFX rhythm and density vs refs | 5 | hook 18–31 per 10 s vs the refs' 8.6–14, with no accent shape |
| Caption style, size and position | 9 | matches the spec (0.78 H, outline and shadow, sentence case, no box) and is legible on every plate checked |
| Caption timing | 9 | every card starts on its word (0 lead), with 2.42 words per card |
| Caption-to-picture agreement (first-time viewer, sound on) | **4** | 5 key cards land on picture that doesn't show the noun |

## The 3 changes that would raise the score most
1. **Fix the re-time at its root.**
   - In `build_cues.py`, map the director's names to the sound keys:
     - `shoe_strike_fN` builds the slap list from the director's own count (8 + 12 + 4)
     - `note_lands` → banknote
     - `paper_man_rips` → rip
     - `fat_wedged_bite` → fat_wedge
     - `tiger_into_can` → can_drop
     - `fire_whoomph` → burn
     - `whip_yaw_left/back` → yaw6/yaw7
   - Make it **exit non-zero** when events.json exists but under 90% of its events map to a key.
   - Make the gate run `sfx_sync.py` against `director/events.json` (the director's truth), not against the plan sound generated itself.
   - Add the 5 missing slaps: f96, f220, f930, f945, f960.
2. **Make every SFX have a visible cause.** Either the picture gets these, or the matching SFX is cut:
   - a visible tear at 10.3 s
   - the pork-fat strip and fingers in frame at 12.2 s
   - shoe-on-paper-man contacts in line 2

   Raise the distant slaps by about 6–8 dB, or cut them. Gate the stamp SFX on the card.
3. **Shape the hook rhythm.** Thin the line-1/line-2 strikes toward about 12–14 per 10 s, or vary them:
   - alternate heavy and light strikes
   - put the heavy smack layer on "grandma", "beat", "shoe", "paper man" and "rips"
   - add one breath of no strike under "But she never touches them"

   This turns the metronome into accents that track the words.

VERDICT: REWORK
