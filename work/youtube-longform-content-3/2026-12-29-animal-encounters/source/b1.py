from h16 import *
LT=lambda T,b:sm((T-b)/.5)
def raise_(t,a,b,k0=0.):return k0+(1-k0)*sm((t-a)/(b-a))
# ================================================================ opening: the tower of number 1. y in metres, 1 m = 70 px
def climb(t,a,q0,n,hold=1.15,mv=1.55):
    """height in metres of the ledge it is on; it climbs from ledge to ledge with a rest on each. returns (height, phase of the climb, moving)"""
    u=max(0,t-a);k=int(u//(hold+mv));r=u-k*(hold+mv);k_=min(k,n);
    if k>=n:return (q0+n)*ST_+1.,0.,0.
    e=sm(max(0,r-hold-.25)/max(.1,mv-.5));z=max(0,r-hold)/mv;return (q0+k_+e)*ST_+1.,max(0,r-hold)*7.5,min(1.,z*mv/.35,(1-z)*mv/.35) if r>hold else 0.
def towrac(c,t,cy,m,h,ph,mvg,x=930,n=0.,s=None):
    Y=tower(c,t,cy,m,n,wx=x);s=s or m/217.;y=Y(h)
    racpiv(c,x,y,s,t,ph,mvg,False,.7*sin(t*.8))
    return Y
@shot(0.)
def up0(c,t,T):
    h,ph,mv=climb(t,.6,14,1,1.0,2.0);towrac(c,t,14.55*ST_+1,165,h,ph,mv,x=930,n=.12);T_(c,'MINNESOTA',t+1,84);rl(c)
@shot(v(1)-.2)
def help0(c,t,T):
    niche(c,t,1250,370,.8);street(c,930,t);racfront(c,1250,370,1.0,t,look=-.7);rect(c,-20,900,1960,34,'AEB3C0')
    pp(c,'h1',t,430,1000,1.0,MN[0],1,w=(0,110,.1,1.5),awe=.5,arm=((40,-20),(1.,.5,(100,-150))),gaze=(1,-1),head=(0.,(.8,.4,-.12)));pp(c,'h2',t,840,1006,1.0,WORK[0],1,curious=.6,arm=((40,-20),(.5,.6,(96,-168))),arm2=(70,-120),gaze=(1,-1),head=-.1)
    T_(c,'PEOPLE TRY TO HELP',t-.15,80);rl(c)
@shot(v(2)-.2)
def higher0(c,t,T):
    h,ph,mv=climb(t,-.5,16,2,.6,1.35);towrac(c,t,17.1*ST_+1,112,h,ph,mv,x=930,n=.12);arrow(c,(1240,760),(1240,330),YE,sm((t-.5)/.8),16);T_(c,'IT CLIMBS EVEN HIGHER',t-.15,80,bg=YE);rl(c)
@shot(v(3)-.2)
def ten0(c,t,T):
    b=wd(3,'real animal')-.1;tenshelf(c,t);T_(c,'TEN REAL ANIMAL ENCOUNTERS',t-.15,76);T_(c,'',-1)
@shot(v(4)-.2)
def para0(c,t,T):
    lake10(c,t);chute(c,760+34*sin(t*.7),lerp(200,420,min(1,t/6.)),1.05,t);T_(c,'NUMBER 10 NEEDS A PARACHUTE',t-.15,72,bg=YE);rl(c)
# ================================================================ 10 beavers
card(ve(4)+.95,10)
@shot(v(5)-.2)
def move10(c,t,T):
    b=wd(5,'and the beavers')-.1;stream(c,t);cabin(c,1430,770,.72);van48(c,640,800,.56,1);[ (rect(c,x,740-h,w,h,'C9A06E'),rect(c,x,740-h,w,8,'A87E50')) for x,w,h in((1010,70,60),(1086,54,44))]
    pp(c,'mv1',t,1180,806,.80,HET[1],1,w=(0,110,.4,2.2),hold=hk(lambda c:(rect(c,-14,-52,84,66,'C9A06E'),rect(c,-14,-26,84,8,'A87E50')),1),arm=((66,-74),),arm2=(66,-70));brook(c,t,850,985)
    X=lerp(120,1010,min(1,t/9.));beaver(c,X,1046,1.05,t,1,wk=t*6.,hold=lambda c:(c.save(),c.translate(12,5),branch(c,74),c.restore()))
    T_(c,'McCALL, IDAHO · 1948',t+1 if T<b else -1,76);T_(c,'THE BEAVERS WERE HERE FIRST',T-b,72,bg=YE);rl(c)
@shot(v(6)-.2)
def heter10(c,t,T):
    b=wd(6,'knew a better')-.1;B=b-T+t;office48(c,t)
    m=(560,430);rr(c,270,180,620,470,10,pt('6E4E38'));rect(c,290,200,580,430,'E3DDBC');c.save();c.clipRect(skia.Rect.MakeXYWH(290,200,580,430));c.drawPath(smooth([(300,500),(420,440),(560,470),(700,420),(860,460),(860,626),(300,626)],50),pt('B9CC98'));[c.drawPath(poly([(x-34,y+20),(x,y-30),(x+34,y+20)]),pt('9AA58E')) for x,y in((640,300),(710,320),(770,290),(690,380),(800,370))];c.drawPath(poly(spline([(300,560),(430,540),(560,560),(700,500),(860,520)],20),False),ln('6FA9C0',8));c.restore();c.drawCircle(380,520,12,pt(RD));text(c,'McCALL',440,596,38,'4A3A34');k=sm((T-b)/.6);c.drawCircle(710,350,86*max(.001,k),ln(RD,8,k));k>.5 and text(c,'WILDERNESS',700,232,38,'4A3A34')
    pp(c,'he1',t,1330,1016,1.40,HET[0],-1,w=(0,200,.1,1.7),focus=.4,smile=(.2,(B,.5,.7)),arm=((50,-40),(1.9,.5,(56,-150)),(3.,.5,(50,-60)),(B-.1,.6,(150,-190)),(B+1.2,.35,(132,-176)),(B+1.6,.35,(150,-196)),(B+2.5,.5,(80,-90)),(B+3.4,.5,(56,-140))),gaze=(1,-.4),head=(0.,(1.9,.4,.06),(3.,.4,-.03),(B,.5,-.07),(B+2.5,.4,.05)));T_(c,'ELMO HETER · FISH AND GAME',t+1 if T<b else -1,66);T_(c,'A BETTER PLACE FOR THEM',T-b,74,bg=YE);rl(c,1690,1010)
@shot(v(7)-.2)
def noroad10(c,t,T):
    b=wd(7,'and carrying')-.1;B=b-T+t;lake10(c,t);c.drawPath(poly([(-20,1100),(-20,900),(500,850),(1100,840),(1960,900),(1960,1100)]),pt('86A865'));c.drawPath(poly(spline([(20,1100),(120,980),(270,930),(400,900)],20),False),ln('C9AE84',60))
    [rect(c,q,820,16,130,'7A5638') for q in(440,680)];rr(c,380,730,370,110,8,pt('F4EBD6'));text(c,'ROAD ENDS',565,805,60,'4A3A34')
    mule(c,1080,1000,1.30,t);pp(c,'nr2',t,1500,1010,1.30,HET[0],-1,sad=.2,curious=.5,head=(0.,(.8,.5,-.08),(2.2,.5,.03)),arm=((60,-60),),hold=lambda c,h1,h2:c.drawLine(float(h1[0]),float(h1[1]),float(h1[0])+58,float(h1[1])-22,ln('8A6A4A',5)))
    T_(c,'NO ROAD',t-.15 if T<b else -1,88);T_(c,'PACK ANIMALS WERE A PROBLEM TOO',T-b,66,bg=YE);rl(c)
def mule(c,x,g,s,t):
    """a pack mule of 1.4 m at the shoulder with two boxes"""
    an(c,x,g,s,1);h='8A6E58';e=3*sin(t*2.1);[c.drawPath(tube([(q,-66),(q+d,-34),(q+d*.4,-3)],[9,6,4.4],12),pt(dk(h,k))) for q,d,k in((-44,-4,.3),(40,3,.3),(-56,2,0),(52,-3,0))];[c.drawPath(ell(q,-3,6.5,4),pt('3A2E2E')) for q in(-46,41,-55,51)];c.drawPath(tube([(-64,-98),(-76,-70+e),(-72,-44+e)],[3,3,5],14),pt('4A3A34'));fill(c,smooth([(-66,-96),(-40,-112),(0,-106),(40,-114),(62,-100),(58,-68),(20,-58),(-30,-56),(-62,-66)],80),h,8,.22);c.save();c.translate(58,-98);c.rotate(4*sin(t*1.1));fill(c,smooth([(-16,14),(-6,-20),(14,-44),(30,-50),(52,-26),(58,-14),(48,-8),(28,-18),(12,20)],60),h,4,.2);[fill(c,smooth([(18+q,-46),(12+q,-70),(20+q,-84),(27+q,-68),(27+q,-46)],30),dk(h,.1*q/6),2,.2) for q in(6,0)];eye_(c,32,-37,2.2,bk_(t));c.drawPath(ell(52,-18,8,7),pt('C9B8A4'));c.restore()
    for q in(-26,14):rect(c,q-20,-104,42,40,'C08A52');[c.drawLine(q-20,-104+i*13,q+22,-104+i*13,ln('9A6A3E',2)) for i in range(1,3)]
    c.drawLine(-50,-112,42,-112,ln('4A3A34',4));c.drawLine(-6,-112,-6,-58,ln('4A3A34',3));c.restore()
@shot(v(8)-.2)
def war10(c,t,T):
    room(c,t,'8A8470','7F7966','6A5442',850,170);[rect(c,860,q,860,18,'5E4A3A') for q in(330,560,790)];[(rr(c,x-90,y-116,190,116,24,pt(k)),c.drawLine(x-90,y-60,x+100,y-60,ln(dk(k,.25),7)),c.drawLine(x-20,y-116,x-20,y,ln(dk(k,.25),7)),c.drawLine(x+40,y-116,x+40,y,ln(dk(k,.25),7))) for x,y,k in((980,330,'A8A07E'),(1200,330,'B0A886'),(1430,330,'A8A07E'),(1040,560,'B0A886'),(1280,560,'A8A07E'),(1520,560,'B0A886'),(980,790,'A8A07E'),(1240,790,'B0A886'),(1500,790,'A8A07E'))];rr(c,1150,600,360,70,8,pt('F4EBD6'));text(c,'PARACHUTES',1330,652,54,'4A3A34')
    pp(c,'wa1',t,262,1010,1.42,HET[0],1,w=(0,298,.1,2.5),curious=(.5,(1.,.5,1.)),smile=(.2,(2.,.5,.8)),arm=((50,-40),(2.4,.5,(120,-130)),(3.1,.35,(104,-150)),(3.5,.4,(56,-140))),head=(0.,(1.2,.4,-.04),(3.2,.4,.04)),gaze=(1,-.2));T_(c,'LEFT OVER FROM THE WAR',t-.15,78,bg=YE);rl(c,1690,1010)
@shot(v(9)-.2)
def willow10(c,t,T):
    b=wd(9,'because a')-.1;B=b-T+t;u=T-b;office48(c,t);pp(c,'wi1',t,1390,1000,1.36,HET[0],-1,curious=.6,sad=(0.,(B+1.2,.6,.4)),arm=((50,-40),(.8,.5,(96,-70)),(B+1.4,.6,(60,-150))),gaze=(1,.4));table(c,280,1230,820,1070)
    an(c,740,810,2.1);nib=u>0;hole=sm((u-.2)/2.4);rr(c,-62,-58,124,58,5,pt('5A4630'))
    if nib:beaver_in(c,t,hole)
    c.save();q=skia.Path();q.addRect(skia.Rect.MakeLTRB(-64,-60,64,0));hole>0 and q.addPath(smooth([(34+17*cos(a)*hole*(1+.13*(i%2)),-26+19*sin(a)*hole*(1+.13*(i%2))) for i,a in enumerate(np.linspace(0,2*pi,13)[:-1])],50));q.setFillType(skia.PathFillType.kEvenOdd);c.clipPath(q,skia.ClipOp.kIntersect,True);[(c.drawLine(-64,-56+i*7,64,-56+i*7,ln(('C9A468','B58E54')[i%2],6.4))) for i in range(9)];[c.drawLine(-58+j*13,-60,-58+j*13,0,ln('9A7442',2.6)) for j in range(10)];c.restore();rr(c,-65,-63,130,7,3,pt('A8803E'));[c.drawPath(ell(40+i*9,-1.5-(i%2),4,1.6,i),pt('C9A468',sm((u-.8-.3*i)/.3))) for i in range(5)];c.restore()
    T_(c,'FIRST IDEA: A WILLOW BOX',t-.15 if u<0 else -1,72);T_(c,'A BEAVER CHEWS RIGHT THROUGH IT',u,68,bg=YE);rl(c)
def beaver_in(c,t,hole):
    c.save();c.clipPath(smooth([(34+17*cos(a)*hole,-26+19*sin(a)*hole) for a in np.linspace(0,2*pi,13)[:-1]],50) if hole>.05 else rectp(0,0,1,1),skia.ClipOp.kIntersect,True);c.translate(26,-24);c.rotate(3*sin(t*13));c.scale(1.05,1.05);bhead(c,t);c.restore()
@shot(v(10)-.2)
def box10(c,t,T):
    b=wd(10,'that opened')-.1;lake10(c,t);rect(c,-20,930,1960,200,'86A865');u=T-b;y=lerp(420,960,sm(min(1,(t)/max(.6,b-T+t))**1.0)) if u<0 else 960;op=sm((u-.25)/.7)
    if u<.5:
        for q in(-1,1):c.drawLine(960+q*80,y-96,960+q*230,y-452,ln('7A6A5A',4))
        c.drawPath(smooth([(560,y-430),(640,y-620),(960,y-715),(1280,y-620),(1360,y-430),(1160,y-468),(960,y-436),(760,y-468)],80),pt('F2EBDC'))
    else:k=sm((u-.5)/1.);G(c,1500,966,1);c.drawPath(smooth([(-240,0),(-160,-60-60*(1-k)),(0,-40-90*(1-k)),(170,-64-50*(1-k)),(260,0)],50),pt('F2EBDC'));c.drawPath(smooth([(-120,-6),(-20,-40),(120,-10)],24),pt('D9CDB6'));c.restore();[c.drawLine(1040,950-q*8,1270,958,ln('7A6A5A',3)) for q in(0,1)]
    shade_(c,960,y+6 if u>0 else 966,150 if u<0 else 230,14,.16)
    crate_(c,960,y,1.9,op,front=False)
    if u>.4:c.save();c.clipRect(skia.Rect.MakeLTRB(804,0,1920,y-6));beaver(c,900,y-44+90*(1-sm((u-.6)/.9)),1.5,t,1,r=-26,head=20+4*sin(t*1.1));c.restore()
    with part(c,'crate') as q:crate_(q,960,y,1.9,op,back_=False)
    with part(c,'ground') as q:q is not c and rect(q,-20,960,1960,100,'FFFFFF')
    T_(c,'A WOODEN BOX',t+1 if u<0 else -1,84);T_(c,'IT OPENS WHEN IT LANDS',u,80,bg=YE);rl(c,300,1010)
@shot(v(11)-.2)
def test10(c,t,T):
    b=wd(11,'and then, again')-.1;g=wd(11,'with a beaver')-.1;u=T-b;stream(c,t);rect(c,-20,860,1960,300,'8FB86E');B=b-T+t
    pp(c,'te1',t,430,1000,1.36,HET[0],1,focus=.5,arm=((60,-60),(1.3,.4,(82,-90))),hold=hk(clipb(['TEST',str(1+min(3,int(max(0,u-.2)/1.5)))]),1),gaze=(1,-.2))
    if u<0:
        y=lerp(420,1000,sm(t/1.5));chute(c,1130,y-372*1.25,1.25,0. if t>1.5 else t) if t<1.7 else (crate_(c,1130,1000,1.35,sm((t-1.7)/.6),front=False),[(rr(c,1130-60+i*62,1000-62,54,56,8,pt('5E6678')),text(c,'KG',1130-33+i*62,1000-24,26,'E9EDF6')) for i in range(2)],crate_(c,1130,1000,1.35,sm((t-1.7)/.6),back_=False))
    else:
        q=max(0,u-.2)%1.5;n=int(max(0,u-.2)/1.5);land=q<.7 and n<4
        if land:y=lerp(300,1000,sm(q/.7));chute(c,1130,y-372*1.25,1.25,0.)
        else:crate_(c,1130,1000,1.35,sm((q-.7)/.35) if n<4 else 1,front=False);(q>.95 or n>=4) and (c.save(),c.clipRect(skia.Rect.MakeLTRB(1020,0,1920,1080)),beaver(c,1130+(q-.95)*90*(n<4)+(130 if n>=4 else 0),990,1.05,t,1,wk=t*7. if n<4 else 0.),c.restore());crate_(c,1130,1000,1.35,sm((q-.7)/.35) if n<4 else 1,back_=False)
    T_(c,'FIRST WITH WEIGHTS',t-.15 if u<0 else -1,80);T_(c,'AGAIN AND AGAIN' if T<g else 'THE TEST BEAVER: GERONIMO',u if T<g else T-g,76,bg=YE);rl(c)
@shot(v(12)-.2)
def flight10(c,t,T):
    b=wd(12,'together')-.1;sky(c,[(0,'8FC4E0'),(300,'B5DAE8'),(620,'E2EEE6')]);clouds(c,t,34,560,n=7,s0=190);G(c,960+10*sin(t*.6),500+10*sin(t*1.1),1.15,1.2*sin(t*.7));plane48(c,t);c.restore()
    u=T-b
    if u>-.3:
        q=sm((u+.3)/.5);c.save();c.translate(0,(1-q)*420);rr(c,250,700,1300,300,30,pt(NV,.92));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(250,700,1300,300),30,30),ln('F4EBD6',7))
        for i in range(4):
            k=sm((u-.1-.45*i)/.35)
            if k>0:c.save();c.translate(440+i*305,905);c.scale(k,k);beaver(c,-6,0,1.1 if i else 1.18,t+i,1);label(c,'GERONIMO' if i==0 else 'FEMALE',0,52,9.,34,bg=YE if i==0 else 'FFFFFF');c.restore()
        c.restore()
    T_(c,'THE REAL FLIGHTS BEGIN',t-.15 if u<0 else -1,78);T_(c,'GERONIMO AND THREE FEMALES',u,76,bg=YE);rl(c,1735,1022 if u>-.3 else 1010) if 0 else rl(c,1690,250)
