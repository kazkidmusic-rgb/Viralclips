from s1 import *
import s1
flat=lambda y:(lambda x:float(y))
def P(**k):
    """pose with key times: name=(value0,(t0,dur,value1),...) or a constant"""
    def f(t):
        o={}
        for n,v in k.items():
            if n=='bl':o['blink']=bl(t,*v);continue
            if isinstance(v,tuple) and len(v)>1 and isinstance(v[1],tuple):
                a=v[0]
                for t0,d,b in v[1:]:
                    q=sm((t-t0)/d)
                    if q<=0:break
                    if a is None or b is None:a=b if a is None or q>.0 else a
                    elif isinstance(b,tuple):a=tuple(lerp(x,y,q) for x,y in zip(a,b))
                    else:a=lerp(a,b,q)
                o[n]=a
            else:o[n]=v
        return o
    return f
class S:
    def __init__(s,D,bg,man_,fg,cam,z,cy,shade,dst,refl,xfm=None):
        s.xfm=xfm;s.D=D;s.bg,s.fg,s.cam,s.z,s.cy,s.shade,s.dst,s.refl=bg,fg,cam or(lambda t:(0.,0.)),z,cy,shade,dst,refl;s.m=None
        if man_:k=dict(man_);x0=k.pop('x');w=k.pop('w',None);k.setdefault('pose',P(bl=(1.3,4.1,7.7)));s.m=Man(x0,walk(w[0],w[1],w[2],w[3] if w[3]>0 else D+w[3]) if w else (lambda t:snap(90)),k.pop('g',flat(930)),k.pop('s',1.),k.pop('f',1),**k).run(D)
    def draw(s,c,t,i):
        c.save();cx=s.cam(t)
        if s.z:cam_(c,s.z(t),960,s.cy)
        if s.bg:s.bg(c,t,cx,s)
        if s.m:
            m=s.m;f=m.F[min(i,len(m.F)-1)];x=m.wx(f['X']);c.save();s.xfm and s.xfm(c,t);c.translate(-cx[0],-cx[1])
            if s.refl is not None:c.save();c.translate(0,2*s.refl);c.scale(1,-1);c.saveLayerAlpha(None,150);man.draw(c,f,m);c.restore();c.restore();rings(c,m,t,s.refl)
            if s.shade:sh(c,x,m.g(x)+5,78*m.s)
            if s.dst:dust(c,m,t,0,m.g,s.dst)
            man.draw(c,f,m,hold=getattr(s,'hold',None));c.restore()
        if s.fg:s.fg(c,t,cx,s)
        c.restore()
def Q(bg,m=None,fg=None,cam=None,z=None,cy=560,sh=True,dst=None,refl=None,hold=None,xfm=None):
    def mk(D):
        s=S(D,bg,m,fg,cam,z,cy,sh,dst,refl,xfm)
        if hold:s.hold=hold
        return s
    return mk
zin=lambda a=1.,b=1.06,D=8:(lambda t:lerp(a,b,sm(t/D)))
def rect(c,x,y,w,h,k,a=1.):c.drawRect(skia.Rect.MakeXYWH(float(x),float(y),float(w),float(h)),pt(k,a))
def lens(c,x,y,r,fn,k=1.,rim=NV,handle=False):
    if k<=0:return
    r=r*k
    if handle:c.drawPath(tube([[x+r*.72,y+r*.72],[x+r*1.25,y+r*1.25]],22*k),pt('7A4A32'))
    c.drawCircle(x,y,r+16*k,pt(rim));c.drawCircle(x,y,r+7*k,pt('FFFFFF'));c.save();c.clipPath(ell(x,y,r),skia.ClipOp.kIntersect,True);fn(c);c.restore();c.drawPath(poly(spline([(x-r*.75,y-r*.3),(x-r*.55,y-r*.6),(x-r*.25,y-r*.78)],12),False),ln('FFFFFF',12*k,.6))
def arrow(c,p,q,h,k=1.,w=14):
    if k<=0:return
    p,q=np.array(p,float),np.array(q,float);e=p+(q-p)*k;v=nz(q-p);n=np.array([-v[1],v[0]]);c.drawPath(tube([p,e-v*w*1.5],w*.5),pt(h));c.drawPath(poly([e+v*w,e-v*w*1.8+n*w*1.6,e-v*w*1.8-n*w*1.6]),pt(h))
