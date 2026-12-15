# Script judge: script_v1.md (independent; 12:16am 2026-12-11)

**Baseline.** `ROOT/refs/REFS.md` does not exist yet, because the refs agent is still measuring. So this judgement uses the
measured genre numbers in PLAYBOOK §1-2 and GENRE_STATS.md (top-30 and niche).

Partial reference data: two refs already have a measured.json.
- disneycastle: 96 words, 35.6 s, 161.8 wpm, FK 9.0, 1 "but", 1 "so", 24 words per sentence.
- roadillusion: 83 words, 31.2 s, 159.5 wpm, FK 6.7, 1 "but", 1 "so", 16.6 words per sentence.

**Method.** Measured with the same tokenizer, syllable and FK formula as `docs/tools/measure2.py`.
- Script: `script/judge_v1_measure.py`. Fix check: `script/judge_v1_measure_fix.py`.
- Timings assume 168 wpm with no pauses and the voice starting at 0.08 s. A real take adds 0.2-1.0 s of pauses (PLAYBOOK lesson 19).

## Measurements (v1)
| metric | v1 | target (source) |
|---|---|---|
| words | **93** (the script header says 90: miscounted) | 80 [72-89] top-30; budget 85-90 for 31 s |
| duration @168 wpm | **33.2 s** (165 wpm: 33.8 s; 170 wpm: 32.8 s), plus pauses gives ~33.5-34 s | 30 s [26.8-32.5]; brief target 28-33 s |
| sentences / words per sentence | 8 / mean **11.6**, max 16 (L5), min 9 | 16.4 top-30, 9 niche |
| FK grade | **3.3** | <= 8 (<= 4 engineering) |
| "but" per 100 w | **2.15** (2) | 1.1 top-30, 1.6 niche |
| "so" per 100 w | **1.08** (1) | 0.4 top-30, 1.7 niche |
| "you" per 100 w | 2.2 (measure2 set); 3.2 counting "you'd" | 3.35 top-30 median |
| 3+ syllable words | Every, Hurricane, Katrina, canopies | 1 technical term max |
| hook situation | L1, 0.08-4.7 s ("fill up" 0.4 s, "ground" 4.4 s) | situation in the first sentence |
| "But" flip | **8.65 s** | 5-9 s (in band, late edge) |
| core reveal ("columns") | 20.8 s (**62%**) | niche 11-61% OK if new problems follow; Zack >= 84% |
| twist ("rust") | 24.0 s (72%) | lands late |
| proof ("Katrina" / "street") | 26.9 / 29.0 s (81-87%) | |
| last line / callback | 29.4-33.3 s; shares "a few drops of gas" with L1 (6 words) | 19/30 loop to frame 0 |
| CTA | none | 1/30 |
| distinct pictures | 8 lines -> 8 beats, but L4 has 4-5 sub-pictures in 4.6 s and L5 has 5 in 5.7 s | one per sentence |

## Grades
| # | lens | grade | why (measured) |
|---|---|---|---|
| 1 | Hook | **7** | Voice at frame 0 and a "you" situation in sentence 1: good. But L1 alone opens no question: a few drops of gas are low-stakes. The gap only opens at L2-3 (4.7-11.9 s). "Every time" is also an overclaim (FACTS 2.1: "frequent small spills"). Frame 0, a nozzle macro, risks echoing Zack's 88M auto-shutoff Short unless the canopy and rain are in the frame. |
| 2 | Flip and cadence | **8** | "But" at 8.65 s, inside 5-9 s. Density: but 2.15/100 w and so 1.08/100 w, between Zack and niche. The cycle is belief, But, consequence, So, But, dated proof (the OddFrame template). Escalation: drops -> river -> hidden pipe -> rust -> hurricane. |
| 3 | Clarity | **7** | FK 3.3 and 11.6 words per sentence are excellent. Picture problems: (a) L2 shows "rain pours off the fascia edge all around", which contradicts L5 (the roof water goes into gutters and columns). (b) L4 says "river" while the world has a creek (lesson 4: props must carry the script). (c) L4 and L5 each pack 4-5 pictures into 4-6 s, which breaks hold >= 1.5 s (rule 10). (d) In L4 the ghost canopy sliding away can read sound-off as the canopy really being removed. |
| 4 | Length | **6** | 93 words = 33.2 s with no pauses, against the 85-90 word budget. That is above the top-30 p75 (89 words, 32.5 s). Lesson 18: fix it now. Cut 5-8 words. |
| 5 | Payoff | **8** | No CTA. The twist lands at 72-81%. Callback ending and a loop seam ("...a few drops of gas." -> "...a few drops of gas hit the ground"). Ironic payoff: the pipe built to protect the drops weakens the roof. Held back only because the payoff rests on the L6->L7 overclaim (see 6). |
| 6 | Accuracy | **5** | See the overclaims below. The L6->L7 implied causation is the serious one. |
| 7 | Originality | **7** | Zack: no overlap ("How Gas Stations Work" = tank, pump, meter). Simply Explained has 0 uses of storm, drain, runoff or downspout, so the core angle is original. But L2's "keep you dry" is SE's exact phrase ("Is it really just to keep you dry?") in the same belief-flip setup. SE's hurricane line (1 sentence, "sails") is fine to touch only if our beat is about the pipe. L1-L8 do not rely on height, lighting, the fascia sign, self-service history or vapour. The "flush lights" and "coloured fascia" in the pictures are passing only: OK. |

