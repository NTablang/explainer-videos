"""Judge-parity check: demucs two-stem split of master.wav (work/sep/htdemucs/master44/), then the judge's measure2 metrics on the
no_vocals stem: flux onsets (first, per 10 s), voice-minus-bed, local 0.5 s voice-minus-bed minima. -> work/judge_parity.json"""
import json, subprocess, numpy as np
from scipy import signal
from pathlib import Path
H = Path(__file__).resolve().parents[1]; D = next((H/'work'/'sep').glob('*/master44'))
def mono(p, sr=44100):
    x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(sr),'-'],
                                     capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    return x, sr
v, sr = mono(D/'vocals.wav'); b, _ = mono(D/'no_vocals.wav'); dur = len(b)/sr
def rms_db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
f, t, S = signal.stft(b, sr, nperseg=2048, noverlap=1536)
mag = np.abs(S); fl = np.maximum(0, np.diff(mag, axis=1)).sum(0); fl = fl/(fl.max()+1e-12)
pk, _ = signal.find_peaks(fl, height=np.median(fl)+3*np.std(fl), distance=int(0.12*sr/512))
on = (t[1:][pk]).round(2).tolist()
w = json.load(open(H.parent/'audio'/'vo'/'vo.words.json')); loc = []
for k in range(int(dur*2)):
    a, bb = int(k*sr/2), int((k+1)*sr/2)
    if any(x['s'] < (k+1)/2 and x['e'] > k/2 for x in w): loc.append((k/2, round(rms_db(v[a:bb])-rms_db(b[a:bb]), 1)))
O = dict(voice_minus_bed_db=round(rms_db(v)-rms_db(b), 1), onsets_first_s=on[0] if on else None, onsets_count=len(on),
         onsets_per_10s=round(10*len(on)/dur, 2), onsets=on, local_vmb_min8=sorted(loc, key=lambda z: z[1])[:8])
json.dump(O, open(H/'work'/'judge_parity.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in O.items() if k != 'onsets'})); print('onsets', on)
