"""the cast of video 2. Every animal is drawn from joints, faces right, and gets its time from the scene."""
from land import *
import land
from sea import bubble,sheets,rays,hill,coral,fan,weed,rock,fish,specks,Bub
from man import ik
A_=lambda *p:np.array(p,float)
def at(c,x,y,s=1.,fx=1,r=0.):c.save();c.translate(float(x),float(y));c.rotate(math.degrees(r));c.scale(s*fx,s)
def limb(c,P,R,h,sd=6,n=26,k=.22):fill(c,tube(P,R,n),h,sd,k)
def eye(c,x,y,r,open_=1.,look=(0,0),iris='2A1840',lid='888888',pup=None):
    c.drawCircle(x,y,r,pt('FFFFFF'));c.save();c.clipPath(ell(x,y,r),skia.ClipOp.kIntersect,True);c.drawCircle(x+look[0]*r*.35,y+look[1]*r*.35,r*.66,pt(iris))
    if pup:c.drawPath(ell(x+look[0]*r*.35,y+look[1]*r*.35,r*pup[0],r*pup[1]),pt('120D22'))
    c.drawCircle(x+look[0]*r*.35-r*.2,y+look[1]*r*.35-r*.26,r*.2,pt('FFFFFF'))
    if open_<1:c.drawRect(skia.Rect.MakeLTRB(x-r*1.2,y-r*1.2,x+r*1.2,y-r*1.1+2.3*r*(1-open_)),pt(lid))
    c.restore()
    if open_<.08:c.drawPath(poly(spline([(x-r,y+r*.2),(x,y+r*.55),(x+r,y+r*.2)],10),False),ln('2A1840',max(2,r*.16)))
# ---------------------------------------------------------------- wood frog
def frog(c,x,y,s,t,fx=1,hop=0.,rot_=0.,ice=0.,op=1.,br=1.,h='A8713F',dn=0.):
    """hop 0 sits, 1 = legs stretched; br breathing; ice frost; dn 0..1 slumped"""
    h=mixc(h,'9FC2D6',ice*.55);dkh=mixc('5B3522','6F93AE',ice*.5);at(c,x,y,s,fx);b=5*sin(t*3.2)*br
    c.translate(0,-60*hop);c.rotate(-math.degrees(rot_));d=dn*18
    def hind(o,q):
        hp=A_(-78+o,-52);ft=A_(lerp(-70,-245,hop)+o,lerp(-4,30,hop));kn,an=ik(hp,ft,92,92,-1)
        if hop<.5:kn=A_(lerp(2,-60,hop*2)+o,lerp(-78,-40,hop*2))
        limb(c,[an,an+A_(lerp(62,-60,hop),lerp(2,16,hop))],[11,8],q,3);limb(c,[hp,(hp+kn)/2+A_(0,-8),kn],[38,34,17],q,8);limb(c,[kn,(kn+an)/2,an],[17,17,10],q,5)
        for i in range(3):p=lerp(hp,kn,.25+.25*i);c.drawPath(tube([p+A_(-8,-22),p+A_(4,16)],[4,3]),pt(dkh,.55))
    def fore(o,q):a=A_(66+o,-62+d*.5);f=A_(lerp(80,130,hop)+o,lerp(-3,-40,hop));e=(a+f)/2+A_(-14,0);limb(c,[a,e,f],[18,13,9],q,4);[limb(c,[f,f+A_(20+6*i,lerp(3,-3,hop)-5*i)],[6,4],q,0) for i in(0,1)]
    hind(-14,dk(h,.25));fore(20,dk(h,.25))
    B=smooth([(-138,-42+d*.3),(-104,-98+d+b*.3),(-20,-140+d+b*.4),(58,-162+d),(104,-168+d),(150,-134+d),(172,-108+d),(150,-84+d*.8),(96,-66+b+d*.5),(20,-24+b*.6),(-80,-10)],110)
    def ex(c):
        c.drawPath(smooth([(180,-104+d),(120,-84+d),(60,-52+b),(-60,-14),(-20,30),(200,0)],40),pt(mixc('F1DDB4','D9EAF2',ice)))
        c.drawPath(smooth([(182,-120+d),(130,-142+d),(74,-138+d),(34,-112+d),(66,-100+d),(130,-104+d)],50),pt(dkh));c.drawPath(poly(spline([(-120,-88+d),(-20,-130+d),(70,-152+d)],20),False),ln(lt(h,.35),7))
        for i,(u,v) in enumerate(((-84,-74),(-40,-100),(4,-84),(-20,-62),(-100,-52))):c.drawPath(ell(u,v+d,12,8,.3),pt(dkh,.6))
    fill(c,B,h,12,.22,extra=ex);c.drawPath(poly(spline([(168,-101+d),(130,-92+d),(84,-96+d)],14),False),ln(dk(dkh,.3),4))
    fill(c,ell(98,-160+d,27,25),h,5,.2);eye(c,102,-160+d,18,op,(.3,0),'D8A03A',dk(h,.12),(.42,.30));hind(8,h);fore(0,h)
    if ice>0:
        g=np.random.default_rng(4)
        for i in range(34):
            u,v=g.uniform(-130,150),g.uniform(-150,-14)
            if B.contains(u,v+d):q=g.uniform(6,14)*ice;[c.drawPath(poly([(u-q*cos(a),v+d-q*sin(a)),(u+q*cos(a),v+d+q*sin(a))],False),ln('F4FCFF',2.6,.9*ice)) for a in(0,pi/3,2*pi/3)]
    c.restore()
