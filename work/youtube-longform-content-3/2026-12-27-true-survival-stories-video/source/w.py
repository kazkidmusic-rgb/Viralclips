"""worlds, people and machines for the ten survival stories. All drawn new; every story has its own land, weather and light."""
from base import *
from kit import P,crack,flat,frost,arrow,steam
from functools import lru_cache
_MN={}
def ex(c,key,t,x,w=None,g=930,s=1.,f=1,D=14,cam=0.,shade=True,hold=None,pose=None,ref=False,**k):
    """the explorer (or somebody else): simulated once per scene, then drawn at time t"""
    if key not in _MN:
        while len(_MN)>=16:del _MN[next(iter(_MN))]          # keep the last 16 people, so a scene with several people is worked out only once
        _MN[key]=Man(x,walk(*w) if w else (lambda t:snap(90)),g if callable(g) else flat(g),s,f,pose=pose or P(bl=(1.3,4.1,7.7)),**k).run(D)
    m=_MN[key];F=m.F[min(max(0,int(round(t*24))),len(m.F)-1)];X=m.wx(F['X']);c.save();c.translate((0 if w else x-m.wx(m.F[0]['X']))-cam,0)
    if shade:sh(c,X,m.g(X)+5,78*s)
    man.draw(c,F,m,hold=hold);c.restore();return X
VIS=[dict(jac='4C9A66',jac2='3F8456',tro='5B4A6E',hair='2B1D2E',skin='B87A52',nopack=1),dict(jac='E77C8A',jac2='D9583E',tro='3A4A7A',hair='7A4A32',skin='F0BFA0',nopack=1),dict(jac='8E9BC4',jac2='6E7BA8',tro='4A3B34',hair='D9A24B',skin='F2C9A8',nopack=1),dict(jac='E8A23E',jac2='C98430',tro='2E5E6E',hair='2B1D2E',skin='8A5636',nopack=1,short=1)]
rr=lambda c,x,y,w,h,r,p:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(float(x),float(y),float(w),float(h)),r,r),p)
def echo(c,x,y,q,R=260,h='FFFFFF',w=9,n=3,a0=None,a1=None):
    """sound rings; q runs 0..1; a0,a1 = only an arc (degrees)"""
    for j in range(n):
        u=q-.16*j
        if 0<u<1:
            p=ln(h,w*(1-u)+1.5,.8*(1-u))
            if a0 is None:c.drawPath(ell(x,y,R*u,R*u),p)
            else:c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-R*u,y-R*u,x+R*u,y+R*u),a0,a1-a0),p)
def dots(c,a,b,t,s=120,r=9):
    """calm dotted paper"""
    c.drawPaint(pt(a));o=(t*9)%s
    for j in range(-1,int(1080/s)+2):
        for i in range(-1,int(1920/s)+2):c.drawCircle(i*s+(j%2)*s/2+o,j*s+o*.5,r,pt(b))
def page_(c,x,y,w,h,bg='FFFDF6'):rr(c,x+10,y+14,w,h,22,pt(NV,.18));rr(c,x,y,w,h,22,pt(bg))
def ring(c,x,y,r,k,h=NV,w=14):
    """time left: the ring runs empty, k 1..0"""
    c.drawCircle(x,y,r,ln('FFFFFF',w+8,.9));c.drawCircle(x,y,r,ln(h,w,.18))
    if k>0:c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*min(1,k)),ln(h,w))
def vis(T,a,b,d=.35):return sm((T-a)/d)*(1-sm((T-b)/d))
def guide(c,key,t,x,g=1050,s=1.,f=1,at=(1.,),gaze=(1,-1),up=-110):
    """the explorer beside an explanation: looks at it, blinks, and points at the given moments"""
    A=[(40,-20)]
    for a in at:A+=[(a,.45,(84,up)),(a+1.7,.5,(40,-20))]
    ex(c,(key,1),t,x,g=g,s=s,f=f,D=14,pose=P(arm=tuple(A),gaze=gaze,bl=(1.4,3.6,5.9,8.3,10.8)))
def pulse(c,x,y,rx,ry,t,h='FFCD40',w=9):
    """a line that breathes around the thing the voice talks about"""
    if t>0:k=.5+.5*sin(t*4);c.drawPath(ell(x,y,rx+12*k,ry+12*k),ln(h,w,sm(t/.4)*(.65+.35*k)))
def panel(c,x,y,w,h,k=1.,bg='FFFFFF'):
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(float(k),float(k));rr(c,-w/2+10,-h/2+14,w,h,34,pt(NV,.2));rr(c,-w/2,-h/2,w,h,34,pt(bg));c.restore()
def clip_(c,x,y,w,h,r,fn):c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(float(x),float(y),float(w),float(h)),r,r),skia.ClipOp.kIntersect,True);fn();c.restore()
OR='F0702A';HK=dict(jac='D9583E',jac2='B8452F',tro='4A5A48',hair='4A3226',skin='E9B592',short=1)
SR_=[dict(jac=OR,jac2='FFE08A',tro='2E3A5E',hair='2B1D2E',skin='B87A52',nopack=1,short=1),dict(jac=OR,jac2='FFE08A',tro='3A4A3E',hair='8A5636',skin='F0BFA0',nopack=1),dict(jac=OR,jac2='FFE08A',tro='33405E',hair='3A2A22',skin='8A5636',nopack=1,short=1)]
def man_(c,key,t,x,g,s,cols,f=1,w=None,**k):return ex(c,(key,1),t,x,w=w,g=g,s=s,f=f,D=k.pop('D',14),cols=cols,hatless=k.pop('hatless',True),**k)
# ------------------------------------------------ mountains
@lru_cache(None)
def _pk(w,h,seed,steep):
    g=np.random.default_rng(seed);n=8;u=np.linspace(0,1,n+1);e=u**steep
    j=lambda:np.concatenate([[0],g.uniform(-.045,.045,n-1),[0]])
    L=np.stack([-w/2*(1-u)+j()*w,-h*e],1);R=np.stack([w/2*(1-u)+j()*w,-h*e],1);M=np.stack([(g.uniform(.02,.12))*w*(1-u)+j()*w*.7,-h*e],1);return L,R,M,g.uniform(-1,1,14)
