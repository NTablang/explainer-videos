# Script judge: script_v2.md (independent; 12:25am 2026-12-11)

**Baseline.** `ROOT/refs/REFS.md` still does not exist. The baseline is PLAYBOOK §1-2 and GENRE_STATS.md (top-30 and niche),
plus the two refs already measured (disneycastle: 96 w, 35.6 s, FK 9.0; roadillusion: 83 w, 31.2 s, FK 6.7).

**Method.**
- Measured with the measure2.py tokenizer, syllable counter and FK formula: `script/judge_v2_measure.py`.
- Timings assume 168 wpm with no pauses and the voice starting at 0.08 s.
- L7 was checked against the primary source, not only FACTS. I downloaded NIST TN 1476 and extracted its text with PDFKit.
  The passage is on report page 140, PDF page 188.

## Measurements (v2)
| metric | v2 | target | v1 |
|---|---|---|---|
| words | **87** | 85-90 budget; top-30 80 [72-89] | 93 |
| duration @168 wpm | **31.1 s** (165: 31.6; 170: 30.7), plus pauses gives ~31.3-32 s | 30 s [26.8-32.5]; brief 28-33 | 33.2 |
| words per sentence (mean / max) | **10.9** / 13 | 16.4 top-30, 9 niche | 11.6 / 16 |
| FK grade | **3.3** | <= 8 (<= 4 engineering) | 3.3 |
| "but" / "so" per 100 w | 2.3 / 1.15 | top-30 1.1 / 0.4; niche 1.6 / 1.7 | 2.15 / 1.08 |
| "you" family per 100 w | 3.45 | 3.35 top-30 | 3.2 |
| "But" flip | **7.9 s** | 5-9 s | 8.65 s |
| core reveal ("columns") | 20.1 s (65%) | niche 11-61%, with new problems after | 20.8 s |
| twist ("rust") / proof ("Katrina") | 21.9 s (70%) / 24.4 s (78%) | late | 24.0 / 26.9 |
| last line | 27.2-31.2 s, callback "a few drops of gas" to L1 | loop to frame 0 | same |
| CTA | none | 1/30 | none |
| 3+ syllable words | Hurricane, Katrina, engineers, collapsed | 1 technical term | 4 |

## L7 accuracy check (FACTS 3.6, 3.8, verified in NIST TN 1476)
NIST text, verbatim:
> "The failure of canopies supported by a single row of columns over gas stations was widely observed throughout regions
> affected by **both hurricanes**. ... The causes of failure may be weak structural design and poor maintenance. In the first
> case, typical failure modes include the development of plastic hinges at the base of the columns (Figure 4-81), foundation
> pullout (Figure 4-82) ... In the second case, some of the failed columns had internal drainage and might have corroded due
> to maintenance problems. Canopies supported by **two rows of columns showed a better performance** and only in a few cases,
> structural failure was identified."

Both figures are photos from **Port Arthur, Texas**, which was hit by Rita, not Katrina.

- **"engineers found ... columns with pipes inside": SUPPORTED.** NIST's reconnaissance team found failed columns with internal drainage.
- **"collapsed columns": acceptable lay wording for NIST's "failed columns"** (medium).
  - The failure modes include plastic hinges at the column base, i.e. bending over.
  - Haag (FACTS 3.6, DOD4) gives the matching sequence: "columns bend and the canopy tips".
  - The missing "some" is acceptable: the bare plural is literally true.
- **"After Hurricane Katrina": PARTLY MISATTRIBUTED.**
  - NIST reports Katrina and Rita together ("both hurricanes").
  - It does not say the internal-drainage columns were found after Katrina specifically.
  - Its only canopy photos are from a Rita site.
  - **Fix:** "After Hurricanes Katrina and Rita, engineers found collapsed columns with pipes inside." This adds 2 words, for 89 total and 31.8 s @168.
- **L6 -> L7 no longer overclaims.**
  - Read together, they imply that pipe-related rust may help columns fail. That is NIST's own hedged reading: "might have
    corroded due to maintenance problems". L6 keeps "can", so the hedge survives.
  - The two canopies carried across the street are gone from the text.
  - Residual risk is visual only (see L7 below).

