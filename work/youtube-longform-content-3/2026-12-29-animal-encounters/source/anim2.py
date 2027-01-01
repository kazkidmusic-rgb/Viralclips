"""animals: the same as jumps2, for named animal drawings. Prints start, end and the biggest step in 0.125 s, in the picture"""
import sys,os;sys.path[:0]=[os.getcwd()]
import run,skia,h16,b1,b2,b3
L=[];names=['penguin','orang_','orang','crow','racpiv','racfront','beaver','beluga','lseal','octopus']
def wrap(fn,n):
    def g(c,x,y,*a,**k):
        p=c.getTotalMatrix().mapPoints([skia.Point(float(x),float(y))])[0];L.append((n,p.x(),p.y()));return fn(c,x,y,*a,**k)
    return g
for m in(h16,b1,b2,b3):
    for n in names:
        if hasattr(m,n):setattr(m,n,wrap(getattr(m,n),n))
sf=skia.Surface(1920,1080);last={}
def at(k,t):
    L.clear();run.paint(sf.getCanvas(),k,t);d={}
    for n,x,y in L:d.setdefault(n,[]).append((round(x),round(y)))
    return d
for k,n in enumerate(run.NAME):
    if k in run.CARDS or n in('outro','ten0'):last={};continue
    D=run.T0[k+1]-run.T0[k];N=int(D/.125);P=[at(k,min(i*.125,D-.04)) for i in range(N+1)];w={}
    for a,b in zip(P,P[1:]):
        for q,v in b.items():
            for p in v:
                if q in a:w[q]=max(w.get(q,0),min(abs(p[0]-z[0])+abs(p[1]-z[1]) for z in a[q]))
    for q in sorted({x for p in P for x in p}):
        s=next(p[q] for p in P if q in p);e=[p[q] for p in P if q in p][-1];print(n,q,'start',s[:3],'end',e[:3],'biggest step',w.get(q,0),'| join','-' if q not in last else min(abs(s[0][0]-z[0])+abs(s[0][1]-z[1]) for z in last[q]))
    last=P[-1]