def peak(c,x,y,w,h,k,snow=0.,seed=1,steep=1.,sk='F6FAFF',shade=.24,shift=0.):
    """one mountain: light side left, dark side right, snow above a ragged line (snow = part of the height)"""
    L,R,M,z=_pk(w,h,seed,steep);c.save();c.translate(float(x),float(y));o=poly(np.concatenate([L,R[::-1]]));d=poly(np.concatenate([M,R[::-1]]));c.drawPath(o,pt(k));c.drawPath(d,pt(dk(k,shade)))
    if snow>0:
        c.save();c.clipPath(o,skia.ClipOp.kIntersect,True);yb=-h*(1-snow);n=13;q=np.linspace(-w/2,w/2,n);l=[(q[i],yb+(38 if i%2 else -30)*h/500*(1+.6*z[i])) for i in range(n)];sn=poly([(-w/2,-h-20)]+l+[(w/2,-h-20)]);c.drawPath(sn,pt(sk));c.save();c.clipPath(d,skia.ClipOp.kIntersect,True);c.drawPath(sn,pt(mixc(sk,'7C93C9',.38)));c.restore();c.restore()
    c.restore()
def wavy(c,y,k,amp=20,fr=.004,ph=0.,b=1200):c.drawPath(poly([(-20,b)]+[(x,y+amp*sin(x*fr+ph)+amp*.35*sin(x*fr*2.6+ph*2)) for x in range(-20,1960,40)]+[(1960,b)]),pt(k))
def fir(c,x,y,s,h='2F5D4A',t=0.,snow=False,n=4):
    """a fir built from hanging layers"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);c.skew(.02*sin(t*1.3+x*.01),0);rect(c,-9,-60,18,62,'5B4334')
    for i in range(n):
        w=92-17*i;y0=-44-62*i;p=poly([(-w,y0),(-w*.62,y0-8),(-w*.5,y0+8),(-w*.2,y0-4),(0,y0+10),(w*.25,y0-4),(w*.55,y0+8),(w*.66,y0-8),(w,y0),(w*.18,y0-104),(0,y0-118),(-w*.18,y0-104)]);c.drawPath(p,pt(mixc(h,'9CC48C',.08*i)));c.drawPath(poly([(0,y0+10),(w*.25,y0-4),(w*.55,y0+8),(w*.66,y0-8),(w,y0),(w*.18,y0-104),(0,y0-118)]),pt(dk(h,.16)))
        if snow:c.drawPath(poly([(-w*.5,y0-44),(-w*.2,y0-52),(0,y0-40),(w*.2,y0-52),(w*.5,y0-44),(w*.16,y0-106),(0,y0-120),(-w*.16,y0-106)]),pt('F4F9FF'))
    c.restore()
def boulder(c,x,y,w,h,k='9A9086',seed=1):
    g=np.random.default_rng(seed);a=np.linspace(pi,2*pi,8);r=g.uniform(.86,1.06,8);p=[(cos(q)*w/2*e,sin(q)*h*e) for q,e in zip(a,r)];c.save();c.translate(float(x),float(y));fill(c,smooth(p+[(w*.44,8),(-w*.44,8)],60),k,min(18,h*.12),.2);c.restore()
def heli(c,x,y,s,t,body='F4F6F8',band_=OR,fx=1,tilt=0.,rope=0.,load=None):
    """helicopter without real markings; rope = length of the hoist line, load = who hangs on it"""
    c.save();c.translate(float(x),float(y+7*sin(t*2.1)));c.scale(s*fx,s);c.rotate(tilt)
    if rope>0:
        q=.05*sin(t*1.5);c.save();c.translate(18,40);c.rotate(math.degrees(q));c.drawLine(0,0,0,rope,ln('4A5262',5));c.translate(0,rope)
        if load:load(c)
        else:c.drawPath(poly([(-16,0),(16,0),(10,26),(-10,26)]),pt(OR))
        c.restore()
    fill(c,poly([(-60,-46),(-330,-58),(-332,-36),(-60,14)]),body,6,.2);fill(c,poly([(-300,-54),(-352,-128),(-322,-128),(-276,-50)]),band_,4,.2);u=t*31;c.drawCircle(-338,-62,44,pt('8090A8',.22));c.drawLine(-338-40*cos(u),-62-40*sin(u),-338+40*cos(u),-62+40*sin(u),ln('3A4458',7))
    fill(c,smooth([(-120,-40),(-70,-88),(40,-96),(120,-66),(168,-8),(150,34),(60,50),(-60,44),(-116,10)],90),body,12,.18);c.save();c.clipPath(smooth([(-120,-40),(-70,-88),(40,-96),(120,-66),(168,-8),(150,34),(60,50),(-60,44),(-116,10)],90),skia.ClipOp.kIntersect,True);rect(c,-140,6,330,18,band_);c.restore()
    c.drawPath(smooth([(70,-74),(114,-54),(154,-10),(140,2),(76,0)],50),pt('6FB7D9'));c.drawPath(smooth([(78,-66),(104,-56),(120,-36),(82,-36)],30),pt('BFE6F5'));rr(c,-46,-66,82,62,12,pt('6FB7D9'));rr(c,-40,-60,36,24,8,pt('BFE6F5'))
    c.drawLine(-60,86,120,86,ln('4A5262',9));c.drawLine(-30,46,-40,86,ln('4A5262',7));c.drawLine(80,46,90,86,ln('4A5262',7));rect(c,8,-126,16,34,'4A5262');w=300*(.35+.65*abs(cos(t*17)));c.drawPath(ell(16,-130,310,13),pt('8090A8',.25));c.drawPath(ell(16,-130,w,7),pt('3A4458',.75));c.restore()
def rider(c):
    """the person on the hoist line, seen from far: no face"""
    c.drawCircle(0,34,15,pt('4A3226'));fill(c,tube([(0,52),(4,104)],[19,17],10),HK['jac'],4,.2);c.drawPath(tube([(4,100),(34,122),(30,166)],[11,10,8]),pt(HK['tro']));c.drawPath(tube([(2,100),(22,130),(12,170)],[11,10,8]),pt(dk(HK['tro'],.2)));c.drawPath(tube([(0,58),(14,28),(4,4)],[7,6,6]),pt(HK['jac2']));c.drawLine(0,0,-16,60,ln('FFE08A',6));c.drawLine(0,0,18,60,ln('FFE08A',6))
def dot_man(c,x,y,s,k=OR,t=0.,wave=0.,h='4A3226',leg='2E3A5E',step=0.,sh=1):
    """tiny person for wide pictures"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);q=9*sin(step);sh and c.drawPath(ell(0,3,24,5),pt(NV,.2));c.drawPath(tube([(-3,-34),(-4-q,0)],[6,5]),pt(dk(leg,.2)));c.drawPath(tube([(3,-34),(4+q,0)],[6,5]),pt(leg));fill(c,tube([(0,-66),(0,-32)],[12,11],10),k,3,.2)
    if wave>0:a=.5*sin(t*6);c.drawPath(tube([(6,-64),(20,-82),(22+14*sin(a),-104)],[5,4.5,4]),pt(dk(k,.12)));c.drawPath(tube([(-6,-64),(-16,-44)],[5,4]),pt(dk(k,.12)))
    else:c.drawPath(tube([(-8,-64),(-13-q*.6,-40)],[5,4]),pt(dk(k,.15)));c.drawPath(tube([(8,-64),(13+q*.6,-40)],[5,4]),pt(dk(k,.12)))
    c.drawCircle(0,-82,11,pt('E9B592'));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-12,-95,12,-71),180,180),pt(h));c.restore()
