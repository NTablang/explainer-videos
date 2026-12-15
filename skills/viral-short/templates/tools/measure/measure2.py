#!/usr/bin/env python3
"""Deterministic feature measurement for one Short.  Run with the kit venv python (numpy/scipy/soundfile):
   measure2.py <video.mp4> [out_dir]   -> <out_dir or ./refs/measure>/<id>/measured.json  (+ sep/, frames/, ocr.jsonl)
Every number here is MEASURED; nothing is estimated. Method notes are stored alongside each value.
"""
import json, os, re, subprocess, sys, math
import numpy as np, soundfile as sf
from scipy import signal

import atexit, time
LOCK = "/tmp/shorts_measure.lock"   # one measurement at a time machine-wide (sharing the Mac with another session)
while True:
    try: os.mkdir(LOCK); break
    except FileExistsError: time.sleep(5)
atexit.register(lambda: os.path.isdir(LOCK) and os.rmdir(LOCK))
V = os.path.abspath(sys.argv[1]); ID = os.path.splitext(os.path.basename(V))[0]
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.getcwd(), "refs", "measure"), ID); os.makedirs(D, exist_ok=True)
OUT = {"id": ID, "method": {}}
run = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True)
dur = float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 '{V}'", shell=True))
OUT["duration_s"] = round(dur, 2)

# ------------------------------------------------------------------ audio: separate voice vs rest (demucs)
sep = os.path.join(D, "sep"); wav = os.path.join(D, "audio44.wav")
if not os.path.exists(wav):
    run(f"ffmpeg -y -v error -i '{V}' -vn -ac 2 -ar 44100 '{wav}'")
voc = os.path.join(sep, "htdemucs", "audio44", "vocals.wav"); rest = voc.replace("vocals.wav", "no_vocals.wav")
if not os.path.exists(rest):
    run(f"/tmp/demucs-venv/bin/python -m demucs --two-stems vocals -d mps -o '{sep}' '{wav}' || "
        f"/tmp/demucs-venv/bin/python -m demucs --two-stems vocals -o '{sep}' '{wav}'")

def mono(p):
    x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x
    return x.astype(np.float64), sr

v, sr = mono(voc); b, _ = mono(rest)
def rms_db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
OUT["audio"] = {"voice_rms_db": round(rms_db(v), 1), "bed_rms_db": round(rms_db(b), 1),
                "voice_minus_bed_db": round(rms_db(v) - rms_db(b), 1)}
# bed activity: % of 100 ms windows where bed is within 25 dB of its own peak window
hop = sr // 10
win = np.array([rms_db(b[i:i + hop]) for i in range(0, len(b) - hop, hop)])
OUT["audio"]["bed_active_pct"] = round(100 * float(np.mean(win > win.max() - 25)), 1)
# SFX onsets on the bed: spectral-flux peaks
f, t, S = signal.stft(b, sr, nperseg=2048, noverlap=1536)
mag = np.abs(S); flux = np.maximum(0, np.diff(mag, axis=1)).sum(0); flux = flux / (flux.max() + 1e-12)
thr = np.median(flux) + 3 * np.std(flux)
pk, _ = signal.find_peaks(flux, height=thr, distance=int(0.12 * sr / 512))
onsets = (t[1:][pk]).round(2).tolist()
OUT["audio"]["bed_onsets_s"] = onsets
OUT["audio"]["bed_onsets_per_10s"] = round(10 * len(onsets) / dur, 2)
# music/tonal detection on the bed: harmonic-percussive split by median filtering, + spectral flatness
H = signal.medfilt2d(mag, (1, 31)); P = signal.medfilt2d(mag, (31, 1))
harm_ratio = float((H ** 2).sum() / ((H ** 2).sum() + (P ** 2).sum() + 1e-12))
flat = np.exp(np.mean(np.log(mag + 1e-10), 0)) / (np.mean(mag, 0) + 1e-10)
# tonal persistence: fraction of frames whose strongest bin (100-2000 Hz) persists >= 0.5 s
band = (f > 100) & (f < 2000); peaks = np.argmax(mag[band], 0); runs = []; cur = 1
for a, c in zip(peaks, peaks[1:]):
    if abs(int(a) - int(c)) <= 1: cur += 1
    else: runs.append(cur); cur = 1
runs.append(cur); fps_stft = sr / 512
tonal_persist = sum(r for r in runs if r >= 0.5 * fps_stft) / max(1, len(peaks))
OUT["audio"].update({"bed_harmonic_ratio": round(harm_ratio, 3), "bed_spectral_flatness_median": round(float(np.median(flat)), 4),
                     "bed_tonal_persistence": round(float(tonal_persist), 3)})
