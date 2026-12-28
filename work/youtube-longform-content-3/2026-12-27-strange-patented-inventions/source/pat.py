"""worlds, people and machines for the ten patents. All our own drawings; no figure from a patent is copied."""
from y import *
import w as w_
halo=w_.pulse
BL='3E8FC9';TE='2F9C95';CR='FFF6E6';OG='F0803A'
def pp(c,key,t,x,g,s,cols,f=1,w=None,D=18,hold=None,shade=True,**p):
    p={k:(q[0] if isinstance(q,tuple) and len(q)==1 else q) for k,q in p.items()};p.setdefault('bl',(1.3,3.9,6.6,9.4,12.));return ex(c,(key,1),t,x,w=w,g=g,s=s,f=f,D=D,cols=cols,hatless=not cols.get('hk'),pose=P(**p),hold=hold,shade=shade)
MUS=cl('3E6A8A','2E3350','5B3A2A','F0BFA0',mo='5B3A2A');EAR=cl('8E7BEA','3A3A6A','7A3A2A','E9B592');COOL=cl('2E3350','23263E','2B1D2E','8A5636');LAKE=cl('E0703A','3A5A7A','D9A24B','F2C9A8');SWN=cl('4C9A66','3A4668','4A3226','E9B592')
KD=[cl('E77C8A','3A4A7A','7A4A32','F0BFA0'),cl('FFCD40','2E5E6E','2B1D2E','8A5636'),cl('6FA0D0','4A3B54','D9A24B','F2C9A8'),cl('5FAE6A','3A3A5A','2B1D2E','B87A52')]
GN='4FA08A';GN2='F2D9A0'
A1={**cl('E8743B',GN,'5A3A2A','F0BFA0'),'fard':.46};A2={**cl('5A6FC0',GN,'2B1D2E','B87A52'),'fard':.46}
def rec(c,s,t,y=1002,x=800):
    """the patent number and the inventors, low on the screen"""
    label(c,s,x,y,t,40,CR,bg=NV)
def guess(c,t,x=1650,y=860):
    """three seconds to guess: t = seconds since the question ended"""
    if not -.25<t<3.35:return
    k=back((t+.25)/.25)*(1-sm((t-3.05)/.25));n=3-int(max(0,min(2.99,t)));c.save();c.translate(x,y);c.scale(k,k);c.drawCircle(8,12,118,pt(NV,.22));c.drawCircle(0,0,118,pt('FFFFFF'));ring(c,0,0,92,1-max(0,t)/3,OG,18);b=1+.18*(1-sm((t%1)/.25));c.save();c.scale(b,b);text(c,str(n),0,44,126,NV);c.restore();c.restore();label(c,'YOUR GUESS?',x,y-165,t+.2,46,bg=YE)
def paperp(c,x,y,s,t=9.,k=1.,r=0.,title='PATENT',fn=None,bg='FFFDF4'):
    """a patent paper: heading, a drawing of our own and lines that are not readable"""
    if k<=0:return
    G(c,x,y,s*k,r);rect(c,-240,-326,500,680,NV,.2);rect(c,-250,-340,500,680,bg);text(c,title,0,-262,66,NV);rect(c,-200,-238,400,6,NV);rr(c,-200,-214,400,250,10,ln('A9B4CC',5))
    if fn:c.save();c.translate(0,-90);fn(c);c.restore()
    for i in range(6):scrib(c,-196,84+38*i,(392,360,392,300,380,210)[i],t-.12*i,i+3,'6A7090',.8)
    c.restore()
def reads(c,key,t,x,g,s,cols,f=1,**p):
    """a person with a real sheet of paper in the hand: about a sixth of the body height"""
    def hold(c,h1,h2):
        G(c,float(h1[0])+16,float(h1[1])-20,1.,8);rr(c,-21,-30,46,62,3,pt(NV,.22));rr(c,-23,-32,46,62,3,pt('FFFDF4'));[c.drawLine(-16,-20+9*i,(14,10,14,6,12)[i],-20+9*i,ln('8E99B4',2.6)) for i in range(5)];c.restore()
    return pp(c,key,t,x,g,s,cols,f,hold=hold,**p)
def seal(c,x,y,s,t,s1='GRANTED',h=GR):stamp(c,s1,x,y,t,s,h)
def no(c,s,x,y,t,sz=70):label(c,s,x,y,t,sz);w=font(sz).measureText(s);cross_(c,x-w/2-90,y,30,sm((t-.35)/.3))
# ------------------------------------------------ the thing with four legs
SW=1.0
def dleg(c,X,k,hx,hy,h,bend,s=1.):
    """one leg of the costume; the foot is planted exactly like the foot of the person inside"""
    (fx,ly,a)=foot(X,k);p0=np.array([hx,hy]);f=np.array([hx+fx-X,-14-ly]);kn,an=ik(p0,f,96,94,bend);fill(c,tube([p0,(p0+kn)/2,kn,(kn+an)/2,an],[50,43,33,27,25],26),h,9,.2);c.save();c.translate(float(an[0]),float(an[1]));c.rotate(math.degrees(a)*.6);fill(c,smooth([(-30,-16),(10,-26),(44,-4),(52,14),(-32,15)],30),h,6,.2);[c.drawPath(ell(24+13*i,10,8,7),pt(CR if h!=TOE[0] else h)) for i in range(3)];c.restore()
def dhead(c,x,y,op=0.,sil=None,r=0.,h=GN,s=1.):
    """head from the side, looking right; op opens the jaw around its hinge"""
    G(c,x,y,s,r);k=sil or h
    c.save();c.rotate(26*op);fill(c,smooth([(-30,14),(40,20),(120,18),(176,14),(184,28),(150,48),(60,56),(-20,44)],60),k if sil else dk(h,.08),0 if sil else 6,.2)
    if not sil:[c.drawPath(poly([(60+24*i,19),(72+24*i,-1),(84+24*i,18)]),pt(CR)) for i in range(5)] if op>.12 else None
    c.restore()
    if op>.05 and not sil:c.drawPath(poly([(0,14),(150,12),(150*cos(.45*op),12+150*sin(.45*op)+8),(0,40)]),pt('8A2E3E'))
    if not sil:[c.drawPath(poly([(70+24*i,8),(82+24*i,30),(94+24*i,8)]),pt(CR)) for i in range(5)] if op>.12 else None
    fill(c,smooth([(-58,20),(-62,-30),(-20,-66),(46,-62),(92,-30),(150,-26),(192,-6),(188,16),(100,18),(20,22)],90),k,0 if sil else 10,.2)
    if not sil:
        c.drawCircle(26,-30,17,pt('FFF3C8'));c.drawPath(ell(31,-30,6,13),pt('17152E'));c.drawPath(poly(spline([(4,-50),(26,-58),(50,-46)],10),False),ln(dk(h,.35),8));c.drawPath(ell(168,-8,6,4),pt(dk(h,.4)))
    c.restore()
