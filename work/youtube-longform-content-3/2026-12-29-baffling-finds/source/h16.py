"""animals, places and things for ten real animal encounters. All new drawings. An adult of 1.75 m is 380 px at s = 1, so 217 px per metre (M). Animals are drawn in centimetres."""
from h6 import *
import h6
from s1 import rain
_cl=cl
def cl(jac,tro='2E3350',hair='4A3226',skin='E9B592',hk=None,hat='3A3446',band=None,**k):return _cl(jac,tro,hair,skin,hk,hat,band or dk(jac,.28),**{'cuff':dk(jac,.28),**k})          # cuffs in the colour of the clothes
REC='OUR RECONSTRUCTION'
def rl(c,x=1690,y=1010,s=REC):label(c,s,x,y,9.,38)
def T_(c,s,t,sz=66,y=110,bg='FFFFFF',x=800):label(c,s,x,y,t,min(sz,sz*1220/max(1,font(sz).measureText(s))),bg=bg)
def hp(x,g,s,f,ax,ay):return x+f*s*(ax+8),g+s*(-182+ay)
def hk(fn,f):
    """something held that must not be mirrored when the person looks left"""
    def h(c,h1,h2):c.save();c.translate(float(h1[0]),float(h1[1]));c.scale(f,1);fn(c);c.restore()
    return h
def shade_(c,x,y,w,h=None,a=.2):c.drawPath(ell(x,y,w,h or w*.12),pt('0E1330',a))
def grad_(c,x,y,w,h,a,b,ka=1.,kb=1.):c.drawRect(skia.Rect.MakeXYWH(float(x),float(y),float(w),float(h)),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,float(y)),skia.Point(0,float(y+h))],[col(a,ka),col(b,kb)])))
CLK=0.
def clk(t):
    global CLK;CLK=float(t)
def tpaper(c,x,y,w,h,R,t,k=1.,r=-1.,bg='FFF8E6',head=None,al='l',step=.14,own=True):
    """a paper with words; own = said on the paper itself that these are our words"""
    pcard(c,x+3*sin(CLK*1.3+x),y+5*sin(CLK*1.7+x),1.,t,R,k,r+.55*sin(CLK*1.5+x*.01),w=w,h=h,bg=bg,al=al,head=head,step=step)
    if own and k>.9:label(c,'OUR SUMMARY',x,y+h/2+38,9.,38)
# ================================================================ people
from parts import part,spot
rectp=h6.rectp
CM=2.17
def an(c,x,g,s,f=1,r=0.):G(c,x,g,CM*s,r);c.scale(f,1)
def strokes(c,P_,h,w=1.,a=.5):[c.drawPath(poly(spline(q,8),False),ln(h,w,a)) for q in P_]
def eye_(c,x,y,r,b=0.,h='1C1820'):
    if b>.6:c.drawLine(x-r,y,x+r,y,ln(h,r*.6))
    else:c.drawCircle(x,y,r,pt(h));c.drawCircle(x+r*.3,y-r*.35,r*.32,pt('FFFFFF'))
bk_=lambda t,k=4.3:1. if (t%k)>k-.13 else 0.
# ---------------------------------------------------------------- raccoon, about 50 cm plus a tail of 26 cm
RF='8B8A94';RD_='3A3840';RL='D9D6D2'
def rtail(c,P_,w=5.4):
    c.drawPath(tube(P_,[w*.75,w*1.05,w,w*.55],30),pt(RF));Q_=spline(P_,41);P2=tube(P_,[w*.75,w*1.05,w,w*.55],30);c.save();c.clipPath(P2,skia.ClipOp.kIntersect,True);n=len(Q_)
    for u in(.2,.38,.56,.74,.95):
        i=min(n-2,int(u*n));p=np.array(Q_[i],float);v=nz(np.array(Q_[i+1],float)-p);q=np.array([-v[1],v[0]])*w*1.4;v=v*w*(.36 if u<.9 else .9);c.drawPath(poly([tuple(p+q-v),tuple(p+q+v),tuple(p-q+v),tuple(p-q-v)]),pt(RD_))
    c.restore()
def rhead(c,t,b=None):
    """head in profile, looking right; neck at 0,0"""
    [fill(c,ell(q,-9.4,2.9,3.4,-.2),h,1,.2) for q,h in((-1.5,dk(RF,.2)),(3.5,RF))];c.drawPath(ell(3.6,-9.,1.6,2.),pt('C9B8B4'))
    fill(c,smooth([(-6,-2),(-3,-8.6),(5,-9.6),(11,-5.4),(17.5,-1.4),(18,1.2),(11,3.4),(3,5.4),(-4,4)],60),RF,1.8,.2);c.drawPath(smooth([(3.6,-5.8),(9,-5.6),(13,-3.),(9,-3.6),(5,-3.6)],30),pt(RL))
    c.drawPath(smooth([(1.4,-3.),(6,-4.2),(11.4,-2.6),(11,.6),(7,2.),(2.6,3.),(0,1)],40),pt(RD_));c.drawPath(smooth([(9.6,1.2),(13,-1.4),(17.2,-.9),(17.6,1.4),(12,3.4)],30),pt(RL));c.drawCircle(17.6,-.6,1.35,pt('1C1820'));eye_(c,7.8,-1.6,1.35,bk_(t) if b is None else b);c.drawCircle(8.2,-2.05,.45,pt('FFFFFF'))
def raccoon(c,x,g,s,t,f=1,wk=0.,sit=0.,r=0.,head=0.):
    """from the side. wk = phase of the walk (radians), 0 = stands"""
    an(c,x,g,s,f,r);bob=.6*sin(wk*2) if wk else .35*sin(t*2.2)
    rtail(c,[(-20,-17),(-31,-14),(-40,-9+1.2*sin(t*1.3)),(-49,-6+1.6*sin(t*1.3))])
    def leg(hx,hy,ph,h,bk=0):
        u=sin(wk+ph) if wk else 0;l=max(0,cos(wk+ph))*2.4 if wk else 0;fx=hx+u*5.5;c.drawPath(tube([(hx,hy),(hx+(-2.5 if bk else 1.6)+u*2.4,hy*.48),(fx,-2.2-l)],[4.8 if bk else 3.9,3.1,2.2],16),pt(h));c.drawPath(ell(fx+2,-1.7-l,3.7,1.8),pt(RD_))
    leg(-15,-14,2.4,dk(RF,.28),1);leg(12,-14,5.4,dk(RF,.28))
    fill(c,smooth([(-23,-14+bob),(-22,-23+bob),(-12,-30+bob),(2,-29+bob),(15,-24+bob),(20,-17+bob),(14,-10+bob),(-2,-8+bob),(-16,-8+bob)],80),RF,4.5,.2);strokes(c,[[(-14+i*6,-25+bob+abs(i-1)),(-17+i*6,-21+bob),(-18+i*6,-16+bob)] for i in range(5)],dk(RF,.25),1.,.5)
    leg(-13,-14,0.,RF,1);leg(13,-14,pi,RF);c.save();c.translate(20,-22+bob);c.rotate(head);rhead(c,t);c.restore();c.restore()
def racwall(c,x,y,s,t,wk=0.,r=0.,h=0.):
    """flat against a wall, seen from behind: climbing up. x,y = middle of the body"""
    an(c,x,y,s,1,r);sw=1.6*sin(wk);rtail(c,[(-1,17),(-3-sw,28),(1-sw,37),(4-sw*2,45)],4.7)
    for sx in(-1,1):
        u=sin(wk+(0 if sx>0 else pi));c.drawPath(tube([(sx*6,-13),(sx*13,-18-u*2),(sx*12,-26-u*5)],[4.2,3.2,2.3],14),pt(dk(RF,.14)));c.drawPath(ell(sx*12,-28-u*5,2.7,3.4),pt(RD_));c.drawPath(tube([(sx*7,13),(sx*15,14+u*2),(sx*13,22+u*4)],[5,3.6,2.4],14),pt(dk(RF,.14)));c.drawPath(ell(sx*13.4,23+u*4,2.8,3.6),pt(RD_))
    fill(c,smooth([(-7,-20),(0,-22),(7,-20),(10.5,-6),(12,10),(7,20),(0,22),(-7,20),(-12,10),(-10.5,-6)],80),RF,4,.2);strokes(c,[[(-1+q,-12),(-1.6+q,0),(-1+q,12)] for q in(-5,0,5)],dk(RF,.25),1.,.45)
    c.save();c.translate(sw*.4,-25);c.rotate(h+sw*2);[fill(c,ell(q*6.2,-5.4,3,3.4),RF,1,.2) for q in(-1,1)];[c.drawPath(ell(q*6.2,-5.4,1.6,2),pt('C9B8B4')) for q in(-1,1)];fill(c,smooth([(-8,0),(-6,-7),(0,-9),(6,-7),(8,0),(5,5),(0,6.4),(-5,5)],50),RF,2,.2);[c.drawPath(ell(q*7,.6,1.7,3),pt(RL)) for q in(-1,1)];c.restore();c.restore()
def racfront(c,x,g,s,t,look=0.,b=None,paws=True):
    """sits and looks at us"""
    an(c,x,g,s);w_=sin(t*1.7)+.4*sin(t*3.1);rtail(c,[(11,-5),(20,-3.4),(25+1.2*w_,-7),(27+4*w_,-14-w_)],4.4);fill(c,smooth([(-12,0),(-14,-11),(-9,-22),(0,-26),(9,-22),(14,-11),(12,0)],60),RF,4,.2);c.drawPath(smooth([(-7,-1),(-7,-12),(0,-19),(7,-12),(7,-1)],40),pt(lt(RF,.28)))
    if paws:[(c.drawPath(tube([(q*7,-17),(q*6.4,-8),(q*5.4,-2.4)],[3.4,2.8,2.4],10),pt(dk(RF,.12))),c.drawPath(ell(q*5.4,-1.8,3.4,2),pt(RD_))) for q in(-1,1)]
    c.save();c.translate(look*1.6,-28+.3*sin(t*2.2));c.rotate(look*4);[fill(c,ell(q*8,-7.6,3.1,3.6,q*.3),RF,1,.2) for q in(-1,1)];[c.drawPath(ell(q*8,-7.2,1.7,2.1,q*.3),pt('C9B8B4')) for q in(-1,1)]
    fill(c,smooth([(-11.4,0),(-9,-7.4),(0,-9.6),(9,-7.4),(11.4,0),(7,6),(0,8.6),(-7,6)],60),RF,2.4,.2);[c.drawPath(smooth([(q*1.4,-5),(q*6,-6.6),(q*10.2,-3.4),(q*6,-3.8)],30),pt(RL)) for q in(-1,1)];[c.drawPath(smooth([(q*1.6,-2.4),(q*6,-4.2),(q*10.6,-.4),(q*8.6,4),(q*3.6,2.4)],40),pt(RD_)) for q in(-1,1)]
    c.drawPath(smooth([(-4.4,3.4),(-2,-.6),(0,-1.6),(2,-.6),(4.4,3.4),(0,8)],40),pt(RL));c.drawPath(ell(0,2.6,2.1,1.5),pt('1C1820'));c.drawLine(0,4,0,5.6,ln('6A6068',.7))
    for q in(-1,1):eye_(c,q*5.4+look*.9,-.8,1.6,bk_(t) if b is None else b);c.drawCircle(q*5.4+look*.9+.5,-1.4,.55,pt('FFFFFF'))
    c.restore();c.restore()