# ------------------------------------------------ paper, maps, time
@lru_cache(None)
def _topo(seed,w,h):
    g=np.random.default_rng(seed);O=[]
    for q,(x,y) in enumerate(((-.27*w,-.2*h),(.29*w,.2*h),(-.3*w,.4*h),(.34*w,-.36*h))):
        a=g.uniform(.85,1.2,9)
        for i in range(1,(6,6,4,4)[q]):th=np.linspace(0,2*pi,9,endpoint=False);O.append(spline(np.stack([x+np.cos(th)*a*i*w*.05,y+np.sin(th)*a*i*h*.075],1),60,True))
    return O
def topo(c,x,y,w,h,k=1.,seed=1,bg='E6EED2',lc='A9BE8C',fn=None,note='SKETCH, NOT TO SCALE'):
    """a drawn map with height lines; always says it is a sketch"""
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(float(k),float(k));rr(c,-w/2+12,-h/2+16,w,h,20,pt(NV,.2));rr(c,-w/2,-h/2,w,h,20,pt(bg))
    def g():
        for p in _topo(seed,w,h):c.drawPath(poly(p),ln(lc,3,.75))
        [c.drawLine(-w/2+w*i/3,-h/2,-w/2+w*i/3,h/2,ln('FFFFFF',4,.6)) for i in(1,2)];c.drawLine(-w/2,0,w/2,0,ln('FFFFFF',4,.6));fn and fn()
    clip_(c,-w/2,-h/2,w,h,20,g);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),20,20),ln(NV,8));note and text(c,note,w/2-22,h/2-20,34,'46507A',al='r');c.restore()
def path_(c,p,k,h='E0453A',w=11,dash=True):
    """a route that is drawn up to k"""
    if k<=0:return
    q=spline(np.array(p,float),40);n=max(2,int(len(q)*min(1,k)));r=ln(h,w)
    if dash:r.setPathEffect(skia.DashPathEffect.Make([24,20],0))
    c.drawPath(poly(q[:n],False),r);return q[n-1]
def pin(c,x,y,k,h='E0453A',s=1.):
    if k<=0:return
    k=back(k);c.save();c.translate(float(x),float(y));c.scale(s*k,s*k);c.drawPath(ell(0,2,18,6),pt(NV,.25));fill(c,smooth([(0,0),(-30,-46),(-34,-76),(0,-106),(34,-76),(30,-46)],50),h,5,.2);c.drawCircle(0,-70,13,pt('FFFFFF'));c.restore()
def clock(c,x,y,r,hr,k=1.):
    """hr = hours, 12 = both hands up"""
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(float(k),float(k));c.drawCircle(8,12,r,pt(NV,.2));c.drawCircle(0,0,r,pt('FFFFFF'));c.drawCircle(0,0,r,ln(NV,r*.09))
    for i in range(12):a=i*pi/6;c.drawLine(sin(a)*r*.8,-cos(a)*r*.8,sin(a)*r*.7,-cos(a)*r*.7,ln(NV,r*(.06 if i%3 else .1)))
    a=hr*pi/6;b=hr*2*pi;c.drawLine(0,0,sin(a)*r*.46,-cos(a)*r*.46,ln(NV,r*.11));c.drawLine(0,0,sin(b)*r*.66,-cos(b)*r*.66,ln('E0453A',r*.07));c.drawCircle(0,0,r*.08,pt(NV));c.restore()
def days(c,D,y,t,w=270,x0=None,sz=70):
    """row of day tiles; D = [(name, seconds since it lights up, colour, small text)]"""
    n=len(D);x0=x0 if x0 is not None else 960-(n-1)*w/2
    for i,(s,a,h,u) in enumerate(D):
        k=back((t-.12*i)/.35)
        if k<=0:continue
        x=x0+i*w;e=sm(a/.4);c.save();c.translate(x,y);c.scale(k,k);rr(c,-w*.44+8,-82,w*.88,170,24,pt(NV,.2));rr(c,-w*.44,-92,w*.88,170,24,pt(mixc('EEF2F8',h,e)));text(c,s,0,(-8 if u and e>.5 else 18),sz,NV,.45+.55*e);u and e>.5 and text(c,u,0,50,34,NV,e);c.restore()
