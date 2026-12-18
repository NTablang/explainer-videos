# Novelty check (ALWAYS, every mode, before any script)

Why: on 2026-12-09 the user stopped a finished Short (fire sprinkler, v2) with "we totally just copied someone's work". Zack D.
Films had a 5.1M-view Short on the same thing, and our research had found it without raising it. A different script does not
make a video original if the topic, the mechanism shown and the style match an existing viral Short.

## Procedure (per candidate topic)
1. **Phrasings: >= 3, always.** Include the plain description, the "how/why" question, and the famous person, story or
   project name. A single phrasing missed Nas Daily (2.0M) on the Moon-land seller and Zack on the pigeon missile.
2. **Run the checker:**
   ```
   ~/.claude/skills/viral-short/.venv/bin/python ~/.claude/skills/viral-short/templates/tools/check_novelty.py \
     --topic "<short name>" --regex "<title regex: synonyms|names>" --q "<phrasing 1>" --q "<phrasing 2>" --q "<phrasing 3>" --out <ROOT>/topic
   ```
   For a batch, use `--batch candidates.tsv` with lines `id<TAB>regex<TAB>q1 | q2 | q3`. It does two things:
   - greps all Zack D. Films Short titles (`data/zackdfilms.tsv`)
   - runs YouTube-wide ytsearch25 for each phrasing, plain and with "shorts", and fetches missing view counts
   Make the regex loose enough to catch rewordings, e.g. `fake paris|decoy.{0,20}paris|second paris`.
   **Refresh the Zack list if it is > 30 days old:** `check_novelty.py --refresh-zack` (~2-5 min). Check its mtime first.
3. **Search the web beyond YouTube** with WebSearch (2-3 queries), looking for TikTok, Instagram Reels and big explainer channels:
   `"<topic>" tiktok`, `"<topic>" shorts explained`, `<person/story name> video`.
   Note anything >= 1M views. TikTok and Reels view counts usually show on the result page or the card.
4. **Verdict.**
   - **COVERED:** any Zack title on it, OR any explainer of the same thing >= 1M views on any platform.
     Do not propose it (genre mode), or switch to the closest original angle and log it (topic mode; IDEATION.md).
   - **BORDERLINE:** best match 0.4-1M views, OR the same topic with a clearly different angle. Log the links and our
     different angle. Proceed only if the angle really differs: a different mechanism shown or a different payoff.
   - **CLEAR:** nothing >= 0.4M and no Zack title. Long-form documentary segments on the subject are fine, as long as no
     Short or explainer exists.
5. **Save ROOT/topic/NOVELTY.md** with the table: platform, title, channel, views, URL, plus the verdict. Show the user the top
   3 existing matches with links, even when CLEAR, so they can see the evidence.

## Rejected-topic memory (already covered; don't re-propose)
- **Zack D. Films:**
  - medical and safety devices: plane oxygen masks, gas pump auto-stop, seat belt lock, airbags, EpiPen, defibrillator,
    fire extinguisher, pressure cooker, cast saw
  - accidents and hazards: escalator grooves, guardrail ends, avalanche escape, chainsaw kickback, nosebleed
  - inventions and war: fire sprinkler, Panjandrum, exploding rats, pigeon missile, kidney-stone shock waves, fishhook removal,
    poop transplant
- **Others (>= 0.8M):** runaway truck ramp, tempered car glass, plane fusible plugs, breakaway light poles, train dead-man
  switch, Moon-land seller (Nas Daily 2.0M), bat bombs, eye floaters, bottled air, spike strips, submarine escape.
- **Already made by us:** rivets, fire sprinkler, fake Paris (WWI decoy city), gas-station canopy (rain off fuel drips, drain pipe inside the columns, rust, Katrina/Rita).
Append to this list every time a topic is rejected.
- **Rejected in odd-business round 2 (2026-12-13):** Shed at Dulwich (Zack 20M), X-Men "not human" tariff (Zack 13M),
  Cards Against Humanity bullshit box (2.9M), pudding-guy airline miles (BI 2M+), Converse felt-sole tariff (viral TikTok),
  pay-to-be-kidnapped. Regex gotcha: `[aå]land` matched "Zealand" in a Zack title; anchor short words with \b.

- **Already made by us (December 2026)** — The Alibi Network. A customer paid $350 for a Los Angeles cover while she was in Las Vegas. A supposed hotel call reached her cell through an answering service. See [topic record](../../../projects/alibi-network/facts.md).
- **Already made by us (December 2026)** — CareerExcuse. A former HR manager offered fake supervisors who would answer employment reference checks. See the [story record](../../../projects/career-excuse/facts.md).