def dfront(c,x,y,op=0.,h=GN,s=1.,kx=1.):
    """the same head from the front"""
    c.save();c.translate(x,y);c.scale(s*max(.02,kx),s);fill(c,smooth([(-44,26+60*op),(-40,6),(40,6),(44,26+60*op),(0,48+66*op)],40),dk(h,.08),6,.2)
    if op>.05:c.drawPath(smooth([(-36,18),(36,18),(34,24+56*op),(0,38+58*op),(-34,24+56*op)],40),pt('8A2E3E'));[c.drawPath(poly([(-32+14*i,22+52*op+(6 if i in(1,2,3) else 0)),(-26+14*i,8+44*op+(6 if i in(1,2,3) else 0)),(-20+14*i,22+52*op+(6 if i in(1,2,3) else 0))]),pt(CR)) for i in range(5)]
    fill(c,smooth([(-76,-40),(-50,-76),(0,-86),(50,-76),(76,-40),(62,4),(38,24),(0,30),(-38,24),(-62,4)],80),h,10,.2);op>.05 and [c.drawPath(poly([(-34+14*i,18),(-27+14*i,38),(-20+14*i,18)]),pt(CR)) for i in range(5)]
    for d in(-1,1):c.drawCircle(d*46,-40,19,pt('FFF3C8'));c.drawPath(ell(d*46-d*4,-39,6,14),pt('17152E'));c.drawPath(poly(spline([(d*24,-50),(d*46,-66),(d*68,-54)],10),False),ln(dk(h,.35),8));c.drawPath(ell(d*14,0,5,4),pt(dk(h,.4)))
    c.restore()
TOE=[None]
def dino(c,x,y,s,t,X=95.*2+9.5,op=0.,turn=0.,sil=None,cut=0.,mid=None,lid=0.,wag=1.,f=1,h=GN,nod=0.,legs=True,head=True):
    """the costume; X = distance walked (units of the people inside). cut = the side becomes an opening, mid(c) draws what is inside"""
    c.save();c.translate(float(x),float(y));c.scale(s*f,s);TOE[0]=sil;k=sil or h;b=3*sin(4*pi*X/LC);w1=26*sin(t*1.9)*wag;w2=52*sin(t*1.9-.6)*wag
    la=int(255*(1-sm(cut)));legs=legs and la>0
    if legs:
        c.saveLayerAlpha(None,la)
        for kx,hx,bd in((1,-168,1),(1,150,-1)):dleg(c,X,kx,hx,-200,dk(k,.28) if not sil else k,bd)
        c.restore()
    nx,ny=318,-470+b+nod
    tw=lambda q:w1*(q+360)/-140 if q>-500 else w1+(w2-w1)*(q+500)/-140
    B=[(-640,-256+w2),(-500,-262+w1),(-360,-306+b),(-220,-372+b),(-40,-398+b),(140,-388+b),(224,-424+b),(286,-500+b+nod),(352,-500+b+nod),(372,-440+b+nod),(330,-350+b),(272,-250+b),(180,-168+b),(20,-150+b),(-150,-160+b),(-280,-196+b),(-420,-226+tw(-420)),(-560,-244+tw(-560))]
    P_=smooth(B,150);dk_=(lambda c:([c.drawPath(ell(q,yy+b,rr_*1.2,rr_),pt(dk(h,.16))) for q,yy,rr_ in((-250,-320,20),(-150,-356,26),(-30,-372,22),(90,-360,28),(-320,-282,14),(200,-380,16),(270,-430,14))],c.drawPath(smooth([(-300,-190+b),(-150,-196+b),(20,-190+b),(190,-206+b),(290,-290+b),(360,-420+b),(380,-300+b),(250,-120+b),(-150,-120+b)],80),pt(GN2,.9)))) if not sil else None
    fill(c,P_,k,0 if sil else 14,.2,extra=dk_)
    if not sil:[c.drawPath(poly([(q-20,yy+b+8),(q,yy+b-34),(q+22,yy+b+8)]),pt(OG)) for q,yy in((-300,-338),(-210,-376),(-110,-396),(0,-403),(110,-396),(196,-410))]
    if legs:
        c.saveLayerAlpha(None,la)
        for kx,hx,bd in((0,-172,1),(0,146,-1)):dleg(c,X,kx,hx,-206,k,bd)
        c.restore()
    if cut>0 and mid:
        O=smooth([(-300,-300+b),(-220,-352+b),(-40,-380+b),(130,-372+b),(214,-396+b),(262,-330+b),(214,-206+b),(120,-172+b),(-60,-164+b),(-230,-186+b)],90)
        c.saveLayerAlpha(None,int(255*sm(cut)));c.save();c.clipPath(O,skia.ClipOp.kIntersect,True);c.drawPaint(pt('5A3E4E'));[c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(q-30,-420,q+30,-60),0,360),ln('7A5A66',6)) for q in(-230,-70,80,210)];c.restore();mid(c);c.drawPath(O,ln(dk(h,.35),9));c.drawPath(O,ln_('FFE9B8',5,(20,14)));c.restore()
    if lid>0:c.save();c.translate(0,-160+b);c.scale(1,-1*lid);c.translate(0,160);fill(c,smooth([(-300,-300),(-220,-352),(-40,-380),(130,-372),(214,-396),(262,-330),(214,-206),(120,-172),(-60,-164),(-230,-186)],90),dk(h,.1),8,.2);c.restore()
    if head:
        a=sm(turn*2) if turn<.5 else 1;hx,hy=336,-520+b+nod
        if turn<.5:c.save();c.translate(hx,hy);c.scale(lerp(1,.3,a),1);dhead(c,0,0,op,sil,0,h);c.restore()
        else:dfront(c,hx+6,hy+8,op,h,1.,lerp(.4,1,sm(turn*2-1)))
    c.restore()
def crew(t,X,hl=None,face=(.0,.0),pack=True,ctl=0.,sq=0.,look=0.,key='cr',**k):
    """two invented people inside: the back one walks forward, the front one faces the back and walks backward"""
    def m(c):
        def pk(col):
            def hold(c,h1,h2):pass
            return hold
        a=dict(joy=0.,smile=.6,focus=0.);b=dict(a);a.update(k.get('a',{}));b.update(k.get('b',{}))
        for nm,x0,f,co,q in(('b',-168,1,A2,b),('a',150,-1,A1,a)):
            M=Man(0,lambda u:0.,flat(0),.94,f,pose=lambda u:{},cols=co,hatless=True);M.pose=lambda u,q=q,nm=nm:{**dict(arm=((62,-92) if nm=='b' else (58+8*sin(t*1.7)*ctl,-96)),arm2=((58,-60) if nm=='b' else (62-8*sin(t*1.7)*ctl,-66)),blink=bl(t,1.3,3.7,6.2,8.8,11.,13.4),gaze=(1,.45*look if nm=='a' else -.1),lean=.04),**q}
            d=lambda u:X+(u-t)*0.;M.d=(lambda u:X) if f>0 else (lambda u:4*LC-X+LC*.0)
            fr=M.fr(t);fr['hair']=np.zeros((M.n,13,2));c.save();c.translate(x0,0)
            if pack:G(c,-f*36,-256,1,0);rr(c,-24,-62,48,118,12,pt('C9973E'));rr(c,-24,-62,48,118,12,ln('7A5A2A',5));[c.drawLine(-24,q_,24,q_,ln('7A5A2A',5)) for q_ in(-26,14)];c.drawLine(0,-62,0,-108,ln('8E95A8',9));c.restore()
            M.wx=lambda l,f=f:f*.94*(l-fr['X']);man.draw(c,fr,M);c.restore()
    return m
# ------------------------------------------------ 10 cup, shelf and mustache
def shelfp(c,x,y,s,r=0.,h='F2B23E',k=1.):
    """the flat piece, seen from above at an angle: a half moon with a gap in its edge"""
    if k<=0:return
    G(c,x,y,s*k,r);A=[(-180,-10),(-150,-66),(-60,-96),(60,-96),(150,-66),(180,-10),(120,8),(66,12),(52,-22),(0,-34),(-52,-22),(-66,12),(-120,8)];q=smooth(A,120);c.save();c.translate(0,15);c.drawPath(q,pt(dk(h,.35)));c.restore();fill(c,q,h,8,.16);c.drawPath(poly(spline([(-140,-54),(-60,-82),(40,-84)],16),False),ln(lt(h,.5),7));[rr(c,d*150-12,-6,24,38,6,pt(dk(h,.2))) for d in(-1,1)];c.restore()
