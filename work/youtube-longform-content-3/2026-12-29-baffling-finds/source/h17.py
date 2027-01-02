"""places and things for ten real finds. All new drawings. An adult of 1.75 m is 380 px at s = 1 (217 px per metre)."""
from h16 import *
import h16
from parts import part,spot
RUST='9A5A3C'
def clipr(c,x,y,w,h):c.clipRect(skia.Rect.MakeXYWH(float(x),float(y),float(w),float(h)))
def IL(c,x=1690,y=1010,s='ILLUSTRATION'):label(c,s,x,y,9.,38)
def SC(c,x=300,y=1010,s='SCHEMATIC'):label(c,s,x,y,9.,38)
def TT(c,t,T,b,s1,s2,z1=76,z2=76,new=True):
    """first the white title, from moment b the yellow one"""
    T_(c,s1,(t-.15 if new else t+1) if T<b else -1,z1);T_(c,s2,T-b,z2,bg=YE)
def chip(c,s,x,y,k,sz=56,bg='FFFFFF'):
    if k>0:c.save();c.translate(x,y);q=back(min(1,k));c.scale(q,q);c.translate(-x,-y);label(c,s,x,y,9.,sz,bg=bg);c.restore()
# ---------------------------------------------------------------- the deep sea
def deep(c,t,cam=0.,fl=880):
    sky(c,[(i*180-20,h) for i,h in enumerate(('0B1C3E','0A1936','08152E','071228','060F22','050C1C'))]);specks(c,(cam,0),t,70,5,.35,'BFD8EA');hill(c,(cam,0),.5,fl-70,'0E1E38',26,1.3,.004);hill(c,(cam,0),1.,fl,'16263F',14,.4,.005)
def rov(c,x,y,s,t,f=1,arm=None,light=1.,ang=14,r=0.):
    """a robot with a cable, about 3 m long. arm = where its gripper is, in its own units"""
    y=y+6*sin(t*1.1)
    G(c,x,y,s,r);c.scale(f,1);c.drawPath(poly(spline([(-20,-110),(-34,-420),(20,-900),(-10,-1500)],30),False),ln('5E6A86',5))
    if light>0:
        for a,al in((ang-9,.10),(ang,.16),(ang+8,.10)):q=math.radians(a);c.drawPath(poly([(150,-6),(150+1000*cos(q-.16),-6+1000*sin(q-.16)),(150+1000*cos(q+.16),-6+1000*sin(q+.16))]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(150,-6),1000,[col('FFF3C8',al*light*1.6),col('FFF3C8',0)])))
    rr(c,-150,-110,290,82,20,pt('F0B429'));rr(c,-150,-110,290,26,14,pt('F8CE62'));text(c,'ROV',-10,-48,46,NV);rr(c,-140,-30,270,86,8,pt('3A4560'));[rect(c,-140+i*64,-30,10,90,'55627E') for i in range(5)];rect(c,-150,54,300,12,'55627E');c.drawCircle(-70,14,27,pt('20283E'));a=t*16;[c.drawLine(-70,14,-70+24*cos(a+q),14+24*sin(a+q),ln('8E9BB6',6)) for q in(0,2.1,4.2)];rr(c,92,-24,60,40,10,pt('20283E'));c.drawCircle(150,-4,15,pt('FFF3C8'));c.drawCircle(128,-4,9,pt('8FD0E0'))
    if arm is not None:e,h=ik_(np.array((120.,46.)),np.array(arm,float),130,130,1);c.drawPath(tube([(120,46),e,h],[10,9,7],20),pt('8E9BB6'));[c.drawPath(tube([h,h+np.array((16.,q*13)),h+np.array((32.,q*5))],[5,4,3],8),pt('C9D2E0')) for q in(-1,1)];spot(c,'grip',h+np.array((32.,0.)))
    c.restore()
def col(k,a=1.):return skia.Color(int(k[:2],16),int(k[2:4],16),int(k[4:6],16),int(255*a))
def orb(c,x,y,s,r=0.,t=0.,loose=False):
    """the golden thing: a smooth dome of about 10 cm with one small tear close to the base. units: 200 = 10 cm"""
    G(c,x,y,s,r)
    P_=smooth([(-94,34),(-103,-14),(-72,-72),(-8,-94),(58,-80),(100,-22),(92,36),(44,52),(-38,50)],90)
    fill(c,P_,'D9A03C',16,.22);c.save();c.clipPath(P_,skia.ClipOp.kIntersect,True);[c.drawPath(poly(spline(q,14),False),ln('B97F28',4,.55)) for q in([(-92,8),(-50,20),(0,14),(52,24),(98,10)],[(-80,-30),(-30,-18),(30,-26),(84,-20)],[(-60,40),(-10,34),(30,42)])];c.drawPath(smooth([(-70,-30),(-40,-64),(0,-76),(-14,-60),(-46,-34)],30),pt('F6D48A',.75));c.drawPath(smooth([(42,30),(58,22),(74,26),(80,38),(64,44),(48,42)],24),pt('7A4A1C'));c.restore()
    if loose:[c.drawPath(poly(spline([(-70+i*24,48),(-74+i*25,64+4*(i%2)),(-70+i*24+5*sin(t*1.3+i),80+7*(i%3))],8),False),ln('C48A30',4)) for i in range(7)]
    c.restore()
def orbrock(c,x,y,s,t=0.,o=True):
    """the rock with the thing stuck on top. x,y = middle of its foot"""
    G(c,x,y,s);fill(c,smooth([(-420,30),(-390,-90),(-270,-190),(-120,-214),(40,-210),(200,-236),(340,-150),(430,-40),(450,40)],90),'2E3E58',26,.3);[c.drawPath(poly(spline(q,10),False),ln('1E2C44',7)) for q in([(-300,-140),(-220,-90),(-240,-20)],[(140,-200),(190,-120),(170,-40)],[(300,-130),(330,-60)])]
    for px,py,h in((-300,-150,70),(-256,-176,46),(290,-176,60)):c.drawPath(tube([(px,py+14),(px+4*sin(t*.8+px),py-h)],[9,13],10),pt('B9C4D6'));c.drawPath(ell(px+4*sin(t*.8+px),py-h,13,6),pt('8E9BB4'))
    if o:
        with part(c,'orb') as q:orb(q,-20,-253,.95,0,t)
    with part(c,'rock') as q:q is not c and q.drawPath(smooth([(-420,30),(-390,-90),(-270,-190),(-120,-214),(40,-210),(200,-236),(340,-150),(430,-40),(450,40)],90),pt('FFFFFF'))
    c.restore()
def wideview(c,t,X,Y=430,ang=14,o=True):
    """the whole robot (3.2 m = 450 px) and the rock. The thing of 10 cm is 14 px here"""
    deep(c,t);fill(c,smooth([(1060,930),(1100,840),(1190,770),(1310,742),(1420,752),(1530,810),(1590,880),(1620,930)],80),'2A3A54',30,.3);[c.drawPath(poly(spline(q,10),False),ln('1E2C44',7)) for q in([(1160,820),(1200,850),(1190,890)],[(1450,790),(1480,840),(1470,890)])]
    c.drawCircle(1330,720,120,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(1330,720),120,[col('FFF3C8',.34),col('FFF3C8',0)])));orbrock(c,1330,748,.074,t,o);rov(c,X,Y,1.5,t,ang=ang)
def sampler(c,ox,oy,off,l,t,name='orb'):
    """a see-through suction hose. off = distance still to go, l = how far the thing is inside (0..1)"""
    G(c,ox,oy,1.,-120);x0=78+off;rect(c,x0,-140,1700,280,'BFD8E4',.20);[c.drawCircle(x0+90+((i*170-t*420*(1 if l>0 else 0))%1500),-60+(i*53)%120,4,pt('DCEAF2',.5)) for i in range(9)]
    with part(c,name) as q:orb(q,l*900,0,.95,120,t,loose=l>.02)
    rect(c,x0,-140,1700,280,'DCEFF6',.16);[c.drawLine(x0,y,x0+1700,y,ln('9DB6C6',10)) for y in(-140,140)];[c.drawLine(x0+150+i*150,-140,x0+150+i*150,140,ln('9DB6C6',5,.55)) for i in range(10)];rr(c,x0-6,-154,40,308,14,pt('5E7488',.55));spot(c,'grip',np.array((x0,0.)));c.restore()
