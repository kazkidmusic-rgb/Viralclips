from pat import *
from b1 import check_ok,party,road,EAp
# ================================================================ 6 nothing holding it up
card(ve(51)+.95,6)
def shop(c,t,a='2A3260',b='323C70'):dots(c,a,b,t);c.drawPath(ell(960,965,820,60),pt('1C2348'))
@shot(v(52)-.2)
def float_(c,t,T):
    a=v(53)-.1;g=wd(53,'no glass')-.1;b=v(54)-.1;q=ve(54)+.35;shop(c,t);y=600+6*sin(t*1.4);stand(c,960,960,1.35);fay(c,1010,y,1.55,t)
    if T>a and T<b:u=T-a-.5;c.save();no(c,'NO STRING',400,330,T-a,64);no(c,'NO GLASS',400,450,T-g,64);c.restore()
    label(c,'HANGING IN THE AIR',400,140,T-wd(52,'hanging') if T<a else -1,62);label(c,'WHAT’S HOLDING IT?',400,140,T-b,68,bg=YE);label(c,'IDEA DRAWING, NOT TO SCALE',350,1000,t-.6,36,CR,bg=NV);guess(c,T-q)
@shot(v(55)-.2)
def magnet(c,t,T):
    b=wd(55,'pulling')-.1;d=wd(55,'hidden')-.1;shop(c,t);z=lerp(1.,1.04,sm(t/2.));cam_(c,z,960,560,960,575);y=600+6*sin(t*1.4);stand(c,960,960,1.35,see=sm((t-.3)/.5));field(c,1024,155,378,t,sm((T-b)/.5));fay(c,1010,y,1.55,t,mag=sm((T-d)/.4));c.resetMatrix();label(c,'MAGNET',1400,190+60,t-.4,60,bg=YE);label(c,'SECOND MAGNET',1420,450,T-d,60,bg=YE);label(c,'IDEA DRAWING, NOT TO SCALE',350,1000,t-.6,36,CR,bg=NV)
@shot(v(56)-.2)
def flyb(c,t,T):
    a=v(57)-.1;b=v(58)-.1;h=wd(58,'like a')-.1;w=wd(58,'with the')-.1
    if T<h:
        shop(c,t);y=600+6*sin(t*1.4);stand(c,960,960,1.35);fay(c,1010,y,1.55,t);rec(c,'US PATENT 8,258,663 · SMOOT, SCHNUCKLE, FOR DISNEY · 2012',t-.4);label(c,'IT FLOATS',340,330,t-.3 if T<b else -1,70);T<b and T>wd(56,'patented') and (c.save(),c.translate(340,450),check_ok(c,T-wd(56,'patented'),50),c.restore());label(c,'NOT ENOUGH',340,580,T-a if T<b else -1,76,bg=YE);label(c,'NOW MAKE IT FLY',340,420,T-b,70,bg=YE);label(c,'IDEA DRAWING, NOT TO SCALE',1560,900,t-.6,36,CR,bg=NV)
    else:
        u=T-h;sky(c,[(0,'9AD6C4'),(400,'BDE6CE'),(760,'DDF2D8')]);[c.drawPath(ell(200+420*i,1100,300,170),pt('7DB86C')) for i in range(5)];c.drawPath(tube([(1500,1100),(1450,800),(1370,640)],[12,10,8],20),pt('4C8A56'));[c.drawPath(ell(1370+cos(q)*62,610+sin(q)*62,44,30,q),pt('E0517A')) for q in np.linspace(0,2*pi,6,endpoint=False)];c.drawCircle(1370,610,34,pt(YE));humb(c,900,600+7*sin(t*2),1.9,t);label(c,'WINGS: A BLUR',560,300,T-w,64);label(c,'BODY: ALMOST STILL',560,900,T-wd(58,'and the body'),64,bg=YE)