# ---------------------------------------------------------------- jellyfish and polyp
def jelly(c,x,y,s,t,old=0.,ball=0.,r=0.,h='BFE9FF',tn=22,L=250,col_='FF6A5E',seed=1):
    """ball 0..1: tentacles pull in and the bell closes"""
    at(c,x,y,s,1,r);p=sin(t*2.6)*(1-ball)*(1-.6*old);w=lerp(112,64,ball)*(1-.10*p);H_=lerp(128,66,ball)*(1+.09*p);b=lerp(40,64,ball);h=mixc(h,'C9C2B8',old*.6)
    g=np.random.default_rng(seed);l=L*(1-ball)**1.3
    if l>6:
        for i in range(tn):
            q=-1+2*i/(tn-1);u=np.linspace(0,1,14);ln_=l*(.65+.35*cos(q*1.3))*g.uniform(.85,1.1);X=q*w*.93+q*20*u+(16*np.sin(t*2.6-u*4.4+i*.5)*u)*(1-old*.5);Y=b-6+u*ln_*(1-.10*p);c.drawPath(tube(np.stack([X,Y],1),np.linspace(3.4,1.3,14)),pt(lt(h,.35),.85))
    q=smooth([(-w,b*.8),(-w*.98,-H_*.35),(-w*.62,-H_*.9),(0,-H_),(w*.62,-H_*.9),(w*.98,-H_*.35),(w,b*.8),(w*.5,b*lerp(.98,1.02,ball)),(0,b*lerp(.86,1.05,ball)),(-w*.5,b*.98)],90)
    c.drawPath(q,pt(h,.50+.45*ball));c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawPath(ell(w*.35,H_*.15,w,H_*1.05),pt(lt(h,.5),.45));cc=mixc(col_,'A8685F',old*.7)
    fill(c,smooth([(-30,-46),(0,-62),(30,-46),(38,-8),(16,26),(0,lerp(44,30,ball)),(-16,26),(-38,-8)],50),cc,8,.2);[c.drawPath(ell(k*15,-14,7,22,k*.2),pt(lt(cc,.35))) for k in(-1,0,1)];c.restore();c.drawPath(q,ln('FFFFFF',4,.8));c.drawPath(poly(spline([(-w*.7,-H_*.45),(-w*.45,-H_*.74),(-w*.1,-H_*.87)],14),False),ln('FFFFFF',8,.75));c.restore()
def polyp(c,x,y,s,t,k=1.,h='FFB08A',n=2,seed=0):
    """a branching polyp on the sea floor, k grows it"""
    g=np.random.default_rng(seed+3)
    def one(p,a,L,k,sc,ph):
        if k<=0:return
        e=back(k);u=np.linspace(0,1,10);bend=.10*np.sin(t*1.3+ph-u*2);Q=np.stack([p[0]+np.cumsum(np.cos(a+bend))*L*e/10,p[1]+np.cumsum(np.sin(a+bend))*L*e/10],1);limb(c,Q,np.linspace(9,7,10)*sc,dk(h,.10),3,14);q=Q[-1];d=a
        for i in range(11):
            f=d+lerp(-1.25,1.25,i/10);v=np.linspace(0,1,9);l=62*sc*e*(.8+.2*cos(i*2));w=.35*np.sin(t*2+ph+i-v*2.5)*v;c.drawPath(tube(np.stack([q[0]+np.cos(f+w)*(14*sc+l*v),q[1]+np.sin(f+w)*(14*sc+l*v)],1),np.linspace(4.2,1.8,9)*sc),pt(lt(h,.35)))
        fill(c,ell(q[0]+cos(d)*8*sc,q[1]+sin(d)*8*sc,20*sc*e,27*sc*e,d+pi/2),h,5*sc,.2);return Q
    c.save();c.translate(x,y);c.scale(s,s);Q=one((0,0),-pi/2,190,min(1,k*1.4),1.,0)
    if Q is not None:
        for j in range(n):sd=-1 if j%2 else 1;one(Q[3+2*(j%3)],-pi/2+sd*.75,110-12*j,(k-.45-.12*j)/.45,.8,j+1.5)
    c.restore()