# ---------------------------------------------------------------- beaver, about 80 cm plus a flat tail
BV='7A4E32'
def beaver(c,x,g,s,t,f=1,wk=0.,hold=None,r=0.,h=BV,head=0.,gn=0.):
    an(c,x,g,s,f,r);bob=.8*sin(wk*2) if wk else .4*sin(t*2.);fill(c,smooth([(-30,-9),(-46,-7),(-62,-5.5),(-68,-3),(-62,-.6),(-46,-.6),(-30,-1.5)],50),'4A3A3A',2,.25);strokes(c,[[(-60+i*7,-5.4),(-57+i*7,-1)] for i in range(4)],'32262A',.9,.6)
    def leg(hx,ph,h_,bk=0):u=sin(wk+ph)*5 if wk else 0;l=max(0,cos(wk+ph))*2 if wk else 0;c.drawPath(tube([(hx,-10),(hx+u*.5,-5),(hx+u,-2.2-l)],[6.4 if bk else 4.4,4.6 if bk else 3.2,2.6],12),pt(h_));c.drawPath(ell(hx+u+(4 if bk else 2.4),-1.7-l,6.4 if bk else 4,1.9),pt('3A2A2C'))
    leg(-16,2.6,dk(h,.3),1);leg(18,5.6,dk(h,.3));fill(c,smooth([(-34,-9+bob),(-32,-23+bob),(-18,-34+bob),(0,-35+bob),(17,-29+bob),(28,-22+bob),(27,-11+bob),(14,-5+bob),(-10,-4+bob),(-28,-4+bob)],90),h,6,.24);strokes(c,[[(-24+i*8,-27+bob+abs(i-2)*1.2),(-27+i*8,-21+bob),(-28+i*8,-15+bob)] for i in range(6)],dk(h,.3),1.2,.5)
    leg(-13,0,h,1);leg(20,pi,h);c.save();c.translate(29,-21+bob);c.rotate(head+gn*2.2*sin(t*14));bhead(c,t,h);hold and hold(c);c.restore();c.restore()
def bhead(c,t,h=BV,b=None):
    fill(c,smooth([(-9,-4),(-5,-11),(4,-12.4),(12,-8),(17,-2.4),(16.4,3),(8,6.8),(-4,7)],60),h,2.6,.24);fill(c,ell(-1.6,-10.4,2.9,3.),dk(h,.18),.8,.2);c.drawPath(ell(12.6,1.2,4.6,3.8),pt(lt(h,.2)));c.drawPath(ell(17,-2.6,2.4,1.9),pt('231A20'));rect(c,14.6,4.,1.7,3.4,'F0B45A');eye_(c,6.4,-5.2,1.35,bk_(t+1.) if b is None else b)
def branch(c,L=70,h='8A6A44',lv=True):c.drawPath(tube([(-L*.45,2),(0,0),(L*.55,-4)],[2.2,1.9,1.2],12),pt(h));lv and [c.drawPath(ell(L*q,-3-6*(i%2)*0+(-5 if i%2 else 3),4.6,2.,.5 if i%2 else -.5),pt('6FA056')) for i,q in enumerate((.28,.36,.44,.52,.58))]
# ---------------------------------------------------------------- penguins: emperor 1.1 m, king .9 m
def penguin(c,x,g,s,t,f=1,kind='emp',wk=0.,r=0.,back_=False,fl=0.,look=0.,beak=0.,H=None,sh=True):
    """in profile, or from behind. wk = phase of the waddle"""
    H=H or(110 if kind=='emp' else 90);k=H/110.;tone='262C3E' if kind=='emp' else '56647E';dark='1C2030';ye='F2B63C' if kind=='emp' else 'F28A2E'
    an(c,x,g,s*k,f);w=4.6*sin(wk) if wk else .7*sin(t*1.5)
    for d in(-1,1):l=max(0,d*sin(wk))*4 if wk else 0;fx=(d*5+cos(wk)*d*4 if wk else d*5)+2;c.drawPath(smooth([(fx-7,-1-l),(fx-3,-5-l),(fx+6,-3.4-l),(fx+10,-.6-l),(fx,.4-l)],30),pt('2A2830'))
    c.rotate(w+r,0,0) if 0 else c.rotate(w+r)
    if back_:
        fill(c,smooth([(-13,-3),(-19,-26),(-20,-52),(-13,-80),(-8,-96),(0,-106),(8,-96),(13,-80),(20,-52),(19,-26),(13,-3)],90),tone,6,.2);c.drawPath(smooth([(-7,-90),(-6.4,-101),(0,-108),(6.4,-101),(7,-90),(0,-84)],40),pt(dark));[c.drawPath(ell(q*7.6,-90,1.7,6),pt(ye)) for q in(-1,1)]
        for q in(-1,1):c.save();c.translate(q*15,-72);c.rotate(-q*(6+fl*50+3*sin(t*1.4)));fill(c,smooth([(-3.6,0),(4,0),(5,22),(1.4,44),(-3.6,24)],40),dk(tone,.25),2,.2);c.restore()
        c.drawPath(poly([(-8,-4),(8,-4),(3,3),(-3,3)]),pt(dark));c.restore();return
    fill(c,smooth([(-9,-3),(-18,-22),(-20,-48),(-14,-74),(-8,-90),(0,-94),(8,-86),(13,-70),(19,-46),(18,-20),(10,-3)],90),tone,0,0);c.drawPath(smooth([(-1,-3),(-7,-20),(-7,-46),(-2,-68),(6,-82),(13,-70),(19,-46),(18,-20),(10,-3)],80),pt('F6F3EA'));c.drawPath(smooth([(4,-84),(11,-76),(15,-62),(8,-60),(0,-70)],40),pt('F7E3A0' if kind=='emp' else 'F6C060',.9));c.drawPath(poly([(-12,-6),(-21,.5),(-7,-1)]),pt(dark))
    c.save();c.translate(1,-90);c.rotate(look);fill(c,smooth([(-9,6),(-10,-6),(-4,-15),(5,-15.5),(11,-8),(10,0),(4,8),(-3,11)],60),dark,1.8,.2);c.drawPath(smooth([(-7,8),(-8,0),(-4,-5),(-1,1),(1,9),(-3,14)],40),pt(ye));c.save();c.translate(9,-7)
    if beak>0:c.save();c.rotate(9*beak);c.drawPath(smooth([(-1,1),(9,2.4),(16,4.6),(8,4.4),(-1,3.6)],24),pt('5A3A44'));c.restore()
    c.drawPath(smooth([(-2,-3),(8,-1.4),(17.5,3.6),(9,2.6),(-1,3)],30),pt('1C2030'));c.drawPath(smooth([(0,1.),(8,1.6),(15,3.6),(8,2.8)],20),pt('D97A5E' if kind=='emp' else 'F28A2E'));c.restore();eye_(c,5.4,-8,1.25,bk_(t+.7),'0E0E14' if kind!='emp' else '0E0E14');c.drawCircle(5.4,-8,1.75,ln('8E97AE',.5));c.restore()
    c.save();c.translate(-2,-72);c.rotate(8+fl*62+4*sin(t*1.4+.4)+(5*sin(wk) if wk else 0));fill(c,smooth([(-5,0),(4,0),(6,20),(2,45),(-5,26)],44),dk(tone,.22),2.4,.24);c.restore();c.restore()
def swimpeng(c,x,y,s,t,r=0.,f=1,kind='small',H=62):
    """swims under water, body flat; wings beat"""
    an(c,x,y,s*H/60,f,r);q=14*sin(t*5.);fill(c,smooth([(-30,1),(-18,-9),(4,-11),(20,-8),(27,-3),(24,4),(8,9),(-14,7)],60),'262C3E',0,0);c.drawPath(smooth([(-24,3),(-6,2),(16,1),(24,2),(8,9),(-14,7)],50),pt('F6F3EA'));c.drawPath(ell(23,-3,8,6.6),pt('1C2030'));c.drawPath(smooth([(24,1),(17,3),(14,-1),(19,-2)],20),pt('F6F3EA'));c.drawPath(poly([(29,-5),(38,-1.6),(29,.4)]),pt('8A3E3A'));eye_(c,25,-4.4,1.2);[c.drawPath(poly([(-28,-1),(-39,-4+q_),(-37,3+q_),(-28,4)]),pt('D9905E')) for q_ in(-2,4)];c.save();c.translate(5,-2);c.rotate(20+q);fill(c,smooth([(-4,0),(4,-1),(2,12),(-7,24),(-7,10)],30),'1C2030',2,.2);c.restore();c.restore()
# ---------------------------------------------------------------- octopus: body about 20 cm, arms about 60 cm
OC='C9694A'
def octopus(c,x,y,s,t,h=OC,f=1,sp=1.,look=0.,lift=0.):
    """rests on the bottom; sp = how wide the arms lie"""
    an(c,x,y,s,f);A=[(-46,-2,-14),(-33,3,-7),(-18,5,-3),(-6,6,2),(8,6,-2),(21,5,4),(36,2,10),(50,-4,16)]
    for i,(ax,ay,cu) in enumerate(A):
        q=4*sin(t*.9+i*1.3);P_=[(ax*.16,-9),(ax*.42*sp,-5+ay*.4+q*.2),(ax*.75*sp,ay-2+q*.35),(ax*sp,ay-5+q*.6),(ax*sp+cu*.55,ay-11+q),(ax*sp+cu*.25,ay-14+q)];c.drawPath(tube(P_,[5.4,4.6,3.4,2.4,1.5,.6],40),pt(dk(h,.06+.09*(i%2))));Q_=spline(P_,40);[c.drawCircle(float(Q_[j][0]),float(Q_[j][1]+1.2),max(.5,1.5-j*.03),pt(lt(h,.45),.75)) for j in range(8,34,4)]
    b=1+.03*sin(t*1.7);fill(c,smooth([(-9,-8),(-11,-17),(-17*b,-27),(-19*b,-39),(-11,-49),(2,-50),(12*b,-42),(13*b,-29),(11,-18),(11,-8),(0,-5)],80),h,4.4,.22);[c.drawPath(ell(-9+i*5.6%19,-41+(i*7.3)%20,1.2+(i%3)*.5,1.2),pt(lt(h,.3),.6)) for i in range(9)]
    for ex in(-6.4,7.4):fill(c,ell(ex,-18.4,4.2,3.9),lt(h,.14),1,.2);c.drawPath(ell(ex+look*.8,-18.6,2.7,2.2),pt('F2DDA0'));rect(c,ex+look*.9-1.9,-19.2,3.8,1.2,'1C1820')
    c.restore()
