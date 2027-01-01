from h17 import *
import ending
# ================================================================ 4 the eight cans
card(ve(60)+1.0,4)
@shot(v(61)-.2)
def hill4(c,t,T):
    b=wd(61,'when they')-.1;B=b-T+t;hillcal(c,t);can(c,1340,965,.62,-24);c.drawPath(smooth([(1240,990),(1270,950),(1340,938),(1420,952),(1460,990)],30),pt('C2A562'));pp(c,'hi1',t,250,990,1.22,COUP[0],1,w=(0,769.5,.1,6.0),smile=.3,curious=(.1,(B+.4,.5,1.)),arm=(None,(6.3,.5,(100,-20))),head=(0.,(B+.6,.5,.10)));pp(c,'hi2',t,40,1015,1.22,COUP[1],1,w=(0,769.5,.3,6.4),smile=.4,curious=(0.,(B+.8,.5,.9)),head=(0.,(B+.9,.5,.10)));TT(c,t,T,b,'CALIFORNIA · FEBRUARY 2013','SOMETHING IN THE GROUND',76,80);rl(c,1690,1022)
@shot(v(62)-.2)
def can4(c,t,T):
    b=wd(62,'and it was')-.1;u=T-b;c.drawPaint(pt('B8975A'));g=np.random.default_rng(9);[c.drawPath(ell(g.uniform(0,1920),g.uniform(0,1080),g.uniform(6,20),g.uniform(4,10)),pt(('A8864A','C9AA6C','94744A')[i%3])) for i in range(150)];c.drawPath(ell(900,890,420,70),pt('7E6238',.6));can(c,900,890,3.3,0,open_=u>.2);[(lambda q:q>0 and coin(c,lerp(900,x,q),lerp(400,y,q)-210*sin(pi*q),66,0,'',0,lerp(.35,.55,q)))(sm((u-.5-.22*i)/.6)) for i,(x,y) in enumerate(((1250,860),(1420,930),(560,930),(1330,985),(1560,830),(420,860)))];TT(c,t,T,b+.4,'AN OLD METAL CAN','FULL OF GOLD COINS',88,92);label(c,'ENLARGED',300,1010,9.,38);rl(c,1690,1022)
@shot(v(63)-.2)
def eight4(c,t,T):
    b=wd(63,'there were')-.15;hillcal(c,t+8);rect(c,-20,900,1960,300,'A8864A')
    for i in range(8):
        k=back((T-(v(63) if i<2 else b)-.15*i+.1)/.35);x=470+i*185
        if k>0:G(c,x,980,k);can(c,0,0,.95,(-4,3,-2,5,0,-5,2,4)[i],open_=i==0);text(c,str(i+1),0,-182,58,NV);c.restore()
    pp(c,'ei1',t,170,1020,1.22,COUP[1],1,awe=(.2,(1.8,.5,.9)),arm=((50,-40),(1.2,.6,(100,-60)),(4.,.6,(56,-130))),head=(.05,));T_(c,'EIGHT CANS IN THE END',t-.15,84,bg=YE);label(c,'DIFFERENT SIZES, DRAWN ALIKE',1610,1040 if 0 else 1022,9.,38)