def humb(c,x,y,s,t):
    G(c,x,y,s);k=[.5+.5*sin(t*31+i*1.4) for i in range(3)]
    for u in k:c.save();c.translate(-6,-30);c.rotate(-62+74*u);fill(c,smooth([(0,0),(-40,-60),(-50,-140),(-20,-150),(14,-60)],40),'BFEFE6',0,0,.32);c.restore()
    fill(c,smooth([(-54,40),(-120,84),(-132,110),(-90,100),(-30,64)],40),'2C7A6A',5,.2);fill(c,smooth([(-64,46),(-30,-20),(30,-52),(66,-60),(62,-20),(30,30),(-20,60)],60),'35A083',8,.2);c.drawPath(smooth([(10,20),(40,-24),(62,-26),(50,6),(24,34)],30),pt('F4F6F8'));fill(c,ell(72,-64,30,27),'35A083',6,.2);c.drawPath(smooth([(70,-42),(100,-50),(90,-30),(60,-26)],20),pt('E0453A'));c.drawPath(tube([(96,-66),(150,-60),(206,-56)],[6,4,2],14),pt('2A2436'));c.drawCircle(82,-70,6,pt('17152E'));c.drawCircle(84,-72,2.2,pt('FFFFFF'));c.restore()
@shot(v(59)-.2)
def tremble(c,t,T):
    a=v(60)-.1;b=v(61)-.1;shop(c,t);on=1 if T>b else 0;y=600+(2.4*sin(t*34) if t>.8 else 0)+4*sin(t*1.4);cam_(c,1.04,960,560,960,575);stand(c,960,960,1.35,see=1.);k=.8+.18*sin(t*30) if t>.5 else 1;field(c,1024,155,378,t,k);fay(c,1010,y,1.55,t,wing=1. if T>b+.1 else 0,mag=1.);c.resetMatrix()
    if t>.5:[c.drawPath(poly([(x,300+i),(x+26,300+i-26 if j%2 else 300+i+26),(x+52,300+i)],False),ln(YE,8)) for i in(0,) for j,x in enumerate(range(90,540,52))]
    label(c,'THE PULL TREMBLES',330,420,t-.6,56,bg=YE);label(c,'BODY: HARDLY NOTICES',330,560,T-a,52);label(c,'LIGHT WINGS: BEAT!',330,700,T-b-.1,56,bg=YE);label(c,'IDEA DRAWING, NOT TO SCALE',1500,1000,t-.2,36,CR,bg=NV)
@shot(v(62)-.2)
def show_(c,t,T):
    b=wd(62,'with nothing')-.1;c.drawPaint(pt('8A5A7A'));[rect(c,i*160,-10,80,1100,'93648A') for i in range(13)];rect(c,-20,900,1960,200,'5A3A52');rr(c,620,760,700,40,10,pt('C98F5A'));rect(c,680,800,34,300,'A8703E');rect(c,1226,800,34,300,'A8703E');stand(c,952,756,.50);fay(c,970,622+2*sin(t*1.5),.58,t,wing=1.);u=T-b
    pp(c,'w1',t,380,1120,1.75,KD[1],awe=(0.,(.4,.4,1.)),joy=(0.,(b-T+t+.9,.4,.8)),arm=((40,-20),(1.2,.5,(70,-120))),gaze=(1,-.1),lean=(.04,(1.,.5,.12)));pp(c,'w2',t,1540,1120,1.75,KD[0],-1,awe=(0.,(.9,.4,1.)),arm=((40,-20),(b-T+t,.6,(104,-86))),gaze=(1,-.1),lean=(.04,(b-T+t,.6,.10)));label(c,'NOTHING TOUCHES IT',800,120,T-b,80,bg=YE);label(c,'IDEA DRAWING, NOT TO SCALE',960,1020,t-.4,36,CR,bg=NV)
# ================================================================ 5 the ship
card(ve(62)+.95,5)
@shot(v(63)-.2)
def storm(c,t,T):
    a=wd(64,'and it has')-.1;b=v(65)-.1;q=ve(65)+.35;r=5*sin(t*1.25)
    if T<a:stormsea(c,t);waves(c,t,690,'2E4A66',30,1);liner(c,960+20*sin(t*.6),745+18*sin(t*1.25+.8),1.25,t,r);waves(c,t,790,'35587A',32,2);waves(c,t+1,930,'3F6A8E',30,3);label(c,'1899',800,120,t-.2,96,bg=YE);label(c,'BELOW DECK: A HORSE',800,960,T-wd(64,'a horse')+.1,64)
    else:
        c.save();cam_(c,1.12,960,540);c.translate(960,540);c.rotate(r*.6);c.translate(-960,-540);deck(c,t,r*.6);hung(c,1450,-20,r*.6);horse(c,900,900,1.32,0.,t,sweat=0.,eat=.25*vis(t,1.5,3.5,.5));[rect(c,q_,560,40,360,'6E4630') for q_ in(520,1260)];rect(c,520,600,780,34,'7E5438');rect(c,520,720,780,34,'7E5438');c.restore();label(c,'IN A SMALL STALL, FOR DAYS',800,120,T-a-.1 if T<b else -1,70);label(c,'HOW DOES IT GO FOR A RUN?',800,120,T-b,76,bg=YE);guess(c,T-q)
