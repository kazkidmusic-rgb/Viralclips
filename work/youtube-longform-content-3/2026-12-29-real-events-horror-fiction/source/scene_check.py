"""measures, before the video is made, whether objects rest on something, stay in the hand, people fit through an opening, and what stands in front is not covered.
usage, in the folder with run.py:  python scene_check.py scenes.json [step in seconds, 0.1] [folder for enlarged pictures]
exit code: 0 = every rule passed, 1 = something failed, 2 = nothing failed but something was not tested. Only 0 is a pass.
It measures the drawing itself, from the marks in the scene code (see parts.py). It can't judge whether a scene looks real: look at the pictures too."""
import sys,json,os
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import math,numpy as np,skia,parts,run
AIR,NOTE,SINK,ROOM,PLANE=.012,.02,.08,1.03,.08     # parts of a person's height
SEEN,HEAD=.9,.97                                   # visible share of a person in an opening, and of the head
# SINK was set after measuring an approved drawing (6%). It is a warning level for drawings, not a law of nature: from NOTE on, somebody must have written down why.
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
def marks(k,t,F,*need):
    no=[q for q in need if not group(F,q)]
    if no:raise NotTested(f"at {t:.2f} s nothing is drawn with the mark {' and '.join(no)}, while the list says it is there")
def support(k,r,ts):
    bad=[];g_=[];need=0
    for t in ts:
        F=full(k,t);marks(k,t,F,r['object'],r['on'],r['person']);A,B=group(F,r['object']),group(F,r['on']);h=tall(F,r['person']);b=np.logical_or.reduce(list(B.values()))
        for name,m in A.items():
            col=np.where(m.any(0)&b.any(0))[0]
            if not len(col):bad.append((t,f'{name} is not above {r["on"]}'));continue
            low=H-1-np.argmax(m[::-1][:,col],0);top=np.argmax(b[:,col],0);gap=(top-low-1)/h;x=np.where(m)[1].mean();on=col[gap<=AIR];g=float(gap.min());g_.append(g);need|=-SINK<=g<-NOTE
            if g>AIR:bad.append((t,f'{name} hangs {g*h:.0f} px ({g:.1%} of a person) above {r["on"]}'))
            elif g<-SINK:bad.append((t,f'{name} is {-g*h:.0f} px ({-g:.1%} of a person) inside {r["on"]}'))
            elif not on[0]<=x<=on[-1]:bad.append((t,f'{name} touches {r["on"]} only on one side of its middle'))
    if need and not bad and not word(r.get('overlap')):raise NotTested(f'{r["object"]} is up to {-min(g_):.1%} of a person inside {r["on"]}: look, and write in "overlap" why that is meant')
    return bad,f'gap between {min(g_):+.1%} and {max(g_):+.1%} of a person' if g_ else ''
def door(k,r,ts):
    bad=[];c=0;low=9.
    for t in ts:
        F=full(k,t);marks(k,t,F,r['opening'],r['through']);foot=box(np.logical_or.reduce(list(group(F,r['opening']).values())))[3];P={i:m for i,m in group(F,r['through']).items() if box(m)[0]>0 and box(m)[2]<W}
        if not P:raise NotTested(f'at {t:.2f} s nobody is completely in the picture')
        if any(abs(box(m)[3]-foot)>PLANE*(box(m)[3]-box(m)[1]) for m in P.values()):raise NotTested(f'at {t:.2f} s the feet and the bottom of the opening are not at the same depth')
        v=seen(k,t,r['opening'],[r['through']]+r.get('ignore',[]));hi=np.zeros(W);S=None
        for x in np.where(v.any(0))[0]:
            y=np.where(v[:,x])[0][::-1]
            if foot-y[0]<=PLANE*(max(box(m)[3]-box(m)[1] for m in P.values())):j=np.where(np.diff(y)<-3)[0];hi[x]=foot-y[j[0] if len(j) else -1]
        clear=float(np.median(hi[hi>0])) if (hi>0).any() else 0.
        for name,m in P.items():                      # every person against the opening with their own size
            a,y0,b,y1=box(m);ph,pw=y1-y0,b-a;low=min(low,clear/ph);e=np.diff(np.r_[0,hi>=ROOM*ph,0].astype(int));runs=sorted(((q-p,p,q) for p,q in zip(np.where(e==1)[0],np.where(e==-1)[0])),reverse=True)
            if not runs or runs[0][0]<.9*pw:bad.append((t,f"{name}, {ph} x {pw} px, doesn't fit: the opening is {clear:.0f} px high, and {runs[0][0] if runs else 0} px of its width is high enough"));continue
            _,x0,x1=runs[0];mid=(a+b)/2
            if x0<=mid<x1:
                if S is None:S=seen(k,t,r['through'],r.get('ignore',[]))
                c+=1;z=m[:,x0:x1];q=S[:,x0:x1]&z;f=q.sum()/z.sum();u=slice(y0,y0+int(.22*ph));hd=q[u].sum()/max(1,z[u].sum())
                if hd<HEAD:bad.append((t,f'only {hd:.0%} of the head of {name} is visible in the opening'))
                elif f<SEEN:bad.append((t,f'only {f:.0%} of {name} is visible in the opening'))
    if not c and not bad:raise NotTested('the opening is large enough, but nobody stands in it at the checked moments')
    return bad,f'opening at least {low:.2f} times the person, {c} times somebody seen in it'