@shot(v(64)-.2)
def coins4(c,t,T):
    b=wd(64,'with dates')-.15;c.drawPaint(pt('33406A'));[rect(c,i*160,-10,80,1100,'384673') for i in range(12)];n=min(1400,int(1400*sm((t-.3)/2.6)));g=np.random.default_rng(10);[coin(c,140+(i%12)*149+g.uniform(-8,8),560+(i//12)*130,56,0,'',0,.94) for i in range(int(36*n/1400))];(G(c,960,350,max(.01,back((t-.2)/.35))),text(c,'1,400+',0,70,220,YE),c.restore()) if T<b and t>.2 else None
    if T>=b:k=sm((T-b)/.35);coin(c,lerp(960,560,k),340,140,0,'1847');coin(c,lerp(960,1360,k),340,140,0,'1894');arrow(c,(760,340),(1160,340),'FFFFFF',sm((T-b-.4)/1.5),16)
    TT(c,t,T,b,'MORE THAN 1,400 COINS','DATES FROM 1847 TO 1894',84,80);IL(c)
@shot(v(65)-.2)
def value4(c,t,T):
    b=wd(65,'at more than')-.1;B=b-T+t;room(c,t,'8A9AA8','8292A0','5E5A66',860,180);table(c,560,1740,800,1070,'5E3E34');
    with part(c,'tab') as q:q is not c and rect(q,545,786,1210,40,'FFFFFF')
    with part(c,'tray') as q:q is not c and rect(q,810,700,380,86,'FFFFFF')
    G(c,1000,786,1.);rr(c,-190,-30,380,30,8,pt('2E3A66'));[coin(c,-140+i*70,-44,30,0,'',0,.8) for i in range(5)];c.restore();pp(c,'va4',t,360,1020,1.38,ENG[0],1,focus=.7,smile=(0.,(B,.5,.5)),arm=((60,-60),(.8,.6,(150,-70)),(2.1,.6,(110,-96)),(B,.6,(76,-120)),(B+1.5,.6,(140,-84)),(B+2.7,.6,(70,-70)),(B+3.8,.6,(110,-96))),head=(.05,(2.1,.5,.1),(B,.5,-.02),(B+1.5,.5,.08)),hold=None);k=back((T-b)/.35)
    if k>0:G(c,1330,500,k);rr(c,-360,-120,720,240,34,pt('FFFFFF'));text(c,'MORE THAN',0,-44,56,NV);text(c,'US$10 MILLION',0,66,120,GR);c.restore()
    TT(c,t,T,b,'2014: WHAT IS IT WORTH?',"THE DEALER'S ESTIMATE",84,80);rl(c,1690,1022)
@shot(v(66)-.2)
def whose4(c,t,T):hillcal(c,t+12);can(c,960,930,2.0,0,open_=True);[question(c,x,y+8*sin(t*1.5+x),q,back((t-.25-.2*i)/.35)) for i,(x,y,q) in enumerate(((640,560,190),(960,420,240),(1290,560,190)))];T_(c,'WHOSE GOLD WAS IT?',t-.15,92,bg=YE);label(c,'ENLARGED',300,1010,9.,38);IL(c)
@shot(v(67)-.2)
def night4(c,t,T):
    b=wd(67,'or why')-.15;hillcal(c,t,1.);X=830
    c.drawPath(ell(1000,985,120,20),pt('2A2436'));u=t;dn=0
    G(c,1000,985,1.);c.drawPath(ell(-130,0,80,26),pt('5A4A44'));c.restore();
    with part(c,'can') as q:can(q,1000,1000,.5)
    with part(c,'ground') as q:q is not c and rect(q,880,1001,240,40,'FFFFFF')
    0;c.drawPath(smooth([(880,1000),(930,985),(1000,990),(1070,985),(1120,1000),(1000,1018)],30),pt('3E3644'));glow(c,760,930,150,'FFD98A',.35);rr(c,748,922,24,40,5,pt('E8B24A'));[c.drawLine(q,922,760,900,ln('8A7A5A',4)) for q in(750,770)]
    pp(c,'ni4',t,X,1000,1.22,cl('232238','1E1D30','1A1926','2A2840',hk='slouch',hat='1E1D30',band='2A2840'),1,w=(0,-484.5,3.2,8.4) if 0 else None,crouch=(.45,(3.6,.8,0.)),lean=(.22,(3.6,.8,.0)),arm=((96,-14),(1.1,.5,(90,10)),(2.2,.5,(98,-10)),(3.8,.6,(50,-20))),head=.05);question(c,1390,470,210,back((T-b)/.35));TT(c,t,T,b+.5,'NOBODY KNOWS WHO BURIED IT','OR WHY THEY NEVER RETURNED',72,70);label(c,'WE IMAGINED THIS SCENE',1630,1010,9.,38)
# ================================================================ 3 the hole in the roof
card(ve(67)+1.0,3)
@shot(v(68)-.2)
def room3(c,t,T):
    b=wd(68,'something')-.1;h=wd(68,'and went')+.25;house3(c,t,T>h)
    if b<T<h:q=(T-b)/(h-b);y=lerp(-60,900,q**1.2) if 1 else 0;y=min(y,172);piece(c,1030,y,.5,q*500,1)
    if T>=h:q=min(1,(T-h)/.16);q2=sm((T-h-.16)/.5);piece(c,1030,lerp(190,890,q),.5,20,1);e=max(0,T-h);g=np.random.default_rng(4);[c.drawCircle(1030+g.uniform(-130,130)*min(1,e/.6),900-abs(g.uniform(0,70))*sm(e/.5)*(1-.4*min(1,e/3)),g.uniform(5,16),pt('CBBFA8',max(0,.8-e*.28))) for _ in range(18)];[fill(c,smooth([(x-14,910),(x-6,896),(x+10,898),(x+15,911)],16),'D9CDB0',4,.2) for x in(900,960,1120,1180)]
    rr(c,420,720,300,180,26,pt('6E8AA8'));rr(c,404,790,332,90,20,pt('7E9AB8'));[rect(c,q,880,18,22,'4A3A30') for q in(430,690)];window_(c,1350,520,170,190,lambda c:rect(c,1340,510,200,210,'A9D6EA'),'FFFFFF')
    TT(c,t,T,h+.1,'NAPLES, FLORIDA · MARCH 8, 2024','THROUGH THE ROOF',64,92);IL(c,s='OUR RECONSTRUCTION · CUTAWAY VIEW',x=400)
@shot(v(69)-.2)
def piece3(c,t,T):
    b=wd(69,'and it weighed')-.1;c.drawPaint(pt('D9DEE2'));c.drawCircle(960,540,600,pt('E6EAEC'));piece(c,820,540,5.4,1.8*sin(t*1.1),1);k=sm((t-.9)/.6);c.drawLine(1010,270,1010,lerp(270,838,k),ln(NV,8));[c.drawLine(988,q,1032,q,ln(NV,8)) for q in(270,lerp(270,838,k))];chip(c,'ABOUT 10 CM',1260,520,(t-1.4)/.3,64);chip(c,'AROUND 700 GRAMS',1320,680,(T-b)/.3,64,YE);T_(c,'A PIECE OF METAL',t-.15,88);label(c,'ENLARGED',300,1010,9.,38);IL(c)
@shot(v(70)-.2)
def pallet3(c,t,T):
    b=wd(70,'let go')-.1;B=b-T+t;spacebg(c,t);c.save();c.translate(-60+17*t,0);station(c,760,400,1.15,-4);u=max(0,T-b);x,y=lerp(900,1480,sm(u/6)),lerp(520,700,sm(u/6));G(c,760,400,1.15,-4);c.restore();e=(900,500);a=sm((u-.3)/1.2);c.drawPath(tube([(800,430),(850+20*a,490-10*a),(905,lerp(505,470,a))],[8,7,5],12),pt('E6EBF2'));pallet(c,x,y,.72,u*5);c.restore();TT(c,t,T,b,'MARCH 2021','A PALLET WITH OLD BATTERIES',92,72);SC(c,s='SCHEMATIC · NOT TO SCALE',x=360)
@shot(v(71)-.2)
def burn3(c,t,T):spacebg(c,t+6,880);x,y=lerp(560,1180,sm(t/4.5)),lerp(330,560,sm(t/4.5));k=sm(t/2.);c.drawPath(tube([(x,y),(x-170,y-66),(x-330*k-60,y-132*k-20)],[46,26,3],20),pt('FFB45A',.45*k));c.drawPath(tube([(x+8,y+3),(x-90,y-34),(x-180*k-30,y-70*k)],[34,18,2],20),pt('FFE2A0',.6*k));pallet(c,x,y,.55,22);T_(c,'NASA EXPECTED IT ALL TO BURN UP',t-.15,66);SC(c,s='SCHEMATIC · NOT TO SCALE',x=360)
@shot(v(72)-.2)
def exam3(c,t,T):
    b=wd(72,'and examined')-.1;B=b-T+t;lab(c,t);table(c,560,1740,800,1075,'C9D6DC');rr(c,820,770,330,24,8,pt('5E6E8A'));piece(c,985,748,.85,90,1);micro(c,1500,786,.95,t);pp(c,'ex3',t,350,1020,1.40,ENG[1],1,focus=.7,arm=((60,-60),(.9,.6,(128,-88)),(B+1.,.6,(76,-130)),(B+2.6,.6,(130,-90))),head=.05);[chip(c,s,760+i*330,440,(T-wd(72,'its '+w)+.1)/.3,64,YE) for i,(s,w) in enumerate((('SIZE','size'),('SHAPE','shape'),('METAL','metal')))];TT(c,t,T,b,'WITH THE OWNER’S HELP'.replace('’',"'"),'NASA EXAMINES IT',80,88);rl(c,1690,1022)
@shot(v(73)-.2)
def supp3(c,t,T):
    c.drawPaint(pt('E6EAEC'));y=640;rr(c,240,y+150,1440,70,10,pt('8E9AAE'))
    for i in range(6):x=330+i*230;rr(c,x-84,y-170,168,300,18,pt(('C9B45E','B5A04E')[i%2]))
    for i in range(5):x=445+i*230;hl=i==2;rect(c,x-15,y-40,30,192,'E0453E' if hl and t>.6 else '8E98A6');rect(c,x-15,y-40,9,192,'F08A80' if hl and t>.6 else 'CBD3DC')
    rr(c,300,y-70,1320,30,8,pt('6E7A90'));t>.9 and c.drawRoundRect(skia.Rect.MakeXYWH(905-5*sin(t*2.6)-22,y-62-5*sin(t*2.6),44+10*sin(t*2.6)+14,230+10*sin(t*2.6)),14,14,ln('E0453E',7));arrow(c,(1230,330),(930,y-80+20),RD,sm((t-.9)/.4),14);chip(c,'A SUPPORT LIKE THIS',1330,310,(t-.7)/.3,56);T_(c,'IT HELD THE BATTERIES IN PLACE',t-.15,70,bg=YE);SC(c)
@shot(v(74)-.2)
def orbit3(c,t,T):
    b=wd(74,'and then')-.1;u=T-b;c.drawPaint(pt('0A1026'));stars(c,t,130);globe_(c,t);a=-pi/2+t*1.9;k=sm(u/1.4);R=lerp(390,262,k);x,y=960+R*1.25*cos(a if u<0 else -pi/2+(b-v(74)+.2)*1.9+u*1.2),600+R*.92*sin(a if u<0 else -pi/2+(b-v(74)+.2)*1.9+u*1.2);p=ln('FFFFFF',4);p.setPathEffect(skia.DashPathEffect.Make([10,16],0));p.setAlphaf(.5);c.drawPath(ell(960,600,390*1.25,390*.92),p);k<1 and piece(c,x,y,.6,t*40,1);chip(c,'3 YEARS',330,500,(t-.5)/.3,90,YE);TT(c,t,T,b,'AROUND THE EARTH','THEN INTO A HOUSE',86,92);SC(c,s='SCHEMATIC · NOT TO SCALE',x=360)
def globe_(c,t):
    c.drawCircle(960,600,262,pt('5E9AD8',.25));c.drawCircle(960,600,240,pt('2E6EA8'));c.save();c.clipPath(ell(960,600,240,240),skia.ClipOp.kIntersect,True);[c.drawPath(smooth([(x-90,y-20),(x-30,y-80),(x+60,y-60),(x+90,y+10),(x+30,y+80),(x-50,y+50)],30),pt('5E9A6A')) for x,y in((860+12*t,520),(1060+12*t,690),(820+12*t,740))];c.restore()
# ================================================================ 2 the tunnel
card(ve(74)+1.0,2)
@shot(v(75)-.2)
def woods2(c,t,T):
    b=wd(75,'found an')-.1;B=b-T+t;wood2(c,t);c.drawPath(poly([(1330,470),(1330,360),(1440,300),(1760,300),(1880,360),(1880,470)]),pt('9AA9B6'));[rect(c,1350+i*52,380,30,70,'B5C2CC') for i in range(10)];wavy(c,742,'E6EBEC',16,.005,1.2);wavy(c,800,'F4F6F5',10,.006,.2);hole2(c,1300,950,1.,0);pp(c,'wo2',t,200,985,1.30,OFF[0],1,w=(0,579.5,.1,5.),curious=(.1,(5.8,.5,1.)),arm=(None,(6.2,.5,(90,-30))),head=(0.,(6.,.5,.12)));TT(c,t,T,b,'TORONTO · JANUARY 2015','AN OPENING IN THE GROUND',80,78);rl(c,1690,1022)
@shot(v(76)-.2)
def cham2_(c,t,T):cham2(c,t);pp(c,'cm2',t,620,860,.61,OFF[0],1,curious=1.,arm=((50,-50),(.7,.5,(96,-110))),head=(0.,(1.6,.5,-.08)));k=sm((t-.7)/.8);c.drawLine(300,930,lerp(300,1620,k),930,ln('FFFFFF',8));[c.drawLine(q,910,q,950,ln('FFFFFF',8)) for q in(300,lerp(300,1620,k))];chip(c,'ABOUT 10 METERS',960,985,(t-1.2)/.3,54,YE);T_(c,'A CHAMBER UNDERGROUND',t-.15,78);SC(c,s='OUR RECONSTRUCTION',x=1690)
@shot(v(77)-.2)
def police2(c,t,T):wood2(c,t+5);hole2(c,960,930,1.);pp(c,'po1',t,500,985,1.30,OFF[0],1,curious=.7,arm=((50,-40),(.8,.5,(64,-140)),(3.,.5,(50,-40))),head=(.1,(1.6,.5,.0)));pp(c,'po2',t,1420,990,1.30,OFF[1],-1,focus=.5,curious=.5,arm=((50,-50),(1.5,.5,(100,-40))),head=.10);[question(c,x,y+8*sin(t*1.5+x),170,back((t-q)/.35)) for x,y,q in((780,470,.6),(1160,470,1.9))];T_(c,'WHO MADE IT? WHAT FOR?',t-.15,80);rl(c)
@shot(v(78)-.2)
def press2(c,t,T):
    room(c,t,'5E6E8E','586888','3E4458',860,200);rr(c,1090,210,560,330,16,pt('F7F9FA'));c.save();clipr(c,1106,226,528,298);c.translate(1106,226);c.scale(.275,.275);wood2(c,t);hole2(c,960,950,1.5);c.restore();rect(c,560,720,320,360,'7A5238');rect(c,540,700,360,30,'8E6446');pp(c,'pr2',t,720,1000,1.34,OFF[1],1,arm=((60,-60),(.6,.5,(120,-130)),(2.3,.5,(66,-70))),head=(0.,(1.4,.4,.04)));rect(c,600,740,250,340,'7A5238');c.drawLine(800,700,830,640,ln('20242E',7));c.drawCircle(832,634,12,pt('20242E'));[pp(c,'pq%d'%i,t,x,1034,1.26,k,-1,curious=.6,arm=(40,-30)) for i,(x,k) in enumerate(((1400,VIS5[0]),(1680,VIS5[1])))];T_(c,'FEBRUARY: POLICE TELL THE PUBLIC',t-.15,64);rl(c,300,1022)
@shot(v(79)-.2)
def days2(c,t,T):
    b=wd(79,'a tip')-.1;room(c,t+3,'5E6E8E','586888','3E4458',860,200);table(c,240,900,790,1060,'6E4E3A');u=T-b;pp(c,'da2',t,330,1020,1.34,OFF[0],1,focus=.5,relief=(0.,(3.0,.4,.6)),arm=((50,-50),(b-T+t-.3,.5,(44,-158))),arm2=(70,-60),head=(.04,),hold=lambda c,h1,h2:(c.save(),c.translate(float(h1[0]),float(h1[1])),c.rotate(-70),rr(c,-22,-8,44,16,6,pt('20242E')),c.restore()))
    for i in range(3):
        k=back((t-.2-.35*i)/.3)
        if k>0:G(c,1060+i*250,345,k);rr(c,-100,-110,200,220,18,pt('FFFFFF'));rect(c,-100,-110,200,52,RD);text(c,'DAY',0,-68,44,'FFFFFF');text(c,str(i+1),0,70,130,NV);c.restore()
    for i in range(2):
        k=sm((u-.7-.3*i)/.4);k>0 and (c.saveLayerAlpha(None,int(255*k)),pp(c,'db%d'%i,t,1190+i*260,1030,1.30,cl('2E3A58','26304A','26304A','3A4868'),-1,arm=(40,-10)),c.restore())
    T_(c,'THREE DAYS LATER: A TIP',t-.15,84);rl(c,1000,1022)
@shot(v(80)-.2)
def check2(c,t,T):
    room(c,t+6,'5E6E8E','586888','3E4458',860,200);pp(c,'ch2',t,360,1020,1.38,OFF[1],1,focus=.5,relief=(0.,(5.,.5,.7)),arm=((60,-60),(2.,.4,(66,-70)),(3.6,.4,(60,-60)),(5.,.5,(50,-40))),hold=hk(clipb(''),1));G(c,1160,560,1.);rr(c,-470,-270,940,540,30,pt('FFFFFF'))
    for i,(s,w) in enumerate((('STORY CHECKED','checked'),('NO DANGER','found no danger'),('NO CRIMINAL PLAN','no criminal'),('CASE CLOSED','closed the'))):
        k=back((T-wd(80,w))/.3);y=-170+i*120;c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-410,y-38,76,76),12,12),ln(NV,7));text(c,s,-290,y+24,66,NV,1.,'l')
        if k>0:c.drawPath(poly([(-396,y),(-376,y+22),(-340,y-26)],False),ln(GR,13,min(1,k)))
    c.restore();T_(c,'THE POLICE CHECK THE STORY',t-.15,74);rl(c,960,1022)
