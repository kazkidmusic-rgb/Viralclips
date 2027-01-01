from h17 import *
# ================================================================ 7 the last message
card(ve(31)+1.0,7)
@shot(v(32)-.2)
def chim7(c,t,T):
    b=wd(32,'when he')-.1;B=b-T+t;parlor(c,t);chimney(c,1290,900,1.,t);soot(c,1290,896,1.,True);pp(c,'ch1',t,330,1000,1.30,DAV,1,w=(0,389.5,.1,3.0),curious=(.2,(B,.5,1.)),crouch=(0.,(B-.4,.7,.5)),lean=(.03,(B-.4,.7,.22)),arm=(None,(3.1,.5,(90,-90)),(B-.3,.7,(104,10))),arm2=(20,-10),head=(0.,(B,.5,.12)));TT(c,t,T,b,'SURREY, ENGLAND','THE BONES OF A PIGEON',84,80);rl(c,300)
@shot(v(33)-.2)
def caps7(c,t,T):
    b=wd(33,'and inside')-.1;u=T-b;c.drawPaint(pt('8A6A48'));[c.drawLine(-20,80+i*170,1940,70+i*170,ln('785A3C',6)) for i in range(7)];op=sm(u/.6);capsule(c,700,620+5*sin(t*1.3),1.7,-8+5*sin(t*1.5)*(1-op),op)
    k=sm((u-.5)/1.)
    if k>0:G(c,860,600,1.,-8);rect(c,60,-60,lerp(10,620,k),150,'F3E8CC');[[text(c,GRP[i+j*3],170+i*170,-8+j*62,44,'33406E') for i in range(3) if 260+i*170<60+620*k] for j in(0,1)];c.drawPath(ell(60+lerp(10,620,k),15,16,75),pt('D9CBA6'));c.restore()
    TT(c,t,T,b,'A SMALL RED CAPSULE','WITH A MESSAGE INSIDE',84,84);label(c,'ENLARGED',300,1010,9.,38);IL(c)
@shot(v(34)-.2)
def fly7(c,t,T):
    b=wd(34,'and this one')-.1;sky(c,[(0,'7E93AA'),(240,'A3B3C2'),(470,'CDD2CC')]);clouds(c,t,46,160,'E6EAEC',n=7,s0=200);rect(c,-20,620,1960,600,'4A6E86');[c.drawPath(poly([(x,650+i*80+(5+2*i)*sin(x*.008+i*2+t)) for x in range(-20,1980,40)],False),ln('BFD2DC',5,.5)) for i in range(6)];c.drawPath(poly([(1100,640),(1180,560),(1340,540),(1560,548),(1760,530),(1940,536),(1940,660),(1100,660)]),pt('D6D8CC'));c.drawPath(poly([(1180,562),(1340,540),(1560,548),(1760,530),(1940,536),(1940,500),(1700,508),(1400,516)]),pt('7E9A76'));pigeon(c,760+40*sin(t*.5),440+22*sin(t*1.4),2.9,t,1);TT(c,t,T,b,'PIGEONS CARRIED MESSAGES','PROBABLY FROM THE SECOND WORLD WAR',74,62);rl(c)
@shot(v(35)-.2)
def sheet7(c,t,T):
    b=wd(35,'and none')-.1;c.drawPaint(pt('3E4A66'));c.drawCircle(960,560,640,pt('4A5878'));k=(t-.6)/.11;sheet27(c,960,600,1.18,t,max(0,k),-.6+.4*sin(t*.8));TT(c,t,T,b,'27 GROUPS OF FIVE LETTERS','NONE OF IT MADE SENSE',76,80);IL(c,s='LETTERS MADE UP BY US',x=1610,y=1022)
@shot(v(36)-.2)
def gchq7(c,t,T):
    b=v(37)-.1;B=b-T+t;gcoffice(c,t);table(c,520,1420,800,1070,'8A7A68');rect(c,880,774,150,14,'F3E8CC');pp(c,'gc1',t,120,1020,1.34,CODE[0],1,w=(0,199.5,.1,1.7),focus=.6,sad=(0.,(B,.4,.7)),arm=(None,(2.,.6,(112,-70)),(B,.5,(50,-40))),head=(0.,(2.,.5,.08),(B+.2,.25,.02),(B+.5,.25,.10),(B+.8,.3,.03)));pp(c,'gc2',t,1540,1020,1.34,CODE[1],-1,focus=.7,sad=(0.,(B+.2,.4,.6)),arm=((60,-60),(1.2,.6,(70,-140)),(4.,.6,(110,-70)),(B,.5,(46,-30))),head=(.04,(B+.1,.3,.10)));pp(c,'gc3',t,1760,1040,1.34,CODE[2],-1,curious=.6,arm=((50,-40),(2.6,.6,(64,-140)),(B+.2,.6,(44,-20))));TT(c,t,T,b-.3,'GCHQ · NOVEMBER 2012',"THEY COULDN'T READ IT",82,86);rl(c,960,1022)
