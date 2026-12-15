# While you were away: gas-station Short ("Why does the gas station look like that?")

Finished 6:12am, Dec 12. The topic is the canopy only: the roof keeps rain off spilled fuel drips (stormwater rules). Its own water
runs down a pipe hidden inside the columns, and that pipe can rust a column from the inside (NIST, Hurricanes Katrina and Rita).

## Best cut (final, full quality)
- **Final:** https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/28cc17f1-415f-4573-956c-3961a4bbb176.mp4
- **Side-by-side (reference left, ours right):** https://d2ol7oe51mr4n9.cloudfront.net/user_3CLP1T9itUlt8gUuVdWcUwdF50D/e8dea84f-335a-4b5a-b0f1-116a0756f6df.mp4
- Specs: 1080x1920, 30 fps, 933 frames, 31.1 s, −10.9 LUFS, peak −1.8 dB.
- Sound: 12 of 12 impact sounds land within 2 frames of their picture event.
- Local file: `renders/gas-v3-final.mp4`.

## Scores (independent judges, 1-10 vs the Zack D. Films reference)
| version | visual | motion | audio | mean |
|---|---|---|---|---|
| v1 preview | 4 | 5 | 6.5 | 5.2 |
| v2 preview | 5 | 6 | 7.3 | 6.1 |
| v3 preview | 6 | 6 | 7.5 | 6.5 |
| **v3 final** | **6** | **6** | **7.5** | **6.5** |

- All three verdicts are REWORK (SHIP needs every lens at 8 or higher).
- The fix loop stopped after v3 because of the plateau rule: the mean rose only +0.4, under the +0.5 threshold.
- The full-quality render is cleaner (render-fidelity 7), but it is the same edit, so the scores held.

## Credits
| phase | credits |
|---|---|
| Voice takes, images, dispenser 3D, misc (mostly before the cost rules) | 93.4 |
| Rigged driver (Meshy) | 38 |
| v2 render benchmark | 4.1 |
| Final render | 141.5 |
| **Total** | **277.0** |

- Final-render breakdown: 5.9 for the over-budget v3 test, 124.2 for 6 boxes, 11.4 for assembly.
- Balance: 366.6 at the start, **89.6 now**.
- Every GPU box is stopped.

## Decisions made for you
Full table, with how to reverse each one, in CHECKPOINT.md under "Decisions made for you".
- I generated a rigged modern driver (38 cr) because there was no free person model.
  - The rig has no finger bones, so I added two and solved the grip in code.
- I re-timed the voice instead of buying a new take, and cut the fascia-peel beat.
- I did a full v2 rebuild instead of rendering v1, and judged on the local preview instead of a cloud 720p preview (saved ~155 cr).
- I stopped after v3 at the plateau and spent the credits on one final render.
- **The rain shader was changed for the final render.**
  - v3 as built cost 29 s/frame on the cloud, which is ~535 cr for the film; we had ~225.
  - The cause was two "blended" see-through rain materials. I made them dithered with real opacity, which brought it to 6 s/frame.
  - The look is nearly identical, though the storm rain is slightly softer.
  - The unchanged scene is `director/gas_v3.blend`; the rendered one is `director/gas_v3r.blend`.

## Needs you
- **Whether to do one more fix pass.**
  - `V4_PLAN.md` has the ranked fixes, estimated at about +0.5 to +0.7 per lens.
  - Most of them are camera and timing changes in two stretches (9.4–14.4 s and 25–30 s).
  - A partial re-render of about 250 frames at the new 6 s/frame costs about 40–60 cr, which fits the 89.6 left.
  - Fixes to the grade or the storm would need a full render (about 130 cr), which means buying plan credits (~2¢ each, rather than ~5.5¢ top-up packs).
- **Publishing.** I didn't upload or post anything anywhere except the private CDN links above. Nothing was committed to git.

## Top improvements left
1. **Rebuild the "what if there were no roof" moment (9.4–14.4 s) as one readable shot, timed to the words.**
   - Now: the camera flies into the ceiling, a top-down blur reads as a blizzard, and the grate and river land 0.5–0.9 s after their words.
   - Fix: one elevated wide where part of the roof lifts away and rain hits the drops, then a slower dive to the grate, landing on "drain" and on "river".
   - All three judges ranked this first: about +0.7 visual, +0.7 motion, +0.35 audio.
2. **Make the collapse and payoff physical (25–30 s).**
   - Film the bent column from outside, at 20% or more of the frame width, with the roof corner dropping.
   - The see-through view should show the pipe on "pipes inside".
   - The payoff should be a higher wide, held at least 1.5 s, showing every pipe.
   - Estimate: about +0.5 to +0.7.

Also logged in V4_PLAN.md: a stray roof cylinder casting a shadow, a fuel flap that opens and closes between shots, and the
list-like narration (15 pauses).