@shot(v(81)-.2)
def what2(c,t,T):cham2(c,t+5,.75);question(c,960,700,230+10*sin(t*2),back((t-.25)/.35));T_(c,'SO WHAT WAS IT FOR?',t-.15,92);rl(c)
@shot(v(82)-.2)
def hang2(c,t,T):
    b=wd(82,"they'd just")-.1;u=T-b;cham2(c,t+8);k=sm((t-.3)/.5)*(1-sm((u-3.2)/.9));K=cl('3A3448','332E40','332E40','3A3448');k>.01 and (c.saveLayerAlpha(None,int(255*k)),pp(c,'hg1',t,800,860,.61,K,1,arm=((40,-20),(.8,.5,(100,-120)),(1.8,.5,(40,-20)),(2.8,.5,(110,-90)),(3.8,.5,(40,-20))),head=(0.,(.8,.4,-.1),(1.8,.4,.1),(2.8,.4,-.08))),pp(c,'hg2',t,1010,860,.61,K,-1,arm=((40,-20),(1.3,.5,(100,-110)),(2.3,.5,(40,-20)),(3.3,.5,(100,-130))),head=(0.,(1.3,.4,-.1),(2.3,.4,.1),(3.3,.4,-.1))),c.restore());T_(c,'JUST A PLACE TO HANG OUT',t-.15,80,bg=YE);label(c,'ACCORDING TO THE POLICE',400,1010,9.,38);rl(c)