def report(c,x,y,s,t,k=1.,lines=7,gap=(),title='PARK REPORT'):
    """a report; the lines in gap stay empty: the record is silent there"""
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(s*k,s*k);c.rotate(-2);rr(c,-252,-328,520,680,16,pt(NV,.2));rr(c,-264,-342,520,680,16,pt('FFFDF6'));rect(c,-264,-300,520,74,'2F6B57');text(c,title,-4,-246,48,'FFFFFF')
    for i in range(lines):
        yy=-170+66*i;e=sm((t-.3-.18*i)/.5)
        if i in gap:r=ln('B9BFCC',5,e);r.setPathEffect(skia.DashPathEffect.Make([14,14],0));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-214,yy-20,420,40),10,10),r)
        else:rr(c,-214,yy-9,max(1,(420 if i%3!=2 else 290)*e),18,9,pt('B9C2D6'))
    c.restore()
def person_icon(c,x,y,s,h):c.save();c.translate(float(x),float(y));c.scale(s,s);c.drawCircle(0,-34,17,pt(h));c.drawPath(smooth([(-30,36),(-28,2),(-14,-12),(14,-12),(28,2),(30,36)],40),pt(h));c.restore()
def rainf(c,t,n=90,a=.45,h='EAF4FF',sl=-26,seed=5,v=1500):
    g=np.random.default_rng(seed);p=ln(h,4,a)
    for i in range(n):z=g.uniform(.6,1.2);y=(g.uniform(0,1300)+t*v*z)%1300-120;x=g.uniform(-40,2060)+sl*y/220;c.drawLine(x,y,x+sl*.4*z,y+62*z,p)
def blow(c,t,n=70,h='FFFFFF',a=.6,v=700,y0=0,y1=1080,seed=3,L=120):
    """wind with snow, sideways"""
    g=np.random.default_rng(seed)
    for i in range(n):z=g.uniform(.4,1.3);x=2100-(g.uniform(0,2300)+t*v*z)%2300;y=g.uniform(y0,y1)+18*sin(t*1.4+i);c.drawLine(x,y,x+L*z,y-7*z,ln(h,2+4*z,a*z*.8))
def night_(c,k,h='10183F'):k>0 and c.drawPaint(pt(h,k))
def fog(c,t,y,k,h='EEF4F8',n=9,seed=2,s=1.):
    g=np.random.default_rng(seed)
    for i in range(n):c.drawPath(ell((g.uniform(-200,2300)+t*g.uniform(14,34))%2500-250,y+g.uniform(-60,60)*s,g.uniform(300,520),g.uniform(50,110)*s),pt(h,k*g.uniform(.4,.8)))
# ------------------------------------------------ 10 Tenaya: pale granite, warm afternoon
def yos(c,t,cam=0.,floor=True):
    sky(c,[(0,'7EC3EA'),(200,'A7D8F0'),(400,'D3ECF2')]);clouds(c,t,7,130,n=3,s0=130);G='CFCBC2'
    c.save();c.translate(-cam*.2,0);fill(c,smooth([(1240,900),(1280,420),(1350,250),(1470,215),(1600,260),(1700,420),(1790,900)],90),'BDBCC0',18,.16);c.drawPath(poly([(1240,900),(1282,420),(1330,280),(1380,300),(1370,560),(1400,900)]),pt('9B9CAA'));c.restore()
    c.save();c.translate(-cam*.45,0);fill(c,smooth([(-120,1000),(-100,300),(80,190),(260,240),(380,420),(520,700),(760,930)],90),G,26,.18);[c.drawPath(poly(spline([(a,b),(a+30,b+160),(a+16,b+330)],14),False),ln('A9A7A6',7)) for a,b in((20,330),(130,290),(240,380),(330,520))]
    fill(c,smooth([(2200,1000),(2160,360),(1960,330),(1800,480),(1640,700),(1300,930)],90),'C4BFB6',26,.2);[c.drawPath(poly(spline([(a,b),(a-26,b+150),(a-10,b+300)],14),False),ln('9E9A98',7)) for a,b in((1900,430),(1800,560),(2010,420))];c.restore()
    if floor:wavy(c,880,'86A86B',14,.003,1.);[fir(c,(x-cam*.8),895+8*sin(x),.8+.25*sin(x*7),'4B7A54',t) for x in(60,190,330,1500,1640,1790,1900)];wavy(c,950,'A4BE7C',10,.004,2.)
def slope(c,t,x0=-40,y0=980,x1=1960,y1=420,k='CFCBC2',b=1200):
    """a granite slope from lower left to upper right"""
    P_=[(x,lerp(y0,y1,(x-x0)/(x1-x0))+16*sin(x*.011)) for x in range(int(x0),int(x1)+60,40)];c.drawPath(poly([(x0,b)]+P_+[(x1+60,b)]),pt(k));c.drawPath(poly(P_,False),ln(lt(k,.45),12))
    for i in range(12):x=x0+90+i*170;y=lerp(y0,y1,(x-x0)/(x1-x0))+90+60*(i%3);c.drawLine(x,y,x+130,y-34,ln(dk(k,.16),6))
    return lambda x:lerp(y0,y1,(x-x0)/(x1-x0))+16*sin(x*.011)
# ------------------------------------------------ 9 Lower Echo: red slot canyon
def slot(c,t,n=0.,cam=0.):
    """inside the canyon; n = night 0..1"""
    sky(c,[(0,mixc('8FD0EE','141B4A',n)),(300,mixc('BFE6F2','23306E',n))]);n>.3 and stars(c,t,60)
    for q,(k,o) in enumerate((('E8A06A',250),('D27A48',120),('B65A38',0))):
        k=mixc(k,'2A1E4E',n*.72)
        for sd in(-1,1):
            f=lambda y:960+70*sin(y*.005+.6)*(1-q*.3)+sd*(95+q*170+(26+q*14)*sin(y*.009+q*1.7+sd)+16*sin(y*.021+q))*(1-.45*max(0,min(1,(y-200)/900))*(q<2));e=-20 if sd<0 else 1940;P_=[(f(y),y) for y in range(-20,1130,30)];c.drawPath(poly([(e,-20)]+P_+[(e,1110)]),pt(k))
            for j in range(5):y=90+j*220+q*50;c.drawPath(poly(spline([(e,y+40*sd),((e+f(y))/2,y-16),(f(y),y+10)],14),False),ln(dk(k,.13),9))