def belowd(c,t,r=1.):c.translate(960,540);c.scale(1.08,1.08);c.rotate(r);c.translate(-960,-540);deck(c,t,r);hung(c,1450,-20,r)
@shot(v(66)-.2)
def tread_(c,t,T):
    b=v(67)-.1;belowd(c,t,2*sin(t*1.25));d=max(0,t-.4)*150;tread(c,960,855,1.2,9,d,t,lambda c:horse(c,-10,0,.80,d/.80/1.,t,joy=1.),crank=0.);c.resetMatrix();label(c,'ON A TREADMILL!',800,120,T-wd(66,'on a') if T<b else -1,90,bg=YE);label(c,'A STALL WITH A MOVING FLOOR',800,120,T-b,68);rec(c,'US PATENT 736,360 · NEILSON BURGESS · 1903',T-b-.4)
@shot(v(68)-.2)
def screw(c,t,T):
    a=v(69)-.1;b=v(70)-.1;dots(c,'E9C88F','E2BE80',t);th=lerp(lerp(0,9,sm((t-.4)/1.8)),17,sm((T-b)/1.4));vel=lambda u:0;d=0.;t0=T-t
    d=90*max(0,T-a-.0)+110*max(0,T-b-.6)
    cr=40*(sm((t-.4)/1.8)+sm((T-b)/1.4));back_=30*sm((T-a)/.5)*(1-sm((T-a-.6)/.6));tread(c,880,920,1.2,th,d,t,lambda c:horse(c,-10-back_,0,.80,d/.80,t,sweat=sm((T-b-1.)/.5)),crank=cr)
    e=880+1.2*(-380+760*cos(math.radians(th)));T<a and arrow(c,(e+190,900),(e+190,900-160*sm((t-.4)/1.4)-30),OG,1.,18);label(c,'TURN THE SCREW',1000,130,t-.1 if T<a else -1,72,bg=YE);label(c,'IT SLIDES BACK, SO IT WALKS',800,130,T-a if T<b else -1,68);label(c,'STEEPER = HARDER WORK',800,130,T-b,72,bg=YE)
@shot(v(71)-.2)
def rough(c,t,T):
    b=v(72)-.1;s=wd(72,'support')-.1;r=8*sin(t*1.35);belowd(c,t,r);c.translate(900,890);c.rotate(-r*.0);c.translate(-900,-890);k=sm((T-s)/.6);d=70*t;horse(c,900,880,1.35,d,t)
    if k>0:P_=spline([(720,560),(740,700),(900,716),(1040,700),(1060,560)],40);c.drawPath(poly(P_[:max(2,int(40*k))],False),ln('E0703A',34));[c.drawLine(q,-60,q+0,570,ln('E8D9BC',9,k)) for q in(722,1058)]
    c.resetMatrix();label(c,'ROUGH SEAS',800,120,t-.4 if T<b else -1,76);label(c,'SUPPORT INTENDED TO STEADY IT',800,120,T-s,66,bg=YE)