def plane48(c,t):
    h='C9CDD4';c.drawPath(poly([(-560,-60),(-640,-250),(-560,-250),(-420,-90)]),pt('A8AEB8'));fill(c,smooth([(-600,-60),(-420,-110),(-100,-150),(300,-150),(440,-110),(500,-40),(440,20),(200,60),(-200,40),(-500,-20)],90),h,14,.2);c.drawPath(smooth([(330,-146),(400,-120),(450,-74),(350,-70)],24),pt('6E9AB4'));[rr(c,-230+i*100,-104,52,44,12,pt('6E9AB4')) for i in range(5)];rect(c,-330,-60,120,86,'3A4256');c.drawPath(poly([(-60,-6),(220,-6),(130,120),(-180,120)]),pt('A8AEB8'));rr(c,40,20,230,70,30,pt('8E95A2'));a=t*21;c.drawPath(ell(282,55,9,86),pt('5E6678',.28));c.drawCircle(276,55,16,pt('5E6678'))
@shot(v(13)-.2)
def count10(c,t,T):
    b=wd(13,'with only one')-.1;lake10(c,t);radio(c,360,990,1.6,t);n=0
    rr(c,640,190,1090,690,30,pt(NV,.92));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(640,190,1090,690),30,30),ln('F4EBD6',7))
    for i in range(76):
        r,j=divmod(i,13);k=sm((t-.8-.045*i)/.25);x,y=722+j*78,262+r*98;lost=i==75
        if k>0:G(c,x,y,k*.30);c.drawPath(smooth([(-90,30),(-80,-30),(0,-70),(80,-30),(90,30)],40),pt('F2EBDC' if not lost or T<b else '6E7898'));[c.drawLine(q,28,q*.2,96,ln('C9BFA8',5)) for q in(-80,0,80)];rect(c,-34,94,68,50,'C08A52' if not lost or T<b else '5E6888');c.restore()
    T_(c,'76 BEAVERS CAME BY PARACHUTE',t-.15 if T<b else -1,72,bg=YE);T_(c,'ONE WAS LOST',T-b,80);label(c,'REPORTED LATER BY IDAHO PUBLIC RADIO',1185,930,9.,42);rl(c)