@shot(v(38)-.2)
def code7(c,t,T):
    b=wd(38,'and without')-.1;B=b-T+t;room(c,t,'6A5A5E','645458','4E3E3A',900,160)
    for j in range(3):rect(c,620,330+j*210,1120,22,'3A2A2A');books(c,640,330+j*210,1080,18,9 if j==1 else None,seed=2+j)
    k=sm((T-b)/.5);k>0 and c.drawRect(skia.Rect.MakeXYWH(640+9*60-12,540-170,84,182),ln(YE,9,k));pp(c,'co7',t,150,1030,1.36,CODE[2],1,w=(0,199.5,.1,1.7),curious=(.3,(B,.5,1.)),arm=(None,(2.,.6,(100,-110)),(B,.5,(124,-150)),(B+1.5,.6,(90,-60)),(B+2.7,.6,(128,-140)),(B+4.,.6,(80,-90))),head=(0.,(B,.5,-.06),(B+1.5,.5,.06),(B+2.7,.5,-.06)));TT(c,t,T,b,'MADE WITH A CODEBOOK','THE RIGHT BOOK IS MISSING',80,76);rl(c)
@shot(v(39)-.2)
def still7(c,t,T):
    b=v(40)-.1;parlor(c,t,.55);chimney(c,1290,900,1.,t);rect(c,-20,-20,1960,1200,'141A34',.30);table(c,430,1060,790,1050,'6E4E34');c.drawLine(560,780,560,610,ln('3A4256',12));c.drawPath(poly([(480,620),(640,620),(600,540),(520,540)]),pt('E8B24A'));glow(c,560,690,300+8*sin(t*1.7),'FFE2A0',.5);rect(c,700,770,120,10,'F3E8CC');k=back((T-b)/.35);question(c,760,600+10*sin(t*1.5),200,k);TT(c,t,T,b,'THE BIRD WAS FOUND','THE MESSAGE IS STILL A MYSTERY',82,66);rl(c)
# ================================================================ 6 the sea monster
card(ve(40)+1.0,6)
@shot(v(41)-.2)
def horse6(c,t,T):
    b=wd(41,'came across')-.1;tasbeach(c,t);mass(c,1400,905,96,t);q=min(1,t/5.);horse(c,lerp(120,760,q),960,.44,t,1,wk=t*6. if q<1 else 0.,rider=RID[0]);horse(c,lerp(-90,520,q),985,.46,t+1,1,wk=t*6.+1 if q<1 else 0.,h='5A4A44',rider=RID[1]);TT(c,t,T,b,'TASMANIA · 1960','SOMETHING ENORMOUS',90,86);rl(c,1690,1022)
@shot(v(42)-.2)
def six6(c,t,T):
    b=wd(42,'and it')-.1;tasbeach(c,t+4);m=190;mass(c,1130,920,m,t);pp(c,'sx1',t,250,1010,.875,TSC[2],1,w=(0,199.5,.1,1.8),curious=1.,arm=(None,(2.2,.5,(60,-140)),(4.,.5,(50,-50))),head=(0.,(2.,.5,.05)));k=sm((t-.4)/.9);x0,x1=1130-302*m/100,1130+302*m/100;c.drawLine(x0,968,lerp(x0,x1,k),968,ln('FFFFFF',8));[c.drawLine(q,948,q,988,ln('FFFFFF',8)) for q in(x0,lerp(x0,x1,k))];chip(c,'REPORTED: ABOUT 6 METERS',1130,600,(t-.9)/.3,60);question(c,1130,420 if 0 else 440,170,back((T-b)/.35));TT(c,t,T,b,'WHAT IS IT?','NOBODY COULD TELL',92,84);rl(c,1690,1030)