def cup(c,x,y,s,h='D9583E',side=1,cof=1.,ad=0.,dy=0.):
    """a coffee cup; ad = the shelf sits on the rim, dy = how far above it still is"""
    G(c,x,y,s);c.drawPath(ell(0,150,190,20),pt(NV,.18));q=skia.Path();q.addArc(skia.Rect.MakeLTRB(side*190-70,-70,side*190+70,90),0,360);c.drawPath(q,ln(dk(h,.12),30));fill(c,smooth([(-190,-100),(-186,40),(-150,136),(0,150),(150,136),(186,40),(190,-100)],90),h,18,.2);c.drawPath(ell(0,-100,192,54),pt(lt(h,.3)));c.drawPath(ell(0,-98,172,44),pt('4A2A1E'));c.drawPath(ell(-30,-104,110,22),pt('6B3E2A'))
    if ad>0:shelfp(c,0,-96-dy,1.02)
    c.restore()
def stache(c,x,y,s,h='5B3A2A',up=0.,wet=0.):
    """mouth and mustache from the front"""
    G(c,x,y,s);fill(c,smooth([(-330,-420),(330,-420),(350,-60),(250,190),(90,290),(-90,290),(-250,190),(-350,-60)],90),'F0BFA0',22,.14);c.drawPath(smooth([(-70,-150),(-88,-90),(-40,-66),(0,-58),(40,-66),(88,-90),(70,-150)],50),pt(dk('F0BFA0',.14)));c.drawPath(smooth([(-90,64),(0,48),(90,64),(60,104),(0,114),(-60,104)],50),pt('C9606A'));c.drawPath(poly(spline([(-84,72),(0,80),(84,72)],16),False),ln('7A2E3E',8))
    for d in(-1,1):c.save();c.scale(d,1);c.rotate(-up);fill(c,smooth([(0,-40),(60,-56),(150,-26),(226,-40),(262,-86),(250,-10),(170,44),(70,48),(0,20)],70),mixc(h,'3A1E16',wet),9,.22);[c.drawPath(poly(spline([(20+40*i,-30),(60+44*i,-6),(80+46*i,20)],10),False),ln(lt(h,.18),4)) for i in range(4)];c.restore()
    c.restore()
# ------------------------------------------------ 9 chicken
def hen(c,x,y,s,t,f=1,walk_=0.,comb=1.,look=0.,vest=0.,belt=0.,bag=0.,h='FFFFFF',peck=0.,sad=0.,front=0.):
    """a hen from the side, 300 units high; the pieces close around her"""
    G(c,x,y,s);c.scale(f,1);bob=5*sin(t*2.2);X=walk_
    for k in(1,0):
        ph=(X/110+k*.5)%1;u=ph/.6;fx,ly=((.3-.6*u)*110,0) if ph<.6 else ((-.3+.6*sm((ph-.6)/.4))*110,26*sin(pi*(ph-.6)/.4));q=dk('F0A030',.2*k);px=k*22-10;c.drawPath(tube([(px,-92),(px+14+fx*.4,-52-ly*.6),(px+fx,-8-ly)],[9,7,6],12),pt(q));[c.drawPath(tube([(px+fx,-8-ly),(px+fx+a,-ly)],[6,4]),pt(q)) for a in(-18,16,32)]
    b=[(-150,-250+bob),(-112,-176),(-40,-186+bob),(40,-206+bob),(80,-280+bob),(104,-318+bob),(140,-300+bob),(146,-240+bob),(130,-160),(70,-92),(-20,-78),(-100,-108),(-146,-170)];fill(c,smooth([(-112,-190),(-176,-268+bob),(-196,-232+bob),(-214,-250+bob),(-204,-196),(-226,-196),(-170,-146),(-110,-130)],60),dk(h,.08),6,.12);fill(c,smooth(b,120),h,14,.13)
    wx=smooth([(-70,-168),(10,-176),(50,-150),(10,-116),(-60,-120),(-104,-140)],50)
    if vest<.5:fill(c,wx,dk(h,.05),7,.13);[c.drawPath(poly(spline([(-50+34*i,-150),(-36+34*i,-134),(-16+34*i,-146)],8),False),ln(dk(h,.2),4)) for i in range(3)]
    hx,hy=118,-318+bob;c.save();c.translate(hx,hy);c.rotate(26*peck)
    cb=smooth([(-34,-22),(-40,-40-40*comb),(-18,-34-26*comb),(-4,-48-62*comb),(12,-34-28*comb),(30,-44-40*comb),(34,-20)],60);fill(c,cb,'E0453A',6,.2);fill(c,ell(0,0,46,42),h,8,.13);fill(c,poly([(38,-10),(82,4),(38,16)]),'F0A030',5,.2);c.drawPath(ell(32,34,13,20),pt('E0453A'));o=1-bl(t,1.1,3.3,5.9,8.2,10.4);c.drawPath(ell(14+4*look,-8,9,max(1.2,11*o)),pt('17152E'));o>.6 and c.drawCircle(17+4*look,-12,3.4,pt('FFFFFF'));sad and c.drawPath(poly([(-2,-22+4*sad),(28,-26-6*sad)],False),ln('B0A89A',5));c.restore()
    if vest>0:u=1-sm(vest);G(c,-90*u,-40*u-260*u,1);c.saveLayerAlpha(None,int(255*min(1,vest*3)));fill(c,smooth([(-60,-196),(34,-216),(92,-214),(120,-168),(96,-104),(30,-86),(-50,-88),(-80,-140)],70),'8E7BEA',9,.18);c.drawPath(ell(24,-128,20,14),pt(dk('8E7BEA',.3)));[c.drawCircle(-30+34*i,-150-6*i,6,pt('FFCD40')) for i in range(3)];c.restore();c.restore()
    if belt>0:u=1-sm(belt);G(c,130*u,120*u,1);c.saveLayerAlpha(None,int(255*min(1,belt*3)));c.drawPath(poly(spline([(-64,-190),(-84,-140),(-56,-84)],16),False),ln('E0703A',22));rr(c,-98,-156,34,30,6,pt('F4E2B0'));c.restore();c.restore()
    if bag>0:u=1-sm(bag);G(c,-260*u,30*u,1);c.saveLayerAlpha(None,int(255*min(1,bag*3)));fill(c,smooth([(-92,-184),(-140,-186),(-186,-150),(-184,-92),(-130,-70),(-84,-92)],60),'7FCBE0',9,.18);c.drawPath(poly(spline([(-96,-180),(-108,-132),(-90,-94)],14),False),ln('F4F6F8',10));c.restore();c.restore()
    c.restore()
def vestp(c,x,y,s,k=1.,r=0.):
    if k>0:G(c,x,y,s*k,r);fill(c,smooth([(-120,-120),(-60,-130),(-34,-80),(34,-80),(60,-130),(120,-120),(112,-20),(124,110),(0,126),(-124,110),(-112,-20)],90),'8E7BEA',14,.18);[c.drawCircle(0,-40+54*i,10,pt('FFCD40')) for i in range(3)];c.drawLine(0,-76,0,122,ln(dk('8E7BEA',.25),5));c.restore()
