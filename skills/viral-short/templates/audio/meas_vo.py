import sys, os, numpy as np, soundfile as sf
def f0(x, sr):
    fr=int(0.04*sr); hop=int(0.01*sr); out=[]
    for i in range(0,len(x)-fr,hop):
        s=x[i:i+fr]; 
        if np.sqrt(np.mean(s**2))<0.02: continue
        s=s-s.mean(); ac=np.correlate(s,s,'full')[fr-1:]
        lo,hi=int(sr/400),int(sr/70); k=lo+np.argmax(ac[lo:hi])
        if ac[k]>0.4*ac[0]: out.append(sr/k)
    return np.median(out), np.percentile(out,25), np.percentile(out,75)
def pauses(x,sr,thr_db=-40,minp=0.12):
    hop=int(0.01*sr); e=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+hop]**2))+1e-9) for i in range(0,len(x)-hop,hop)])
    pk=np.percentile(e,95); sil=e<pk-30
    idx=np.where(~sil)[0]; a,b=idx[0],idx[-1]; ps=[]; run=0
    for v in sil[a:b+1]:
        if v: run+=1
        else:
            if run*0.01>=minp: ps.append(run*0.01)
            run=0
    return (b-a)*0.01, ps
# usage: meas_vo.py <script.txt> <take1.wav> [take2.wav ...]   (skill venv python)
# prints speech length, pause count + total (refs 0.2-1.0 s), wpm incl./excl. pauses, median F0 (war/history refs ~170 Hz)
W=len(open(sys.argv[1]).read().split())
for n in sys.argv[2:]:
    x,sr=sf.read(n); 
    if x.ndim>1: x=x.mean(1)
    x=x/np.max(np.abs(x))
    d,ps=pauses(x,sr); m,q1,q3=f0(x,sr)
    print(f"{os.path.basename(n):18s} speech {d:5.2f}s  pauses {len(ps):2d} tot {sum(ps):4.2f}s  wpm_all {W/d*60:5.1f}  wpm_inner {W/(d-sum(ps))*60:5.1f}  F0 {m:5.1f} ({q1:.0f}-{q3:.0f})")