@shot(v(73)-.2)
def manger(c,t,T):
    b=v(74)-.1;belowd(c,t,2*sin(t*1.2));d=60*t if T<b else 60*(t)+130*max(0,T-b);eat=lerp(.9,0,sm((T-b)/.5));horse(c,640,900,1.4,d,t,eat=eat*(.92+.08*sin(t*7)),joy=1.);fill(c,poly([(1090,720),(1420,720),(1370,890),(1140,890)]),'7E5438',12,.2);[c.drawPath(tube([(1110+i*22,722),(1104+i*23+8*sin(i),676-14*(i%3))],[7,2]),pt('E8C860' if i%2 else 'D2A840')) for i in range(14)];label(c,'DINNER IS SERVED',800,132,t-.2 if T<b else -1,76)
    if T>b:
        k=back((T-b)/.4);G(c,1400,430,k);c.drawCircle(8,12,190,pt(NV,.25));c.drawCircle(0,0,190,pt('F3E3C8'));c.drawCircle(0,0,190,ln('C9973E',18));[c.drawLine(cos(a)*150,sin(a)*150,cos(a)*174,sin(a)*174,ln(NV,8)) for a in np.linspace(-pi*1.2,pi*.2,9)];a=lerp(-pi*1.15,-pi*.15,sm((T-b-.4)/2.4))+.03*sin(t*9);c.drawLine(0,0,cos(a)*136,sin(a)*136,ln('E0453A',14));c.drawCircle(0,0,20,pt(NV));text(c,'SPEED',0,96,52,NV);c.restore()
        label(c,'HOW FAST IS IT GOING?',760,132,T-b,72,bg=YE)
@shot(v(75)-.2)
def atlantic(c,t,T):
    b=v(76)-.1;d=wd(76,"the patent doesn't")-.1
    if T<b:dots(c,'2F7F8A','388A95',t);__import__('readable').paperp(c,960,600,1.15,t,back(t/.35),-2,fn=lambda c:(tread(c,0,60,.36,9,t*90,t,lambda c:horse(c,-10,0,.8,t*110,t)),),R=('No. 736,360','Apparatus for exercising horses','or other animals on shipboard…'));T>wd(75,'granted') and stamp(c,'GRANTED 1903',975,950,T-wd(75,'granted'),110,GR)
    else:
        u=T-b;sky(c,[(0,'F2B98A'),(260,'F7CFA0'),(520,'FBE6C4')]);c.drawCircle(1500,560,120,pt('FFF3C8'));waves(c,t,700,'3E7A9A',18,1);x=lerp(420,1250,sm(u/6.5));tread(c,x,790+10*sin(t*1.6),.95,7,u*330,t,lambda c:horse(c,-10,0,.8,u*410,t,joy=1.),crank=0.);waves(c,t,800,'35708E',22,2);waves(c,t+2,930,'2C5F7C',24,3);label(c,'ACROSS THE ATLANTIC?',800,120,T-wd(76,'jogged') if T<d else -1,72);label(c,'THE PATENT DOESN’T SAY',800,120,T-d,76,bg=YE);label(c,'JUST OUR IMAGINATION',1560,1000,u-.5,38,CR,bg=NV)
# ================================================================ 4 the long shoes
card(ve(76)+.95,4)
def topski(c,x,y,s,r=0.,h='F2A23C'):
    G(c,x,y,s,r);fill(c,smooth([(-420,-50),(300,-54),(440,0),(300,54),(-420,50),(-440,0)],90),h,12,.18);c.drawPath(poly([(-390,-24),(300,-24)],False),ln(CR,8));c.drawPath(poly([(-390,24),(300,24)],False),ln(CR,8));c.drawPath(ell(-10,0,96,34),pt('2A2436'));c.drawPath(ell(-4,5,84,25),pt('14122A'));c.restore()
@shot(v(77)-.2)
def shoes(c,t,T):
    a=wd(77,'each')-.1;b=v(78)-.1;q=ve(78)+.35;dots(c,'E77C8A','EB8B98',t);topski(c,900,420+6*sin(t*1.4),1.35*back(t/.4),-3);topski(c,900,700+6*sin(t*1.4+1),1.35*back((t-.15)/.4),-3);T>a and T<b and [halo(c,888,y,150,60,T-a-.2*i,NV) for i,y in enumerate((422,702))];label(c,'TWO LONG SHAPES',800,130,t-.2 if T<a else -1,76);label(c,'EACH WITH A HOLE FOR A FOOT',800,130,T-a if T<b else -1,66);label(c,'WHERE WOULD YOU WEAR THESE?',800,130,T-b,74,bg=YE);guess(c,T-q,1690,900)
