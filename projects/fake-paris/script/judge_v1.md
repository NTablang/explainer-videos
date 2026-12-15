# Script judge — script_v1.md ("France Built A Fake Paris")
Judge: independent script judge (brief: agents/script_judge.md), 2026-12-09.
Inputs: PLAYBOOK §1/2/3/7, GENRE_STATS.md, TOP30.md, FACTS.md, novelty check (topics/fakeparis_final.*).
REFS.md was not written yet, so the craft refs were measured directly from refs/data/*/words.json (six Zack war/history Shorts).
Code: /tmp/fpjudge/m.py (refs) and /tmp/fpjudge/s.py (candidate). Timings assume a uniform 172 wpm (words before the phrase / 172 * 60).
FK uses a heuristic syllable counter. The same counter was run on the refs, so the comparison is like for like.

## 1. Measurements

### Candidate v1 (narration = "Full text:")
| metric | v1 | compare to |
|---|---|---|
| words | **139** | top-30 median 80 [72-89], max 123. War refs 67-110 (median 84) |
| est. duration @172 wpm | **48.5 s** | top-30 median 30.2 s, max 45.5 s. War refs 24.6-38.4 s |
| sentences | 9 | war refs 4-7 |
| words/sentence mean / max | 15.4 / 23 | top-30 16.4 [14.4-17.8]. War refs' max 15-27 |
| FK grade | 6.8 | top-30 7.25 [6.2-8.4]. War refs 5.8-8.6 |
| "but" per 100 w | 0.72 (1 use, at **35.2 s**) | top-30 1.1. Group A flips at 5-9 s. Blank Round 8.4 s, Tootsie 10.6 s |
| "so" per 100 w | **2.16** (at 2.8, 8.7, 13.6 s) | top-30 0.4, niche 1.7 |
| "you" | 1 (only inside "You see") | war refs 0-1 (situation openers, not "If you") |
| hook situation | 0.0 s ("In 1918, France started building a second Paris…") | voice at frame 0 |
| "You see," explanation | 5.6 s | Blank Round 5.4 s, Tootsie 5.2 s (same engine) |
| core reveal (mechanism ladder) | 17.8 s (roofs), 21.6 (furnaces), 24.8 (train) | |
| twist 1 (dimmed on purpose) | 30.3 s | |
| "But" twist (never used) | 35.2 s (73% of runtime) | |
| payoff (Eiffel, 250k bulbs) | 40.8 s starts (84%), number lands 46.0 s | Zack holds the answer to >= 84% |
| pictures | 9 sentences, 9 pictures. Sentence 2 holds 3 (blackout, river bend, stray lights) | one per sentence |
| callback to the first words | weak: the last line says "Paris" but does not echo "second Paris". The visual loop to the frame-0 aerial is planned (good) | 19/30 loop |
| CTA | none | 1/30 |

### Measured war/history craft refs (refs/data)
| ref | views | words | s (last word) | wpm | w/sent mean/max | FK | but (t) |
|---|---|---|---|---|---|---|---|
| Blank Round wUWuhmvibfs | 139M | 80 | 26.9 | 178.5 | 20.0/25 | 7.0 | 8.4 s |
| Tootsie Rolls dOn3rgeW1Jg | 125M | 100 | 35.3 | 170.1 | 16.7/27 | 8.6 | 10.6, 19.4 s |
| Cartridge Traps kAW-bU01R3I | 99M | 67 | 24.6 | 163.3 | 16.8/21 | 6.3 | - |
| Footprints b_91iefwRy4 | 47M | 67 | 25.1 | 160.2 | 13.4/15 | 7.1 | - |
| Trojan Horse QlxA4p88dNc | 30M | 88 | 34.7 | 152.0 | 14.7/20 | 7.3 | - |
| Sound cones jJZuwels7U0 | 13M | 110 | 38.4 | 171.8 | 15.7/26 | 5.8 | 32.5 s (+so 36.0) |

## 2. Length decision (numbers)
- v1's 139 words / 48.5 s is longer than **every** top-30 Short (max 123 w / 45.5 s) and 26% over the longest war ref (110 w / 38.4 s).
- The niche 84 s band does not apply. That format is a failure ladder of 9-word sentences at FK 3. This script declares the Zack war/history engine and is written to it (15-word sentences, FK 6.8, "You see," at 5.6 s).
- The upper end of the war band is justified, because this story has three payoff beats (dim-light trick, never used, Eiffel irony). The two refs with stacked payoffs sit there: Tootsie (100 w / 35.3 s, 125M) and Sound cones (110 w / 38.4 s).
- **Decision: CUT to <= 110 words (<= 38.4 s at 172 wpm).** Cut the furnace line and the river-bend clause. Merge the two "so" setups. Shorten the "never used" line.

## 3. Grades (1-10, vs measured refs)
| # | criterion | score | why (numbers) |
|---|---|---|---|
| 1 | Hook | **8** | Voice at frame 0. The absurd claim and the stakes come in sentence 1 (16 w = top-30 median 16.4), and "destroy the wrong one" opens a curiosity gap. This matches the war refs' mid-situation openers (0/6 use "If you"). |
| 2 | Flip/escalation cadence | **6** | The first "but" comes at 35.2 s, against 5-9 s in the genre (8.4 s Blank Round, 10.6 s Tootsie). "so" runs at 2.16/100 w (Zack 0.4, niche 1.7), and three "so"s in the first 14 s sound repetitive. The mechanism items do arrive every 3-5 s (17.8 / 21.6 / 24.8 / 30.3 s), which is good. |
| 3 | Clarity | **7** | FK 6.8 and a mean of 15.4 w are in band, and the max of 23 is fine. But sentence 2 packs 3 pictures, and it sets up "the bend in the river", which the story never pays off. The built decoy had no river (FACTS 2.4-2.6), so a first-time viewer waits for a fake river. "glowing from underneath like dirty glass" is fine. |
| 4 | Length & pace | **4** | 139 w / 48.5 s, above the top-30 max and 26% above the longest war ref (see section 2). |
| 5 | Payoff | **7** | Good order: twist at 30.3 s, "But" at 35.2 s, Eiffel at 84% of runtime, ending on the biggest number, no CTA. The last line does not verbally echo the opening "second Paris" or "the real Paris went dark", so the loop rests only on the picture. |
| 6 | Accuracy | **8** | Every line maps to a high or med fact: 1.8-1.11, 2.6, 2.9, 2.10, §3.1/3.3/3.4/3.6, 4.4/4.5/4.7. It avoids the §5 myths ("started building", no fooled bombers, no fake monuments). Minor: "finished" against 2.6 "signals still under construction". This is acceptable via 2.9 (med-high), but "finished after the last raid" is the safest form. "no bomber ever saw it" is consistent with 2.10. |
| 7 | Originality | **8** | No Zack video. The largest same-topic video has 148K views (a Great War segment). About 20 tiny Shorts all use "France Built a Fake Paris to Trick/Fool Bombers". v1 avoids that wording ("second Paris… destroy the wrong one") and adds the dim-light angle and the Jacopozzi/Eiffel payoff. The structure follows the Zack engine, not any script's text. |

## 4. Line edits (for every score < 8)
- **Flip (6):** L2 becomes "You see, at night Paris went dark, **but** pilots still hunted for any lights left on." That puts a real "but" at **8.0 s** (inside the 5-9 s band) and creates a But → So cycle with L3. L3 becomes "So twenty kilometers away, an engineer started faking them." Remove the "so" from the old L2. Result: but 1.8/100 (Tootsie 2.0), so 1.8/100 (niche 1.7).
- **Clarity (7):** drop "the bend in the river" (it is never paid off). Drop L5 (furnaces) so the ladder is roof → train → dim. L4 becomes "Factory roofs were canvas, glowing from underneath like dirty glass." L7 becomes "And the lights were dimmed, like a city trying to hide." This is shorter, and "the lights" is not overstated: per §3.2, only one of the two rows was dimmed.
- **Length (4):** apply all edits → **109 w / 38.0 s**.
- **Payoff (7):** L8 becomes "But it was finished after the last raid. No bomber ever saw it." L9 becomes "Seven years later, the same man lit up **the real Paris**, with a quarter million bulbs on the Eiffel Tower." "the real Paris" calls back to the opening "second Paris" and to L2's "Paris went dark". It ends on the biggest number, on Paris lights, which feeds straight back into the frame-0 night aerial. "a quarter million" is the 250,000 in FACTS 4.5 (high).

### Proposed v2 narration (measured: 109 w, 38.0 s @172, 9 sentences, mean 12.1 / max 20 w, FK 5.5, but 1.83/100 at 8.0 s + 26.5 s, so 1.83/100, payoff starts 31.0 s (82%), number lands 35.6 s)
In 1918, France started building a second Paris, so German bombers would hit the wrong one. You see, at night Paris went dark, but pilots still hunted for any lights left on. So twenty kilometers away, an engineer started faking them. Factory roofs were canvas, glowing from underneath like dirty glass. A train was a patch of light, sliding along two kilometers of fake track. And the lights were dimmed, like a city trying to hide. But it was finished after the last raid. No bomber ever saw it. Seven years later, the same man lit up the real Paris, with a quarter million bulbs on the Eiffel Tower.

Notes for the picture table: L2 still shows the blackout plus a few stray lights. L3-L6 stay in one glide over the decoy site. The furnace steam can stay in the picture as silent background (no line). If you must add the furnace line back, it costs +7 w / +2.4 s (116 w / 40.5 s), which is outside the 110 w cap.

VERDICT: REVISE
