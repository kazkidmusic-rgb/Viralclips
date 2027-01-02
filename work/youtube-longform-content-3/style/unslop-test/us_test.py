"""test of unslop (Damir Sokolovsky, CC BY 4.0) ideas on one scene and one thumbnail, in the Top 10 Flipbook style"""
import sys
from base import *
import land,run
O='F2803C';G='7C9654';G2='5E7A48'
def claw2(c,op,k=1.,tip=O,h=G):
    """wrist at 0,0, points right. fixed finger below, moving finger hinged on top, op in degrees"""
    c.save();c.translate(126,-34);c.rotate(-op);fill(c,smooth([(-22,2),(-12,-22),(24,-36),(70,-30),(108,2),(112,20),(84,8),(44,4),(14,12),(-8,18)],80),tip,8,.24);c.restore()
    if op>6:c.drawPath(smooth([(134,-30),(158,-22),(156,-4),(136,-6)],30),pt(lt(tip,.45)))
    pal=smooth([(-20,-16),(16,-46),(74,-60),(122,-48),(140,-22),(168,-8),(206,-8),(240,-22),(244,-4),(214,28),(160,48),(84,58),(16,42),(-20,18)],120)
    def ex(c):
        c.drawPath(smooth([(186,-40),(270,-50),(270,60),(150,70),(176,30)],40),pt(tip));c.drawPath(smooth([(186,30),(250,-6),(250,70),(120,80)],40),pt(dk(tip,.24)))
        for x,y,r in((30,-18,7),(52,-34,5),(70,-12,9),(96,-30,6),(48,8,6),(104,2,5),(82,24,4)):c.drawCircle(x,y,r,pt(dk(h,.20),.8))
        c.drawPath(ell(50,-40,34,7,-.32),pt(lt(h,.35),.7))
    fill(c,pal,h,13,.24,extra=ex);c.drawCircle(126,-34,12,pt(dk(h,.4)));c.drawCircle(124,-36,5,pt(lt(h,.2)))
def shrimp2(c,x,y,s,t,w=0.,op=20,lift=0.,h=G,look=0.):
    """w = distance walked in own units; feet stay planted. lift raises the big claw 0..1"""
    at(c,x,y,s);bob=2.2*abs(sin(w/21*pi));c.translate(0,0)
    def legs(far):
        q=dk(h,.34) if far else dk(h,.12)
        for i in range(4):
            hx=66-25*i;ph=(w/42+i*.25+(.5 if far else 0))%1;z=lerp(15,-15,ph/.7) if ph<.7 else lerp(-15,15,sm((ph-.7)/.3));up=0 if ph<.7 else 12*sin(pi*(ph-.7)/.3);f=A_(hx+(18-15*i)*.8+z,-2-up+(-5 if far else 0));a=A_(hx,-52-bob);kn=A_((a[0]*.45+f[0]*.55)+(12-7*i),-46-up*.6-(4 if far else 0));limb(c,[a,kn,lerp(kn,f,.6),f],[7.5,6,4,2.2],q,2)
    legs(1)
    # small claw, far side of the head
    b=-bob
    # tail fan and six overlapping plates
    Q=[(-8,-84,46,40),(-50,-86,42,41),(-90,-80,40,38),(-126,-67,37,33),(-157,-50,33,27),(-182,-33,27,20)];fl=.05*sin(t*1.7)
    for i,a in enumerate((2.62,2.86,3.12,3.38)):c.save();c.translate(-196,-26+b);c.rotate(math.degrees(a-pi-fl*3)-14);fill(c,smooth([(6,-7),(-36,-15),(-62,-9),(-66,6),(-40,14),(4,8)],40),lt(O,.12) if i%2 else O,4,.22);c.restore()
    for i,(px,py,rx,ry) in enumerate(Q[1:]):                                   # swimmerets, rooted under the plates
        a=.5*sin(t*4.2-i*.8);r0=A_(px+4,py+ry*.62+b);limb(c,[r0,r0+A_(-5-9*a,14),r0+A_(-10-18*a,27)],[7,7.5,3],mixc(h,O,.45),2)
    for i,(px,py,rx,ry) in reversed(list(enumerate(Q))):
        hh=h if i%2==0 else lt(h,.09);fill(c,smooth([(px-rx*.92,py-ry*.30+b),(px-rx*.2,py-ry+b),(px+rx*.8,py-ry*.86+b),(px+rx,py+b),(px+rx*.72,py+ry*.86+b),(px,py+ry*.98+b),(px-rx*.74,py+ry*.62+b)],60),hh,8,.24,extra=lambda c,px=px,py=py,rx=rx,ry=ry:c.drawPath(poly(spline([(px-rx*.55,py-ry*1.1+b),(px-rx*.34,py+b),(px-rx*.6,py+ry*1.1+b)],14),False),ln(dk(h,.34),5,.75)))
    # antennae
    for k in(0,1):u=np.linspace(0,1,18);L=(236,170)[k];an=(-.62,-.30)[k]+.10*sin(t*1.3+k*2);c.drawPath(tube(np.stack([122+np.cos(an)*L*u,-96+b+np.sin(an)*L*u+44*u*u+9*np.sin(t*2.4-u*5+k)*u],1),np.linspace(4,1.1,18)),pt(O))
    # head shield
    fill(c,smooth([(-6,-122+b),(56,-132+b),(110,-114+b),(142,-92+b),(118,-70+b),(66,-50+b),(4,-50+b),(-16,-84+b)],90),lt(h,.05),10,.24,extra=lambda c:(c.drawPath(ell(34,-112+b,40,7,-.03),pt(lt(h,.35),.6)),[c.drawCircle(x_,y_+b,r_,pt(dk(h,.22),.7)) for x_,y_,r_ in((20,-90,5),(44,-78,7),(66,-96,4),(28,-66,4))]))
    c.drawPath(smooth([(112,-108+b),(158,-100+b),(124,-90+b)],24),pt(O));ex_=2.4*look;c.drawCircle(106,-94+b,11.5,pt('FFFFFF'));c.drawCircle(110+ex_*.6,-94+b-ex_*.4,7,pt('17152E'));c.drawCircle(112+ex_*.6,-97+b-ex_*.4,2.2,pt('FFFFFF'))
    bl_=bl(t,1.3,3.6,6.1)
    if bl_>.2:c.drawCircle(106,-94+b,12.2,pt(lt(h,.05)))
    legs(0)
    a=.25*sin(t*2.1);sh=A_(92,-62+b);el=A_(122,-40+b);hd=A_(150,-46+b+6*a);limb(c,[sh,el,hd],[8,7.5,7],dk(h,.10),2)
    for d_ in(-.35,.25+.12*a):c.drawPath(tube([hd,hd+A_(cos(d_)*24,sin(d_)*24)],[6,1.8]),pt(O))
    wr=A_(152+10*lift,-78+b-46*lift+2*sin(t*1.6));sh=A_(80,-74+b);el=A_(120-8*lift,-50+b-12*lift);limb(c,[sh,el,wr],[15,15,16],dk(h,.10),4);c.save();c.translate(*map(float,wr));c.rotate(-6-16*lift+1.5*sin(t*1.6));claw2(c,op,h=h);c.restore();c.restore()
