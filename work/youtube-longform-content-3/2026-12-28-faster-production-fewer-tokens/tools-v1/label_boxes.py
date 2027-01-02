"""Lists where every text is on screen, as boxes in 1920 x 1080. Run from the video's own source folder:
label_boxes.py <first>:<last frame> <out.json>   -> [[scene, text, frame, x, y, w, h], ...]  (every 12th frame; the logo's own text is left out)"""
import sys,json,os
sys.path.insert(0,os.getcwd());sys.argv,A=sys.argv[:1],sys.argv[1:]
import skia
try:import run2 as run
except ImportError:import run
import land,lib
here=os.getcwd();mods=[m for m in list(sys.modules.values()) if (getattr(m,'__file__',None) or '').startswith(here)]
rec=[];st={'logo':0,'in':0,'n':0,'k':''}
def add(c,s,r):
    q=c.getTotalMatrix().mapRect(r)
    if any(ch.isalnum() for ch in str(s)) and q.width()>2:rec.append([st['k'],str(s),st['n'],*[round(v) for v in(q.left(),q.top(),q.width(),q.height())]])
def wrap(nm,fn):
    for m in mods:
        f=m.__dict__.get(nm)
        if callable(f) and not hasattr(f,'_w'):
            g=fn(f);g._w=1;setattr(m,nm,g)
def W_logo(f):
    def g(*a,**k):
        st['logo']+=1
        try:return f(*a,**k)
        finally:st['logo']-=1
    return g
def W_text(f):
    def g(c,s,x,y,sz,h='FFFFFF',a=1.,al='c',w=700,**k):
        if not st['logo'] and not st['in'] and a>.05:
            tw=lib.font(sz,w).measureText(str(s));X=x-(tw/2 if al=='c' else tw if al=='r' else 0);add(c,s,skia.Rect.MakeXYWH(X,y-.72*sz,tw,.74*sz))
        return f(c,s,x,y,sz,h,a,al,w,**k)
    return g
def W_label(f):
    def g(c,s,x,y,t,sz=64,*a,**k):
        if t>=.3:w=lib.font(sz).measureText(str(s))+52;add(c,s,skia.Rect.MakeXYWH(x-w/2,y-sz*.62,w,sz*1.24))
        st['in']+=1
        try:return f(c,s,x,y,t,sz,*a,**k)
        finally:st['in']-=1
    return g
wrap('logo',W_logo);wrap('label',W_label);wrap('text',W_text)
sf=skia.Surface(1920,1080);C=sf.getCanvas();a,b=map(int,A[0].split(':'))
N=sorted({*range(a,b,12),b-1})          # the last frame always counts
for n in N:
    T=n/24;k=0
    while k<len(run.SHOTS)-1 and T>=run.T0[k+1]-1e-6:k+=1
    st['n']=n;st['k']=str(k);t=T-run.T0[k];C.save()
    if hasattr(run,'shot_'):run.shot_(k).draw(C,t,n)
    else:run.shot(k).draw(C,t,int(round(t*24)))
    C.restore()
json.dump(rec,open(A[1],'w'))
json.dump(dict(first=N[0],last=N[-1],step=12,moments=len(N),with_text=len({r[2] for r in rec})),open(A[1]+'.meta','w'))