@shot(v(43)-.2)
def team6(c,t,T):
    tasbeach(c,t+9,.2);mass(c,1400,930,150,t);[pp(c,'te%d'%i,t,x,y,.72,k,1,w=(0,674.5,.0,5.6),curious=.6,arm=(None,(5.7+.2*i,.5,(90,-90)))) for i,(x,y,k) in enumerate(((330,985,TSC[0]),(150,1000,TSC[1]),(-40,1015,TSC[2])))];T_(c,'MARCH 1962: SCIENTISTS ARRIVE',t-.15,74);rl(c)
@shot(v(44)-.2)
def news6(c,t,T):
    b=wd(44,'a monster')-.15;c.drawPaint(pt('5E6E80'));[rect(c,-20,i*150,1960,6,'56667A') for i in range(8)]
    for i,(x,y,r,nm,hd) in enumerate(((600,610,-4,'THE EVENING','SEA MONSTER?'),(1320,620,4,'WORLD POST','WHAT IS IT?'))):
        k=back((t-.15-.5*i)/.35)
        if k>0:
            G(c,x+3*sin(t*1.2+i),y,k,r+.5*sin(t*1.4+i*2));rect(c,-288,-348,600,780,NV,.2);rect(c,-300,-360,600,780,'F3E9D2');text(c,nm,0,-276,66,'3A3030');rect(c,-270,-252,540,5,'3A3030');text(c,hd,0,-160,96,'3A3030');c.save();clipr(c,-260,-124,520,270);c.scale(.30,.30);c.translate(-960,-700);tasbeach(c,2+i);mass(c,960,930,230);c.restore();[rect(c,-260+q*272,172+j*34,248,12,'B5AA98') for q in(0,1) for j in range(7)];c.restore()
    TT(c,t,T,b-.7,'NEWSPAPERS ABROAD','WRITE ABOUT A MONSTER',84,80);label(c,'NEWSPAPERS DRAWN BY US',1620,1022,9.,38)
@shot(v(45)-.2)
def dull6(c,t,T):tasbeach(c,t+14,.2);mass(c,1290,930,170,t);pp(c,'du1',t,520,1000,.9,TSC[1],1,relief=.5,focus=.5,arm=((60,-50),(.7,.5,(100,-60)),(2.1,.5,(50,-40))),head=(.05,(.8,.3,.0),(1.2,.3,.08),(1.6,.3,.02)),hold=hk(clipb(''),1));pp(c,'du2',t,300,1015,.9,TSC[0],1,curious=.6,arm=(50,-40));T_(c,'THEIR ANSWER: LESS EXCITING',t-.15,74);rl(c)
@shot(v(46)-.2)
def blub6(c,t,T):
    c.drawPaint(pt('3E7C9C'));rays(c,t,500,.08);b=wd(46,'the thick')-.1;G(c,820+8*sin(t*.6),600+8*sin(t*.9),2.5);P_=smooth([(-230,8),(-120,-34),(40,-52),(170,-40),(232,-4),(190,30),(60,44),(-110,26)],80);c.drawPath(smooth([(-225,8),(-280,-34),(-262,10),(-284,44)],40),pt('3A4E64'));c.drawPath(P_,pt('3A4E64'));k=sm((T-v(46)-.3)/.7);c.save();c.clipRect(skia.Rect.MakeLTRB(-90,-80,lerp(-90,110,k),80),skia.ClipOp.kIntersect,True);c.drawPath(P_,pt('F0DDB4'));c.save();c.translate(10,-1);c.scale(.90,.70);c.translate(-10,0);c.drawPath(P_,pt('B5706A'));c.restore();c.drawPath(P_,ln('2C3C50',5));c.restore();c.drawCircle(176,-6,5,pt('E6F0F6'));c.restore()
    arrow(c,(1130,290),(960,470),YE,sm((T-v(46)-.9)/.4),14);chip(c,'BLUBBER',1230,270,(T-v(46)-.7)/.3,76,YE);T_(c,'BLUBBER: A THICK LAYER OF FAT',t-.15,72,bg=YE);SC(c)
