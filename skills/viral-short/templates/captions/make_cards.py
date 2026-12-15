#!/usr/bin/env python3
"""Build captions/v2/cards.json for the fake Paris short (v2: craft-ref caption system, RC5 in V2_PLAN.md).
Phrase groups of 1-4 words, never across a sentence end, timed to ../audio/vo/vo.words.json.
Card start = first word onset (overlay index round(s*30), 0-based = global frame - 1); it holds until the next card starts;
the last card clears 0.40 s before the end (overlay index N-12). MIN card length 0.35 s (11 frames): asserted.
Display: sentence case as spoken, light punctuation (no periods; commas only after opening phrases), digits for
1918 and the distances. Emphasis: one key word per line in warm yellow (marked with *word* in the display text)."""
import json, os, re, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = os.path.join(HERE, '../audio/vo/vo.words.json')
FPS = 30
N_FRAMES = json.load(open(os.path.join(HERE, '../audio/vo/vo.lines.json')))['N']
LAST_END = N_FRAMES - 12          # clears 0.40 s before the end (speech ends 37.485 s = index 1125)
MIN_FRAMES = 11                   # 0.35 s = 10.5 frames
# each entry: transcript words (matched case/punct-insensitively) [-> display text; *x* = emphasis]
GROUPS = [
 # L1
 ('In 1918,', 'In 1918,'), ('France started building', 'France started building'), ('a second Paris,', 'a second *Paris*'),
 ('so German', 'so German'), ('bombers', 'bombers'), ('would hit', 'would hit'), ('the wrong one.', 'the wrong one'),
 # L2  ("You see," alone would be 10 frames -> merged with "at night")
 ('You see, at night', 'You see, at night'), ('Paris went dark,', 'Paris went *dark*'), ('but pilots', 'but pilots'),
 ('still hunted', 'still hunted'), ('for lights', 'for lights'), ('left on.', 'left on'),
 # L3
 ('So twenty kilometers away,', 'So 20 kilometers away,'), ('an engineer', 'an *engineer*'),
 ('started faking them.', 'started faking them'),
 # L4
 ('Fake factory roofs', 'Fake factory roofs'), ('were canvas,', 'were *canvas*'), ('glowing', 'glowing'), ('from underneath', 'from underneath'),
 ('like dirty glass.', 'like dirty glass'),
 # L5
 ('A train', 'A *train*'), ('was a patch', 'was a patch'), ('of light,', 'of light'), ('stepping along', 'stepping along'),
 ('two kilometers', '2 kilometers'), ('of fake track.', 'of fake track'),
 # L6
 ('And the lights', 'And the lights'), ('were dimmed,', 'were *dimmed*'), ('like a city', 'like a city'),
 ('trying to hide.', 'trying to hide'),
 # L7
 ('But it was', 'But it was'), ('only ready', 'only ready'), ('after the last raid.', 'after the last *raid*'),
 # L8
 ('No bomber', 'No bomber'), ('ever saw it.', 'ever *saw* it'),
 # L9  (v1 flashes fixed: "lit up" now 17 frames; "on the" merged into "on the Eiffel Tower")
 ('Seven years later,', 'Seven years later,'), ('the same man', 'the same man'), ('lit up', 'lit up'),
 ('the real Paris,', 'the real Paris'), ('with a quarter', 'with a quarter'), ('million bulbs', 'million bulbs'),
 ('on the Eiffel Tower.', 'on the *Eiffel Tower*'),
]
norm = lambda s: re.sub(r"[^A-Z0-9'\-]", '', s.upper().replace('’', "'"))
words = json.load(open(WORDS))
wi, cards = 0, []
for src, disp in GROUPS:
    toks = src.split()
    assert 1 <= len(toks) <= 4, src
    grp = words[wi:wi + len(toks)]
    assert [norm(w['w']) for w in grp] == [norm(t) for t in toks], (src, [w['w'] for w in grp])
    for w in grp[:-1]:
        assert not re.search(r'[.!?]$', w['w']), f'sentence end inside card {src}'
    cards.append(dict(text=disp.replace('*', ''), markup=disp, words=[w['w'] for w in grp],
                      start=grp[0]['s'], word_end=grp[-1]['e']))
    wi += len(toks)
assert wi == len(words), (wi, len(words))
cards[0]['start'] = 0.0
for c in cards:
    c['start_frame'] = round(c['start'] * FPS)          # 0-based overlay index (= global frame - 1)
    c['global_frame'] = c['start_frame'] + 1
for k, c in enumerate(cards):
    c['end_frame'] = cards[k + 1]['start_frame'] if k + 1 < len(cards) else LAST_END
    c['end'] = round(c['end_frame'] / FPS, 3)
    c['dur_frames'] = c['end_frame'] - c['start_frame']
    c['dur_s'] = round(c['dur_frames'] / FPS, 3)
    assert c['dur_frames'] >= MIN_FRAMES, f"card too short: {c['text']} {c['dur_frames']} frames"
json.dump(cards, open(os.path.join(HERE, 'cards.json'), 'w'), indent=1)
wpc = [len(c['words']) for c in cards]
durs = [c['dur_s'] for c in cards]
stats = dict(cards=len(cards), words=sum(wpc), wpc_mean=round(sum(wpc) / len(wpc), 2), wpc_median=statistics.median(wpc),
             wpc_max=max(wpc), dur_min_s=min(durs), dur_median_s=statistics.median(durs), dur_mean_s=round(sum(durs) / len(durs), 3),
             coverage_pct=round(100 * (cards[-1]['end_frame'] - cards[0]['start_frame']) / N_FRAMES, 1),
             last_clear_idx=cards[-1]['end_frame'])
json.dump(stats, open(os.path.join(HERE, 'cards_stats.json'), 'w'), indent=1)
print(stats)
for c in sorted(cards, key=lambda c: c['dur_frames'])[:5]:
    print('  shortest:', repr(c['text']), c['dur_frames'], 'frames', c['dur_s'], 's')
for t in ('lit up', 'on the Eiffel Tower'):
    c = next(c for c in cards if c['text'] == t)
    print(f'  check {t!r}: {c["dur_frames"]} frames = {c["dur_s"]} s (global f{c["global_frame"]})')