# ---------------------------------------------------------------- orangutan, adult male
OR_='A8532A'
def orang(c,x,g,s,t,f=1,hand=(22,-44),hand2=None,wound=0.,cover=0.,chew=0.,head=0.,b=None,sad=0.):
    """sits in profile with cheek pads; hand = where the near hand is (cm). Head centre at 14,-92. wound = small dark mark on the cheek"""
    an(c,x,g,s,f);d=dk(OR_,.28)
    def limb(P_,R_,h,hd=True):
        fill(c,tube(P_,R_,34),h,3,.22);Q_=spline(P_,16);n=len(Q_);[c.drawPath(poly(spline([tuple(Q_[i]),(Q_[i][0]-3,Q_[i][1]+7),(Q_[i][0]-2,Q_[i][1]+15)],6),False),ln(dk(h,.18),1.7,.7)) for i in range(2,n-3,2)]
        if hd:e,p=Q_[-1],Q_[-2];v=nz(np.array(e)-np.array(p));c.drawPath(tube([e,e+v*5,e+v*11],[4.6,4.4,2.6],10),pt('6A4640'))
    if hand2 is not None:sh_=np.array((10,-70));a,b_=ik_(sh_,np.array(hand2,float),46,44,-1);limb([sh_,a,b_],[9,7,5],d)
    limb([(-8,-14),(22,-24),(30,-6)],[12,9,5],d)
    fill(c,smooth([(-30,0),(-39,-22),(-36,-52),(-22,-76),(0,-84),(16,-74),(24,-50),(24,-20),(16,0)],90),OR_,9,.24);strokes(c,[[(-28+i*7,-66+abs(i-3)*4+j*18),(-32+i*7,-54+abs(i-3)*4+j*18),(-31+i*7,-42+abs(i-3)*4+j*18)] for i in range(8) for j in range(3) if j<2 or 0<i<5],d,1.8,.55)
    limb([(-14,-12),(16,-30),(26,-4)],[13,10,5.5],OR_)
    c.save();c.translate(10,-88+.5*sin(t*1.8));c.rotate(head);fill(c,smooth([(-18,6),(-20,-10),(-10,-23),(6,-25),(16,-16),(14,8),(4,18),(-10,16)],70),OR_,4,.24)
    fill(c,smooth([(-9,-14),(0,-23),(6,-19),(6,8),(0,17),(-9,10),(-13,-2)],60),'5A4240',3,.2)                      # cheek pad
    j=1.5*max(0,sin(t*7.))*chew;fill(c,smooth([(2,-16),(11,-17),(16,-9),(17,-3),(25,2),(26,7+j),(19,13+j),(6,14),(0,4)],70),'755650',2.6,.2);c.drawPath(poly(spline([(25.6,5.4),(19,7.6+j*.6),(13,6.4)],10),False),ln('3E2A2C',1.2));c.drawPath(ell(21.6,.6,1.1,.8),pt('3E2A2C'));c.drawPath(poly(spline([(9,-13),(14,-13.6),(17,-10.6)],8),False),ln('4A3432',2.6));eye_(c,13.4,-8.6,1.5,max(sad*.0,bk_(t)) if b is None else b)
    strokes(c,[[(4+i*3.2,12+j*.7),(5+i*3.2,20+j*.7),(7+i*2.8,27-abs(i-2)*2+j*.7)] for i in range(6)],lt(OR_,.1),2.6,.95)
    if wound>0:c.drawPath(ell(6.6,1.5,2.5*wound,1.3*wound,.6),pt('4A1E26'))
    if cover>0:[c.drawPath(ell(6.4+dx,1.4+dy,3.2*cover,1.9*cover,a),pt(h)) for dx,dy,a,h in((-1,0,.5,'4E7A3E'),(1.4,1,-.3,'5E8E48'),(.4,-1.6,.1,'6E9E54'))]
    c.restore();sh_=np.array((-4,-72));a,b_=ik_(sh_,np.array(hand,float),47,45,-1);limb([sh_,a,b_],[10.5,8,5.4],lt(OR_,.05));c.restore();return b_
def ik_(a,b,l1,l2,s):return man.ik(a,b,l1,l2,s)
def liana(c,x,y,s,t,n=7,h='5E9A4A'):
    """a hanging climbing plant with pairs of oval leaves"""
    G(c,x,y,s,2.*sin(t*.8));P_=spline([(0,-60),(8,40),(-6,130),(6,210)],50);c.drawPath(poly(P_,False),ln('6E7A3E',5))
    for i in range(n):
        p=P_[int(6+i*42/max(1,n-1))]
        for d in(-1,1):c.save();c.translate(float(p[0]),float(p[1]));c.rotate(d*(38+3*sin(t+i)));c.scale(d,1);fill(c,smooth([(0,0),(16,-10),(38,-9),(54,2),(36,10),(14,9)],30),mixc(h,'8EC46A',.25*(i%2)),2,.2);c.drawLine(4,0,44,1,ln(dk(h,.2),2));c.restore()
    c.restore()