def steam(c,x,y,t,n=9,w=160,H_=420,a=.42,s=1.,seed=0,dr=40,h='FFFFFF'):
    g=np.random.default_rng(seed)
    for i in range(n):u=(t*g.uniform(.10,.17)+g.uniform())%1;c.drawCircle(x+g.uniform(-w,w)+dr*u*2+22*sin(t*.9+i*2+u*5),y-u*H_,s*(26+80*u)*g.uniform(.7,1.2),pt(h,a*sin(pi*u)**.8))
def therm(c,x,y,h,k,hc='FF4B3E'):
    r=26;c.drawPath(tube([[x,y-h],[x,y]],r+9),pt(NV));c.drawCircle(x,y+18,50,pt(NV));c.drawPath(tube([[x,y-h],[x,y]],r),pt('FFFFFF'));c.drawCircle(x,y+18,40,pt(hc));c.drawPath(tube([[x,y-h*k],[x,y+10]],15),pt(hc));[rect(c,x+38,y-h*q/5-3,22,6,NV) for q in range(6)]
def neon(c,path,h=CY,k=1.,w=1.):
    for wd,a in((40,.09),(24,.18),(11,.55),(4,1)):c.drawPath(path,ln(h if a<1 else lt(h,.75),wd*w,a*k))
def ntext(c,s,x,y,sz,h,k):
    if k<=0:return
    f=font(sz);w=f.measureText(s);c.save();c.translate(x,y);c.scale(k,k)
    for wd,a in((40,.12),(24,.2),(11,.6)):c.drawString(s,-w/2,0,f,ln(h,wd,a))
    c.drawString(s,-w/2,0,f,pt(lt(h,.88)));c.restore()
def drift(c,t,h,n=40,sp=500,y0=300,y1=1050,seed=2,a=.6,r=4):
    g=np.random.default_rng(seed)
    for i in range(n):v=sp*g.uniform(.6,1.4);x=(g.uniform(0,2200)+v*t)%2200-140;y=g.uniform(y0,y1)+14*sin(t*3+i);c.drawPath(tube([[x-v*.05,y+2],[x,y]],[r*.3,r*g.uniform(.5,1.)]),pt(h,a))
def burst(c,x,y,t,h,**k):spark(c,x,y,t,h,**k)
def dunes(c,L,h,sd,t=0,off=0):
    """L=(x,y,w,h): long lit back, sharp crest, shadowed slip face"""
    for i,(x,y,w,q) in enumerate(L):
        x-=off;cx=x+w*.60;A=spline([(x,y),(x+w*.2,y-q*.22),(x+w*.42,y-q*.72),(cx,y-q)],30);B_=spline([(cx,y-q),(x+w*.72,y-q*.55),(x+w*.85,y-q*.14),(x+w,y)],26);R=spline([(cx,y-q),(x+w*.555,y-q*.62),(x+w*.60,y-q*.28),(x+w*.52,y+8)],26)
        c.drawPath(poly(np.concatenate([A,B_,[[x+w,H+900],[x,H+900]]])),pt(h));c.drawPath(poly(np.concatenate([B_,[[x+w,y+60],[x+w*.52,y+60]],R[::-1]])),pt(sd));c.drawPath(poly(A[8:],False),ln(lt(h,.4),4,.8))
def bare(c,x,y,s,h,seed=1,n=5,leaf=0.,lc='5FA85A',sway=0.,L=None):
    g=np.random.default_rng(seed);T=[]
    def br(p,a,l,r,k):
        q=p+np.array([cos(a+sway*(n-k)*.02),sin(a+sway*(n-k)*.02)])*l;fill(c,tube([p,(p+q)/2+g.normal(0,l*.09,2),q],[r,r*.84,r*.68],12),h,r*.4,.3)
        if k:
            for d in(-1,1):br(q,a+d*g.uniform(.25,.75)+(-.06 if a<-pi/2 else .06),l*g.uniform(.6,.84),r*.66,k-1)
        else:T.append((q,g.uniform(.7,1.3)))
    br(np.array([x,y],float),-pi/2+g.normal(0,.12),s*.34,s*.055,n)
    if leaf>0:[c.drawCircle(float(q[0]),float(q[1]),s*.075*r*leaf,pt(lc if i%3 else lt(lc,.2))) for i,(q,r) in enumerate(T)]
    return T
