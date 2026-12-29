from an import *
import an,s1,json,glob,os
from s1 import cam_,bl,crossed,stars,globe,spark,LAND
from kit import rect,lens,arrow,steam,therm,neon,ntext,drift,zin,bare
import kit
class Said(list):
    """the spoken sentences; remembers which ones a scene looked at"""
    used=set()
    def __getitem__(s,i):Said.used.add(i if i>=0 else len(s)+i);return list.__getitem__(s,i)
    def __iter__(s):Said.used.update(range(len(s)));return list.__iter__(s)
J=Said(json.load(open('vo.json')));v=lambda i:J[i]['start'];ve=lambda i:J[i]['end']
def wd(i,s):q=J[i];k=q['text'].index(s);return q['start']+(q['end']-q['start'])*k/len(q['text'])
class Sc:
    def __init__(s,f,t0):s.f,s.t0=f,t0
    def draw(s,c,t,i):c.save();s.f(c,t,t+s.t0);c.restore()
SH=[]
def shot(t0,z=0.):
    def d(f):
        def g(c,t,T,f=f):
            if z:cam_(c,1+z*min(12,t),960,560,960,560)
            f(c,t,T)
        SH.append((t0,lambda D:Sc(g,t0),f.__name__));return f
    return d
pv=lambda T,a,d=.4:sm((T-a)/d)
hump=lambda x:sin(pi*min(1,max(0,x)))
def tag(c,s,x=90,y=98,a=1.,sz=42):
    f=font(sz);w=f.measureText(s);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-18,y-sz*.95,w+36,sz*1.35),12,12),pt(NV,.72*a));text(c,s,x,y,sz,'FFFFFF',a,'l')
def grad(c,a,b,n=9):
    T=[mixc(a,b,i/(n-1)) for i in range(n)];sky(c,[(i*H/n,T[i]) for i in range(n)])
def snowfall(c,t,n=70,seed=4,a=.95,k=1.):
    g=np.random.default_rng(seed)
    for i in range(int(n*k)):z=g.uniform(.4,1.3);x=(g.uniform(0,2100)+40*sin(t*.7+i)+t*26*z)%2060-70;y=(g.uniform(0,1200)+t*92*z)%1160-40;c.drawCircle(x,y,2.4+4.6*z,pt('FFFFFF',a*min(1,z)))
def leaf(c,x,y,s,a,h):
    at(c,x,y,s,1,a);fill(c,smooth([(-50,0),(-20,-24),(24,-18),(54,0),(24,18),(-20,22)],36),h,5,.2);c.drawPath(poly([(-66,3),(48,0)],False),ln(dk(h,.25),3));c.restore()
def cellb(c,x,y,r,h,t,ph=0.,nuc='7A4FA8',face=False,sq=0.):
    a=np.linspace(0,2*pi,12,endpoint=False);R=r*(1+.04*np.sin(a*3+t*1.6+ph))*(1-sq*np.abs(np.cos(a*2.5+ph)));fill(c,smooth(np.stack([x+np.cos(a)*R,y+np.sin(a)*R],1),70),h,r*.13,.18)
    if not face:fill(c,ell(x+r*.12,y+r*.08,r*.34),nuc,r*.07,.2);return
    for sd in(-1,1):c.drawCircle(x+sd*r*.26,y-r*.05,r*.11,pt('17152E'));c.drawCircle(x+sd*r*.26+r*.03,y-r*.09,r*.04,pt('FFFFFF'))
    c.drawPath(poly(spline([(x-r*.2,y+r*.2),(x,y+r*.32),(x+r*.2,y+r*.2)],10),False),ln('17152E',max(3,r*.05)))
def drop(c,x,y,r,h='BFEFFF',a=1.):c.drawPath(smooth([(x,y-r*1.7),(x+r*.75,y-r*.2),(x+r*.7,y+r*.6),(x,y+r),(x-r*.7,y+r*.6),(x-r*.75,y-r*.2)],40),pt(h,a));c.drawPath(ell(x-r*.28,y+r*.2,r*.16,r*.3),pt('FFFFFF',.9*a))
def ease(T,a,b,d=1.):return lerp(a,b,sm(d))
def check(c,x,y,s,k,h='3DBE74'):
    if k<=0:return
    P=np.array([[x-s,y],[x-s*.25,y+s*.7],[x+s,y-s*.8]]);u=back(k);c.drawPath(tube([P[0],lerp(P[0],P[1],min(1,u*2))],s*.2),pt(h));u>.5 and c.drawPath(tube([P[1],lerp(P[1],P[2],min(1.05,u*2-1))],s*.2),pt(h))
def question(c,x,y,s,k,h=YE):
    if k>0:c.save();c.translate(x,y);c.scale(back(k),back(k));text(c,'?',0,s*.36,s,NV);text(c,'?',-s*.03,s*.33,s,h);c.restore()
def ekg(c,x0,x1,y,T,beats,h='7CFFB2',w=9):
    """heart line that has been drawn up to now; beats = absolute times"""
    n=300;u=np.linspace(0,1,n);tm=T-(1-u)*4.;Y=np.zeros(n)
    for b in beats:q=(tm-b)/.34;Y+=np.where((q>0)&(q<1),-150*np.exp(-((q-.35)/.09)**2)+62*np.exp(-((q-.58)/.08)**2)-22*np.exp(-((q-.12)/.08)**2),0)
    P=np.stack([lerp(x0,x1,u),y+Y],1);[c.drawPath(poly(P,False),ln(h,q,a)) for q,a in((w*3.4,.14),(w*1.9,.28),(w,1))];c.drawCircle(float(x1),float(y+Y[-1]),w*1.3,pt('FFFFFF'))
CARDS=[];CI=[]
import card as card_
VIDEO=os.environ.get('VIDEO') or os.path.basename(os.path.realpath('.'));CD=card_.check(VIDEO,need=(3,))
def card(t0,num):SH.append((t0,lambda D:card_.Card2(num,CD[str(num)]),'card'+str(num)));CI.append(t0)

def alive_(fn,a=.013,sp=2.6):
    """breathing around the feet"""
    def g(c,x,y,s,t,*q,**k):
        b=sin(t*sp+x*.01) if t else 0;c.save();c.translate(x,y);c.scale(1-a*.4*b,1+a*b);c.translate(-x,-y);fn(c,x,y,s,t,*q,**k);c.restore()
    return g