# ---------------------------------------------------------------- tardigrade
def tardi(c,x,y,s,t,fx=1,w=0.,curl=0.,h='E9B872',r=0.,wake=0.,look=0.,front=False):
    """w distance walked (body lengths), curl 0..1 into the barrel, wake = little leg twitch"""
    at(c,x,y,s,fx,r);k=sm(curl);h=mixc(h,'B98A58',k*.8);X=np.array([-168,-118,-52,18,84,140])*lerp(1,.50,k);R=np.array([46,74,86,84,74,50])*np.array([lerp(1,q,k) for q in(1.05,.98,.92,.92,.98,1.05)]);Y=np.array([-78,-92,-102,-102,-98,-88])+np.array([sin(w*6.283*2+i*.9)*3 for i in range(6)])*(1-k)+k*18
    def legs(q,o,ph):
        for i,(hx) in enumerate((-138,-62,14,86)):
            u=(w+ph+i*.25)%1;st=u<.62;a=lerp(.42,-.42,u/.62) if st else lerp(-.42,.42,(u-.62)/.38);up=0 if st else sin(pi*(u-.62)/.38)*22;e=(1-k)
            if wake and k>.0:e=max(e,.75*wake*(1 if i==3 else .4))
            if e<.05:continue
            p=A_(hx*lerp(1,.5,k)+o,-52+k*8);f=p+A_(sin(a+(.3*sin(t*9) if wake and k>.3 else 0))*58,58-up)*e*(1 if i else .95);limb(c,[p+A_(0,-22),p,f],[31*e**.5,29*e**.5,20*e**.5],q,5,18)
            for j in(-1,0,1):c.drawPath(tube([f+A_(j*9,10*e),f+A_(j*13+4,26*e)],[4,1.4]),pt('6B4A2E'))
    legs(dk(h,.26),16,.5);T=tube(np.stack([X,Y],1),R,50)
    def ex(c):
        c.drawPath(ell(0,-34,170,44),pt(lt(h,.28),.7))
        for i,q in enumerate((-116,-62,-6,50,100)):q*=lerp(1,.52,k);c.drawPath(poly(spline([(q-8,-200),(q+14,-100),(q-6,0)],16),False),ln(dk(h,.22),lerp(5,8,k),.75))
    fill(c,T,h,15,.20,extra=ex)
    if k<.75:
        e=1-k;hx,hy=X[-1]+26*e,Y[-1]+2+look*10;fill(c,smooth([(hx-46,hy-46*e),(hx+16,hy-40*e),(hx+50*e,hy-10),(hx+44*e,hy+20*e),(hx+4,hy+40*e),(hx-46,hy+46*e)],50),h,8,.2);c.drawPath(ell(hx+50*e,hy+6,11*e,15*e),pt(dk(h,.28)));c.drawPath(ell(hx+53*e,hy+6,5*e,8*e),pt('5B3522'))
        op=1 if (t%3.1)>.12 else .1;c.drawPath(ell(hx+14*e,hy-14*e,7.5*e,9*e*op),pt('2A1840'));op>.5 and c.drawCircle(hx+16*e,hy-17*e,2.6*e,pt('FFFFFF'));c.drawPath(poly(spline([(hx+18*e,hy+20*e),(hx+30*e,hy+25*e),(hx+40*e,hy+20*e)],8),False),ln('7A4A32',3.4))
    legs(h,0,0.);c.restore()
# ---------------------------------------------------------------- tokay gecko from above, head to +x
def pad5(c,f,a,s,h,k=1.,peel=0.):
    for i in range(5):
        b=a+lerp(-1.15,1.15,i/4);l=34*s*(1-.45*peel);e=f+A_(cos(b),sin(b))*l;c.drawPath(tube([f,e],[6.5*s,7*s]),pt(dk(h,.06)));fill(c,ell(e[0],e[1],14*s*(1-.3*peel),10*s,b),lt(h,.24),2,.2)
        for j in(-1,0,1):c.drawPath(poly([tuple(e+A_(cos(b)*j*6-sin(b)*7,sin(b)*j*6+cos(b)*7)*s),tuple(e+A_(cos(b)*j*6+sin(b)*7,sin(b)*j*6-cos(b)*7)*s)],False),ln(dk(h,.18),1.6*s))
def gecko(c,x,y,s,ang,d,h='6F93B8',sp='F08A4B',belly=False,mouth=0.,t=0.):
    """d = distance run in body lengths"""
    at(c,x,y,s,1,ang);u=np.linspace(0,1,30);ph=d*2*pi;X=lerp(-330,200,u);wv=lambda X:(30*np.sin(X*.0135-ph)*np.interp(X,[-330,-100,60,200],[1.5,.8,.35,.10]));Y=wv(X);q=h if not belly else 'E8DCC4'
    for nm,hx,sd,p0 in(('f',92,-1,0),('f',92,1,.5),('h',-88,-1,.5),('h',-88,1,0)):
        v=(d*1.0+p0)%1;rx=lerp(66,-66,v/.55) if v<.55 else lerp(-66,66,sm((v-.55)/.45));lift=0 if v<.55 else sin(pi*(v-.55)/.45);hp=A_(hx,float(wv(np.array([hx]))[0])+sd*22);f=A_(hx+rx+(26 if nm=='f' else -26),sd*(128-16*lift));e,f=ik(hp,f,76,76,sd*(1 if nm=='f' else -1));limb(c,[hp,e,f],[21,16,10],q,5);pad5(c,f,(0 if nm=='f' else pi)*.0+sd*(.7 if nm=='f' else 1.6),1.+.1*lift,q,peel=lift)
    R=np.interp(X,[-330,-250,-130,-88,0,92,122,160,196,204],[2,11,24,37,50,42,31,45,27,12]);T=tube(np.stack([X,Y],1),R)
    def ex(c):
        if belly:
            c.drawPath(ell(150,0,40,22),pt('F3C9B0'));return
        g=np.random.default_rng(2)
        for i in range(70):a=g.uniform(-320,185);r=np.interp(a,X,R);b=float(wv(np.array([a]))[0])+g.uniform(-.8,.8)*r;c.drawCircle(a,b,g.uniform(3,7),pt(sp if i%3 else lt(h,.45)))
        for a in range(-310,-110,42):c.drawPath(poly([(a,-60),(a+8,60)],False),ln(lt(h,.4),9,.6))
    fill(c,T,q,10,.2,extra=ex)
    if not belly:
        for sd in(-1,1):c.drawCircle(160,sd*30+wv(np.array([160]))[0],14,pt('F2C230'));c.drawPath(ell(161,sd*31+wv(np.array([160]))[0],9,2.8),pt('17152E'))
        c.drawPath(poly(spline([(196,-14),(206,0),(196,14)],10),False),ln(dk(h,.4),3))
    c.restore()
