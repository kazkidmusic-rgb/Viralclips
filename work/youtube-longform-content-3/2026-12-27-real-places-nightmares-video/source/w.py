"""worlds and helpers for the ten unsettling places"""
from base import *
from kit import P,crack,flat,frost
_MN={}
def ex(c,key,t,x,w=None,g=930,s=1.,f=1,D=14,cam=0.,shade=True,hold=None,pose=None,ref=False,**k):
    """the explorer (or a visitor): simulated once per scene, then drawn at time t"""
    if key not in _MN:
        for q in [q for q in _MN if q[0]!=key[0]]:del _MN[q]
        _MN[key]=Man(x,walk(*w) if w else (lambda t:snap(90)),g if callable(g) else flat(g),s,f,pose=pose or P(bl=(1.3,4.1,7.7)),**k).run(D)
    m=_MN[key];F=m.F[min(max(0,int(round(t*24))),len(m.F)-1)];X=m.wx(F['X']);c.save();c.translate(-cam,0)
    if shade:sh(c,X,m.g(X)+5,78*s)
    man.draw(c,F,m,hold=hold);c.restore();return X
VIS=[dict(jac='4C9A66',jac2='3F8456',tro='5B4A6E',hair='2B1D2E',skin='B87A52',nopack=1),dict(jac='E77C8A',jac2='D9583E',tro='3A4A7A',hair='7A4A32',skin='F0BFA0',nopack=1),dict(jac='8E9BC4',jac2='6E7BA8',tro='4A3B34',hair='D9A24B',skin='F2C9A8',nopack=1),dict(jac='E8A23E',jac2='C98430',tro='2E5E6E',hair='2B1D2E',skin='8A5636',nopack=1)]
def pj(x,y,z,cx=960.,cy=520.,f=900.):z=max(z,.12);return(cx+x*f/z,cy+y*f/z)
def qd(c,Q_,h,a=1.,**k):c.drawPath(poly([pj(*p,**k) for p in Q_]),pt(h,a))
fog=lambda h,z,far='1A2036',d=16.:mixc(h,far,min(1,max(0,z/d)))
rr=lambda c,x,y,w,h,r,p:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(float(x),float(y),float(w),float(h)),r,r),p)
def stripes(c,a,b,t):c.drawPaint(pt(a));[c.drawPath(poly([(j*190+t*26,-20),(j*190+80+t*26,-20),(j*190-420+t*26,1100),(j*190-500+t*26,1100)]),pt(b)) for j in range(-3,16)]
def echo(c,x,y,q,R=260,h='FFFFFF',w=9,n=3,arc=None):
    """sound rings; q runs 0..1"""
    for j in range(n):
        u=q-.16*j
        if 0<u<1:c.drawPath(ell(x,y,R*u,R*u*.8),ln(h,w*(1-u)+1.5,.75*(1-u)))
def sign(c,x,y,L,sz=64,bg='F4EBD3',h=NV,post=None,k=1.):
    """a board with lines of text; (x,y) = centre"""
    if k<=0:return
    w=max(font(sz).measureText(s) for s in L)+70;H_=len(L)*sz*1.12+44;c.save();c.translate(x,y);c.scale(k,k)
    if post:[rect(c,q*w*.32-11,0,22,post,'6B4A34') for q in(-1,1)]
    rr(c,-w/2+7,-H_/2+9,w,H_,14,pt('1B1A3A',.28));rr(c,-w/2,-H_/2,w,H_,14,pt(bg));rr(c,-w/2+10,-H_/2+10,w-20,H_-20,8,ln(h,4,.6));[text(c,s,0,-H_/2+22+sz*(.86+1.12*i),sz,h) for i,s in enumerate(L)];c.restore()
def beam(c,x,y,a,L=1500,w=.30,h='FFF1B8',k=1.):
    for q,al in((1.,.16),(.66,.18),(.34,.22)):c.drawPath(poly([(x,y),(x+cos(a-w*q)*L,y+sin(a-w*q)*L),(x+cos(a+w*q)*L,y+sin(a+w*q)*L)]),pt(h,al*k))