def dragon(c,x,y,s,k=1.,sway=0.,bk='A08772',gr='3F9A5F',hs=False):
    """dragon blood tree: k opens the umbrella crown"""
    c.save();c.translate(x,y);c.rotate(sway);c.scale(s,s);bb=bk;c.drawPath(tube([[0,14],[6,-120],[0,-215]],[44,30,34],14),pt(dk(bb,.2)));c.drawPath(tube([[-5,14],[1,-120],[-5,-215]],[36,23,27],14),pt(bb));w=lerp(.12,1,k);tp=[]
    for i,a in enumerate(np.linspace(-1.2,1.2,8)):
        e=np.array([sin(a*w)*330,-215-cos(a*w)*200]);m=np.array([sin(a*w)*170,-205-cos(a*w)*120]);c.drawPath(tube([[0,-205],m],[22,14],8),pt(dk(bb,.08 if i%2 else 0)))
        for d in(-1,0,1):f=e+np.array([d*42*w,-14+abs(d)*8]);c.drawPath(tube([m,f],[12,6],6),pt(dk(bb,.08 if i%2 else 0)));tp.append(f)
    q=smooth([(-430*w,-292-50*(1-w)),(-392*w,-352),(-240*w,-436),(0,-474-60*(1-w)),(240*w,-436),(392*w,-352),(430*w,-292-50*(1-w)),(250*w,-322),(0,-348),(-250*w,-322)],110)
    def ex(c):
        g=np.random.default_rng(4)
        for i in range(70):xx=g.uniform(-430,430)*w;yy=g.uniform(-470,-290);c.drawPath(tube([[xx,yy],[xx+g.uniform(-9,9),yy-22]],[5,1]),pt(lt(gr,.22) if i%2 else dk(gr,.2)))
    fill(c,q,gr,26,.28,extra=ex);c.restore()
def person(x,col,sc,flip=1,pose=None,D=10,w=None,g=flat(930),hat_=False,pack=False,seed=3):
    return Man(x,walk(*w) if w else (lambda t:snap(90)),g,sc,flip,pose=pose or P(bl=(1.,3.4)),cols={**(dict() if pack else dict(nopack=1)),**col},hatless=not hat_,wind=(-25,80),seed=seed).run(D)
def crack(c,x,y,L,a,g,h,w):
    p=np.array([x,y],float);Pp=[p]
    for i in range(5):a+=g.normal(0,.4);p=p+L/5*np.array([cos(a),sin(a)*.4]);Pp.append(p)
    c.drawPath(poly(Pp,False),ln(h,w))
def frost(c,k,h='F4FBFF'):
    if k<=0:return
    g=np.random.default_rng(8)
    for i in range(60):
        a=g.uniform(0,2*pi);R=1300*(1-.55*k*g.uniform(.6,1.1));p=np.array([960+cos(a)*R,540+sin(a)*R*.62]);v=np.array([cos(a),sin(a)*.62]);n=np.array([-v[1],v[0]]);c.drawPath(poly([p,p+v*900+n*130,p+v*900-n*130]),pt(h if i%2 else 'DCEFF9',min(1,k*2)))
VO=[]
import json
J=json.load(open('vo.json'));SEC=[]
for q in J:
    if not SEC or SEC[-1][0]!=q['sec']:SEC.append([q['sec'],q['start'],q['end']])
    SEC[-1][2]=q['end']
def card(n):
    i=[k for k,s in enumerate(SEC) if s[0].startswith(f'{n} ')][0];return SEC[i-1][2]+1.0
CRED={}
import os
if os.path.exists('cred.json'):CRED=json.load(open('cred.json'))
def Cd(n,name,place):return lambda D:Card(D,str(n),name,place,n,CRED.get(str(n),''))
