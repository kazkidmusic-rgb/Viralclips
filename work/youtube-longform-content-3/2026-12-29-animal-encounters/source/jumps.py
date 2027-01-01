"""lists people (same clothes and skin) who are at another place at the start of a scene than at the end of the scene before it, or who move at once inside a scene"""
import sys,os;sys.path[:0]=[os.getcwd()]
import run,skia,json,man
L=[]
o=man.draw
def d(c,f,m,*a,**k):
    M=c.getTotalMatrix();p=M.mapPoints([skia.Point(float(m.wx(f['X'])),float(m.g(m.wx(f['X']))))])[0];C=m.C;L.append((str((C.get('jac'),C.get('tro'),C.get('hair'),C.get('skin'))),round(p.x()),round(p.y())));return o(c,f,m,*a,**k)
man.draw=d
sf=skia.Surface(1920,1080);prev={};pn=''
for k,n in enumerate(run.NAME):
    if k in run.CARDS or n=='outro':prev={};pn=n;continue
    D=run.T0[k+1]-run.T0[k];last={};N_=int(D/.125)
    for i in range(N_+1):
        t=min(i*.125,D-.04)+(.01 if i==0 else 0);L.clear();run.paint(sf.getCanvas(),k,t);now={}
        for a,x,y in L:now.setdefault(a,[]).append((x,y))
        if i==0:
            for a in now:
                if a in prev and min(abs(p[0]-q[0]) for p in prev[a] for q in now[a])>40:print(f'{pn} -> {n}: {a} {prev[a]} -> {now[a]}')
        else:
            for a in now:
                if a in last:
                    for q in now[a]:
                        g=min(abs(p[0]-q[0])+abs(p[1]-q[1]) for p in last[a])
                        if g>90:print(f'   inside {n} at {t:.2f}: {a} jumps {g} px to {q}')
                elif 40<min(q[0] for q in now[a])<1880:print(f'   inside {n} at {t:.2f}: {a} appears at {now[a]}')
        last=now
    prev=last;pn=n