# ---------------------------------------------------------------- electric eel along a line of points
def eel(c,P,s,t,h='5A5340',cells=None,see=0.,op=1.,belly='E88F45'):
    """P: 40 points tail -> head. cells(i,n) = brightness of each cell when the body is see-through"""
    P=np.asarray(P,float);n=len(P);u=np.linspace(0,1,n);R=s*np.interp(u,[0,.06,.35,.8,.93,1],[3,14,30,38,40,22]);T=nz(np.gradient(P,axis=0));N=np.stack([-T[:,1],T[:,0]],1)
    if N[n//2,1]<0:N=-N
    k=np.interp(u,[0,.05,.72,.78],[.2,1,1,0]);F=P+N*(R*.6+s*(26+7*np.sin(t*13-u*42))*k)[:,None];m=int(n*.79);c.drawPath(poly(np.concatenate([P[:m],F[:m][::-1]])),pt(lt(h,.18),.95));[c.drawPath(poly([tuple(P[i]+N[i]*R[i]*.6),tuple(F[i])],False),ln(dk(h,.1),2)) for i in range(2,m,1)]
    def ex(c):
        c.drawPath(tube(P[int(n*.55):]+N[int(n*.55):]*R[int(n*.55):,None]*.75,R[int(n*.55):]*.55),pt(belly,1-see*.4))
        if see>0:
            c.drawPaint(pt('14204A',.55*see));m0,m1=int(n*.10),int(n*.80);K=(m1-m0)*2
            for i in range(K):
                f=m0+i/2;j=int(f);p=lerp(P[j],P[min(j+1,n-1)],f-j);b=cells(i,K) if cells else .2;w=R[j]*.62;a=math.atan2(T[j][1],T[j][0]);c.save();c.translate(*map(float,p));c.rotate(math.degrees(a));rr=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-s*6,-w,s*11,2*w),4,4);c.drawRRect(rr,pt(mixc('6A7AA8','FFE45C',b),see*(.45+.55*b)));c.restore()
    fill(c,tube(P,R),h,9*s,.22,extra=ex);e=P[-3]-N[-3]*R[-3]*.42;c.drawCircle(float(e[0]),float(e[1]),6.5*s,pt('E9E2C8'));c.drawCircle(float(e[0]+T[-3][0]*1.5*s),float(e[1]),4*s*max(.2,op),pt('17152E'));a=P[-1]+T[-1]*R[-1]*.75+N[-1]*s*7;b=P[-5]+N[-5]*R[-5]*.45;c.drawPath(poly(spline([tuple(a),tuple((a+b)/2+N[-3]*s*4),tuple(b)],10),False),ln(dk(h,.45),4*s))
def swim(x0,y0,L,t,amp=26,k=2.2,sp=5.,ang=0.,n=40,fx=1):
    """a body that swims to the right: head at (x0,y0)"""
    u=np.linspace(0,1,n);X=-(1-u)*L;Y=amp*np.sin(t*sp+(1-u)*k*2*pi)*(.25+.75*(1-u));ca,sa=cos(ang),sin(ang);return np.stack([x0+fx*(X*ca-Y*sa),y0+X*sa+Y*ca],1)
# ---------------------------------------------------------------- bombardier beetle
def beetle(c,x,y,s,t,fx=1,w=0.,r=0.,tail=0.,shake=0.,h='26304F',o='F2A03D',see=None,ant=0.):
    """w steps walked, tail = how far the tip of the body bends down"""
    at(c,x,y,s,fx,r);J=[(62,1),(6,0),(-48,1)]
    def legs(q,o_,ph):
        for i,(hx,p0) in enumerate(J):
            u=(w+ph+p0*.5)%1;st=u<.55;X=lerp(24,-24,u/.55) if st else lerp(-24,24,(u-.55)/.45);up=0 if st else 22*sin(pi*(u-.55)/.45);a=A_(hx+o_,-44);f=A_(hx+(30,-6,-44)[i]+X+o_,-up+(shake*6*sin(t*40+i)));kn=lerp(a,f,.45)+A_((10,-4,-14)[i],-34);limb(c,[a,kn,f],[7,6,3.4],q,2);c.drawPath(tube([f,f+A_(14,0)],[3.4,2.4]),pt(q))
    legs(dk(o,.32),10,.5)
    if tail>=0:
        p=[(-96,-52),(-134,-46+10*tail),(-160,-34+30*tail)];limb(c,p,[28,20,9],dk(o,.12),5)
    B=smooth([(-140,-46),(-126,-88),(-60,-112),(10,-102),(40,-78),(38,-46),(-20,-34),(-100,-34)],80)
    def ex(c):
        for a_,b_,e_ in((-84,-84,17),(-22,-88,15)):c.drawPath(ell(a_,b_,e_*1.5,e_),pt(o))
        for i in range(4):c.drawPath(poly(spline([(-140,-54-i*13),(-50,-60-i*14),(40,-52-i*12)],16),False),ln(lt(h,.16),2.4))
    fill(c,B,h,8,.24,extra=ex if see is None else see);fill(c,smooth([(34,-80),(74,-82),(84,-60),(72,-40),(36,-44)],40),o,5,.2)
    fill(c,smooth([(76,-78),(106,-80),(122,-62),(108,-44),(78,-44)],40),o,5,.2);c.drawCircle(104,-66,7.5,pt('17152E'));c.drawCircle(106,-68.5,2.4,pt('FFFFFF'));c.drawPath(tube([[116,-54],[130,-50]],[4,2]),pt(dk(o,.4)))
    for q,k in((dk(o,.2),1),(o,0)):u=np.linspace(0,1,10);a=-.7+.25*k+.14*np.sin(t*5+k*2-u*1.5);c.drawPath(tube(np.stack([108+np.cumsum(np.cos(a))*11,-76+np.cumsum(np.sin(a+u*.6))*11],1),np.linspace(4,2.6,10)),pt(q))
    legs(o,0,0);c.restore()