OUT["method"]["music"] = "music likely if bed_active_pct>70 AND bed_tonal_persistence>0.35; drone/ambience if active but low persistence; none if bed_active_pct<30"
# narrator pitch: autocorrelation F0 on voiced 40 ms frames of the vocal stem
x = signal.resample_poly(v, 1, 4); srx = sr // 4; fl = int(0.04 * srx); f0s = []
for i in range(0, len(x) - fl, fl):
    fr = x[i:i + fl] * np.hanning(fl)
    if rms_db(fr) < rms_db(x) - 10: continue
    ac = np.correlate(fr, fr, "full")[fl - 1:]; lo, hi = int(srx / 400), int(srx / 70)
    k = lo + int(np.argmax(ac[lo:hi]))
    if ac[k] > 0.3 * ac[0]: f0s.append(srx / k)
OUT["audio"]["narrator_f0_median_hz"] = round(float(np.median(f0s)), 1) if f0s else None
OUT["audio"]["narrator_f0_iqr_hz"] = [round(float(np.percentile(f0s, 25)), 1), round(float(np.percentile(f0s, 75)), 1)] if f0s else None

# ------------------------------------------------------------------ visuals: 10 fps analysis frames
W, Hh = 108, 192
raw = subprocess.run(f"ffmpeg -v error -i '{V}' -vf fps=10,scale={W}:{Hh} -f rawvideo -pix_fmt rgb24 -", shell=True, capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, Hh, W, 3).astype(np.float32) / 255
diff = np.abs(np.diff(fr, axis=0)).mean((1, 2, 3))
d_thr = max(0.02, float(np.median(diff) * 3))
ev, _ = signal.find_peaks(diff, height=d_thr, distance=3)
OUT["visual"] = {"frame_diff_median": round(float(np.median(diff)), 4),
                 "visual_change_events": len(ev), "visual_change_every_s": round(dur / max(1, len(ev)), 2),
                 "first_visual_change_s": round(float((np.argmax(diff > max(0.01, np.median(diff))) + 1) / 10), 2),
                 "change_event_times_s": [round((e + 1) / 10, 1) for e in ev]}
OUT["method"]["visual_change"] = f"10 fps mean abs RGB diff; event = peak > max(0.02, 3x median) {d_thr:.3f}, >=0.3 s apart"
r, g, bl = fr[..., 0], fr[..., 1], fr[..., 2]
mx, mn = fr.max(-1), fr.min(-1); sat = np.where(mx > 0, (mx - mn) / (mx + 1e-6), 0)
rg, yb = r - g, 0.5 * (r + g) - bl
colorful = np.sqrt(rg.std((1, 2)) ** 2 + yb.std((1, 2)) ** 2) + 0.3 * np.sqrt(rg.mean((1, 2)) ** 2 + yb.mean((1, 2)) ** 2)
luma = 0.2126 * r + 0.7152 * g + 0.0722 * bl
OUT["visual"].update({"mean_saturation": round(float(sat.mean()), 3), "mean_luma": round(float(luma.mean()), 3),
                      "luma_contrast_std": round(float(luma.std((1, 2)).mean()), 3),
                      "colorfulness_hasler": round(float(colorful.mean() * 255), 1)})
px = fr[::5].reshape(-1, 3); rng = np.random.default_rng(0); px = px[rng.choice(len(px), min(20000, len(px)), replace=False)]
C = px[rng.choice(len(px), 6, replace=False)]
for _ in range(20):
    lab = np.argmin(((px[:, None] - C[None]) ** 2).sum(-1), 1)
    C = np.array([px[lab == k].mean(0) if np.any(lab == k) else C[k] for k in range(6)])
cnt = np.bincount(lab, minlength=6)
OUT["visual"]["palette"] = [{"hex": "#%02x%02x%02x" % tuple(int(255 * c) for c in C[k]), "share": round(float(cnt[k] / cnt.sum()), 3)}
                            for k in np.argsort(-cnt)]
# subject position: centre of mass of strong edges, averaged
gy, gx = np.gradient(luma, axis=(1, 2)); e = np.hypot(gx, gy); ys, xs = np.mgrid[0:Hh, 0:W]
cy = (e * ys).sum((1, 2)) / (e.sum((1, 2)) + 1e-9) / Hh; cx = (e * xs).sum((1, 2)) / (e.sum((1, 2)) + 1e-9) / W
OUT["visual"]["edge_centroid_mean_xy"] = [round(float(cx.mean()), 3), round(float(cy.mean()), 3)]
OUT["visual"]["edge_density"] = round(float((e > 0.08).mean()), 4)