def cliff(c,x,k='C9683F',top=300,sd=-1,b=1200):
    """ledge with a sheer drop at x; land on the side sd"""
    e=-40 if sd<0 else 1960;P_=[(x+10*sin(y*.03),y) for y in range(top,b,40)];c.drawPath(poly([(e,top-6)]+P_+[(e,b)]),pt(k));rect(c,min(e,x),top-10,abs(x-e),22,lt(k,.3));[c.drawPath(poly(spline([(e,top+110+i*150),((e+x)/2,top+90+i*150),(x,top+118+i*150)],16),False),ln(dk(k,.15),8)) for i in range(6)]
# ------------------------------------------------ 8 Big Bend: desert under a storm
def ocot(c,x,y,s,t,h='6E8A5A'):
    for i in range(7):a=-.55+.18*i;p=spline([(0,0),(sin(a)*150,-150),(sin(a)*250+10*sin(t+i),-300+20*abs(i-3))],14);c.save();c.translate(x,y);c.scale(s,s);c.drawPath(poly(p,False),ln(h,9));c.drawPath(ell(float(p[-1][0]),float(p[-1][1])-10,9,24),pt('E0523A'));c.restore()
def agave(c,x,y,s,h='7FA08A'):
    c.save();c.translate(x,y);c.scale(s,s);[c.drawPath(poly([(-9,0),(sin(a)*120,-cos(a)*104),(9,0)]),pt(mixc(h,'FFFFFF',.1*(i%2)))) for i,a in enumerate(np.linspace(-1.4,1.4,9))];c.restore()
def bend(c,t,k=0.,cam=0.,n=0.):
    """k = storm, n = night"""
    f=lambda a,b:mixc(mixc(a,b,k),'141A44',n*.8);sky(c,[(0,f('F2B27A','4E5A78')),(220,f('F7CB95','6C7890')),(430,f('FBE3BC','97A0AC'))]);n>.4 and stars(c,t,80)
    [peak(c,x-cam*.15,760,w,h,f(q,'59607C'),0,sd,.8) for x,w,h,q,sd in((300,900,360,'B98A9C',3),(980,1000,470,'A8788E',8),(1640,900,330,'B98A9C',5))]
    wavy(c,740,f('D9A878','8A8478'),16,.003,.4);wavy(c,850,f('E6BE8A','A39A86'),16,.0035,2.);[ocot(c,(x-cam)%2300-150,870+20*sin(x),.75,t,f('6E8A5A','4E6454')) for x in(180,980,1720)];[agave(c,(x-cam)%2300-150,900+26*sin(x*3),.8,f('7FA08A','5E7C74')) for x in(420,760,1330,1960)]
def stormc(c,t,k,y=110,h='4A526E'):
    for i in range(7):c.drawPath(ell(-100+i*340+30*sin(t*.3+i),y-260*(1-k)+30*sin(i*2),300,130),pt(mixc(h,'6C7690',.2*(i%3)),.95*k))
# ------------------------------------------------ 7 Joshua Tree: hot white light, round boulders
def jtree(c,x,y,s,t,seed=1,h='6F8F5E'):
    g=np.random.default_rng(seed);c.save();c.translate(float(x),float(y));c.scale(s,s)
    def br(p,a,L,w,d):
        q=p+np.array([sin(a),-cos(a)])*L;c.drawPath(tube([p,(p+q)/2+np.array([6*cos(a),0]),q],[w,w*.9,w*.8]),pt('8A6B4E'))
        if d==0:[c.drawLine(float(q[0]),float(q[1]),float(q[0]+cos(b)*46),float(q[1]+sin(b)*46+3*sin(t*1.4+b)),ln(mixc(h,'B7C98A',.3*(i%2)),8)) for i,b in enumerate(np.linspace(0,2*pi,15,endpoint=False))];return
        for r in(-1,1):br(q,a+r*g.uniform(.35,.7),L*g.uniform(.55,.75),w*.75,d-1)
    br(np.array([0.,0.]),0.05,150,20,2);c.restore()
def josh(c,t,cam=0.,ev=0.):
    f=lambda a,b:mixc(a,b,ev);sky(c,[(0,f('9ED4E6','F3A26E')),(240,f('CDE9E6','F8C08A')),(480,f('F7F0D8','FCDDB0'))]);c.drawCircle(1480,190+240*ev,74,pt('FFF6D8'))
    [peak(c,x-cam*.15,740,w,h,f(q,'C98A7A'),0,s_,.75) for x,w,h,q,s_ in((160,900,230,'D8C2AE',21),(900,1100,280,'CDB49E',22),(1720,900,240,'D8C2AE',23))];wavy(c,730,f('E8D3AC','E8B98A'),12,.003,1.)
    for i,(x,w,h) in enumerate(((240,300,190),(420,240,140),(1250,340,230),(1460,260,150),(1980,320,200))):boulder(c,(x-cam*.5)%2400-200,790,w,h,f(('D9B08A','CFA37C')[i%2],'C98E68'),30+i)
    wavy(c,800,f('F0DDB4','F0C795'),12,.004,2.);[jtree(c,(x-cam)%2500-200,870+20*sin(x),s_,t,q) for x,s_,q in((120,1.1,2),(820,.9,5),(1700,1.2,9),(2260,.95,4))]
