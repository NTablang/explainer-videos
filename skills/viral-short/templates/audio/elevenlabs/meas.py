#!/usr/bin/env python3
"""meas.py <out.json> <wav> [--text file] [--words words.json] [--heard heard.words.json]
Same method for reference stems and our takes:
  F0: YIN (cmnd<0.2, 70-400 Hz) on 40 ms / 10 ms-hop frames within 30 dB of the p95 frame energy;
      median, p25, p75, IQR in semitones, std in semitones (expressiveness). Also measure2.py-method median (GENRE_STATS comparability).
  pauses: 10 ms frames < p95-30 dB, runs >= 0.12 s inside the speech span.
  wpm_span = words / speech span; wpm_inner = words / (span - pauses).
  loudness: ffmpeg ebur128 I / LRA / true peak; clip = samples |x| >= 0.999; noise floor = p5 frame dBFS inside span.
  WER: Parakeet as-heard words (kit words.py) vs text, normalised (lowercase, no punctuation).
"""
import argparse
import json
import re
import subprocess
import unicodedata

import numpy as np
import soundfile as sf
from scipy import signal

ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('wav')
ap.add_argument('--text'); ap.add_argument('--words'); ap.add_argument('--heard')
a = ap.parse_args()

x, sr = sf.read(a.wav, always_2d=True); x = x.mean(1)
clip = float(np.mean(np.abs(x) >= 0.999))
peak = float(np.max(np.abs(x)))
v = signal.resample_poly(x, 16000, sr) if sr != 16000 else x; SR = 16000
hop = 160; fl = 640
e = np.array([20 * np.log10(np.sqrt(np.mean(v[i:i + hop] ** 2)) + 1e-9) for i in range(0, len(v) - hop, hop)])
p95 = np.percentile(e, 95); sil = e < p95 - 30
idx = np.where(~sil)[0]; A, B = idx[0], idx[-1]
ps = []; run = 0
for s in sil[A:B + 1]:
    if s: run += 1
    else:
        if run * 0.01 >= 0.12: ps.append(round(run * 0.01, 2))
        run = 0
span = (B - A) * 0.01
noise = float(np.percentile(e[A:B + 1], 5))

# YIN
tmin, tmax = SR // 400, SR // 70
f0 = []
for i in range(0, len(v) - fl - tmax, hop):
    fi = i // hop
    if fi >= len(e) or e[fi] < p95 - 30: continue
    seg = v[i:i + fl + tmax]
    w = seg[:fl]
    # difference function d(tau) = sum (x_j - x_{j+tau})^2, j<fl
    cs = np.concatenate([[0], np.cumsum(seg ** 2)])
    r = signal.fftconvolve(seg, w[::-1], mode='full')[fl - 1:fl - 1 + tmax + 1]
    taus = np.arange(tmax + 1)
    d = cs[fl] + (cs[taus + fl] - cs[taus]) - 2 * r
    d[0] = 0
    cm = d[1:] * np.arange(1, tmax + 1) / (np.cumsum(d[1:]) + 1e-12)
    cm = np.concatenate([[1], cm])
    cand = np.where(cm[tmin:tmax] < 0.2)[0]
    if not len(cand): continue
    k = tmin + cand[0]
    while k + 1 < tmax and cm[k + 1] < cm[k]: k += 1
    if 1 <= k < tmax:
        a0, b0, c0 = cm[k - 1], cm[k], cm[k + 1]; den = a0 - 2 * b0 + c0
        kk = k + (0.5 * (a0 - c0) / den if abs(den) > 1e-12 else 0)
    else: kk = k
    f0.append(SR / kk)
f0 = np.array(f0)
med = float(np.median(f0)); q1, q3 = np.percentile(f0, [25, 75])
st = 12 * np.log2(f0 / med)