# ================================================================ 1 the golden orb
card(ve(82)+1.0,1)
@shot(v(83)-.2)
def back1(c,t,T):z=1.32+.04*t;cam_(c,z,1180,700);bedrock_(c,t,1180,.95);c.resetMatrix();T_(c,'BACK TO THAT ROCK',t-.15,88);rl(c);label(c,'ENLARGED CAMERA VIEW',330,1010,9.,38)
def bedrock_(c,t,x=1290,s=1.,o=True,base=False):
    deep(c,t);orbrock(c,x,905,s,t,o);c.drawCircle(x-20,690,330*s,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(float(x-20),690.),330*s,[col('FFF3C8',.26),col('FFF3C8',0)])))
@shot(v(84)-.2)
def ship1(c,t,T):
    b=wd(84,'had a robot')-.1;y0=330;sky(c,[(0,'9CB4C4'),(y0,'D6DCD8')]);clouds(c,t,10,80,n=4,s0=110);G(c,960,y0+4*sin(t*.9),.66);c.drawPath(poly([(-330,-60),(360,-66),(310,30),(-290,30)]),pt('F2F4F6'));rect(c,-300,0,610,30,'3A5E8A');rect(c,-120,-130,250,72,'FFFFFF');rect(c,-60,-180,140,52,'E6EBF0');[rr(c,-100+i*44,-112,26,24,5,pt('5E7A9A')) for i in range(5)];c.drawLine(20,-180,20,-270,ln('8E9AAE',8));c.drawLine(-250,-60,-310,-150,ln('E0A03A',12));c.restore()
    for i,h in enumerate(('3E86AE','2E6E98','22567E','184064','0F2C4A','0A1E36','081628')):rect(c,-20,y0+18+i*104,1960,120,h)
    k=sm((T-b+.2)/2.6);Y=lerp(y0+60,900,k);c.drawPath(poly(spline([(760,y0-60),(800,y0+40),(820,(y0+Y)/2),(840,Y-34)],20),False),ln('E6EBF2',4));rov(c,840,Y+10,.30,t,ang=30,light=min(1,k*1.3));hill(c,(0,0),1.,985,'16263F',12,.4,.005);c.drawLine(1310,y0+20,1310,lerp(y0+20,965,k),ln('FFFFFF',8));[c.drawLine(1288,q,1332,q,ln('FFFFFF',8)) for q in(y0+20,lerp(y0+20,965,k))];chip(c,'MORE THAN 3 KM',1560,650,(T-b-1.6)/.3,60,YE);TT(c,t,T,b,'AUGUST 30, 2023: OKEANOS EXPLORER','A ROBOT FAR BELOW',60,88);SC(c,s='SCHEMATIC · NOT TO SCALE',x=360)
