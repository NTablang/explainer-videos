# While you were away: "Husband daycare" Short (Hamburg Männergarten, 2003)

**The best cut is v2d: 33.1 s, 1080x1920, 992 frames.**
- **v2d (ship this):** https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/ec24f37e-1b84-4232-8797-ad7b77f39f01.mp4
- v2d = v2c picture (byte-identical video) + the audio judge's 4 zero-credit mix fixes: hand-clasp sounds -12 dB (no clasp is visible), the beer thump became a soft clink, the orphan shop bell is gone, and the RC car sound moved 0.13 s earlier. Loudness is -10.0 LUFS, true peak -1.3 dBTP.
- v2c (same picture, v2 mix): https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/bc5700ae-99f5-45bc-9848-c1d2b2f48e43.mp4
- v2c = v2 with one safety fix at 24.4-25.3 s. In v2, Uwe's hand rested on the minder's backside, which reads as groping; the visual judge caught it. I re-rendered only those 49 frames and checked them at full res.
- v2 (judged in review 2): https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/bb3ea026-dba8-4807-a1c4-fa74a3f4d5cf.mp4
- **Side-by-side (the reference "How Actors Made Shopping Carts Popular" left, ours right):** https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/d4f615bb-c0b2-4c4a-b02d-0fdef73a4bed.mp4
- Local copies: `renders/husband-v2d.mp4`, `renders/side-by-side-v2d.mp4`
- v1 (720p preview, review 1): https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/26ae5e31-739b-436a-8269-8601b54a87b2.mp4

## Judge scores (2 reviews, as you capped)
| lens | v1 preview (review 1) | v2 final (review 2) |
|---|---|---|
| Visual fidelity and object truth | ~5.5 (8 of 15 words shown) | ~6.1 (7 fixed, 9 partly, 6 not fixed, 0 worse) |
| Motion, camera and cadence | ~5.9 (5 of 12 words failed) | 6.0 (4 fixed, 5 partly, 2 not fixed, 1 worse: the hip hand, now fixed in v2c) |
| Audio, captions and delivery | 6.7 | 7.3 (5 fixed, 2 partly, 4 not fixed) |
Verdict: REWORK on all 3 lenses (the bar is 8 on every criterion). Since you capped it at 2 reviews, I stopped here and shipped the best cut. Reports are in `judging/*-preview1.md` and `judging/*-r2.md`.

## Credits
- **~342 spent overnight** (368.5 → 27.0):
  - 3 Meshy rigs: 114
  - v1 preview render: ~85
  - v2 1080p render: ~89
  - v2c safety fix: 12.75
  - box idle time + voice + images: the rest
- **27.0 credits left.**

## Decisions made for you (all reversible)
- **Script:** I rewrote it around the retention-engine study. v6 words + v8 picture plan.
- **Voice:** ElevenLabs "Alex" take 8 (recommended pick).
- **Budget:** your 2 reviews became v1 = a 720p preview, then v2 = one 1080p/16-sample render. There weren't enough credits for a 32-sample final plus a v2.
- **v2 fixed the v1 judges' root causes:**
  - hero props at each stressed word
  - the camera no longer goes through walls or the crowd
  - the payoff shows 6 reporters shooting
  - the coin, tick and badge volumes
  - the RC car timing
- **v2b dropped:**
  - A late fix tried to make the men clearly hold her hands at ~23 s ("their hands"). The check still showed no clasp; it looked worse than v2, so I shipped v2.
  - The v2b files are kept in `director/v2b/`.

## Needs you
- **Credits are low (27.0).** Another full render needs ~90. Plan credits (~2¢ each) beat top-up packs (~5.5¢).
- Nothing else. Publishing is up to you.

## What would most improve it
1. **Make the hand-hold real (f640-800).** All 3 judges named this: on "just took their HANDS" she stands in an A-pose holding nobody. Fix: bent elbows, child-of grips from her hands to the men's hands, and a side-on camera. Test at 270x480 first (lessons in the skill: PLAYBOOK 62).
2. **Keep bodies off the lens.** For ~3 s in total, a walker's back or jeans fills over 60% of the frame (15.1, 23.7, 25.6, 29.4 s). Fix: a camera gate of ≤ 30% occluder per frame, and route Uwe's walk-on behind the desk.
3. **Put the props on the words.** The beers should land on the desk in frame (14.9 s). The "receipt" should be a readable "17" ticket, not the €10 note (3 s). Klaus should look scared too on SCARED.
Each needs about 30-90 credits of re-render (partial re-renders via the shared /workspace frames are cheap).