## Grades
| # | lens | grade | why (measured) |
|---|---|---|---|
| 1 | Hook | **8** | Voice at frame 0. "When you..." opener (a measured top-30 pattern, 6/30) with "you" from word 2. The situation is in sentence 1. The gap opens by the "But" at 7.9 s. It is still low-jeopardy, comparable to #2 "If you get a splinter...". Frame 0 must show the canopy glow (see L1). |
| 2 | Flip and cadence | **8** | "But" at 7.9 s (mid-band). The cycle is belief, But, consequence, So, But, dated proof (the niche template). 2.3 "but" per 100 w is above both medians but carries real turns. |
| 3 | Clarity | **7** | FK 3.3 and 10.9 words per sentence are excellent. But the picture column still has a word-picture mismatch and an unbridged jump in L4 (below). |
| 4 | Length | **9** | 87 words = 31.1 s, inside the 85-90 budget and the top-30 IQR. It stays at 89 words / 31.8 s with the L7 fix. |
| 5 | Payoff | **8** | Twist at 70-78%, then the ironic callback ending, which loops into L1 ("...a few drops of gas." -> "...a few drops of gas often hit the ground"). No CTA. |
| 6 | Accuracy | **7** | L1-L6 are clean (2.1, 2.2/2.5-2.7, 2.6/2.16, 2.12/2.14, 2.13/3.8). L7 attributes to Katrina alone what NIST reports for Katrina + Rita. It becomes 9 with the fix. |
| 7 | Originality | **9** | SE's "keep you dry" is gone. The hurricane beat is about the hidden pipe, not SE's "sails". No height, lighting, sign, self-service or vapour beat. No overlap with Zack. |

## Picture column (sound-off)
| line | verdict | issue / fix |
|---|---|---|
| L1 | OK, minor | Keep the white canopy glow and the rain curtain visibly in frame 0. A bare nozzle-in-filler macro reads as Zack's 88M auto-shutoff Short. |
| L2 | **Fixed** in the script, **but LAYOUT.md still contradicts it** | LAYOUT "Rain curtain" says rain "pours off the fascia/gutter overflow at the edges". Delete that clause, or the builder will render the v1 error. |
| L3 | OK | ~3 m matches LAYOUT (drip y=-4.75, deck edge y=-7.5: 2.75 m). Low angle, sheen sharp in the foreground. |
| L4 | **Fix** | (a) The line says "river"; the picture, hero column and LAYOUT say creek. Change the word to **"creek"** (same count) or build a river. (b) Grate -> outfall is 48 m of pipe (LAYOUT inlet (-4,-14) -> outfall (44,-14)) in 3.9 s with no device. Specify a dive into the grate plus a fast flythrough, and hold the sheen on the creek >= 1.5 s, spilling into the first ~1 s of L5 if needed. (c) Keep the pad's trench-drain grate (y=-9, which goes to the separator per FACTS 2.15) out of the streak's path or out of frame. Otherwise the drip visibly skips the drain meant to catch it. |
| L5 | OK | One-raindrop path roof -> gutter -> column x-ray -> under the slab, with the pumps dry. Hold the pipe >= 1.5 s. |
| L6 | Minor | Rust still has no visible cause (rule 6). Show a drip from a leaking pipe joint or condensation onto the inner wall, then the bloom. |
| L7 | **Fix** | (a) "The canopy folds": NIST says two-row canopies (ours: LAYOUT y=+/-3.65) "showed a better performance". So limit the event to the Haag DOD2-4 sequence on the hero column C2: fascia peels, panels strip, C2 bends at its base, that deck corner sags/tips. Then the x-ray shows the pipe inside. No full fold. (b) LAYOUT still has a "landing zone for the hurricane beat: the canopy lands at about (0,-36)". Delete it: it re-creates visually the across-the-street claim we removed from the text. |
| L8 | OK | "Rewind to calm rain" back to the frame-0 drop: match the frame-0 framing exactly for the loop. |

## Concrete line edits (lenses < 8)
1. L4: "...down the storm drain, into the river." -> **"Rain would wash them down the storm drain, into the creek."** (Clarity: matches the world)
2. L7: -> **"After Hurricanes Katrina and Rita, engineers found collapsed columns with pipes inside."** (Accuracy: NIST "both hurricanes")
3. Pictures and LAYOUT.md:
   - delete the fascia "overflow" clause
   - delete the canopy "landing zone (0,-36)"
   - L7 = the hero column bends and its corner tips, no full fold
   - L4 = grate dive + flythrough + hold on the creek
   - L6 = visible leak causing the rust

After the edits: 89 words, ~31.8 s @168, FK ~3.4. Expected grades: Clarity 8+, Accuracy 9. The text edits are 2 words each, so
no full re-judge is needed; a quick check of the two lines is enough.

## VERDICT: REVISE
Clarity is 7 and Accuracy is 7. Both are fixed by the 2 one-line edits plus the picture and LAYOUT fixes above. The other lenses are 8-9.