@shot(v(85)-.2)
def view1(c,t,T):
    b=wd(85,'the experts')-.1;B=b-T+t;ctrlroom(c,t,lambda c:(c.translate(1065-1180,470-690),bedrock_(c,t,1180,1.)));pp(c,'vi1',t,300,1030,1.36,CREW8[0],1,curious=(.3,(.8,.5,1.)),arm=((50,-40),(.9,.6,(104,-130)),(3.2,.6,(56,-60))),head=-.03);pp(c,'vi2',t,1740,1030,1.36,SCI[0],-1,awe=(.1,(.7,.5,.8)),arm=((50,-40),(B,.6,(112,-130)),(B+1.6,.5,(56,-60))),head=-.03);TT(c,t,T,b,'IT COMES INTO VIEW','THE GUESSING STARTS',86,86);rl(c,960,1022)
@shot(v(86)-.2)
def guess1(c,t,T):
    deep(c,t);orb(c,960,800,1.3,0,t);L=(('AN EGG CASE?','egg case',430),('A SPONGE?','a sponge',960),('A CORAL?','a coral',1490))
    for i,(s,w,x) in enumerate(L):
        k=back((T-wd(86,w)+.1)/.35)
        if k>0:
            G(c,x,420+6*sin(t*1.2+i),k);c.drawCircle(0,0,150,pt('1E3A66'));c.drawCircle(0,0,150,ln('8FB4E0',7))
            if i==0:fill(c,smooth([(-62,-70),(62,-70),(72,0),(58,70),(-58,70),(-72,0)],50),'B5935A',10,.24);[c.drawPath(poly(spline([(a,b_),(a*1.3,b_*1.4),(a*1.2,b_*1.75)],8),False),ln('B5935A',8)) for a in(-56,56) for b_ in(-66,66)]
            if i==1:fill(c,smooth([(-50,90),(-70,-20),(-52,-84),(52,-84),(70,-20),(50,90)],50),'E0C27A',12,.24);c.drawPath(ell(0,-82,50,16),pt('7A5E34'));[c.drawCircle(a,b_,7,pt('B5935A')) for a,b_ in((-30,-30),(10,-10),(34,-44),(-20,30),(24,40))]
            if i==2:[c.drawPath(tube(q,[13,10,7],12),pt('E07A6A')) for q in([(0,100),(0,30),(0,-90)],[(0,40),(-40,0),(-60,-60)],[(0,20),(44,-20),(62,-70)],[(-40,0),(-70,-4),(-90,-30)])]
            c.restore();label(c,s,x,620,9.,50)
    T_(c,'WHAT COULD IT BE?',t-.15,90);SC(c,s='SCHEMATIC · ENLARGED',x=330)