@shot(v(79)-.2)
def lakew(c,t,T):
    b=v(80)-.1;cam=60*t;lake(c,t,cam);wader(c,'lk',t,lerp(300,900,sm(t/6.)),862,1.65,joy=(.0,(.5,.4,.9)),smile=1.,gaze=(1,-.1));label(c,'ON A LAKE',800,120,t-.2 if T<b else -1,96,bg=YE);label(c,'WALKING ON WATER',800,120,T-wd(80,'a way'),80);rec(c,'US PATENT 7,607,959 · JAMES W. DEMINT · 2009',T-b-.3,x=1400,y=1010)
@shot(v(81)-.2)
def slide(c,t,T):
    a=v(82)-.1;b=v(83)-.1;s=wd(83,'and it just')-.1;w=wd(83,'so you')-.1;lake(c,t,0);x=960;q=sin(max(0,T-a)*3.) if T>a else 0;y=960
    M=wader2(c,t,x,y,1.65,q if T>a else 0.,curious=(0.,(a-T+t,.4,1.)),sad=(0.,(w-T+t,.4,.9)),smile=(.9,(a-T+t,.4,.2)),gaze=(1,.3))
    label(c,'FLOATING: EASY',500,300,t-.2,68);T<a and (c.save(),c.translate(500,410),check_ok(c,t-.5,46),c.restore());label(c,'GOING FORWARD: HARD',500,430,T-a,68,bg=YE)
    if T>s:arrow(c,(780,1030),(560,1030),'FFFFFF',sm((T-s)/.4),14);label(c,'YOU STAY WHERE YOU ARE',1390,330,T-w,60)
def wader2(c,t,x,y,s,q,**p):
    """the same person on floats without paddles: the feet only slide"""
    def fl(X,Y,h):G(c,X,Y,.62*s);fill(c,smooth([(-262,-30),(200,-34),(290,-60),(300,-44),(236,14),(-240,16),(-268,0)],80),h,9,.2);c.drawPath(poly(spline([(-230,-12),(0,-13),(230,-20)],10),False),ln(CR,7));rr(c,-46,-54,96,26,10,pt('3A4258'));c.restore()
    L=44*q;fl(x-L*s,y-16*s,dk('F2A23C',.2));M=Man(0,lambda u:0.,flat(0),s,1,pose=lambda u:{},cols=LAKE,hatless=True);pz=P(**{**dict(bl=(1.3,3.9,6.6,9.4)),**p})(t);pz={**dict(lean=.12,arm=(74,-70+16*q),arm2=(74,-70-16*q)),**pz};M.pose=lambda u:pz;M.d=lambda u:0.;fr=M.fr(t);fr['m']=0;fr['ft']=[(np.array([L,-34.]),0.),(np.array([-L,-34.]),0.)];fr['hair']=np.zeros((M.n,13,2));fr['hip']=np.array([0.,-198.]);fr['nk']=fr['hip']+fr['R']@np.array([2,-112.]);M.wx=lambda l:x;c.save();c.translate(0,y);man.draw(c,fr,M);c.restore();fl(x+L*s,y,'F2A23C')
@shot(v(84)-.2)
def paddle(c,t,T):
    h=v(85)-.1;a=v(86)-.1;b=v(87)-.1;g=wd(87,'and glides')-.1;c.drawPaint(pt('DDF1F2'));rect(c,-20,470,1960,700,'5FB4CC');[c.drawLine(q,y,q+w,y,ln('8FD3E2',6)) for q,y,w in((150,640,130),(900,900,170),(1500,760,120),(420,980,110),(1240,1010,90))];waves(c,t,470,'5FB4CC',7,1)
    if T<a:x,pd=1060,lerp(1.,.5+.5*sin(t*2.2),1) if T>h else .55
    elif T<b:u=min(1,(T-a)/1.6);x=1060-150*sm(u);pd=1-sm((T-a)/.35)
    else:u=min(1,(T-b)/2.2);x=910+300*sm(u);pd=sm((T-b)/.45)
    ski(c,x,470,1.9,pd);X=x-250*1.9
    T<h+99 and T<a and halo(c,X,458,46,46,t-.5,YE);label(c,'BEHIND EACH SHOE',800,130,t-.2 if T<h else -1,72);label(c,'A PADDLE ON A HINGE',800,130,T-h if T<a else -1,76,bg=YE);label(c,'PUSH BACK: IT DIGS IN',800,130,T-a if T<b else -1,76);label(c,'FORWARD: IT FLOATS AND GLIDES',800,130,T-b,70,bg=YE)
    if T>a and T<b:arrow(c,(1500,330),(1200,330),OG,sm((T-a)/.4),18)
    if T>b:arrow(c,(1000,330),(1300,330),GR,sm((T-b)/.4),18)