def touch(k,r,ts):
    """what somebody holds stays in the hand: object:0 with hand:0, object:1 with hand:1"""
    from scipy.ndimage import distance_transform_edt as far
    bad=[];worst=0.;no=lambda q:q.split(':')[1:];first=None
    for t in ts:
        F=full(k,t);marks(k,t,F,r['object'],r['on'],r['person']);A,B=group(F,r['object']),group(F,r['on']);first=first or sorted(A)
        if sorted(map(no,A))!=sorted(map(no,B)) or sorted(A)!=first:raise NotTested(f'at {t:.2f} s the marks are {sorted(A)} and {sorted(B)}, at first there was {first}')
        for a,m in A.items():
            p=group(F,r['person']);h=next((box(q)[3]-box(q)[1] for i,q in p.items() if no(i)==no(a)),None) or tall(F,r['person']);b=next(v for q,v in B.items() if no(q)==no(a));g=float(far(~m)[b].min())/h;worst=max(worst,g)
            if g>AIR:bad.append((t,f'{a} is {g*h:.0f} px ({g:.1%} of a person) away from {r["on"]}'))
    return bad,f'largest distance {worst:.1%} of a person'
def into(k,r,ts):
    """a tool that goes INTO a pot: its lowest point lies on the liquid, inside the rim, and never comes out through the wall"""
    from scipy.ndimage import binary_dilation as grow
    bad=[];d=0
    for t in ts:
        F=full(k,t);marks(k,t,F,r['object'],r['on']);B=grow(np.logical_or.reduce(list(group(F,r['on']).values())),iterations=5)
        for n,m in group(F,r['object']).items():
            y=np.where(m.any(1))[0][-1];e=np.zeros_like(m);e[y-3:y+1]=m[y-3:y+1];o=int((e&~B).sum());d=max(d,o)
            if o:bad.append((t,f'the low end of {n} is not inside {r["on"]} ({o} px outside)'))
    return bad,'the low end is always inside the rim'
def seated(k,r,ts):
    """somebody on a chair is a whole person: the legs are there and reach the floor"""
    bad=[];n_=0
    for t in ts:
        F=full(k,t);marks(k,t,F,r['object'],r['on']);y0=box(np.logical_or.reduce(list(group(F,r['on']).values())))[1]
        for n,m in group(F,r['object']).items():
            b=box(m);h=b[3]-b[1];n_+=1;leg=m[int(y0-.18*h):int(y0-.04*h)].any(1)
            if abs(b[3]-y0)>.06*h or not leg.all():bad.append((t,f'{n}: the legs stop {y0-b[3]} px above the floor'))
    return bad,f'legs down to the floor, {n_} times measured'
def front(k,r,ts):
    """what stands in front is not covered by what is behind it"""
    bad=[];o=0
    for t in ts:
        F=full(k,t);marks(k,t,F,r['front'],r['behind']);x=np.logical_or.reduce(list(group(F,r['front']).values()))&np.logical_or.reduce(list(group(F,r['behind']).values()))
        if x.sum()<40:continue
        o+=1;f=(seen(k,t,r['front'],r.get('ignore',[]))&x).sum()/x.sum()
        if f<SEEN:bad.append((t,f'{r["behind"]} covers {r["front"]}: {f:.0%} of the shared part is visible'))
    return bad,f'they share a place at {o} moments'