def anemone(c,x,y,s,t,k=1.,dotted=False):
    """a big deep-sea anemone; only a dotted outline when it is inferred"""
    G(c,x,y,s);a=1.
    L=[]
    for i in range(13):
        q=lerp(-1.35,1.35,i/12);w=.10*sin(t*.9+i);L.append([(66*sin(q),-250-40*cos(q)),(190*sin(q+w*.5),-330-130*cos(q)),(300*sin(q+w),-360-230*cos(q)+40*abs(q))])
    body=smooth([(-104,0),(-84,-80),(-70,-170),(-92,-256),(0,-292),(92,-256),(70,-170),(84,-80),(104,0)],80)
    if dotted:
        p=ln('FFFFFF',6);p.setPathEffect(skia.DashPathEffect.Make([5,17],0));p.setStrokeCap(skia.Paint.kRound_Cap);p.setAlphaf(k);[c.drawPath(poly(spline(q,24),False),p) for q in L];c.drawPath(body,p)
    else:[c.drawPath(tube(q,[13,9,4],24),pt('B46A8E')) for q in L];fill(c,body,'8E5A86',16,.25);c.drawPath(ell(0,-268,86,26),pt('C98AAE'))
    c.restore()
def ctrlroom(c,t,fn,who2=True):
    """on board the ship: people look at one big screen"""
    room(c,t,'26324E','222C46','3A3F58',880,160);rr(c,560,170,1010,600,22,pt('10182C'));c.save();clipr(c,590,200,950,540);fn(c);c.restore();c.drawRect(skia.Rect.MakeXYWH(590,200,950,540),ln('4A5A80',8));text(c,'LIVE CLOSE-UP',610,246,34,'FFFFFF',.9,'l');c.drawCircle(840,234,8,pt('FF6A5A'))
# ---------------------------------------------------------------- 10 the beach
def coastbr(c,t,sk=('9CC4DA','C9DEE2','EFE6D2'),sea='4E8CA6',sand='D9C49A',gray=0.,tide=0.):
    f=lambda a:mixc(a,'7A8596',gray);sky(c,[(0,f(sk[0])),(190,f(sk[1])),(350,f(sk[2]))]);clouds(c,t,12,100,f('FFFFFF'),.9,n=5,s0=140)
    c.drawPath(poly([(-20,520),(-20,330),(120,320),(260,352),(350,420),(430,450),(520,520)]),pt(f('7C8A78')));c.drawPath(poly([(1960,520),(1960,300),(1800,310),(1690,360),(1600,372),(1520,450),(1400,520)]),pt(f('6E7C6C')));[c.drawPath(poly([(x,520),(x+10,y),(x+34,520)]),pt(f('5E6A60'))) for x,y in((180,380),(300,420),(1640,410),(1780,370))]
    rect(c,-20,480,1960,320,f(sea))
    for i in range(5):y=500+i*46+6*sin(t*.9+i);c.drawPath(poly([(x,y+(5+2*i)*sin(x*.007+i*1.6+t*(.9+.1*i))) for x in range(-20,1980,40)],False),ln(f('DCEFF2'),4+1.6*i,.55))
    z=16*sin(t*.8)+tide;c.drawPath(poly([(x,748+z+10*sin(x*.006+.6)) for x in range(-20,1980,40)]+[(1980,1200),(-20,1200)]),pt(f('F2F4EC')));c.drawPath(poly([(x,764+z*.7+10*sin(x*.006+.6)) for x in range(-20,1980,40)]+[(1980,1200),(-20,1200)]),pt(f(mixc(sand,'9A8460',.35))));c.drawPath(poly([(x,800+10*sin(x*.006+.6)) for x in range(-20,1980,40)]+[(1980,1200),(-20,1200)]),pt(f(sand)))
    g=np.random.default_rng(3);[c.drawPath(ell(g.uniform(0,1920),g.uniform(840,1070),g.uniform(3,8),3),pt(f('B9A276'))) for _ in range(46)]
def phone(c,x,y,s,r=0.,t=0.,cord=True,h='F0862E',bury=False):
    """an ordinary orange telephone with a cord. units: 100 = 10 cm"""
    G(c,x,y,s,r);d=dk(h,.2)
    if cord:
        P_=[(-92,-14)]+[(-104-i*7+(0 if i%2 else 7),-8+(9 if i%2 else -9)+i*1.2) for i in range(12)]+[(-196,16)];c.drawPath(poly(spline(P_,60),False),ln(d,5))
    fill(c,smooth([(-98,0),(-88,-44),(-58,-74),(58,-74),(88,-44),(98,0),(60,6),(-60,6)],70),h,12,.24);rr(c,-46,-62,92,54,9,pt('F8D9A8'));[c.drawCircle(-27+q*27,-50+w*15,5.4,pt('6A4A3A')) for q in range(3) for w in range(3)]
    rect(c,-54,-88,20,20,d);rect(c,34,-88,20,20,d);fill(c,smooth([(-104,-78),(-98,-104),(-60,-110),(0,-106),(60,-110),(98,-104),(104,-78),(64,-72),(48,-88),(-48,-88),(-64,-72)],70),lt(h,.08),9,.24)
    c.restore()
def bits(c,t,n=9,seed=4,y0=850,y1=1040,x0=120,x1=1820):
    g=np.random.default_rng(seed)
    for i in range(n):x,y=g.uniform(x0,x1),g.uniform(y0,y1);G(c,x,y,.55+.35*(y-y0)/max(1,y1-y0),g.uniform(-40,40));fill(c,smooth([(-22,8),(-26,-6),(-4,-13),(20,-9),(25,6),(4,12)],26),'F0862E',5,.24);c.restore()
def cont(c,x,y,s,r=0.,h='B5583E'):
    """a shipping container, 6 m long. units px at 217 per m"""
    G(c,x,y,s,r);rect(c,-650,-560,1300,560,h);[rect(c,-620+i*78,-530,34,500,dk(h,.14)) for i in range(16)];c.drawRect(skia.Rect.MakeXYWH(-650,-560,1300,560),ln(dk(h,.3),22));c.restore()
def caves(c,t,lit=1.,seed=5):
    """inside a sea cave, looking out at the light"""
    sky(c,[(0,'B9D2DA'),(260,'D6E4E2')]);rect(c,-20,520,1960,300,'5E93A6');[c.drawPath(poly([(x,560+i*50+8*sin(x*.01+i+t)) for x in range(500,1500,30)],False),ln('D6EAEE',5,.6)) for i in range(4)]
    k='2E3440';c.drawPath(poly([(-20,1100),(-20,-20),(1940,-20),(1940,1100),(1640,1100),(1560,820),(1500,620),(1380,420),(1180,300),(960,262),(760,300),(600,420),(500,620),(420,820),(360,1100)]),pt(k));c.drawPath(poly([(-20,1100),(-20,-20),(1940,-20),(1940,1100),(1760,1100),(1690,820),(1640,560),(1480,330),(1220,190),(960,160),(700,190),(440,330),(330,560),(270,820),(200,1100)]),pt('242A36'))
    c.drawPath(poly([(-20,900),(300,860),(640,880),(960,866),(1300,884),(1640,858),(1940,900),(1940,1100),(-20,1100)]),pt('4A4E58'));g=np.random.default_rng(seed)
    for i in range(16):x=g.uniform(0,1920);y=g.uniform(930,1080);w=g.uniform(30,80);fill(c,smooth([(x-w,y),(x-w*.7,y-w*.5),(x,y-w*.62),(x+w*.7,y-w*.45),(x+w,y)],30),('5E636E','6A6E78','535863')[i%3],8,.25)
