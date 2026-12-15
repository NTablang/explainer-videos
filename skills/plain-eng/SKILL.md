---
name: plain-eng
description: Rewrite the previous response (or the one you're about to give) as short, simple plain-English bullet points, to cut reading fatigue from walls of text. Use when the user runs /plain-eng, or asks for "plain english", "simpler", "tl;dr", "bullet it", "too long" or "dumb it down".
---

# /plain-eng — short, simple bullets

Turn a response into something the user can take in at a glance.

## What to rewrite

- With no argument, rewrite **your most recent response**.
- If the user is asking a new question in the same message, answer it, and write that answer in this style.
- If they pass text or a topic (`/plain-eng <text>`), rewrite that.

## How to write it

- **Start with one bold line**: the answer or the main point, in under 15 words.
- Then **3–7 bullets**. Each bullet:
  - is one idea, in one short sentence (about 15 words or fewer)
  - uses everyday words; if a technical term can't be avoided, explain it in a few words in brackets the first time
  - leads with the important word, e.g. "**Cost:** about $5", not "In terms of cost, it will be about $5"
- Nest a sub-bullet only when it truly belongs under its parent. Never go more than one level deep.
- If there's a decision or action for the user, make it the **last bullet**: "**You decide:** …" or "**Next:** …".
- Keep numbers, names, file paths and links exactly as they were. Simplify the wording, never the facts.
- Keep citations as short links at the end (`Sources: [name](url), …`), if the original had them.

## Don't

- No intro ("Here's a simpler version…") and no closing summary. Just the bold line and the bullets.
- No tables, unless the original was a comparison that's clearer as a table. Then use at most 3 columns.
- No new information, and no claims the original didn't support.
- Don't drop a warning, risk or failing result. Those stay, written plainly.
- Don't pad with filler bullets to hit a count. Fewer is better.

## Length check

Before sending, count the words. Aim for under 120 words, and never more than half the length of the original.