NEED=dict(seated=('object','on'),into=('object','on'),support=('object','on','person'),door=('opening','through'),touch=('object','on','person'),front=('front','behind'))
num=lambda x:isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
word=lambda x:isinstance(x,str) and len(x.strip())>=8
def plan(r,D,step):
    """the moments a rule must look at; everything that is unclear is an error"""
    if r.get('rule') not in NEED:raise NotTested('no such rule: '+str(r.get('rule')))
    for q in NEED[r['rule']]:
        if not isinstance(r.get(q),str) or not r[q]:raise NotTested(f'the rule misses "{q}"')
    a,b=r.get('from'),r.get('until');b=D if b=='end' else b
    if not num(a) or not num(b):raise NotTested('"from" and "until" must say when both things are in the picture')
    if not 0<=a<b<=D+1e-6 or b-a<2*step:raise NotTested(f'from {a} until {b} is not a usable part of this scene of {D:.2f} s')
    ts=sorted({*np.arange(a,b,step).round(3).tolist(),round((a+b)/2,3),round(max(a,b-1/24),3)});free=set()
    for l in r.get('lift',[]):
        p,q=l.get('from'),l.get('until')
        if r['rule'] not in('support','touch') or not num(p) or not num(q) or not a<=p<q<=b:raise NotTested('a lift needs a "from" and "until" inside the rule')
        if not word(l.get('why')) or not word(l.get('looked')):raise NotTested('a lift needs "why", and "looked": who saw which pictures')
        free|={t for t in ts if p<=t<=q}
    if len(ts)-len(free)<2:raise NotTested('almost every moment is excepted')
    return [t for t in ts if t not in free],ts,sorted(free)
def pictures(k,r,ts,free,d,name):
    from PIL import Image
    F=[full(k,t) for t in ts[::max(1,len(ts)//4)]];g=[r[q] for q in('object','on','through','opening','front','behind') if q in r];B=[box(m) for f in F for q in g[:1]+g[-1:] for m in group(f,q).values()];x0,y0=max(0,min(b[0] for b in B)-60),max(0,min(b[1] for b in B)-60);x1,y1=min(W,max(b[2] for b in B)+60),min(H,max(b[3] for b in B)+60)
    os.makedirs(d,exist_ok=True)
    for t in sorted({ts[0],ts[len(ts)//2],ts[-1],*free[::max(1,len(free)//3)]}):s=skia.Surface(W,H);run.paint(s.getCanvas(),k,t);im=Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]).crop((x0,y0,x1,y1));z=min(3,1600/im.width);im.resize((int(im.width*z),int(im.height*z))).save(f'{d}/{name}-{run.T0[k]+t+OFF:06.2f}{"-lift" if t in free else ""}.jpg',quality=90)
OFF=3.25
def check(path,step=.1,pics=None):
    if not num(step) or not 1/24<=step<=.25:print('NOT TESTED  the step must be between 0.042 and 0.25 s');return 2
    try:R=json.load(open(path));assert isinstance(R,dict)
    except Exception as e:print(f'NOT TESTED  the list can\'t be read: {e!r}');return 2
    fail=no=0
    def nt(m):
        nonlocal no;no+=1;print('NOT TESTED  '+m)
    for s in R:s in run.NAME or nt(s+': no such scene')
    for k,s in enumerate(run.NAME):
        D=run.T0[k+1]-run.T0[k];q=R.get(s)
        if isinstance(q,dict):
            if word(q.get('none')) and word(q.get('looked')):print(f"no rule     {s}: {q['none']} (looked: {q['looked']})")
            else:nt(f'{s}: "none" needs a reason, and "looked": who saw which pictures')
            continue
        if not isinstance(q,list) or not q:nt(f'{s}: not in the list, or no rule and no reason');continue
        for i,r in enumerate(q):
            w=f"{s} {r.get('rule')} ({', '.join(str(r[z]) for z in('object','on','through','opening','front','behind') if z in r)})"
            try:
                ts,al,free=plan(r,D,step);n=f'expected {len(al)} moments, tested {len(ts)}, excepted {len(free)}';bad,info=globals()[r['rule']](k,r,ts)
                if bad:fail+=1;print(f'FAIL        {w}: {len({z for z,_ in bad})} moments wrong, first at {run.T0[k]+bad[0][0]+OFF:.2f} s in the video: {bad[0][1]}; {n}')
                else:print(f'pass        {w}: {info}; {n}')
                if word(r.get('overlap')):print('      look: overlap on purpose: '+r['overlap'])
                for l in r.get('lift',[]):print(f"      look: lift {l['from']}-{l['until']} s: {l['why']} (looked: {l['looked']})")
                pics and pictures(k,r,ts,free,pics,f'{s}-{i}')
            except NotTested as e:nt(f'{w}: {e}')
    print(f'{fail} failed, {no} not tested. A pass here doesn\'t replace looking at the enlarged pictures.');return 1 if fail else 2 if no else 0
if __name__=='__main__':
    try:st=float(sys.argv[2]) if len(sys.argv)>2 else .1
    except ValueError:st=float('nan')
    sys.exit(check(sys.argv[1],st,sys.argv[3] if len(sys.argv)>3 else None))