def radio(c,x,g,s,t):G(c,x,g,s);rr(c,-130,-210,260,210,50,pt('8A5432'));rr(c,-104,-184,208,110,30,pt('E0C08A'));[c.drawLine(-96,-172+i*14,96,-172+i*14,ln('B08A54',4)) for i in range(7)];rr(c,-60,-62,120,30,8,pt('F4EBD6'));c.drawLine(-10+20*sin(t*.5),-60,-10+20*sin(t*.5),-34,ln(RD,4));[c.drawCircle(q,-46,13,pt('4A2E22')) for q in(-92,92)];c.restore();echo(c,x,g-130*s,(t*.4)%1,260,'FFFFFF',8,2,-150,-30)
@shot(v(14)-.2)
def colony10(c,t,T):
    lake10(c,t);dam(c,1190,900,1.45);beaver(c,1240,812,.95,t+1,-1,hold=lambda c:(c.save(),c.translate(12,5),branch(c,60),c.restore()));beaver(c,420,1000,1.15,t,1,wk=t*5. if t<2.6 else 0.) if 0 else beaver(c,lerp(200,400,sm(t/2.8)),1010,1.15,t,1,wk=t*6. if t<2.7 else 0.,hold=lambda c:(c.save(),c.translate(12,5),branch(c,70),c.restore()))
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,1920,770));beaver(c,560+t*16,786,.8,t+2,1);c.restore();[c.drawPath(ell(560+t*16,772,84+18*i,5),ln('F6DDBE',3,.5-.14*i)) for i in range(3)];beaver(c,870,985,1.05,t+3,1);T_(c,'THEIR OWN COLONY',t-.15,86,bg=YE);rl(c)
# ================================================================ 9 Inky
card(ve(14)+.95,9)
@shot(v(15)-.2)
def inky9(c,t,T):
    b=wd(15,'after somebody')-.1;aqua(c,t);tank9(c,800,990,1.62,t,inside=lambda c:octopus(c,4,-75,.72,t,look=sin(t*.7)));pp(c,'in1',t,1400,1010,1.36,KEEP[1],-1,curious=.7,smile=.6,arm=((40,-20),(1.,.6,(84,-80))));nameplate(c,800,925,.8,'INKY','OCTOPUS')
    k=back((T-b)/.4);k>0 and (lens(c,300,500,210,lambda c:pot9(c,t),k),label(c,'IN THE SEA, EARLIER',300,752,9.,38));T_(c,'NAPIER, NEW ZEALAND',t+1 if T<b else -1,76);T_(c,'FOUND IN A CRAYFISH POT',T-b,76,bg=YE);rl(c)