@shot(v(87)-.2)
def pick1(c,t,T):
    b=wd(87,'it only')-.1;u=T-b
    if u<0:
        bedrock_(c,t,1180,.95,False);sampler(c,1161,665,lerp(620,0,sm(t/1.)),sm((t-1.3)/1.3),t);T_(c,'THE ROBOT PICKS IT UP',t-.15,80);label(c,'ENLARGED · SUCTION HOSE, SIMPLIFIED',430,1010,9.,38)
    else:c.drawPaint(pt('1E2A4A'));c.drawCircle(960,560,520,pt('26355C'));orb(c,960+6*sin(u*.8),540,3.6,3*sin(u*.6),u,True);question(c,1560,420,200,back((u-.4)/.35));T_(c,'UP CLOSE, IT GETS STRANGER',u,76,bg=YE);label(c,'ENLARGED',300,1010,9.,38)
    rl(c)
@shot(v(88)-.2)
def fibers1(c,t,T):
    a,b=wd(88,'it was made')-.1,wd(88,"and it didn't")-.1;c.drawPaint(pt('1E2A4A'));c.drawCircle(800,560,500,pt('26355C'));orb(c,800,500,3.1,2*sin(t*.6),t,True);k=sm((t-.4)/.6);c.drawLine(490,800,lerp(490,1110,k),800,ln('FFFFFF',8));[c.drawLine(q,778,q,822,ln('FFFFFF',8)) for q in(490,lerp(490,1110,k))];chip(c,'ABOUT 10 CM',800,880,(t-.8)/.3,60)
    k=back((T-a)/.4);k>.02 and lens(c,1480,560,250,lambda c:(c.drawPaint(pt('A8742A')),[c.drawPath(tube([(1180+i*26,260),(1230+i*26+30*sin(i),540),(1180+i*26+50*sin(i*1.7),860)],[6,7,6],16),pt(('E8BE62','D9A03C','C48A30')[i%3])) for i in range(24)]),k);TT(c,t,T,b+.3,'MADE OF FIBERS' if T>a else 'SMALL',"NOT A COMPLETE ANIMAL",84,80);SC(c,s='SCHEMATIC · ENLARGED',x=330)
