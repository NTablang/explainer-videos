# The retention engine behind top genre Shorts scripts (measured 2026-12-13)

Use these measurements to test structure. Take the voice from [Absurd Reality](IDENTITY.md). Let the characters treat their work seriously and leave room for the viewer to discover the surprise.

## What this is based on
- **Corpus:** `corpus/index.tsv`, with one `corpus/<id>.txt` (word@seconds) and one `<id>.words.json` per video.
  - **Genre group (27 Zack D. Films Shorts about real people, odd businesses, "a company did X" or a history story):**
    - **HIGH (18):** top quartile of all 4,294 Zack titles, 26M to 56M views.
    - **MID (3):** 15M to 22M.
    - **LOW (6):** bottom quartile, 3.4M to 8.3M.
    - Quartiles come from `~/.claude/skills/viral-short/data/zackdfilms.tsv`: q1 = 8.5M, median = 14M, q3 = 24M.
  - **TOP30 (30):** the top 30 Shorts overall, 97M to 255M views, mostly about bodies and objects.
  - **NONZACK_ENG (6):** OddFrame and aviontra engineering Shorts. These are off-genre and kept only for reference.
- **Transcripts:**
  - Genre Shorts: YouTube auto-subs, which have per-word timings (`tools/fetch.py`).
  - TOP30 and the 9 craft refs: the Parakeet transcripts we already had on disk.
- **Labels and metrics:**
  - Hand labels are in `tools/labels.json`: hook type, open question, first-surprise anchor, re-hooks, payoff, ending type, escalation steps, and overlapping questions.
  - Metrics are computed by `tools/annotate.py` and saved to `annotations.jsonl`.
  - Group stats come from `tools/compare.py` and are saved to `engine_stats.tsv` and `engine_stats.json`.
  - "Concrete noun" means a word from the hand-made list of picturable nouns in `tools/concrete.txt`.
- **Limits, stated honestly:**
  - **LOW has only n = 6.** After about 60 search calls, YouTube started returning HTTP 429 and "confirm you're not a bot". The other 8 LOW downloads failed, and 2 retries, 15 and 20 minutes later (`retry.log`, `retry2.log`), were still blocked. Re-run `tools/fetch.py LOW <ids>` once YouTube unblocks, then `tools/annotate.py` and `tools/compare.py`. Treat every HIGH vs LOW ratio below as a strong hint, not proof.
  - **The ~10 non-Zack odd-business Shorts with 5M+ views could not be found.** I tried 36 searches, view-sorted Shorts searches, and the Shorts tabs of 7 channels, and read the views of 266 candidates. The best was 2.55M (`tools/search_log.md`). This matches `shorts-study/TOP30.md`, where the best non-Zack Short in the whole genre had 46M views. At this view level, the genre is Zack D. Films.

## 1. The engine: a beat template with timing
The table models a **33 s, ~88-word** reference. The genre medians were 33.0 s, 86 words, 160.6 wpm and 6 sentences of ~15 words.

**For a new script**, write for a bright, naturally high-pitched, expressive read at **190–205 spoken wpm** unless the brief calls for a different delivery.
Use the percentages below to place beats. At 200 wpm, 88 spoken words take about 26.4 s before the tail. Say prices, dates and units aloud when counting.
Keep the shorter cut if the payoff lands. If a number or a turn feels rushed, trim the surrounding words to give it room.

| beat | when (s / %) | what the words do | measured basis |
|---|---|---|---|
| **1. HOOK: the act in progress** | 0 to 3 s (0 to 10%) | One person is in the middle of doing the strange thing. Name the person and the thing; do **not** say why. Keep it to about 15 words or fewer and name a concrete noun within the first ~3% of the runtime. | Hook is an act in progress: HIGH 10/18. Subject is a person: HIGH 10/18 vs LOW 1/6. Sentence-1 median: 14.5 words. First concrete noun: median 3.25% |
| **2. WHY / PROBLEM** | 4 to 9 s (12 to 28%) | "You see, ..." or "So, ...": the reason or the threat that makes the act make sense. This answers *why* but opens *how*. | First sentence-start "So" in HIGH: median 25%. "You see" opens a sentence in 6/18 HIGH. Flooded "You see" at 14%, safety pin at 28% |
| **3. THE ABSURD MOVE / MECHANISM, shown step by step** | 7 to 20 s (22 to 60%) | The odd move is named, then shown working as physical steps, with each step causing the next. Not a list. | Mimes "So, the mayor fired almost 2,000 cops" at 22%. Carts "So he hired actors" at 57%. Causal links: HIGH 3.8 per 100 words vs LOW 2.35. List sentences: HIGH median 0 |
| **4. TURN: "But..."** | 12 to 20 s (35 to 60%) | A real reversal: something goes wrong, or something isn't what it seemed. It opens a **new** question before the old one closes. | First "but" in HIGH: median 50%, and 7/18 HIGH have it at 30 to 60% vs 0/6 LOW. New question before the old one closes: 12/18 vs 1/6 |
| **5. ESCALATE** | 18 to 28 s (55 to 85%) | Each new fact is stranger, bigger or worse than the one before. There are at least 2 steps. | At least 2 escalation steps: HIGH 13/18 vs LOW 1/6 |
| **6. PAYOFF / CONSEQUENCE** | 28 to 32 s (85 to 96%) | The result of the act: money, a number, an irony, or the lie that worked. It pays off the hook's question. Then a 0.3 to 0.6 s tail, and no CTA. | Payoff starts at a median of 92.3% (HIGH). The hook's main question stays open past 50%: HIGH 11/18 vs LOW 2/6 (HIGH median answer at 68%). Ending is a consequence or twist: HIGH 14/18 vs LOW 1/6 |