# ------------------------------------------------ 6 Rainier: white-out
def rain_(c,t,k=1.,n=0.,trees=True):
    """k = how thick the weather is (0 = the mountain shows), n = night"""
    f=lambda a,b:mixc(mixc(a,b,k),'1C2750',n*.75);sky(c,[(0,f('4E9BDC','C3CEDA')),(260,f('8CC3EC','CFD8E1')),(560,f('CFE7F6','DBE2E8'))]);k<1 and peak(c,980,800,2100,640,f('8391AA','D3DBE3'),.72,41,.72,sk=f('FFFFFF','E2E8EE'))
    wavy(c,740,f('E4EEF7','DCE4EB'),26,.003,.6);trees and [fir(c,x,790+24*sin(x),.8,f('4E7268','A9B9BF'),t,True) for x in(90,260,1580,1760,1880)];wavy(c,860,f('F3F8FC','E9EFF4'),22,.0035,2.4)
# ------------------------------------------------ 5 Sol Duc: green rain forest, morning mist
def fern(c,x,y,s,t,h='5E9A4E'):
    c.save();c.translate(float(x),float(y));c.scale(s,s)
    for i,a in enumerate(np.linspace(-1.25,1.25,7)):
        p=spline([(0,0),(sin(a)*90,-120*cos(a)-20),(sin(a)*170,-70*cos(a)+10*sin(t+i))],12);c.drawPath(poly(p,False),ln(dk(h,.2),5));[c.drawPath(tube([q,q+np.array([sin(a)*10-r*20*cos(a),r*22*sin(a)+14])],[7,2]),pt(mixc(h,'BFE08A',.25*(j%2)))) for j,q in enumerate(p[2:]) for r in(-1,1)]
    c.restore()
def trunk(c,x,w,h='6B5644',y=1100):
    rect(c,x-w/2,-20,w,y,h);rect(c,x+w*.14,-20,w*.36,y,dk(h,.22));[c.drawPath(ell(x-w*.3+6*sin(i),120+i*170,w*.2,54),pt('7FA85A',.9)) for i in range(6)]
def olym(c,t,cam=0.,sun=1.):
    sky(c,[(0,'9CCBA0'),(240,'B9DDB0'),(520,'DDEFC8')]);[trunk(c,(x-cam*.3)%2200-140,60,'92A88C') for x in range(60,2200,230)];fog(c,t,560,.55,'F2FBE6',7)
    [trunk(c,(x-cam*.6)%2400-200,110,'6F7F62') for x in(180,640,1210,1750,2150)];sun and [c.drawPath(poly([(500+i*330,-20),(590+i*330,-20),(300+i*330,1000),(140+i*330,1000)]),pt('FFFCE0',.10+.03*sin(t+i))) for i in range(4)];wavy(c,850,'6FA05A',16,.004,1.);[fern(c,(x-cam)%2300-150,900+20*sin(x),.9,t) for x in(100,520,900,1480,1900)];wavy(c,930,'84B466',12,.005,.2)
def river(c,t,y=960,h=120,k='6FC0CF'):
    rect(c,-20,y,1960,h+100,k);[c.drawLine((i*263+t*120)%2100-120,y+24+(i*37)%h,(i*263+t*120)%2100-10,y+24+(i*37)%h,ln('DFF6F8',6,.8)) for i in range(16)]
# ------------------------------------------------ 4 Seven Stream: high open slopes at dusk after a storm
def seven(c,t,st=0.,cam=0.):
    """st = storm"""
    f=lambda a,b:mixc(a,b,st);sky(c,[(0,f('5B5FA8','55607C')),(200,f('9A7FC0','6E7A92')),(400,f('F0A9A8','8E9AAA')),(560,f('FBD3A8','A9B4BC'))]);[peak(c,x-cam*.2,800,w,h,f(q,'66728A'),.28,s_,.85,sk=f('F6E3EE','C9D2DC')) for x,w,h,q,s_ in((250,900,460,'7E78B0',51),(1000,1000,560,'6F6AA6',52),(1720,960,430,'7E78B0',53))]
    wavy(c,760,f('4E7C78','56707A'),26,.003,.9);[fir(c,(x-cam*.6)%2200-120,800+24*sin(x),.72,f('33605E','465E66'),t) for x in range(40,2200,170)];wavy(c,860,f('5E9180','627E80'),20,.004,2.)
# ------------------------------------------------ 3 Denali: dark blue sky, hard light, thin air
def dena(c,t,st=0.,z=0.):
    f=lambda a,b:mixc(a,b,st);sky(c,[(0,f('16347E','8593AC')),(260,f('2F62B4','A5B1C2')),(560,f('7FB4E6','C8D1DA'))]);st<.5 and c.drawCircle(150,330,46,pt('FFFFFF'))
    [peak(c,x,900,w,h,f('5E73A6','9AA7BA'),.8,s_,.9,sk=f('F7FAFF','E0E6EC')) for x,w,h,s_ in((260,1000,420,61),(1720,1000,460,62),(1000,1300,760,63))];fog(c,t,850,.8,'FFFFFF',10)
def ridge(c,y0=900,y1=640,k='F4F8FF',x0=-40,x1=1960):
    P_=[(x,lerp(y0,y1,(x-x0)/(x1-x0))+20*sin(x*.006)+7*sin(x*.021)) for x in range(int(x0),int(x1)+41,40)];c.drawPath(poly([(x0,1200)]+P_+[(x1+40,1200)]),pt(k));c.drawPath(poly([(x0,1200)]+[(x,y+70+18*sin(x*.013)) for x,y in P_]+[(x1+40,1200)]),pt('CBDAF2'))
    return lambda x:lerp(y0,y1,(x-x0)/(x1-x0))+20*sin(x*.006)+7*sin(x*.021)