# ---------------------------------------------------------------- toad, seen from the front
def toad(c,x,y,s,t,mouth=0.,bump=(0,0,0),worry=0.,op=1.,look=(0,0),h='9A7B4B',gulp=0.):
    at(c,x,y,s);b=6*sin(t*2.4)+gulp*16;bl_='E9D9AE'
    for sd in(-1,1):limb(c,[(sd*150,-70),(sd*215,-60),(sd*190,-10)],[62,50,24],dk(h,.10),9);[limb(c,[(sd*190,-10),(sd*(190+34*j),2)],[10,7],dk(h,.10),0) for j in(-1,0,1)]
    B=smooth([(-168,-30),(-186,-120-b*.4),(-140,-205),(0,-236),(140,-205),(186,-120-b*.4),(168,-30),(90,0),(0,6),(-90,0)],110)
    def ex(c):
        c.drawPath(smooth([(-128,-14),(-140,-108-b),(0,-150-b),(140,-108-b),(128,-14),(0,40)],60),pt(bl_));k,u,v=bump
        if k>0:c.drawCircle(u,v,62*k,pt(lt(bl_,.35)));c.drawPath(ell(u,v,62*k,56*k),ln(dk(bl_,.18),6))
    fill(c,B,h,16,.20,extra=ex);g=np.random.default_rng(5)
    H=smooth([(-178,-196),(-150,-268),(-70,-300),(0,-304),(70,-300),(150,-268),(178,-196),(120,-150+gulp*10),(0,-138+gulp*14),(-120,-150+gulp*10)],100);fill(c,H,h,13,.2,extra=lambda c:c.drawPath(smooth([(-170,-184),(0,-170),(170,-184),(130,-130),(-130,-130)],40),pt(bl_)))
    for i in range(18):u=g.uniform(-150,150);v=-288+abs(u)*.25+g.uniform(0,40);c.drawCircle(u,v,g.uniform(4,9),pt(dk(h,.22)))
    m=mouth
    if m>.02:
        q=smooth([(-128,-196),(0,-204-8*m),(128,-196),(96,-196+62*m),(0,-190+86*m),(-96,-196+62*m)],70);fill(c,q,'7C2F45',0,0,extra=lambda c:c.drawPath(ell(0,-190+84*m,84,34),pt('E77C8A')));c.drawPath(q,ln(dk(h,.35),6))
    else:c.drawPath(poly(spline([(-146,-206),(-70,-186+worry*-14),(0,-182-worry*18),(70,-186-worry*14),(146,-206)] if worry<.5 else [(-120,-180),(-60,-194),(-20,-184),(20,-196),(60,-184),(120,-182)],40),False),ln(dk(h,.45),7))
    for sd in(-1,1):
        fill(c,ell(sd*98,-292,46,43),h,7,.2);eye(c,sd*100,-292,32,op,look,'E0A62E',dk(h,.1),(.5,.30))
        if worry>.3:c.drawPath(tube([[sd*66,-346],[sd*130,-326]],6),pt(dk(h,.45)))
    for sd in(-1,1):limb(c,[(sd*104,-96),(sd*126,-46),(sd*100,-6)],[34,26,20],h,7);[limb(c,[(sd*100,-6),(sd*100+34*j,6)],[10,7],h,0) for j in(-1,0,1)]
    c.restore()
# ---------------------------------------------------------------- octopus
def octo(c,x,y,s,t,h='D9583E',spots=None,bump=0.,op=1.,look=(0,0),spread=1.,wob=1.,arms=True,pat=None,seed=3):
    """bump 0..1 raises the skin; pat(c) draws a pattern on the skin"""
    at(c,x,y,s);g=np.random.default_rng(seed);A=[]
    for i in range(8):
        q=-1+2*i/7;sd=1 if q>0 else -1;u=np.linspace(0,1,22);a=pi/2-q*1.25;L=(300+60*abs(q))*spread;th=a+sd*-1.1*u+sd*2.9*u**3+.22*np.sin(t*1.5*wob+i*1.3-u*3.5)*u;st=L/22;A.append(np.stack([q*62+np.cumsum(np.cos(th))*st,-24+np.cumsum(np.sin(th))*st*.62],1))
    if arms:
        for i in(0,7,1,6,2,5,3,4):
            q=dk(h,.20-.035*min(i,7-i)*1.6);R=np.linspace(33,5,22);limb(c,A[i],R,q,7,40)
            if i in(2,3,4,5):T=nz(np.gradient(A[i],axis=0));[c.drawCircle(float(A[i][j,0]-T[j,1]*R[j]*.45),float(A[i][j,1]+T[j,0]*R[j]*.45),float(R[j]*.24),pt(lt(h,.5),.9)) for j in range(3,20,2)]
            if bump>0:[c.drawPath(poly([(A[i][j,0]-9,A[i][j,1]-R[j]*.8),(A[i][j,0],A[i][j,1]-R[j]-20*bump*(1+.4*sin(j*3+i))),(A[i][j,0]+9,A[i][j,1]-R[j]*.8)]),pt(q)) for j in range(1,19,2)]
    br=6*sin(t*1.8);M=smooth([(-84,-40),(-98,-120),(-150-br,-230),(-120-br,-330),(0,-372-br),(120+br,-330),(150+br,-230),(98,-120),(84,-40),(0,-6)],110)
    if bump>0:
        for i in range(26):a=lerp(-3.5,.35,i/25);px,py=cos(a)*138,-226+sin(a)*140;l=lerp(6,40*(1+.5*sin(i*2.7)),bump);c.drawPath(smooth([(px-16*sin(a),py+16*cos(a)),(px+cos(a)*l,py+sin(a)*l),(px+16*sin(a),py-16*cos(a)),(px*.9,py*.98)],24),pt(dk(h,.08)))
    def ex(c):
        for i in range(44):
            u,v=g.uniform(-150,150),g.uniform(-370,-60);r=g.uniform(5,15);c.drawPath(ell(u,v,r,r*.8),pt(spots or dk(h,.16),.65))
        if pat:pat(c)
        if bump>0:[c.drawPath(ell(*(lambda u,v:(u,v))(g.uniform(-130,130),g.uniform(-350,-50)),20*bump,13*bump),pt(lt(h,.22),.8)) for _ in range(16)]
    fill(c,M,h,16,.2,extra=ex)
    for sd in(-1,1):fill(c,ell(sd*66,-104,39,34),h,6,.2);eye(c,sd*68,-104,26,op,look,'F6C445',dk(h,.08),(.62,.20))
    c.restore();return A