**Rhythm.** Something new turns up about every 6.3 s: the median gap between re-hooks is 6.27 s in HIGH and 6.62 s in LOW. That is not what separates good from bad. **What a re-hook carries matters more than how often it comes.** In HIGH, a re-hook opens a question. In LOW, it adds an item (for example, "Number four is...").

### Three fully annotated examples (best in the genre). Times are auto-sub word onsets.

**A. "He Flooded His Own Restaurant" (OQzmcva3_BI, 45.2M, 36 s, 93 words).** The model for "the odd act is the hook."
| t (s) | % | line | beat | open question the viewer now holds |
|---|---|---|---|---|
| 0.0 | 0 | He started to fill his own restaurant with water, completely flooding it. | HOOK: the absurd act, done by a person, why withheld (12 words; "restaurant" lands at 1.8 s) | *Why would anyone flood their own restaurant?* |
| 5.1 | 14 | You see, the building sat right on the riverbank, and when the river spilled over, dirty floodwater full of mud and debris would surge inside. | WHY / THREAT | Answered: there's a flood risk. Opened: *how does adding water help?* (**overlap**) |
| 14.4 | 40 | But, by pumping in clean water first, the weight pushes the walls from the inside as the floodwater pushes from the outside. | TURN ("But"), mechanism | *Does it hold?* |
| 23.6 | 65 | This creates a seal and stops the dirty floodwater from rushing in. | MECHANISM SHOWN ("This creates" is a causal link) | *And afterwards?* |
| 27.9 | 78 | And when the storm passed, he would just pump the water back out and dry it, reducing damage and saving him thousands. | PAYOFF: consequence + money ("thousands" lands at 34.8 s = 97%) | closed |
Labels: ending = consequence-money; escalation steps = 2; overlapping questions = 1; causal links = 2; numbers = 1 ("thousands").

**B. "She Faked A Rescue To Clean A Storm Drain" (kmULoxXqhPg, 44.1M, 34 s, 82 words).** The model for "a claim with a hidden lie."
| t | % | line | beat | open question |
|---|---|---|---|---|
| 0.0 | 0 | Her child accidentally fell right into the storm drain is what she told the police. | HOOK: a dramatic claim, undercut by its last 5 words (first surprise ends on word 15, at 13%) | *Is it true? Why lie?* |
| 6.7 | 20 | So, they spent hours sifting through trash desperately looking for any sign of life. | ESCALATE (stakes) | *Will they find the child?* |
| 13.0 | 38 | But, there wasn't anyone inside. | TURN (6 words; the shortest sentence lands the turn) | *Then why?* (overlap) |
| 15.7 | 46 | You see, the woman couldn't stand the trash clogging up the drain. | WHY, delivered late at 46% | *Why not just complain?* |
| 20.4 | 60 | And even though people already made complaints about it, nothing changed. | RE-HOOK: the system failed | *So what did she do?* |
| 24.8 | 73 | So, she made up this fake emergency to tell the police. | The absurd move, named | *Did it work?* |
| 28.6 | 84 | And after just a few hours of searching, the drain was left totally clean. | PAYOFF: the lie worked (twist-consequence) | closed |
Labels: escalation steps = 2; overlapping questions = 2; "So" ×2, "But" ×1, "You see" ×1.