@shot(v(47)-.2)
def lab6_(c,t,T):
    b=wd(47,'with samples')-.1;B=b-T+t;lab(c,t);table(c,520,1740,800,1075,'C9D6DC');micro(c,1560,786,.95,t);jar(c,760,786,1.1,'TASMANIA');[(lambda k:k>0 and (c.save(),c.translate(x,786),c.scale(k,k),c.translate(-x,-786),jar(c,x,786,.9,'OTHER %d'%(i+1)),c.restore()))(back((T-b-.3*i)/.35)) for i,x in enumerate((1010,1180,1350))];pp(c,'l61',t,290,1025,1.40,SCI[1],1,focus=.7,arm=((60,-60),(1.,.6,(120,-70)),(2.3,.6,(80,-130)),(3.5,.6,(124,-90)),(B,.6,(70,-130)),(B+1.5,.6,(122,-76)),(B+2.7,.6,(86,-120)),(B+3.9,.6,(124,-80))),head=(.05,(2.3,.5,-.03),(3.5,.5,.08),(B+2.7,.5,-.04)));TT(c,t,T,b,'2004: A NEW TEST','COMPARED WITH OTHER "MONSTERS"',86,66);rl(c,1690,1022)
@shot(v(48)-.2)
def whal6(c,t,T):
    sky(c,[(i*220-20,h) for i,h in enumerate(('4E93B4','3E7FA2','306A8E','25577A','1C4664'))]);rays(c,t,500,.09);b=wd(48,'pointed')-.1
    for i,(y,s) in enumerate(((340,1.05),(600,1.15),(860,1.))):jar(c,420,y+70,.8);arrow(c,(540,y),(lerp(560,820,sm((T-b+.3-.2*i)/.5)),y),YE,1. if T-b+.3-.2*i>0 else 0,13);k=sm((T-b+.1-.2*i)/.5);k>0 and wsil(c,1230+14*sin(t*.6+i),y+6*sin(t+i),s*1.1,i,'1E3E5A' if 0 else 'BFD8E6',k)
    T_(c,'EVERYTHING POINTS TO WHALES',t-.15,76,bg=YE);SC(c,x=1700)
@shot(v(49)-.2)
def which6(c,t,T):
    def whpic(c,x,y,i,t,k,q):
        if k<=0:return
        c.save();c.translate(x,y);c.scale(k,k);c.drawCircle(0,0,172,pt('FFFFFF'));c.save();c.clipPath(ell(0,0,160,160),True);c.drawPaint(pt('3F7FA3'));rect(c,-200,40,400,200,'35708F');wsil(c,0,8*sin(t*.9+i),.56,i,'DCE8EE',1.);c.restore();c.restore();question(c,x+150,y+150,130,q)
    b=wd(49,'nobody')-.1;tasbeach(c,t+20,.25);mass(c,960,950,170,t);[whpic(c,430+i*530,390,i,t,back((t-.2-.3*i)/.4),back((T-b-.15*i)/.3)) for i in range(3)];TT(c,t,T,b,'WHICH KIND OF WHALE?','NOBODY KNOWS FOR CERTAIN',84,76);rl(c)
# ================================================================ 5 the other portrait
card(ve(49)+1.0,5)
@shot(v(50)-.2)
def hall5(c,t,T):museum(c,t);paintw(c,960,860,2.28);pp(c,'hl1',t,120,1020,1.05,VIS5[0],1,w=(0,294.5,.1,2.6),curious=.6,head=(0.,(2.6,.4,-.05)),gaze=(1,-.3));pp(c,'hl2',t,1560,1020,1.05,VIS5[1],-1,smile=.6,arm=((40,-20),(1.,.6,(100,-130)),(3.,.6,(50,-50))),head=-.04,gaze=(1,-.3));T_(c,'NEW YORK · PAINTED IN 1788',t+1,76);IL(c,s='OUR SIMPLE DRAWING OF IT',x=960)
@shot(v(51)-.2)
def pair5(c,t,T):
    a,b=wd(51,'and his wife')-.1,wd(51,'beside a table')-.1;museum(c,t);z=3.2+.03*t;paintw(c,960,1000+30*sm(t/6),z);ring_=lambda x,y,r,k:k>0 and c.drawPath(ell(960+x*z,1000+30*sm(t/6)+y*z,r*z*k,r*z*1.12*k),ln(YE,9))
    u=T-wd(51,'Antoine')+.1;chip(c,'ANTOINE LAVOISIER',1430,420,u/.3,50);chip(c,'MARIE-ANNE',560,330,(T-a)/.3,50);chip(c,'HIS INSTRUMENTS',1480,620,(T-b)/.3,50,YE);IL(c,s='OUR SIMPLE DRAWING OF IT',x=1610)
