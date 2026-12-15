#!/usr/bin/env python3
"""Build a review artifact page (Conductor) from a spec JSON.
usage: build_review.py spec.json <workspace>/.context/artifacts/<dir>
Spec: {review_id, project, title, intro?, items:[...]}; item kinds:
  choice : {id, kind:"choice", question, why?, recommended?, options:[{id,label,text?,facts?[],audio?,image?}]}
  approve: {id, kind:"approve", question, why?, body?, lines?[], audio?}
  text   : {id, kind:"text", question, placeholder?}
  storyboard: {id, kind:"storyboard", question, why?, wpm?(168), panels:[{line, shot?, t?, svg? | image?}]}
     One low-fi panel per script line. svg = inner markup for viewBox 0 0 90 160 (9:16), using the page's pencil
     classes: k (ink line) kf (ink+paper fill) gh (ghosted/dashed) w/wf (water) a (amber) rust x (x-ray dashes)
     cam (pink camera-move arrow) t/tk (pink/ink label text); wrap in <g class='rough'> for the hand-drawn wobble.
     More classes: sky car fas(fascia colour) lit(lit underside) dk(dark: tyres, hoodie) jn(jeans) sh(rainbow oil sheen) nt(night) gl(glowing white) wet(wet dark ground).
     Several panels may share one line (n: '4a','4b'; give t yourself).
     image = any picture path instead (e.g. a cheap sketch gen). Missing t is estimated from word counts at wpm.
     ref (+ref_label) = optional frame of what was actually built, shown beside the sketch (drift check after a build).
     Answer: {verdict, panel_notes?:{"<n>": "..."}}
audio/image values may be local file paths: they are embedded as data: URLs (wav/flac/m4a -> 64 kb/s mp3 via ffmpeg).
Writes <dir>/index.html (<= 8 MB). Then PublishArtifact(directory=<dir>) and put the embed in the reply.
The user presses "Copy answers" and pastes {"review_answers": <review_id>, "answers": {...}} back into the chat."""
import base64, json, mimetypes, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
spec_path, out_dir = sys.argv[1], sys.argv[2]
spec = json.load(open(spec_path))
base = os.path.dirname(os.path.abspath(spec_path))

def data_url(p, kind):
    if p.startswith('data:'): return p
    p = p if os.path.isabs(p) else os.path.join(base, p)
    ext = os.path.splitext(p)[1].lower()
    if kind == 'audio' and ext != '.mp3':
        tmp = tempfile.NamedTemporaryFile(suffix='.mp3', delete=False).name
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-ac', '1', '-b:a', '64k', tmp], check=True)
        p, mime = tmp, 'audio/mpeg'
    else:
        mime = mimetypes.guess_type(p)[0] or ('audio/mpeg' if kind == 'audio' else 'image/jpeg')
    return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()

for it in spec['items']:
    if it.get('kind') == 'storyboard':
        wpm, t0 = it.get('wpm', 168), 0.0
        for p in it['panels']:
            d = len(p.get('line', '').split()) * 60 / wpm
            p.setdefault('t', f'~{t0:.1f}-{t0 + d:.1f} s'); t0 += d
    for o in it.get('options', []) + it.get('panels', []) + [it]:
        for k in ('audio', 'image', 'ref'):
            if o.get(k): o[k] = data_url(o[k], k)
html = open(os.path.join(HERE, 'review.html')).read()
a = html.index('/*__REVIEW_JSON__*/'); b = html.index('</script>', a)
html = html[:a] + '/*__REVIEW_JSON__*/' + json.dumps(spec, ensure_ascii=False).replace('</', '<\\/') + html[b:]
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, 'index.html'); open(out, 'w').write(html)
mb = os.path.getsize(out) / 1e6
print(f'wrote {out} ({mb:.2f} MB)')
if mb > 8: sys.exit('TOO BIG: > 8 MB. Shorten clips or lower the bitrate.')
