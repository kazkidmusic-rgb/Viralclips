import sys,os
from s1 import *
T0=[a for a,_ in SHOTS]+[END];_c={};_im={}
def shot(k):
    if k not in _c:
        for q in [q for q in _c if q<k-1]:del _c[q]
        _c[k]=SHOTS[k][1](T0[k+1]-T0[k]+.8)
    return _c[k]
def paint(c,k,t):c.save();shot(k).draw(c,t,int(round(t*FPS)));c.restore()
def frame(n,c):
    T=n/FPS;k=0
    while k<len(SHOTS)-1 and T>=T0[k+1]-1e-6:k+=1
    t=T-T0[k];paint(c,k,t)
    if k in TURN and t<TURN[k]:
        if k not in _im:sf=skia.Surface(W,H);paint(sf.getCanvas(),k-1,T0[k]-T0[k-1]);_im[k]=sf.makeImageSnapshot()
        pageturn(c,_im[k],t/TURN[k])
    if T>T0[5] and k<18:bug(c,sm((T-T0[5]-.5)/.4))
if __name__=='__main__':
    sf=skia.Surface(W,H);d=sys.argv[2];os.makedirs(d,exist_ok=True);a=sys.argv[1];L=[int(float(x)*24) if '.' in x else int(x) for x in a.split(',')] if ',' in a else range(*map(int,a.split(':')))
    for n in L:frame(n,sf.getCanvas());sf.makeImageSnapshot().save(f'{d}/{n:04d}.jpg',skia.kJPEG,95)