@shot(v(89)-.2)
def micro1(c,t,T):
    b=wd(89,'that only')-.1;c.drawPaint(pt('10182C'));c.drawCircle(960,570,500,pt('F0E2C0'));c.save();c.clipPath(ell(960,570,500,500),skia.ClipOp.kIntersect,True);g=np.random.default_rng(17)
    for i in range(20):x,y,r=g.uniform(500,1420),g.uniform(130,1010),g.uniform(0,180);G(c,x+5*sin(t*.7+i),y+5*cos(t*.6+i),1.,r);fill(c,ell(0,0,78,27),'D9A65A',6,.2);p=poly(spline([(-58+j*9.6,13*sin(j*1.6)) for j in range(13)],60),False);c.drawPath(p,ln('8A4A2E',6));c.restore()
    c.restore();c.drawCircle(960,570,500,ln('4A5A80',18));chip(c,'STINGING CELLS',960,960,(T-wd(89,'tiny cells')+.1)/.3,60,YE);TT(c,t,T,b,'UNDER THE MICROSCOPE','CORALS, ANEMONES, RELATIVES',80,70);SC(c)
@shot(v(90)-.2)
def dna1(c,t,T):lab(c,t);dna(c,960,520,1.5,t) if 0 else helix(c,1120,560,t,.35);table(c,500,820,820,1075,'C9D6DC') if 0 else None;pp(c,'dn1',t,330,1030,1.40,SCI[0],1,sad=(0.,(1.,.5,.5)),curious=.4,arm=((60,-60),(1.,.6,(64,-140)),(2.6,.5,(50,-50))),head=(0.,(1.1,.5,.05)));question(c,1560,560,200,back((t-1.)/.35));T_(c,'THE FIRST DNA TEST: NOT ENOUGH',t-.15,68);SC(c,x=1700)
def helix(c,x,y,t,k):
    for i in range(23):
        q=i*.42+t*.9;yy=y-330+i*30;a,b=x+90*sin(q),x-90*sin(q);on=i<23*k;c.drawLine(a,yy,b,yy,ln('5EB08A' if on else 'B5C2C9',8));c.drawCircle(a,yy,14,pt('2E6EC0' if on else '9AAAB4'));c.drawCircle(b,yy,14,pt('D9566A' if on else '9AAAB4'))
