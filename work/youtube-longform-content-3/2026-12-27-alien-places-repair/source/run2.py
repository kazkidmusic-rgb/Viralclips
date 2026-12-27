import sys,os,kit
from s1 import *
import pa,pb,pc
SHOTS=SHOTS[:-1]+pa.SH+pb.SH+pc.SH;END=661.5;T0=[a for a,_ in SHOTS]+[END];_c={};_im={}
CARDS=[4]+[i for i in range(18,len(SHOTS)) if any(abs(SHOTS[i][0]-kit.card(n))<1e-6 for n in range(1,10))];TURN={}
for i in CARDS:TURN[i]=.62;TURN[i+1]=.55
# version 4: extra stillness after some shots (whole frames), so every text can be read. OT0 = version 3 times, M = old time -> new time
OT0=T0[:];OEND=END;GAP={5:8,10:36,18:10,28:14,39:10,42:8,50:10,60:32,70:14,80:10,90:14,101:10,106:10,107:18}
def M(t):return t+sum(v for k,v in GAP.items() if t>=OT0[k+1]-1e-6)/24
T0=[M(a) for a in OT0];END=T0[-1];SHOTS=[(M(a),)+tuple(r) for a,*r in SHOTS]
def shot(k):
    if k not in _c:
        for q in [q for q in _c if q<k-1]:del _c[q]
        _c[k]=SHOTS[k][1](T0[k+1]-T0[k]+.8)
    return _c[k]
ZM={12,29,32,42,69,76,77,79,83,85,88,89,96,97}
def paint(c,k,t):
    c.save()
    if k in ZM:cam_(c,1+.055*min(1.1,t/(T0[k+1]-T0[k])),960,560,960,560)
    shot(k).draw(c,t,int(round(t*FPS)));c.restore()
def frame(n,c):
    T=n/FPS;k=0
    while k<len(SHOTS)-1 and T>=T0[k+1]-1e-6:k+=1
    t=T-T0[k];paint(c,k,t)
    if k in TURN and t<TURN[k]:
        if k not in _im:sf=skia.Surface(W,H);paint(sf.getCanvas(),k-1,T0[k]-T0[k-1]);_im[k]=sf.makeImageSnapshot()
        pageturn(c,_im[k],t/TURN[k])
    if k>4 and k<len(SHOTS)-2 and k not in CARDS:bug(c,1. if k-1 not in CARDS else sm((t-.5)/.4))
if __name__=='__main__':
    sf=skia.Surface(W,H);d=sys.argv[2];os.makedirs(d,exist_ok=True);a=sys.argv[1];L=[int(float(x)*24) for x in a.split(',')] if ',' in a else range(*map(int,a.split(':')))
    for n in L:frame(n,sf.getCanvas());sf.makeImageSnapshot().save(f'{d}/{n:05d}.jpg',skia.kJPEG,95)