def pot9(c,t):
    rect(c,60,260,500,500,'3E86A8');rect(c,60,630,500,200,'C9B58A');octopus(c,300,644,.72,t);k='8A6A44';[c.drawLine(180+i*30,470,180+i*30,650,ln(k,4)) for i in range(9)];[c.drawLine(180,470+i*30,420,470+i*30,ln(k,4)) for i in range(7)];c.drawRect(skia.Rect.MakeXYWH(178,468,244,184),ln('6E5236',10));c.drawLine(300,468,300+8*sin(t),250,ln('E9DFC6',5))
@shot(v(16)-.2)
def gone9(c,t,T):
    b=wd(16,"he wasn't")-.1;aqua(c,t,.18);tank9(c,800,990,1.62,t,gap=0.);nameplate(c,800,925,.8,'INKY','OCTOPUS');pp(c,'go1',t,1400,1010,1.36,KEEP[1],-1,awe=(0.,(b-T+t+.1,.4,.9)),arm=((40,-20),(b-T+t+.1,.4,(66,-170))));k=back((T-b)/.35);question(c,800,570,190,k);T_(c,'ABOUT TWO YEARS LATER',t+1 if T<b+.6 else -1,76);T_(c,'THE TANK IS EMPTY',T-b-.6,84,bg=YE);rl(c)
@shot(v(17)-.2)
def gap9(c,t,T):
    room(c,t,mixc('3E6A7E','10203E',.18),mixc('386274','10203E',.18),'5E6E7A',1900,160);glow(c,1230+40*sin(t*.7),420+20*sin(t*.9),420,'FFF3C8',.30);tank9(c,500,2090,4.6,t,gap=3.);arrow(c,(1430,262),(1284,372),YE,sm((t-.8)/.5),14);T_(c,'A SMALL GAP IN THE ENCLOSURE',t-.15,72,bg=YE);label(c,'CLOSE VIEW',1690,945,9.,38);rl(c)