# measure2.py method (GENRE_STATS narrator_f0_hz)
x4 = signal.resample_poly(x, 1, 4); s4 = sr // 4; f4 = int(0.04 * s4); m2 = []
rdb = lambda z: 20 * np.log10(np.sqrt(np.mean(z ** 2)) + 1e-12)
gl = rdb(x4)
for i in range(0, len(x4) - f4, f4):
    fr = x4[i:i + f4] * np.hanning(f4)
    if rdb(fr) < gl - 10: continue
    ac = np.correlate(fr, fr, 'full')[f4 - 1:]; lo, hi = int(s4 / 400), int(s4 / 70)
    k = lo + int(np.argmax(ac[lo:hi]))
    if ac[k] > 0.3 * ac[0]: m2.append(s4 / k)

lo = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', a.wav, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                    capture_output=True, text=True).stderr
summ = lo[lo.rfind('Summary'):]
g = lambda pat: (lambda m: float(m.group(1)) if m else None)(re.search(pat, summ))
I, LRA, TP = g(r'I:\s+(-?[\d.]+) LUFS'), g(r'LRA:\s+(-?[\d.]+) LU'), g(r'Peak:\s+(-?[\d.]+) dBFS')

NUM = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()


def normalize_words(text):
    """Keep contractions intact for both word counts and transcript comparison."""
    text = text.lower().replace("’", "'").replace("‘", "'")
    # A transcript may spell “résumé” as “resume”. Count both as one word.
    text = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))
    words = re.findall(r"[a-z0-9]+(?:'[a-z0-9]+)*", text)
    return [NUM[int(word)] if word.isdigit() and int(word) < len(NUM) else word for word in words]


nw = None; wer = None; heard = None
if a.words:
    nw = len(json.load(open(a.words)))
if a.text:
    with open(a.text, encoding="utf-8") as source:
        ref = normalize_words(source.read())
    nw = len(ref)
    if not nw:
        ap.error("--text must contain at least one spoken word")
    if a.heard:
        with open(a.heard, encoding="utf-8") as transcript:
            hyp = normalize_words(" ".join(token["w"] for token in json.load(transcript)))
        heard = " ".join(hyp)
        D = np.zeros((len(ref) + 1, len(hyp) + 1), int); D[:, 0] = range(len(ref) + 1); D[0, :] = range(len(hyp) + 1)
        for i in range(1, len(ref) + 1):
            for j in range(1, len(hyp) + 1):
                D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + (ref[i - 1] != hyp[j - 1]))
        wer = round(D[-1, -1] / len(ref), 3)
inner = span - sum(ps)
out = dict(file=a.wav, sr=sr, dur=round(len(x) / sr, 2), speech_span=round(span, 2), words=nw,
           wpm_span=round(nw / span * 60, 1) if nw else None, wpm_inner=round(nw / inner * 60, 1) if nw else None,
           pauses=ps, n_pauses=len(ps), pause_total=round(sum(ps), 2), pauses_0p2_1p0=sum(0.2 <= p <= 1.0 for p in ps),
           f0_med=round(med, 1), f0_p25=round(float(q1), 1), f0_p75=round(float(q3), 1),
           f0_iqr_st=round(float(12 * np.log2(q3 / q1)), 2), f0_std_st=round(float(np.std(st)), 2),
           f0_p10_p90_st=round(float(np.percentile(st, 90) - np.percentile(st, 10)), 2), f0_frames=int(len(f0)),
           f0_m2_med=round(float(np.median(m2)), 1) if m2 else None,
           lufs_I=I, LRA=LRA, true_peak_dbfs=TP, sample_peak=round(peak, 4), clip_frac=clip, noise_floor_dbfs=round(noise, 1),
           wer=wer, heard=heard)
json.dump(out, open(a.out, 'w'), indent=1)
print(json.dumps({k: out[k] for k in ['wpm_span', 'wpm_inner', 'n_pauses', 'f0_med', 'f0_iqr_st', 'f0_std_st', 'f0_m2_med', 'LRA', 'wer']}))
