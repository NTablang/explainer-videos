"""Dominant spectral peaks (60-1000 Hz) per window: pitch stability check. usage: pk.py file a-b [win]"""
import sys, subprocess, numpy as np
SR=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
a,b=map(float,sys.argv[2].split('-')); w=float(sys.argv[3]) if len(sys.argv)>3 else 0.5
h=int(w*SR)
for i in range(int(a*SR),int(b*SR)-h,h):
    s=x[i:i+h]*np.hanning(h); P=np.abs(np.fft.rfft(s)); f=np.fft.rfftfreq(h,1/SR); m=(f>60)&(f<1000)
    idx=np.argsort(P[m])[::-1]; fs=f[m][idx]; top=[]
    for q in fs:
        if all(abs(q-t)>8 for t in top): top.append(q)
        if len(top)==4: break
    print(f'{i/SR:6.2f}', ' '.join(f'{q:6.1f}' for q in top))