def beltp(c,x,y,s,k=1.,r=0.):
    if k>0:G(c,x,y,s*k,r);fill(c,tube(spline([(-170,20),(-60,-14),(70,14),(170,-12)],30),[24]*30),'E0703A',8,.2);rr(c,-26,-34,64,68,10,pt('F4E2B0'));rr(c,-10,-18,32,36,5,pt('E0703A'));c.restore()
def bagp(c,x,y,s,k=1.,r=0.):
    if k>0:G(c,x,y,s*k,r);fill(c,smooth([(-90,-90),(90,-90),(112,20),(60,112),(-60,112),(-112,20)],80),'7FCBE0',14,.18);rr(c,-104,-112,208,38,18,pt('F4F6F8'));[rr(c,d*66-14,-136,28,44,7,pt('E0703A')) for d in(-1,1)];c.restore()
def yard(c,t,n=0.):
    sky(c,[(0,'8FD0E8'),(260,'B4E0EA'),(520,'DDF0E6')]);clouds(c,t,12,170,n=4);[c.drawPath(ell(q,640,520,110),pt('9CCB90')) for q in(200,1000,1750)];rect(c,-20,618,1960,500,'7DB86C');[rr(c,-20+62*i,506,20,142,6,pt('EFE6D2')) for i in range(33)];rect(c,-20,536,1960,12,'EFE6D2');rect(c,-20,598,1960,12,'EFE6D2');[c.drawPath(poly([(q-9,y),(q-14,y-26),(q,y-6),(q+3,y-34),(q+9,y-5),(q+18,y-22),(q+13,y)]),pt('69A55C')) for i in range(26) for q,y in[(37+i*151%1900,700+(i*97)%340)]]
# ------------------------------------------------ 8 square wheels
AS=math.asinh(1.)
def sqw(c,x,y,a,th,h='E0453A',mark=True):
    """a square wheel: a = half a side, th = turned angle"""
    c.save();c.translate(float(x),float(y));c.rotate(math.degrees(th));rr(c,-a,-a,2*a,2*a,a*.08,pt(NV));rr(c,-a+a*.13,-a+a*.13,2*a-a*.26,2*a-a*.26,a*.05,pt(h));[c.drawPath(ell(q*a*.45,w*a*.45,a*.2,a*.2),pt(dk(h,.3))) for q in(-1,1) for w in(-1,1)];mark and c.drawCircle(a*.72,-a*.72,a*.09,pt(YE));c.restore();c.drawCircle(float(x),float(y),a*.17,pt(CR));c.drawCircle(float(x),float(y),a*.08,pt(NV))
def flatroll(d,a):
    """square wheel on a flat road without sliding: middle (forward offset is d itself), height, angle"""
    n=math.floor((d+a)/(2*a));u=d-n*2*a;th=math.asin(max(-1,min(1,u/(a*2**.5))));return a*2**.5*cos(th),th+n*pi/2+pi/4
def catroll(d,a):
    """square wheel on its own humps: the middle stays level at a*sqrt(2) above the dips"""
    p=2*a*AS;n=math.floor(d/p+.5);x=d-n*p;return a*2**.5,math.atan(math.sinh(x/a))+n*pi/2
def hump(a,X):
    p=2*a*AS;x=(np.asarray(X,float)/p+.5)%1*p-p/2;return a*2**.5-a*np.cosh(x/a)
def track(c,y,a,off,h='C98F5A',k=1.,x0=-20,x1=1940,b=60):
    """the road; y = level of the dips, off = world distance at the left edge"""
    X=np.arange(x0,x1+1,3.);Y=y-hump(a,X+off)*k;q=poly(np.concatenate([np.stack([X,Y],1),[[x1,y+b],[x0,y+b]]]));c.drawPath(q,pt(h));c.drawPath(poly(np.stack([X,Y],1),False),ln(dk(h,.35),9))
def lanes(c,t,d,xs=960,s=1.,rider=True,key='rd',cols=None,flat_=False,D=18,**p):
    """tricycle with three square wheels, each on humps of its own size. d = distance of the front wheel"""
    L=[(-150,58,560),(190,70,0),(-170,84,0)];Y=(790,850,918);R=[]
    for (dx,a,_),y in zip(L,Y):
        o=d*a/70
        if flat_:rect(c,-20,y,1960,56,'B9BFCC');rect(c,-20,y-4,1960,9,'7A8296');z,th=flatroll(o,a)
        else:track(c,y,a,o-(xs+dx),('9A6638','C08850','E6B884')[L.index((dx,a,_))],b=70 if y<900 else 400);z,th=catroll(o,a)
        R.append((xs+dx,y-z,a,th))
    sqw(c,*R[0],'B8452F',False);bx,by=xs-160,(R[0][1]+R[2][1])/2;fx,fy=R[1][0],R[1][1];r=math.atan2(fy-by-40,fx-bx)*.6;S=(xs-112,by-44);hb=(xs+16,by-66)
    # one crank under the seat: both pedals and both feet are computed from the same turned angle
    hipw=np.array([xs-98.,by-62.]);C=np.array([xs-14.,by+50.]);ph=d/62.;PD=[C+(27*cos(ph+e),27*sin(ph+e)) for e in(0,pi)];gr=np.array([xs+4.,by-104.])
    c.drawPath(tube([(bx,by),(xs-30,by-16),(xs+70,by-84)],[13,13,11],14),pt(BL));c.drawLine(bx,by,S[0],S[1],ln(BL,20));c.drawLine(hb[0],hb[1],fx,fy,ln(BL,20));sqw(c,*R[1]);c.drawLine(xs-40,by-18,float(C[0]),float(C[1]),ln("2E6FA8",14))
    far_,near=PD[1],PD[0]
    def ped(p):c.drawLine(*map(float,C),*map(float,p),ln('5A6478',9));rr(c,float(p[0])-24,float(p[1])-5,48,10,5,pt('3A2E3A'))
    def grip():c.drawPath(tube([(hb[0]-4,hb[1]+8),(hb[0]+12,hb[1]-20),(gr[0]+16,gr[1]+2),(gr[0]-14,gr[1])],[9,8,8,8],12),pt('3A2E3A'))
    ped(far_);grip()
    if rider:
        sc=.98;pz=P(**{**dict(bl=(1.3,3.9,6.6,9.4)),**{k:(q[0] if isinstance(q,tuple) and len(q)==1 else q) for k,q in p.items()}})(t);pz={**pz};pz.setdefault('lean',.16)
        M=Man(0,lambda u:0.,flat(0),sc,1,pose=lambda u:pz,cols=cols or KD[2],hatless=True);M.d=lambda u:0.;M.pose=lambda u:pz;fr=M.fr(t);fr['m']=0;fr['X']=0.;loc=lambda q:(np.asarray(q,float)-hipw)/sc
        fr['hip']=np.array([0.,0.]);fr['nk']=fr['R']@np.array([2,-112.]);fr['ft']=[(loc(near-(6,20)),0.),(loc(far_-(6,20)),0.)];fr['hair']=np.zeros((M.n,13,2));Ri=np.linalg.inv(fr['R'])
        for nm,o,g_ in(('arm',-2,gr),('arm2',6,gr+(12,2))):sh=fr['R']@np.array([o,-96.]);h=loc(g_);fr['P'][nm]=Ri@(h-12*nz(h-sh))
        c.save();c.translate(float(hipw[0]),float(hipw[1]));M.wx=lambda l:0.;man.draw(c,fr,M);c.restore();c.save();c.clipRect(skia.Rect.MakeXYWH(float(gr[0])-16,float(gr[1])-30,40,60));c.restore()
    ped(near) if not rider else rr(c,float(near[0])-24,float(near[1])-5,48,10,5,pt('3A2E3A'))
    rr(c,S[0]-52,S[1]-8,110,26,13,pt('3A2E3A'));sqw(c,*R[2])
    if not flat_:
        for (dx,a,_),y in list(zip(L,Y))[1:]:yy=y-hump(a,np.array([d*a/70]))[0];c.drawCircle(float(xs+dx),float(yy),8,pt('FFFFFF'))
    return R