# ---------------------------------------------------------------- humpback whales
WH='3E4C62'
def humptop(c,x,y,L,r,t,sk=0.,a=1.,h=WH):
    """from above. L = length in pixels, nose to the right, r = direction; sk 0..1 = pale patches on the skin"""
    G(c,x,y,L/100.,r);c.saveLayerAlpha(None,int(255*a)) if a<1 else c.save();q=3*sin(t*1.3)
    for d in(-1,1):c.drawPath(smooth([(22,d*8),(14,d*16),(0,d*26+q*d*.6),(-9,d*32+q*d),(-5,d*24+q*d*.5),(9,d*12),(14,d*7)],50),pt(lt(h,.2)))
    c.drawPath(smooth([(-38,0),(-46,-2-q*.2),(-57,-14),(-55,-5),(-52,0),(-55,5),(-57,14),(-46,2-q*.2)],50),pt(dk(h,.1)));fill(c,smooth([(50,0),(44,-6),(30,-9),(10,-10),(-14,-7),(-34,-2.6),(-42,0),(-34,2.6),(-14,7),(10,10),(30,9),(44,6)],90),h,2.6,.2);c.drawPath(poly([(-8,0),(-18,-1.7),(-19,0),(-18,1.7)]),pt(dk(h,.3)));[c.drawCircle(38-3.4*(i//3),(-3.,0,3.)[i%3],.8,pt(lt(h,.3))) for i in range(12)];c.drawPath(ell(24,-1.1,1.6,.7),pt('1C2030'));c.drawPath(ell(24,1.1,1.6,.7),pt('1C2030'))
    if sk>0:[c.drawPath(ell(30-i*7.1,(-3.6,3.,-1.,2.6,-2.4)[i%5]*(1-.055*i),2.6-(i%3)*.5,1.7,i),pt('B9B49A',.75*sk)) for i in range(9)]
    c.restore();c.restore()
def blow_(c,x,y,s,u):
    if 0<u<1:[c.drawCircle(x+(i-3)*13*s*(.4+u)+sin(i*2)*8*s,y-(40+i%4*34)*s*sm(u*1.8),(12+18*u)*s,pt('F4FAFF',.55*(1-u))) for i in range(8)]
def whaleback(c,x,y,m,t,f=1,L=14.,sk=0.,ph=0.,h=WH):
    """what is seen from the bank: back with the small fin, rising and sinking slowly. m = pixels per metre, y = water line"""
    u=.5+.5*sin(t*.9+ph);w=L*.46*m;hh=L*.10*m*(.45+.55*u);c.save();c.clipRect(skia.Rect.MakeLTRB(-50,-50,1970,float(y)));c.save();c.translate(float(x),float(y));c.scale(f,1);fill(c,smooth([(-w*.56,hh*.5),(-w*.3,-hh*.55),(-w*.08,-hh*.9),(w*.18,-hh),(w*.42,-hh*.62),(w*.56,hh*.4)],70),h,hh*.18,.22);c.drawPath(smooth([(-w*.25,-hh*.6),(-w*.2,-hh*.95),(-w*.165,-hh*1.06),(-w*.12,-hh*.8)],24),pt(dk(h,.12)))
    if sk>0:[c.drawPath(ell(w*(-.2+.12*i),-hh*(.35+.3*(i%2)),w*.035,hh*.09,i),pt('B9B49A',.75*sk)) for i in range(5)]
    c.restore();c.restore();[c.drawPath(ell(x,y+3+6*i,w*(.62+.12*i),5+2*i),ln('E4F2F6',3,.5-.13*i)) for i in range(3)];return x+f*w*.40,y-hh*.6,u
# ---------------------------------------------------------------- crow, about 45 cm long
CR='23263A'
def crow(c,x,g,s,t,f=1,caw=0.,bandk=None,look=0.,peck=0.,r=0.):
    """stands; x,g = where the feet are"""
    an(c,x,g,s,f);[c.drawLine(q,-13,q+1,-1,ln('16182A',1.5)) for q in(-1,4)];[c.drawPath(poly([(q-3,0),(q+1,-1.4),(q+5.4,0)],False),ln('16182A',1.3)) for q in(-1,4)]
    if bandk:c.drawLine(4.4,-8.6,4.6,-5.4,ln(bandk,3.4))
    c.translate(1,-13);c.rotate(-8+r+peck);b=.4*sin(t*2.6);c.drawPath(poly([(-13,-6),(-31,2.6),(-30,6),(-12,1)]),pt(dk(CR,.3)));fill(c,smooth([(-16,-3),(-10,-12+b),(3,-16+b),(13,-14),(15,-7),(9,0),(-2,3),(-12,2)],70),CR,2.4,.2);fill(c,smooth([(8,-12),(-2,-13),(-13,-7),(-26,2),(-12,0),(2,-2)],50),lt(CR,.10),1.6,.2);strokes(c,[[(-2,-9),(-11,-5),(-20,0)],[(1,-6),(-8,-3),(-14,-1)]],lt(CR,.28),.8,.6)
    c.save();c.translate(13,-16);c.rotate(look-caw*10);fill(c,smooth([(-6,3),(-5,-4),(1,-6.6),(6.6,-3.6),(6,2),(0,5)],50),CR,1.4,.2);k=caw*(.5+.5*abs(sin(t*9)));c.save();c.rotate(-10*k);c.drawPath(smooth([(4.6,-4.),(11,-3.4),(17.6,.6),(11,.4),(5,.4)],30),pt('12131F'));c.restore();c.save();c.rotate(16*k);c.drawPath(smooth([(4.6,.2),(11,.4),(15.6,1.6),(10,2.6),(5,2.4)],24),pt('1C1E2E'));c.restore();eye_(c,2.6,-2.2,1.05,bk_(t+x*.01),'0A0A12');c.drawCircle(3,-2.6,.4,pt('FFFFFF'));c.restore();c.restore()
def crowfly(c,x,y,s,t,f=1,ph=0.,r=0.):
    an(c,x,y,s,f,r);w=sin(t*8.5+ph);c.drawPath(poly([(-14,-1),(-31,-3),(-32,4),(-13,3)]),pt(dk(CR,.25)));c.drawPath(smooth([(6,-2),(-2,-12*w-3),(-10,-34*w-4),(-20,-38*w-3),(-14,-12*w),(-8,1)],40),pt(lt(CR,.12)));fill(c,smooth([(-16,0),(-4,-6),(9,-6),(15,-2),(9,4),(-5,5)],50),CR,2,.2);c.drawCircle(15,-4,5,pt(CR));c.drawPath(poly([(18,-6),(28,-2.6),(18,-1)]),pt('12131F'));eye_(c,16.6,-5,.9,0,'E9EDF6');c.drawPath(smooth([(8,-2),(4,-15*w-3),(-2,-40*w-2),(-14,-47*w),(-9,-16*w+1),(-6,3)],40),pt(lt(CR,.04)));c.restore()
# ---------------------------------------------------------------- beluga of 4.23 m with a harness
BEL=smooth([(208,4),(202,-14),(188,-34),(160,-42),(132,-38),(80,-46),(10,-46),(-70,-34),(-140,-13),(-182,-1),(-180,6),(-130,17),(-50,36),(40,44),(110,40),(160,30),(196,20)],120)
def beluga(c,x,y,s,t,f=1,r=0.,harn=1.,mouth=0.,water=None):
    """from the side, nose to the right; x,y = middle"""
    an(c,x,y,s,f,r);h='EEF1F2';q=5*sin(t*1.6);c.drawPath(smooth([(-172,2),(-196,-4+q),(-214,-28+q),(-206,-4+q),(-210,20+q),(-194,10+q)],50),pt('D3DADF'))
    c.drawPath(smooth([(78,28),(66,52),(46,66+q),(36,60+q),(48,36),(60,24)],40),pt('CBD4DA'))
    fill(c,smooth([(208,4),(202,-14),(188,-34),(160,-42),(132,-38),(80,-46),(10,-46),(-70,-34),(-140,-13),(-182,-1),(-180,6),(-130,17),(-50,36),(40,44),(110,40),(160,30),(196,20)],120),h,11,.16);c.drawPath(poly(spline([(20,-46),(-20,-45),(-60,-37)],12),False),ln('C6CFD6',5,.8))
    c.drawPath(poly(spline([(206,8),(188,14),(166,10)],12),False),ln('8E9AA6',3));eye_(c,158,-5,3.4,bk_(t),'23262E');c.drawPath(ell(128,-41,4.5,2),pt('A9B4BC'))
    if harn>0:c.save();c.clipPath(BEL,skia.ClipOp.kIntersect,True);harness(c);c.restore()
    c.restore()
def harness(c):
    k='3A3E4A'
    for a in(96,20):c.drawPath(poly(spline([(a+4,-46),(a+14,-20),(a+14,12),(a+2,42)],16),False),ln(k,11));c.drawPath(poly(spline([(a+4,-46),(a+14,-20),(a+14,12),(a+2,42)],16),False),ln('5A6070',3))
    c.drawPath(poly(spline([(108,-8),(70,-12),(34,-10)],10),False),ln(k,10));rr(c,60,-23,24,20,3,pt('8E97A6'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(64,-19,16,12),2,2),ln('5A6070',2.4))
# ---------------------------------------------------------------- leopard seal, about 3 m
LS='7C8794'
def lseal(c,x,y,s,t,f=1,r=0.,mouth=0.,carry=None,bend=1.):
    """swims under water, nose to the right; x,y = middle"""
    an(c,x,y,s,f,r);w=lambda u:bend*9*sin(t*1.5+u*2.6)*(.25+u);S_=[(150-300*u,w(u)-2) for u in np.linspace(0,1,14)];R_=np.interp(np.linspace(0,1,14),[0,.07,.16,.24,.42,.66,.86,1.],[9,15,17,16,29,23,10,4])
    e=S_[-1];[c.drawPath(smooth([(e[0]+6,e[1]),(e[0]-22,e[1]+d*7),(e[0]-44,e[1]+d*17+w(1.1)*.4),(e[0]-34,e[1]+d*3)],24),pt(dk(LS,.16+.1*(d>0)))) for d in(-1,1)]
    c.save();c.translate(46,16+w(.35));c.rotate(26+10*sin(t*1.5));fill(c,smooth([(8,-6),(-6,8),(-30,30),(-54,42),(-48,28),(-22,4),(-8,-10)],44),dk(LS,.2),3,.2);c.restore()
    if mouth>0:c.save();c.translate(118,w(.08)+8);c.rotate(20*mouth);fill(c,smooth([(-6,-4),(18,-5),(40,-3),(37,4),(16,8),(-6,8)],40),'C4CBD0',2,.2);c.drawPath(smooth([(0,-4),(20,-5),(37,-3),(18,1)],30),pt('A8606A'));c.restore()
    P_=tube(S_,R_,70);fill(c,P_,LS,8,.2,extra=lambda c:([c.drawPath(smooth([(a[0],a[1]+q*.22) for a,q in zip(S_,R_)]+[(a[0],a[1]+q*1.3) for a,q in list(zip(S_,R_))[::-1]],80),pt('C9D0D4'))],[c.drawPath(ell(132-(i*37)%230,w((i*37)%230/300.)+(-13+(i*17)%30),2.4+(i%3),1.7+(i%2)),pt(('4E5866','5E6876')[i%2],.75)) for i in range(34)]))
    q=w(.03);c.drawPath(ell(157,q-7,3.4,2.4),pt('23262E'));c.drawPath(poly(spline([(158,q+4),(140,q+9-2*mouth),(120,q+5)],12),False),ln('4A4E5A',2.2));eye_(c,130,q-7,2.6,bk_(t),'14141C');strokes(c,[[(152,q+1+i*1.6),(146,q+6+i*3),(140,q+9+i*4)] for i in range(3)],'EEF1F2',.6,.7);carry and carry(c,q);c.restore()
def sealface(c,x,y,s,t,mouth=0.):
    """very close and from the front: a broad head; no teeth marks, no blood"""
    G(c,x,y,s);b=6*sin(t*1.4);c.translate(0,b);fill(c,smooth([(-420,520),(-400,200),(-330,-60),(-200,-240),(0,-300),(200,-240),(330,-60),(400,200),(420,520)],90),LS,40,.24)
    [c.drawPath(ell(-330+(i*83)%660,-170+(i*61)%420,13+(i%4)*4,10+(i%3)*3),pt('56606E',.7)) for i in range(32)];m=mouth
    if m>0:
        c.drawPath(smooth([(-200,20),(-120,-40),(0,-62),(120,-40),(200,20),(190,120+190*m),(110,200+230*m),(0,220+240*m),(-110,200+230*m),(-190,120+190*m)],90),pt('C4CBD0'));c.drawPath(smooth([(-168,34),(-90,-4),(0,-14),(90,-4),(168,34),(150,110+170*m),(80,170+200*m),(0,186+205*m),(-80,170+200*m),(-150,110+170*m)],90),pt('8A3F50'));c.drawPath(smooth([(-120,60),(0,40),(120,60),(100,120+120*m),(0,150+140*m),(-100,120+120*m)],60),pt('4A1C30'));c.drawPath(smooth([(-70,150+150*m),(0,110+110*m),(70,150+150*m),(0,176+180*m)],40),pt('C9707E'))
        for q in(-1,1):
            for dx,dy,L in((104,2,54),(140,26,34),(62,-6,26)):c.drawPath(poly([(q*(dx-13),dy),(q*(dx+13),dy+3),(q*dx,dy+L*min(1,m*1.6))]),pt('F6F2E4'))
            c.drawPath(poly([(q*82,168+195*m),(q*108,158+185*m),(q*94,120+165*m)]),pt('F6F2E4'))
    fill(c,smooth([(-190,40),(-150,-70),(-60,-130),(60,-130),(150,-70),(190,40),(90,16),(0,6),(-90,16)],70),lt(LS,.12),14,.2);[c.drawPath(ell(q*36,-92,20,13,q*.5),pt('23262E')) for q in(-1,1)];[(c.drawCircle(q*182,-150,31,pt('14141C')),c.drawCircle(q*182+9,-161,9,pt('FFFFFF'))) for q in(-1,1)];[c.drawLine(q*90,-36+i*18,q*(250+i*10),-60+i*44,ln('EEF1F2',3,.6)) for q in(-1,1) for i in range(4)];c.restore()
# ================================================================ places
def pfn(c,x,y,r,h):rr(c,x-r,y-r,2*r,2*r,r,pt(h))
# ---- 1 / opening: the tower. A storey is 3.8 m
ST_=3.8
def cityb(c,t,x=1720,y=330,n=4,h='4A5478'):
    """birds that circle slowly beside the tower"""
    for i in range(n):
        a=t*.8+i*1.4;X=x+(110+14*i)*cos(a);Y=y+(70+9*i)*sin(a)+20*i;w=20+3*(i%2);f=9*sin(t*6+i*1.7);c.drawPath(poly(spline([(X-w,Y-f),(X-w*.4,Y-6-f*.3),(X,Y),(X+w*.4,Y-6-f*.3),(X+w,Y-f)],14),False),ln(h,5))
def tower(c,t,y0,m,n=0.,edge=1500,nums=False,wx=0.,sky_=True):
    """the front of a pale stone office tower. y0 = height in metres at the middle of the picture, m = pixels per metre, n = night"""
    f=lambda a:mixc(a,'141B3C',n*.72);Y=lambda h:540-(h-y0)*m
    if sky_:
        sky(c,[(0,f('7F9CC8')),(260,f('A9B4D0')),(520,f('D9BFC0')),(760,f('F0CDA8'))]);n>.4 and [c.drawCircle((i*197)%1920,(i*113)%560,2+(i%3)*.6,pt('FFFFFF',.7)) for i in range(60)]
        clouds(c,t,26,60,f('E6D3DC'),.8,n=6,s0=120);cityb(c,t)
        g=Y(0);k=.35                                                            # the town stands far behind and below
        base_y=min(1500,760+y0*3.2)
        for i in range(15):
            x=edge-30+i*52;hh=70+(i*53)%130;rect(c,x,base_y-hh,46,1200,f(('8E9ABC','7F8BB0','9AA3C0')[i%3]));[rect(c,x+8+16*(j%2),base_y-hh+14+22*(j//2),8,11,'FFD98A' if n>.4 and (i+j)%3 else f('B9C3DA')) for j in range(6)]
    c.save();c.clipRect(skia.Rect.MakeLTRB(-20,-20,edge,1100));c.drawPaint(pt(f('D8C9B4')));lo=int((y0-560/m)/ST_)-1;hi=int((y0+560/m)/ST_)+2
    pw=3.4*m
    for q in range(max(lo,0),min(hi,25)):
        yb=Y(q*ST_+1.);[c.drawLine(-20,Y(q*ST_+z),edge,Y(q*ST_+z),ln(f('C6B59E'),max(1.5,.02*m))) for z in(.35,1.9,2.9,3.6)]
        for i in range(-1,int(edge/pw)+2):
            x=wx+i*pw+pw*.28;w,h=1.45*m,1.95*m
            if q==0:continue
            rect(c,x-.1*m,yb-h-.12*m,w+.2*m,h+.12*m,f('BBA88F'));lit=n>.4 and (i*7+q*5)%6==0;rect(c,x,yb-h,w,h,'FFD98A' if lit else f('6E86A6'));c.drawPath(poly([(x,yb-h),(x+w*.55,yb-h),(x,yb-h*.35)]),pt('FFFFFF',.16));rect(c,x+w/2-.03*m,yb-h,.06*m,h,f('5E5A62'));rect(c,x,yb-h*.62,w,.06*m,f('5E5A62'))
            pass
        if q:rect(c,-20,yb,edge+20,.17*m,f('EFE4D2'));rect(c,-20,yb+.17*m,edge+20,.10*m,f('A8957E'))
    top=Y(25*ST_)
    if top>-20:c.restore();c.save();rect(c,-20,-20,edge+20,top+20,f('7F9CC8')) if 0 else None
    c.restore();c.drawRect(skia.Rect.MakeLTRB(edge-.35*m,max(-20,Y(25*ST_)),edge,1100),pt(f('B09C84')))
    return Y
def ledge_y(Y,q):return Y(q*ST_+1.)
def niche(c,t,x=1180,g=600,s=1.):
    """the wall of a low building with a niche"""
    rect(c,-20,-206,1960,1186,'C9A78A');[c.drawLine(-20,40+i*62,1940,40+i*62,ln('B8967A',4)) for i in range(-4,14)];[c.drawLine(((j*170)+(i%2)*85),40+i*62,((j*170)+(i%2)*85),102+i*62,ln('B8967A',4)) for i in range(-4,13) for j in range(13)]
    G(c,x,g,s);rr(c,-190,-250,380,262,10,pt('8E7058'));rect(c,-172,-232,344,232,'6E5444');rect(c,-172,-232,344,40,'5A4438')
    with part(c,'sill') as k:rect(k,-214,0,428,26,'E6D3BA')
    rect(c,-214,26,428,12,'A88A70');c.restore()
def street(c,y=900,t=None):
    rect(c,-20,y,1960,300,'8E93A2');rect(c,-20,y,1960,22,'C9CDD6')
    if t is not None:streettree(c,1812,y+14,t)
def streettree(c,x,g,t):
    """a young street tree in front of the wall; the wind moves it"""
    b=lambda k:(16+4*sin(t*.5))*sin(t*1.15+k)*.5+5*sin(t*2.3+k*2);rect(c,x-46,g-6,92,14,'6E6A62');c.drawPath(tube([(x,g),(x+3,g-190),(x+b(0)*.5,g-380)],[13,10,6],20),pt('6E5444'))
    for i,(dx,dy,q,k) in enumerate(((-62,-350,78,'5E8A50'),(58,-368,84,'5E8A50'),(0,-300,70,'568048'),(-36,-446,80,'6E9A5A'),(46,-462,76,'6E9A5A'),(4,-398,92,'7DA864'))):c.drawCircle(x+dx+b(i*.35)*(1+(-dy-300)/160),g+dy+3*sin(t*1.6+i),q,pt(k))
def plank(c,a,b,w=9,h='D9B277'):
    P_=[np.array(a,float),np.array(b,float)];u=nz(P_[1]-P_[0]);c.drawPath(poly([tuple(P_[0]+np.array([-u[1],u[0]])*w),tuple(P_[1]+np.array([-u[1],u[0]])*w),tuple(P_[1]-np.array([-u[1],u[0]])*w),tuple(P_[0]-np.array([-u[1],u[0]])*w)]),pt(h));c.drawLine(*map(float,(*(P_[0]+np.array([-u[1],u[0]])*w*.6),*(P_[1]+np.array([-u[1],u[0]])*w*.6))),ln(dk(h,.2),w*.5))
    for q in(.33,.66):p=lerp(P_[0],P_[1],q);[c.drawPath(poly([tuple(p-u*26-np.array([-u[1],u[0]])*w*1.2),tuple(p+u*26-np.array([-u[1],u[0]])*w*1.2),tuple(p+u*26+np.array([-u[1],u[0]])*w*1.2),tuple(p-u*26+np.array([-u[1],u[0]])*w*1.2)]),pt(dk(h,.12)))]
def trap(c,x,g,s,op=1.,back_=True,front=True):
    """a cage trap of 1 m; opening on the left; op=1 door up"""
    an(c,x,g,s);k='6A7384'
    if back_:rect(c,-52,-3,104,3,k);[c.drawLine(q,-38,q,-2,ln(dk(k,.2),1.1,.6)) for q in range(-40,53,8)];c.drawPath(ell(34,-5,8,3.2),pt('D9DEE6'));c.drawPath(ell(34,-7,6,2.4),pt('A8603E'))
    if front:[c.drawLine(q,-38,q,0,ln(k,1.5)) for q in(-52,-26,0,26,52)];[c.drawLine(-52,y,52,y,ln(k,1.5)) for y in(-38,-26,-13,-1)];c.drawLine(-52,-38-34*op,-52,-4-34*op,ln('4A5262',3.2));[c.drawLine(-52,-36-34*op+i*9,-46,-36-34*op+i*9,ln('4A5262',1.4)) for i in range(0)]
    c.restore()
# ---- 10
def stream(c,t,y=700,houses_=True):
    sky(c,[(0,'8FC4E0'),(240,'B5DAE8'),(460,'E2EEE6')]);clouds(c,t,8,120,n=4,s0=130);[wavy(c,560+i*34,h,34-8*i,.0024+.0006*i,1.3*i+.4) for i,h in enumerate(('8FB0B0','7AA58E'))];[fir(c,60+i*118,652+10*sin(i*2.1),.72+.12*(i%3),('4E7F62','3F7058')[i%2],t) for i in range(17)];rect(c,-20,650,1960,500,'9CC27A')
def brook(c,t,y0=820,y1=930):
    c.drawPath(poly(spline([(-40,y0),(480,y0-24),(1000,y0+8),(1500,y0-20),(1980,y0)],50)[:].tolist()+spline([(1980,y1+6),(1500,y1-10),(1000,y1+20),(480,y1-6),(-40,y1+8)],50)[:].tolist()),pt('5FA8C4'));[c.drawPath(poly(spline([((i*233+t*40)%2000-60,y0+22+(i*29)%(y1-y0-34)),((i*233+t*40)%2000-20,y0+17+(i*29)%(y1-y0-34)),((i*233+t*40)%2000+30,y0+22+(i*29)%(y1-y0-34))],8),False),ln('A9DAE6',4,.8)) for i in range(15)]
def cabin(c,x,g,s,h='C98A5E',rf='7A4438'):
    G(c,x,g,s);w,H_=900,520;rect(c,-w/2,-H_,w,H_,h);[c.drawLine(-w/2,-H_+i*52,w/2,-H_+i*52,ln(dk(h,.12),5)) for i in range(1,10)];c.drawPath(poly([(-w/2-60,-H_),(0,-H_-300),(w/2+60,-H_)]),pt(rf));c.drawPath(poly([(-w/2-60,-H_),(0,-H_-300),(0,-H_-258),(-w/2-8,-H_)]),pt(dk(rf,.2)));rr(c,-90,-455,200,455,6,pt('6E4030'));c.drawCircle(80,-215,10,pt('E8C27A'));[(rect(c,q-14,-394,210,198,'F4EBD6'),rect(c,q,-380,182,170,'8FC4DA'),rect(c,q+86,-380,10,170,'F4EBD6')) for q in(-370,190)];c.restore()
def van48(c,x,g,s,f=1,op=True):
    """a moving van of the forties, about 6 m"""
    G(c,x,g,s);c.scale(f,1);shade_(c,0,0,680,40,.22);h='3E7A86';rr(c,-660,-600,860,520,20,pt(h));rect(c,-640,-420,820,40,lt(h,.35));text(c,'MOVING',-230,-240,120,'F4EBD6') if f>0 else None;c.drawPath(smooth([(200,-80),(200,-470),(330,-480),(440,-330),(600,-290),(640,-200),(640,-80)],60),pt(dk(h,.12)));c.drawPath(poly([(236,-440),(330,-440),(410,-320),(236,-320)]),pt('BFE0EA'));rect(c,-660,-110,1300,40,'2E3444');[(c.drawCircle(q,-70,78,pt('23263A')),c.drawCircle(q,-70,36,pt('C9D2DA'))) for q in(-440,440)];op and rect(c,-690,-590,30,500,'23404A');c.restore()
def office48(c,t):room(c,t,'A9B08C','9EA680','7A5638',860,150);window_(c,1440,190,300,330,lambda c:(rect(c,1430,180,330,350,'BFE0EA'),wavy(c,440,'7AA58E',20,.01),[fir(c,1450+i*60,540,.6,'4E7F62',0) for i in range(6)]))
def crate_(c,x,g,s,op=0.,back_=True,front=True,h='C08A52',wil=False):
    """wooden box, about 80 cm. The lid is in two halves that hinge at the bottom of the sides: op=1 lies flat on the ground"""
    an(c,x,g,s)
    if back_:rect(c,-40,-44,80,44,dk(h,.35))
    if front:
        rect(c,-41,-30 if op>.2 else -46,82,30 if op>.2 else 46,h);[c.drawLine(-41,y,41,y,ln(dk(h,.22),1.4)) for y in(-10,-20)+(() if op>.2 else(-32,))]
        for q in(-1,1):c.save();c.translate(q*41,-1);c.rotate(q*90*op);rect(c,-2.4,-46,4.8,46,lt(h,.1));c.drawCircle(0,-1.6,2.2,pt('6A7080'));c.restore()
        [c.drawRect(skia.Rect.MakeXYWH(q-2,-12,4,3),pt(dk(h,.45))) for q in(-24,-8,8,24)]
    c.restore()
def chute(c,x,y,s,t,box_=True,sw=4.):
    """one parachute with a box under it; x,y = top"""
    G(c,x,y,s,sw*sin(t*1.1));c.drawPath(smooth([(-170,110),(-150,30),(-80,-30),(0,-46),(80,-30),(150,30),(170,110),(118,92),(60,112),(0,94),(-60,112),(-118,92)],90),pt('F2EBDC'));[c.drawPath(smooth([(q*.55,102),(q*.5,20),(0,-46),(q*.95,20),(q,102)],40),pt('D9CDB6',.8)) for q in(-118,60)];[c.drawLine(q,104,q*.13,318,ln('7A6A5A',3.4)) for q in(-168,-60,60,168)]
    if box_:rect(c,-46,318,92,54,'C08A52');[c.drawLine(-46,318+i*18,46,318+i*18,ln('9A6A3E',4)) for i in(1,2)];rect(c,-46,312,92,9,'8A5E36')
    c.restore()
def lake10(c,t):
    sky(c,[(0,'E0A98E'),(240,'EFC6A0'),(460,'F6E0BE')]);[peak(c,x,650,w,h,k,.35,i+3) for i,(x,w,h,k) in enumerate(((330,900,330,'8A8FB0'),(980,1100,400,'7C86AA'),(1620,900,320,'8A8FB0')))];[fir(c,30+i*105,668+8*sin(i),.6+.14*(i%3),('3F6E62','355F58')[i%2],t) for i in range(19)];rect(c,-20,660,1960,300,'6E9CB0');[c.drawPath(ell((i*271+t*10)%2000-40,686+(i*47)%220,60+20*(i%3),4),pt('F6DDBE',.45)) for i in range(18)];c.drawPath(poly([(-20,940)]+[(x,930+14*sin(x*.006)) for x in range(0,1960,60)]+[(1960,1100),(-20,1100)]),pt('86A865'))
def dam(c,x,y,s,k=1.):
    G(c,x,y,s);g=np.random.default_rng(5)
    for i in range(int(64*k)):a=g.uniform(-24,24);px=g.uniform(-280,280);py=-g.uniform(0,86)*(1-(px/310)**2);G(c,px,py,1,a);rr(c,-62,-7,124,13,6,pt(('7A5638','8E6844','6A4A34','A07A50')[i%4]));c.restore()
    c.restore()
# ---- 9
def aqua(c,t,n=0.):
    f=lambda a:mixc(a,'10203E',n);room(c,t,f('3E6A7E'),f('386274'),f('5E6E7A'),800,160);[c.drawLine(-20,800+60*i,1940,800+60*i,ln(f('52616C'),4)) for i in range(1,6)]
def tank9(c,x,g,s,t,water=1.,gap=0.,inside=None,w=300,h=200):
    """a tank of about 1.4 m on a stand. gap = how far the mesh lid stands open (cm)"""
    an(c,x,g,s);rect(c,-w/4,-70,w/2,70,'5A4A44');[rect(c,-w/4+4+i*(w/2-8)/3+1,-62,(w/2-8)/3-3,54,'6E5C52') for i in range(3)]
    y0=-70;H_=h/2;X=w/4;rect(c,-X,y0-H_,2*X,H_,'9FD0DC',.5);c.save();c.clipRect(skia.Rect.MakeLTRB(-X,y0-H_,X,y0));rect(c,-X,y0-H_*.86,2*X,H_,'4E9AB4');c.drawPath(poly([(x_,y0-H_*.86+1.2*sin(x_*.12+t*1.6)) for x_ in np.linspace(-X,X,26)],False),ln('BFE8F0',1.4))
    rect(c,-X,y0-6,2*X,6,'C9B58A');[c.drawPath(ell(-X+12+i*21,y0-5,8+3*(i%2),4+2*(i%3)),pt(('8A7F78','A59A88')[i%2])) for i in range(int(2*X/21))];weed(c,-X*.7,y0-5,34,1.6,t,0.,1.8) if 0 else [c.drawPath(poly(spline([(-X*.72+q*5,y0-4),(-X*.72+q*5+2*sin(t+q),y0-22),(-X*.72+q*6+4*sin(t*.9+q),y0-42)],10),False),ln('4E8A5E',3)) for q in range(3)]
    inside and inside(c);c.restore();c.drawRect(skia.Rect.MakeLTRB(-X,y0-H_,X,y0),ln('D9E6EC',2.6));c.drawLine(-X+6,y0-H_+8,-X+6,y0-14,ln('FFFFFF',1.6,.6))
    c.save();c.translate(-X,y0-H_-1.6);c.rotate(-gap);rect(c,-2,-3.2,2*X+4,4.4,'3E4654');[c.drawLine(i*8+2,-2.8,i*8+2,.8,ln('6A7486',.9)) for i in range(int(2*X/8))];c.restore();c.restore()
def drain(c,x,y,s):G(c,x,y,s);c.drawPath(ell(0,0,70,24),pt('2A3440'));c.drawPath(ell(0,0,70,24),ln('8E9AA6',9));[c.drawLine(q,-18,q,18,ln('8E9AA6',6)) for q in(-30,0,30)] if 0 else None;c.restore()
def trail(c,P_,k,t,w=26):
    if k<=0:return
    q=spline(np.array(P_,float),60);n=max(2,int(60*min(1,k)));g=np.random.default_rng(3);[c.drawPath(ell(q[i][0]+g.uniform(-9,9),q[i][1]+g.uniform(-4,4),w*(.8+.6*g.uniform()),w*.30),pt('9CC4D4',.62)) for i in range(0,n)];[c.drawPath(ell(q[i][0]-6,q[i][1]-3,w*.4,w*.07),pt('FFFFFF',.7)) for i in range(2,n,7)]
def napier(c,t,n=0.):
    f=lambda a:mixc(a,'16244A',n);sky(c,[(0,f('9CC4DC')),(240,f('C2DDE6')),(480,f('E6EEE6'))]);clouds(c,t,8,130,n=4);rect(c,-20,560,1960,560,f('4E8FAE'));[c.drawPath(ell((i*283+t*14)%2050-60,590+(i*61)%330,70+20*(i%3),5),pt(f('A9D6E4'),.6)) for i in range(26)];c.drawPath(poly([(-20,900)]+[(x,880+12*sin(x*.005)) for x in range(0,1960,60)]+[(1960,1100),(-20,1100)]),pt(f('8E8A84')))
# ---- 8
def nzbeach(c,t,gray=0.):
    f=lambda a:mixc(a,'A9B0B8',gray);sky(c,[(0,f('9CC0DA')),(220,f('BDD6E4')),(430,f('E3EAE6'))]);clouds(c,t,9,110,n=5,s0=140);c.drawPath(smooth([(-60,560),(60,470),(260,500),(420,556),(420,600),(-60,600)],50),pt(f('8FA6A0')));rect(c,-20,556,1960,200,f('5E9AB2'))
    for i in range(5):y=600+i*34+6*sin(t*.8+i);c.drawPath(poly([(x,y+7*sin(x*.007+i*2+t*.5)) for x in range(-20,1960,40)],False),ln('F2F8FA',5+i*1.6,.75))
    c.drawPath(poly([(x,748+10*sin(x*.006+t*.5)) for x in range(-20,1960,40)]+[(1960,1100),(-20,1100)]),pt(f('C9AE8A')));c.drawPath(poly([(x,752+10*sin(x*.006+t*.5)) for x in range(-20,1960,40)]+[(x,790+8*sin(x*.005+1)) for x in range(1940,-40,-40)]),pt(f('A98E70')));[c.drawPath(ell((i*331)%1920,830+(i*73)%230,16+(i%3)*8,4),pt(f('B3987A'))) for i in range(22)]
def driftwood(c,x,y,s,r=0.):G(c,x,y,s,r);c.drawPath(tube([(-90,4),(-20,-6),(50,0),(110,-12)],[9,12,10,4]),pt('9A8672'));c.drawPath(tube([(10,-6),(40,-34)],[6,3]),pt('9A8672'));c.drawLine(-70,2,60,-4,ln('7E6C5C',3));c.restore()
def deck(c,t,rough=0.,stern=True):
    """the back of a research ship, seen from the side; the sea behind"""
    b=8*rough*sin(t*1.1);sky(c,[(0,'93A9BC'),(240,'AFC0CC'),(460,'CFD8DA')]);clouds(c,t,14,100,'DCE3E6',n=6,s0=170);[c.drawPath(poly([(x,590+i*70+b*(1-i*.1)+(9+14*rough)*sin(x*.006+i*1.7+t*(.6+.5*rough))) for x in range(-20,1980,40)]+[(1980,1200),(-20,1200)]),pt(('4E7F94','447386','3A6678','325A6C')[i])) for i in range(4)]
def slide8(c,x,y,s):
    """a chute from the deck down over the stern"""
    G(c,x,y,s);c.drawPath(poly([(0,-20),(560,300),(560,340),(0,24)]),pt('D9DEE4'));c.drawPath(poly([(0,-20),(560,300),(560,312),(0,-6)]),pt('F6F8FA'));[c.drawLine(100+q*150,60+q*86,100+q*150,20+q*86,ln('8E99A8',7)) for q in range(0)];c.restore()
# ---- 7
def jungle(c,t,seed=1,floor=930):
    sky(c,[(0,'2F6A58'),(220,'3E7C62'),(460,'57926C'),(700,'6FA476')]);g=np.random.default_rng(seed)
    for lay,(h,w,n) in enumerate((('4A8062',50,9),('38684F',84,6))):
        for i in range(n):x=(i+.5)*1960/n+g.uniform(-60,60);rect(c,x-w/2,-20,w,1100,h);c.drawPath(poly([(x-w/2,floor-60),(x-w*1.2,floor+30),(x+w*1.2,floor+30),(x+w/2,floor-60)]),pt(h))
    for i in range(20):x=g.uniform(0,1920);y=g.uniform(-60,230);c.save();c.translate(x,y);c.rotate(1.6*sin(t*.7+i));[c.drawPath(smooth([(0,0),(30*cos(a),30*sin(a)-6),(110*cos(a),110*sin(a)),(26*cos(a+.3),26*sin(a+.3))],20),pt(('2E6A48','3E8254','53965E')[i%3])) for a in np.linspace(.2,2.9,6)];c.restore()
    c.drawPath(poly([(-20,floor)]+[(x,floor+10*sin(x*.007)) for x in range(0,1960,60)]+[(1960,1100),(-20,1100)]),pt('3A5A3E'));[fern(c,40+i*190+g.uniform(-30,30),floor+30+g.uniform(0,90),.7+.3*g.uniform(),t,('4E8A4A','5E9A52')[i%2]) for i in range(11)]
def bough(c,x0,x1,y,w=30,h='6A4E3A'):
    with part(c,'bough') as k:k.drawPath(tube([(x0,y+16),((x0+x1)/2,y),(x1,y+22)],[w*1.2,w,w*.8],30),pt(h))
    c.drawPath(poly(spline([(x0,y+4),((x0+x1)/2,y-12),(x1,y+10)],20),False),ln(lt(h,.15),6))
def limbtree(c,x0,xt,y,w=30,h='6A4E3A',tw=70,g=1100,lf=True):
    """a branch that grows out of a trunk at xt and gets thinner towards x0"""
    c.drawPath(poly([(xt-tw*.8,-20),(xt+tw*.8,-20),(xt+tw,g-60),(xt+tw*1.9,g+20),(xt-tw*1.9,g+20),(xt-tw,g-60)]),pt(dk(h,.06)));[c.drawPath(poly(spline([(xt+q,-20),(xt+q+8,g*.45),(xt+q*1.15,g)],14),False),ln(dk(h,.26),5)) for q in(-tw*.42,tw*.05,tw*.5)]
    with part(c,'bough') as k:k.drawPath(tube([(x0,y+6),(lerp(x0,xt,.3),y),(lerp(x0,xt,.62),y+2),(xt-tw*.5,y+16),(xt,y+40)],[w*.34,w*.8,w,w*1.25,w*1.9],44),pt(h))
    c.drawPath(poly(spline([(x0+20,y-w*.2),(lerp(x0,xt,.45),y-w*.55),(xt-tw,y-w*.4)],20),False),ln(lt(h,.15),6))
    for px,a in((x0+8,-28),(x0+70,24),(x0+150,-20)):
        q=np.array([px,y+4.]);u=np.array([-cos(math.radians(a)),sin(math.radians(a))])*92;c.drawPath(tube([q,q+u*.6,q+u],[7,5,2.5],10),pt(h))
        if lf:[leaf(c,*(q+u*z+np.array([0,12*(-1)**i])),.62,200+a+50*(-1)**i,('4E8A4A','5E9A52')[i%2]) for i,z in enumerate((.5,.8,1.05))]
def racpiv(c,x,y,s,t,ph,k,dn=False,look=0.):
    """sits on a ledge (k 0) or climbs on the wall (k 1). In between it turns on its feet: y is where the feet are"""
    k=min(1,max(0,k))
    if k<=0:racfront(c,x,y,s,t,look=look);return
    if k>=1:racwall(c,x,y-26*CM*s,s,t,ph,r=180 if dn else 0);return
    c.save();c.translate(x,y)
    if k<.5:c.scale(1-1.3*k,1+.5*k);c.translate(-x,-y);racfront(c,x,y,s,t,look=look*(1-2*k))
    else:q=(k-.5)*2;c.scale(.35+.65*q,1);c.translate(-x,-y);racwall(c,x,y-26*CM*s,s,t,ph*q,r=180*sm(q) if dn else 0)
    c.restore()
def binoc(c,h1,h2):a=np.array(h1,float);rr(c,a[0]-4,a[1]-24,34,13,5,pt('23283A'));rr(c,a[0]-2,a[1]-10,34,12,5,pt('2E3448'))
# ---- 6
def bay6(c,m,t=0.):
    """San Francisco Bay to Sacramento, simplified. m = Mp"""
    c.drawPaint(pt('D9CFA2'));w='4F96B4';P=lambda L:poly([m(*q) for q in L]);c.drawPath(P([(-124.5,39.2),(-123.35,38.6),(-122.95,38.05),(-122.62,37.87),(-122.53,37.81),(-122.52,37.6),(-122.4,37.1),(-122.,36.8),(-124.5,36.5)]),pt(w));c.save();c.clipPath(P([(-124.5,39.2),(-123.35,38.6),(-122.95,38.05),(-122.62,37.87),(-122.53,37.81),(-122.52,37.6),(-122.4,37.1),(-122.,36.8),(-124.5,36.5)]),skia.ClipOp.kIntersect,True);wv(c,t*1.2);c.restore()
    c.drawPath(poly(spline([m(*q) for q in((-122.53,37.80),(-122.47,37.84),(-122.50,37.93),(-122.44,37.98),(-122.48,38.08),(-122.38,38.12),(-122.28,38.06),(-122.24,38.02),(-122.36,37.94),(-122.30,37.84),(-122.20,37.68),(-122.05,37.50),(-122.12,37.46),(-122.28,37.60),(-122.37,37.74),(-122.42,37.80))],150,True)),pt(w))
    R=[m(*q) for q in((-122.30,38.06),(-122.20,38.05),(-122.10,38.05),(-121.98,38.07),(-121.85,38.05),(-121.74,38.08),(-121.68,38.17),(-121.66,38.28),(-121.61,38.40),(-121.58,38.50),(-121.55,38.56))];c.drawPath(poly(spline(R,70),False),ln(w,26));c.drawPath(ell(*m(-122.02,38.08),46,17),pt(w));return R
RT6=[(-122.48,37.82),(-122.42,37.90),(-122.42,38.02),(-122.28,38.06),(-122.10,38.05),(-121.98,38.07),(-121.85,38.05),(-121.74,38.08),(-121.68,38.17),(-121.66,38.28),(-121.61,38.40),(-121.56,38.55)]
def river6(c,t,late=0.):
    f=lambda a:mixc(a,'E8C08A',late*.35);sky(c,[(0,f('9CC8E0')),(220,f('C2DEE6')),(400,f('E8EEDC'))]);clouds(c,t,8,90,n=4,s0=120);wavy(c,500,f('A9BE8A'),14,.003,.6);[ (c.drawCircle(x,548-20*(i%3),44+9*(i%3),pt(f(('6E9A5E','7FA868','5E8C56')[i%3]))),rect(c,x-6,560,12,40,f('6E5644'))) for i,x in enumerate(range(20,1940,96))];rect(c,-20,588,1960,40,f('8EAE66'));rect(c,-20,612,1960,440,f('6E9A8E'));[c.drawPath(ell((i*283-t*22)%2050-60,640+(i*67)%330,64+22*(i%3),4),pt(f('B5D3C6'),.6)) for i in range(26)];c.drawPath(poly([(-20,1000)]+[(x,990+10*sin(x*.006)) for x in range(0,1960,60)]+[(1960,1100),(-20,1100)]),pt(f('7FA25A')))
def aerial6(c,t,a=0.):
    """the river straight from above"""
    c.drawPaint(pt('8FB06A'));[c.drawCircle((i*173)%1960,(i*97)%190 if i%2 else 900+(i*97)%190,40+(i%4)*10,pt(('6E9A5A','7DA864','5E8A50')[i%3])) for i in range(40)];c.drawPath(poly([(x,232+16*sin(x*.004)) for x in range(-20,1960,40)]+[(x,880+18*sin(x*.0035+1)) for x in range(1940,-40,-40)]),pt('5E8F88'));[c.drawPath(ell((i*283-t*26)%2050-60,290+(i*89)%540,70+20*(i%3),4),pt('9CC2B6',.5)) for i in range(26)]
def rescue(c,x,y,s,t,f=1,top=False,h='E0703A',crew=2):
    G(c,x,y+4*sin(t*1.5),s,1.1*sin(t*1.2))
    if top:c.scale(f,1);fill(c,smooth([(-150,-46),(60,-50),(170,0),(60,50),(-150,46)],50),h,6,.2);c.drawPath(smooth([(-130,-32),(50,-35),(132,0),(50,35),(-130,32)],50),pt('F4EBD6'));[(c.drawCircle(q,0,21,pt(('E8B23A','3E8FC9')[i%2])),c.drawCircle(q+3,0,12,pt(('4A3226','2B1D2E')[i%2]))) for i,q in enumerate((-70,20)[:crew])]
    else:c.scale(f,1);[dot_man(c,-70+110*i,-30,1.5,('E8B23A','3E8FC9')[i%2],t+i) for i in range(crew)];rr(c,70,-110,90,90,10,pt('F4F6F8'));rr(c,86,-96,62,38,6,pt('8FC4DA'));fill(c,poly([(-200,-40),(210,-50),(166,34),(-170,34)]),h,8,.2);rect(c,-190,-44,390,10,'FFFFFF')
    c.restore()
# ---- 5
def castle5(c,t):
    sky(c,[(0,'86A8C8'),(240,'AEC6D8'),(470,'DCE4E0')]);clouds(c,t,8,110,n=5);c.drawPath(smooth([(1060,640),(1140,470),(1320,380),(1600,370),(1800,470),(1960,640)],60),pt('7F8A86'));[rect(c,x,y,w,h,'9A9488') for x,y,w,h in((1240,310,130,120),(1370,340,220,90),(1590,290,90,130))];[rect(c,1240+i*26,298,14,16,'9A9488') for i in range(5)];[rect(c,1590+i*22,278,12,16,'9A9488') for i in range(4)];wavy(c,640,'8FB27A',10,.004,.4)
def zoo5(c,t,front=True,sign='KING PENGUINS'):
    """penguin rocks behind a low wall"""
    sky(c,[(0,'93C2DC'),(240,'B9DAE6'),(440,'E3EEE6')]);clouds(c,t,8,100,n=4,s0=130);[(c.drawCircle(60+i*150,430-16*(i%3),92,pt(('6E9F68','7DAE74','5E9060')[i%3]))) for i in range(14)];rect(c,-20,470,1960,640,'B9C4C6');[boulder(c,x,y,w,h,k,i+2) for i,(x,y,w,h,k) in enumerate(((180,700,520,230,'9AA4A8'),(1750,700,520,250,'9AA4A8'),(960,650,700,150,'A9B2B4')))];rect(c,-20,700,1960,400,'C6CED0');[c.drawPath(ell((i*251)%1920,760+(i*71)%300,60+(i%3)*18,6),pt('B5BFC2')) for i in range(18)]
    if sign:rr(c,130,250,380,84,10,pt('2F5E4E'));text(c,sign,320,308,44,'F4EBD6');rect(c,310,334,18,150,'6E4E38')
def wall5(c,y=960):rect(c,-20,y,1960,200,'9A8A7C');rect(c,-20,y-18,1960,30,'B9A998');[c.drawLine(i*160,y+12,i*160,1100,ln('87786C',5)) for i in range(13)]
GUARD=cl('23304E','2A3250','5A4030','F0BFA0',hk='bowler',hat='1E2436',band='1E2436',cuff='3E8A5E');OFF5=cl('2E3E5E','2A3250','C9A24B','F2C9A8',hk='cap',hat='2E3E5E',band='1E2A44')
def boots(c,x,g,s,ph,h='1A1C28',tro='2A3250'):
    """two legs in parade boots, cut off by the picture; ph = marching phase"""
    G(c,x,g,s)
    for d in(1,-1):
        u=sin(ph+(0 if d>0 else pi));l=max(0,cos(ph+(0 if d>0 else pi)))*46;fx=u*92;c.drawPath(tube([(0,-1000),(0,-640),(fx*.42+(l*.6),-330),(fx,-110-l)],[66,60,50,40],30),pt(tro if d<0 else lt(tro,.08)));c.save();c.translate(fx,-l);c.rotate(-l*.18);fill(c,smooth([(-42,-200),(40,-200),(44,-60),(120,-36),(134,-2),(-50,0),(-50,-60)],60),h if d<0 else lt(h,.1),8,.2);rect(c,-50,-6,184,10,'0E1018');c.restore()
    c.restore()
def nameplate(c,x,y,s,a,b,k=1.):
    if k<=0:return
    G(c,x,y,s*min(1,back(k)));rr(c,-210,-62,430,132,12,pt(NV,.25));rr(c,-220,-70,430,132,12,pt('C9A24B'));rr(c,-208,-58,406,108,8,pt('F2DFA8'));text(c,a,-5,2,56,'4A3626');b and text(c,b,-5,38,30,'6E5636');c.restore()
# ---- 4
def lawn(c,t,far=True):
    sky(c,[(0,'A9BED0'),(240,'C6D3DC'),(450,'E6E8E0')]);clouds(c,t,9,100,'EEF2F4',n=5);[(rect(c,x,430-h_,w,h_+140,k),[rect(c,x+18+34*(j%int(max(1,(w-24)//34))),446-h_+44*(j//int(max(1,(w-24)//34))),18,26,'E3EDF2',.8) for j in range(10)]) for x,w,h_,k in((90,240,110,'B08A74'),(360,170,70,'9C8E8A'),(1420,300,130,'A8806E'))];[c.drawCircle(20+i*132,520-14*(i%3),66,pt(('7A9C62','8CAC6C','6A8E58')[i%3])) for i in range(16)];rect(c,-20,560,1960,560,'A5C27C');[c.drawPath(ell((i*331)%1920,610+(i*83)%440,120+(i%3)*40,7),pt('97B66E')) for i in range(20)];c.drawPath(poly([(-20,960),(1960,900),(1960,990),(-20,1060)]),pt('D5CDBE'))
def bigtree(c,x,g,s,t):
    """returns places on the branches where a crow can stand"""
    bare(c,x,g,560*s,'5E4A40',7,6,leaf=0,sway=.4*sin(t*.6));G(c,x,g,s);P_=[(-330,-420),(-190,-520),(-60,-640),(120,-560),(250,-470),(360,-380),(-250,-300),(200,-300)];[c.drawPath(tube([(0,-150),(px*.5,py*.62+0),(px,py+6),(px*1.12,py-10)],[24,14,8,4],20),pt('5E4A40')) for px,py in P_];c.restore();return[(x+px*s,g+py*s) for px,py in P_]
def maskf(k='A'):
    """a plain full mask in front of the face: one flat colour, only eye holes. Drawn as something in the head's frame"""
    h={'A':'E9DCC8','B':'9FC0B4'}[k]
    return h
def pmask(c,key,t,x,g,s,cols,f=1,w=None,k='A',**p):
    X=pp(c,key,t,x,g,s,cols,f,w=w,**p);return X
class _F:on=None
_face=man.face
def face_(c,L,K,P,hatless=False):
    _face(c,L,K,P,hatless)
    if K.get('mask'):
        h=K['mask'];fill(c,smooth([(-6,-60),(14,-68),(36,-60),(46,-42),(56,-22),(48,-10),(44,8),(26,14),(4,8),(-6,-14)],70),h,5,.2);c.drawPath(ell(35,-34,8,5.6),pt('23202A'));c.drawCircle(37,-34,2.4,pt('FFFFFF',.8));c.drawPath(poly(spline([(44,-8),(36,-7),(30,-8)],8),False),ln(dk(h,.35),3));c.drawLine(-6,-34,-30,-36,ln('4A4450',3.4))
man.face=face_
MASKA='E7D3B4';MASKB='A8C4B8'
RES4=[cl('6E7F9A','3E4660','4A3226','E9B592'),cl('B5803E','4A4A5E','7A4A32','F0BFA0',man=False),cl('5E8A7A','3E4A5A','2B1D2E','8A5636')];WALKA=dict(RES4[0],mask=MASKA);WALKB=dict(RES4[2],mask=MASKB)
# ---- 3
def fjord(c,t,dusk=0.,hills=True):
    f=lambda a:mixc(a,'4A5470',dusk*.6);sky(c,[(0,f('9AA9B8')),(230,f('B5C0C9')),(450,f('D6DBDA'))]);clouds(c,t,8,90,f('E4E8E9'),n=6,s0=170);hills and [peak(c,x,600,w,h,f(k),.3,i+4) for i,(x,w,h,k) in enumerate(((180,760,210,'8391A2'),(760,900,170,'8E9BAA'),(1640,900,250,'7C8A9C')))];rect(c,-20,590,1960,560,f('5E7F90'));[c.drawPath(poly([(x,640+i*78+8*sin(x*.008+i*1.9+t*.8)) for x in range(-20,1980,40)],False),ln(f('8FAAB6'),5,.55)) for i in range(6)]
def fboat(c,x,y,s,t,f=1,crew=True):
    """a small open fishing boat, about 6 m, side view; water line at y"""
    G(c,x,y+4*sin(t*1.1),s,.8*sin(t*.9));c.scale(f,1);h='D9DEE0';c.drawLine(-560,-250,-560,-60,ln('5E6470',14)) if 0 else None;fill(c,poly([(-640,-150),(560,-170),(760,-230),(640,60),(-600,60)]),'B8433E',14,.2);c.drawPath(poly([(-644,-158),(560,-178),(766,-240),(752,-206),(556,-146),(-640,-124)]),pt('F4EBD6'));c.restore()
FISH3=[cl('E0A03A','D98A2E','4A3226','E9B592',hk='knit',hat='2E4458',band='C9D2DA',bd='4A3226'),cl('3E6A8A','2E4A64','8A5636','F0BFA0',hk='knit',hat='8A3E3A',band='F4EBD6')]
def buckle(c,x,y,s,t,k=1.):
    """our illustration of the clip with the reported words"""
    if k<=0:return
    G(c,x,y,s*min(1,k));rect(c,-560,-70,1120,140,'3A3E4A');[c.drawLine(-560,q,560,q,ln('565C6C',4)) for q in(-52,52)];rr(c,-330,-150,680,320,40,pt(NV,.25));rr(c,-344,-164,680,320,40,pt('A9B2BF'));rr(c,-320,-140,632,272,28,pt('C9D1DB'));text(c,'EQUIPMENT',-4,-20,96,'3A4256');text(c,'ST. PETERSBURG',-4,72,76,'3A4256');c.restore()
def norway(c,m):
    """northern half of the Norwegian coast, simplified; far=Sweden and Finland"""
    c.drawPaint(pt('4F8FB0'));wv(c,CLK);fill(c,smooth([m(*q) for q in((5,62),(5.2,61),(5,59.2),(7,58),(8.6,58.2),(10.5,59.2),(11.2,58.9),(12.5,56),(14.4,55.4),(16.5,56.6),(17.2,60.6),(20,63.6),(24,65.8),(30,64),(40,64),(46,66),(46,69),(38,69),(31,70.3),(28,71),(25.5,71.1),(21,70.1),(18,69.6),(15.5,68.3),(14,67.2),(12.4,65.6),(11,64.4),(9,63.4),(6.4,62.5))],200),'D9CFA2',8,.14)
# ---- 2
def polar(c,t,deep=0.):
    """under water near ice"""
    T=['8FD0E0','5EB0CC','3E8FB4','2A6E98','1E5480'];sky(c,[(i*230-40,mixc(h,'123A62',deep*.4)) for i,h in enumerate(T)]);rays(c,t,560,.10);[c.drawPath(smooth([(x-w,-40),(x-w*.7,70+h*.4),(x-w*.2,h),(x+w*.3,h*.9),(x+w*.8,60+h*.3),(x+w,-40)],50),pt(k,.92)) for x,w,h,k in((240,330,190,'D6EEF4'),(1640,420,240,'C6E6F0'),(960,260,110,'E3F4F8'))];specks(c,(0,0),t,50,4,.35)
def viewf(c,t):
    """the frame of the camera: we look through it"""
    p=pt('0E1428');c.drawPath((lambda q:(q.addRect(skia.Rect.MakeLTRB(-20,-20,1940,1100)),q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(92,60,1828,1020),46,46)),q.setFillType(skia.PathFillType.kEvenOdd),q)[-1])(skia.Path()),p);[c.drawPath(poly([(x,y+d*70),(x,y),(x+e*70,y)],False),ln('FFFFFF',6,.8)) for x,y,d,e in((150,170,1,1),(1770,250,1,-1),(150,960,-1,1),(1770,960,-1,-1))]
def camdiver(c,x,y,s,t,f=1):
    """a diver with an underwater camera; f=1 looks right"""
    diver(c,x,y,s,t,f);G(c,x+f*128*s,y+8*sin(t*1.4)*1.+22*s,s);c.scale(f,1);rr(c,-6,-34,62,54,10,pt('E0A83A'));c.drawCircle(64,-8,25,pt('23283E'));c.drawPath(ell(74,-8,11,19),pt('8FD0E0'));[(c.drawLine(10,-34,-8+q*70,-86,ln('5A6078',6)),c.drawCircle(-8+q*70,-90,15,pt('F4F6F8'))) for q in(0,1)];c.restore()
# ================================================================ ten small pictures, symbols (about 170 wide, foot at 0)
def i10(c):G(c,0,-10,1.);crate_(c,0,0,.80,0.);c.restore()
def i9(c):drain(c,0,-52,1.15);trail(c,[(-10,-52),(20,-20),(60,-4)],1,0,9)
def i8(c):rr(c,-44,-108,88,72,16,pt('3E4668'));c.drawLine(24,-108,46,-168,ln('3E4668',8));c.drawCircle(0,-72,16,pt('7CE0A0'));[c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(46-r,-168-r,46+r,-168+r),-60,100),ln(YE,6)) for r in(20,36)];rect(c,-56,-32,112,14,'2E3450')
def i7(c):c.save();c.translate(-6,-62);c.rotate(-34);leaf(c,0,0,1.45,0,'5E9A4A');c.restore()
def i6(c):G(c,0,-66,1,-5);rr(c,-84,-62,168,124,6,pt('D9CFA2'));c.drawPath(poly(spline([(-84,40),(-40,30),(-10,-6),(40,-14),(66,-62)],20),False),ln('4F96B4',20));c.drawCircle(-40,30,8,pt(RD));c.drawCircle(56,-40,8,pt(RD));c.restore()
def i5(c):nameplate(c,2,-62,.42,'NILS OLAV','')
def i4(c):G(c,0,-66,1.);fill(c,smooth([(-48,-50),(0,-62),(48,-50),(52,0),(30,48),(0,60),(-30,48),(-52,0)],60),MASKA,6,.2);[c.drawPath(ell(q*21,-12,12,8),pt('23202A')) for q in(-1,1)];c.drawLine(-14,28,14,28,ln(dk(MASKA,.35),5));c.restore()
def i3(c):rect(c,-92,-84,184,38,'3A3E4A');rr(c,-48,-106,96,82,14,pt('A9B2BF'));rr(c,-32,-90,64,50,8,pt('4E5668'));rect(c,-6,-94,10,58,'DDE3EA')
def i2(c):rr(c,-74,-112,148,98,16,pt('E0A83A'));rect(c,-46,-130,50,22,'B8842A');c.drawCircle(4,-62,38,pt('23283E'));c.drawCircle(4,-62,24,pt('8FD0E0'));c.drawCircle(-4,-70,7,pt('FFFFFF'))
def i1(c):rect(c,-84,-46,168,18,'EFE4D2');rect(c,-84,-28,168,9,'A8957E');rect(c,-40,-150,80,104,'6E86A6');rect(c,-4,-150,8,104,'5E5A62');rect(c,-40,-102,80,7,'5E5A62')
OBJ=[i10,i9,i8,i7,i6,i5,i4,i3,i2,i1]
def tenshelf(c,t):
    c.drawPaint(pt('26305E'));[rect(c,i*160,-10,80,1100,'2A3568') for i in range(12)]
    for n in range(10):
        r,i=divmod(n,5);x=300+330*i;y=528+400*r;g=.5+.5*sin(t*1.1-n*.7);rr(c,x-143,y-262,302,330,26,pt(NV,.35));rr(c,x-151,y-270,302,330,26,pt(mixc('3A4A86','42549A',g)));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-151,y-270,302,330),26,26),ln('6E80C4',5));G(c,x,y+4,1.38);OBJ[n](c);c.restore();c.drawCircle(x-138,y-250,33,pt('FFFFFF'));text(c,str(10-n),x-138,y-238,36,NV)
def tenmark(c,n,w):
    r,i=divmod(n,5);x=300+330*i;y=528+400*r;w>0 and (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-151,y-270,302,330),26,26),ln(YE,12,w)),c.drawCircle(x-138,y-250,33,pt(YE,w)),text(c,str(10-n),x-138,y-238,36,NV))
HET=[cl('7A8A5A','5E5A44','6A5A4A','F0BFA0',hk='slouch',hat='6A5E44',band='3E3626'),cl('8A6A4A','4A4650','4A3226','E9B592')]
KEEP=[cl('3E7A8A','3A4656','4A3226','E9B592'),cl('4E8A9A','3A4656','8A5636','F0BFA0',man=False),cl('2E6474','34404E','8A8078','F0BFA0',gl=1)]
VET=[cl('5E9A7A','3E5A5E','7A4A32','F0BFA0',man=False),cl('5E9A7A','3E5A5E','2B1D2E','8A5636')]
CREW8=[cl('D9803E','3A4656','4A3226','E9B592',hk='knit',hat='3A4A5E',band='C9D2DA'),cl('D9803E','3A4656','6B4A34','F0BFA0',man=False,hk='knit',hat='8A3E3A',band='F4EBD6')]
RES7=[cl('B5A06A','6A5E44','2B1D2E','8A5636',hk='cap',hat='8A7A4E',band='6A5E3A'),cl('8A9A6A','5E5A44','8A5636','F0BFA0',man=False)]
MN=[cl('8AA0C4','4A5470','4A3226','E9B592'),cl('C27A6A','4A4A5E','7A4A32','F0BFA0',man=False),cl('6A7A5E','3E4450','2B1D2E','8A5636')];WORK=[cl('E0903A','3E4A66','4A3226','E9B592',hk='cap',hat='F4D24E',band='D9B030'),cl('E0903A','3E4A66','2B1D2E','8A5636',hk='cap',hat='F4D24E',band='D9B030')]
def clipb(txt):
    def fn(c):rr(c,-6,-62,86,106,5,pt('8A5E3C'));rect(c,0,-50,74,88,'FFFDF4');rr(c,20,-68,34,14,4,pt('8E99A8'));[(rect(c,10,-36+i*22,12,12,'2F9E6B'),rect(c,28,-33+i*22,38,6,'8E8478')) for i in range(3)]
    return fn