@shot(v(88)-.2)
def poles(c,t,T):
    lake(c,t,130*t);wader(c,'po',t,860,980,1.9,joy=.7,smile=1.,gaze=(1,0));label(c,'THE POLES WORK THE SAME WAY',800,120,t-.3,68,bg=YE)
@shot(v(89)-.2)
def kite(c,t,T):
    b=wd(89,"there's a")-.1;k=wd(89,'kite')-.1;u=max(0,T-k);lake(c,t,60*t+230*max(0,u-.2));e=sm(u/.8);x=620;kx,ky=lerp(900,1270,e)+16*sin(t*1.7),lerp(900,330,e)+18*sin(t*2.1)
    if T>k:0
    HO={};wader(c,'ki',t,x,985,1.65,out=HO,sail=1. if T>k else 0.,poles=True,relief=(0.,(.2,.4,.8),(k-T+t,.3,0.)),joy=(0.,(k-T+t+.3,.4,1.)),lean=(.16,(k-T+t,.5,-.22)),arm=(60,-60),arm2=(56,-50),gaze=(1,-.3))
    if T>k:[(c.drawLine(X_,Y_,kx-30+d*70,ky+40,ln('FFFFFF',5)),c.drawCircle(X_,Y_,11,pt('3A4258')),c.drawCircle(X_,Y_,5,pt(YE))) for d,X_,Y_ in((-1,x+(44*.25+238*.62)*1.65,985-30*1.65*.62),(1,x+(-44*.25+238*.62)*1.65,985-16*1.65-30*1.65*.62))];G(c,kx,ky,1.25,-14+6*sin(t*2));fill(c,smooth([(-150,40),(-110,-50),(0,-96),(110,-50),(150,40),(70,6),(0,20),(-70,6)],90),'E0453A',12,.2);[c.drawLine(q,-70+abs(q)*.4,q*.9,10,ln('FFCD40',10)) for q in(-60,0,60)];c.restore()
    label(c,'TIRED OF WALKING?',560,120,t-.2 if T<k else -1,72);label(c,'ADD A KITE SAIL',560,120,T-k,80,bg=YE);label(c,'IDEA DRAWING OF THE PROPOSAL',1540,1020,T-k-.4,36,CR,bg=NV)
# ================================================================ 3 the tail
card(ve(89)+.95,3)
def sw_(u,f=7.):return sin(u*f)*max(0,min(1,u*3))
@shot(v(90)-.2)
def tail_(c,t,T):
    a=v(91)-.1;n=wd(91,'and nobody')-.1;b=v(92)-.1;q=ve(92)+.35;dots(c,'2B4A5E','34566C',t);u=T-a;w=sw_(u)*(1-.0) if T>a and T<b+99 else .05*sin(t*1.5);w=w*(1-sm((T-a-1.6)/.5)) if T>a else w;w+=sw_(T-q)*(1-sm((T-q-1.2)/.5)) if T>q else 0;(rr(c,1250,900,300,30,12,pt('3A4668')),rr(c,1384,190,32,716,12,pt('5A6A94')),rr(c,1100,212,310,36,14,pt('5A6A94')),rr(c,1100,212,310,12,6,pt('8E9CC4')));tailp(c,1080,230,2.0,w,t=t);label(c,'PART OF A COSTUME',640,130,t-.3 if T<a else -1,72);label(c,'IT JUST WAGGED!',560,130,T-a if T<n else -1,80,bg=YE);T<b and label(c,'NOBODY PULLED A STRING',560,130,T-n,70);label(c,'WHAT IS SUPPOSED TO MOVE IT?',560,960,T-b,70,bg=YE);guess(c,T-q)
