# Script judge v3 (third, independent): script_v3.md ("France's fake Paris")
Judge: independent script judge #3 (brief: agents/script_judge.md), 2026-12-09. I wrote my scores before reading judge_v1.md or judge_v2.md.
Inputs: PLAYBOOK §1/2/3/7, GENRE_STATS.md, TOP30.md, FACTS.md, CHECKPOINT.md (novelty re-check CLEAR). REFS.md does not exist yet,
so the craft refs are refs/data/summary.json + */transcript.txt (word@time) for 6 Zack war/history Shorts plus the night supplement.
Code: /tmp/fpjudge3/m.py (regex tokenizer + measure2-style syllable heuristic). Times = words before the phrase / 177 wpm.

## 1. Measurements (candidate = "Full text:")
| metric | v3 | compare to |
|---|---|---|
| words | 110 tokens / **111 spoken** ("1918" = 2) | top-30 median 80.5 [72-89], max 123. War refs 67-110 |
| est. duration @177 wpm | **37.3-37.6 s** (v2 VO draft measured 162 wpm incl. pauses, so atempo x1.09 gives ~37.3 s) | top-30 median 30.2 [26.8-32.5], **4/30 >= 37.3 s** (45.5, 39.5 = #4 at 158M, 39.0, 39.0). Top-10 max 39.5. War refs 24.6-38.4. Tootsie (stacked payoffs, 125M) 35.3. PLAYBOOK §7 Zack band 25-35 s |
| pace | 177 wpm | top-30 166 [155-174]. War refs 152-178.5 (Blank Round 178.5 at 139M) |
| sentences / pictures | 9 / 9 picture rows (one per sentence) | war refs 4-7 sentences |
| words/sentence mean / max | **12.2 / 20** (16,15,9,11,14,11,9,5,20) | top-30 16.4 [14.4-17.8]. Niche 9. War refs 13.4-20.0 |
| FK grade | **5.6** | top-30 7.2 [6.2-8.4]. War refs 6.0-8.9. Niche 3.2 |
| "but" | 2 = **1.82/100 w** (7.8 s, 25.8 s) | top-30 1.1, niche 1.6, Tootsie 2.0 |
| "so" | 2 = **1.82/100 w** (2.7 s purpose, 10.5 s consequence) | top-30 0.4, niche 1.7 |
| "you" | 1 = 0.91/100 w ("You see,") | war refs 0-1.3/100 w, 0/7 "If you". "You see," is used in 4/7 refs (5.2-13.4 s) |
| hook | voice at frame 0. Absurd claim "second Paris" at **2.0 s**, jeopardy "hit the wrong one" ends at 5.4 s | Key absurd noun in the refs: horse 1.9 s, cones 3.4 s, Tootsie 3.8 s, Blank "isn't real" 4.8 s, cartridge 7.0 s |
| "But" flip | **7.8 s** ("went dark, but pilots still hunted for lights left on") | group A 5-9 s. Blank Round 8.40 s, ninja 4.88 s, Tootsie 10.56 s |
| core reveal (the fix) | 10.5 s ("So…an engineer started faking them") | Tootsie codename 5.2 s, Blank 8.4 s |
| mechanism ladder | roofs 13.6 s, train 17.3 s, dimmed (twist 1) 22.0 s | new picture every 3.7-4.7 s. Top-30 visual change every 3.73 s |
| twist 2 | "only ready after the last raid" 25.8 s (**69%**), "No bomber ever saw it" 28.8 s (77%) | ref final reveals 71-97% |
| payoff | starts 30.5 s (82%). "real Paris" ~32.9 s, "quarter million" 34.9 s, "Eiffel Tower" ends 37.3 s (100%) | Zack holds the answer to >= 84% |
| sentence lengths (s) | 5.4, 5.1, 3.1, 3.7, 4.7, 3.7, 3.1, 1.7, 6.8 (mean 4.1) | |
| callback | "a **second** Paris" (2.0 s) to "the **real** Paris" (~33 s). Visual loop to the frame-0 night aerial | 19/30 loop |
| CTA | none | 1/30 |

## 2. Grades (1-10, vs measured refs)
| # | criterion | score | why (numbers) |
|---|---|---|---|
| 1 | Hook | **8** | Voice at frame 0. The first sentence (16 w = top-30 median 16.4) is an absurd claim with stakes and a clear curiosity gap: how do you fake a city? "second Paris" lands at 2.0 s, earlier than 4 of 6 war refs' key noun. Frame 0 (bomber over the decoy lights) shows the plan as if it worked, and L7/L8 flip that. Minus: the refs open *inside* a scene ("They opened the pallet…", "When a firing squad shoots…"). v3 opens on a narrator date ("In 1918,"), which 0/30 top-30 and 0/7 refs do. |
| 2 | Flip/escalation cadence | **8** | "but" at 7.8 s is in the 5-9 s band and next to Blank Round's 8.40 s. "But → So" lands at 7.8 → 10.5 s. but/so are 1.82/100 w each, between top-30 (1.1/0.4) and niche (1.6/1.7) and close to Tootsie's 2.0 "but". A new picture or fact arrives every 3.1-4.7 s. Weak spot: 10.5-25.8 s (15 s) has no turn word; the ladder is joined by "And". Tootsie's turns are 8.8 s apart. Each rung is still new information, which is how the Footprints and Cartridge refs (0 "but") hold. |
| 3 | Clarity | **8** | FK 5.6 is plainer than every war ref (6.0-8.9). Mean 12.2 / max 20 w. One concrete, showable picture per sentence. "Fake factory roofs" now marks the ladder as fake, the engineer is on screen at L3 and L9, so "the same man" is visible with sound off, and "only ready" states the lateness. What is left is in the **picture table**, not the words (see §3): (a) L6 "pull up toward bomber altitude" must not put a bomber over the lit decoy, because 7 s later the line is "No bomber ever saw it". (b) The L7 picture (a bomber leaves, sky empties) still does not show *after*. |
| 4 | Length & pace | **8** | 111 spoken w ≈ 37.3 s at 177 wpm. That is over PLAYBOOK §7's 25-35 s Zack band and 2 s over the best analog (Tootsie 35.3 s). But it is inside the measured winners' range: 4/30 top-30 run >= 37.3 s (incl. #4, 158M, 39.5 s), the top-10 max is 39.5 s, and the war refs go to 38.4 s. The upper end is earned: three payoff beats (dim trick, never used, Eiffel irony), like Tootsie. 177 wpm equals Blank Round's 178.5 (139M) and is the refs' ceiling, so pace cannot go higher. Borderline 8: the optional trims in §3 get to about 36 s at no cost. |
| 5 | Payoff | **9** | The double twist sits at 69% and 77%. The payoff runs 82-100% and ends on the biggest number plus a landmark, with no recap and no CTA. "second Paris" → "real Paris" is a clean verbal callback, and the dark → blazing Paris irony carries the meaning (the man who hid Paris lit it up). The planned pull-back to the frame-0 aerial makes it loop. |
| 6 | Accuracy | **9** | Every line maps to FACTS at high or med: L1 2.4-2.6, 2.7 and §5's safe wording ("started building"). L2 1.10 (med) and 1.8 (med). "lights left on" is LI's own phrase (2.1 high: "avenues whose lights had been left on"). L3 2.6 (18-20 km), 4.1/4.2. L4 §3.1. L5 §3.4 (canvas-strip track = "fake track"), §3.6 (2 km, step by step). L6 1.11/§3.2. L7 2.9 (med-high, the source word is "ready"). L8 2.10 (high). L9 4.4/4.5 (1925 = 1918 + 7; 250k, high). It avoids 4.7 ("first to light"). No legend is stated. Nit: "No bomber ever saw it" is absolute, while the source says "as far as any source shows". Acceptable at high confidence. |
| 7 | Originality | **9** | The CHECKPOINT novelty re-check is CLEAR (4 phrasings, Zack none, largest is a 148K long-form segment). It avoids the stock "France built a fake Paris to fool bombers" wording, and the dimmed-on-purpose plus Jacopozzi/Eiffel irony angle is our own. It reuses only genre idiom ("You see, …, but…"), not any ref's text. |

## 3. Ruling on the three phrases v3 kept (on the numbers)
Together they cost 4 spoken words, about 1.4 s at 177 wpm.
- **"lights left on" (+2 w, 0.7 s): KEEP.** It is the source's own wording (FACTS 2.1, high). It explains why a blacked-out city still had lights, and it gives L3's "faking **them**" a clear antecedent. Without it, "went dark … hunted for lights" reads as a contradiction to a first-time viewer.
- **"fake track" (+1 w, 0.34 s): KEEP.** The picture is canvas strips, not rails (§3.4). "fake" tells the viewer the track is part of the decoy, and the ladder's "fake" (L4 → L5) adds no length beyond this one word.
- **"lit up" (+1 w, 0.34 s): KEEP.** It is the natural spoken form, and it carries the dark → lit irony better than "lit".
- Net: acceptable. All 4 words buy clarity. If length must come down, take it from the cuts below, which buy nothing.

## 4. Edits (nothing is < 8; all optional, ranked)
1. **Picture L7, show "after":** the camera stays on the decoy as the last lamp row / the moving-train band completes its first full run. The last bomber is already a tiny silhouette on the far eastern horizon, heading away and never overhead, then the sky stays empty. This replaces "flies away east and dissolves into cloud", which shows departure but not lateness.
2. **Picture L6:** "toward bomber altitude" is a camera height only. **No bomber in frame over the lit decoy** during L4-L8, or L8 contradicts the picture. Frame 0 is the one exception: it shows the *plan*, and L7/L8 reframe it.
3. **Length, optional (−2 to −3 w → about 36.3 s):**
   - L3: "an engineer started faking them" → "an engineer **faked** them" (−1; L1 already says "started").
   - L9: "…lit up the real Paris, with a quarter million bulbs…" → "…lit up the real Paris**:** a quarter million bulbs…" (−1; the colon reads as a TTS pause before the number).
   - Hook, 0 w: "France started building a second Paris **in 1918**, so German bombers would hit the wrong one." This opens on a noun like 7/7 refs and moves "second Paris" to about 1.4 s. "Seven years later" still has its anchor.
4. Do **not** add a third "but" to L6; it would make 2.7/100 w, above every ref.

## 5. Check against judge_v1 / judge_v2 (read after scoring)
- v1 concerns (late "but", triple "so", river set-up, 139 w, no callback): all resolved in v2 and still resolved in v3.
- v2 Clarity concerns: unseen engineer → **resolved** (ENGINEER in L3 and L9). "Factory roofs" not marked fake → **resolved** ("Fake factory roofs"). "finished" → **resolved** ("only ready"). Show lateness at L7 → **not resolved**: the picture row still says "flies away east … sky empties". That is edit 1 above. It is a staging fix, not a script defect.
- v2 Length request (−3 w, ~177 wpm, ≈36.3 s): pace adopted. The words went +1 net (111 vs 110 spoken) because v3 kept the three phrases, which gives ≈37.3 s, 1 s over judge_v2's target. I do not penalise it. It stays inside the measured top-30 range (p87, 4/30 longer, including a 158M #4), and the kept words carry meaning (§3). judge_v2's band (top-30 p75 / §7 35 s) is stricter than mine (measured top-30 and war-ref range, justified by three payoffs). If the coordinator prefers judge_v2's band, edit 3 closes most of the gap.
- v2's optional hook edit (move the date) is still open. It costs 0 words and I support it.

VERDICT: PASS
(Hook 8, Flip 8, Clarity 8, Length 8, Payoff 9, Accuracy 9, Originality 9. Before build, carry edits 1-2 into the picture table; edit 3 is optional.)
