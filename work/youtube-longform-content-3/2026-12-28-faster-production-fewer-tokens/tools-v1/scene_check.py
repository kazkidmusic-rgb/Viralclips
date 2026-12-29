"""measures, before the video is made, whether objects rest on something, stay in the hand, people fit through an opening, and what stands in front is not covered.
usage, in the folder with run.py:  python scene_check.py scenes.json [step in seconds, 0.1]
exit code: 0 = every rule passed, 1 = something failed, 2 = nothing failed but something was not tested. Only 0 is a pass.
It measures the drawing itself, from the marks in the scene code (see parts.py). It can't judge whether a scene looks real: look at the pictures too."""
import sys,json,os
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import numpy as np,skia,parts,run
AIR,SINK,ROOM,PLANE,SEEN=.012,.08,1.03,.08,.9     # parts of a person's height, except SEEN: the visible share of a person in an opening
W,H=1920,1080
def draw(k,t,**m):
    s=skia.Surface(W,H);parts.MODE=dict(m,w=W,h=H);run.paint(s.getCanvas(),k,t);parts.MODE=None;return s.makeImageSnapshot().toarray()[...,:3].astype(int)
def full(k,t):
    out={};draw(k,t,kind='full',out=out);return {n:np.logical_or.reduce(a) for n,a in out.items()}
def seen(k,t,name,hide=()):
    a,b=(draw(k,t,kind='show',paint=name,colour=q,hide=hide) for q in(0xFFFF00FF,0xFF00FF00));return np.abs(a-b).sum(2)>380
def group(F,n):return {a:m for a,m in F.items() if a.split(':')[0]==n and m.any()}
def box(m):y=np.where(m.any(1))[0];x=np.where(m.any(0))[0];return x[0],y[0],x[-1]+1,y[-1]+1
def tall(F,n):q=group(F,n);return max((box(m)[3]-box(m)[1] for m in q.values()),default=None)
class NotTested(Exception):pass
def support(k,r,ts):
    bad=[];n=0;worst=None
    for t in ts:
        if any(a<=t<=b for a,b,why in r.get('lift',[])):continue
        F=full(k,t);A,B=group(F,r['object']),group(F,r['on']);h=tall(F,r['person'])
        if not A and not B:continue
        if not A or not B or not h:raise NotTested(f"at {t:.2f} s a mark is missing: {[q for q in(r['object'],r['on'],r['person']) if not group(F,q)]}")
        b=np.logical_or.reduce(list(B.values()));n+=1
        for name,m in A.items():
            col=np.where(m.any(0)&b.any(0))[0]
            if not len(col):bad.append((t,f'{name} is not above {r["on"]}'));continue
            low=H-1-np.argmax(m[::-1][:,col],0);top=np.argmax(b[:,col],0);gap=(top-low-1)/h;x=np.where(m)[1].mean();on=col[gap<=AIR];g=float(gap.min())
            if worst is None or abs(g)>abs(worst):worst=g
            if g>AIR:bad.append((t,f'{name} hangs {g*h:.0f} px ({g:.1%} of a person) above {r["on"]}'))
            elif g<-SINK:bad.append((t,f'{name} is {-g*h:.0f} px ({-g:.1%} of a person) inside {r["on"]}'))
            elif not on[0]<=x<=on[-1]:bad.append((t,f'{name} touches {r["on"]} only on one side of its middle'))
    if not n:raise NotTested('the objects are never drawn here, or are lifted all the time')
    return bad,f'{n} moments, largest gap {worst:+.1%} of a person'
def door(k,r,ts):
    bad=[];n=c=0;q=[(t,full(k,t)) for t in ts];who=[(box(m)) for t,F in q for m in group(F,r['through']).values()]
    if not who:raise NotTested('nobody walks here: '+r['through'])
    who=[b for b in who if b[0]>0 and b[2]<W]
    if not who:raise NotTested('nobody is completely in the picture')
    ph=max(b[3]-b[1] for b in who);pw=max(b[2]-b[0] for b in who);best=None
    for t,F in q:
        o=group(F,r['opening'])
        if not o:raise NotTested(f"at {t:.2f} s the opening is not drawn: {r['opening']}")
        n+=1;foot=box(np.logical_or.reduce(list(o.values())))[3];P={i:m for i,m in group(F,r['through']).items() if box(m)[0]>0 and box(m)[2]<W}      # only people who are completely in the picture
        if any(abs(box(m)[3]-foot)>PLANE*ph for m in P.values()):raise NotTested(f'at {t:.2f} s the feet and the bottom of the opening are not at the same depth')
        v=seen(k,t,r['opening'],[r['through']]+r.get('ignore',[]));hi=np.zeros(W)
        for x in np.where(v.any(0))[0]:
            y=np.where(v[:,x])[0][::-1]
            if foot-y[0]<=PLANE*ph:j=np.where(np.diff(y)<-3)[0];hi[x]=foot-y[j[0] if len(j) else -1]
        ok=np.r_[0,hi>=ROOM*ph,0].astype(int);e=np.diff(ok);runs=sorted(((b-a,a,b) for a,b in zip(np.where(e==1)[0],np.where(e==-1)[0])),reverse=True)
        clear=float(np.median(hi[hi>0])) if (hi>0).any() else 0.;best=clear if best is None else min(best,clear)
        if not runs or runs[0][0]<.9*pw:bad.append((t,f"a person of {ph} x {pw} px doesn't fit: the opening is {clear:.0f} px high, and {runs[0][0] if runs else 0} px of its width is high enough"));continue
        _,x0,x1=runs[0];S=None
        for name,m in P.items():
            a,_,b,_=box(m);mid=(a+b)/2
            if x0<=mid<x1:
                if S is None:S=seen(k,t,r['through'],r.get('ignore',[]))
                z=m[:,x0:x1];c+=1;f=(S[:,x0:x1]&z).sum()/z.sum()
                if f<SEEN:bad.append((t,f'only {f:.0%} of {name} is visible in the opening'))
    if not c and not bad:raise NotTested('the opening is large enough, but nobody stands in it at the checked moments')
    return bad,f'{n} moments, person {ph} px, opening {best:.0f} px, {c} people seen in it'