SUIT=[dict(jac='2E9E8C',jac2='1F7E70',tro='24405E',hair='3A2A22',skin='E9B592',hat='F4F6F8',band='2E9E8C'),dict(jac='E8A23E',jac2='C98430',tro='3A3458',hair='2B1D2E',skin='B87A52',hat='F4F6F8',band='E8A23E'),dict(jac='8B5FC4',jac2='6E48A4',tro='2A3458',hair='6B4A34',skin='F0BFA0',hat='F4F6F8',band='8B5FC4')]
def bundled(c,x,y,s,t,k='B03A5E'):
    """a person lying in a warm sleeping bag: calm, nothing to see of the illness"""
    c.save();c.translate(float(x),float(y+2*sin(t*1.8)));c.scale(s,s);c.drawPath(ell(130,8,210,14),pt(NV,.18));fill(c,smooth([(-30,-6),(-20,-62),(60,-80),(230,-62),(320,-30),(322,2),(60,8)],70),k,9,.2);[c.drawLine(60+i*62,-74+i*4,66+i*62,2,ln(dk(k,.2),5)) for i in range(4)];fill(c,ell(-6,-34,34,36),dk(k,.18),6,.2);c.drawPath(ell(-12,-34,20,23),pt('E9B592'));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-36,-64,14,-20),170,160),ln('F4F6F8',10));c.drawLine(-22,-36,-15,-36,ln('3A2A22',4));c.restore()
# ------------------------------------------------ 2 Mawson: wind, low sun; then the winter
def antar(c,t,w=0.,st=0.):
    """w = winter night, st = blowing snow"""
    f=lambda a,b:mixc(a,b,w);sky(c,[(0,f('B9A7C9','0E1638')),(230,f('E3BFC0','16224E')),(470,f('FBE0B8','24386A'))])
    if w<.6:c.drawCircle(1500,600,60,pt('FFF3C8'));c.drawCircle(1500,600,120,pt('FFF3C8',.25))
    if w>.4:
        stars(c,t,120)
        for i in range(3):p=[(x,230+90*i+46*sin(x*.003+t*.25+i*1.3)) for x in range(-20,1960,60)];c.drawPath(poly(p,False),ln(('58E0A8','3FC0B8','7FE8B0')[i],70,.16*w));c.drawPath(poly(p,False),ln('A8F5CF',14,.22*w))
    wavy(c,690,f('D9D3E4','3E5384'),12,.002,1.);wavy(c,780,f('EFEAF1','51699C'),14,.0035,.4);[c.drawPath(poly(spline([(x,850+(i%3)*70),(x+90,836+(i%3)*70),(x+210,852+(i%3)*70)],10),False),ln(f('CFC6DA','42598C'),9)) for i,x in enumerate(range(-40,1900,210))];st and blow(c,t,int(80*st),'FFFFFF',.55,560,420,1060)
def hut(c,x,y,s,t,lit=0.,snow=.3):
    c.save();c.translate(float(x),float(y));c.scale(s,s);lit and [c.drawCircle(-60,-90,r,pt('FFD98A',.05*lit)) for r in(170,250,330,410)];c.drawPath(poly([(-250,0),(-250,-130),(0,-270),(250,-130),(250,0)]),pt('8A6B4E'));[c.drawLine(-250,-20-i*26,250,-20-i*26,ln('74573E',4)) for i in range(5)];rect(c,120,-340,34,150,'4A4452');rect(c,114,-346,46,14,'5E5866');fill(c,poly([(-300,-88),(0,-258),(300,-88),(300,-126),(0,-306),(-300,-126)]),'5E4A3E',6,.2);snow and c.drawPath(tube([(-296,-128),(-150,-219),(0,-309),(150,-219),(296,-128)],[9,14,16,14,9]),pt('F4F8FF'));rr(c,-120,-136,110,80,8,pt(mixc('3A4468','FFD98A',lit)));c.drawLine(-65,-136,-65,-56,ln('5E4A3E',7));rr(c,60,-150,96,150,6,pt('5E4A3E'));steam(c,137,-340,t,5,8,220,.35,.7);snow and c.drawPath(smooth([(-330,14),(-270,-70*snow-20),(-120,-20-40*snow),(60,6),(200,-20-50*snow),(330,14)],50),pt('F4F8FF'));c.restore()
HOOD=dict(jac='8A6F52',jac2='6E573E',tro='5B4A3E',hair='8A6F52',skin='D9A583',boot='4A3A30',nopack=1,short=1)
def hooded(c,key,t,x,g,s,f=1,w=None,cols=HOOD,**k):
    """old polar clothes with the hood closed: nobody's likeness"""
    X=man_(c,key,t,x,g,s,cols,f,w,**k);m=_MN[(key,1)];F=m.F[min(max(0,int(round(t*24))),len(m.F)-1)];y=float(F['nk'][1])*s;hx=X+(0 if w else x-m.wx(m.F[0]['X']))+f*s*float(F['nk'][0]);R=F['ha']+F['le']*.35
    c.save();c.translate(hx,y);c.scale(s*f,s);c.rotate(math.degrees(R));fill(c,smooth([(-30,10),(-42,-34),(-24,-84),(14,-92),(44,-70),(54,-40),(48,0),(20,16)],70),cols['jac'],8,.2);c.drawPath(smooth([(8,-62),(34,-70),(54,-52),(56,-20),(40,0),(12,-6),(4,-34)],50),pt('F3E6D2'));c.drawPath(smooth([(16,-54),(34,-60),(48,-48),(50,-22),(38,-8),(18,-12),(12,-34)],50),pt('D9A583'));c.drawPath(tube([(12,-40),(34,-42),(52,-38)],[8,9,8],10),pt('3A3448'));c.drawPath(tube([(28,-41),(46,-40)],[5,5],6),pt('9CC9DC'));c.drawPath(smooth([(18,-22),(44,-26),(48,-14),(36,-6),(18,-10)],30),pt(dk(cols['jac'],.1)));Z=man.wear_(cols,F['t'])
    fz=Z.get('frost',0.)
    if fz>0:c.drawPath(smooth([(18,-13),(34,-19),(48,-16),(44,-6),(34,-2),(20,-6)],30),pt('EAF3FC',.9*fz));[c.drawLine(24+7*i,-5,24+7*i,1+3*(i%2),ln('F4FAFF',3,.9*fz)) for i in range(3)];c.drawPath(tube([(-22,-82),(2,-92),(26,-88)],[3,6*fz,3],12),pt('F7FAFF'));c.drawPath(tube([(-39,-40),(-36,-60)],[2,4*fz],8),pt('F7FAFF',.9))
    if Z.get('soot'):man.blot(c,(36,-29),7,4,'3A3036',.5,1);man.blot(c,(22,-50),6,3,'3A3036',.45,2)
    c.restore();return X
