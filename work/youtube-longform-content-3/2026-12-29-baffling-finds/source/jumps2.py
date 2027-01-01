"""per person: role (fixed name), start and end place in every scene, and the join to the next scene with the same role"""
import sys,os;sys.path[:0]=[os.getcwd()]
import run,skia,man,sys as S_
mods=[m for m in list(S_.modules.values()) if hasattr(m,'pp')]
key=[None];op=mods[0].pp
def pp(c,k,*a,**kw):
    key[0]=k;return op(c,k,*a,**kw)
for m in mods:m.pp=pp
L=[];o=man.draw
def d(c,f,m,*a,**k):
    M=c.getTotalMatrix();p=M.mapPoints([skia.Point(float(m.wx(f['X'])),float(m.g(m.wx(f['X']))))])[0];C=m.C;L.append((key[0],str((C.get('jac'),C.get('tro'),C.get('hair'),C.get('skin'),C.get('hat'))),round(p.x()),round(p.y())));return o(c,f,m,*a,**k)
man.draw=d
sf=skia.Surface(1920,1080);roles={};prev={}
def at(k,t):
    L.clear();run.paint(sf.getCanvas(),k,t);return {(a,b):(x,y) for a,b,x,y in L}
for k,n in enumerate(run.NAME):
    if k in run.CARDS or n=='outro':prev={};print('--',n);continue
    D=run.T0[k+1]-run.T0[k];N=int(D/.125);P=[at(k,min(i*.125,D-.04)+(.01 if i==0 else 0)) for i in range(N+1)];worst={}
    for a,b in zip(P,P[1:]):
        for q in b:
            if q in a:g=abs(a[q][0]-b[q][0])+abs(a[q][1]-b[q][1]);worst[q]=max(worst.get(q,0),g)
            elif 40<b[q][0]<1880:worst[q]=9999
    out={}
    for q in {x for p in P for x in p}:
        r=roles.setdefault(q[1],'role%02d'%(len(roles)+1));s=[p[q] for p in P if q in p];out.setdefault(r,[]).append((s[0],s[-1],q[0],worst.get(q,0)))
    for r,v in sorted(out.items()):
        for s,e,ky,w in v:
            j='first' if r not in prev else 'join %d px'%min(abs(s[0]-z[0])+abs(s[1]-z[1]) for z in prev[r]);print(n,r,ky,s,'->',e,'biggest step in 0.125 s:',w,'|',j,flush=True)
    prev={r:[x[1] for x in v] for r,v in out.items()}
for a,b in roles.items():print(b,a)
