from pat import *
FL='F2B544';FL2='E09A34'
def plain(c,a=FL,b=FL2,y=900):c.drawPaint(pt(a));rect(c,-20,y,1960,300,b);c.drawPath(ell(960,y+70,900,40),pt(dk(b,.12),.35))
# ================================================================ opening
@shot(0.)
def walks(c,t,T):
    a=wd(1,'four legs')-.1;b=wd(1,'a long')-.1;d=wd(1,'and a mouth')-.1;plain(c);X=60+88*t;s=1.2;x=-330+88*s*t
    dino(c,x,985,s,t,X,op=sm((T-d-.2)/.7)*(1-.6*sm((T-d-1.7)/.6)),sil=NV)
    label(c,'FOUR LEGS',330,140,T-a,64);label(c,'A LONG TAIL',760,140,T-b,64);label(c,'A MOUTH THAT OPENS',1240,140,T-d,64,bg=YE)
@shot(v(2)-.2)
def isnt(c,t,T):
    a=v(3)-.1;b=v(4)-.1;g=wd(4,"what's inside")-.1;plain(c);cam_(c,lerp(1.,1.1,sm(t/7.)),960,640,960,620);dino(c,640,985,1.2,t,199.5,sil=NV,wag=.7);c.resetMatrix()
    if T<b:no(c,'NOT ALIVE',700,140,t-.1,76);no(c,'NOT A ROBOT',1240,140,T-a,76)
    else:__import__('readable').paperp(c,lerp(1640,1560,sm((T-b)/.5)),640,.74,T-b,back((T-b)/.4),4,fn=lambda c:text(c,'?',0,62,210,OG),R=('A real patent.','What is it for?','See number one.'));label(c,'THE PATENT IS FOR WHAT’S INSIDE',780,120,T-g,64,bg=YE);question(c,620,690,230,(T-g-.3)/.4)