def sled(c,x,y,s):c.save();c.translate(float(x),float(y));c.scale(s,s);c.drawPath(poly(spline([(-170,0),(120,0),(190,-34)],14),False),ln('5E4634',13));[c.drawLine(q,0,q,-36,ln('5E4634',9)) for q in(-130,0,110)];c.drawLine(-160,-38,140,-38,ln('7A5C44',12));fill(c,smooth([(-150,-44),(-140,-110),(-20,-124),(110,-104),(124,-46)],50),'C9B48A',8,.2);[c.drawLine(q,-46,q+6,-112,ln('7A5C44',6)) for q in(-90,30)];c.restore()
def ship(c,x,y,s,t,fx=1,k='2E3A52',smoke=True,mast=2,r=0.):
    c.save();c.translate(float(x),float(y));c.rotate(r+1.1*sin(t*.9));c.scale(s*fx,s);smoke and steam(c,-10,-190,t,8,10,240,.4,.8,dr=-120,h='6E7488')
    for i in range(mast):q=-150+i*270;c.drawLine(q,-60,q,-360,ln('6B5240',9));c.drawLine(q-70,-270,q+70,-270,ln('6B5240',6));c.drawLine(q-54,-200,q+54,-200,ln('6B5240',6));c.drawLine(q,-350,q+110,-70,ln('4A4452',3))
    rect(c,-32,-180,48,120,'B8553E');fill(c,poly([(-250,-70),(260,-70),(310,-100),(236,20),(-216,20)]),k,10,.2);rect(c,-246,-70,510,12,'E9E2D2');[c.drawCircle(-150+i*70,-36,9,pt('FFE7A8')) for i in range(5)];c.restore()
# ------------------------------------------------ 1 Elephant Island: dark rock, ice, green-gray sea
def ele(c,t,sea=True,night=0.,beach=True):
    f=lambda a:mixc(a,'141C3E',night*.7);sky(c,[(0,f('8FA6B2')),(230,f('B3C4C8')),(470,f('DCE2DA'))]);clouds(c,t,9,110,h=f('E9EEEC'),n=5,s0=170)
    [peak(c,x,760,w,h,f('4F5A68'),q,s_,.8,sk=f('EAF2F4')) for x,w,h,q,s_ in((1500,1000,560,.5,71),(1890,800,470,.6,72),(1130,620,330,.35,73))];c.drawPath(poly([(1560,760),(1600,560),(1680,520),(1760,560),(1800,760)]),pt(f('BFE0E6')));[c.drawLine(1590+i*42,752,1604+i*40,590,ln(f('97C6D2'),6)) for i in range(5)]
    if sea:
        rect(c,-20,740,1960,400,f('5E8A8C'));[c.drawPath(poly(spline([(x+(t*30+i*60)%240-240,770+i*38),(x+60+(t*30+i*60)%240-240,762+i*38),(x+130+(t*30+i*60)%240-240,770+i*38)],8),False),ln(f('9CC0BC'),6,.7)) for i in range(5) for x in range(0,2300,240)]
    if beach:c.drawPath(poly([(-20,1200),(-20,930)]+[(x,900+18*sin(x*.01)+(0 if x<1500 else -(x-1500)*.2)) for x in range(0,1960,60)]+[(1960,1200)]),pt(f('6E6A6C')));[c.drawPath(ell((i*173)%1940,960+(i*67)%130,26+(i*7)%18,12),pt(f(('8A8486','5A5760')[i%2]))) for i in range(24)]
def boat(c,x,y,s,t,n=6,sail=1.,fx=1,rock=1.):
    """open whaleboat with small sail; people as shapes without faces"""
    c.save();c.translate(float(x),float(y+10*rock*sin(t*1.5)));c.rotate(3.2*rock*sin(t*1.2));c.scale(s*fx,s)
    if sail>0:c.drawLine(10,-20,10,-330,ln('6B5240',11));fill(c,smooth([(20,-316),(120,-220),(150,-70),(18,-66)],40),'E9DFC6',8,.16);fill(c,poly([(0,-300),(0,-70),(-110,-70)]),'DDD0B2',6,.16)
    for i in range(n):q=-190+i*(380/max(1,n-1));q=q+(26 if abs(q-10)<24 else 0);fill(c,smooth([(q-24,10),(q-24,-50),(q,-72),(q+24,-50),(q+24,10)],36),('8A6F52','6E7A6A','7A5C5A')[i%3],5,.2);c.drawCircle(q,-84,17,pt(('6E573E','55604F','5E4644')[i%3]));c.drawPath(ell(q+6,-83,8,11),pt('D9A583'))
    fill(c,smooth([(-290,-58),(-200,-28),(0,-20),(200,-28),(300,-66),(230,44),(0,62),(-220,44)],80),'E7DDCB',12,.2);c.drawPath(poly(spline([(-284,-54),(-200,-24),(0,-16),(200,-24),(294,-62)],24),False),ln('7A5C44',11));c.restore()
def upboat(c,x,y,s,k='E7DDCB'):
    """overturned boat on low stone walls: the shelter"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);c.drawPath(ell(0,6,330,24),pt(NV,.22));rect(c,-250,-60,500,64,'3A3844');[boulder(c,q,4,84,68,('8A8486','77727A')[i%2],80+i) for i,q in enumerate((-250,-185,-120,130,195,255))];fill(c,smooth([(-320,-52),(-250,-130),(-90,-180),(90,-180),(250,-130),(330,-60),(200,-52),(0,-48),(-200,-52)],90),k,14,.2);[c.drawPath(poly(spline([(-300+q,-62-q*.3),(0,-104-q*.62),(306-q,-66-q*.3)],20),False),ln(dk(k,.18),5)) for q in(0,46,88)];c.drawPath(poly(spline([(-300,-84),(0,-190),(312,-88)],20),False),ln('7A5C44',10));c.restore()