# ------------------------------------------------ 7 ears
def ears(c,x,y,s,fold=0.,r=0.,fold2=0.,h='F4F6F8'):
    """headband with two plain ears; fold bends the right one over"""
    G(c,x,y,s,r)
    for d,f in((-1,fold2),(1,fold)):
        a=-pi/2+d*.16;p0=np.array([d*26.,0.]);p1=p0+76*np.array([cos(a),sin(a)]);b=a+d*2.35*f;p2=p1+66*np.array([cos(b),sin(b)]);q=tube(spline([p0,(p0+p1)/2,p1,(p1+p2)/2,p2],26),np.interp(np.linspace(0,1,26),[0,.35,.75,1],[13,21,17,6]));fill(c,q,h,6,.14);c.drawPath(tube(spline([p0+(p1-p0)*.2,p1,(p1+p2)/2],16),[6]*16),pt('F2A6B4'))
    c.drawPath(poly(spline([(-44,20),(-30,0),(0,-6),(30,0),(44,20)],20),False),ln('E0517A',12));c.restore()
def earman(c,key,t,x,g,s,fold,cols=EAR,f=1,cable=0.,**p):
    """person with the ears; cable = how clearly the hidden cable is shown"""
    def hold(c,h1,h2):
        pass
    X=pp(c,key,t,x,g,s,cols,f,hold=hold,**p);return X
def fing(c,x,y,s,bend=0.,ring_=True,cab=1.,sleeve='8E7BEA',skin='F0BFA0',pull=0.):
    """a hand from the side with one finger that bends; the cable runs from the ring into the sleeve"""
    G(c,x,y,s);k0=np.array([170.,-40.])
    for i,(yy,L) in enumerate(((60,96),(30,120),(-2,130))):q=[(110,yy),(160+L*.3,yy+6),(150+L*.55,yy+34),(116+L*.2,yy+44)];fill(c,tube(q,[30,28,25,22],16),dk(skin,.05*i+.03),6,.14)
    fill(c,smooth([(-120,-74),(40,-86),(150,-76),(184,-30),(170,60),(90,104),(-40,92),(-120,74)],80),skin,12,.16)
    a1=.0+.55*bend;a2=a1+1.15*bend;p1=k0+118*np.array([cos(a1),sin(a1)]);p2=p1+104*np.array([cos(a2),sin(a2)]);fill(c,tube([k0-[40,0],k0,(k0+p1)/2,p1,(p1+p2)/2,p2],[36,34,31,30,27,22],30),skin,9,.16);fill(c,tube([(20,70),(96,120),(168,112)],[36,30,22],16),skin,8,.16)
    m=(k0+p1)/2;n=np.array([-sin(a1),cos(a1)])
    if ring_:c.drawLine(*(m-n*36),*(m+n*36),ln('C9973E',26));c.drawLine(*(m-n*32),*(m-n*4),ln('FFE08A',9))
    if cab>0:q=spline([m-n*40,(100,-112+10*bend),(-20,-104),(-150,-60)],30);c.drawPath(poly(q,False),ln('3A4258',10,cab));c.drawPath(poly(q,False),ln('AEB7C8',4,cab))
    fill(c,smooth([(-900,-150),(-160,-112),(-104,-96),(-96,92),(-160,112),(-900,150)],60),sleeve,16,.18);c.drawPath(tube([(-112,-94),(-104,0),(-112,92)],[14,14,14],12),pt(dk(sleeve,.25)));c.restore()
# ------------------------------------------------ 6 floating figure
def stand(c,x,y,s,see=0.,tr=0.,t=0.):
    """curved stand; its top reaches over the figure"""
    G(c,x,y,s);rr(c,-210,-34,420,44,20,pt('3A4668'));rr(c,-210,-34,420,14,10,pt('5A6A94'));q=spline([(-170,-30),(-230,-260),(-190,-520),(-40,-640),(60,-640)],50);c.drawPath(tube(q,np.linspace(30,24,50)),pt('3A4668'));c.drawPath(tube(q-np.array([7,4]),np.linspace(12,9,50)),pt('5A6A94'));rr(c,-30,-676,150,76,20,pt('3A4668'))
    if see>0:c.saveLayerAlpha(None,int(255*see));rr(c,-14,-664,118,54,12,pt(CR));[c.drawLine(4+15*i,-662,4+15*i,-612,ln('D98A3A',8)) for i in range(7)];rect(c,-2,-606,94,14,'E0453A');c.restore()
    c.restore()
def fay(c,x,y,s,t,wing=0.,mag=0.,f=1,r=0.):
    """our own toy figure: a round little pilot with goggles, a flying suit and paddle wings; wing 0 = still, 1 = beating fast"""
    G(c,x,y,s,r);c.scale(f,1);w=[.12] if wing<=0 else [.0,.2,.4,.6,.8,1.,.5+.5*sin(t*9)];SU='E8743B'
    for i,u in enumerate(w):
        for d in(-1,1):A=(.62 if wing<=0 else .13 if i<6 else .22);c.save();c.translate(-2,-52);c.scale(d,1);c.rotate(-34+70*u*(1 if wing>0 else .2));fill(c,smooth([(0,-5),(50,-12),(100,-34),(146,-26),(152,4),(110,24),(50,10),(0,7)],50),'E7DCFF',0,0,A);c.drawLine(8,0,128,-6,ln('B7A2E8',4,A));c.restore()
    for d in(-1,1):fill(c,tube([(d*13,0),(d*14+3*sin(t*1.6),24),(d*14,40)],[13,12,11],10),SU,4,.18);rr(c,d*14-14+3*d,36,28,20,8,pt('3A2E4A'))
    fill(c,smooth([(-24,-80),(24,-80),(36,-40),(32,2),(0,12),(-32,2),(-36,-40)],50),SU,7,.18);c.drawLine(0,-74,0,6,ln('FFD23E',5));rr(c,-33,-26,66,11,5,pt('3A2E4A'))
    for d in(-1,1):fill(c,tube([(d*26,-68),(d*48,-50+3*sin(t*2+d)),(d*58,-66)],[10,9,8],10),SU,4,.16);c.drawCircle(d*60,-70,10,pt('3A2E4A'))
    c.drawPath(ell(0,-114,38,36),pt('C98A5E'));fill(c,smooth([(-42,-104),(-42,-138),(0,-158),(42,-138),(42,-104),(36,-86),(30,-112),(0,-124),(-30,-112),(-36,-86)],60),'5A3E8A',5,.18)
    [c.drawCircle(d*16,-134,13,pt('FFD23E')) or c.drawCircle(d*16,-134,8.5,pt('9CE4F2')) for d in(-1,1)];o=1-bl(t,1.4,4.2,7.);[c.drawPath(ell(d*13,-106,4.4,max(1,6.4*o)),pt('17152E')) for d in(-1,1)];c.drawPath(poly(spline([(-10,-93),(0,-87),(10,-93)],8),False),ln('5A2A2E',3.6))
    fill(c,smooth([(-26,-86),(0,-78),(26,-86),(24,-72),(0,-66),(-24,-72)],30),'3DBE9A',3,.16)
    if mag>0:rr(c,-24,-160,24,20,5,pt('E0453A',mag));rr(c,0,-160,24,20,5,pt('F4F6F8',mag))
    c.restore()