@shot(v(52)-.2)
def varn5(c,t,T):
    b=wd(52,'when a conservator')-.1;B=b-T+t;room(c,t,'C6CDD0','BEC6CA','7A828A',880,200);paintw(c,1230,940,2.6,dirty=1.)
    k=min(1,t/8.6);c.save();clipr(c,1230-97*2.6,940-259.7*2.6,97*2.6*2*(.25+.45*k),260*2.6*(.55));paintw(c,1230,940,2.6);c.restore();[c.drawLine(x,940,x+d,1040,ln('8A6A48',14)) for x,d in((1000,-40),(1460,40))];glow(c,1120,560,300,'FFF3D0',.25)
    pp(c,'va1',t,645,1035,1.36,CONS,1,w=(0,104.5,.0,1.),focus=.8,curious=(0.,(B+1.4,.5,.9)),arm=((150,-150),)+tuple((1.+.6*i,.5,(146+(8 if i%2 else -14),-152+(26 if i%2 else -26))) for i in range(13)),head=(0.,(B+1.4,.5,.06)),hold=swab);TT(c,t,T,b+.6,'2019: THE OLD VARNISH COMES OFF','SOMETHING ODD',66,92);rl(c,300)
@shot(v(53)-.2)
def crack5(c,t,T):
    b=wd(53,'she could')-.1;z=1+.015*t;cam_(c,z,960,540);c.drawPaint(pt('E9ECEA'));[c.drawPath(poly(spline([(x,-20),(x+40,500),(x-30,1100)],20),False),ln('D3D9DA',12)) for x in(120,360,1560,1800)];P_=poly([(-20,330),(700,300),(1940,360),(1940,800),(900,770),(-20,810)]);c.drawPath(P_,pt('4A78B8'));c.save();c.clipPath(P_,skia.ClipOp.kIntersect,True);[c.drawPath(poly(spline([(-20,390+i*70),(900,366+i*72),(1940,420+i*66)],20),False),ln('3E68A4',7,.7)) for i in range(6)];k=sm((T-b+.2)/.6);g=np.random.default_rng(6)
    for i in range(13):
        x,y=180+i*130+g.uniform(-30,30),g.uniform(400,720);Q_=[(x+j*26+g.uniform(-8,8),y+g.uniform(-34,34)+j*9) for j in range(7)];c.drawPath(poly(Q_,False),ln(mixc('2E4E7E','D0342E',k),7+9*k));c.drawPath(poly([Q_[3],(Q_[3][0]+30,Q_[3][1]-52),(Q_[3][0]+22,Q_[3][1]-88)],False),ln(mixc('2E4E7E','D0342E',k),5+7*k))
    c.restore();c.resetMatrix();TT(c,t,T,b-.2,'TINY CRACKS IN THE BLUE','THERE IS RED BELOW',84,90);label(c,'ENLARGED',300,1010,9.,38);IL(c)
@shot(v(54)-.2)
def scan5(c,t,T):
    b=wd(54,'and with')-.1;B=b-T+t;u=T-b;room(c,t,'3E4656','3A4250','2E3440',880,200);paintw(c,960,900,2.7);X,Y=960,900
    if u<0:q=(t*.28)%1;x=lerp(X-240,X+240,.5-.5*cos(t*1.1));c.save();clipr(c,X-97.3*2.7,Y-260*2.7,97.3*2.7*2,260*2.7);rect(c,x-60,0,120,1000,'D0342E',.26);c.restore();rr(c,1560,560,110,70,12,pt('1E2638'));c.drawLine(1610,630,1610,1000,ln('1E2638',14));[c.drawLine(1610,800,1610+q_,1010,ln('1E2638',9)) for q_ in(-70,70)];c.drawPath(poly([(1560,596),(x+60,250),(x+60,880)]),pt('D0342E',.12))
    else:x=lerp(X-220,X+220,(u*.16)%1);[rect(c,q,170,16,800,'8E9AB0') for q in(X-330,X+314)];yb=lerp(260,820,.5+.5*sin(u*.9));rect(c,X-340,yb,680,16,'C9D2E0');rr(c,x-34,yb-32,68,76,10,pt('E8B24A'));c.drawCircle(x,yb+48,10,pt('7FE0F0'));[rect(c,X-260+i*16,Y+20,12,26,('C8403A','4A78B8','E0B45A','5E9A6A')[(i*3)%4],.95) for i in range(int(min(32,u*9)))]
    pp(c,'sn1',t,310,1030,1.34,TEAM5[0],1,focus=.6,arm=((50,-40),(1.2,.6,(90,-120)),(3.6,.6,(54,-50)),(B+.6,.6,(96,-130))),gaze=(1,-.3));pp(c,'sn2',t,1760 if 0 else 1790,1040,1.34,TEAM5[1],-1,curious=.7,arm=((50,-40),(2.,.6,(66,-140)),(B+1.,.6,(80,-90))));TT(c,t,T,b,'INFRARED LIGHT','A MAP OF THE MATERIALS',90,78);rl(c,300,1022) if 0 else IL(c,x=960)
