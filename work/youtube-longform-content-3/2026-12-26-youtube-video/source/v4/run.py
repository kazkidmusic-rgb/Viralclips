import sys,os
from scenes import *
def shot_of(T):
    k=0
    while k<7 and T>=CUT[k+1]-1e-6:k+=1
    return k
_c={}
def frame(n,sf):
    T=n/FPS;k=shot_of(T);t=T-CUT[k]
    if k not in _c:_c.clear();_c[k]=SH[k](CUT[k+1]-CUT[k]+.1)
    c=sf.getCanvas();c.save();_c[k].draw(c,t,int(round(t*FPS)));c.restore()
    for q,(a,b) in {2:('FFCD40','14679E'),4:('FFCD40','23787E')}.items():
        u=(T-CUT[q]+.30)/.62
        if 0<u<1:wipe(c,u,a,b)
if __name__=='__main__':
    sf=skia.Surface(W,H);d=sys.argv[2];os.makedirs(d,exist_ok=True);L=[int(x) for x in sys.argv[1].split(',')] if ',' in sys.argv[1] else range(*map(int,sys.argv[1].split(':')))
    for n in L:frame(n,sf);sf.makeImageSnapshot().save(f'{d}/{n:04d}.jpg',skia.kJPEG,95)
