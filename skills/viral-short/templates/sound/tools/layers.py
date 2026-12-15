"""Per-cue level diagnostics (pre master gain, VO stem at -16 LUFS): each cue rendered alone with ducking;
prints RMS (dBFS) over the cue's active span and its 50 ms peak. Also bed RMS per script line vs VO RMS."""
import json, sys, numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
import mix
cues = json.loads((mix.HERE / 'cues.json').read_text())
vo = mix.process_vo(); I, _, _ = mix.measure(vo); vo *= mix.db(-16.0 - I); act = mix.vo_activity(vo)
SR = mix.SR
def rms(x): return 10 * np.log10(np.mean(x ** 2) + 1e-12)
full = np.zeros((mix.N, 2))
seen = {}
for c in cues:
    y = mix.render_bed([c], act); full += y
    nz = np.where(np.abs(y).sum(1) > 1e-6)[0]
    if not len(nz): print('SILENT', c['note']); continue
    seg = y[nz[0]:nz[-1] + 1].mean(1); h = 2400; k = len(seg) // h
    pk = max(rms(seg[i*h:(i+1)*h]) for i in range(max(1, k))) if k else rms(seg)
    key = c['note'][:38]
    if key in seen: continue
    seen[key] = 1
    print(f"{c['t']:6.2f} {nz[0]/SR:6.2f}-{nz[-1]/SR:6.2f}s rms {rms(seg):6.1f} pk50ms {pk:6.1f} | {c['note'][:60]}")
words = json.load(open(mix.HERE.parent / 'audio' / 'vo' / 'vo.words.json'))
_lines = json.load(open(mix.HERE.parent / 'audio' / 'vo' / 'vo.lines.json'))['lines']
L = [next(i for i, w in enumerate(words) if w['s'] >= l['start_s'] - 1e-6) for l in _lines] + [len(words)]
for i in range(9):
    a = words[L[i]]['s']; b = words[L[i + 1] - 1]['e']
    A, B = int(a * SR), int(b * SR)
    print(f'L{i+1} {a:5.2f}-{b:5.2f}: bed rms {rms(full[A:B].mean(1)):6.1f}  vo rms {rms(vo[A:B].mean(1)):6.1f}  diff {rms(vo[A:B].mean(1)) - rms(full[A:B].mean(1)):5.1f}')
# per-line top contributors (grouped by note prefix)
groups = {}
for c in cues:
    groups.setdefault(c['note'][:30], []).append(c)
ren = {k: mix.render_bed(v, act).mean(1) for k, v in groups.items()}
for i in range(9):
    A, B = int(words[L[i]]['s'] * SR), int(words[L[i + 1] - 1]['e'] * SR)
    top = sorted(((rms(y[A:B]), k) for k, y in ren.items()), reverse=True)[:4]
    print(f'L{i+1}: ' + ' | '.join(f'{v:5.1f} {k}' for v, k in top))