# ------------------------------------------------------------------ captions: macOS Vision OCR at 6 fps
fd = os.path.join(D, "frames6"); os.makedirs(fd, exist_ok=True)
if not os.listdir(fd):
    run(f"ffmpeg -v error -i '{V}' -vf fps=6,scale=540:960 '{fd}/f_%05d.png'")
ocrj = os.path.join(D, "ocr.jsonl")
if not os.path.exists(ocrj):
    run(f"'{HERE}/ocr' '{fd}' 6 > '{ocrj}'")   # compiled by setup.sh from ocr.swift
recs = [json.loads(l) for l in open(ocrj)]
def cap(rec):  # caption = biggest-text item in lower 75% of frame, conf>0.5, h>2.5% of frame
    c = [i for i in rec["items"] if i["conf"] > 0.5 and i["h"] > 0.025 and i["y"] > 0.25]
    return max(c, key=lambda i: i["h"]) if c else None
cards = []
for rec in recs:
    c = cap(rec); txt = re.sub(r"[^A-Z0-9' ]", "", c["text"].upper()).strip() if c else ""
    if cards and txt == cards[-1]["text"]: cards[-1]["end"] = rec["t"] + 1 / 6
    elif txt: cards.append({"text": txt, "start": rec["t"], "end": rec["t"] + 1 / 6, "y": round(c["y"], 3), "h": round(c["h"], 3), "w": round(c["w"], 3)})
cards = [c for c in cards if c["end"] - c["start"] >= 0.3]
if cards:
    wpc = [len(c["text"].split()) for c in cards]; durs = [c["end"] - c["start"] for c in cards]
    OUT["captions"] = {"cards": len(cards), "words_per_card_mean": round(float(np.mean(wpc)), 2), "words_per_card_max": int(max(wpc)),
                       "card_duration_mean_s": round(float(np.mean(durs)), 2), "text_center_y_mean": round(float(np.mean([c['y'] + c['h'] / 2 for c in cards])), 3),
                       "text_height_frac_mean": round(float(np.mean([c['h'] for c in cards])), 3),
                       "caption_coverage_pct": round(100 * sum(durs) / dur, 1), "first_cards": [c["text"] for c in cards[:8]]}
else:
    OUT["captions"] = {"cards": 0}
OUT["method"]["captions"] = "Vision OCR 6 fps; caption = tallest text in lower 75% with conf>0.5; consecutive identical text merged; cards <0.3 s dropped"

# ------------------------------------------------------------------ script: from Parakeet words.json
wj = os.path.join(D, "words.json")
if os.path.exists(wj):
    w = json.load(open(wj)); text = " ".join(x["w"] for x in w)
    sents = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]
    words = re.findall(r"[A-Za-z']+", text); lw = [x.lower() for x in words]
    def syl(word):
        word = word.lower(); n = len(re.findall(r"[aeiouy]+", word)); return max(1, n - (word.endswith("e") and n > 1))
    sy = sum(syl(x) for x in words)
    fk = 0.39 * len(words) / max(1, len(sents)) + 11.8 * sy / max(1, len(words)) - 15.59
    OUT["script"] = {"words": len(words), "sentences": len(sents), "words_per_sentence": round(len(words) / max(1, len(sents)), 1),
                     "flesch_kincaid_grade": round(fk, 1),
                     "turn_words": {k: lw.count(k) for k in ["but", "so", "then", "and", "until", "because", "now", "instead"]},
                     "you_your_per_100w": round(100 * sum(x in ("you", "your", "you're", "yourself") for x in lw) / max(1, len(lw)), 1),
                     "questions": text.count("?"), "numbers": re.findall(r"\b\d[\d,.]*\b|\b(?:one|two|three|four|five|ten|hundred|thousand|million|billion)s?\b", text.lower()),
                     "first_sentence": sents[0] if sents else "", "last_sentence": sents[-1] if sents else "",
                     "wpm": round(len(words) / (dur / 60), 1), "speech_start_s": w[0]["s"], "speech_end_s": w[-1]["e"],
                     "dead_air_after_last_word_s": round(dur - w[-1]["e"], 2),
                     "sentence_starts_s": [round(w[i]["s"], 2) for i in [0] + [k + 1 for k, x in enumerate(w[:-1]) if x["w"][-1] in ".?!"]]}
json.dump(OUT, open(os.path.join(D, "measured.json"), "w"), indent=1)
print("measured2", ID)
