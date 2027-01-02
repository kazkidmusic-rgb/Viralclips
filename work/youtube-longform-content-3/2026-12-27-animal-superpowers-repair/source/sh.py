import sys,run
from run import *
P=[]
for a in sys.argv[1:]:
    n,o=a.split('=');i=NAME.index(n);P+=[T0[i]+float(q) for q in o.split(',') if T0[i]+float(q)<T0[i+1]]
r=-(-len(P)//4);sf=skia.Surface(W,H);S=skia.Surface(1920,270*r);C=S.getCanvas()
for k,T in enumerate(P):frame(int(T*24),sf.getCanvas());C.drawImageRect(sf.makeImageSnapshot(),skia.Rect.MakeXYWH(k%4*480,k//4*270,480,270),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
S.makeImageSnapshot().save('ps.png',skia.kPNG)