**C. "Why A City Replaced Police With Mimes" (Po4lyr05cfM, 34.3M, 33 s, 80 words).** The model for "an institution did something absurd," which is the closest match to our story.
| t | % | line | beat | open question |
|---|---|---|---|---|
| 0.0 | 0 | If the driver slipped him some cash, the traffic cop would just let him go. | HOOK: the problem as an act in progress (15 words; "driver" at 0.2 s) | *Who will stop this?* |
| 5.2 | 16 | And this happened all over the city. | SCALE (7 words) | same, bigger |
| 7.4 | 22 | So, the mayor fired almost 2,000 cops and hired a group of mimes. | THE ABSURD MOVE, early, with a number | *Mimes? How can that work?* (overlap) |
| 13.8 | 42 | Instead of writing tickets, they made fun of jaywalkers and mocked dangerous drivers, which embarrassed them in public. | MECHANISM SHOWN ("Instead", "which") | *Does shame work?* |
| 22.4 | 68 | Next, he sent out thumbs down signs to citizens, which they used to shame rule breakers. | ESCALATE: the whole city joins in | *Result?* |
| 29.2 | 88 | And the number of traffic deaths dropped by more than half. | PAYOFF: a hard number | closed |
Labels: escalation steps = 3; overlapping questions = 1; numbers: "2,000", "more than half".

The beat tables for all 27 genre transcripts are in `annotations.jsonl`, in the `beats` field for the 4 worked examples (the 4th is the safety pin, RBYgcczTUYs) and the `rehooks_pct` field for every transcript.

## 2. Rules that separate HIGH from LOW (counts from `annotations.jsonl`, HIGH n=18 vs LOW n=6, MID n=3)
| # | rule | HIGH | LOW | MID | TOP30 |
|---|---|---|---|---|---|
| R1 | **The hook's subject is a person doing something.** It is not a "you", an object, or an announcement. | 10/18 | 1/6 | 1/3 | 5/30 |
| R2 | **The main question stays open past 50% of the runtime.** | 11/18 (median answered at 68%) | 2/6 (median 37.5%) | 2/3 | n/a |
| R3 | **There are at least 2 escalation steps.** | 13/18 | 1/6 | 3/3 | 11/30 |
| R4 | **A new question opens before the old one closes**, at least once. | 12/18 | 1/6 | 3/3 | 12/30 |
| R5 | **The ending is a consequence, twist, irony or number.** It is not a flat summary, an explanation, a list end or a cliché. | 14/18 (flat: 3/18) | 1/6 (flat: 5/6) | 2/3 | 15/30 |
| R6 | **There is a reversal "but" at 30 to 60% of the runtime.** | 7/18 | 0/6 | 1/3 | 5/30 |
| R7 | **It is a causal chain, not an inventory.** Measured as causal links per 100 words (but / so / because / instead / until / which / meaning / "this makes..."). | median 3.8; at least 4 per 100 in 8/18 | median 2.35; at least 4 per 100 in 1/6 | 2.4 | 2.8 |
| R8 | **No meta-announcements** such as "here are five", "this is where the story gets weird", "the rest is history". | 2/18 (Walmart "here's why" 37.9M; piggy bank "the rest is history" 30.2M) | 2/6 (5 jobs 7.1M, pyramid 3.4M) | 0/3 | 0/30 |

**Measured, but not a separator,** so don't chase these:
- Sentence-1 length: 14.5 words in both HIGH and LOW.
- First concrete noun: at 3.25% in HIGH vs 2.25% in LOW.
- First surprising fact within 15 words: 6/18 vs 2/6, about a third of each group.
- wpm: 159 vs 162.
- Re-hook frequency: a mean gap of 6.3 s vs 6.6 s.
- Concrete-noun rate: 12.1 vs 15.6 per 100 words. LOW is *higher*, because LOW Shorts describe things while HIGH Shorts narrate events.

In short, **LOW Shorts in this genre are just as fast, concrete and early. They lose because nothing is at stake and nothing turns.**

**The "you" rate.** In the people-story genre, "you" is rare: a median of 1.1 per 100 words in HIGH vs 3.35 in TOP30. TOP30 is driven by "If you..." body hooks: 13 of the 30 open with "If", and 6 with "When".

## 3. Hook formulas for "a real business that did something absurd" (with the real examples)
1. **The act in progress, with the why withheld** (10/18 HIGH):
   - "He started to fill his own restaurant with water, completely flooding it." (45M)
   - "He twisted a piece of wire into a coil, creating a spring..." (safety pin, 47M; the object stays unnamed until 46%)
   - "Patients would crawl inside the dead whale's body..." (whale hotel, 28M)
   - "She slipped into the race just half a mile from the finish line..." (36M)
   - Formula: **[person] [vivid verb] [the strange object or act], [the detail that makes it wrong].** Don't name the business or explain it.
2. **A claim with a hidden reversal in its tail:**
   - "Her child accidentally fell right into the storm drain, is what she told the police." (44M)
   - Formula: **[dramatic statement], [5-word clause that undercuts it].**