# ---------------------------------------------------------------- bar-tailed godwit
def godwit(c,x,y,s,t,fx=1,peck=0.,w=0.,fat=0.,h='B99467',wob=0.,op=1.,see=None):
    """standing or walking. peck 0..1 bill to the ground, w steps, fat 0..1"""
    at(c,x,y,s,fx);c.rotate(wob);bl_='F0E4CC';hip=A_(-6,-168)
    def leg(q,ph,o):
        v=(w+ph)%1;X=lerp(44,-44,v/.6) if v<.6 else lerp(-44,44,sm((v-.6)/.4));up=0 if v<.6 else 40*sin(pi*(v-.6)/.4);m=min(1,w*99);f=A_(o+X*m+(0 if m else(16 if ph else -14)),-up*m);k,f=ik(hip+A_(o,20),f,84,84,-1);limb(c,[hip+A_(o,0),k,f],[13,6,5],q,2);[c.drawPath(tube([f,f+A_(26*cos(a),7*sin(a)+3)],[4,2.5]),pt(q)) for a in(-.4,.5)];c.drawPath(tube([f,f+A_(-13,2)],[3.5,2]),pt(q))
    leg('4A4038',.5,10)
    nb=A_(74,-218);hd=lerp(A_(128,-330),A_(176,-120),sm(peck));mid=(nb+hd)/2+A_(lerp(18,-6,peck),lerp(-6,-22,peck));a=lerp(.10,1.02,sm(peck));B_=smooth([(-168,-196),(-90,-226),(10,-250),(84,-232),(104,-196),(76,-150+fat*20),(0,-122+fat*34),(-80,-140+fat*26),(-130,-172)],90)
    c.drawPath(smooth([(-120,-204),(-205,-184),(-218,-170),(-120,-172)],30),pt(dk(h,.35)))
    def ex(c):
        c.drawPath(smooth([(110,-190),(40,-160),(-60,-158),(-140,-176),(-60,-60),(110,-60)],40),pt(bl_));g=np.random.default_rng(6)
        for i in range(30):u=g.uniform(-150,70);v=g.uniform(-240,-168);c.drawPath(ell(u,v,13,5,.15),pt(dk(h,.34),.8));c.drawPath(ell(u-3,v+5,12,3,.15),pt(lt(h,.4),.8))
        if see:see(c)
    limb(c,[nb+A_(-22,16),nb,mid,hd],[52,40,26,25],h,8,30);fill(c,B_,h,12,.2,extra=ex)
    at(c,hd[0],hd[1],1,1,a);u=np.linspace(0,1,12);c.drawPath(tube(np.stack([18+u*176,2+4*u-22*u*u],1),np.linspace(9,2.6,12)),pt('F0A08C'));c.drawPath(tube(np.stack([100+u*94,2-4-18*u],1),np.linspace(5.5,2.7,12)),pt('3A3036'));fill(c,ell(0,0,33,28),h,6,.2);c.drawPath(ell(6,10,20,9),pt(bl_));c.drawPath(tube([[-22,-4],[24,-5]],[3,3]),pt(dk(h,.45),.8));c.drawCircle(8,-4,6.6,pt('17152E'));c.drawCircle(10,-6,2.2,pt('FFFFFF'))
    if op<1:c.drawRect(skia.Rect.MakeXYWH(0,-12,16,9*(1-op)+7),pt(h))
    c.restore();leg('5B5046',0.,-8);c.restore()