def shell(c,x,y,s,h,r,seed=0):
    """oyster shell: irregular, layered"""
    at(c,x,y,s,1,r);g=np.random.default_rng(seed);a=np.linspace(0,2*pi,11,endpoint=False);R=1+g.uniform(-.14,.14,11)
    for i,q in enumerate((1.,.78,.55,.32)):fill(c,smooth(np.stack([-(1-q)*46+np.cos(a)*96*q*R,np.sin(a)*56*q*R],1),50),mixc(h,'F4EBD8',.16*i),6*q,.22)
    c.restore()
def world(c,t,cam=0.,warm=0.):
    """a shaded oyster reef: dark and quiet, with light only where the shrimp is"""
    grad(c,'2F8F97','123F5C');hill(c,(cam,0),.12,560,'1F6C80',70,.4,.0017);hill(c,(cam,0),.25,690,'195A70',52,2.3,.0026)
    for i,(x,h_,l) in enumerate(((250,'1C6673',330),(330,'185A69',240),(1730,'1C6673',380),(1640,'185A69',260))):weed(c,x-cam*.25,800,h_,l,t,i*1.7,20)
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(1500,-50),skia.Point(1050,930)],[col('FFF2C4',.42),col('FFF2C4',.05)]));k=16*sin(t*.4);c.drawPath(poly([(1330+k,-60),(1700+k,-60),(1500,960),(640,960)]),p)
    hill(c,(cam,0),.6,868,'C9B184',13,1.1,.003,14);g=np.random.default_rng(12)
    c.drawPath(ell(1090,948,560,60),pt('F6E3B0',.55))
    for i in range(46):x=(g.uniform(0,2300)-cam*.8)%2200-120;y=g.uniform(905,1070);c.drawPath(ell(x,y,g.uniform(4,15),g.uniform(2.5,6)),pt(('A98F63','EAD8AE','8FA39A')[i%3],.8))
def burrow(c,front=False):
    """its home between the shells, on the left"""
    if not front:
        for x,y,s,h_,r,q in((150,760,2.5,'5F7F83',-.5,1),(420,690,2.2,'6F8D8C',.25,2),(40,600,2.2,'4F7078',.6,3),(300,600,1.9,'5A7A80',-.2,4)):shell(c,x,y,s,h_,r,q)
        c.drawPath(smooth([(30,950),(90,800),(260,730),(440,760),(540,860),(560,952)],70),pt('0C2A3F'))
    else:
        for x,y,s,h_,r,q in((60,955,2.0,'7F9A95',.35,5),(265,1000,1.5,'8FA79D',-.15,6),(-20,790,1.9,'6A898A',1.2,8)):shell(c,x,y,s,h_,r,q)
