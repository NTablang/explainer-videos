# usage: tighten_vo.py <in.wav> <out.wav> <KEEP_s>   e.g. KEEP=0.16: every silence longer than KEEP is shortened to KEEP
# at its middle (4 ms fades). Use instead of atempo on a take with long pauses (playbook lesson 19).
import sys, numpy as np, soundfile as sf
x,sr=sf.read(sys.argv[1]); x=x if x.ndim==1 else x.mean(1)
hop=int(0.005*sr); n=len(x)//hop
e=np.array([20*np.log10(np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2))+1e-9) for i in range(n)])
pk=np.percentile(e,95); sil=e<pk-32
idx=np.where(~sil)[0]; a,b=idx[0],idx[-1]
runs=[];i=a
while i<=b:
    if sil[i]:
        j=i
        while j<=b and sil[j]: j+=1
        runs.append((i,j)); i=j
    else: i+=1
KEEP=float(sys.argv[3]); lead=0.05
segs=[]; cur=max(0,a*hop-int(lead*sr)); removed=0
for (i,j) in runs:
    d=(j-i)*hop/sr
    if d>KEEP:
        cut=int((d-KEEP)*sr); mid=(i*hop+j*hop)//2
        s0=mid-cut//2; segs.append(x[cur:s0]); cur=s0+cut; removed+=cut/sr
segs.append(x[cur:min(len(x),b*hop+int(0.25*sr))])
fade=int(0.004*sr); out=[]
for s in segs:
    s=s.copy(); 
    if len(s)>2*fade: s[:fade]*=np.linspace(0,1,fade); s[-fade:]*=np.linspace(1,0,fade)
    out.append(s)
y=np.concatenate(out); sf.write(sys.argv[2],y,sr,subtype='PCM_24')
print(f"runs {len(runs)} removed {removed:.2f}s -> {len(y)/sr:.2f}s")