def hold_(c,P_):c.drawPath(P_,pt('000000'))
def ridge(c,cam,par,y,amp,seed,h,snow=None,fr=1.,st=130):
    """jagged mountains"""
    g=np.random.default_rng(seed);n=40;X=np.arange(n)*st-600;Y=y-amp*(g.uniform(.25,1,n)*(.55+.45*(np.arange(n)%2)));x=X-cam*par;P=np.stack([x,Y],1);c.drawPath(poly(np.concatenate([P,[[x[-1],H+300],[x[0],H+300]]])),pt(h))
    for i in range(1,n-1):
        if Y[i]<Y[i-1] and Y[i]<Y[i+1]:
            a,b,d=P[i-1],P[i],P[i+1];c.drawPath(poly([b,lerp(b,d,1.),(lerp(b,d,.5)[0]-20,lerp(b,d,1.)[1]+30),(b[0]-6,b[1]+amp*.5)]),pt(dk(h,.12)))
            if snow:l1=lerp(b,a,.42);r1=lerp(b,d,.42);c.drawPath(poly([b,l1,(lerp(l1,r1,.3)[0],l1[1]-amp*.10),(b[0],l1[1]+amp*.05),(lerp(l1,r1,.72)[0],r1[1]-amp*.08),r1]),pt(snow))
def pine(c,x,y,s,h,t=0.):
    sw=2*sin(t*1.3+x);rect(c,x-5*s,y-16*s,10*s,20*s,dk(h,.5))
    for i in range(4):w=(46-9*i)*s;yy=y-12*s-i*27*s;c.drawPath(poly([(x-w,yy),(x+w,yy),(x+sw*i*.4,yy-50*s)]),pt(h if i%2 else dk(h,.10)))
def water(c,y,t,a,b,n=6,H_=700):
    for i in range(n):x=np.arange(-40,W+81,40.);Y=y+i*i*13+i*22+(3+i*2.2)*np.sin(x*.011/(1+.2*i)+t*(1.1+.1*i)+i*2);c.drawPath(poly(np.concatenate([np.stack([x,Y],1),[[W+80,H+H_],[-40,H+H_]]])),pt(mixc(a,b,i/(n-1))))
    g=np.random.default_rng(5)
    for i in range(34):u=g.uniform();yy=y+20+u*u*440;xx=(g.uniform(0,2000)+t*(10+30*u))%2000-40;l=14+60*u;c.drawPath(tube([[xx-l,yy],[xx,yy-2],[xx+l,yy]],[.5,1.4+2*u,.5]),pt('FFFFFF',.35))
def gull(c,x,y,s,t):
    f=sin(t*5.)*18;c.drawPath(poly(spline([(x-60*s,y-(10+f)*s),(x-26*s,y-22*s),(x,y),(x+26*s,y-22*s),(x+60*s,y-(10+f)*s)],24),False),ln('FFFFFF',9*s));
# ------------------------------------------------------------ Alcatraz
def alca(c,x,y,s,t,h='6E7286',lit=0.):
    """the island: rock, cell house, lighthouse and water tower"""
    at(c,x,y,s);b='C9BFAE'
    fill(c,smooth([(-560,10),(-500,-50),(-390,-92),(-210,-118),(60,-122),(290,-104),(430,-60),(545,10),(300,34),(-300,34)],90),h,18,.2);g=np.random.default_rng(3)
    for i in range(26):xx=g.uniform(-470,450);yy=-20-60*max(0,1-abs(xx)/520)*g.uniform(.2,1);c.drawCircle(xx,yy,g.uniform(12,26),pt(mixc('5E7A58','4E6A50',g.uniform())))
    fill(c,poly([(-250,-215),(210,-215),(210,-108),(-250,-108)]),b,12,.14);rect(c,-262,-226,484,16,lt(b,.3));[rect(c,-232+i*37,-190+44*j,20,28,'4A5270' if not lit or (i*3+j)%4 else 'FFD98A') for i in range(12) for j in range(2)]
    fill(c,poly([(250,-160),(380,-160),(380,-92),(250,-92)]),dk(b,.1),8,.14);[rect(c,262+i*29,-140,16,22,'4A5270') for i in range(4)]
    c.drawPath(tube([[-312,-104],[-312,-300]],[15,10]),pt('F1E9DA'));rect(c,-328,-318,32,24,'4A5270');c.drawPath(poly([(-332,-318),(-292,-318),(-312,-342)]),pt('C8445A'));lp=.5+.5*sin(t*2.);c.drawCircle(-312,-306,9+3*lp,pt('FFF1B8'))
    [c.drawPath(tube([[430+q*30,-60],[430+q*17,-190]],3.5),pt('5B6078')) for q in(-1,1)];rr(c,402,-240,56,54,10,pt('D9CDB8'));c.drawPath(poly([(398,-240),(462,-240),(430,-262)]),pt('8A8FA6'));c.restore()