TRL=[(600,852),(780,900),(930,930),(1080,922),(1230,958),(1390,960)]
@shot(v(18)-.2)
def trail9(c,t,T):
    b=wd(18,'and it led')-.1;aqua(c,t,.18);tank9(c,520,850,1.12,t,gap=2.6);drain(c,1430,962,1.);trail(c,TRL,1.,t);pp(c,'tr1',t,1040 if 0 else 940,830,1.02,KEEP[0],1,curious=.8,focus=.4,lean=(.04,(.6,.6,.24)),head=.12,gaze=(1,.8),arm=((60,-20),(b-T+t,.5,(112,-20))),shade=True);k=sm((T-b)/.5);k>0 and c.drawPath(ell(1430,962,120*k,56*k),ln(YE,10));T_(c,'A WET TRAIL ON THE FLOOR',t-.15 if T<b else -1,76);T_(c,'IT LEADS TO A DRAIN',T-b,80,bg=YE);rl(c,300,1020)
@shot(v(19)-.2)
def pipe9(c,t,T):
    c.drawPaint(pt('5E6E7A'));[c.drawLine(-20,90+130*i,1940,90+130*i,ln('52616C',6)) for i in range(9)];[c.drawLine(120+i*260,0,120+i*260,1100,ln('52616C',6)) for i in range(8)];k=22.
    c.drawCircle(760,590,k*8.6,pt('8E9AA6'));c.drawCircle(760,590,k*7.5,pt('1A2230'));c.drawPath(smooth([(640,610),(700,660),(820,664),(884,606),(840,700),(700,706)],40),pt('4E7A8A',.6));bighand(c,1290,640,k);c.drawPath(poly(spline([(655+i*12,628+20*sin(i*.5)+9*sin(t*4+i*.9)) for i in range(18)],40),False),ln('8FC4DA',8,.8));[c.drawPath(ell(690+((t*70+i*47)%150),668+8*sin(i*2),16,4),pt('8FC4DA',.6)) for i in range(4)];dr_=(t*.9)%1;(drop(c,760,500+140*(dr_/.62)**2,9,'8FC4DA') if dr_<.62 else [c.drawPath(ell(760,646,(20+90*(dr_-.62)/.38)*(1+.4*i),(5+14*(dr_-.62)/.38)),ln('8FC4DA',5,1-(dr_-.62)/.38)) for i in(0,1)])
    e=sm((t-.3)/.6);c.drawLine(760-k*7.5*e,820,760+k*7.5*e,820,ln(YE,10));[c.drawLine(760+q*k*7.5*e,796,760+q*k*7.5*e,844,ln(YE,10)) for q in(-1,1)];label(c,'15 CM',760,890,9.,60,bg=YE);T_(c,'THE PIPE WAS ABOUT THIS WIDE',t-.15,76);label(c,'ENLARGED · HAND OF AN ADULT',1290,1010,9.,38);rl(c,300,1010)
def bighand(c,x,y,k):
    """an adult hand of 19 cm, seen flat; k = px per cm; points up"""
    G(c,x,y,k);sk='E9B592'
    for q,l,a,w in((-3.1,6.4,-7,.86),(-1.05,7.6,-2,.92),(1.,7.2,2,.9),(3.,5.8,8,.8)):c.save();c.translate(q,-.6);c.rotate(a);fill(c,tube([(0,1),(0,-l*.5),(0,-l)],[w*1.05,w,w*.86],20),sk,.24,.16);c.drawPath(ell(0,-l-.1,.5,.6),pt(lt(sk,.4)));c.restore()
    c.save();c.translate(-3.6,5.);c.rotate(-46);fill(c,tube([(0,1),(0,-2.6),(0,-5.4)],[1.4,1.15,.95],20),sk,.24,.16);c.restore();fill(c,smooth([(-4.3,-.4),(0,-1.6),(4,-.2),(4.4,5),(3,9.6),(-3,9.6),(-4.6,5)],50),sk,.4,.16);rect(c,-3.7,9.,7.4,8,'3E7A8A');c.restore()
def route9(c,t,k,mk=0.):
    """section: building, drain, sea. simplified"""
    napier(c,t);rect(c,-20,640,1240,500,'A89A84');c.drawPath(poly([(1200,640),(1420,820),(1500,1100),(1200,1100)]),pt('A89A84'));rect(c,-20,634,1230,12,'8FA878');rect(c,200,300,640,340,'D9DDE0');rect(c,170,270,700,40,'5E7A8A');rr(c,330,330,360,60,8,pt('2F5E6E'));text(c,'AQUARIUM',510,376,46,'FFFFFF');[rect(c,240+i*150,430,100,90,'8FC4DA') for i in range(4)];rect(c,470,560,90,80,'5E6E7A')
    P_=[(640,646),(640,760),(860,810),(1130,850),(1430,880)];c.drawPath(poly(spline(P_,60),False),ln('6E7A86',58));c.drawPath(poly(spline(P_,60),False),ln('3A4654',40));k>0 and dashp(c,P_+[(1560,880)],k,YE,11);label(c,'INFERRED ROUTE · NOBODY SAW IT',760,1010,9.,46);label(c,'SIMPLIFIED',1660,1010,9.,38);label(c,'SEA',1700,700,9.,50)
@shot(v(20)-.2)
def squeeze9(c,t,T):
    b=wd(20,'and made')-.1;route9(c,t,sm((T-b+.2)/2.6));lens(c,1540,400,200,lambda c:(rect(c,1200,100,700,660,'3E6A7E'),pp(c,'sq1',t,1540,750,1.36,KEEP[2],-1,shade=False,focus=.4,curious=.4,arm=((50,-50),(.8,.5,(96,-110)),(2.6,.5,(70,-60)),(3.6,.5,(92,-90))))));T_(c,"THE MANAGER'S THEORY",t-.15,78,bg=YE)
@shot(v(21)-.2)
def nobody9(c,t,T):
    b=wd(21,'but nobody')-.1;d=wd(21,'and nobody')-.1;route9(c,t,1.);T>d and question(c,1700,850,240,(T-d)/.35);T_(c,'THE BEST EXPLANATION THEY HAD',t-.15 if T<b else -1,72);T_(c,'NOBODY SAW THE JOURNEY' if T<d else 'NOBODY KNOWS WHERE HE IS',T-b if T<d else T-d,76,bg=YE)