def flyer(c,x,y,s,t,fx=1,r=0.,h='B99467',f=7.5,op=1.,tag=True,glow=False):
    """flying: strong steady wing beats"""
    ph=t*f;up=sin(ph);bob=-9*sin(ph-.9);at(c,x,y+bob*s,s,fx,r);bl_='F0E4CC'
    def wing(q,o,k):
        a=lerp(.75,-1.05,(up+1)/2);b=a+.55*cos(ph)-.12;sh_=A_(26+o,-10);e=sh_+A_(-14,0)+105*A_(sin(-.12),0)+A_(-6,sin(a)*112);tp=e+A_(-72,sin(b)*190);tr=lambda p,l:p+A_(-l,12)
        P=smooth([tuple(sh_+A_(34,4)),tuple(e+A_(34,0)),tuple(tp+A_(0,0)),tuple(lerp(e,tp,.55)+A_(-62,8)),tuple(e+A_(-74,10)),tuple(sh_+A_(-86,14))],60);fill(c,P,q,8,.18,extra=lambda c:[c.drawPath(poly([tuple(lerp(sh_,e,v)+A_(20,0)),tuple(lerp(sh_,e,v)+A_(-90,14))],False),ln(dk(q,.25),3,.6)) for v in(.3,.6,.9)]);c.drawPath(tube([tuple(lerp(e,tp,.45)),tuple(tp)],[13,4]),pt(dk(q,.4)))
    wing(dk(h,.26),18,1);c.drawPath(smooth([(-120,-10),(-196,-22),(-206,6),(-120,12)],30),pt(dk(h,.3)));[c.drawPath(tube([[-110,10+j*5],[-222,8+j*7]],[5,3]),pt('4A4038')) for j in(0,1)]
    B=smooth([(-136,0),(-60,-30),(40,-36),(108,-26),(150,-14),(108,20),(30,36),(-70,26)],80);fill(c,B,h,9,.2,extra=lambda c:c.drawPath(smooth([(150,4),(40,12),(-140,8),(-60,70),(100,60)],40),pt(bl_)))
    fill(c,ell(152,-16,30,24),h,5,.2);u=np.linspace(0,1,10);c.drawPath(tube(np.stack([170+u*150,-12+4*u-16*u*u],1),np.linspace(8,2.4,10)),pt('F0A08C'));c.drawPath(tube(np.stack([250+u*70,-13-11*u],1),np.linspace(5,2.4,10)),pt('3A3036'));c.drawCircle(160,-20,5.6,pt('17152E'));c.drawCircle(162,-22,1.9,pt('FFFFFF'))
    if tag:c.drawPath(tube([[-40,-34],[-8,-38]],7),pt('3A3F55'));c.drawPath(poly(spline([(-36,-38),(-70,-54),(-112,-56)],8),False),ln('3A3F55',2.4));c.drawCircle(-22,-37,3,pt('FF4B3E' if int(t*2)%2 else '7A2A2A'))
    wing(h,0,0);c.restore()
# ---------------------------------------------------------------- pistol shrimp
def shrimp(c,x,y,s,t,fx=1,op=.6,r=0.,w=0.,h='7FA05A',arm=(0,0),blow=0.,cla=None):
    """op = opening angle of the big claw. returns nothing; claw mouth sits near (330,-120)"""
    at(c,x,y,s,fx,r);o='F28A4B';u=np.linspace(0,1,12);P=np.stack([lerp(96,-210,u),-118-34*np.sin(u*2.4)+np.maximum(0,u-.62)*170],1);R=np.interp(u,[0,.2,.45,.8,1],[44,54,50,34,18])
    for i in range(4):q=.35*sin(t*3+i*1.4+w*8);limb(c,[(70-34*i,-84),(78-34*i+q*10,-44),(62-34*i+q*26,-2)],[8,6,3.5],dk(h,.2),2)
    for i in range(5):a=.4*sin(t*7-i*.9);c.drawPath(ell(-60-28*i,-74+i*8,9,24,a),pt(lt(o,.2)))
    T=P[-1]
    for i in range(5):a=pi-.9+i*.38;c.save();c.translate(*map(float,T));c.rotate(math.degrees(a)-8);fill(c,smooth([(0,-9),(70,-20),(88,0),(70,20),(0,9)],30),o if i%2 else lt(o,.2),4,.2);c.restore()
    for k in(0,1):v=np.linspace(0,1,16);c.drawPath(tube(np.stack([112+v*lerp(230,120,k),-146-90*v-60*k*v+26*np.sin(t*2-v*4+k)*v],1),np.linspace(4,1.4,16)),pt(o))
    fill(c,tube(P,R,40),h,9,.22,extra=lambda c:[c.drawPath(poly(spline([(q-4,-230),(q+16,-130),(q-8,-20)],12),False),ln(dk(h,.28),5)) for q in(20,-28,-74,-120,-164)])
    fill(c,smooth([(40,-160),(96,-172),(142,-140),(134,-104),(84,-78),(38,-86)],50),lt(h,.06),7,.2);c.drawPath(poly([(110,-160),(166,-150),(120,-140)]),pt(o));c.drawCircle(114,-138,12,pt('FFFFFF'));c.drawCircle(118,-138,7.5,pt('17152E'));c.drawCircle(120,-141,2.4,pt('FFFFFF'))
    limb(c,[(92,-90),(128,-60),(160,-66)],[10,8,7],dk(h,.05),2);c.drawPath(tube([[160,-66],[188,-74]],[7,2]),pt(o));c.drawPath(tube([[160,-62],[186,-60]],[6,2]),pt(o))
    a=A_(100,-108);e=A_(150+arm[0]*.5,-112+arm[1]*.4+26);w_=A_(196+arm[0],-128+arm[1]);limb(c,[a,e,w_],[17,16,20],dk(h,.08),4);at(c,w_[0],w_[1],1,1,blow);claw(c,op,h,o);c.restore();c.restore()
def claw(c,op,h='7FA05A',o='F28A4B',pl=True):
    """the big claw; hinge of the moving finger near (120,-34)"""
    c.save();c.translate(112,-30);c.rotate(-math.degrees(op));pl and c.drawPath(smooth([(26,8),(50,10),(48,40),(30,38)],24),pt(lt(o,.35)));fill(c,smooth([(-14,-16),(30,-40),(90,-36),(140,0),(128,10),(80,6),(20,14),(-12,12)],60),o,7,.22);c.restore()
    fill(c,smooth([(-20,-26),(30,-66),(100,-60),(128,-30),(150,-14),(206,-16),(244,-30),(236,4),(176,40),(90,60),(10,46),(-22,16)],100),h,13,.22,extra=lambda c:(c.drawPath(ell(60,-20,52,18,-.3),pt(lt(h,.22),.8)),c.drawPath(smooth([(200,-40),(270,-40),(250,30),(170,60)],30),pt(o)),c.drawCircle(170,-6,17,pt(dk(h,.35)))));c.drawCircle(112,-30,11,pt(dk(h,.3)))