def scrap(c,x,y,s,r=0.,n=6,h=RUST):
    """bent, corrugated rusty metal"""
    G(c,x,y,s,r);P_=[(-60*n/2+i*60,(-26 if i%2 else 0)+10*sin(i*1.7)) for i in range(n+1)];c.drawPath(poly(P_+[(p[0]-16,p[1]+150+14*sin(i*2.3)) for i,p in reversed(list(enumerate(P_)))]),pt(h));[c.drawLine(p[0],p[1],p[0]-16,p[1]+148,ln(dk(h,.28 if i%2 else -.0),8)) for i,p in enumerate(P_)];[c.drawPath(ell(-60*n/2+30+i*70,60+30*(i%2),22,13),pt('6E3A26',.7)) for i in range(n-1)];c.restore()
def dune(c,t,y=760):
    sky(c,[(0,'A9CBDA'),(240,'CFE0DE'),(470,'F2E8D0')]);clouds(c,t,10,110,n=5,s0=140);rect(c,-20,500,1960,200,'5E93A6');[c.drawPath(poly([(x,530+i*40+5*sin(x*.01+i*2+t)) for x in range(-20,1980,40)],False),ln('DCEFF2',4,.5)) for i in range(4)];wavy(c,640,'93A56E',24,.003,.6);wavy(c,y,'A8B87A',16,.004,2.);g=np.random.default_rng(6);[c.drawPath(poly(spline([(x,q),(x+5+5*sin(t*1.6+x*.01),q-22),(x+14+9*sin(t*1.6+x*.01),q-42)],6),False),ln(('8A9E5E','7A8F54')[i%2],5)) for i,(x,q) in enumerate(zip(g.uniform(0,1920,120),g.uniform(y+30,1080,120)))]
SUR=[cl('E0A03A','4A5470','4A3226','E9B592',man=False),cl('4E7A9A','3E4460','6A5A4A','F0BFA0'),cl('7A5A8A','3A3E56','8A5636','F0BFA0',man=False)]
MORV=cl('4A6A54','4E4A44','8E8A84','E9B592',hk='cap',hat='3A4A5E',band='2A3648',mo='8E8A84');BRO=[cl('B5563E','3E4A66','4A3226','E9B592'),cl('D9B04A','4A4450','5A4030','E9B592')]
def bagh(c):c.drawPath(smooth([(-26,8),(-34,60),(-20,96),(22,96),(34,58),(24,8),(0,0)],40),pt('E9EEF2'));c.drawPath(smooth([(-16,50),(-18,80),(14,84),(20,56)],24),pt('F0862E',.75));c.drawLine(-12,8,12,8,ln('9AA6B4',5))
# ---------------------------------------------------------------- 9 the museum
def storage(c,t,n=6,lit=1.):
    """a hall with cabinets full of drawers"""
    room(c,t,'C9CFC6','C0C7BE','8A8478',860,200)
    for i in range(n):
        x=-60+i*345;rect(c,x,190,320,690,'5E7A78');rect(c,x-6,170,332,26,'4A625F');[(rr(c,x+16,214+j*66,288,56,5,pt('7A9692')),rr(c,x+120,236+j*66,80,14,5,pt('D9C48A')),rect(c,x+30,228+j*66,60,24,'F2EDDC')) for j in range(10)]
def drawer(c,x,y,s,k,fn=None):
    """a drawer seen from above in its rails; k 0 closed .. 1 open. x,y = front middle when closed"""
    G(c,x,y,s);d=520*k;rect(c,-520,-620,1040,620,'4A625F');[rect(c,q,-20,26,560*k+20,'8E9AA0') for q in(-500,474)];rect(c,-470,d-600,940,600,'8A6A48');rect(c,-446,d-580,892,556,'EDE4CC');c.save();clipr(c,-446,d-580,892,556);c.translate(0,d-300);fn and fn(c);c.restore();rect(c,-500,-640,1000,600,'5E7A78',1.) ;rect(c,-500,-52,1000,14,'4A625F');rr(c,-490,d-24,980,86,8,pt('7A9692'));rr(c,-110,d+4,220,24,10,pt('D9C48A'));rr(c,-440,d,210,38,4,pt('F2EDDC'));c.restore()
def tooth(c,x,y,s,r=0.,h='C9A878'):
    """a worn molar made of a bundle of small columns. units: 100 = 1 cm, so about 6.3 x 3.7 cm"""
    G(c,x,y,s,r);P_=[(-235,-60),(-235,62),(-118,-92),(-118,18),(-118,118),(4,-98),(4,8),(4,112),(122,-88),(122,20),(122,112),(232,-50),(232,62)]
    fill(c,smooth([(-315,0),(-280,-120),(-130,-172),(10,-180),(150,-168),(280,-112),(316,6),(280,122),(130,178),(0,184),(-140,178),(-280,122)],90),dk(h,.26),18,.24)
    for i,(a,b) in enumerate(P_):fill(c,ell(a,b,60,57),h,10,.26);c.drawPath(ell(a,b,34,32),pt(lt(h,.35)));c.drawPath(ell(a,b,15,14),pt('8A6A48'))
    c.restore()
def desmo(c,x,g,s,t,f=1,wk=0.,h='7A6E68'):
    """an extinct sea mammal, built a bit like a hippo; about 2 m long. drawn in cm"""
    an(c,x,g,s,f);b=.8*sin(t*1.9)
    def leg(q,ph,k):u=sin(wk+ph)*7 if wk else 0;l=max(0,cos(wk+ph))*5 if wk else 0;c.drawPath(tube([(q,-40),(q+u*.5-3,-20),(q+u,-5-l)],[17,13,12],14),pt(dk(h,k)));c.drawPath(ell(q+u+5,-4-l,17,5.5),pt(dk(h,k+.1)))
    leg(-52,2.4,.26);leg(44,5.2,.26);fill(c,smooth([(-92,-44+b),(-88,-78+b),(-50,-96+b),(0,-94+b),(46,-92+b),(78,-78+b),(80,-44+b),(40,-24),(-20,-22),(-70,-26)],90),h,12,.24);leg(-58,0,0);leg(40,3.1,0);c.drawPath(tube([(-90,-70+b),(-100,-58+b),(-98,-48+b)],[5,4,2],8),pt(dk(h,.1)))
    c.save();c.translate(78,-66+b);c.rotate(3*sin(t*1.1));fill(c,smooth([(-20,-18),(8,-28),(36,-22),(70,-14),(92,-10),(96,6),(84,17),(46,18),(6,22),(-20,14)],70),h,8,.22);[c.drawPath(poly(spline([(84,10+q),(104,6+q),(116,-1+q)],8),False),ln('F2EAD6',5)) for q in(0,6)];c.drawPath(ell(6,-27,6,5),pt(dk(h,.2)));eye_(c,30,-13,3,bk_(t));c.drawPath(ell(90,-6,3,2),pt('3A3230'));c.restore();c.restore()
def strata(c,t,cam=0.,hl=None,k=1.):
    """a cliff in which the layers can be seen. hl = number of the layer that lights up"""
    sky(c,[(0,'9CC8E0'),(230,'D0E4E6')]);clouds(c,t,10,90,n=4,s0=130);L=['C9A06E','B5845A','D9BC8A','A8704E','C9A878','8E6450','B58E6A'];top=250
    for i,h in enumerate(L):
        y=top+i*104;P_=[(x,y+14*sin(x*.005+i*.8)+6*sin(x*.017+i)) for x in range(-20,1980,40)];c.drawPath(poly(P_+[(1980,1200),(-20,1200)]),pt(h))
        g=np.random.default_rng(i);[c.drawPath(ell(g.uniform(0,1920),y+g.uniform(34,96),g.uniform(6,22),4),pt(dk(h,.14))) for _ in range(20)]
        if hl==i and k>0:Q_=P_+[(x,y+104+14*sin(x*.005+(i+1)*.8)+6*sin(x*.017+i+1)) for x in range(1960,-60,-40)];c.drawPath(poly(Q_),pt(YE,.42*k));c.drawPath(poly(P_,False),ln(YE,9,k))
