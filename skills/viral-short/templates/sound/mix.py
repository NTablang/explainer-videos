#!/usr/bin/env python3
"""Fake Paris sound mix v2 (v1 chain; only VO path + N changed for v2).

    python3 build_cues.py && python3 mix.py   # renders sfx_bed.wav + master.wav and prints loudness numbers

Inputs
  - narration (locked):   ../audio/vo/vo.wav (37.49 s, mono 48k)
  - cue list:             cues.json   [{t, file, gain_db, note, ...optional}]
  - raw SFX:              sfx/*.mp3   (Epidemic Sound via Higgsfield, see sfx/SOURCES.json)

Cue fields
  rate      varispeed factor (sync is in original-clip seconds); reverse: play backwards
  t         timeline seconds (our VO timeline) where the clip's `sync` point lands
  file      path relative to sound/
  event     physical event name from director/events.json for contact cues
  bus       bed (default) or reaction for an actor's vocal response
  gain_db   gain after the clip is peak-normalised to -1 dBFS
  note      free text
  optional: trim [a,b] seconds inside the file, sync (s into trimmed clip, default 0),
            fade_in / fade_out (s), lp / hp (Hz), pan (-1..1), duck_db (gain reduction when VO
            is active, default 4), loop_to (timeline s: loop clip with crossfades up to this time),
            env [[t,db],...] timeline gain automation (linear-interp in dB, added to gain_db),
            width (stereo width 0..1, default 0.5), af (ffmpeg audio filter chain applied to the clip, v2)

Outputs (48 kHz stereo, 24-bit)
  sfx_bed.wav   ambience + SFX only, at exactly the gain used inside the master (pre-limiter)
  work/reactions.wav   actor reactions only, excluded from contact detection
  master.wav    VO + bed + reactions, TARGET_LUFS (-10) integrated, true peak <= -1 dBTP
"""
import json, re, subprocess, sys, tempfile, os
from pathlib import Path
import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
VO = HERE.parent / 'audio' / 'vo' / 'vo.wav'   # v2 locked VO (Archie, 37.49 s)
SR = 48000
N_FRAMES, FPS = json.load(open(HERE.parent / 'audio' / 'vo' / 'vo.lines.json'))['N'], 30
N = N_FRAMES * SR // FPS          # exactly 1139 frames = 37.9667 s
DUR = N / SR
TARGET_LUFS = -10.0   # brief: master -9 to -11 LUFS (war refs -8.5)
TP_CEIL = -1.0
BED_CEIL = -4.5   # dBFS ceiling of the SFX bus before master gain (~ -3 dBTP after master gain)


def decode(path, ch=2):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 'f32le', '-ac', str(ch),
                          '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).astype(np.float64)


def ffmpeg_filter(x, af):
    """Run a stereo/mono float buffer through an ffmpeg audio filter chain."""
    ch = x.shape[1]
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f64le', '-ac', str(ch), '-ar', str(SR), '-i', '-',
                        '-af', af, '-f', 'f64le', '-ac', str(ch), '-ar', str(SR), '-'],
                       input=x.astype(np.float64).tobytes(), capture_output=True, check=True)
    y = np.frombuffer(p.stdout, np.float64).reshape(-1, ch)
    out = np.zeros_like(x)
    n = min(len(x), len(y)); out[:n] = y[:n]
    return out


