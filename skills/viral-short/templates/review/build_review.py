#!/usr/bin/env python3
"""Build a review artifact page (Conductor) from a trusted local spec. SVG markup is inline.
usage: build_review.py spec.json <workspace>/.context/artifacts/<dir>
Spec: {review_id, project, title, intro?, items:[...]}; item kinds:
  choice : {id, kind:"choice", question, why?, recommended?, options:[{id,label,text?,facts?[],audio?,image?}]}
  approve: {id, kind:"approve", question, why?, body?, lines?[], audio?}
  text   : {id, kind:"text", question, placeholder?}
  storyboard: {id, kind:"storyboard", question, why?, wpm?(200), panels:[{line, spoken?, shot?, t?, svg? | image?}]}
     One low-fi panel per script line. svg = inner markup for viewBox 0 0 90 160 (9:16), using the page's pencil
     classes: k (ink line) kf (ink+paper fill) gh (ghosted/dashed) w/wf (water) a (amber) rust x (x-ray dashes)
     cam (pink camera-move arrow) t/tk (pink/ink label text); wrap in <g class='rough'> for the hand-drawn wobble.
     More classes: sky car fas(fascia colour) lit(lit underside) dk(dark: tyres, hoodie) jn(jeans) sh(rainbow oil sheen) nt(night) gl(glowing white) wet(wet dark ground).
     Several panels may share one line (n: '4a','4b'; give t yourself).
     image = any picture path instead (e.g. a cheap sketch gen). Missing t is estimated at the storyboard's wpm.
     Use spoken for timing when line contains shorthand (e.g. "$20" spoken as "twenty dollars").
     ref (+ref_label) = optional frame of what was actually built, shown beside the sketch (drift check after a build).
     Answer: {verdict, panel_notes?:{"<n>": "..."}}
  variants: {id, kind:"variants", question, why?, recommended, wpm?(200),
             options:[{id, label?, lines:["First sentence.", "Next sentence."], panels:[...]}]}
     Supply five options with distinct string IDs. recommended is one of those IDs.
     Panels use the storyboard format. Omit line and n. Each inherits its numbered sentence.
     For multiple panels on one sentence, set line_no (1-based) on every panel in order.
     Give each split panel a time range t. The builder labels them 2a, 2b, etc.
     Answer: {pick, verdict, line_notes?:{"v1":{"1":"..."}}, panel_notes?:{"v2":{"2a":"..."}}, note?}
     Voice auditions remain a separate choice item.
audio/image values may be local file paths: they are embedded as data: URLs (wav/flac/m4a -> 64 kb/s mp3 via ffmpeg).
Writes <dir>/index.html (<= 8 MB). Then PublishArtifact(directory=<dir>) and put the embed in the reply.
The user presses "Copy answers" and pastes {"review_answers": <review_id>, "answers": {...}} back into the chat."""
import base64
import json
import mimetypes
import os
import re
import string
import subprocess
import sys
from itertools import groupby

HERE = os.path.dirname(os.path.abspath(__file__))
spec_path, out_dir = sys.argv[1], sys.argv[2]
spec = json.load(open(spec_path))
base = os.path.dirname(os.path.abspath(spec_path))

def data_url(p, kind):
    if p.startswith('data:'): return p
    p = p if os.path.isabs(p) else os.path.join(base, p)
    ext = os.path.splitext(p)[1].lower()
    if kind == 'audio' and ext != '.mp3':
        data = subprocess.check_output([
            'ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-b:a', '64k', '-f', 'mp3', 'pipe:1'
        ])
        mime = 'audio/mpeg'
    else:
        mime = mimetypes.guess_type(p)[0] or ('audio/mpeg' if kind == 'audio' else 'image/jpeg')
        with open(p, 'rb') as source:
            data = source.read()
    return f'data:{mime};base64,' + base64.b64encode(data).decode()


def embed_media(obj):
    for key in ('audio', 'image', 'ref'):
        if obj.get(key):
            obj[key] = data_url(obj[key], key)