def scene(c,t,D=8.):
    """8 s: it feels its way out of its home, stops in the light, then the claw lifts"""
    d=330*(sm(t/3.6)*.92+.08*min(1,t/3.6));z=1+.10*sm((t-3.6)/3.6);cam_(c,z,lerp(960,1030,sm((t-3.6)/3.6)),lerp(540,600,sm((t-3.6)/3.6)));world(c,t);burrow(c);x=360+d*1.32;L=sm((t-5.05)/.8);op=6+8*max(0,sin(t*1.8))*(t<4.8)+46*L*(1-.15*sin(t*2.2))
    c.drawPath(ell(x-20,938,330,17),pt('6B5A3C',.35));shrimp2(c,x,936,1.75,t,w=d*1.32/1.75,op=op,lift=L,look=1 if t<4.6 else -.3)
    # sand stirred up by the feet
    for i in range(12):
        q=(t*1.1+i*.31)%1
        if t<3.7:c.drawCircle(x-60-i%5*32-60*q,930-34*q*(1+i%3*.4),3+9*q,pt('F0DDB0',.45*(1-q)))
    burrow(c,1);specks(c,(0,0),t,34,a=.3)
    c.resetMatrix()
    # close shells and weed frame the picture, soft and dark
    F=skia.Paint(AntiAlias=True,Color=col('0A2A3E'),ImageFilter=skia.ImageFilters.Blur(9,9))
    for q in([(1560,1120),(1600,1000),(1730,960),(1850,985),(1990,900),(2000,1120)],[(-60,1130),(-60,1010),(70,985),(200,1040),(330,1130)]):c.drawPath(smooth(q,60),F)
    for i,(xx,l) in enumerate(((1880,620),(1800,430))):u=np.linspace(0,1,18);b=(sin(t*.9+i)*.12*u**1.5)*l;c.drawPath(tube(np.stack([xx+b,1100-u*l],1),24*np.sin(np.clip(u*.93+.07,0,1)*pi)**.6+1),F)
    # one measure, tied to the animal, then one name
    e=sm((t-1.7)/.5)*(1-sm((t-4.75)/.25))
    if e>0:
        x0,x1=x-430,x+690;y=1002;c.drawPath(poly([(lerp((x0+x1)/2,x0,e),y),(lerp((x0+x1)/2,x1,e),y)],False),ln('FFFFFF',6,e));[c.drawPath(poly([(q,y-16),(q,y+16)],False),ln('FFFFFF',6,e)) for q in(lerp((x0+x1)/2,x0,e),lerp((x0+x1)/2,x1,e))]
    label(c,'A FEW CENTIMETRES',x+130,1002,t-1.9 if t<4.9 else -1,58);label(c,'THE WEAPON',1190,250,t-5.5,78,bg=YE)
def thumb(p):
    W2,H2=1280,720;sf=skia.Surface(W2,H2);c=sf.getCanvas();fx,fy=462,440
    c.drawPaint(pt('0E3350'))
    for r,h in((900,'114062'),(680,'155276'),(480,'1A688D'),(300,'2386A6'),(170,'4FB3C4')):               # flat pressure waves around the snap
        q=np.linspace(0,2*pi,40,endpoint=False);c.drawPath(smooth(np.stack([fx+np.cos(q)*r*(1+.018*np.sin(q*5+r)),fy+np.sin(q)*r*(1+.018*np.sin(q*5+r))],1),200),pt(h))
    c.save();c.scale(2/3,2/3);hill(c,(0,0),.6,985,'D8C08C',14,1.1,.003,14);c.restore();c.drawPath(ell(1010,694,330,13),pt('6B5A3C',.45))
    c.save();c.translate(1130,694);c.scale(-1,1);shrimp2(c,0,0,1.74,1.9,w=0,op=36,lift=.42,look=1,h='8FAE4E');c.restore()
    P=[];R=112
    for i in range(24):a=pi*i/12+.13;r=R*(1.5 if i%8==0 else 1.12 if i%4==0 else .86) if i%2==0 else R*.44;P.append((fx+r*cos(a),fy+r*sin(a)))
    c.drawPath(poly(P),pt(YE));c.drawPath(poly([(fx+(q[0]-fx)*.66,fy+(q[1]-fy)*.66) for q in P]),pt('FFFFFF'))
    def T(s,x,y,wd_,k):z=100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('081A2C',z*.14));c.drawString(s,x,y,f,pt(k));return z
    T('4,700 °C',44,166,520,YE);T('SNAP',44,282,210,'FFFFFF');land.logo(c,1146,92,.36);sf.makeImageSnapshot().save(p,skia.kPNG)
if __name__=='__main__':
    O_=sys.argv[1];thumb(O_+'/thumb.png');sf=skia.Surface(W,H);c=sf.getCanvas()
    for n in(range(192) if len(sys.argv)>2 else [int(q*24) for q in(.6,2.,3.4,5.2,6.,7.6)]):
        c.resetMatrix();c.save();scene(c,n/24);c.restore();c.resetMatrix();run.bug(c,1.);sf.makeImageSnapshot().save(f'{O_}/{n:04d}.jpg',skia.kJPEG,93)