@shot(v(5)-.2)
def rules(c,t,T):
    a=wd(5,'because')-.1;b=v(6)-.1;d=v(7)-.1;e=wd(7,'and you get')-.1;dots(c,'23356E','2C4080',t)
    if T<d:
        for i in range(10):
            n=10-i;x=230+365*(i%5);y=480+390*(i//5);q=back((t-.1-.09*i)/.35);hot=n==1
            if q<=0:continue
            G(c,x,y+5*sin(t*1.9+i*.9),q*(1+.10*(hot and T>a)*(1+.4*sin(t*6))),(-2,1.5,-1,2,-1.5)[i%5]);rr(c,-128,-168,276,350,12,pt(NV,.25));rr(c,-138,-178,276,350,12,pt(YE if hot else 'FFFDF4'));text(c,'PATENT',0,-126,44,NV);rr(c,-104,-104,208,170,8,pt('FFFFFF'));text(c,str(n),0,44,170,NV);[rr(c,-104,92+24*j,(208,160)[j],9,4,pt('8E99B4')) for j in(0,1)]
            if T>b and not hot:c.save();c.translate(112,150);check_ok(c,T-b-.1*i);c.restore()
            c.restore()
        label(c,'THE ANSWER: NUMBER ONE',800,120,T-a if T<b else -1,72,bg=YE);label(c,'NINE MORE REAL PATENTS',800,120,T-b,72)
    else:
        u=T-d;panel(c,600,570,760,640,back(u/.35));u>.2 and (c.save(),shelfp(c,600,560,1.5*back((u-.25)/.4),6*sin(t*1.2)),c.restore());label(c,'1. YOU SEE ONE PIECE',600,150,u-.1,64)
        if T>e:
            k=back((T-e)/.35);z=min(2.99,max(0,(T-e-.4)*1.));G(c,1370,570,k*1.9);c.drawCircle(0,0,150,pt('FFFFFF'));ring(c,0,0,118,1-z/3,OG,22);text(c,str(3-int(z)),0,54,156,NV);c.restore();label(c,'2. THREE SECONDS TO GUESS',1130,960,T-e-.2,64,bg=YE)
def check_ok(c,u,s=40):
    if u>0:k=1+1.1*(1-sm(u/.18));c.save();c.scale(k,k);c.drawCircle(0,0,s,pt('FFFFFF'));c.drawCircle(0,0,s-6,pt(GR));check(c,0,0,s*.45,1,'FFFFFF');c.restore()
# ================================================================ 10 the shelf
card(ve(7)+.95,10)
@shot(v(8)-.2)
def plastic(c,t,T):
    a=wd(9,'with a gap')-.1;q=ve(10)+.35;dots(c,'2F7F8A','388A95',t);c.drawPath(ell(900,820,420,36),pt(NV,.22));shelfp(c,900,560+10*sin(t*1.5),2.7*back(t/.4),5*sin(t*.8));label(c,'A FLAT BIT OF PLASTIC',800,120,T-v(9) if T<v(10)-.1 else -1,70);T>a and halo(c,900,506+10*sin(t*1.5),150,70,T-a,YE);label(c,'WHAT IS IT FOR?',800,120,T-v(10),84,bg=YE);guess(c,T-q)
def sipper(c,key,t,x,sip,wet=0.,shelf=False,**p):
    """man who lifts the cup to his mouth; sip 0..1"""
    A=np.array([lerp(88,97,sip),lerp(-48,-100,sip)])
    def hold(c,h1,h2):
        G(c,float(h1[0])-36,float(h1[1])-2,.135,-20*sip);cup(c,0,0,1.,side=1,ad=1. if shelf else 0.);c.restore();x,y=map(float,h1);[c.drawPath(tube([(x+9,y-9+5.6*j),(x-1,y-10+5.6*j),(x-7,y-8+5.6*j)],[3.6,3.6,3.2]),pt(dk('F0BFA0',.05+.05*(j%2)))) for j in range(4)];c.drawPath(tube([(x+8,y-12),(x-3,y-15)],[4,3.4]),pt('F0BFA0'))
    pp(c,key,t,x,1500,3.5,MUS,hold=hold,arm=(tuple(A),),D=14,shade=False,**p)
def cafe(c,t,wall='7A4A5E',st='84536A'):
    c.drawPaint(pt(wall));[rect(c,i*160,-10,80,1100,st) for i in range(13)];rr(c,1180,240,470,420,20,pt('F4E8D4'));rr(c,1204,264,422,372,12,pt('9CD0EA'));c.save();c.clipRect(skia.Rect.MakeXYWH(1204,264,422,372));[c.drawPath(ell(1300+170*i,640,150,90),pt('7DB86C')) for i in(0,1)];c.restore();rect(c,1405,250,16,400,'F4E8D4');rect(c,-20,930,1960,200,'5B3626');rect(c,-20,920,1960,18,'8A5432')
@shot(v(11)-.2)
def keeps(c,t,T):
    b=wd(11,'out of')-.1;cafe(c,t);sip=sm((t-.3)/.7)*(1-sm((T-v(12)+.9)/.5));sipper(c,'kp',t,640,sip,shelf=True,smile=(.6,(1.6,.5,1.)),joy=(0.,(2.2,.5,.9)),gaze=(1,.35),lean=(.02,));t>.8 and steam(c,960,440,t,5,30,170,.35,.5,2);label(c,'IT KEEPS COFFEE OUT OF YOUR MUSTACHE',800,120,T-b,62,bg=YE)
@shot(v(12)-.2)
def snap_(c,t,T):
    b=v(13)-.1;s=wd(13,'onto')-.0;dots(c,'E9C88F','E2BE80',t);k=back(t/.4);dy=lerp(140,0,sm((T-s)/.35)**2) if T>b else 140+9*sin(t*2);cup(c,900,680,1.55*k,ad=1. if t>.3 else 0,dy=dy)
    if T>s+.33:u=T-s-.33;[c.drawLine(900+d*(330+90*u*3),540+30*e,900+d*(370+130*u*3),534+50*e,ln('FFFFFF',10,max(0,1-u*2))) for d in(-1,1) for e in(-1,0,1)]
    steam(c,900,430 if T<s+.3 else 400,t,5,60,190,.35,.6,2)
    label(c,'MUSTACHE CUP ADAPTOR',800,110,T-wd(12,'mustache') if T<b else -1,72,bg=YE);label(c,'SNAP!',1390,400,T-s-.33,96,bg=YE);rec(c,'US PATENT 3,944,112 · GEORGE W. MILLER · 1976',T-v(12)-.5)
@shot(v(14)-.2)
def rests(c,t,T):
    b=wd(14,'and the drink')-.1;c.drawPaint(pt('7A4A5E'));u=sm((t-.2)/.9);wy=330+5*sin(t*2.6)*u;stache(c,960,wy,1.35);G(c,960,lerp(1080,722,u)+9*sin(t*2.6)*u,1.75,1.6*sin(t*1.3)*u);fill(c,smooth([(-190,-100),(-186,40),(-150,136),(0,150),(150,136),(186,40),(190,-100)],90),'D9583E',18,.2);c.drawPath(ell(0,-100,192,54),pt('F0A090'));c.drawPath(ell(0,-98,172,44),pt('4A2A1E'));shelfp(c,0,-98,1.02);c.restore()
    if u>.9:stache_top(c,960,wy,1.35)
    if T>b:
        for i in range(3):q=((T-b)*.8+i/3)%1;drop(c,960+(-1,1,0)[i]*22,lerp(566,450,q),13,'6B3E2A',sin(pi*q))
        arrow(c,(960,600),(960,470),CY,sm((T-b)/.4),13)
    label(c,'THE MUSTACHE STAYS DRY',560,960,t-1.2,58);label(c,'THE DRINK COMES THROUGH THE GAP',1300,960,T-b,58,bg=YE)
def stache_top(c,x,y,s):
    G(c,x,y,s);h='5B3A2A'
    for d in(-1,1):c.save();c.scale(d,1);fill(c,smooth([(0,-40),(60,-56),(150,-26),(226,-40),(262,-86),(250,-10),(170,44),(70,48),(0,20)],70),h,9,.22);[c.drawPath(poly(spline([(20+40*i,-30),(60+44*i,-6),(80+46*i,20)],10),False),ln(lt(h,.18),4)) for i in range(4)];c.restore()
    c.restore()
@shot(v(15)-.2)
def hands(c,t,T):
    b=v(16)-.1;l=wd(16,'left')-.1;r=wd(16,'right')-.1;dots(c,'8E7BEA','9988EE',t)
    for x,sd,tt,co in((520,-1,l,'6FA0D0'),(1400,1,r,'E77C8A')):
        e=sm((t-.2)/.6);y=620+14*sin(t*1.8+sd);c.save();c.translate(x+sd*700*(1-e),0);c.scale(-sd if 0 else 1,1);cup(c,0,y,1.25,side=sd,ad=1.);G(c,sd*300,y+10,1.);c.scale(sd,1);fill(c,tube([(90,40),(320,90),(720,150)],[62,78,96],20),co,14,.2);[fill(c,tube([(-34,-46+38*i),(20,-52+38*i),(74,-24+30*i)],[22,24,26],14),'F0BFA0',6,.14) for i in range(4)];fill(c,smooth([(20,-70),(110,-50),(140,20),(110,90),(40,96)],50),'F0BFA0',9,.14);c.restore();c.restore()
    label(c,'LEFT-HANDED',520,960,T-l,64,bg=YE);label(c,'RIGHT-HANDED',1400,960,T-r,64,bg=YE);label(c,'HE THOUGHT OF EVERYBODY',800,120,T-v(15) if T<b+4 else -1,70)
@shot(v(17)-.2)
def easy(c,t,T):
    b=v(18)-.1;B=b-T+t;dots(c,'E0703A','E77C48',t);ex(c,('ez',1),t,560,g=1120,s=2.,pose=P(smile=1.,joy=(0.,(.3,.4,.8),(B,.4,0.)),curious=(0.,(B,.4,1.)),arm=((40,-30),(.3,.4,(84,-120)),(B,.4,(60,-150))),gaze=(1,-.2),bl=(1.1,3.2)));label(c,'THAT ONE WAS EASY',1180,430,t-.1,80);label(c,'THEY GET STRANGER',1180,600,T-b,84,bg=YE)
# ================================================================ 9 the tiny outfit
card(ve(18)+.95,9)
@shot(v(19)-.2)
def outfit(c,t,T):
    a=v(20)-.1;b=v(21)-.1;q=ve(22)+.35;dots(c,'E9C88F','E2BE80',t);w=5*sin(t*1.6)
    for x,k in((330,t-.1),(800,T-a),(1270,T-b)):k>0 and c.drawPath(ell(x,760,190,22),pt(NV,.16))
    vestp(c,330,540+w,1.45,back((t-.1)/.35));beltp(c,800,560-w,1.2,back((T-a)/.35));bagp(c,1270,540+w,1.45,back((T-b)/.35));label(c,'A VEST',330,850,t-.3,60);label(c,'A BELT',800,850,T-a-.2,60);label(c,'A BAG',1270,850,T-b-.2,60);label(c,'WHO GETS DRESSED IN THIS?',800,130,T-v(22),80,bg=YE);guess(c,T-q,1680,890)
@shot(v(23)-.2)
def hen_(c,t,T):
    b=v(24)-.1;yard(c,t);X=min(t,2.2)*330 if t<2.2 else 726.;x=lerp(-260,960,sm(min(1,t/2.2)));hen(c,x,1000,2.05,t,walk_=(x+260)*.45,vest=1.,belt=1.,bag=1.,peck=.35*vis(t,3.,3.6,.3),look=1);label(c,'A CHICKEN',420,120,t-.2 if T<b else -1,90,bg=YE);label(c,'A DIAPER FOR BIRDS',480,120,T-b,84,bg=YE);rec(c,'JAPANESE PATENT JP 7557140 B2 · 2024',T-b-.8,x=430)
@shot(v(25)-.2)
def bag(c,t,T):
    b=v(26)-.1;d=wd(26,'where')-.1;yard(c,t);z=lerp(1.,1.7,sm((T-b)/1.2));cam_(c,z,lerp(960,560,sm((T-b)/1.2)),lerp(560,690,sm((T-b)/1.2)),960,540);hen(c,960,1000,2.05,t,vest=1.,belt=1.,bag=1.,look=-1 if T>d else 1,sad=1 if T>d else 0);c.resetMatrix();T<b and rec(c,'JAPANESE PATENT JP 7557140 B2 · 2024',t+1,x=430)
    if T>d:arrow(c,(700,330),(900,520),YE,sm((T-d)/.4),20)
    label(c,'EXACTLY WHERE YOU THINK',760,140,T-d,78,bg=YE)
@shot(v(27)-.2)
def comb(c,t,T):
    b=v(28)-.1;d=wd(28,"so you can't")-.1;yard(c,t);bump=math.exp(-max(0,(T-d-.9))*4)*sin(max(0,T-d-.9)*22) if T>d+.9 else 0;hen(c,760,1000,1.7,t,comb=1.5,sad=1 if T>d+.8 else 0,look=1,peck=.12*max(0,bump))
    if T>d:u=sm((T-d-.1)/.8);y=lerp(-160,226,u)-30*abs(bump);vestp(c,960,y,1.05,1.,5*bump)
    c.resetMatrix();T>b and T<d+.3 and halo(c,960,330,110,120,T-b-.8,YE);label(c,'A TALL COMB',560,330,T-wd(28,'tall') if T<d else -1,72,bg=YE);label(c,'THE VEST GETS STUCK',480,330,T-d-.9,68,bg=YE);T>d+1. and cross_(c,480,460,52,sm((T-d-1.1)/.3));label(c,'ONE PROBLEM…',560,140,t-.3 if T<b else -1,76)
@shot(v(29)-.2)
def parts(c,t,T):
    a=wd(29,'in separate')-.1;b=wd(29,'and close')-.1;yard(c,t);A=lambda d:sm((T-b-d)/.7);hen(c,1000,1000,1.75,t,comb=1.5,vest=A(.1),belt=A(.9),bag=A(1.7),look=1,peck=.2*vis(T,b+2.8,b+3.3,.25))
    if T<b+1.7:
        for i,(f,x,y,s,d) in enumerate(((vestp,360,330,.95,.1),(beltp,800,300,.85,.9),(bagp,300,690,.95,1.7))):f(c,x,y+6*sin(t*2+i),s,back((T-a-.15*i)/.3)*(1-sm((T-b-d)/.3)))
    label(c,'SEPARATE PARTS',800,120,T-a if T<b else -1,76);label(c,'CLOSED AROUND THE BIRD',800,120,T-b,76,bg=YE);T>b+2.6 and (c.save(),c.translate(1470,430),check_ok(c,T-b-2.6,74),c.restore())
@shot(v(30)-.2)
def asked(c,t,T):
    c.drawPaint(pt('8FD0E8'));cam_(c,lerp(2.05,2.25,sm(t/3.)),1190,420,1060,590);hen(c,960,1000,2.05,t,comb=1.5,vest=1.,belt=1.,bag=1.,sad=1.,look=-.6);c.resetMatrix();label(c,'NOBODY ASKED THE CHICKEN',800,960,t-.5,76,bg=YE)
# ================================================================ 8 the worst wheel
card(ve(30)+.95,8)
def road(c,t,a='9AD6EA',b='CFEBE6'):sky(c,[(0,a),(300,mixc(a,b,.5)),(560,b)]);clouds(c,t,14,130,n=4)
@shot(v(31)-.2)
def square(c,t,T):
    b=v(33)-.1;d=ve(33)+.35
    if T<b:
        road(c,t);y=860;a=150;rect(c,-20,y,1960,300,'8E97A8');rect(c,-20,y-6,1960,14,'5A6478');[rect(c,(i*240-0)%2400-200,y+90,120,14,'FFFFFF') for i in range(10)];D=190*max(0,t-.4);x0=330;z,th=flatroll(D,a);P_=[(x0+q,y-flatroll(q,a)[0]) for q in np.arange(0,D+1,8)];len(P_)>2 and c.drawPath(poly(P_,False),ln(YE,9,.95));up=z/a;sqw(c,x0+D,y-z,a,th);label(c,'A SQUARE WHEEL',800,120,t-.2 if T<v(32)-.1 else -1,78,bg=YE);label(c,'UP…',560,330,T-wd(32,'throws'),84);label(c,'…AND DOWN',1010,330,T-wd(32,'drops')-.1,84)
    else:road(c,t,'F2B98A','FBE6C4');cam_(c,1.55,960,720,960,620);lanes(c,t,150*(T-b),940,flat_=True,key='sq',fear=.7,sad=.3,head=(.08,),bl=(.7,1.9,3.6,5.2));c.resetMatrix();label(c,'WHY THREE OF THEM?',800,120,T-b-.2,80,bg=YE);guess(c,T-d)
@shot(v(34)-.2)
def road_(c,t,T):
    b=v(35)-.1;d=wd(35,'small round')-.1;road(c,t);a=150;y=880;k=sm((T-wd(34,'change'))/1.);track(c,y,a,-960,k=k,b=300);p=2*a*AS;g=1 if T>d else 0;sqw(c,960-p/2*0,y-lerp(a,a*2**.5,k) if 1 else 0,a,0.) if k<=0 else sqw(c,960,y-lerp(a,a*2**.5,k),a,0.)
    label(c,'CHANGE THE ROAD',800,120,T-wd(34,'change') if T<b else -1,84,bg=YE);label(c,'A TRACK OF SMALL ROUND HUMPS',800,120,T-d,66);T>d and [arrow(c,(960+p*q,y-190),(960+p*q,y-90),OG,sm((T-d-.12*i)/.35),13) for i,q in enumerate((-2,-1,1,2))]
@shot(v(36)-.2)
def measure(c,t,T):
    a1=v(36)+.2;b=wd(36,"it's just")-.1;dots(c,'23356E','2C4080',t);a=240;y=760;p=2*a*AS;x0=560;X=np.linspace(-p/2,p/2,120);Y=y-hump(a,X);c.drawPath(poly(np.concatenate([np.stack([x0+X,Y],1),[[x0+p/2,y+150],[x0-p/2,y+150]]])),pt('C98F5A'));u=sm((T-a1)/1.3);n=max(2,int(120*u));c.drawPath(poly(np.stack([x0+X[:n],Y[:n]],1),False),ln(YE,20));T<b+1.1 and c.drawCircle(float(x0+X[n-1]),float(Y[n-1]),20,pt('FFFFFF'));ro=.5-.5*cos(max(0,T-b-1.1)*2.2);G(c,1370,660);rr(c,-a,-a,2*a,2*a,16,pt('E0453A'));[c.drawPath(ell(q*108,w*108,46,46),pt('A8302E')) for q in(-1,1) for w in(-1,1)];T>b and (lambda e:c.drawLine(-a,a,-a+2*a*e,a,ln(YE,20)))(sm((T-b)/.8));c.restore()
    if T>b+1.:j=int(ro*119);c.drawCircle(float(x0+X[j]),float(Y[j]),26,pt(OG));c.drawCircle(1370-a+2*a*ro,660+a,26,pt(OG))
    if T>b+1.:text(c,'=',985,650,190,'FFFFFF',sm((T-b-1.)/.3))
    label(c,'OVER THE HUMP',560,300,T-a1,60);label(c,'ONE SIDE OF THE WHEEL',1300,300,T-b,60);label(c,'THE SAME LENGTH',930,130,T-b-1.,76,bg=YE)
@shot(v(37)-.2)
def level(c,t,T):
    b=v(38)-.1;road(c,t);a=130;y=870
    if T<b:
        D=170*t;off=D-760;track(c,y,a,off,b=300);z,th=catroll(D,a);yy=y-z;c.drawPath(poly([(-20,yy),(760,yy)],False),ln(YE,10));p=ln('FFFFFF',7,.9);p.setPathEffect(skia.DashPathEffect.Make([24,18],0));c.drawPath(poly([(760,yy),(1940,yy)],False),p);sqw(c,760,yy,a,th);u=((D/(2*a*AS)+.5)%1);abs(u-.0)<.14 or abs(u-1)<.14;label(c,'EVERY CORNER DROPS INTO A DIP',800,120,T-wd(37,'every') if T<wd(37,'and the')-.1 else -1,62);label(c,'THE MIDDLE STAYS LEVEL',800,120,T-wd(37,'and the'),72,bg=YE)
    else:cam_(c,1.62,960,740,960,620);lanes(c,t,30+165*(T-b),940,key='lv',joy=(0.,(.4,.5,.9)),smile=1.,gaze=(1,-.1));c.resetMatrix();label(c,'SMOOTH!',800,120,T-wd(38,'smoothly'),90,bg=YE);label(c,'EVERY WHEEL HAS ITS OWN LANE OF HUMPS',800,1010,T-b-.4,48)
@shot(v(39)-.2)
def chain(c,t,T):
    a1=v(40)-.1;b=v(41)-.1;dots(c,'2F7F8A','388A95',t);A=230;x=np.linspace(-A*AS*1.0,A*AS,60);h=A*np.cosh(x/A)-A;f=sm((T-b-.3)/1.);sag=lambda s:np.stack([960+x*1.25,560+s*(h.max()-h)*1.25],1);w=1+.02*sin(t*3)*(1-f)
    if T<a1:
        k=back(t/.4);G(c,960,640,k);X=np.arange(-620,621,6.);c.drawPath(poly(np.concatenate([np.stack([X,-hump(150,X)*1.6],1),[[620,160],[-620,160]]])),pt('C98F5A'));c.restore();label(c,'YOU’VE SEEN THIS SHAPE BEFORE',800,120,t-.4,66);question(c,960,460,230,(t-1.)/.4)
    else:
        s=lerp(w,-1.,f);P_=sag(s);e=sm((T-a1)/.4)
        if f>.6:c.drawPath(poly(np.concatenate([P_,[[P_[-1][0],760],[P_[0][0],760]]])),pt('C98F5A',sm((f-.6)/.4)));[c.drawPath(poly(np.concatenate([P_+[d*(P_[-1][0]-P_[0][0]),0],[[P_[-1][0]+d*(P_[-1][0]-P_[0][0]),760],[P_[0][0]+d*(P_[-1][0]-P_[0][0]),760]]])),pt('C98F5A',sm((f-.6)/.4))) for d in(-1,1)]
        if f>.98:ro=.5-.5*cos((T-b-1.3)*2.);j=int(ro*59);c.drawCircle(float(P_[j][0]),float(P_[j][1])-24,22,pt(YE))
        for i in range(0,59):m=(P_[i]+P_[i+1])/2;an=math.atan2(*(P_[i+1]-P_[i])[::-1]);c.drawPath(ell(m[0],m[1],13,8 if i%2 else 4,an),ln('E4EAF2' if i%2 else 'AEB7C8',6,e))
        if f<.5:
            for d,q in((-1,P_[0]),(1,P_[-1])):G(c,q[0]+d*4,q[1]-10,1.);c.scale(d,1);c.saveLayerAlpha(None,int(255*(1-sm(f*2.5))*e));fill(c,tube([(40,-20),(240,-60),(620,-90)],[44,58,70],16),'E0703A',10,.2);fill(c,smooth([(-32,-28),(30,-48),(76,-24),(66,34),(0,38),(-34,16)],40),'E9B592',8,.16);c.restore();c.restore()
        label(c,'A HANGING CHAIN',800,120,T-a1 if T<b else -1,76);label(c,'UPSIDE DOWN',800,120,T-b-.3,84,bg=YE)
@shot(v(42)-.2)
def museum(c,t,T):
    b=wd(42,'and the museum')-.1;c.drawPaint(pt('E8E0F0'));[rect(c,i*300,0,14,760,'D6CCE4') for i in range(7)];rect(c,-20,60,1960,12,'B9A9D0');[(rr(c,120+420*i,250,250,300,12,pt('FFFFFF')),rr(c,120+420*i,250,250,300,12,ln('8E7BEA',10)),(c.drawPath(poly([(190+420*i+0,470),(245+420*i,340),(300+420*i,470)]),pt(YE)) if i%3==0 else c.drawCircle(245+420*i,405,66,pt(BL)) if i%3==1 else sqw(c,245+420*i,405,56,.3))) for i in range(4)]
    cam_(c,1.25,960,760,960,730);lanes(c,t,40+165*t,860,key='mu',cols=KD[0],joy=.9,smile=1.);c.resetMatrix();label(c,'MUSEUM OF MATHEMATICS',800,120,t-.3 if T<b else -1,74);label(c,'ONE YOU CAN RIDE',800,120,T-b,84,bg=YE);rec(c,'US PATENT 9,472,120 · WHITNEY, HART, LAWRENCE, NISSEN, FAN · 2016',t-.9)
# ================================================================ 7 the cable in the sleeve
card(ve(42)+.95,7)
@shot(v(43)-.2)
def ringc(c,t,T):
    a=v(44)-.1;b=v(45)-.1;q=ve(45)+.35;dots(c,'8E7BEA','9988EE',t);u=sm((T-a)/1.2);bend=.9*vis(T,wd(45,'bend'),wd(45,'bend')+1.,.3);fing(c,980,600,1.75,bend,True,1. if T>a else 0.,sleeve='3A4668')
    T<a and halo(c,1290,550,80,110,t-.4,YE);label(c,'A RING',1420,330,t-.3 if T<a else -1,70,bg=YE);label(c,'A THIN CABLE',640,330,T-a-.2 if T<b else -1,70,bg=YE);T>a and T<b and arrow(c,(900,440),(420,440),YE,u,14);label(c,'WHAT HAPPENS?',800,130,T-b,84,bg=YE);guess(c,T-q,1650,880)
def party(c,t,k='5A3E7A'):
    c.drawPaint(pt(k));[c.drawPath(poly([(i*160-60,-10),(i*160+20,-10),(i*160-20,70)]),pt((YE,CY,'E77C8A','5FAE6A')[i%4])) for i in range(14)];c.drawLine(-20,-6,1940,-6,ln('FFFFFF',8));[c.drawCircle(q,300+30*(i%2)+8*sin(t+i),54,pt(('E77C8A',YE,'5FAE6A')[i%3],.55)) for i,q in enumerate((150,420,1500,1780))];rect(c,-20,900,1960,300,dk(k,.4))
def EAp(c,key,t,x,g,s,fold,cable=0.,f=1,cols=EAR,ey=0.,**p):
    """person with ears that sit exactly on the head"""
    H={}
    def hold(c,h1,h2):H['a']=h1
    hd=p.pop('hd',(0.,));pp(c,key,t,x,g,s,cols,f,hold=hold,head=hd,**p)
    m=[q for k,q in globals_mn().items() if k==(key,1)][0];F=m.F[min(max(0,int(round(t*24))),len(m.F)-1)];ha=F['ha']+F['le']*.35;nk=F['nk'];p0=nk+rot(ha)@np.array([2,-78.]);ears(c,x+f*s*p0[0],s*p0[1],s*.86,fold,f*math.degrees(ha))
    if cable>0:
        h=H['a'];sh_=F['hip']+F['R']@np.array([-2,-96.]);e=(sh_+h)/2+np.array([-10,18.]);q=spline([h,e,sh_,nk+np.array([-22,-6]),nk+np.array([-30,-50]),p0+np.array([-20,4])],60);q=np.stack([x+f*s*q[:,0],s*q[:,1]],1);n=max(2,int(60*sm(cable)));c.drawPath(poly(q[:n],False),ln(NV,13));c.drawPath(poly(q[:n],False),ln(YE,7));c.drawCircle(*map(float,q[0]),13,pt(YE))
    return x+f*s*p0[0],s*p0[1],x+f*s*float(H['a'][0]),s*float(H['a'][1])
def globals_mn():
    import w;return w._MN
wave=lambda t,a=1.6,b=.8:max(0,sin(max(0,t-b)*2*pi/a))**.6
@shot(v(46)-.2)
def earsm(c,t,T):
    party(c,t);fo=sm((t-.9)/.35)*(1-sm((t-2.3)/.35))+0.;EAp(c,'em',t,900,1180,2.3,fo,curious=(0.,(.9,.3,1.),(2.6,.4,0.)),smile=1.,joy=(0.,(2.4,.4,.8)),gaze=(1,-.6),arm=((70,-80),));label(c,'YOUR BUNNY EARS MOVE',410,330,t-.2,66,bg=YE)
@shot(v(47)-.2)
def secret(c,t,T):
    b=wd(47,'you can work')-.1;dots(c,'23356E','2C4080',t);__import__('readable').paperp(c,1240,520,.95,t,back(t/.35)*(1-sm((T-b+.45)/.3)),2,fn=lambda c:__import__('b3').IC[3](c),R=('US 8,758,074 B2','June 24, 2014','Inventors: Peter Dilworth,','Max Bogue'));EAp(c,'sc',t,560,1130,2.05,wave(T-b,1.8,1.) if T>b else 0.,cable=(T-b)/1.2,smile=.9,gaze=(1,.1),arm=((72,-70),));label(c,'WORKED IN SECRET',1240,520,T-b,80,bg=YE);label(c,'ONE FINGER → ONE CABLE → ONE EAR',1240,650,T-b-.9,50) if 0 else label(c,'FINGER, CABLE, EAR',1240,650,T-b-.9,60);rec(c,'US PATENT 8,758,074 · DILWORTH, BOGUE · 2014',t-.4,x=1240)
@shot(v(48)-.2)
def string(c,t,T):
    b=wd(48,'and everybody')-.1;party(c,t,'6A4A5E');u=wave(t,1.7,.8);x=700;H=cl('5E7A6A','3A4460','7A4A32','E9B592');e=EAp(c,'st',t,x,1060,1.75,u,cols=H,sad=(0.,(b-T+t+.4,.4,.8)),smile=.5,arm=((78,-112),(.8,.35,(70,-66)),(1.7,.4,(78,-112)),(2.5,.35,(70,-66)),(3.4,.4,(78,-112))),gaze=(1,-.2));hx,hy=e[2]+6,e[3];c.drawPath(poly([(e[0]+60,e[1]-30),(hx,hy)],False),ln('F4F6F8',8));c.drawCircle(hx,hy,12,pt('E0453A'))
    if T>b-.8:[pp(c,'v%d'%i,t,1220+220*i,1060,1.45,KD[i],-1,arm=((40,-20),(b-T+t+.2*i,.4,(92,-104))),joy=(0.,(b-T+t+.3+.2*i,.4,.9)),gaze=(1,-.2)) for i in range(3)]
    label(c,'THE OLD WAY: A STRING',740,130,t-.2 if T<b else -1,72);label(c,'EVERYBODY SEES IT',740,130,T-b,80,bg=YE)
@shot(v(49)-.2)
def oneear(c,t,T):
    b=wd(49,'and up')-.1;party(c,t);k=sm((T-b-.4)/.4)*(1-.9*sm((T-b-2.6)/.4));panel(c,1330,560,860,640,back(t/.4));c.save();c.clipRect(skia.Rect.MakeXYWH(916,250,828,620));fing(c,1230,590,1.15,.9*sm((t-.7)/.4)*(1-.9*sm((T-b-2.6)/.4)),True,1.);c.restore();EAp(c,'oe',t,430,1150,2.05,k,smile=1.,arm=((60,-50),),gaze=(1,-.1),joy=(0.,(b-T+t+.9,.4,.8)));label(c,'BEND ONE FINGER',1330,170,t-.4 if T<b else -1,66);label(c,'ONE EAR FOLDS OVER',1130,170,T-b-.3,66,bg=YE)
@shot(v(50)-.2)
def more(c,t,T):
    dots(c,'2F7F8A','388A95',t);kk=back(t/.35)*(1-sm((T-wd(50,'a tail')+.45)/.3));kk>0 and (panel(c,960,560,480,520,kk),G(c,960,590,2.*kk),__import__('b3').IC[3](c),c.restore())
    for i,(w,s) in enumerate((('a tail','TAIL'),('for wings','WINGS'),('for slippers','SLIPPERS'))):
        u=T-wd(50,w)+.1;x=400+560*i;panel(c,x,560,480,520,back(u/.35))
        if u>.25:
            m=sin(t*5)*.8
            if i==0:tailp(c,x+80,470,.78,m,'F4F6F8',t)
            elif i==1:[ (c.save(),c.translate(x,560),c.scale(d*(1-.25*abs(m)),1),fill(c,smooth([(8,20),(40,-110),(150,-150),(190,-60),(160,40),(90,90)],70),'9CD0EA',10,.16),[c.drawLine(24,10+14*j,150-10*j,-90+50*j,ln('6FA0C0',6)) for j in range(3)],c.restore()) for d in(-1,1)]
            else:[slip(c,x-90+190*j,640-18*max(0,sin(t*5+j*pi)),1.,t+j) for j in(0,1)]
            label(c,s,x,900,u-.2,62,bg=YE)
    label(c,'THE SAME IDEA',800,130,t-.1,78)
def slip(c,x,y,s,t=0.,h='F4F6F8'):
    G(c,x,y,s);fill(c,smooth([(-86,30),(-90,-20),(-40,-44),(20,-40),(80,-10),(100,26),(60,42),(-60,42)],60),h,9,.16);c.drawPath(ell(-46,-24,36,14),pt('E0A0B0'));[fill(c,tube(spline([(24+22*i,-34),(14+22*i,-78),(2+22*i,-108-5*sin(t*4))],12),[8,13,5] if 0 else np.interp(np.linspace(0,1,12),[0,.5,1],[8,12,5])),h,4,.14) for i in(0,1)];c.drawCircle(66,-6,5,pt('17152E'));c.drawCircle(98,14,6,pt('E77C8A'));c.restore()
@shot(v(51)-.2)
def rabbit(c,t,T):
    a=wd(51,'in an official')-.1;b=wd(51,"you'll find")-.1;d=wd(51,'the Monty')-.1;c.drawPaint(pt('6E4630'));[rect(c,-20,i*150,1960,6,'5E3A28') for i in range(8)];z=sm((T-b+.3)/2.4);cam_(c,lerp(1.,1.12,z),lerp(960,860,z),lerp(540,532,z))
    rect(c,330,-60,880,1300,'FFFDF4');text(c,'UNITED STATES PATENT',770,120,64,NV);rect(c,380,150,780,6,NV);text(c,'OTHER PUBLICATIONS',770,240,46,'46507A');rect(c,390,280+72*min(4.,max(0,t-.6)*1.05),760,62,'CDEBF6',sm((t-.4)/.6)*(1-sm((T-d+.5)/.7)))
    for i,q in enumerate(('Act One Costume novelty hats web page,','www.actonecostumes.net,','2 pages, Dec. 7, 2010.','Rees, Herbert, Mold Engineering','Second Edition, pp. 135-136, 2002.','','BunnySlippers.com webpage, 1 page, Dec. 15, 2010.','Tom Worsnopp, Hand Masters Reference Page,','8 pages, Dec. 20, 2010.')):text(c,q,410,326+72*i,min(42,42*720/max(1,font(42).measureText(q))),'46507A',1.,'l')
    k=sm((T-d)/.9);k>0 and rect(c,390,626,760*k,84,'FFE27A');text(c,'Monty Python Killer Rabbit Slippers',770,684,47,NV);c.resetMatrix();label(c,'THE LIST OF EARLIER WORK',1530,520,t-.3 if T<b else -1,54)
    if T>d+.9:[slip(c,1636+136*j,850-26*abs(sin(t*4+j)),.88*back((T-d-.9)/.4),t) for j in(0,1)]
