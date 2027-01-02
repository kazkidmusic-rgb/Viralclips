"""how long every label is readable: seconds per scene, reports < 1.8 s; also labels outside margins or over the logo"""
import run,h16,land,b1,b2,b3,skia,base,w,h6,x,y,z,sys
from lib import font
from collections import defaultdict
D=defaultdict(float);B={};cur=[None];st=.25;ol=land.label
def lab(c,s,x_,y_,t,sz=64,h=land.NV,bg='FFFFFF',tail=None):
    ol(c,s,x_,y_,t,sz,h,bg,tail)
    if t>.2:
        D[(cur[0],s)]+=st;m=c.getTotalMatrix();W_=font(sz).measureText(s);r=m.mapRect(skia.Rect.MakeXYWH(x_-W_/2-26,y_-sz*.62,W_+52,sz*1.24));B[(cur[0],s)]=tuple(round(v) for v in(r.left(),r.top(),r.right(),r.bottom()))
for m in(land,h16,b1,b2,b3,base,w,h6,x,y,z):
    if hasattr(m,'label'):m.label=lab
sf=skia.Surface(1920,1080)
for k,n in enumerate(run.NAME):
    if k in run.CARDS or n=='outro':continue
    cur[0]=n;d=run.T0[k+1]-run.T0[k];t=0.
    while t<d:run.paint(sf.getCanvas(),k,t);t+=st
    L=[(s,v) for (a,s),v in D.items() if a==n];S=sorted(B[(n,s)]+(s,) for s,_ in L)
    for s,v in L:
        if v<1.8 and not(s.isdigit()):print(f'{n:9} {v:4.2f}s of {d:4.1f} {s}')
        a=B[(n,s)]
        if a[0]<48 or a[2]>1872 or a[1]<27 or a[3]>1053 or(a[2]>1645 and a[1]<155):print(n,'PLACE',s,a) if not s.isdigit() else None
