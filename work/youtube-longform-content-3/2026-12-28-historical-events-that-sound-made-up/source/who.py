import run,man,skia,lib
from base import *
P=set();cur=[None];o=man.draw
def d(c,f,m,**k):
    if not m.C.get('skirt'):P.add(cur[0])
    return o(c,f,m,**k)
man.draw=d
sf=skia.Surface(480,270)
for k in range(len(run.SHOTS)):
    cur[0]=run.NAME[k];L=run.T0[k+1]-run.T0[k]
    for q in(.08,.35,.65,.95):
        if run.NAME[k] in P:break
        c=sf.getCanvas();c.save();c.scale(.25,.25);run.paint(c,k,L*q);c.restore()
print(len(P),'of',len(run.NAME));V=[n for n in run.NAME if n in P or n in('weight','howbig')];print(*V);open('redo.txt','w').write(' '.join(V))