MATS=cl('4E6E9A','2E3A56','2B1D2E','F0C9A0',man=False);PYEN=cl('7A8A5A','4A4450','5A4030','F0BFA0',bd='5A4030');GEOL=cl('C9A05E','5E5240','8A6A44','E9B592',hk='slouch',hat='8A6E4A',band='4E3E2E')
# ---------------------------------------------------------------- 8 the village
def village(c,t,n=1.,lights=True):
    f=lambda a:mixc(a,'141C3E',n*.72);sky(c,[(0,f('7FB0D2')),(260,f('A9CCDC')),(560,f('E6E6D2'))]);n>.5 and stars(c,t,110)
    wavy(c,640,f('7E9E74'),34,.0026,.5);wavy(c,720,f('6E9068'),18,.004,1.8)
    for i,x in enumerate((60,330,620,1210,1500,1760)):
        w,h=210,150+(i%3)*26;g=850;rect(c,x,g-h,w,h,f(('D9C6A0','CDB48A','E0D0AE')[i%3]));c.drawPath(poly([(x-16,g-h),(x+w/2,g-h-96),(x+w+16,g-h)]),pt(f('7A5E54')));rect(c,x+w*.7,g-h-100,24,60,f('8A6A5A'));[rr(c,x+30+q*96,g-h+44,52,52,4,pt(('FFD98A' if (i+q)%3 else f('5E6A86')) if n>.5 and lights else '8FB0C4')) for q in(0,1)]
    rect(c,-20,846,1960,300,f('7E9A62'))
def driveway(c,t,n=0.):
    """the front of a house with a drive"""
    sky(c,[(0,'A9CCDE'),(250,'CFE0E2'),(470,'F2EAD2')]);clouds(c,t,9,90,n=5,s0=130);[(c.drawCircle(x,560,86,pt(('6E9A5E','7FA868')[i%2])),rect(c,x-9,600,18,120,'6E5644')) for i,x in enumerate((40,190,1240,1420,1600,1790,1900))]
    rect(c,320,210,800,620,'DCC9A4');c.drawPath(poly([(280,220),(460,60),(980,60),(1160,220)]),pt('7A5E54'));[window_(c,x,y,150,150,lambda c,x=x,y=y:rect(c,x,y,150,150,'8FB0C4'),'F6F1E2') for x,y in((400,300),(890,300),(400,560))];rect(c,-20,820,1960,300,'8FAE6E');c.drawPath(poly([(640,822),(1060,822),(1560,1100),(420,1100)]),pt('8E8A88'));g=np.random.default_rng(8);[c.drawPath(ell(g.uniform(560,1340),g.uniform(850,1075),5,2.5),pt('7A7676')) for _ in range(60)]
    rect(c,770,500,160,322,'F6F1E2');rect(c,784,514,132,308,'3E5E7E');c.drawCircle(896,680,7,pt('E0C06A'))
def blackdust(c,x,y,s,k=1.,seed=3):
    G(c,x,y,s);g=np.random.default_rng(seed);c.drawPath(smooth([(-120,10),(-90,-10),(-30,-18),(40,-16),(100,-6),(126,10),(60,20),(-50,22)],50),pt('3A3638',.75));[fill(c,smooth([(a-r,b),(a-r*.5,b-r*.8),(a+r*.4,b-r*.9),(a+r,b-r*.1),(a+r*.4,b+r*.5),(a-r*.6,b+r*.5)],24),'2A282C',r*.25,.3) for a,b,r in((-46,-4,24),(4,-12,30),(52,0,20),(-88,6,12),(92,8,11),(20,10,13))];[c.drawCircle(g.normal(0,86),g.normal(4,14),g.uniform(2,5),pt('2A282C')) for _ in range(60)];c.restore()
def gbig(c,x,y,s,f=1,r=0.,h='BFD8EE',cf='5E7A9A'):
    """a big gloved hand from the side: thumb and fingers hold something at 0,0"""
    G(c,x,y,s,r);c.scale(f,1);fill(c,tube([(250,-980),(250,-640),(232,-310),(190,-190),(120,-130)],[92,86,78,70,66],30),cf,14,.22);fill(c,smooth([(168,-206),(64,-190),(20,-120),(36,-50),(110,-34),(190,-90),(216,-160)],50),h,14,.22)
    for P_,w in(([(100,-60),(54,-10),(14,2)],22),([(70,-90),(20,-40),(6,-8)],22),([(48,-130),(-26,-100),(-20,-22)],23)):fill(c,tube(P_,[w,w*.9,w*.72],18),h,6,.2)
    c.drawPath(tube([(168,-214),(212,-150)],[13,13],8),pt(lt(h,.4)));c.restore()
def dish17(c,x,y,s,fn=None):G(c,x,y,s);c.drawPath(ell(0,0,230,70),pt('F6F9FB'));c.drawPath(ell(0,-6,208,58),pt('DCE6EC'));fn and fn(c);c.drawPath(ell(0,0,230,70),ln('A9BCC8',8));c.restore()
FAM=[cl('8A5A7A','3E4660','6A4A32','F0BFA0',man=False),cl('5E8A9A','4A4A5E','7A6A5A','F0BFA0')];SCI=[cl('F2F5F7','4A5470','3A2A22','E0B08E',man=False),cl('F2F5F7','3E4A5E','8A8078','F0BFA0',gl=1),cl('F2F5F7','4A4A5E','2B1D2E','8A5636')]
# ---------------------------------------------------------------- 7 the chimney and the message
def parlor(c,t,n=0.):
    f=lambda a:mixc(a,'141A34',n);room(c,t,f('B9AE94'),f('B0A48A'),f('7A5638'),850,150);window_(c,180,210,290,340,lambda c:(rect(c,170,200,310,360,f('BFE0EA')),[fir(c,210+i*70,560,.5,f('5E8A6A'),0) for i in range(4)]),f('F4EBD6'))
def chimney(c,x,g,s,t,op=True):
    """a brick fireplace, 1.9 m wide, with an open flue"""
    G(c,x,g,s);rect(c,-230,-900,460,420,'A8705A');rect(c,-250,-500,500,500,'A8705A');[[rect(c,-250+((j%2)*-30)+i*62,-500+j*32,56,27,('B57C64','9E6650','B0745C')[(i*2+j)%3]) for i in range(9)] for j in range(16)];rect(c,-256,-512,522,24,'E6D3B6');rect(c,-290,-540,590,34,'F0E4CC');rect(c,250,-520,60,520,'B9AE94',0);c.drawPath(smooth([(-160,0),(-160,-250),(-110,-330),(0,-350),(110,-330),(160,-250),(160,0)],60) ,pt('2A2226'));rect(c,-160,-60,320,60,'2A2226');rect(c,-270,-10,540,24,'8A8480');c.restore()
def soot(c,x,g,s,bones=True):
    G(c,x,g,s);c.drawPath(smooth([(-130,0),(-90,-22),(-20,-34),(60,-26),(130,0)],40),pt('4A4248'))
    if bones:[c.drawPath(tube([(a,b),((a+p)/2,(b+q)/2-2),(p,q)],[3.4,2.2,3.4],10),pt('D9D0BE')) for a,b,p,q in((-60,-14,-26,-24),(-20,-18,14,-14),(24,-20,50,-12),(-40,-30,-16,-34),(6,-30,34,-34))]
    c.restore()
def capsule(c,x,y,s,r=0.,op=0.):
    """a small red capsule with a cap. units: 100 = 1 cm, about 3 cm long"""
    G(c,x,y,s,r);rr(c,-150,-42,230,84,36,pt('C8342E'));rr(c,-130,-32,170,18,9,pt('E8736A'));c.save();c.translate(190*op,-30*op);c.rotate(30*op);rr(c,62,-50,96,100,26,pt('9E241F'));[c.drawLine(80+q*16,-44,80+q*16,44,ln('7E1A16',4)) for q in range(4)];c.restore();c.restore()
