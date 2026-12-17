# While you were away: "Villain hitting" Short (打小人, Canal Road Flyover)

For the later carved-puppet Blender version, see the [remake and production lessons](carved-remake.md). This page records the original production.

**V4 is the shipped cut: 1080×1920, 32.2 s, 967 frames.** Every judge lens improved in every round. No lens reached 8 on every criterion, and the 3-fix-round stop rule ended the loop.

## Links
- **Final cut:** https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/cdfe3440-b558-439c-b9c4-5d298274996c.mp4 (local: `renders/villain-v4-final.mp4`)
- **Side-by-side** (grilled-ice reference on the left, ours on the right): https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/e638c099-afa3-459d-8e0a-f4782ddb739c.mp4
- **v2 preview** (the one you liked for its restraint): https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/6b1a4a95-00b0-42bf-bf3a-38a2056ab79e.mp4

## Judge scores (mean per lens, out of 10)
| Version | Visual | Motion | Audio |
|---|---|---|---|
| v1 preview | 3.9 | 4.4 | ~6.1 |
| v2 preview | 5.6 | 6.0 | 7.4 |
| v3 preview (3 gags) | 6.75 | ~6.9 | ~7.6 |
| v4 preview | 7.1 | 7.25 | 8.0 |
| **v4 FINAL** | 7.2 | 7.25 | **8.33 (SHIP)** |

## Credits
- About **220 cr** in total: voice 12.8, grandma model 38, and 169.3 measured from 2:24pm to the end (537.83 → 368.52).
- Previews: v1 0 (local), v2 43.9, v3 44.3, v4 33.2. Final render 47.9 (4 L40S boxes, about 10 min). These add up to 169.3, matching the measured balance drop.
- **Every GPU box is stopped.** The balance is now **368.52**.

## Decisions made for you
- **Gags:** you said v3 was tacky, so I cut them to one quiet, almost-accidental glitch, the floating shoe arm played straight (G1). The T-pose and the queue stare are deleted. I also rejected a judge's idea for a louder "side-on gap" beat.
- **Final render timing:** I launched it before the preview4 judges reported. V4 was the last fix round, and its picture was locked.
- **Sound polish after the final render:** a mix-only fix list from the audio judge (0 cr), remuxed onto the final picture.
  - The loud hit at 9.0 s was 12 dB too quiet.
  - The banknote sound was 6 frames late.
  - Some rub strokes and wide strikes were silent.
  - The voice was buried under "heritage".
  - To undo it, use `renders/villain-v4-final-cloud.mp4` (render-synced V4 mix).
- **Cast:** the client is the library driver rig re-dressed (no new model). The grandma is one new rigged model, now in the asset library.
- **No new world or caption work in V4:** the judges flagged nothing there.

## Needs you
- Nothing is blocking. Publishing and `git push` are yours if you want them. The asset library was committed locally (09d4aac) and not pushed.

## The 2 things that would most improve it (from the v4 judges)
1. **The hands in lines 3-4:**
   - The pork fat reads as a white bar beside a fist; it should be pinched in the fingers, with the arm coming in from the upper left.
   - A forearm blurs across the lens at 17.0 s.
   - The tiger flies out of the top of the frame before it drops into the can.
2. **Ritual continuity and the "for hours" frame:**
   - A fresh paper man flies onto the brick by itself at 21.5 s, and the can is still in flames at the end.
   - Line 6 ends on mostly empty pavement (the queue is about 5% of the frame); end on a nearby seated waiter instead.
   - Mid-film close-ups are a little dim and warm.

## Final judges (on the shipped 1080p cut)
- **Audio: SHIP, 8.33.** Every criterion is ≥ 8. The polish pass fixed the quiet hit, the late banknote, the silent rubs and the buried "heritage".
  - Optional tweaks: move the stamp sound to f889 (it is 3-4 f early), make the coach audible, lift the bite 2 dB.
- **Visual: 7.2.** Render quality 8.5. At 1080 the fat strip reads as a white plastic band.
- **Motion: 7.25.** Same as preview 4. The camera matches the reference (path, energy and loop all 8). The hand staging in lines 3-4 and the "for hours" frame hold the score down.
- **Ship file:** `renders/villain-v4-final.mp4`. The `-cloud` file has the older mix.
- **Note:** the motion judge's sync tool overwrote `director/events_sync.json`. A copy is in `judging/_motion_final/`. It doesn't affect the video.

Reports: `judging/{visual,motion,audio}-final.md`. Full log: `CHECKPOINT.md`.
