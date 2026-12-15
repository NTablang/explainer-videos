#!/usr/bin/env python3
"""Measured report for v2 master.wav / sfx_bed.wav -> work/report.json.
ebur128, silencedetect (>150 ms at -60/-50/-40 dB), duration/frames, voice-over-bed per line + per word, SFX onsets with two
detectors (A: v1 10 ms RMS-jump detector; B: the judge's measure2 spectral-flux detector on the bed stem), first onset,
onsets per 10 s, and the hook check (0-6.5 s: bed band levels, voice over the 150-2000 Hz bed, engine throb modulation)."""
import json, re, subprocess, sys, numpy as np
from pathlib import Path
from scipy import signal
from scipy.ndimage import median_filter
H = Path(__file__).resolve().parents[1]
ROOT = H.parent
SR = 48000
def dec(p, ch=1):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],
                                        capture_output=True, check=True).stdout, np.float32).astype(np.float64)
def ebu(p):
    r = subprocess.run(['ffmpeg','-nostats','-i',str(p),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    s = r[r.rfind('Summary:'):]
    g = lambda k: float(re.search(k, s).group(1))
    return dict(I=g(r'I:\s+(-?[\d.]+) LUFS'), LRA=g(r'LRA:\s+(-?[\d.]+) LU'), TP=g(r'Peak:\s+(-?[\d.inf]+) dBFS'))
def silences(p, thr):
    r = subprocess.run(['ffmpeg','-nostats','-i',str(p),'-af',f'silencedetect=n={thr}dB:d=0.15','-f','null','-'],capture_output=True,text=True).stderr
    return [float(x) for x in re.findall(r'silence_duration: ([\d.]+)', r)]
def rmsdb(x): return 10*np.log10(np.mean(x**2)+1e-12)
out = {}
for name in ['master.wav', 'sfx_bed.wav', 'work/vo_stem.wav']:
    p = H / name
    info = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=sample_rate,channels','-of','json',str(p)],
                          capture_output=True,text=True).stdout
    j = json.loads(info); d = float(j['format']['duration'])
    out[name] = dict(duration_s=d, frames_at_30=round(d*30, 3), sample_rate=j['streams'][0]['sample_rate'],
                     channels=j['streams'][0]['channels'], **ebu(p),
                     silences_over_150ms={str(t): len(silences(p, t)) for t in (-60, -50, -40)})
bed = dec(H/'sfx_bed.wav'); vo = dec(H/'work/vo_stem.wav'); dur = len(bed)/SR
hop = 480; k = len(bed)//hop
eb = 10*np.log10(np.mean(bed[:k*hop].reshape(k,hop)**2,1)+1e-12)
ev = 10*np.log10(np.mean(vo[:k*hop].reshape(k,hop)**2,1)+1e-12)
# detector A (v1): 10 ms RMS jumps >= 6 dB over the previous 50 ms and >= 6 dB above the 1 s running median, >= 120 ms apart
med = median_filter(eb, 101); onA, last = [], -1
for i in range(5, k):
    if eb[i] - eb[i-5] >= 6 and eb[i] - med[i] >= 6 and (i - last) * hop / SR >= 0.12:
        onA.append(round(i*hop/SR, 2)); last = i
# detector B (judge, refs/tools/measure2.py): spectral flux peaks on the bed, height median + 3 std, >= 0.12 s apart
def flux_onsets(x, sr):
    f, t, S = signal.stft(x, sr, nperseg=2048, noverlap=1536)
    mag = np.abs(S); fl = np.maximum(0, np.diff(mag, axis=1)).sum(0); fl = fl / (fl.max() + 1e-12)
    thr = np.median(fl) + 3 * np.std(fl)
    pk, _ = signal.find_peaks(fl, height=thr, distance=int(0.12 * sr / 512))
    return (t[1:][pk]).round(2).tolist()
bed44 = signal.resample_poly(bed, 147, 160)       # judge ran at 44.1 kHz
onB = flux_onsets(bed44, 44100)
out['sfx_onsets'] = dict(A_rms_jump=dict(count=len(onA), per_10s=round(len(onA)/dur*10, 1), first=onA[0] if onA else None, times=onA),
                         B_flux_judge=dict(count=len(onB), per_10s=round(len(onB)/dur*10, 1), first=onB[0] if onB else None, times=onB))
words = json.load(open(ROOT/'audio'/'vo'/'vo.words.json'))
lines = json.load(open(ROOT/'audio'/'vo'/'vo.lines.json'))['lines']
diffs = []
for w in words:
    a, b = int(w['s']*SR/hop), max(int(w['s']*SR/hop)+1, int(w['e']*SR/hop))
    diffs.append(10*np.log10(np.mean(10**(ev[a:b]/10))) - 10*np.log10(np.mean(10**(eb[a:b]/10))))
out['vo_over_bed_per_word_db'] = dict(median=round(float(np.median(diffs)),1), p10=round(float(np.percentile(diffs,10)),1),
                                     min=round(float(np.min(diffs)),1),
                                     worst=[(words[i]['w'], round(words[i]['s'],2), round(float(diffs[i]),1)) for i in np.argsort(diffs)[:6]])
per_line = {}
for L in lines:   # RMS of voice vs bed over the line's spoken words (first word onset -> last word end)
    ws = [w for w in words if L['start_s'] - 1e-6 <= w['s'] < L['end_s'] - 1e-6]
    A, B = int(ws[0]['s']*SR), int(ws[-1]['e']*SR)
    per_line['L%d' % L['line']] = round(rmsdb(vo[A:B]) - rmsdb(bed[A:B]), 1)
out['vo_over_bed_per_line_db'] = per_line
out['bed_rms_dbfs_median'] = round(float(np.median(eb)), 1)
act = np.where(ev > -45)[0]
out['voice_on_s'] = round(act[0]*hop/SR, 3); out['voice_end_s'] = round(act[-1]*hop/SR, 3)
out['tail_after_voice_s'] = round(dur - act[-1]*hop/SR, 3)
# HOOK (0-6.48 s = L1): band levels of the bed, voice over the mid-band bed (phone speaker band), engine throb (AM in 150-2000 Hz)
A, B = 0, int(6.48*SR)
sos = signal.butter(4, [150, 2000], 'bandpass', fs=SR, output='sos'); bm = signal.sosfilt(sos, bed[A:B])
sosl = signal.butter(4, 150, 'lowpass', fs=SR, output='sos'); bl = signal.sosfilt(sosl, bed[A:B])
vm = signal.sosfilt(sos, vo[A:B])
env = np.sqrt(np.convolve(bm**2, np.ones(480)/480, 'same'))[::480]            # 100 Hz envelope
e = env - env.mean(); P = np.abs(np.fft.rfft(e*np.hanning(len(e))))**2; fr = np.fft.rfftfreq(len(e), 1/100)
m = (fr >= 1) & (fr <= 12); i = np.argmax(P[m])
out['hook'] = dict(bed_rms_db=round(rmsdb(bed[A:B]),1), bed_sub150_db=round(rmsdb(bl),1), bed_150_2000_db=round(rmsdb(bm),1),
                   voice_150_2000_over_bed_150_2000_db=round(rmsdb(vm)-rmsdb(bm),1),
                   throb_peak_hz=round(float(fr[m][i]),2), throb_peak_to_median_db=round(float(10*np.log10(P[m][i]/np.median(P[m]))),1),
                   bed_150_2000_first_0p5s_db=round(rmsdb(bm[:SR//2]),1))
json.dump(out, open(H/'work'/'report.json','w'), indent=1)
pr = {k: v for k, v in out.items() if k != 'sfx_onsets'}
print(json.dumps(pr, indent=1))
for d, v in out['sfx_onsets'].items(): print('onsets', d, v['count'], v['per_10s'], '/10s, first', v['first'])
