import sys, numpy as np
from PIL import Image
for p in sys.argv[1:]:
    a=np.asarray(Image.open(p).convert('RGB')).astype(float)/255
    lum=0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
    mx=a.max(-1); mn=a.min(-1); sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    r,g,b=a[...,0],a[...,1],a[...,2]
    lit=lum>0.15
    warm=((r>b*1.15)&(r>=g*0.95)&lit).mean()*100
    cool=((b>r*1.05)&lit).mean()*100
    top=lum>=np.percentile(lum,97); hc=a[top].mean(0)*255
    print(f"{p}: mean {lum.mean():.3f} p95 {np.percentile(lum,95):.3f} sat {sat.mean():.3f} warm% {warm:.1f} cool% {cool:.1f} highlight #{int(hc[0]):02x}{int(hc[1]):02x}{int(hc[2]):02x}")