def field(c,x,y0,y1,t,k=1.,h=YE,n=3):
    """pull of the magnet as moving lines, an idea and not a measurement"""
    if k<=0:return
    for d in range(-n,n+1):
        q=spline([(x+d*13,y1),(x+d*(24+7*abs(d)),(y0+y1)/2),(x+d*13,y0)],40);p=ln(h,6,.75*k);p.setPathEffect(skia.DashPathEffect.Make([18,14],-t*60));c.drawPath(poly(q,False),p)
# ------------------------------------------------ 5 horse
def horse(c,x,y,s,X=0.,t=0.,r=0.,h='9A5E38',mane='3A2430',eat=0.,sweat=0.,f=1,joy=0.):
    """horse from the side, 420 units high; X = distance walked, the hooves stay planted"""
    G(c,x,y,s);c.scale(f,1);L=230.;b=5*sin(4*pi*X/L)
    for k,hx,bd in((.25,-128,1),(.75,112,-1)):hleg(c,X,L,k,hx,dk(h,.25),bd)
    fill(c,smooth([(-176,-286+b),(-226,-262),(-244,-190),(-226,-120+10*sin(t*2)),(-206,-150),(-204,-220),(-172,-250)],50),mane,5,.2)
    fill(c,smooth([(-190,-262+b),(-120,-312+b),(0,-292+b),(100,-316+b),(150,-296+b),(176,-226+b),(130,-170+b),(0,-150+b),(-120,-166+b),(-188,-206+b)],110),h,16,.2)
    a=lerp(0,58,eat)+3*sin(4*pi*X/L+1);c.save();c.translate(120,-268+b);c.rotate(a);fill(c,smooth([(-34,34),(-26,-40),(40,-150),(92,-188),(122,-160),(104,-110),(70,0),(30,60)],80),h,12,.2);[c.drawPath(tube([(-20+30*i*.55,-34-32*i),(-42+28*i*.6,-20-30*i+6*sin(t*3+i))],[15,5]),pt(mane)) for i in range(5)];c.translate(96,-160);c.rotate(-a*.35);fill(c,poly([(-18,-18),(-12,-62),(12,-24)]),h,4,.2);fill(c,smooth([(-32,-14),(0,-36),(48,-20),(120,34),(132,62),(108,78),(60,56),(0,34),(-30,20)],80),h,8,.2);fill(c,smooth([(92,28),(130,46),(132,66),(108,80),(84,62)],40),dk(h,.3),4,.2);o=1-bl(t,1.2,3.8,6.1,8.7);c.drawPath(ell(30,-4,6,max(1.2,8*o)),pt('17152E'));c.drawCircle(120,50,4,pt('17152E'));c.drawPath(poly(spline([(94,70),(84,60),(74,56-8*joy)],8),False),ln(dk(h,.5),4));c.drawPath(poly(spline([(-12,-36),(6,-8),(-6,24)],10),False),ln('E0453A',8));c.drawPath(poly(spline([(54,-16),(66,16),(50,50)],10),False),ln('E0453A',8));sweat>0 and [drop(c,-20+i*34,-60-((t*70+i*30)%60),9*sweat,'BFEFFF',1-((t*70+i*30)%60)/60) for i in range(3)];c.restore()
    for k,hx,bd in((.75,-140,1),(.25,124,-1)):hleg(c,X,L,k,hx,h,bd)
    c.restore()
def hleg(c,X,L,k,hx,h,bd):
    p=(X/L+k)%1;u=p/.6;fx,ly=((.3-.6*u)*L,0) if p<.6 else ((-.3+.6*sm((p-.6)/.4))*L,34*sin(pi*(p-.6)/.4));a=np.array([hx,-206.]);e=np.array([hx+fx*.75,-22-ly]);kn,an=ik(a,e,98,96,bd);fill(c,tube([a,(a+kn)/2,kn,(kn+an)/2,an],[36,27,18,13,14],20),h,6,.2);fill(c,poly([(an[0]-15,an[1]-4),(an[0]+13,an[1]-4),(an[0]+22,an[1]+20),(an[0]-20,an[1]+20)]),'2E2430',3,.2)
def tread(c,x,y,s,th,d,t,fn=None,crank=0.,rail=True):
    """the moving floor: tilts around its left end; d = how far the belt has run"""
    G(c,x,y,s);rect(c,-460,20,920,26,'4A3A40');c.save();c.translate(-380,0);c.rotate(-th);[ (c.drawCircle(q,0,34,pt('3A4258')),[c.drawLine(q,0,q+cos(d/34+i*pi/2)*26,sin(d/34+i*pi/2)*26,ln('AEB7C8',6)) for i in range(4)]) for q in(0,760)];rr(c,-40,-48,840,24,12,pt('8A5A36'));rr(c,-40,24,840,20,10,pt('6E4630'))
    for i in range(23):q=(i*36+(-d)%36)-24;-36<q<796 and rect(c,q,-48,6,24,'5E3A26')
    rail and [c.drawLine(q,-40,q,-330,ln('6E4630',18)) for q in(20,740)];rail and c.drawLine(10,-318,750,-318,ln('6E4630',16))
    if fn:c.save();c.translate(380,-48);fn(c);c.restore()
    c.restore();ex_=380*cos(math.radians(th));e=np.array([-380+760*cos(math.radians(th)),-760*sin(math.radians(th))]);[c.drawLine(e[0]-20,34-14*i,e[0]+20,26-14*i,ln('8E95A8',7)) for i in range(int(max(0,-e[1])/14)+1)];c.drawLine(e[0],30,e[0],e[1],ln('C9D2DA',12));c.save();c.translate(float(e[0]),44);c.rotate(math.degrees(crank));rr(c,-46,-8,92,16,8,pt('E0703A'));c.restore();c.restore()
def deck(c,t,roll=0.,k='8A5E3C'):
    """below deck; the lamp hangs straight down while the ship rolls"""
    c.drawPaint(pt(k));[rect(c,-300,-200+92*i,2600,6,dk(k,.22)) for i in range(16)];[rect(c,-120+420*i,-200,46,1500,dk(k,.3)) for i in range(6)];rect(c,-300,860,2600,500,dk(k,.38));[rect(c,-300,900+60*i,2600,6,dk(k,.5)) for i in range(5)]
    for q in(300,1140):
        c.drawCircle(q,300,86,pt('5B4334'));c.save();c.clipPath(ell(q,300,68),skia.ClipOp.kIntersect,True);c.translate(q,300);c.rotate(-roll);rect(c,-120,-120,240,260,'8FA6BE');rect(c,-120,10,240,200,'3E6A8A');c.restore();c.drawCircle(q,300,68,ln('C9973E',9))
def hung(c,x,y,roll):c.save();c.translate(x,y);c.rotate(-roll);c.drawLine(0,0,0,90,ln('2A2436',6));c.drawCircle(0,120,120,pt('FFD98A',.12));rr(c,-26,86,52,66,10,pt('C9973E'));rr(c,-17,96,34,46,6,pt('FFF3C8'));c.restore()
def stormsea(c,t,k=1.):
    sky(c,[(0,'3A4560'),(240,'4A5872'),(480,'5E708A')]);[cloud(c,(i*420+t*40)%2300-200,150+60*(i%2),230,'566480',1,i) for i in range(6)];rainf(c,t,60,.35)