def touch(k,r,ts):
    """what somebody holds stays in the hand: object:0 with hand:0, object:1 with hand:1"""
    from scipy.ndimage import distance_transform_edt as far
    bad=[];n=0;worst=0.
    for t in ts:
        if any(a<=t<=b for a,b,why in r.get('lift',[])):continue
        F=full(k,t);A,B=group(F,r['object']),group(F,r['on']);h=tall(F,r['person'])
        if not A and not B:continue
        no=lambda q:q.split(':')[1:]
        if not h or sorted(map(no,A))!=sorted(map(no,B)):raise NotTested(f'at {t:.2f} s a mark is missing: {sorted(A)} with {sorted(B)}, person {"found" if h else "not found"}')
        n+=1
        for a,m in A.items():
            b=next(v for q,v in B.items() if no(q)==no(a));g=float(far(~m)[b].min())/h;worst=max(worst,g)
            if g>AIR:bad.append((t,f'{a} is {g*h:.0f} px ({g:.1%} of a person) away from {r["on"]}'))
    if not n:raise NotTested('the objects are never drawn here')
    return bad,f'{n} moments, largest distance {worst:.1%} of a person'
def front(k,r,ts):
    """what stands in front is not covered by what is behind it"""
    bad=[];n=o=0
    for t in ts:
        F=full(k,t);A,B=group(F,r['front']),group(F,r['behind'])
        if not A or not B:continue
        n+=1;x=np.logical_or.reduce(list(A.values()))&np.logical_or.reduce(list(B.values()))
        if x.sum()<40:continue
        o+=1;f=(seen(k,t,r['front'],r.get('ignore',[]))&x).sum()/x.sum()
        if f<SEEN:bad.append((t,f'{r["behind"]} covers {r["front"]}: {f:.0%} of the shared part is visible'))
    if not n:raise NotTested('the two are never in the picture together, or a mark is missing')
    return bad,f'{n} moments, they share a place in {o}'
def check(path,step=.1):
    R=json.load(open(path));code=[0,0]
    for s in R:
        if s not in run.NAME:print(f'NOT TESTED  {s}: no such scene');code[1]=1
    for k,s in enumerate(run.NAME):
        D=run.T0[k+1]-run.T0[k]
        if s not in R:print(f'NOT TESTED  {s}: not in the list');code[1]=1;continue
        if isinstance(R[s],dict):
            if R[s].get('none'):print(f"no rule     {s}: {R[s]['none']}")
            else:print(f'NOT TESTED  {s}: no rule and no reason');code[1]=1
            continue
        if not R[s]:print(f'NOT TESTED  {s}: no rule and no reason');code[1]=1
        for r in R[s]:
            a,b=r.get('from',0),min(r.get('until',D),D);ts=sorted({*np.arange(a,b,step).round(3).tolist(),round((a+b)/2,3),round(max(a,b-1/24),3)});w=' '.join(str(r.get(q,'')) for q in('object','on','through','opening','front','behind')).split()
            try:
                bad,info=dict(support=support,door=door,touch=touch,front=front)[r['rule']](k,r,ts)
                for t,m in bad[:1]:print(f'FAIL        {s} {r["rule"]} ({", ".join(w)}): {len({q for q,_ in bad})} moments wrong, first at {run.T0[k]+t+3.25:.2f} s in the video: {m}');code[0]=1
                bad or print(f'pass        {s} {r["rule"]} ({", ".join(w)}): {info}')
            except NotTested as e:print(f'NOT TESTED  {s} {r["rule"]} ({", ".join(w)}): {e}');code[1]=1
            except KeyError as e:print(f'NOT TESTED  {s}: the rule misses {e}');code[1]=1
    return 1 if code[0] else 2 if code[1] else 0
if __name__=='__main__':sys.exit(check(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else .1))
