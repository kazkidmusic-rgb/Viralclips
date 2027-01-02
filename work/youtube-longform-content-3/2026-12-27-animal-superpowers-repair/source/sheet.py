"""contact sheet: sheet.py first last  -> three moments of every scene"""
import sys,run
from run import *
import subprocess
L_=[int(x) if x.isdigit() else NAME.index(x) for x in sys.argv[2].split(',')];n=int(sys.argv[1]);R=[(k,f) for k in L_ for f in np.linspace(.18,.92,n)];co=6;ro=-(-len(R)//co);w,h=480,270
o=skia.Surface(w*co,(h+26)*ro);oc=o.getCanvas();oc.drawPaint(pt('FFFFFF'));sf=skia.Surface(W,H)
for i,(k,f) in enumerate(R):
    T=T0[k]+f*(T0[k+1]-T0[k]);frame(int(T*24),sf.getCanvas());oc.drawImageRect(sf.makeImageSnapshot(),skia.Rect.MakeXYWH(w*(i%co),(h+26)*(i//co)+26,w-4,h-2),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear));text(oc,f'{k} {NAME[k]} {T:.1f}',w*(i%co)+6,(h+26)*(i//co)+20,22,NV,al='l')
o.makeImageSnapshot().save('sheet.png');print(len(SHOTS))