def liner(c,x,y,s,t,r=0.):
    G(c,x,y,s,r);steam(c,-60,-330,t,8,12,200,.55,.8,4,dr=-190,h='4A4F5E');steam(c,90,-330,t+3,8,12,200,.55,.8,5,dr=-190,h='4A4F5E');[c.drawLine(q,-150,q,-420,ln('4A3226',12)) for q in(-260,250)];[rr(c,q-32,-330,64,180,8,pt('D9583E')) for q in(-60,90)];[rect(c,q-32,-330,64,30,'2A2436') for q in(-60,90)];rr(c,-230,-170,440,60,8,pt('F4E8D4'));[c.drawCircle(-200+45*i,-140,10,pt('FFE3A0')) for i in range(10)];fill(c,poly([(-430,-116),(470,-130),(400,60),(-370,60)]),'2E3A52',14,.2);rect(c,-405,-60,840,10,'F4E8D4');[c.drawCircle(-330+66*i,-20,11,pt('FFE3A0')) for i in range(11)];c.restore()
def waves(c,t,y,h,amp=26,seed=0,foam=True):
    X=np.arange(-20,1961,20.);Y=y+amp*np.sin(X*.006+t*1.5+seed)+amp*.4*np.sin(X*.015-t*1.1+seed*2);c.drawPath(poly(np.concatenate([np.stack([X,Y],1),[[1960,1200],[-20,1200]]])),pt(h));foam and c.drawPath(poly(np.stack([X,Y],1),False),ln(lt(h,.45),6,.8))
# ------------------------------------------------ 4 water shoes
def lake(c,t,cam=0.,y=760):
    sky(c,[(0,'8FD0E8'),(240,'B4E0EA'),(480,'E4F2E6')]);clouds(c,t,12,150,n=4,cam=cam);[peak(c,(q-cam*.12)%2600-300,y-60,w,h,k,.25,i+2) for i,(q,w,h,k) in enumerate(((300,760,330,'7FA6B8'),(1000,900,420,'8CB2C0'),(1900,800,350,'7FA6B8')))];[fir(c,(i*150-cam*.4)%2250-160,y-36,.42+.10*(i%3),'3E7A5A',t) for i in range(15)];rect(c,-20,y-44,1960,18,'8CB56E');rect(c,-20,y-28,1960,500,'5FB4CC');g=np.random.default_rng(3);[c.drawLine((q-cam*z+10*sin(t+i))%2100-90,yy,(q-cam*z+10*sin(t+i))%2100-90+w,yy,ln('8FD3E2',5)) for i,(q,yy,w,z) in enumerate(zip(g.uniform(0,2100,34),g.uniform(y,1060,34),g.uniform(40,160,34),g.uniform(.7,1.,34)))]
def ski(c,x,y,s,pad_=0.,h='F2A23C',see=0.,lift=0.):
    """one long float from the side; the paddle hangs from a hinge behind it. pad_ 0 = digs in, 1 = floats up"""
    G(c,x,y-lift,s,-lift*.10);a=lerp(92,8,pad_);c.save();c.translate(-250,-6);c.rotate(180-a);fill(c,smooth([(0,-9),(70,-22),(126,-26),(140,0),(126,26),(70,22),(0,9)],50),'E0453A',6,.2);c.restore();fill(c,smooth([(-262,-30),(200,-34),(290,-60),(300,-44),(236,14),(-240,16),(-268,0)],80),h,9,.2);c.drawPath(poly(spline([(-230,-12),(0,-13),(230,-20)],10),False),ln(CR,7));c.drawCircle(-250,-6,11,pt(NV));c.drawCircle(-250,-6,5,pt(CR));rr(c,-46,-54,96,26,10,pt('3A4258'));c.restore()
def cyc(t,T=2.6):
    """stride on the water: forward -1..1 of the near foot, and whether each foot pushes"""
    u=(t/T)%1;q=2*u if u<.5 else 2-2*u;return -cos(2*pi*u),u<.5
def wader(c,key,t,x,y,s=1.05,T=2.6,cols=LAKE,poles=True,go=True,sail=0.,out=None,**p):
    """a person on two floats: one foot pushes back while the other glides forward"""
    q,fw=cyc(t,T);
    if sail:q=.25
    L=44*q;dn=lambda f:0. if f else 1.
    ski(c,x-L*s,y-16*s,.62*s,dn(fw) if not sail else 1.,dk('F2A23C',.2))
    hp=np.array([x,y-190*s])
    M=Man(0,lambda u:0.,flat(0),s,1,pose=lambda u:{},cols=cols,hatless=True);X0=.0
    pz=P(**{**dict(bl=(1.3,3.9,6.6,9.4)),**p})(t);pz={**dict(lean=.10),**pz};w=26*q;pz.setdefault('arm',(62+w,-66));pz.setdefault('arm2',(62-w,-66));M.pose=lambda u:pz;M.d=lambda u:0.
    fr=M.fr(t);fr['m']=0;fr['ft']=[(np.array([L,-34.]),0.),(np.array([-L,-34.]),0.)];fr['hair']=np.zeros((M.n,13,2));dy=-34;fr['hip']=np.array([0.,-198.]);fr['nk']=fr['hip']+fr['R']@np.array([2,-112.]);M.wx=lambda l:x
    def hold(c,h1,h2):
        if out is not None:out['h']=[(x+s*h[0],y+s*h[1]) for h in(h1,h2)]
        if not poles:return
        for h,z,f in((h2,-1,not fw),(h1,1,fw)):
            b=np.array([h[0]-34-20*z*q,-2.]);c.drawLine(float(h[0]),float(h[1]-14),float(b[0]),float(b[1]),ln('5B4334',7));a=lerp(80,10,0. if not f else 1.);c.save();c.translate(float(b[0]),float(b[1]));c.rotate(180-a);fill(c,smooth([(0,-6),(40,-14),(52,0),(40,14),(0,6)],24),'E0453A',3,.2);c.restore()
    c.save();c.translate(0,y);man.draw(c,fr,M,hold=hold);c.restore();ski(c,x+L*s,y,.62*s,1. if fw else 0.)
    if not fw and not sail:[c.drawCircle(x-150*s-i*22,y+6+6*sin(t*9+i),7-i,pt('FFFFFF',.8)) for i in range(5)]
# ------------------------------------------------ 3 tail
def tailp(c,x,y,s,a=0.,h='B8693A',t=0.,L=5,flip=1):
    """a robot tail with visible joints; a = how far it swings"""
    G(c,x,y,s);c.scale(flip,1);p=np.array([0.,0.]);an=2.5;Q=[p]
    for i in range(7):an2=an-.17*i+a*(.16+.09*i);p=p+56*np.array([cos(an2),sin(an2)*.75+.1]);Q.append(p)
    q=spline(Q,60);fill(c,tube(q,np.interp(np.linspace(0,1,60),[0,.3,.8,1],[34,42,34,8])),h,12,.2);[c.drawCircle(*map(float,Q[i]),9,pt(dk(h,.3))) for i in range(1,6)];fill(c,tube(spline([Q[-3]*.4+Q[-2]*.6,Q[-2],Q[-1]],14),np.linspace(30,8,14)),CR,7,.14);rr(c,-26,-30,56,60,14,pt('3A4258'));c.drawCircle(2,0,12,pt(CY));c.restore()