@shot(v(91)-.2)
def whole1(c,t,T):
    b=wd(91,'and that')-.1;u=T-b
    if u<0:lab(c,t+4);helix(c,960,580,t,sm(t/3.4));pp(c,'wh1',t,420,1030,1.40,SCI[1],1,focus=.6,smile=(0.,(2.8,.5,.6)),arm=((60,-60),(1.,.6,(110,-120)),(3.,.5,(60,-60))));T_(c,'ALL THE DNA THEY CAN READ',t-.15,76);SC(c,x=1700)
    else:deep(c,u);hill(c,(0,0),1.,930,'16263F',14,.4,.005);fill(c,smooth([(820,960),(850,880),(960,850),(1090,860),(1190,900),(1230,960)],40),'2E3E58',16,.3);anemone(c,1020,876,1.,u);chip(c,'RELICANTHUS',1550,560,(T-wd(91,'Relicanthus'))/.3,68,YE);T_(c,'A GIANT DEEP-SEA ANEMONE',u,76,bg=YE);IL(c)
@shot(v(92)-.2)
def not1(c,t,T):c.drawPaint(pt('1E2A4A'));[rect(c,i*160,-10,80,1100,'22305A') for i in range(12)];orb(c,500,560,1.7,2*sin(t*.7),t);k=back((t-.5)/.3);k>0 and (c.save(),c.translate(930,560),c.scale(k,k),text(c,'≠',0,80,260,'FF7A6A') if 0 else (rect(c,-90,-46,180,26,'FF7A6A'),rect(c,-90,22,180,26,'FF7A6A'),c.drawLine(56,-110,-56,110,ln('FF7A6A',24))),c.restore());anemone(c,1400,830,.84,t);label(c,'THE ORB',500,760,9.,50);label(c,'THE ANIMAL',1400,905,9.,50);T_(c,'NOT THE ANIMAL ITSELF',t-.15,84);IL(c,1690,1022)
@shot(v(93)-.2)
def base1(c,t,T):
    b=wd(93,'the part')-.1;bedrock_(c,t,960,1.,True);anemone(c,940,672,.66,t,sm((T-b+.6)/.8),True);arrow(c,(1420,760),(1060,668),YE,sm((t-.6)/.4),14);chip(c,'WHAT REMAINED',1560,790,(t-.4)/.3,54,YE);chip(c,'THE ANIMAL, INFERRED',440,420,(T-b)/.3,50);TT(c,t,T,b+.35,'A REMNANT OF ITS BASE','IT HELD ON TO THE ROCK',84,80);SC(c,s='SCHEMATIC · ENLARGED',x=330)
@shot(v(94)-.2)
def behind1(c,t,T):
    b=v(95)-.1
    if T<b:wideview(c,t,lerp(600,430,sm(t/2.4)),430,21,False)
    else:
        z=1.32+.04*(T-b);cam_(c,z,1180,700);bedrock_(c,t,1180,1.,False);p=ln('F6D48A',6);p.setPathEffect(skia.DashPathEffect.Make([5,16],14*t));p.setStrokeCap(skia.Paint.kRound_Cap);G(c,1160,655,.95);c.drawPath(smooth([(-94,34),(-103,-14),(-72,-72),(-8,-94),(58,-80),(100,-22),(92,36),(44,52),(-38,50)],90),p);c.restore();c.resetMatrix();label(c,'ENLARGED CAMERA VIEW',330,1010,9.,38)
    TT(c,t,T,b,'NOT THE CREATURE','WHAT IT LEFT BEHIND',90,90);rl(c)
# ================================================================ ending
@shot(v(96)-.2)
def shelf10(c,t,T):
    d=v(97)-.1;tenshelf(c,t+.2);[tenmark(c,n,sm((T-d-.12*n)/.4)) for n in range(10)];T_(c,'SOME IN WEEKS, SOME IN DECADES',t-.2 if T<d else -1,66,bg=YE);T_(c,'WHICH ONE WOULD YOU WANT TO FIND?',T-d,64,bg=YE)
@shot(ending.start(ve(98)+.9+.2+ending.JOIN))
def outro(c,t,T):ending.draw(c,t)