def cells(c,dz,t,dark=0.,op=None,cx=960.,cy=520.,sun=0.,far='10152A'):
    """corridor with three floors of barred doors on both sides, one-point perspective. op(k,side)=how far a door has slid open"""
    K=dict(cx=cx,cy=cy);N=15;F=lambda h,z:fog(mixc(h,'0B1026',dark),z,far,20.);w,f,top=2.0,1.55,-3.3;S=2.0
    c.drawPaint(pt(mixc('242B46','070A18',dark)));Z=[i*S-(dz%S)+.35 for i in range(N)][::-1];k0=int(dz//S)
    for z in Z:
        z0,z1=max(.2,z),z+S
        if z1<.25:continue
        qd(c,[(-w,f,z0),(w,f,z0),(w,f,z1),(-w,f,z1)],F('A9A08F',z),**K);qd(c,[(-.55,f,z0),(.55,f,z0),(.55,f,z1),(-.55,f,z1)],F('BDB4A2',z),**K)
        qd(c,[(-w,top,z0),(w,top,z0),(w,top,z1),(-w,top,z1)],F('6B7390',z),**K);qd(c,[(-1.,top,z0+.5),(1.,top,z0+.5),(1.,top,z0+1.3),(-1.,top,z0+1.3)],F('DDEBF6',z*.55),**K)
        k=k0+int(round((z+(dz%S)-.35)/S))
        for sd in(-1,1):
            x=sd*w;qd(c,[(x,top,z0),(x,f,z0),(x,f,z1),(x,top,z1)],F('CFC3A4' if sd<0 else 'BFB294',z),**K)
            for fl in range(3):
                yb=f-fl*1.62;yt=yb-1.35;a,b=z+.42,z+1.62
                if b<.3:continue
                a=max(.22,a);qd(c,[(x,yb,a),(x,yt,a),(x,yt,b),(x,yb,b)],F('2A2F47',z),**K);o=op(k,sd) if op and fl==0 else 0.
                lp=b-a
                for j in range(8):
                    q=a+lp*(j+.5)/8+o*lp*.96
                    if q<z1-.05 and q>.22:th=.022;qd(c,[(x*.995,yb,q-th),(x*.995,yt,q-th),(x*.995,yt,q+th),(x*.995,yb,q+th)],F('8FA0A8' if fl or not o else 'FFCD40',z),**K)
                for yy in(yb-.55,yb-1.0):qd(c,[(x*.994,yy,a+o*lp*.96),(x*.994,yy-.05,a+o*lp*.96),(x*.994,yy-.05,min(z1,b+o*lp*.96)),(x*.994,yy,min(z1,b+o*lp*.96))],F('8FA0A8',z),**K)
                if fl:qd(c,[(x,yb+.02,z0),(x*.72,yb+.02,z0),(x*.72,yb+.02,z1),(x,yb+.02,z1)],F('7D7560',z),**K);qd(c,[(x*.72,yb+.02,z0),(x*.72,yb+.14,z0),(x*.72,yb+.14,z1),(x*.72,yb+.02,z1)],F('5E5848',z),**K);qd(c,[(x*.72,yb-.5,z0),(x*.72,yb-.46,z0),(x*.72,yb-.46,z1),(x*.72,yb-.5,z1)],F('8FA0A8',z),**K)
    z=Z[0]+S;qd(c,[(-w,top,z),(w,top,z),(w,f,z),(-w,f,z)],far if not sun else mixc(far,'FFF1C4',sun),**K);qd(c,[(-1.1,-2.4,z),(1.1,-2.4,z),(1.1,-.2,z),(-1.1,-.2,z)],mixc('6E86B4','FFF6DA',sun),**K)
def cellrow(c,cam,t,g=900,wall='CFC3A4',n=9,op=None,warm=0.):
    """the same cells seen from the front"""
    c.drawPaint(pt(wall));rect(c,-20,-20,W+40,120,dk(wall,.35));rect(c,-20,96,W+40,22,'7D7560');rect(c,-20,g,W+40,400,'A9A08F');rect(c,-20,g,W+40,14,dk('A9A08F',.25))
    for i in range(-1,n):
        x=i*430-cam
        if not -420<x<W+60:continue
        rect(c,x+40,250,300,g-250,'2A2F47');rect(c,x+40,250,300,20,'1B2036');rr(c,x+70,g-190,150,26,6,pt('5A607C'));rect(c,x+250,g-250,60,34,'8890AC');o=(op(i) if op else 0.)*300
        for j in range(9):c.drawPath(tube([[x+52+j*35+o,250],[x+52+j*35+o,g-4]],6),pt('8FA0A8'));c.drawPath(tube([[x+50+j*35+o,250],[x+50+j*35+o,g-4]],2),pt('C9D6DA'))
        for y in(420,600,g-30):rect(c,x+40+o,y,300,13,'7C8C95')
        rr(c,x+150,196,80,38,6,pt('F1E9DA'));text(c,str(101+2*i),x+190,227,34,NV)
# ------------------------------------------------------------ Kennecott
AK=[(0,'7FB4DE'),(170,'9CC8E6'),(330,'BFDDEB'),(470,'DDEBEA')]
def alaska(c,cam,t,S=AK,tone=0.):
    q=lambda h:mixc(h,'C99A6B',tone);sky(c,[(y,q(h)) for y,h in S]);clouds(c,t,cam=cam,h=q('FFFFFF'),n=4,y0=70);ridge(c,cam,.08,650,520,4,q('8FA3C4'),q('F6FAFF'));ridge(c,cam,.18,760,430,9,q('6F86AE'),q('E9F1FB'))
    band_hill(c,(cam,0),.3,800,q('6E8F6A'),50,1.,.0018);[pine(c,(i*97-cam*.34)%2130-100,812+26*sin(i*2.1),.8+.3*(i%3)/2,q(mixc('4A7358','3C6450',(i%4)/3)),t) for i in range(22)]
MB=[(0,0,300,150),(40,-120,270,150),(-20,-240,250,150),(60,-352,230,140),(110,-462,190,140),(60,-560,170,125),(120,-650,130,120)]   # seven blocks of two floors, climbing the hill
def mill(c,x,y,s,t,lit=0.,h='B5483C',grow=99,old=0.,num=0.):
    at(c,x,y,s);h=mixc(h,'8E6A5E',old);R_='7B8296'
    c.drawPath(smooth([(-330,40),(-250,-120),(-150,-330),(40,-640),(250,-700),(420,-420),(620,-60),(700,40)],80),pt('7E8E72'))
    for i,(X,Y,w,hh) in list(enumerate(MB))[::-1]:
        fill(c,poly([(X-w/2,Y),(X-w/2,Y-hh),(X+w/2,Y-hh),(X+w/2,Y)]),h if i%2 else lt(h,.06),12,.2);c.drawPath(poly([(X-w/2-14,Y-hh+4),(X-w/2+20,Y-hh-46),(X+w/2-20,Y-hh-46),(X+w/2+14,Y-hh+4)]),pt(R_));c.drawPath(poly([(X-w/2-14,Y-hh+4),(X+w/2+14,Y-hh+4),(X+w/2+14,Y-hh+12),(X-w/2-14,Y-hh+12)]),pt(dk(R_,.3)))
        n=int(w//46)
        for j in range(2):
            for q in range(n):xx=X-w/2+w*(q+.5)/n;yy=Y-hh+22+j*62;rect(c,xx-13,yy-3,26,38,'F4EBDD');on=lit>(((i*5+q*3+j*7)%11)/11);rect(c,xx-9,yy+1,18,30,'FFD47A' if on else '3A3F5C')
    rect(c,-190,-62,60,62,dk(h,.1));c.drawPath(tube([[-215,-150],[-215,0]],7),pt('5B4A44'))
    for f in range(14):
        k=back(num-f)
        if k>0:X,Y,w_,hh=MB[f//2];c.save();c.translate(X-w_/2-(62 if f//2 not in(0,3,5) else 92),Y-hh+(112 if f%2==0 else 50));c.scale(k,k);c.drawCircle(0,0,27,pt(YE));text(c,str(f+1),0,13,38,NV);c.restore()
    c.restore()
def cart(c,x,y,s,t,full=1.,roll=0.):
    at(c,x,y,s);[c.drawCircle(-60+i*22+(i%2)*6,-74-14*(i%3)*full,18,pt(('4FA58C','6E8FA0','3E8F78')[i%3])) for i in range(6) if full];fill(c,poly([(-90,-78),(90,-78),(66,-20),(-66,-20)]),'6B5548',9,.25)
    for q in(-44,44):
        c.drawCircle(q,-12,19,pt('2B2A40'));[c.drawPath(tube([[q,-12],[q+cos(roll+a)*15,-12+sin(roll+a)*15]],3),pt('9AA0B8')) for a in np.arange(3)*2*pi/3]
    c.restore()
# ------------------------------------------------------------ town
def house(c,x,y,w,h,kind,hh='A8835E',lit=0,lean=0.,sg=None,door=0.):
    """old wooden building; kind 0 gable, 1 false front"""
    c.save();c.translate(x,y);c.skew(lean,0);q=[(-w/2,0),(-w/2,-h),(w/2,-h),(w/2,0)]
    if kind==0:c.drawPath(poly([(-w/2-22,-h+6),(0,-h-w*.42),(w/2+22,-h+6)]),pt('6A5F66'));c.drawPath(poly([(-w/2,-h+4),(0,-h-w*.36),(w/2,-h+4)]),pt(dk(hh,.08)))
    else:rect(c,-w/2-12,-h-w*.34,w+24,w*.36,hh);rect(c,-w/2-20,-h-w*.36,w+40,14,dk(hh,.3))
    fill(c,poly(q),hh,12,.16,extra=lambda c:[rect(c,-w/2,-h+i*24,w,3,dk(hh,.18)) for i in range(int(h/24)+1)])
    if sg and kind:text(c,sg,0,-h-w*.12,w*.17,'4A3A34')
    dw=w*.2;rect(c,-dw/2-6,-h*.52-6,dw+12,h*.52+6,'EADBC0');rect(c,-dw/2,-h*.52,dw,h*.52,'2B2436');k=cos(door);c.drawPath(poly([(-dw/2,-h*.52),(-dw/2+dw*k,-h*.52-10*sin(door)),(-dw/2+dw*k,14*sin(door)),(-dw/2,0)]),pt(dk(hh,.35)))
    for sd in(-1,1):rect(c,sd*w*.31-w*.085,-h*.72,w*.17,h*.34,'EADBC0');rect(c,sd*w*.31-w*.065,-h*.70,w*.13,h*.30,'FFD47A' if lit else '39395A');rect(c,sd*w*.31-2,-h*.70,4,h*.30,'EADBC0')
    c.restore()
TOWN=[(180,300,250,1,'A8835E','HOTEL'),(560,250,210,0,'9A7A63',None),(900,290,260,1,'B28E68','STORE'),(1270,240,200,0,'8F7566',None),(1590,300,240,1,'A67F5B','SALOON'),(1960,250,210,0,'9C7D60',None)]
def town(c,cam,t,S=None,lit=0,keep=None,door=0.,gy=800,hill_='C9A978',gr='D9BE8E',sy=0):
    sky(c,S or [(0,'8FB6D6'),(170,'B0CCDA'),(330,'D6DCCB'),(480,'F2E2B8')]);clouds(c,t,cam=cam,n=3,y0=60);band_hill(c,(cam,0),.1,640,mixc(hill_,'A9A6B8',.4),60,2.,.0015);band_hill(c,(cam,0),.2,720,hill_,44,.6,.002)
    for i,(x,w,h,k,hh,sg) in enumerate(TOWN):
        a=keep(i) if keep else 1.
        if a>0:c.save();a<1 and c.saveLayerAlpha(None,int(255*a));house(c,x-cam*.6,gy,w,h,k,hh,lit,(-.05,.03,0,.06,-.02,.04)[i],sg,door*(.6+.4*(i%2)));a<1 and c.restore();c.restore()
    ground(c,(cam,0),lambda x:gy-6+5*sin(x*.004),gr);g=np.random.default_rng(6)
    for i in range(26):
        X=(g.uniform(0,2300)-cam)%2300-120;Y=gy+g.uniform(20,250);[c.drawPath(poly(spline([(X,Y),(X+q*7,Y-20),(X+q*15+3*sin(t*2+i),Y-38)],8),False),ln('B79A5C',4)) for q in(-1,0,1)]
# ------------------------------------------------------------ playa
def stone(c,x,y,s,seed=1,h='6B5B58'):
    g=np.random.default_rng(seed);a=np.linspace(0,2*pi,9,endpoint=False);r=g.uniform(.8,1.12,9);c.drawPath(ell(x+8*s,y+10*s,70*s,20*s),pt('4A3B50',.3));fill(c,smooth(np.stack([x+np.cos(a)*62*s*r,y-26*s+np.sin(a)*40*s*r],1),50),h,13*s,.3)
CRK=None
def playa(c,t,y=470,S=None,h='E2CBA0',wet=0.,cam=0.):
    global CRK
    sky(c,S or [(0,'6FA6D8'),(150,'93BFE2'),(290,'BFD8E6'),(400,'E9E3CF')]);ridge(c,cam,.05,y+10,200,21,'8E7F9E',st=150);ridge(c,cam,.09,y+12,120,8,'A78C8E',st=110);rect(c,-20,y,W+40,900,h)
    if CRK is None:
        from scipy.spatial import Voronoi
        g=np.random.default_rng(2);p=np.array([(x+g.uniform(-.32,.32),z+g.uniform(-.32,.32)) for x in np.arange(-22,23) for z in np.arange(1,26)]);V=Voronoi(p);CRK=[(V.vertices[a],V.vertices[b]) for a,b in V.ridge_vertices if a>=0 and b>=0]
    for a,b in CRK:
        if min(a[1],b[1])<1.1 or max(a[1],b[1])>24:continue
        A,B=[(960+(q[0]-cam/420)*640/q[1]*1.,y+640/q[1]*.93) for q in(a,b)];z=(a[1]+b[1])/2;c.drawPath(poly([A,B],False),ln(mixc('B99B70',h,min(1,z/22)),max(.8,8/z)))
    if wet:c.drawRect(skia.Rect.MakeLTRB(-20,y,W+20,H+20),pt('8FC1DC',.55*wet))
def track(c,P_,w0,w1,h='B8976A'):
    P_=spline(P_,40);R_=np.linspace(w0,w1,40);c.drawPath(tube(P_,R_*1.25),pt(lt('E2CBA0',.35)));c.drawPath(tube(P_,R_),pt(h))
# ------------------------------------------------------------ USA
US=[(-124.7,48.4),(-123,49),(-95.2,49),(-94.6,48.7),(-89.6,48),(-88,47),(-84.7,46.5),(-82.5,45.3),(-83.5,43.9),(-82.4,43),(-83.1,42.1),(-79,42.8),(-76.5,43.5),(-75,45),(-71.5,45),(-70.3,46.2),(-69.2,47.4),(-67.8,47.1),(-67,44.8),(-70.2,43.6),(-70.7,42.2),(-70,41.7),(-73.8,40.7),(-74.2,39.5),(-75.5,38),(-76,36.8),(-75.6,35.3),(-77.8,34),(-80.8,32.2),(-81.4,30.6),(-80.1,27),(-80.5,25.3),(-81.7,25.9),(-82.8,28),(-84,30),(-86,30.4),(-89.4,30.2),(-90,29.1),(-93.8,29.7),(-97.1,27.8),(-97.3,25.9),(-99.3,26.6),(-101.4,29.8),(-103.1,29),(-104.8,29.8),(-106.5,31.7),(-108.2,31.3),(-111,31.3),(-114.8,32.6),(-117.1,32.5),(-118.4,33.9),(-120.6,34.6),(-122,37),(-123.8,39.3),(-124.4,40.4),(-124.1,43.5),(-124,46.2)]
AKP=[(-141,69.6),(-141,60.3),(-138,59.2),(-131,55),(-135,58.8),(-146,60.6),(-152,59),(-158,56.5),(-165,54.5),(-158,58.6),(-165,61),(-166,64.5),(-162,66.5),(-166,68.3),(-156.6,71.2)]
PIN={10:(-122.42,37.83),9:None,8:(-104.44,32.18),7:None,6:(-119.01,38.21),5:(-117.56,36.68),4:(-82.87,24.63),3:(-86.1,37.19),2:(-110.7,44.73),1:(-121.5,40.46)}
def usmap(c,t,pin=lambda n:1.,num=True,sc=26.,cx=1010,cy=500):
    m=lambda lo,la:(cx+(lo+96)*sc*.80,cy-(la-37.5)*sc*1.03);c.drawPaint(pt('8CC4DC'));[c.drawPath(poly(spline([(x,y),(x+40,y-10),(x+80,y)],8),False),ln('FFFFFF',4,.35)) for x,y in((90,200),(330,980),(1700,300),(1770,700),(60,560),(1240,985))]
    p=poly([m(*q) for q in US]);q=skia.Path(p);q.offset(12,16);c.drawPath(q,pt('4E88A6'));fill(c,p,'F0DDB0',0,0,extra=lambda c:[c.drawCircle(*m(a,b),r*sc,pt(h)) for a,b,r,h in((-112,43,5.5,'DCC79A'),(-106,38,4.6,'DCC79A'),(-119,40,3.6,'DCC79A'),(-85,37,4.,'CFD9A6'),(-75,43,4.,'CFD9A6'),(-93,46,4.,'CFD9A6'))]);c.drawPath(p,ln('FFFFFF',6))
    a=lambda lo,la:(250+(lo+152)*8.6,845-(la-62)*15.);rr(c,60,650,390,330,22,pt('A9D5E6'));c.drawPath(poly([a(*q) for q in AKP]),pt('F0DDB0'));c.drawPath(poly([a(*q) for q in AKP]),ln('FFFFFF',5));rr(c,470,800,250,180,22,pt('A9D5E6'));[fill(c,ell(*q,b=q_,ang=.4) if 0 else ell(x,y,r,r*.7,.5),'F0DDB0',0,0) for x,y,r,q,q_ in((655,930,34,(0,0),0),(604,893,16,(0,0),0),(570,876,11,(0,0),0),(535,862,10,(0,0),0),(505,850,9,(0,0),0))]
    XY={n:m(*q) if q else (a(-142.9,61.5) if n==9 else (664,934)) for n,q in PIN.items()}
    XY[4]=(XY[4][0],XY[4][1]);off={6:(34,-6),5:(24,26),10:(-34,16),1:(-10,-24)}
    for n in range(10,0,-1):
        k=pin(n)
        if k>0:
            x,y=XY[n];o=off.get(n,(0,0));x,y=x+o[0]*1.3,y+o[1]*1.3;k=back(k);yy=y-(1-min(1,k))*200;c.drawPath(smooth([(x,yy),(x-28*k,yy-46*k),(x-22*k,yy-80*k),(x,yy-90*k),(x+22*k,yy-80*k),(x+28*k,yy-46*k)],50),pt('E0453A'));c.drawCircle(x,yy-56*k,20*k,pt('FFFFFF'));num and text(c,str(n),x,yy-45*k,32*k,NV)
    return XY