@shot(v(22)-.2)
def second9(c,t,T):
    b=wd(22,'and they said')-.1;B=b-T+t;aqua(c,t);tank9(c,800,990,1.62,t,inside=lambda c:octopus(c,4,-75,.68,t+2,h='A8607E',look=1.4*sin(t*.6)));c.save();rr(c,820-160,640-128,0,0,1,pt(NV)) if 0 else None;c.restore()
    pp(c,'se1',t,1400,1010,1.36,KEEP[0],-1,curious=(.3,(B,.5,1.)),focus=(0.,(B,.5,.6)),lean=(.02,(B+.2,.6,.16)),arm=((40,-20),(B+.4,.5,(60,-70))));pp(c,'se2',t,280,1010,1.34,KEEP[1],1,smile=.5,curious=(0.,(B+.5,.5,.8)),lean=(.02,(B+.6,.6,.12)),arm=((44,-24),));T_(c,'THE OTHER OCTOPUS',t-.15 if T<b else -1,80);T_(c,'WATCHED A LITTLE MORE CLOSELY',T-b,72,bg=YE);rl(c)
# ================================================================ 8 Happy Feet
card(ve(22)+.95,8)
@shot(v(23)-.2)
def beach8(c,t,T):
    nzbeach(c,t);penguin(c,1080,930,1.05,t,-1,look=5*sin(t*.6));G(c,300,800,1);c.restore();pp(c,'be1',t,330,812,.42,MN[1],1,awe=.6,shade=True,arm=(40,-30));dog(c,420,814,.42,t);T_(c,'NEW ZEALAND · JUNE 20, 2011',t+1,72);rl(c)
def dog(c,x,g,s,t):an(c,x,g,s,1);h='B58A5A';[c.drawPath(tube([(q,-28),(q+1,-2)],[4,2.6],6),pt(dk(h,.15))) for q in(-20,-14,16,22)];fill(c,smooth([(-26,-30),(-20,-44),(10,-44),(26,-46),(28,-30),(10,-24),(-20,-24)],40),h,3,.2);c.drawPath(tube([(-25,-40),(-40,-52+4*sin(t*9))],[3,1.6]),pt(h));fill(c,smooth([(20,-44),(24,-60),(36,-60),(50,-52),(48,-46),(34,-44)],40),h,2,.2);c.drawPath(smooth([(24,-60),(18,-54),(20,-44),(27,-50)],16),pt(dk(h,.35)));c.drawCircle(37,-55,1.5,pt('1C1820'));c.drawCircle(50,-52,2,pt('1C1820'));c.drawLine(18,-50,30,-46,ln(RD,2.4));c.restore()
ANT=[(-60,-66),(-58,-74),(-30,-78),(0,-70),(40,-68),(80,-67),(120,-66.5),(160,-70),(170,-78),(-150,-78),(-110,-74)]
def southmap(c,t,k=1.):
    """seen from far above the south: only two names, not to scale, no route"""
    c.drawPaint(pt('3E86A8'));wv(c,t);fill(c,smooth([(560,770),(700,720),(900,740),(1100,700),(1330,750),(1440,850),(1420,1000),(1300,1120),(700,1120),(520,960)],90),'F2F6FA',14,.14)
    G(c,980,330,1.5,14);fill(c,smooth([(40,-110),(70,-90),(60,-50),(96,-30),(70,-4),(46,14),(30,6),(36,-40)],50),'9CC27A',6,.16);fill(c,smooth([(20,14),(40,26),(16,70),(-30,120),(-70,140),(-84,120),(-40,70)],50),'9CC27A',6,.16);c.restore();label(c,'NEW ZEALAND',1320,330,9.,56);label(c,'ANTARCTICA',980,960,9.,60);label(c,'NOT TO SCALE',300,1010,9.,38)
@shot(v(24)-.2)
def rare8(c,t,T):
    b=wd(24,'and this was')-.1;southmap(c,t)
    for i in range(7):x=(640+i*112+ (30 if i%2 else 0));penguin(c,x,(810,846)[i%2],.40,t+i*.7,1 if i%3 else -1)
    k=sm((T-b)/.5);k>0 and (penguin(c,930,366,.62*back(k),t,1),c.drawCircle(940,304,118,ln(YE,10,k)));T_(c,'EMPERORS BREED AROUND ANTARCTICA',t-.15 if T<b else -1,66);T_(c,'ONLY THE SECOND ONE RECORDED HERE',T-b,64,bg=YE)
@shot(v(25)-.2)
def well8(c,t,T):nzbeach(c,t);penguin(c,lerp(700,1020,sm(t/3.4)),930,1.25,t,1,wk=t*7. if t<3.3 else 0.);T_(c,'AT FIRST HE SEEMS FINE',t-.15,80);rl(c)
@shot(v(26)-.2)
def sick8(c,t,T):
    b=wd(26,"and he'd")-.1;B=b-T+t;nzbeach(c,t,.55);driftwood(c,1290,940,1.1);[driftwood(c,x,y,s,r) for x,y,s,r in((420,860,.6,8),(1650,870,.7,-9))]
    d=sm((T-b)/.7);q=.5+.5*sin((T-b)*2.4) if T>b+.7 else 0;penguin(c,960,940,1.5,t,1,look=14+ (52+14*q)*d,beak=d*q,r=2+13*d,fl=.05);T_(c,'FOUR DAYS LATER: WORSE',t-.15 if T<b else -1,78);T_(c,'HE SWALLOWS SAND AND WOOD',T-b,76,bg=YE);rl(c)
@shot(v(27)-.2)
def idea8(c,t,T):
    nzbeach(c,t,.55);penguin(c,560,960,1.5,t,1,look=20);k=back((t-.2)/.4)
    if k>0:
        [c.drawCircle(x,y,r*k,pt('FFFFFF')) for x,y,r in((730,560,16),(790,520,26))];c.save();c.translate(1240,500);c.scale(k,k);c.drawPath(smooth([(-420,0),(-380,-190),(-150,-270),(150,-270),(380,-190),(420,0),(380,190),(150,270),(-150,270),(-380,190)],90),pt('FFFFFF'));c.save();c.clipPath(smooth([(-396,0),(-358,-176),(-140,-248),(140,-248),(358,-176),(396,0),(358,176),(140,248),(-140,248),(-358,176)],90),skia.ClipOp.kIntersect,True);u=sm((t-1.5)/.8);rect(c,-420,-280,420,560,'C9AE8A');rect(c,0,-280,420,560,'DDEEF6');[c.drawCircle(-390+(i*67)%380,-240+(i*97)%480,5+(i%3)*2,pt('A98E70')) for i in range(40)];[c.drawPath(poly([(30+(i%3)*130,-200+i*60),(120+(i%3)*130,-220+i*60),(150+(i%3)*130,-170+i*60),(60+(i%3)*130,-150+i*60)]),pt(('FFFFFF','C6E0EC')[i%2])) for i in range(7)];c.restore();text(c,'SAND?',-210,24,84,'5E4A3A');text(c,'ICE?',200,24,84,'2F5E7A');c.restore()
    T_(c,'MAYBE HE TOOK SAND FOR ICE',t-.15,76,bg=YE);label(c,'ONE IDEA, NOT CERTAIN',1240,860,9.,46);rl(c)