GRP='KVMTO RZELN AQDUH WSPIB GXOEK LNRYC TFAUM HJZWO EPQIS DBVRA NCOXT YLGEH UMKFS IWZAR OTBDP SEHNL CVQJU XRMAG KTIOY FLPWE ZDNSB AHUCR GOVMI QEXTL JPYKA RSWDN BIFZO'.split()
def sheet27(c,x,y,s,t,k=27,r=0.):
    """27 groups of five letters, made up by us"""
    G(c,x,y,s,r);rect(c,-430,-320,880,660,NV,.25);rect(c,-440,-330,880,660,'F3E8CC');[rect(c,-440,-330+i*94,880,3,'D9CBA6') for i in range(1,7)];text(c,'MESSAGE',0,-262,46,'6A5A4A');rect(c,-400,-244,800,4,'6A5A4A')
    for i in range(min(27,int(k))):q,w=i%5,i//5;text(c,GRP[i],-328+q*164,-168+w*82,56,'33406E')
    c.restore()
def pigeon(c,x,y,s,t,f=1,caps=True):
    """flies to the right; drawn in cm, about 33 cm long"""
    an(c,x,y,s,f);w=sin(t*9.);h='8A93A8'
    c.drawPath(smooth([(2,-2),(-10,-8-26*w),(-22,-10-40*w),(-26,-6-36*w),(-14,2)],30),pt(dk(h,.25)));c.drawPath(poly([(-14,-3),(-32,-5),(-33,3),(-14,4)]),pt(dk(h,.3)));fill(c,smooth([(-18,0),(-8,-7),(6,-8),(14,-9),(18,-4),(10,5),(-6,7)],50),h,2,.24);c.drawPath(smooth([(8,-8),(14,-10),(16,-4),(10,0)],20),pt('5E8A7A'));fill(c,ell(17,-10,4.6,4.2),'6E7890',1,.2);c.drawPath(poly([(20.6,-10.6),(25.4,-8.8),(20.6,-7.8)]),pt('D9B27A'));eye_(c,18.4,-10.8,.8,0,'D9663E')
    c.drawPath(smooth([(6,-4),(-4,-10-30*w),(-16,-12-46*w),(-20,-6-42*w),(-8,2)],30),pt(lt(h,.12)));c.drawLine(-2,6,-10,10,ln('C8786A',1.6))
    if caps:c.save();c.translate(-8,9.4);c.rotate(25);rr(c,-3.4,-1.4,6.8,2.8,1.2,pt('D8342E'));c.restore()
    c.restore()
def books(c,x,y,w,n,gap=None,seed=2,h0=150):
    """books on a shelf; gap = number of the missing one"""
    g=np.random.default_rng(seed);a=x
    for i in range(n):
        bw=w/n;h=h0+g.uniform(-26,14);k=('8A3E3A','3E5E8A','4E7A5A','B5853E','6A4A7A')[int(g.integers(5))]
        if i!=gap:rect(c,a+2,y-h,bw-4,h,k);rect(c,a+2,y-h+18,bw-4,7,lt(k,.35));rect(c,a+2,y-40,bw-4,7,lt(k,.35))
        a+=bw