@shot(v(55)-.2)
def reve5(c,t,T):
    b=v(56)-.1;k=sm((t-.3)/2.2);c.drawPaint(pt('2E3446'));c.drawCircle(960,560,640,pt('384058'));u=max(0,T-b);z=lerp(3.4,5.6,sm(u/1.6));cx,cy=lerp(0,-34,sm(u/1.6)),lerp(-130,-190,sm(u/1.6));paintw(c,960-cx*z,590-cy*z,z,hat=k,desk=k,instr=1-k,red=k);q=sm((u-1.7)/1.8);q>0 and c.drawArc(skia.Rect.MakeXYWH(725,285,500,430),-60,360*q,False,ln(YE,12));TT(c,t,T,b,'ANOTHER PORTRAIT','A LARGE HAT WITH FEATHERS',88,76);IL(c,s='DRAWN EXPLANATION · NOT A SCAN',x=1560)
@shot(v(57)-.2)
def desk5(c,t,T):
    c.drawPaint(pt('2E3446'));z=2.85;k=sm((t-.6)/1.7);paintw(c,960,962,z,hat=1,desk=k,instr=1-sm(t/.8),red=1);arrow(c,(1500,540),(1268,712),YE,sm((t-2.1)/1.1),16);T_(c,'UNDER THE CLOTH: A DESK',t-.15,80);IL(c,s='DRAWN EXPLANATION · NOT A SCAN',x=1560)
@shot(v(58)-.2)
def inst5(c,t,T):
    c.drawPaint(pt('2E3446'));b=wd(58,'had only')-.1;z=2.85;k=sm((T-b)/1.2);paintw(c,960,962,z,hat=0,desk=0,instr=k,red=0);T_(c,'THE INSTRUMENTS CAME LATER',t-.15,76,bg=YE);IL(c,s='DRAWN EXPLANATION · NOT A SCAN',x=1560)
@shot(v(59)-.2)
def two5(c,t,T):
    b=wd(59,'and the second')-.1;c.drawPaint(pt('3A4058'));[rect(c,i*160,-10,80,1100,'404761') for i in range(12)];u=sm((t-.1)/.6);v2=sm((T-b)/.6);paintw(c,520,920,2.55+.05*sin(t*.9),hat=1,desk=1,instr=0,red=1);v2>0 and (c.save(),c.translate(0,(1-v2)*1000),paintw(c,1400,920,2.55+.05*sin(t*.9+1)),c.restore());label(c,'FIRST: FASHION',520,985,9.,54);chip(c,'THEN: SCIENCE',1400,985,(T-b-.4)/.3,54,YE);arrow(c,(820,560),(1090,560),YE,sm((T-b)/.5),16);T_(c,'ONE PAINTING, TWO VERSIONS',t-.15,76)
@shot(v(60)-.2)
def why5(c,t,T):
    b=wd(60,'and nobody')-.1;museum(c,t,.30);glow(c,960,520,560,'FFE9B8',.30);paintw(c,960,860,2.28);pp(c,'wy5',t,270,1020,1.05,CONS,1,w=(0,104.5,.1,1.2),curious=.9,arm=(None,(1.5,.6,(62,-140)),(4.2,.6,(50,-50))),head=(0.,(1.4,.5,-.05)),gaze=(1,-.3));question(c,1500,480,250,back((T-b)/.35));TT(c,t,T,b,'THE PAINTER COVERED IT UP','WHY? NOBODY KNOWS FOR SURE',78,72);IL(c,s='OUR SIMPLE DRAWING OF IT',x=1610)