def rob(c,key,t,x,g,s,a,sig=0.,f=1,cols=COOL,glass=False,**p):
    """person in a costume with the tail and the headband; both sit exactly on the body"""
    import w
    H={};tailp(c,x-f*20*s,g-176*s,s*.60,a,t=t,flip=f)
    pp(c,key,t,x,g,s,cols,f,**p);m=w._MN[(key,1)];F=m.F[min(max(0,int(round(t*24))),len(m.F)-1)];ha=F['ha']+F['le']*.35;nk=F['nk'];hx,hy=x+f*s*nk[0],s*nk[1];headgear(c,hx,hy,s,f,glass)if 0 else (G(c,hx,hy,s,f*math.degrees(ha)),c.scale(f,1),headgear(c,0,0,1.,1,glass),c.restore())
    if sig>0:
        q=spline([(hx-f*10*s,hy-62*s),(hx-f*80*s,hy-70*s),(hx-f*105*s,hy+30*s),(x-f*30*s,g-180*s)],60);p_=ln(CY,8);p_.setPathEffect(skia.DashPathEffect.Make([4,20],-t*70));c.drawPath(poly(q[:max(2,int(60*min(1,sig)))],False),p_);k=(t*.9)%1;sig>=1 and c.drawCircle(*map(float,q[int(59*k)]),12,pt(CY))
    return hx,hy
def think(c,x,y,s,t,h=CY):[c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),205,130),ln(h,8*s,1-((t*.8+i/3)%1))) for i in range(3) for r in [s*(60+80*((t*.8+i/3)%1))]]
@shot(v(93)-.2)
def thought(c,t,T):
    party(c,t,'3A4A6E');hx,hy=rob(c,'th',t,960,1100,2.05,sw_(t-1.),sig=sm((t-.3)/.7),focus=(1.,(1.2,.4,0.)),joy=(0.,(1.3,.4,.8)),gaze=(1,.1),arm=((50,-30),));think(c,hx,hy-90,1.4,t);label(c,'A THOUGHT',760,130,t-.1,96,bg=YE);label(c,'PROPOSED EXAMPLE',1530,1010,t-.4,40,CR,bg=NV)
@shot(v(94)-.2)
def mann(c,t,T):
    a=wd(94,'using')-.1;b=v(95)-.1;d=v(96)-.1;dots(c,'23356E','2C4080',t)
    __import__('readable').paperp(c,960,540,1.05,t,back(t/.35)*(1-sm((T-a+.4)/.3)),-2,fn=lambda c:__import__('b3').IC[7](c),R=('US 10,582,875 B2','Brainwave actuated apparatus','Inventor: Steve Mann','March 10, 2020'))
    if T<b:
        for i,(x,s,w) in enumerate(((400,'BRAIN WAVES',a),(960,'COMPUTER',a+.7),(1520,'SOMETHING MOVES',wd(94,'to make')))):
            u=T-w;k=back(u/.35);k>0 and (c.drawCircle(x+8,582,190*k,pt(NV,.3)),c.drawCircle(x,570,190*k,pt('FFFFFF')));label(c,s,x,850,u-.2,52,bg=YE)
            if u>.25:
                if i==0:fill(c,smooth([(300,610),(310,500),(390,450),(470,480),(500,570),(480,620),(490,680),(430,680),(420,720),(340,720)],70),'F0BFA0',10,.16);X=np.linspace(0,1,80);c.drawPath(poly(np.stack([330+X*140,540+22*np.sin(X*26-t*9)*np.sin(pi*X)],1),False),ln('2F7F8A',8))
                elif i==1:rr(c,850,480,220,150,16,pt(NV));rr(c,866,496,188,118,8,pt('9CD0EA'));[rect(c,884+38*j,590-50*abs(sin(t*3+j)),24,50*abs(sin(t*3+j))+8,BL) for j in range(4)];rect(c,930,630,60,30,NV);rr(c,890,656,140,16,8,pt(NV))
                else:gear(c,1480,560,80,t*.8,'E0703A');gear(c,1590,622,52,-t*.8*80/52+.2,'8E7BEA')
            i<2 and T>w+.6 and arrow(c,(x+205,570),(x+345,570),CY,sm((T-w-.6)/.3),14)
        rec(c,'US PATENT 10,582,875 · STEVE MANN · 2020',t-.3)
    else:
        u=T-b;hx,hy=rob(c,'mn',u,520,1110,2.05,sw_(max(0,T-d-1.)) if T>d else .3*sin(t*2),sig=1. if T>d else sm((u-1.)/.8),smile=.8,joy=(0.,(d-b+1.2,.4,.8)),gaze=(1,0),D=14);T>d and think(c,hx,hy-90,1.3,t);label(c,'EXAMPLE: A HALLOWEEN COSTUME',1240,360,u-.2,54);label(c,'WITH A ROBOT TAIL',1240,470,T-wd(95,'with a'),58)
        if T>d:panel(c,1240,700,920,230,back((T-d)/.4),YE);T>d+.3 and (text(c,'“A person can then wag his or her own tail',1240,688,49,NV),text(c,'by thoughts alone”',1240,756,58,NV))
        label(c,'PROPOSED EXAMPLE',1300,1010,u-.3,40,CR,bg=NV)