3. **The problem in progress, before the fix** (if / when + a person):
   - "If the driver slipped him some cash, the traffic cop would just let him go." (mimes, 34M)
   - "When the customer tried to carry too many items, they would end up leaving some behind..." (carts, 33M)
   - Formula: **[person] [doing the annoying thing the business will fix].**
4. **A company did harm:**
   - "Pepsi did something 30 years ago that ended up killing five people." (27M)
   - "A woman spilled a McDonald's coffee into her lap in 1992." (56M)
   - Formula: **[brand] + [consequence], with the how withheld.** It doesn't fit a cheerful story.
5. **A you-question** ("Have you ever wondered why..."): 4/18 HIGH (26M to 38M), all about everyday things you can check yourself (store windows, hot dogs, piggy banks, Walmart). **It doesn't suit a story nobody has seen.**
6. **Hooks to avoid:**
   - The list announcement ("Here are five jobs that don't exist anymore", 7.1M).
   - The demonstrative plus an announcement ("This huge pyramid is a Bass Pro Shops, and the story behind it is kind of bizarre", 3.4M).
   - The recognition question ("Do you recognize some of these characters?", McDonaldland, 8.3M).
   - **No genre Short opens with a place** ("In Hamburg, ..."): 0/27. The 27 openers are listed in `annotations.jsonl` (`hook`).

## 4. How the strongest genre scripts end (counts)
- **HIGH (18):**
  - Consequence (plain, money, number, or "you"): 6. Examples: "saving him thousands", "traffic deaths dropped by more than half", "nudging you towards impulse purchases".
  - Twist (irony, debunk, callback, reveal, or the lie that worked): 5. Examples: "died a poor but respected inventor", "nothing to prove it ever actually worked", "he died shortly after", "the thief is exposed without the rooster doing anything", "the drain was left totally clean".
  - Number-scale: 1 ("wrap around the earth three times").
  - Escalation climax: 1 ("slowly losing their minds").
  - Origin / generalisation: 1 ("leading to the modern shopping cart").
  - Explanation: 2.
  - Cliché: 1.
  - Cliffhanger plus CTA: 1 (Pepsi, which ends "the link for the full video is in the comments"). This is not counted as a payoff.
- **LOW (6):** flat summary, list end, flat mechanism, cliché ("let's just say the rest is history"), fizzle ("I mean, just ask yourself"), and one twist-irony (crabs).
- **Loops:** 0/27 genre scripts loop their last line into the first. TOP30 has 1/30, the magic trick's "Watch it again". None of the 9 craft refs loops visually either (REFS.md: loop distance > 0.5 for all 9). **A loop is optional decoration. The measured winner is a consequence or twist that answers the hook.**
- **The payoff word lands at 85 to 97% of the runtime.** The median payoff-line start is 92.3% in HIGH. The last stressed word is the newest information: "thousands", "half", "clean", "worked", "poor".

## 5. Judge checklist (score each item 0 to 10; the measured basis is in brackets)
1. **Person-act hook.** Sentence 1 shows a person in the middle of the strange act, in 15 words or fewer, with a concrete noun by about word 3. It is not a place, a summary or an announcement. [R1: 10/18 vs 1/6; 0/27 place openers]
2. **Withheld why.** Sentence 1 doesn't explain itself, and the reason arrives with "You see" or "So" at about 12 to 30%. [First "So" at a median of 25%; flooded 14%, safety pin 28%]
3. **A question held past halfway.** One main question stays open until at least 50% of the runtime (target 60 to 90%). [R2: 11/18 vs 2/6]
4. **A real reversal.** There is a "But..." at 30 to 60% that changes direction, not one that confirms. [R6: 7/18 vs 0/6]
5. **Escalation.** There are at least 2 steps, each stranger, bigger or worse than the last. [R3: 13/18 vs 1/6]
6. **Overlapping loops.** At least one new question opens before the previous one closes. [R4: 12/18 vs 1/6]
7. **A chain, not an inventory.** There are at least 3 causal links and at most 1 list sentence. Each fact causes or reframes the next. [R7: median 3.8 vs 2.35 per 100 words; HIGH list sentences median 0]
8. **The payoff ending.** The last line, at 85 to 96%, is a consequence, twist, irony or number that answers the hook. No cliché, summary, moral or CTA. [R5: 14/18 vs 1/6]
9. **The strongest fact is placed, not buried.** The best fact sits at either the turn or the payoff, and it is set up by an earlier line, so it answers a question the viewer already has.
10. **Visual and spoken plainly.** Every sentence names something a camera can show. Sentences average about 15 words (range 6 to 24). "You" stays at 2 or fewer per 100 words in a story Short. There are no meta-announcements. [Genre medians, R8] Check that names, figures and the payoff are clear at the planned pace (§1).
