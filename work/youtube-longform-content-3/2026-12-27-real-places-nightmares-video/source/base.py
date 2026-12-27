from an import *
import an,s1,json,glob,os
from s1 import cam_,bl,crossed,stars,globe,spark,LAND
from kit import rect,lens,arrow,steam,therm,neon,ntext,drift,zin,bare
import kit
J=json.load(open('vo.json'));v=lambda i:J[i]['start'];ve=lambda i:J[i]['end']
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
class Card2(s1.Card):
    """number card with one REAL PHOTO; long pictures are shown whole on white, pan = where to look"""
    M={}
    def __init__(s,D,num,name,sp,credit,fit=False,cy=.5,cx=.5,z=1.,photo=True):
        s.a=(str(num),name,sp,credit);p=sorted(glob.glob(f'photos/card{num}.*'));s.im=skia.Image.open(p[0]) if p else None;s.fit,s.cy,s.cx,s.z,s.photo=fit,cy,cx,z,photo
    def draw(s,c,t,i):
        n,name,place,cr=s.a;c.drawPaint(pt(YE))
        for j in range(-3,16):c.drawPath(poly([(j*190+t*26,-20),(j*190+80+t*26,-20),(j*190-420+t*26,1100),(j*190-500+t*26,1100)]),pt('F9BE28'))
        k=back((t-.15)/.35)
        if k>0:c.save();c.translate(410,470);c.scale(k,k);c.rotate(-4);text(c,n,20,300,860 if n!='10' else 800,dk(YE,.5),.45);text(c,n,0,280,860 if n!='10' else 800,NV);c.restore()
        e=sm((t-.2)/.4)
        if e>0:
            c.save();c.translate(1330,452+(1-e)*900);c.rotate(3.2+(1-e)*14+.4*sin(t*1.2));w,h=960,620;c.drawRect(skia.Rect.MakeXYWH(-w/2+14,-h/2+18,w,h+60),pt(NV,.25));c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h+60),pt('FFFFFF'));aw,ah=w-48,h-40;box=skia.Rect.MakeXYWH(-aw/2,-h/2+24,aw,ah)
            if not s.photo or s.im is None:c.drawRect(box,pt(NV));question(c,0,-h/2+24+ah/2,430,(t-1.0)/.4)
            else:
                iw,ih=s.im.width(),s.im.height();sp_=skia.SamplingOptions(skia.CubicResampler.Mitchell());c.save();c.clipRect(box)
                if s.fit:c.drawRect(box,pt('FFFFFF'));q=min(aw/iw,ah/ih)*(.97+.008*t);c.drawImageRect(s.im,skia.Rect.MakeXYWH(-iw*q/2,-h/2+24+ah/2-ih*q/2,iw*q,ih*q),sp_)
                else:q=max(aw/iw,ah/ih)*s.z*(1.02+.016*t);dw,dh=iw*q,ih*q;x=min(0,max(aw-dw,aw/2-dw*s.cx));y=min(0,max(ah-dh,ah/2-dh*s.cy));c.drawImageRect(s.im,skia.Rect.MakeXYWH(-aw/2+x,-h/2+24+y,dw,dh),sp_)
                c.restore();text(c,'REAL PHOTO',-aw/2,h/2+38,36,NV,al='l')
                f=skia.Font(skia.Typeface.MakeFromFile('../fnt/bcs.ttf'),25);wd_=f.measureText(cr);c.drawString(cr,aw/2-wd_,h/2+37,f,pt('46507A'))
            c.restore()
        e=sm((t-.35)/.35)
        if e>0:
            x=-1500*(1-e);w=max(font(104).measureText(name),font(46,600).measureText(place))+190;c.save();c.translate(x,0);c.drawPath(poly([(0,862),(w+50,862),(w,1034),(0,1034)]),pt(NV));text(c,name,90,946,104,'FFFFFF',al='l');text(c,place,92,1008,46,CY,al='l',w=600);c.restore()
CARDS=[];CI=[]
def card(t0,**k):SH.append((t0,lambda D:Card2(D,**k),'card'+str(k['num'])));CI.append(t0)

def alive_(fn,a=.013,sp=2.6):
    """breathing around the feet"""
    def g(c,x,y,s,t,*q,**k):
        b=sin(t*sp+x*.01) if t else 0;c.save();c.translate(x,y);c.scale(1-a*.4*b,1+a*b);c.translate(-x,-y);fn(c,x,y,s,t,*q,**k);c.restore()
    return g