@shot(v(28)-.2)
def zoo8(c,t,T):
    b=wd(28,'and by then')-.1;room(c,t,'C6DBE0','BCD3D9','8E9CA6',830,160);c.save();c.translate(-480,-40);rr(c,1180,230,480,300,14,pt('FFFFFF'));text(c,'WELLINGTON',1420,330,62,'2F5E6E');text(c,'ZOO',1420,400,62,'2F5E6E');text(c,'ANIMAL HOSPITAL',1420,474,42,'5E7A86');c.restore()
    rect(c,560,860,760,200,'DDE6EA');rect(c,540,840,800,30,'F4F8FA');[c.drawPath(ell(600+i*62,846,44,15),pt(('FFFFFF','D6EAF4')[i%2])) for i in range(12)];penguin(c,940,842,1.36,t,1,back_=True,look=0);pp(c,'zo1',t,430,1030,1.42,VET[0],1,focus=.5,smile=.4,arm=((60,-60),(1.2,.6,(118,-120)),(3.6,.6,(70,-70)),(4.8,.6,(116,-112))));pp(c,'zo2',t,1500,1030,1.40,VET[1],-1,smile=.4,curious=.4,arm=((58,-44),),hold=hk(clipb(['CARE','DAY %d'%min(60,int(1+t*9))]),-1));T_(c,'ABOUT TWO MONTHS OF CARE',t-.15 if T<b else -1,76);T_(c,'EVERYBODY KNOWS HIM: HAPPY FEET',T-b,68,bg=YE);rl(c)
def crate8(c,x,g,s,t,peng=True):
    """a cooled travel crate, 1.3 m high, with an open front and ice on the floor"""
    an(c,x,g,s);rect(c,-52,-136,104,136,'4A6A86');rect(c,-42,-126,84,112,'22384E');[c.drawPath(ell(-34+i*10,-15,8,4),pt(('FFFFFF','CFE6F2')[i%2])) for i in range(8)];c.restore();peng and penguin(c,x-4*s,g-15*CM*s,s*.98,t,1,look=6*sin(t));an(c,x,g,s);[c.drawLine(q,-126,q,-14,ln('8FA9BE',2.6)) for q in(-42,-14,14,42)];rect(c,-52,-14,104,14,'3E5A74');c.restore()
def shipdeck(c,t,rough=0.,x0=-20,x1=1960,y=850):deck(c,t,rough);rect(c,x0,y,x1-x0,300,'8E5A4A');[c.drawLine(x0,y+40+44*i,x1,y+40+44*i,ln('7A4A3E',5)) for i in range(6)];rect(c,x0,y-6,x1-x0,16,'C9D1D9')
def rail_(c,x0,x1,y,h=170):[rect(c,x,y-h,9,h,'E9EDF1') for x in range(int(x0),int(x1),150)];[rect(c,x0,y-h+q,x1-x0,9,'E9EDF1') for q in(0,62)]
@shot(v(29)-.2)
def ride8(c,t,T):
    b=wd(29,'and a ride')-.1
    if T<b:room(c,t,'B9B4A6','AFA998','7E7A74',830,160);rect(c,1230,250,560,590,'6E7E8A');rect(c,1256,276,508,564,'C9DEE6');[c.drawLine(1256,340+i*22,1764,340+i*22,ln('AEB8BE',5)) for i in range(-2,3)];rect(c,1256,700,508,140,'8E9A9E');crate8(c,960,1010,1.75,t);pp(c,'ri1',t,460,1016,1.42,VET[0],1,smile=.6,arm=((60,-60),(.6,.5,(100,-90))));T_(c,'HIS OWN TRAVEL CRATE',t-.15,80)
    else:u=T-b;deck(c,t,.15);research(c,lerp(820,1000,sm(u/5)),690,1.25,t);T_(c,'AND A RESEARCH SHIP',u,80,bg=YE)
    rl(c)
def research(c,x,y,s,t):
    """white and blue ship of about 70 m"""
    G(c,x,y+5*sin(t*1.1),s,.7*sin(t*.9));fill(c,poly([(-470,-70),(420,-70),(560,-120),(470,40),(-440,40)]),'2F5E86',10,.2);rect(c,-466,-78,890,14,'F4F6F8');[rect(c,x_,y_,w,h,'F4F6F8') for x_,y_,w,h in((-60,-170,360,96),(0,-250,270,84),(60,-310,170,64))];[rect(c,-40+i*52,-140,28,24,'5E86A4') for i in range(6)];[rect(c,14+i*48,-226,30,26,'5E86A4') for i in range(5)];rect(c,68,-296,154,26,'5E86A4');rect(c,140,-400,10,92,'8E99A8');rect(c,-150,-190,50,120,'E0A83A');c.drawLine(-380,-76,-300,-250,ln('E0A83A',14));c.drawLine(-300,-250,-230,-190,ln('E0A83A',10));c.restore();[c.drawPath(ell(x-60+i*120,y+42,230,9),ln('E9F2F6',5,.5)) for i in range(2)]
@shot(v(30)-.2)
def crew8(c,t,T):
    b=wd(30,'and kept')-.1;B=b-T+t;shipdeck(c,t,.15);rail_(c,-20,1960,850);crate8(c,960,1010,1.7,t)
    pp(c,'cr1',t,500,1030,1.40,CREW8[0],1,smile=.5,arm=((60,-60),(.6,.5,(120,-110)),(1.6,.4,(70,-70)),(2.3,.5,(118,-112))),hold=hk(lambda c:(c.save(),c.rotate(20),fish(c,20,4,.5,'9FB4C6',0.,0),c.restore()),1));pp(c,'cr2',t,1420,1030,1.40,CREW8[1],-1,arm=((60,-50),(B,.5,(92,-60))),arm2=(60,-46),hold=hk(lambda c:(rr(c,-60,-10,74,62,8,pt('4E7FA8')),[c.drawPath(ell(-50+i*13,-12-(i%2)*6,10,7),pt(('FFFFFF','D6EAF4')[i%2])) for i in range(5)]),-1));T_(c,'FISH AND FRESH ICE',t-.15,80,bg=YE);rl(c)