def measure(x):
    """EBU R128 integrated loudness, LRA and true peak via ffmpeg ebur128."""
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
        tmp = f.name
    write_wav(tmp, x)
    r = subprocess.run(['ffmpeg', '-nostats', '-i', tmp, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    os.unlink(tmp)
    summ = r[r.rfind('Summary:'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', summ).group(1))
    lra = float(re.search(r'LRA:\s+(-?[\d.]+) LU', summ).group(1))
    tp = float(re.search(r'Peak:\s+(-?[\d.inf]+) dBFS', summ).group(1))
    return I, lra, tp


def write_wav(path, x):
    """Write float buffer as 48 kHz 24-bit PCM WAV."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ac', str(x.shape[1]), '-ar', str(SR), '-i', '-',
                    '-c:a', 'pcm_s24le', str(path)], input=np.clip(x, -1, 1).astype(np.float64).tobytes(), check=True)


def db(v):
    return 10 ** (v / 20)


def biquad(x, kind, f):
    sos = signal.butter(4, f, kind, fs=SR, output='sos')
    return signal.sosfilt(sos, x, axis=0)


def load_clip(cue, cache={}):
    f = HERE / cue['file']
    if f not in cache:
        y = decode(f)
        cache[f] = y / (np.abs(y).max() + 1e-12) * db(-1)  # peak-normalise to -1 dBFS
    y = cache[f].copy()
    if 'trim' in cue:
        a, b = cue['trim']; y = y[int(a * SR):int(b * SR)]
    if cue.get('reverse'): y = y[::-1].copy()
    if 'rate' in cue and cue['rate'] != 1.0:   # varispeed (pitch + duration), like tape
        from fractions import Fraction
        fr = Fraction(cue['rate']).limit_denominator(100)
        y = signal.resample_poly(y, fr.denominator, fr.numerator, axis=0)
    if 'hp' in cue: y = biquad(y, 'highpass', cue['hp'])
    if 'lp' in cue: y = biquad(y, 'lowpass', cue['lp'])
    if 'af' in cue: y = ffmpeg_filter(y, cue['af'])   # v2: optional ffmpeg EQ chain (e.g. presence boost for phone speakers)
    return y


def fade(y, fi, fo):
    n = len(y)
    if fi:
        k = min(n, int(fi * SR)); y[:k] *= np.sin(np.linspace(0, np.pi / 2, k))[:, None] ** 2
    if fo:
        k = min(n, int(fo * SR)); y[n - k:] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 2
    return y


def loop_fill(y, length, xf=1.5):
    """Loop y with equal-power crossfades until `length` samples."""
    k = int(xf * SR)
    out = y.copy()
    while len(out) < length:
        a = out[-k:] * np.cos(np.linspace(0, np.pi / 2, k))[:, None]
        b = y[:k] * np.sin(np.linspace(0, np.pi / 2, k))[:, None]
        out = np.concatenate([out[:-k], a + b, y[k:]])
    return out[:length]


def vo_activity(vo):
    """0..1 voice activity envelope (fast attack, slow release) for ducking."""
    hop = 240
    m = vo.mean(1)
    k = len(m) // hop
    e = 10 * np.log10(np.mean(m[:k * hop].reshape(k, hop) ** 2, 1) + 1e-12)
    a = np.clip((e + 50) / 18, 0, 1)
    env = np.zeros_like(a); s = 0.0
    att, rel = np.exp(-1 / (0.02 * SR / hop)), np.exp(-1 / (0.30 * SR / hop))
    for i, v in enumerate(a):
        c = att if v > s else rel
        s = c * s + (1 - c) * v; env[i] = s
    return np.interp(np.arange(len(m)), np.arange(k) * hop + hop / 2, env)


def render_bed(cues, act):
    bed = np.zeros((N, 2))
    t_axis = np.arange(N) / SR
    for c in cues:
        y = load_clip(c)
        start = int(round((c['t'] - c.get('sync', 0.0) / c.get('rate', 1.0)) * SR))
        if 'loop_to' in c:
            y = loop_fill(y, int(round(c['loop_to'] * SR)) - start)
        y = fade(y, c.get('fade_in', 0.0), c.get('fade_out', 0.0))
        w = c.get('width', 0.5)   # ref: everything above ~300 Hz is near-mono; only the LF bed is wide
        mid, side = (y[:, 0] + y[:, 1]) / 2, (y[:, 0] - y[:, 1]) / 2 * w
        y = np.stack([mid + side, mid - side], 1)
        if 'pan' in c:
            p = (c['pan'] + 1) * np.pi / 4
            y = y * np.array([np.cos(p), np.sin(p)]) * np.sqrt(2)
        a, b = max(start, 0), min(start + len(y), N)
        if b <= a: continue
        seg = y[a - start:b - start] * db(c['gain_db'])
        g = np.ones(b - a)
        if 'env' in c:
            pts = np.array(c['env'], float)
            g *= db(np.interp(t_axis[a:b], pts[:, 0], pts[:, 1]))
        g *= db(-c.get('duck_db', 4.0) * act[a:b])
        bed[a:b] += seg * g[:, None]
    return bed


def process_vo():
    v = decode(VO, ch=1)
    v = np.pad(v, ((0, max(0, N - len(v))), (0, 0)))[:N]
    # gentle broadcast VO chain: HPF, presence-safe compression to tame peaks (VO PLR ~19.6 dB)
    v = ffmpeg_filter(v, 'highpass=f=70,acompressor=threshold=-26dB:ratio=3:attack=4:release=120:knee=4,'
                         'acompressor=threshold=-14dB:ratio=6:attack=1:release=60:knee=2')
    return np.repeat(v, 2, axis=1)


def true_peak_limit(x, ceiling_db):
    lim = db(ceiling_db)
    return ffmpeg_filter(x, f'aresample=192000,alimiter=limit={lim:.4f}:attack=1:release=60:level=disabled:asc=1,'
                            f'aresample={SR}')


def main():
    cues = json.loads((HERE / 'cues.json').read_text())
    vo = process_vo()
    I_vo, _, _ = measure(vo)
    vo *= db(-16.0 - I_vo)                      # VO stem at -16 LUFS before master gain
    act = vo_activity(vo)
    if any(c.get('bus', 'bed') not in ('bed', 'reaction') for c in cues):
        raise ValueError('Expected bed or reaction bus')
    bed = render_bed([c for c in cues if c.get('bus', 'bed') == 'bed'], act)
    reactions = render_bed([c for c in cues if c.get('bus') == 'reaction'], act)
    # SFX bus peak limiter: ElevenLabs hits have a higher crest factor than the reference SFX
    # (ref non-vocal stem peaks -2.4 dBFS at similar 10 ms RMS). Shave transient spikes only.
    bed = true_peak_limit(bed, BED_CEIL)
    mix = vo + bed + reactions
    I0, _, _ = measure(mix)
    g = TARGET_LUFS - I0
    ceiling = TP_CEIL - 0.4
    for _ in range(6):
        out = true_peak_limit(mix * db(g), ceiling)
        I, lra, tp = measure(out)
        if tp > TP_CEIL - 0.05: ceiling -= (tp - TP_CEIL) + 0.1
        g += TARGET_LUFS - I
        if abs(I - TARGET_LUFS) < 0.05 and tp <= TP_CEIL - 0.05: break
    (HERE / 'work').mkdir(exist_ok=True)
    write_wav(HERE / 'master.wav', out)
    write_wav(HERE / 'work' / 'reactions.wav', reactions * db(g))
    write_wav(HERE / 'sfx_bed.wav', bed * db(g))
    write_wav(HERE / 'work' / 'vo_stem.wav', vo * db(g))
    Ib, lrab, tpb = measure(bed * db(g)); Iv, _, _ = measure(vo * db(g))
    print(json.dumps({'master': {'I': I, 'LRA': lra, 'TP': tp, 'master_gain_db': round(g, 2)},
                      'bed_only': {'I': Ib, 'LRA': lrab, 'TP': tpb}, 'vo_only_I': Iv,
                      'vo_minus_bed_LU': round(Iv - Ib, 1)}, indent=1))


if __name__ == '__main__':
    main()