def sentence_id(panel):
    """Keep split shots together when projecting the chosen pair into a single board."""
    if 'line_no' in panel:
        return panel['line_no']
    split = re.fullmatch(r'(\d+)[a-z]', str(panel.get('n', '')))
    return int(split[1]) if split else object()


def prepare_panels(groups, wpm):
    if not isinstance(wpm, (int, float)) or not 0 < wpm < float('inf'):
        raise ValueError('Storyboard wpm must be a positive number')
    elapsed = 0.0
    for frames in groups:
        # Split shots share one sentence. Count that sentence only once.
        panel = frames[0]
        spoken = panel.get('spoken', panel.get('line', ''))
        duration = len(spoken.replace('-', ' ').split()) * 60 / wpm
        for frame in frames:
            frame.setdefault('t', f'~{elapsed:.1f}-{elapsed + duration:.1f} s')
            embed_media(frame)
        elapsed += duration


def prepare_variants(item):
    options = item.get('options', [])
    if not isinstance(options, list) or len(options) != 5:
        raise ValueError('variants requires exactly five script and storyboard pairs')
    ids = [o.get('id') for o in options]
    if any(not isinstance(i, str) or not i.strip() for i in ids) or len(set(ids)) != 5:
        raise ValueError('Each variation needs a unique, nonempty string id')
    if item.get('recommended') not in ids:
        raise ValueError('recommended must identify one of the five variations')

    for option in options:
        name = option['id']
        lines = option.get('lines')
        panels = option.get('panels')
        if not isinstance(lines, list) or not lines or any(
            not isinstance(s, str) or not s.strip() or '\n' in s or '\r' in s for s in lines
        ):
            raise ValueError(f'{name}: supply one sentence per entry in lines')
        if not isinstance(panels, list) or not panels:
            raise ValueError(f'{name}: missing storyboard panels')
        if not any('line_no' in p for p in panels):
            for i, panel in enumerate(panels, 1):
                panel['line_no'] = i
        groups = [(n, list(group)) for n, group in groupby(panels, key=lambda p: p.get('line_no'))]
        if any(type(n) is not int for n, _ in groups) or [n for n, _ in groups] != list(range(1, len(lines) + 1)):
            raise ValueError(f'{name}: cover every script line in order, starting at 1')
        for n, frames in groups:
            if len(frames) > len(string.ascii_lowercase):
                raise ValueError(f'{name}: too many panels for line {n}')
            for j, panel in enumerate(frames):
                if not (panel.get('svg') or panel.get('image')):
                    raise ValueError(f'{name}: line {n} needs a storyboard sketch or image')
                if panel.get('line', lines[n - 1]) != lines[n - 1]:
                    raise ValueError(f'{name}: panel text differs from script line {n}')
                if len(frames) > 1 and not panel.get('t'):
                    raise ValueError(f'{name}: provide t for each split panel on line {n}')
                panel['line'] = lines[n - 1]
                panel['n'] = str(n) + (string.ascii_lowercase[j] if len(frames) > 1 else '')
        prepare_panels((frames for _, frames in groups), item.get('wpm', 200))


for it in spec['items']:
    if it.get('kind') == 'variants':
        prepare_variants(it)
    elif it.get('kind') == 'storyboard':
        groups = groupby(it['panels'], key=sentence_id)
        prepare_panels((list(group) for _, group in groups), it.get('wpm', 200))
    else:
        for panel in it.get('panels', []):
            embed_media(panel)
    for obj in it.get('options', []) + [it]:
        embed_media(obj)

html = open(os.path.join(HERE, 'review.html')).read()
a = html.index('/*__REVIEW_JSON__*/'); b = html.index('</script>', a)
html = html[:a] + '/*__REVIEW_JSON__*/' + json.dumps(spec, ensure_ascii=False).replace('</', '<\\/') + html[b:]
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, 'index.html'); open(out, 'w').write(html)
mb = os.path.getsize(out) / 1e6
print(f'wrote {out} ({mb:.2f} MB)')
if mb > 8: sys.exit('TOO BIG: > 8 MB. Shorten clips or lower the bitrate.')