def gcoffice(c,t):room(c,t,'A9B4BE','A0ABB6','5E6070',860,170);rr(c,620,200,700,300,14,pt('F7F9FA'));[text(c,GRP[i],720+(i%4)*165,290+(i//4)*84,50,'5E6A86') for i in range(9)];c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(620,200,700,300),14,14),ln('7A8696',9));text(c,'LETTERS MADE UP BY US',1020,478,40,'C2382E')
DAV=cl('7A8A9A','4A4A5A','8A8078','F0BFA0',gl=1);CODE=[cl('5E6E9A','33384A','4A3226','E9B592'),cl('9A5E6E','3A3A4E','2B1D2E','8A5636',man=False),cl('6A8A7A','3E4450','8A8078','F0BFA0',gl=1)]
# ---------------------------------------------------------------- 6 the beach in Tasmania
def tasbeach(c,t,gray=.35,sand='C9BC98'):coastbr(c,t,sk=('93AEC0','BACAD0','DADCCF'),sea='4A7A8E',sand=sand,gray=gray,tide=-6);g=np.random.default_rng(12);[c.drawPath(poly(spline([(x,y),(x+4+4*sin(t*1.5+x),y-18),(x+12+7*sin(t*1.5+x),y-34)],6),False),ln('8E9A6A',5)) for x,y in zip(g.uniform(0,420,40),g.uniform(1010,1080,40))]
def mass(c,x,g,m,t=0.,k=1.):
    """a pale lump without any shape, about 6 m long, half under the sand. m = px per metre"""
    G(c,x,g,m/100.);P_=smooth([(-300,10),(-284,-50),(-220,-104),(-130,-120),(-40,-136),(70,-128),(160,-106),(240,-78),(296,-30),(304,10)],90);fill(c,P_,'CFC6BC',26,.26);c.save();c.clipPath(P_,skia.ClipOp.kIntersect,True);[c.drawPath(poly(spline([(-280+i*64,20),(-262+i*66,-50-10*(i%3)),(-236+i*62,-130)],12),False),ln('B4AAA0',5,.7)) for i in range(10)];[c.drawPath(ell(-200+i*92,-60-22*(i%2),26,11),pt('DED7CE')) for i in range(5)];c.restore();c.drawPath(smooth([(-330,14),(-250,-16),(-120,-2),(20,-18),(170,-4),(280,-20),(336,14),(200,30),(-200,30)],60),pt('C9BC98'));c.restore()
def horse(c,x,g,s,t,f=1,wk=0.,h='7A5638',rider=None):
    """1.55 m at the shoulder, drawn in cm"""
    an(c,x,g,s,f);b=1.5*abs(sin(wk)) if wk else 0
    def leg(q,ph,k):u=sin(wk+ph)*15 if wk else 0;l=max(0,cos(wk+ph))*9 if wk else 0;c.drawPath(tube([(q,-80-b),(q+u*.5+2,-42),(q+u,-5-l)],[11,6.5,4.6],14),pt(dk(h,k)));c.drawPath(ell(q+u+2,-4-l,7,4.4),pt('2E2624'))
    leg(-52,2.6,.3);leg(44,5.6,.3);c.drawPath(tube([(-74,-122-b),(-92,-96),(-88,-54+3*sin(t*2))],[5,8,3],16),pt(dk(h,.45)));fill(c,smooth([(-76,-118-b),(-40,-130-b),(0,-122-b),(40,-130-b),(64,-116-b),(62,-84-b),(20,-72-b),(-36,-72-b),(-70,-84-b)],80),h,10,.22);leg(-58,0,0);leg(50,3.1,0)
    c.save();c.translate(58,-116-b);c.rotate(3*sin(t*1.4));fill(c,smooth([(-16,18),(0,-20),(22,-50),(40,-62),(58,-46),(78,-22),(74,-12),(54,-20),(36,-26),(20,6),(6,30)],60),h,6,.22);c.drawPath(tube([(-10,-8),(8,-38),(30,-60)],[4,6,4],12),pt(dk(h,.45)));c.drawPath(poly([(32,-58),(34,-74),(42,-60)]),pt(h));eye_(c,50,-42,2.4);c.restore()
    if rider:
        j,tr,hh,sk=rider;c.drawPath(tube([(-4,-128-b),(20,-104-b),(14,-64-b)],[10,9,6],14),pt(tr));c.drawPath(ell(20,-60-b,11,5),pt('3A2A24'));fill(c,smooth([(-18,-122-b),(-16,-178-b),(0,-190-b),(16,-178-b),(14,-122-b)],40),j,5,.24);c.drawPath(tube([(2,-172-b),(22,-150-b),(40,-142-b)],[7,6,5],12),pt(dk(j,.12)));c.drawLine(40,-142-b,92,-140-b,ln('3A2A24',2.5));fill(c,ell(6,-205-b,13,15),sk,3,.2);c.drawPath(smooth([(-22,-212-b),(-8,-214-b),(-6,-230-b),(16,-230-b),(18,-214-b),(34,-210-b),(6,-207-b)],30),pt(hh))
    c.restore()
RID=[('8A5E4A','4E5670','C9AE84','D9A583'),('5E7A6A','5A4E3E','6A4E3A','E9B592')];TSC=[cl('7A8A5A','5E5240','4A3226','E9B592',hk='slouch',hat='A08A62',band='5B4A34'),cl('4E6A8A','4A4A56','8A7A6A','F0BFA0',gl=1),cl('B5763E','4A4438','3A2A22','E0B08E',hk='slouch',hat='6A5E44',band='3E3626')]
def wsil(c,x,y,s,k=0,h='4A6A82',a=1.):
    """outlines of three kinds of whale"""
    G(c,x,y,s);p=pt(h,a);B=(([(-230,8),(-120,-34),(40,-52),(170,-40),(232,-4),(190,30),(60,44),(-110,26)],[(-225,8),(-280,-34),(-262,10),(-284,44)],[(40,30),(0,96),(-26,90),(10,26)]),([(-230,4),(-120,-26),(20,-56),(190,-62),(236,-40),(238,24),(120,40),(-110,22)],[(-225,4),(-282,-32),(-262,6),(-282,40)],[(70,34),(50,70),(24,64),(40,28)]),([(-230,6),(-110,-36),(60,-46),(150,-38),(190,-12),(236,2),(186,18),(40,36),(-110,26)],[(-225,6),(-280,-30),(-262,8),(-280,40)],[(60,24),(36,66),(12,60),(30,20)]))[k]
    [c.drawPath(smooth(q,60),p) for q in B];c.drawPath(smooth([(-70,-36),(-90,-62),(-50,-44)],14),p);c.drawCircle((170,196,176)[k],(-8,0,-6)[k],4,pt('E6F0F6',a));c.restore()
def jar(c,x,y,s,lb='',fl='E3DCC6'):
    G(c,x,y,s);rr(c,-62,-170,124,170,18,pt('DCEBEF',.9));rect(c,-54,-116,108,104,fl,.8);c.drawPath(smooth([(-34,-20),(-38,-62),(-6,-84),(32,-66),(34,-24),(0,-14)],24),pt('BDB2A6'));rr(c,-68,-196,136,32,8,pt('5E6E7A'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-62,-170,124,170),18,18),ln('9AB4BE',6));c.restore()
    lb and label(c,lb,x,y+52*s,9.,36*max(1,s*.9))
# ---------------------------------------------------------------- 5 the painting, 194.6 x 259.7 cm. our own simple picture of it
def paintw(c,x,y,m,hat=0.,desk=0.,instr=1.,red=0.,dirty=0.,frame=True):
    """x = middle, y = lower edge, m = px per cm. hat/desk/red: how much of the first version you see; instr: the instruments"""
    G(c,x,y,m);frame and (rect(c,-112,-274,224,288,'8A6430'),rect(c,-106,-268,212,276,'C99A4A'));c.save();clipr(c,-97.3,-259.7,194.6,259.7);rect(c,-100,-262,200,264,'8E8476');[rect(c,-100+i*50,-262,8,224,'9A9082') for i in range(5)];rect(c,-100,-38,200,40,'6A5A4A')
    # the man sits behind the table on a chair
    sk='E6BE9C';c.drawPath(tube([(8,-50),(-12,-30),(-22,-6)],[9,7.5,6],14),pt('23222A'));c.drawPath(tube([(30,-52),(18,-28),(14,-6)],[9,7.5,6],14),pt('2C2B34'));[c.drawPath(ell(q,-4,10,4),pt('1A1920')) for q in(-27,9)];rect(c,-2,-58,44,6,'5A3E2A');rect(c,-1,-54,5,54,'5A3E2A');rect(c,37,-54,5,54,'5A3E2A')
    # table with cloth (later) or desk (first)
    if desk>0:c.saveLayerAlpha(None,int(255*min(1,desk)));rect(c,20,-96,86,9,'6E4426');rect(c,24,-88,80,26,'8A5A32');[(c.drawPath(ell(38+q*26,-75,8,6),ln('E0B45A',2.4)),c.drawCircle(38+q*26,-75,2,pt('E0B45A'))) for q in range(3)];[c.drawPath(tube([(q,-62),(q+2,-30),(q-2,0)],[4,2.8,3],10),pt('6E4426')) for q in(30,92)];c.drawLine(24,-61,104,-61,ln('E0B45A',2.4));c.restore()
    if desk<1:c.saveLayerAlpha(None,int(255*(1-desk)));c.drawPath(smooth([(18,-96),(60,-98),(108,-96),(112,-40),(110,4),(64,2),(26,3),(20,-40)],50),pt('A8323A'));[c.drawPath(poly(spline([(30+i*17,-92),(33+i*17,-50),(28+i*18,0)],12),False),ln('86242C',2.6)) for i in range(5)];c.restore()
    fill(c,smooth([(2,-56),(4,-112),(16,-134),(32,-130),(44,-108),(42,-54)],50),'2A2932',4,.2);c.drawPath(tube([(14,-122),(30,-104),(54,-100)],[7,6,4],12),pt('33323C'));c.drawPath(ell(57,-100,4,3),pt(sk));fill(c,ell(18,-146,10.5,13),sk,2,.18);c.drawPath(smooth([(8,-144),(6,-158),(18,-164),(30,-157),(29,-147),(24,-155),(12,-154)],30),pt('D9D6D0'));c.drawPath(ell(7,-141,4.6,6.5),pt('D9D6D0'));[c.drawCircle(q,-147,1.1,pt('3A2E2A')) for q in(17,24)];rect(c,52,-103,30,2.4,'F6EFDA')
    # the woman stands
    fill(c,smooth([(-44,-118),(-28,-120),(-20,-70),(-6,-4),(-40,2),(-84,0),(-62,-66)],60),'EEF0EE',7,.16);[c.drawPath(poly(spline([(-40+i*6,-108),(-46+i*10,-50),(-66+i*15,-2)],12),False),ln('CDD3D4',1.8)) for i in range(4)];fill(c,smooth([(-48,-160),(-34,-166),(-22,-158),(-20,-116),(-46,-116)],40),'F4F5F2',4,.14)
    c.drawPath(poly([(-48,-121),(-20,-121),(-19,-112),(-48,-112)]),pt(mixc('4A78B8','C23A36',red)));c.drawPath(tube([(-46,-116),(-56,-90),(-60,-56)],[3.4,4.4,5],12),pt(mixc('4A78B8','C23A36',red)));c.drawPath(tube([(-24,-154),(-6,-136),(6,-126)],[5.4,4.6,3.4],14),pt('EEF0EE'));c.drawPath(ell(9,-125,4,3),pt(sk));fill(c,ell(-34,-180,10.5,13),sk,2,.18);c.drawPath(smooth([(-26,-192),(-38,-198),(-52,-188),(-56,-168),(-54,-146),(-46,-150),(-45,-172),(-40,-186)],36),pt('B9AE9E'));[c.drawCircle(q,-181,1.1,pt('3A2E2A')) for q in(-35,-28)];c.drawPath(poly(spline([(-34,-173),(-31,-172),(-28,-173.4)],6),False),ln('B5584A',1.4))
    if hat>0:c.saveLayerAlpha(None,int(255*min(1,hat)));fill(c,smooth([(-66,-194),(-50,-206),(-30,-212),(-6,-202),(4,-190),(-20,-190),(-44,-188)],40),'3A2E38',3,.2);[c.drawPath(smooth([(-44+q*9,-205),(-56+q*12,-226),(-46+q*16,-240),(-36+q*14,-226)],20),pt(k)) for q,k in((0,'F0EAE0'),(1,'D9566A'),(2,'F0EAE0'))];c.drawPath(tube([(-60,-196),(-34,-202),(-8,-196)],[2.5,3,2.5],12),pt('C23A36'));c.restore()
    if instr>0:
        c.saveLayerAlpha(None,int(255*min(1,instr)));g='DCEFF4';c.drawPath(ell(72,-112,11,11),pt(g,.75));rect(c,69,-140,6,20,g,.75);c.drawPath(ell(72,-112,11,11),ln('F6FCFF',1.6));rect(c,90,-150,5,52,'D9B45A');rect(c,91.5,-146,2,40,'F4F8FA');c.drawPath(ell(40,-103,5,6),pt(g,.8));c.drawPath(ell(-4,-14,15,14),pt(g,.7));c.drawPath(ell(-4,-14,15,14),ln('F6FCFF',1.6));rect(c,-8,-36,8,12,'D9B45A');c.restore()
    dirty>0 and rect(c,-100,-262,200,264,'B58A3A',.34*dirty);c.restore();c.restore()
def museum(c,t,n=0.):
    f=lambda a:mixc(a,'10162E',n);room(c,t,f('8A4A4E'),f('84464A'),f('8A6844'),880,240)
def swab(c,h1,h2):c.save();c.translate(float(h1[0])+8,float(h1[1]));c.rotate(-20);c.drawLine(-14,0,34,0,ln('D9B27A',4));c.drawPath(ell(38,0,8,5),pt('FFFFFF'));c.restore()
CONS=cl('E9EDF1','4A5470','B9AEA0','F0BFA0',man=False,gl=1);TEAM5=[CONS,cl('5E7A9A','33384A','2B1D2E','8A5636'),cl('9A7A4E','3E3A4A','5A4030','F0BFA0',man=False)];VIS5=[cl('D9A04A','3E4A66','4A3226','E9B592'),cl('6E8A6A','4A4450','2B1D2E','8A5636',man=False)]
# ---------------------------------------------------------------- 4 the eight cans
def hillcal(c,t,n=0.):
    f=lambda a:mixc(a,'141A3C',n*.72);sky(c,[(0,f('8FC0DC')),(240,f('C2DCE2')),(460,f('F4E8CC'))]);n>.5 and stars(c,t,90);n<.5 and clouds(c,t,9,100,n=5,s0=140);wavy(c,520,f('A9A86E'),40,.0026,.4);wavy(c,620,f('C2AE6A'),30,.0034,1.9);[oak(c,x,y,s,t,n) for x,y,s in((250,640,.62),(1640,660,.7),(1180,600,.42))];wavy(c,800,f('D2B874'),14,.004,.9);g=np.random.default_rng(8);[c.drawPath(poly(spline([(x,y),(x+4+4*sin(t*1.5+x*.01),y-16),(x+11+7*sin(t*1.5+x*.01),y-30)],6),False),ln(f('B0944E'),4)) for x,y in zip(g.uniform(0,1920,90),g.uniform(840,1080,90))]
def oak(c,x,y,s,t,n=0.):
    f=lambda a:mixc(a,'141A3C',n*.72);G(c,x,y,s);c.drawPath(tube([(0,20),(-6,-90),(10,-190)],[26,20,16],14),pt(f('5E4A3A')));c.drawPath(tube([(-2,-110),(-60,-180)],[12,8],10),pt(f('5E4A3A')));[c.drawCircle(a+3*sin(t*.9+a),b,r,pt(f(h))) for a,b,r,h in((-90,-220,80,'5E7E4A'),(80,-230,92,'547446'),(0,-300,100,'6A8C52'),(-30,-210,76,'64864E'))];c.restore()
def can(c,x,y,s,r=0.,k=1.,open_=False,h='8E5A3E'):
    """an old rusty can, about 16 cm tall. units: 100 = 10 cm; x,y = middle of its foot"""
    G(c,x,y,s,r);rect(c,-58,-160,116,160,h);rect(c,-58,-160,26,160,lt(h,.16));rect(c,30,-160,28,160,dk(h,.18));c.drawPath(ell(0,0,58,13),pt(dk(h,.2)));[c.drawPath(poly(spline([(-58,q),(0,q+10),(58,q)],10),False),ln(dk(h,.28),5)) for q in(-118,-40)];[c.drawPath(ell(a,b,10,7),pt('5E3A2A',.8)) for a,b in((-30,-90),(20,-66),(38,-100),(-12,-20))];c.drawPath(ell(0,-160,58,14),pt('4A3026' if open_ else dk(h,.1)));open_ and [c.drawPath(ell(q,-162+abs(q)*.1,13,6),pt('E8C04A')) for q in(-34,-12,12,34,0)];c.drawPath(ell(0,-160,58,14),ln(dk(h,.3),5));c.restore()
def coin(c,x,y,r,t=0.,yr='',dull=0.,tilt=1.):
    h=mixc('E9BE48','8E7A4E',dull);G(c,x,y,1.);c.scale(1,tilt);c.drawCircle(0,0,r,pt(dk(h,.22)));c.drawCircle(0,-r*.03,r*.93,pt(h));c.drawCircle(0,-r*.03,r*.78,ln(dk(h,.16),max(2,r*.04)));[c.drawCircle(r*.86*cos(q*pi/14),-r*.03+r*.86*sin(q*pi/14),max(1.,r*.022),pt(dk(h,.25))) for q in range(28)]
    if yr:text(c,yr,0,r*.20,r*.56,dk(h,.5))
    else:c.drawPath(star(0,-r*.03,r*.44),pt(dk(h,.14)))
    c.restore()
def star(x,y,r):return poly([(x+(r if i%2==0 else r*.42)*sin(i*pi/5),y-(r if i%2==0 else r*.42)*cos(i*pi/5)) for i in range(10)])
COUP=[cl('C9764A','4A5470','8A7A6A','F0BFA0',hk='slouch',hat='B59A6A',band='6A4E34'),cl('5E8A7A','4E4A5E','B59A7A','E9B592',man=False)]
# ---------------------------------------------------------------- 3 the roof
def house3(c,t,hole=True,cut=True,lamp=True):
    """a house of one floor, cut open. floor at y 900; the ceiling at 380; the roof above"""
    sky(c,[(0,'7FC0E4'),(240,'B5DCEA'),(470,'E6EEE2')]);clouds(c,t,10,90,n=5,s0=130);[palm(c,x,930,.9,t) for x in(110,1830)];rect(c,-20,900,1960,300,'8FB06A');c.drawPath(poly([(230,392),(960,150),(1690,392)]),pt('B5705A'));[c.drawLine(960+q*.5,160+abs(q)*.17,960+q,385,ln('9A5A48',6)) for q in range(-640,700,106)];rect(c,300,380,1320,540,'EADFC6');[rect(c,300+i*120,404,60,496,'E2D5B8') for i in range(11)];rect(c,300,380,1320,26,'FFFFFF');rect(c,300,900,1320,30,'B08A62');rect(c,286,380,18,550,'C9B896');rect(c,1616,380,18,550,'C9B896')
    if hole:c.drawPath(poly([(1010,160),(1060,176),(1040,214),(1016,200)]),pt('7FC0E4'));c.drawPath(poly([(1000,378),(1050,378),(1044,408),(1030,402),(1018,410)]),pt('5E4A44'));c.drawPath(poly([(1006,898),(1052,898),(1046,922),(1014,922)]),pt('4A3A30'))
def palm(c,x,y,s,t):
    G(c,x,y,s);c.drawPath(tube([(0,0),(14,-180),(-4,-380)],[17,13,10],16),pt('9A7A56'));[c.drawPath(smooth([(-4,-380),(-4+110*cos(q)*.6,-420+60*sin(q)-20),(-4+190*cos(q),-370+110*sin(q)+8*sin(t*1.3+q)),(-4+90*cos(q),-378+70*sin(q))],22),pt(h)) for q,h in((-.5,'4E8A56'),(.1,'5E9A62'),(.7,'4E8A56'),(2.4,'4E8A56'),(3.,'5E9A62'),(3.6,'4E8A56'))];c.restore()
def piece(c,x,y,s,r=0.,burn=1.):
    """a small metal cylinder, 10 cm tall, 4 cm wide. units 100 = 10 cm... drawn at 40 x 100"""
    G(c,x,y,s,r);rect(c,-20,-50,40,100,'A9B2BE');rect(c,-20,-50,10,100,'CBD3DC');rect(c,10,-50,10,100,'7E8896');c.drawPath(ell(0,50,20,6),pt('7E8896'));c.drawPath(ell(0,-50,20,6),pt('C2CAD4'));[c.drawLine(-20,q,20,q,ln('6E7886',2.2)) for q in(-32,30)]
    if burn:c.drawPath(smooth([(-20,8),(-8,-6),(6,4),(20,-10),(20,50),(0,56),(-20,50)],24),pt('3A3640',.72*burn));c.drawPath(ell(6,-24,7,5),pt('5E5A66',.7*burn))
    c.restore()
def station(c,x,y,s,r=0.):
    """the space station, small and simple, complete"""
    G(c,x,y,s,r);rect(c,-300,-7,600,14,'C9D2E0');[[rect(c,q-26,w,52,112,'3E5A9A'),[c.drawLine(q-26,w+j*19,q+26,w+j*19,ln('6E8AC4',2)) for j in range(6)],c.drawLine(q,w,q,w+112,ln('E0C27A',3))] for q in(-270,-205,205,270) for w in(-126,14)];[rr(c,a,b,w,h,12,pt(k)) for a,b,w,h,k in((-60,-26,120,52,'E6EBF2'),(-22,-90,44,180,'D3DAE6'),(40,-20,70,40,'C9D2E0'),(-118,-18,64,36,'D9E0EA'))];[rect(c,q,-60,26,120,'F4F6FA') for q in(-150,124)];c.restore()
def pallet(c,x,y,s,r=0.,n=9):
    """a pallet with used batteries, seen from the side; 200 wide"""
    G(c,x,y,s,r);rect(c,-110,10,220,16,'8E9AAE');[rect(c,q,26,14,16,'6E7A90') for q in(-100,-7,86)];[rr(c,-104+i*23.5,-34,20,44,4,pt(('C9B45E','B5A04E')[i%2])) for i in range(n)];rect(c,-110,-10,220,6,'5E6A80');c.restore()
def spacebg(c,t,ey=930):
    c.drawPaint(pt('0A1026'));stars(c,t,120);G(c,960,ey+1500,1.);c.drawCircle(0,0,1560,pt('5E9AD8',.25));c.drawCircle(0,0,1520,pt('2E6EA8'));[c.drawPath(smooth([(a-b,-d),(a-b*.4,-d-30),(a+b*.5,-d-24),(a+b,-d+6),(a+b*.3,-d+44),(a-b*.6,-d+36)],40),pt('5E9A6A')) for a,b,d in((-640,210,1260),(-60,260,1400),(560,220,1290))];[c.drawPath(ell(a+14*sin(t*.2+a),-d,w,13),pt('FFFFFF',.55)) for a,d,w in((-420,1400,150),(240,1440,180),(760,1260,120))];c.restore()
FL=[cl('E0784A','3E4A66','6A4A32','F0BFA0',man=False),cl('4E8AA0','4A4A5E','3A2A22','E0B08E')];ENG=[cl('5E78A8','33384A','4A3226','E9B592',gl=1),cl('E9EDF1','3E4A5E','2B1D2E','8A5636',man=False)]
# ---------------------------------------------------------------- 2 the tunnel
def wood2(c,t,snow=1.,y=800):
    sky(c,[(0,'A9B9C9'),(240,'C6D0D8'),(470,'E0E2DE')]);wavy(c,600,'B5BFC6',20,.004,.3);g=np.random.default_rng(14)
    for i in range(17):x=-20+i*122+g.uniform(-26,26);w=g.uniform(14,26);h=g.uniform(470,640);b=690+g.uniform(0,90);c.drawPath(tube([(x,b),(x+g.uniform(-14,14),b-h*.5),(x+g.uniform(-24,24),b-h)],[w,w*.7,w*.3],12),pt(mixc('5E5048','A9B2B8',.25*(i%3))));[c.drawPath(tube([(x,b-h*q),(x+d*70,b-h*q-70)],[w*.32,w*.1],8),pt(mixc('5E5048','A9B2B8',.25*(i%3)))) for q,d in((.5,1),(.66,-1),(.8,1))]
    wavy(c,y-60,'E6EBEC',16,.005,1.2);wavy(c,y,'F4F6F5',10,.006,.2)
def hole2(c,x,y,s,lid=0.):
    """a neat square opening in the ground with a wooden edge and a ladder"""
    G(c,x,y,s);c.drawPath(poly([(-150,-34),(150,-34),(196,44),(-196,44)]),pt('8A6A48'));c.drawPath(poly([(-126,-22),(126,-22),(162,30),(-162,30)]),pt('1E1A20'));[c.drawLine(q,-50,q*1.12,30,ln('B08A5E',9)) for q in(-40,40)];c.drawLine(-42,-34,42,-34,ln('B08A5E',8));c.drawLine(-44,0,44,0,ln('B08A5E',8));c.restore()
def cham2(c,t,lit=1.,x0=300,x1=1620):
    """the chamber cut open: about 10 m long and 1.9 m high, so 132 px per metre; no furniture, no tools"""
    c.drawPaint(pt('6E5644'));g=np.random.default_rng(21);rect(c,-20,-20,1960,300,'C6D0D8');wavy(c,262,'F4F6F5',7,.007,.4);rect(c,-20,286,1960,900,'6E5644');[fill(c,ell(g.uniform(0,1920),g.uniform(330,1080),g.uniform(8,26),g.uniform(6,16)),('7E6450','5E4838','8A7260')[i%3],3,.2) for i in range(90)];h=1.9*132;y1=860;y0=y1-h;rect(c,x0,y0,x1-x0,h,mixc('3A2E2A','C9A878',.55*lit));[rect(c,x0+i*66,y0,30,h,mixc('2E2422','B5946A',.5*lit)) for i in range(20)];rect(c,x0-10,y1,x1-x0+20,20,'4E3A2E');rect(c,x0-10,y0-16,x1-x0+20,18,'8A6A48');[rect(c,x0+i*264-8,y0-4,16,h+4,'8A6A48') for i in range(6)];rect(c,x0+20,262,150,y0-250,mixc('2E2422','B5946A',.35*lit));[c.drawLine(q,250,q,y1,ln('B08A5E',8)) for q in(x0+66,x0+124)];[c.drawLine(x0+66,290+i*46,x0+124,290+i*46,ln('B08A5E',7)) for i in range(13)]
    if lit>0:[(c.drawCircle(x,y0+26,11,pt('FFF3C8')),glow(c,x,y0+40,190,'FFE2A0',.38*lit)) for x in(x0+430,x0+800,x0+1170)]
OFF=[cl('2E3E66','23304E','4A3226','E9B592',hk='cap',hat='23304E',band='C9A24B'),cl('2E3E66','23304E','2B1D2E','8A5636',hk='cap',hat='23304E',band='C9A24B')];DIG=[cl('B5603E','3E4A5E','4A3226','E9B592',hk='cap',hat='E8C04A',band='C99A2E'),cl('5E8A5A','4A4450','2B1D2E','C99066',hk='cap',hat='E8C04A',band='C99A2E')]

def o10(c):phone(c,18,-30,.56,-5)
def o9(c):tooth(c,0,-66,.28,-4)
def o8(c):blackdust(c,0,-52,.46)
def o7(c):capsule(c,0,-66,.52,-14)
def o6(c):mass(c,0,-30,27)
def o5(c):paintw(c,0,2,.60)
def o4(c):can(c,0,-4,.86,0,open_=True)
def o3(c):piece(c,0,-70,1.15,8)
def o2(c):hole2(c,0,-50,.46)
def o1(c):orb(c,0,-60,.72)
h16.OBJ=[o10,o9,o8,o7,o6,o5,o4,o3,o2,o1]
GUN='8E9BB6'