@shot(v(31)-.2)
def rough8(c,t,T):
    b=wd(31,'but the sea')-.1;k=sm((T-b)/1.);deck(c,t*(1),.2+.9*k);G(c,1130,700+ (10+26*k)*sin(t*1.3),1.3,(1.5+6*k)*sin(t*1.1));rboat8(c);c.restore();research(c,420,560,.7,t);T_(c,'THE PLAN: A SMALL BOAT',t-.15 if T<b else -1,78);T_(c,'THE SEA IS TOO ROUGH',T-b,82,bg=YE);rl(c)
def rboat8(c):[dot_man(c,-90+130*i,-20,1.7,('D9803E','D9803E')[i%2],0.) for i in range(2)];fill(c,poly([(-240,-34),(250,-44),(196,40),(-196,40)]),'F0A23E',8,.22);rect(c,-232,-38,474,12,'FFFFFF')
def sternv(c,t,rough=.5):
    """the stern from the side: deck on the left, chute down into the sea on the right"""
    deck(c,t,rough);rect(c,-20,640,840,600,'2F5E86');rect(c,-20,620,840,34,'8E5A4A');rect(c,-20,612,840,12,'F4F6F8');rail_(c,-20,560,614,150)
SL=((770,606),(1330,846))
def chute8(c,front=False):
    with part(c,'chute') as q:chute8_(q,front)
def chute8_(c,front=False):
    a,b=SL
    if not front:c.drawPath(poly([(a[0]-20,a[1]+6),(b[0],b[1]+6),(b[0]-8,b[1]+44),(a[0]-24,a[1]+44)]),pt('C9D3DC'));c.drawPath(poly([(a[0]-20,a[1]),(b[0],b[1]),(b[0],b[1]+12),(a[0]-20,a[1]+12)]),pt('F6F8FA'))
    else:c.drawPath(poly([(a[0]-20,a[1]+4),(b[0],b[1]+4),(b[0]-8,b[1]+44),(a[0]-24,a[1]+44)]),pt('AEBBC8',.9))
@shot(v(32)-.2)
def slide8a(c,t,T):sternv(c,t);chute8(c);penguin(c,640,614,.92,t,-1,wk=0.,look=0);chute8(c,True);pp(c,'sl1',t,470,616,1.02,CREW8[0],1,focus=.4,arm=((60,-20),(.7,.6,(108,-70)),(2.2,.5,(60,-30))),lean=(.02,(.6,.6,.10)));pp(c,'sl2',t,250,616,1.02,CREW8[1],1,curious=.6,arm=(44,-30));T_(c,'SO THEY PUT OUT A SLIDE',t-.15,80,bg=YE);rl(c)
@shot(v(33)-.2)
def down8(c,t,T):
    b=wd(33,'and dived')-.1;B=b-T+t;a0=wd(33,'went down')-T+t;sternv(c,t);chute8(c);q=min(1,max(0,(t-a0)/max(.6,B-a0)));q=q*q*.6+q*.4;x,y=lerp(SL[0][0]+40,SL[1][0],q),lerp(SL[0][1]+17,SL[1][1],q)+8;u=T-b
    if t<a0:penguin(c,640+130*sm(t/max(.3,a0)),614,.92,t,-1,wk=0.,look=0)
    elif u<0:
        with part(c,'peng') as q:q.save();q.translate(x,y);q.rotate(23);penguin(q,0,0,.92,t,-1,r=0.,fl=.5);q.restore()
    elif u<.45:e=u/.45;c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,1920,880));c.translate(lerp(1330,1480,e),lerp(846,1080,e*e));c.rotate(23+60*e);penguin(c,0,0,.92,t,-1,fl=.6);c.restore()
    chute8(c,True)
    if u>.2:
        z=u-.2;[c.drawPath(ell(1450,890,(60+130*((z*.45+i/3)%1)),(10+20*((z*.45+i/3)%1))),ln('F2F8FA',7,.8*(1-(z*.45+i/3)%1))) for i in range(3)];z<.7 and [drop(c,1450+(i-3)*34*(1+z),884-190*z*(1-z/.75)*(1+.3*(i%2)),9,'DFF4FA') for i in range(7)]
    pp(c,'dn1',t,470,616,1.02,CREW8[0],1,awe=(0.,(a0,.4,.5)),smile=.6,arm=((60,-30),(B+.4,.5,(80,-170))));pp(c,'dn2',t,250,616,1.02,CREW8[1],1,smile=.6,arm=((44,-30),(B+.6,.5,(70,-160))));T_(c,'SEPTEMBER 4: BACKWARD',t+1 if u<0 else -1,76);T_(c,'AND AWAY',u,88,bg=YE);rl(c)
@shot(v(34)-.2)
def track8(c,t,T):
    b=wd(34,'and then')-.1;c.drawPaint(pt('2E3C54'));[rect(c,-20,i*150,1960,6,'28354C') for i in range(8)];rr(c,300,210,1320,720,40,pt('1A2436'));rr(c,340,250,1240,640,20,pt('3E86A8'));c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(340,250,1240,640),20,20),skia.ClipOp.kIntersect,True);wv(c,t);P_=[(620,380),(700,470),(660,560),(800,610),(900,700)];q=min(4,(T-v(34))/max(.4,b-v(34))*4.2);n=int(q);dashp(c,P_,q/4,'FFFFFF',7);on=T<b+.35;[ (c.drawCircle(*P_[i],20,pt(NV)),c.drawCircle(*P_[i],14,pt(YE)),text(c,'DAY %d'%(i+1),P_[i][0]+(-90 if i==2 else 90),P_[i][1]+16,42,'FFFFFF')) for i in range(5) if q>=i-.02]
    if on:pulse(c,*P_[min(4,n)],t,YE,60)
    c.restore();rr(c,1180,290,350,110,16,pt('1A2436'));c.drawCircle(1230,345,16,pt('7CE0A0' if on else '6E7890'));text(c,'SIGNAL' if on else 'NO SIGNAL',1385,361,46,'FFFFFF' if on else 'AEB8CC');T_(c,'FIVE DAYS OF SIGNAL',t-.15 if T<b else -1,78);T_(c,'THEN IT DISAPPEARS',T-b,80,bg=YE);label(c,'SCHEMATIC · NOT THE REAL ROUTE',960,1000,9.,42)
@shot(v(35)-.2)
def unk8(c,t,T):deck(c,t,.25);gulls(c,t,2,300);T_(c,'NOBODY KNOWS WHAT HAPPENED NEXT',t-.15,68,bg=YE);rl(c)
