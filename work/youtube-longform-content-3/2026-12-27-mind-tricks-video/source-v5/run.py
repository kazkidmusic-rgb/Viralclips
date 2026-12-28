import sys,os
from base import *
import b1,ending
for m in ('b2','b3','b4'):
    if os.path.exists(m+'.py'):__import__(m)
SHOTS=[(a,b) for a,b,n in SH];NAME=[n for *_,n in SH];END=SH[-1][0]+ending.LEN;T0=[a for a,_ in SHOTS]+[END]
CARDS=[i for i,a in enumerate(T0[:-1]) if NAME[i].startswith('card')];TURN={}
for i in CARDS:TURN[i]=.62;TURN[i+1]=.55
_c={};_im={}
def shot_(k):
    if k not in _c:
        for q in [q for q in _c if q<k-1]:del _c[q]
        _c[k]=SHOTS[k][1](T0[k+1]-T0[k]+.8)
    return _c[k]
def paint(c,k,t):c.save();shot_(k).draw(c,t,int(round(t*FPS)));c.restore()
def frame(n,c):
    T=n/FPS;k=0
    while k<len(SHOTS)-1 and T>=T0[k+1]-1e-6:k+=1
    t=T-T0[k];c.resetMatrix();paint(c,k,t);c.resetMatrix()
    if k in TURN and t<TURN[k]:
        if k not in _im:sf=skia.Surface(W,H);paint(sf.getCanvas(),k-1,T0[k]-T0[k-1]);_im[k]=sf.makeImageSnapshot()
        c.drawImage(_im[k],0,0,skia.SamplingOptions(),skia.Paint(Alphaf=1-sm(t/TURN[k])))          # calm version: a soft fade, no page turn
    if k not in CARDS and NAME[k] not in ('outro','neg','twelve','whirl','still'):bug(c,1. if k-1 not in CARDS else sm((t-.5)/.4))
if __name__=='__main__':
    sf=skia.Surface(W,H);d=sys.argv[2];os.makedirs(d,exist_ok=True);a=sys.argv[1];L=[int(round(float(x)*24)) for x in a.split(',')] if ',' in a else range(*map(int,a.split(':')))
    for n in L:frame(n,sf.getCanvas());sf.makeImageSnapshot().save(f'{d}/{n:05d}.jpg',skia.kJPEG,95)