def wagger(c,key,t,x,g,s,a,cols=COOL,band=True,f=1,sig=0.,glass=False,**p):
    k={**cols};X=x
    tailp(c,x-f*30*s,g-178*s,s*.62,a,t=t,flip=f);pos={}
    def hold(c,h1,h2):pos['h']=(h1,h2)
    X=pp(c,key,t,x,g,s,k,f,hold=hold,**p);return X
def headgear(c,x,y,s,f=1,glass=False,band=True):
    G(c,x,y,s);c.scale(f,1);band and (c.drawPath(poly(spline([(-34,-52),(0,-60),(38,-50)],16),False),ln('E0E6F0',11)),[c.drawCircle(q,yy,8,pt(CY)) for q,yy in((-26,-55),(4,-60),(30,-53))]);glass and (rr(c,18,-46,34,20,7,pt('17152E')),c.drawLine(18,-38,-12,-36,ln('17152E',5)));c.restore()
# ------------------------------------------------ 2 swing
def park(c,t,n=0.):
    sky(c,[(0,'9AD6EA'),(300,'C2E8EA'),(560,'EAF5E0')]);clouds(c,t,10,140,n=4);[c.drawPath(ell(q,820,560,190),pt('9CCB82')) for q in(150,900,1700)];rect(c,-20,850,1960,300,'86BC6E');[c.drawPath(tube([(q,880+(i*53)%170),(q+4*sin(t*2+i),862+(i*53)%170)],[4,1]),pt('6CA45A')) for i,q in enumerate(range(30,1920,70))]
def bigtree(c,x=470,y=900,t=0.):
    fill(c,smooth([(x-70,y),(x-46,y-260),(x-60,y-560),(x+50,y-560),(x+48,y-260),(x+90,y)],60),'8A5E3C',16,.22);fill(c,tube([(x,y-560),(x+300,y-630),(x+760,y-640)],[44,34,22],30),'8A5E3C',12,.22);[c.drawCircle(x+dx+5*sin(t*.8+i),y-640+dy,r,pt(mixc('5FA85A','4C9A66',(i%3)/2))) for i,(dx,dy,r) in enumerate(((-190,-20,150),(-60,-110,170),(120,-130,150),(300,-120,130),(-120,-200,150),(60,-230,160),(520,-70,100),(700,-50,84)))]
def swing(c,x,y,L,a,s=1.,who_=None,t=0.,pull=0.,gap=74):
    """swing seen from the front; a = angle to the side, both chains stay parallel. pull -1/+1 = which chain bends inward"""
    ox=sin(a)*L;oy=cos(a)*L;S=[]
    for d in(-1,1):
        p0=np.array([x+d*gap*s,y]);p1=p0+[ox,oy];b=(p0*.38+p1*.62)-np.array([d*30*s*max(0,pull*d),0]);S.append(b);q=[p0,b,p1] if who_ else [p0,p1];c.drawPath(poly(q,False),ln('5A6478',9*s**.5));n=int(L/26);[c.drawCircle(*map(float,(lerp(p0,b,i/n/.62) if i/n<.62 else lerp(b,p1,(i/n-.62)/.38)) if who_ else lerp(p0,p1,i/n)),5*s**.5,pt('8E99AE')) for i in range(n)]
    m=np.array([x+ox,y+oy]);
    if who_:sitter(c,m[0],m[1],s,a,S,who_,t,pull)
    G(c,m[0],m[1],s,0);rr(c,-96,-10,192,26,9,pt('C9473A'));rr(c,-96,-10,192,9,5,pt('E0705E'));c.restore();return m
def sitter(c,x,y,s,a,H_,k,t,pull=0.):
    """person from the front on the seat; hands on the chains. k = dict(jac,tro,hair,skin,mood)"""
    G(c,x,y,s);sk=k['skin'];lean=-math.degrees(a)*.25;sw_=20*sin(-a*2);[ (fill(c,tube([(d*26,-8),(d*32+sw_*.4,46),(d*30+sw_,108)],[25,22,17],16),k['tro'],7,.2),fill(c,ell(d*30+sw_*1.1,122,24,15),'7A4A32',5,.2)) for d in(-1,1)]
    c.rotate(lean);hs=[((h[0]-x)/s,(h[1]-y)/s) for h in H_];hs=[rot(-math.radians(lean))@np.array(h) for h in hs]
    fill(c,smooth([(-50,-120),(0,-132),(50,-120),(56,-60),(44,6),(-44,6),(-56,-60)],70),k['jac'],10,.2);rr(c,-13,-150,26,34,8,pt(dk(sk,.12)))
    for d,h in zip((-1,1),hs):e,g=ik(np.array([d*46.,-108.]),h,74,70,-d);fill(c,tube([(d*46.,-108.),e,g],[18,15,12],20),k['jac'],5,.2);c.drawCircle(float(h[0]),float(h[1]),15,pt(sk))
    hy=-196;fill(c,smooth([(-46,hy-16),(-40,hy+30),(0,hy+54),(40,hy+30),(46,hy-16),(0,hy-54)],60),sk,8,.14);fill(c,smooth([(-52,hy+6),(-56,hy-34),(-20,hy-66),(24,hy-64),(56,hy-32),(52,hy+4),(38,hy-22),(0,hy-30),(-36,hy-20)],70),k['hair'],7,.2);k.get('long') and [fill(c,tube([(d*48,hy-10),(d*56,hy+34),(d*46,hy+70)],[13,15,6],14),k['hair'],4,.2) for d in(-1,1)]
    o=1-bl(t+k.get('ph',0),1.2,3.6,5.8,8.1,10.3);m=k.get('mood','joy');g=6*sin(a*3)
    for d in(-1,1):c.drawPath(ell(d*17+g*.5,hy+2,5.5,max(1.2,(8 if m!='worry' else 9)*o)),pt('17152E'));c.drawPath(poly([(d*8+g*.4,hy-14-(6 if m=='worry' else 0)),(d*26+g*.4,hy-14+(5 if m=='worry' else -2 if m=='joy' else 1))],False),ln(dk(k['hair'],.2),4.5))
    if m=='joy':c.drawPath(smooth([(-17+g*.5,hy+22),(17+g*.5,hy+22),(9+g*.5,hy+37),(-9+g*.5,hy+37)],30),pt('7A2438'));rect(c,-12+g*.5,hy+22,24,5,'FFFFFF')
    elif m=='yell':q=10+3*sin(t*22);c.drawPath(ell(g*.5,hy+32,14,q+6),pt('7A2438'));rect(c,-8+g*.5,hy+18,16,4,'FFFFFF')
    elif m=='worry':c.drawPath(poly(spline([(-12+g*.5,hy+34),(g*.5,hy+27),(12+g*.5,hy+34)],10),False),ln('7A2438',5))
    else:c.drawLine(-10+g*.5,hy+30,10+g*.5,hy+30,ln('7A2438',5))
    c.restore()
SP=[dict(jac='4C9A66',tro='3A4668',hair='4A3226',skin='E9B592'),dict(jac='E77C8A',tro='3A4A7A',hair='7A4A32',skin='F0BFA0',long=1,ph=.6),dict(jac='FFB13B',tro='2E5E6E',hair='2B1D2E',skin='8A5636',ph=1.4),dict(jac='6FA0D0',tro='4A3B54',hair='D9A24B',skin='F2C9A8',ph=2.1)]
def sang(t,A=.42,w=2.3):return A*sin(t*w)