def gear(c,x,y,r,a,h):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));[ (c.save(),c.rotate(45*i),rr(c,-r*.18,-r*1.22,r*.36,r*.5,5,pt(h)),c.restore()) for i in range(8)];c.drawCircle(0,0,r,pt(h));c.drawCircle(0,0,r*.38,pt('FFFFFF'));c.restore()
@shot(v(97)-.2)
def cool(c,t,T):
    b=wd(97,'while')-.1;party(c,t,'4A2E5E');k=sw_(T-b,10.) if T>b else 0;pp(c,'c1',t,1330,1080,1.6,KD[0],-1,joy=(0.,(b-T+t+.6,.4,1.)),smile=1.,arm=((40,-20),(b-T+t+.7,.4,(60,-130))),gaze=(1,0));pp(c,'c2',t,1590,1080,1.6,KD[3],-1,joy=(0.,(b-T+t+.9,.4,1.)),smile=.8,arm=((40,-20),(b-T+t+1.,.4,(98,-100))),gaze=(1,.1));rob(c,'cl',t,700,1090,2.,k*1.2,glass=True,smile=(.5,(b-T+t+1.,.5,-.3)),lean=-.06,arm=(26,-20),head=(-.05,),bl=(99.,100.));label(c,'LOOKING COOL…',620,130,t-.3 if T<b else -1,76);label(c,'…WITH A WAGGING TAIL',660,130,T-b-.2,72,bg=YE);label(c,'PROPOSED EXAMPLE',1010,1030,t-.4,38,CR,bg=NV)
@shot(v(98)-.2)
def long_(c,t,T):
    b=v(99)-.1;d=wd(99,'the patent')-.1;dots(c,'2F7F8A','388A95',t);n=14
    for i in range(n):k=sm((t-.05*i)/.4);k>0 and (rect(c,430+i*16+8,330-i*9+40*(1-k)+8,470,620,NV,.10*k),rect(c,430+i*16,330-i*9+40*(1-k),470,620,'FFFDF4' if i%2 else 'EFE9DA',k))
    x0=430+13*16;y0=330-13*9
    if t>.7:
        e=sm((t-1.4)/.4);rect(c,x0+24,y0+232,422*e,156,'FFD23E',.8);[text(c,q,x0+36,y0+(62,106,150,194,274,322,370,450,496)[j],min(36,36*398/max(1,font(36).measureText(q))),NV if j in(4,5,6) else '46507A',sm((t-.7-.06*j)/.3),'l') for j,q in enumerate(('This invention can also take','the form of various robotic','apparatus that is either worn','or handheld…','Consider, for example, a','Halloween costume that has','a robotic tail…','A person can then wag his or','her own tail by thoughts alone.'))];arrow(c,(1330,y0+300),(1130,y0+300),YE,sm((t-1.7)/.3),16)
    label(c,'ONE EXAMPLE',1500,y0+300,t-1.7,60,bg=YE);T>b and question(c,1420,760,230,(T-b-.3)/.4);label(c,'WORN TO A PARTY?',1420,900,T-b if T<d else -1,64);label(c,'IT DOESN’T SAY',1420,900,T-d,68,bg=YE)