## Accuracy findings
- **L6 -> L7 implied causation: OVERCLAIMS.**
  - "But that hidden pipe can rust the column from the inside. In Hurricane Katrina, two canopies flew across the street."
    The juxtaposition, and the L7 picture (the column bends at its base and the canopy is flung across the road), tell the
    viewer that rusted pipes made those canopies fly.
  - FACTS 3.7 (Haag): the two "transported across streets" canopies have no stated cause. Haag points to construction and
    anchoring flaws, "not wind alone".
  - FACTS 3.8 (NIST): only "**some** of the failed columns had internal drainage and **might** have corroded".
  - No source links the two flown canopies to internal drainage.
  - **Safe fix:** "After Hurricane Katrina, some bent columns had pipes inside." This is NIST verbatim in substance: failed
    columns with internal drainage, failure as plastic hinges at the column base. L6 keeps "can", so "might have corroded"
    is respected.
  - Picture: a column bends at its base in the wind, the x-ray shows the pipe inside, and the canopy tips (Haag DOD4). No
    flight across the street.
  - Alternative if the spectacle must stay: put the two flown canopies BEFORE L6, as a separate wind fact, never right after
    the rust line. Not recommended: it costs words and the causal reading persists.
- **L1 "Every time":** not backed. FACTS 2.1 says "frequent small spills". Use "often".
- **L3 "it's really keeping the rain off":**
  - It denies the customer purpose. PEI 1.1 (H) defines the canopy as weather protection for persons, and FACTS §5 says
    "half true".
  - The regulatory reason is the rules: 2.2, 2.5, 2.6, 2.7.
  - Use "But the rules say it must keep rain off those drops": true and still a flip. Say "rules", not "law": the EPA and
    CASQA documents are BMP guidance, and FACTS 2.17 warns that the rules are not universal.
- **L5 "under the pumps":** FACTS 2.14 says "out under the slab, past the pumps". It is imprecise and adds nothing. Cut it (saves 3 words).
- **L4 "out to the river":** implied by EPA "stormwater hot spots" (2.6) and the Schueler data (2.16), but FACTS never says
  "river". This is medium; acceptable. Match the picture: the creek or river must be the same body of water the line names.
- **L6:** the PVC pipe itself does not rust. Show the mechanism physically (rule 6): a leaking joint or condensation drips onto
  the inner steel wall, then rust blooms. The wording "can rust the column" is OK (FACTS 2.13 M, 3.8 H).

## Picture column: sound-off flags
| line | flag | fix |
|---|---|---|
| L1 | A nozzle-in-filler macro alone reads as a pump or auto-shutoff video (Zack, 88M). | Low angle: the drop and sheen large and sharp, the white canopy underside plus the rain curtain soft behind, in frame from frame 0. |
| L2 | "Rain pours off the fascia edge" contradicts L5. | Rain falls from the sky beyond the overhang. Nothing spills off the roof edge, and the gutter lip is visible. |
| L3 | "Rain line a few feet from it" is unrealistic: the edge is ~12 ft from the columns (FACTS §4). Both must be in one frame. | Ground-level shot, the sheen in the sharp foreground (>= 25% of width), the rain curtain behind. |
| L4 | The what-if can read as the canopy really being removed. 4-5 sub-shots in 4 s. | Make the ghost explicit (translucent or blue and it rewinds back). Rain -> streak -> grate dive -> outfall sheen on the water, held >= 1.5 s. Skip the full pipe ride. |
| L5 | 5 steps in ~4.6 s. The "why" (the roof's water must not land on the pad) is only implicit. | Follow ONE raindrop: it heads for the roof edge above the pad, drops into the gutter, then the column x-ray. Hold the pipe >= 1.5 s. |
| L6 | OK if the rust has a visible cause. | Leak drip, then rust bloom on the inner wall. |
| L7 | The picture asserts the rust -> flight causation. | Column bends at the base, x-ray shows the pipe, the canopy tips. |
| L8 | OK: returns to the frame-0 drop. | Match the frame-0 framing exactly for the loop. |

## Concrete line edits (for every lens < 8)
1. L1: "Every time you fill up, a few drops of gas hit the ground." -> **"When you fill up, a few drops of gas often hit the ground."** (accuracy; "When you..." is a measured top-30 opener)
2. L2: "You'd think this giant roof is here to keep you dry." -> **"You'd think this giant roof is there for you."** (drops SE's phrase; sets up the "for you / for those drops" contrast; -2 words)
3. L3: "But it's really keeping the rain off those drops." -> **"But the rules say it must keep rain off those drops."** (accuracy)
4. L4: "Rain would wash them into the storm drain, and out to the river." -> **"Rain would wash them down the storm drain, into the river."** (-2 words; picture = river)
5. L5: "...hidden inside the columns, under the pumps." -> **"So the roof's own rain sneaks down a pipe hidden inside the columns."** (-3 words; accuracy)
6. L6: "But that hidden pipe can rust the column from the inside." -> **"But that pipe can rust the column from inside."** (-2 words)
7. L7: "In Hurricane Katrina, two canopies flew across the street." -> **"After Hurricane Katrina, some bent columns had pipes inside."** (removes the implied causation; NIST 3.8)
8. L8: unchanged.

**Measured after the edits:** 86 words; 30.7 s @168 wpm (31.3 s @165); FK 2.7; 10.8 words per sentence; 2 "but" + 1 "so".
- New landings: "But" flip at 7.9 s (mid-band), core reveal ~19.5 s (63%), twist 20.4 s, Katrina 23.7 s, callback 26.9-30.8 s.
- Hook option (writer's call; costs no words): open on the absurd claim, OddFrame-style.

## VERDICT: REVISE
Lenses below 8:
- Hook: 7
- Clarity: 7
- Length: 6
- Accuracy: 5
- Originality: 7

All of them are fixed by the 7 line edits plus the picture fixes above. Re-judge as script_v2.