# ---------------------------------------------------------------- axolotl
def axo(c,x,y,s,t,fx=1,w=0.,h='6E6A55',gl='B2584E',grow=1.,see=0.,gold=True,glow=0.,op=1.,r=0.,swimk=0.):
    """walks slowly on the bottom; grow 0..1 = the near front leg that comes back"""
    at(c,x,y,s,fx,r);u=np.linspace(0,1,26);X=lerp(-330,60,u);Y=-74+14*np.sin(t*2.2+w*6-(1-u)*5)*(1-u)**1.2;R=np.interp(u,[0,.25,.5,.8,1],[3,22,46,56,52])
    fu=np.concatenate([np.stack([X[:17],Y[:17]-np.interp(u[:17],[0,.2,.45,.66],[4,58,62,40])],1),np.stack([X[:12],Y[:12]+np.interp(u[:12],[0,.2,.45],[4,46,34])],1)[::-1]]);fill(c,smooth(fu,80),lt(h,.16),6,.12,a=1)
    def leg(hx,q,ph,fr,g=1.):
        if g<.03:c.drawCircle(hx,-46,13,pt(q));return
        v=(w+ph)%1;Z=lerp(30,-30,v/.65) if v<.65 else lerp(-30,30,sm((v-.65)/.35));up=0 if v<.65 else 20*sin(pi*(v-.65)/.35);a=A_(hx,-52);f=A_(hx+Z+(26 if fr else -22),-6-up);f=lerp(a,f,.28+.72*min(1,g*1.15));kn=(a+f)/2+A_(-14 if fr else 12,-6);limb(c,[a,kn,f],[17,14,lerp(13,10,g)],q,4)
        tk=max(0,(g-.6)/.4)
        for j in range(4 if fr else 5):b=lerp(-.5,.9,j/3.5);tk>0 and c.drawPath(tube([f,f+A_(cos(b)*24,sin(b)*10+2)*tk],[5.5,3.4]),pt(q))
    leg(34,dk(h,.25),.5,1);leg(-128,dk(h,.25),0.,0);fill(c,tube(np.stack([X,Y],1),R),h,10,.2,extra=lambda c:([c.drawCircle(float(a),float(b),2.6+1.6*(i%3),pt('E3C56A' if gold else dk(h,.12),.85)) for i,(a,b) in enumerate(zip(np.random.default_rng(3).uniform(-280,60,60),np.random.default_rng(4).uniform(-124,-30,60)))]))
    for k in range(3):
        a0=(-2.35,-2.75,-3.2)[k]+.10*sin(t*1.7+k);b=A_(62,-104+16*k);L=(116,124,104)[k];v=np.linspace(0,1,14);Q=np.stack([b[0]+np.cos(a0+.45*v)*L*v,b[1]+np.sin(a0+.45*v)*L*v],1);T=nz(np.gradient(Q,axis=0))
        for j in range(3,14):
            for sd in(-1,1):p=Q[j];d=T[j]*.5+sd*A_(-T[j][1],T[j][0]);c.drawPath(tube([p,p+d*(15-5*abs(j/14-.5)*2)+A_(0,3*sin(t*3+j))],[3.2,1.6]),pt(gl))
        c.drawPath(tube(Q,np.linspace(8,3.5,14)),pt(dk(h,.12) if gold else h))
    fill(c,smooth([(34,-120),(96,-138),(158,-116),(186,-84),(176,-54),(120,-34),(50,-36),(26,-74)],80),h,10,.18,extra=lambda c:c.drawPath(smooth([(190,-66),(120,-60),(60,-50),(60,0),(190,0)],30),pt(lt(h,.28))))
    c.drawPath(poly(spline([(184,-74),(160,-58),(120,-56),(92,-70),(84,-82)],24),False),ln(dk(h,.5),5));c.drawCircle(136,-98,10,pt('17152E' if gold else '2A1840'));c.drawCircle(139,-101,3.6,pt('FFFFFF'));gold and c.drawCircle(136,-98,11,ln('E3C56A',3))
    if op<.5:c.drawRect(skia.Rect.MakeXYWH(120,-112,32,28),pt(h))
    if see>0:
        c.saveLayerAlpha(None,int(255*see));k=1+.12*max(0,sin(t*6));p=skia.Path();p.moveTo(28,-58);p.cubicTo(28-40*k,-86,28-20*k,-108*1,28,-88);p.cubicTo(28+20*k,-108,28+40*k,-86,28,-58);[c.drawPath(p,ln('FF5B6E',wd,a)) for wd,a in((26,.18),(12,.4))];c.drawPath(p,pt('FF5B6E'))
        for wd,a in((22,.2),(10,.45)):c.drawPath(ell(98,-104,28,17),ln('FFD66B',wd,a))
        c.drawPath(ell(98,-104,28,17),pt('FFD66B'));c.drawPath(poly(spline([(76,-104),(90,-112),(98,-100),(108,-112),(120,-103)],16),False),ln('C98B2E',4));c.restore()
    leg(8,h,0.,1,grow);leg(-156,h,.5,0)
    if glow>0:c.drawPath(ell(24,-26,40,34),pt('FFE88A',.30*glow))
    c.restore()
