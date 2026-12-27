from w import *
# ================================================================ opening
@shot(0.)
def near(c,t,T):
    sky(c,[(0,'8FC9E8'),(240,'B7DDEF'),(480,'E4F1E6')]);clouds(c,t,8,130,n=4,s0=130);peak(c,500,820,1200,360,'8FA3B8',0,11,.8);peak(c,1500,820,1300,430,'8296B0',0,12,.8)
    wavy(c,800,'7FA878',12,.003,1.);rect(c,-20,850,760,60,'6B7284');[rect(c,-30+i*150+0*t,877,80,8,'F6E9B0') for i in range(5)];rr(c,150,790,190,54,22,pt('E0523A'));rr(c,185,752,110,50,20,pt('BFE6F5'));[c.drawCircle(q,848,20,pt(NV)) for q in(195,300)]
    fill(c,smooth([(700,960),(880,640),(1060,520),(1230,600),(1360,840),(1420,960)],80),'5E8A66',22,.2);[fir(c,x,y,.6,'3E6B52',t) for x,y in((820,800),(930,650),(1040,590),(1180,640),(1290,760))];wavy(c,935,'94BC7E',8,.004,.5);dot_man(c,1540,960,1.6,HK['jac'],t,1.)
    k=sm((t-1.2)/1.4);k>0 and (c.drawLine(760,1010,760+760*k,1010,ln('E0453A',9)),k>.98 and (c.drawLine(760,985,760,1035,ln('E0453A',9)),c.drawLine(1520,985,1520,1035,ln('E0453A',9))));label(c,'A SHORT DISTANCE',1130,1010,t-2.,58)
    u=T-wd(0,'whole team');u>0 and [dot_man(c,min(640-60*i,lerp(330,640,min(1,u/2.4))-20*i),905,1.25,OR,t,0,step=t*7+i if u<2.4 else 0) for i in range(5)];label(c,'A WHOLE TEAM',420,680,u-.1,62,bg=YE)
@shot(v(1)-.2)
def ashore(c,t,T):
    b=wd(1,'discover')-.1;sky(c,[(0,'F0A98C'),(240,'F7C6A0'),(470,'FBE3C0')]);q=sm((T-b)/1.5);c.drawCircle(1250,480+230*q,70,pt('FFF3D0'));peak(c,300,760,1000,330,'8F7F9A',.3,13,.8);rect(c,-20,740,1960,400,'6E9AA8');[c.drawLine((i*271+t*40)%2100-120,775+(i*41)%150,(i*271+t*40)%2100+20,775+(i*41)%150,ln('BFDCE0',6,.7)) for i in range(16)]
    c.drawPath(poly([(-20,1200),(-20,840),(400,850),(800,890),(1100,970),(1300,1200)]),pt('C9AE8C'));x=lerp(1500,700,sm(t/3.6));boat(c,x,lerp(850,890,sm((t-2.4)/1.2)),.95,t,6,1.-sm((t-3.4)/.4),-1,1-sm((t-2.8)/.6));night_(c,.42*q);label(c,'SOLID GROUND',700,1010,t-3.,66)
    if T>b:
        k=min(1,(T-b)/3.4);n=int(k*20)
        for i in range(20):x,y=270+(i%10)*66,260+(i//10)*70;0 if n<=i else (rr(c,x-25,y-27,50,54,10,pt('FFFFFF')),c.drawLine(x-13,y-13,x+13,y+13,ln('E0453A',7)))
        label(c,'THE HARDEST WAIT IS STILL AHEAD',560,150,T-b,60,bg=YE)
@shot(v(2)-.2)
def mix4(c,t,T):
    dots(c,'2B4A5E','325468',t)
    for i,(s_,w_,h) in enumerate((('PREPARATION','preparation','9BE08A'),('HELP','help',OR),('WEATHER','weather',CY),('LUCK','luck',YE))):
        a=T-wd(2,w_)+.1;k=back(a/.4);x=300+440*i
        if k<=0:continue
        panel(c,x,520,390,470,k);c.save();c.translate(x,520);c.scale(k,k);z=6*sin(t*2+i)
        if i==0:rr(c,-80,-110+z,160,200,40,pt('22B8D0'));rr(c,-54,-10+z,108,76,18,pt('1B93A8'));rr(c,-92,-146+z,184,44,22,pt('FF5B4D'));c.drawLine(-50,-104+z,-50,90+z,ln('14697A',10));c.drawLine(50,-104+z,50,90+z,ln('14697A',10))
        if i==1:[c.save(),c.scale(.62,.62),heli(c,20,10,.95,t),c.restore()]
        if i==2:[c.drawPath(ell(q,-40+z,r,r*.7),pt('8FA3BC')) for q,r in((-60,70),(20,90),(80,60))];[c.drawLine(-80+j*42,40+((t*160+j*50)%90),-90+j*42,66+((t*160+j*50)%90),ln('3E8FC9',8)) for j in range(5)]
        if i==3:c.save();c.rotate(8*sin(t*2));[c.drawPath(ell(56*cos(q),56*sin(q),48,48),pt('4C9A66')) for q in(pi/4,3*pi/4,5*pi/4,7*pi/4)];c.drawPath(poly(spline([(6,20),(24,90),(10,140)],8),False),ln('3F8456',12));c.restore()
        c.restore();label(c,s_,x,850,a-.12,60,bg=h)
    label(c,'A CHANGING MIX',860,130,t-.6,76)
@shot(v(3)-.2)
def records(c,t,T):
    b=v(4)-.1;dots(c,'F0D9B8','E8CDA6',t);guide(c,'re',t,300,s=1.5,at=(.8,b-T+t+1.2));report(c,1060,600,1.0,t,back(t/.4),7,(3,5));label(c,'FROM THE RECORDS',860,120,t-.5 if T<b else -1,74,bg=YE)
    if T>b:label(c,'UNKNOWN STAYS UNKNOWN',860,120,T-b,74,bg=YE);[pulse(c,1056,y,238,40,T-b-.9-.5*i) for i,y in enumerate((627,759))]
    label(c,'THE PEOPLE IN THIS VIDEO ARE DRAWINGS, NOT PORTRAITS',1120,1005,t-1.4,50)
# ================================================================ 10 Tenaya Canyon
card(ve(4)+.45,10)
@shot(v(5)-.2)
def tstart(c,t,T):
    yos(c,t,40*t);wavy(c,985,'B7CC8C',8,.004,1.);w=(0,300,.0,8.);man_(c,'t1',t,520,1010,1.15,HK,w=w);man_(c,'t2',t,300,1010,1.1,VIS[0],w=w);label(c,'THE PLAN: ONE DAY',860,130,t-.6 if T<v(6)-.1 else -1,76);label(c,'THE ROUTE CHANGED THE PLAN',860,130,T-v(6)+.05,72,bg=YE)
@shot(v(7)-.2)
def twoviews(c,t,T):
    yos(c,t,0,False);f=slope(c,t);b=wd(7,'while')-.1;[dot_man(c,x,f(x),1.5,k_,t,0.) for x,k_ in((1340,HK['jac']),(1440,'4C9A66'))];pulse(c,1390,f(1390)-70,150,110,t-1.2);label(c,'WHERE THEY WERE',1200,f(1390)-250,t-1.3,58,bg=YE)
    [dot_man(c,150+90*i,f(150+90*i),1.5,OR,t,0.) for i in range(3)];u=T-b-.3
    if u>0:k=back(u/.4);c.save();c.translate(560,430);c.scale(k,k);rr(c,-250,-150,500,270,50,pt('FFFFFF'));[c.drawCircle(-150-60*j,170+50*j,30-9*j,pt('FFFFFF')) for j in(0,1)];c.drawPath(poly([(-200,90),(-70,-70),(10,30),(90,-50),(200,90)]),pt('CFCBC2'));pin(c,-10,80,1.,'3E8FC9',.8);c.restore()
    label(c,'WHERE HELPERS THOUGHT THEY WERE',610,220,u-.2,54)
@shot(v(8)-.2)
def whichwall(c,t,T):
    b=v(9)-.1;yos(c,t,0,False);c.drawPath(poly([(-20,1200),(-20,300),(240,190),(700,150),(1200,170),(1660,240),(1940,330),(1940,1200)]),pt('CFCBC2'));[c.drawPath(poly(spline([(150+i*210,230+30*(i%3)),(180+i*210,520),(140+i*210,860)],16),False),ln('B5B1AA',9)) for i in range(9)];[c.drawPath(poly(spline([(x,y),(x+110,y-12),(x+260,y+6)],8),False),ln('A5A19C',11)) for x,y in((160,520),(620,400),(980,640),(1400,470),(520,800),(1240,850))]
    for i,(x,y) in enumerate(((300,508),(760,388),(1110,628),(1540,458),(660,788),(1370,838))):question(c,x,y-60+9*sin(t*2+i),150,(T-b-.3-.25*i)/.35) if T>b else pin(c,x,y+5*sin(t*2.2+i*1.3)-5,(t-.8-.35*i)/.35,'3E8FC9',1.)
    label(c,'CONFUSION ABOUT THE PLACE',860,100,t-.4 if T<b else -1,70);label(c,'ONE NAME, MANY PLACES ON THE WALL',800,970,T-b-.1,72,bg=YE)
@shot(v(10)-.2)
def apart(c,t,T):
    yos(c,t,120,False);f=slope(c,t,y0=880,y1=640);c.drawPath(poly([(880,1200),(900,f(900)-8),(980,f(980)-8),(1010,1200)]),pt('8E8B92'));man_(c,'a1',t,560,f(560)+6,1.05,HK,f=1,pose=P(gaze=(1,0),bl=(1.2,),arm=((40,-20),(.5,.4,(80,-90)))));man_(c,'a2',t,1370,f(1370)+6,1.05,VIS[0],f=-1,pose=P(gaze=(1,0),bl=(.8,)));k=sm((t-.4)/.8);arrow(c,(860,410),(640,410),'E0453A',k);arrow(c,(1040,410),(1200,410),'E0453A',k);label(c,'SEPARATED',930,260,t-.2,84,bg=YE)
@shot(v(11)-.2)
def tlift(c,t,T):
    yos(c,t,60);x=lerp(-420,820,sm(t/2.6));heli(c,x,330+30*sin(t*.6),1.25,t,tilt=6*(1-sm((t-1.6)/1.)),rope=300*sm((t-1.6)/1.),load=rider if t>1.6 else None);[dot_man(c,1080+110*i,1000,1.7,k_,t,1.*(i<2)) for i,k_ in enumerate(('4C9A66',OR,OR))];label(c,'HIKERS AND RESCUERS: BACK TO SAFETY',830,120,T-wd(11,'bring'),66,bg=YE)
@shot(v(12)-.2)
def precise(c,t,T):
    dots(c,'BFDDE8','AED1DF',t);guide(c,'pr',t,960,s=1.25,at=(1.,3.6));b=T-wd(12,'as a description')+.1
    k=back((t-.4)/.4);topo(c,420,520,620,560,k,4,fn=lambda:pin(c,60,60,(t-1.)/.35,s=1.3),note=None);label(c,'A PRECISE LOCATION',420,890,t-.9,60,bg=YE)
    k=back(b/.4);panel(c,1500,520,620,560,k);k>0 and clip_(c,1500-290*k,520-260*k,580*k,520*k,24,lambda:(c.translate(1500,520),c.scale(.5*k,.5*k),c.translate(-960,-560),yos(c,t)));label(c,'WHAT IT LOOKS LIKE',1500,890,b-.3,60)
@shot(v(13)-.2)
def mapvs(c,t,T):
    b=v(14)-.15;dots(c,'F0D9B8','E8CDA6',t);q=sm((T-b)/1.)
    if q<1:
        c.save();c.translate(0,-900*q);topo(c,900,560,1240,740,back(t/.4),4,fn=lambda:(path_(c,[(-560,200),(-200,60),(60,80),(560,-140)],1,'5FA8C9',16,False),pin(c,20,78,(t-1.3)/.35,'3E8FC9',1.2),pin(c,76,60,(t-2.6)/.35,'E0453A',1.2),pulse(c,48,40,110,100,t-3.1)));label(c,'CANYON FLOOR',650,800,t-1.5,58);label(c,'SLOPE ABOVE',1240,440,t-2.8,58,bg=YE);c.restore()
    if q>0:
        c.save();c.translate(0,1100*(1-q));rect(c,-20,-20,1960,1140,'BFE3F2');fill(c,poly([(-20,1200),(-20,900),(700,930),(820,900),(1000,560),(1180,300),(1330,230),(1940,180),(1940,1200)]),'CFCBC2',22,.2);rect(c,-20,905,760,300,'86A86B');dot_man(c,560,905,2.,'3E8FC9',t);dot_man(c,1180,300,2.,'E0453A',t,1.);pulse(c,1180,225,110,130,T-b-1.6);pulse(c,560,830,110,130,T-b-2.4);u=sm((T-b-.7)/.7);c.drawLine(880,905,880,905-600*u,ln('E0453A',10));label(c,'CANYON FLOOR',430,1000,T-b-.4,60);label(c,'SLOPE ABOVE',1430,420,T-b-.7,60,bg=YE);label(c,'SIDE VIEW',420,120,T-b-.3,56);c.restore()
# ================================================================ 9 Lower Echo Canyon
card(ve(14)+.45,9)
def ledge2(c,t,n,bl_=()):
    slot(c,t,n);cliff(c,820,mixc('D98A56','3A2A5A',n*.7),580,-1);cliff(c,1500,mixc('B9583A','2E2050',n*.7),-20,1)
@shot(v(15)-.2)
def drop_(c,t,T):
    ledge2(c,t,0.);b=wd(15,'found a drop')-.1
    [man_(c,'d%d'%i,t,430+210*i,580,.92,(VIS[1],SUIT[0])[i],pose=P(gaze=(1,.7),head=.12,bl=(1.5+i,5.),arm=((40,-20),(2.4+i,.5,(74,-40)))),hatless=False) for i in(0,1)]
    c.drawLine(806,572,828,578,ln('F4F6F8',9));k=sm((T-b+.6)/1.2);c.drawPath(poly(spline([(812,572),(836,590),(838,590+60*k)],14),False),ln('FFE08A',9))
    if T>b:k=sm((T-b)/2.4);rect(c,930,560,54,40,'9BE08A');label(c,'EXPECTED',1130,580,T-b-.2,50);rect(c,930,606,54,460*k,'E0453A');label(c,'MORE THAN 10 TIMES AS DEEP',1180,860,T-b-1.6,54,bg=YE);[c.drawLine(925,606+42*i,990,606+42*i,ln('FFFFFF',4,.7)) for i in range(int(460*k/42)+1)]
    label(c,'LOWER ECHO CANYON, ZION',760,110,t-.5 if T<b+1.2 else -1,64)
@shot(v(16)-.2)
def callnight(c,t,T):
    n=sm((T-wd(16,'but they')+.4)/1.6);ledge2(c,t,n);[man_(c,'n%d'%i,t,430+210*i,580,.92,(VIS[1],SUIT[0])[i],pose=P(gaze=(1,.8),head=.16,bl=(1.,3.),arm=((40,-20),(.3+.3*i,.3,(46,-150)),(2.2,.5,(40,-20))),crouch=(0.,(2.4,.8,.75))),hatless=False) for i in(0,1)]
    t<2.6 and [echo(c,720,400,((t+.55*j)%1.7)/1.4,420,n=2,a0=-20,a1=80) for j in(0,)];label(c,'THEY COULD CALL FOR HELP',760,110,t-.2 if n<.5 else -1,66);label(c,'THE NIGHT ON THE LEDGE',760,110,T-wd(16,'spend')+.5,66,bg=YE)
@shot(v(17)-.2)
def fifteen(c,t,T):
    k=min(1,max(0,(T-v(17)-.6)/4.2));n=1-sm((k-.55)/.4);ledge2(c,t,n);[man_(c,'m%d'%i,t,430+210*i,580,.92,(VIS[1],SUIT[0])[i],pose=P(gaze=(1,-.8),crouch=(.75,(4.7+.2*i,.6,0.)),bl=(1.,3.,5.4),arm=((40,-20),(5.2,.4,(50,-150)))),hatless=False) for i in(0,1)]
    clock(c,1200,500,170,6+15*k,back((t-.3)/.4));label(c,'ABOUT 15 HOURS STRANDED',760,110,T-wd(17,'roughly')+.6,68,bg=YE)
    u=sm((T-v(17)-4.4)/1.6);u>0 and (c.drawLine(300,-20,300,lerp(-20,410,u),ln('FFE08A',9)),c.save(),c.translate(300,lerp(-260,350,u)),dot_man(c,0,230-10,1.9,OR,t),c.restore())
@shot(v(18)-.2)
def fromabove(c,t,T):
    dots(c,'E2A06E','DB9560',t);p=spline([(-60,820),(300,700),(520,420),(860,380),(1040,640),(1360,700),(1600,420),(1980,360)],60);c.drawPath(poly(p,False),ln('8E3F2C',190));c.drawPath(poly(p,False),ln('5E2A2E',110));k=sm(t/2.6);path_(c,[(-60,820),(300,700),(520,420),(860,380),(1040,640)],k,'FFE08A',12);k>.95 and [c.drawCircle(1010+20*i,600+34*i,13,pt((VIS[1]['jac'],SUIT[0]['jac'])[i])) for i in(0,1)];pulse(c,1040,640,150,130,t-2.3);label(c,'FROM ABOVE: ONE MORE BEND?',830,140,t-.5,72,bg=YE)
@shot(v(19)-.2)
def theirview(c,t,T):
    c.drawPaint(pt('8E3F2C'))
    for i in range(9):
        q=(1-i/9)**1.5;h=mixc('D9824E','2A1836',i/8.5);x,y=960+30*sin(i*1.4),lerp(700,520,q);w,g=1150*q+40,760*q+26;c.drawPath(smooth([(x-w,y-g*.7),(x-w*.2,y-g),(x+w*.9,y-g*.8),(x+w,y+g*.5),(x+w*.3,y+g),(x-w*.8,y+g*.8)],50),pt(h))
    s_=1+.01*sin(t*1.5);c.drawPath(poly(spline([(700,1100),(880,900),(938,770),(950+6*sin(t*1.7),720)],24),False),ln('FFE08A',13));[fill(c,smooth([(x-70,1130),(x-60,1010),(x,960*s_),(x+66,1000),(x+74,1130)],40),'5E4634',10,.2) for x in(500,690)];[(lambda u:c.drawCircle(960+(j-2)*46*(1-u),lerp(960,540,u),13*(1-.75*u),pt('F0B98A',1-u*.6)))(min(1,((t-.5-.62*j)/1.3)**2)) for j in range(5) if 0<t-.5-.62*j<1.3];label(c,'FROM THEIR POSITION: A SHEER DROP',830,130,t-.4,68,bg=YE)
@shot(v(20)-.2)
def match(c,t,T):
    dots(c,'F2C9A0','EBBB8C',t);b=T-wd(20,'and the route')+.1;topo(c,480,520,760,560,back((t-.3)/.4),7,'F6E2C2','D9B488',lambda:(path_(c,[(-340,180),(-120,-40),(90,60),(340,-170)],sm((t-.9)/1.6)),pin(c,340,-170+5*sin(t*2.4)-5,(t-2.3)/.35)),None);label(c,'ROUTE ON THE MAP',480,900,t-.8,62)
    k=back(b/.4);panel(c,1420,520,760,560,k)
    if k>0:clip_(c,1420-360*k,520-260*k,720*k,520*k,24,lambda:(rect(c,1000,200,900,700,'E2A06E'),c.drawPath(poly([(1000,900),(1000,560),(1330,600),(1480,690),(1500,900)]),pt('B65A38')),c.drawPath(poly([(1000,560),(1330,600),(1480,690),(1480,712),(1330,622),(1000,582)]),pt('F0B98A')),[man.boot(c,(1200+130*i,570+14*i-16*max(0,sin(t*2.6+pi*i))),.05,'7A4A32',LIGHT) for i in(0,1)],[c.drawPath(tube([(1196+130*i,560+14*i-16*max(0,sin(t*2.6+pi*i))),(1190+130*i,440),(1184+130*i,300)],[22,26,30],8),pt('2B3A73')) for i in(0,1)]))
    label(c,'ROUTE UNDER YOUR FEET',1420,900,b-.3,62,bg=YE)
# ================================================================ 8 Big Bend
card(ve(20)+.45,8)
LO=dict(HK,jac='3E78B8',jac2='2F6098',tro='6B5A46',hair='2B1D2E',skin='C98A5E')
@shot(v(21)-.2)
def bday(c,t,T):
    bend(c,t,0,60*t);c.drawPath(poly([(-20,1100),(-20,1000),(1960,985),(1960,1040),(700,1100)]),pt('F3D7A8'));man_(c,'b1',t,430,1025,1.35,LO,w=(0,560,0,9.),pose=P(bl=(1.4,4.,6.5)));label(c,'EDILBERTO LOPEZ',760,120,t-.4 if T<v(22)-.1 else -1,72);label(c,'JUNIPER CANYON TRAIL',760,120,T-v(22)-.3,70,bg=YE)
@shot(v(23)-.2)
def wrong(c,t,T):
    k=sm((T-wd(23,'as a thunder')+1.2)/2.);bend(c,t,k,140);stormc(c,t,k);c.drawPath(poly(spline([(-40,1000),(500,980),(900,960),(1400,900),(1960,880)],30),False),ln('F3D7A8',60));c.drawPath(poly(spline([(820,966),(1000,1000),(1300,1060),(1500,1140)],20),False),ln('E2BE8C',54))
    man_(c,'w1',t,330,1010,1.25,LO,w=(0,900,0,5.4),pose=P(bl=(1.4,4.),lean=(.05,(2.6,1.,.16))));k>.5 and rainf(c,t,int(80*k));f=T-wd(23,'thunder');0<f%2.9<.16 and f>0 and c.drawPath(poly([(1300,150),(1250,300),(1300,300),(1236,470)],False),ln('FFF6C8',11));label(c,'A WRONG TURN',700,130,t-.3 if T<wd(23,'as a')+.2 else -1,76,bg=YE);label(c,'A THUNDERSTORM MOVES IN',800,130,T-wd(23,'as a')-.2,68)
@shot(v(24)-.2)
def overdue(c,t,T):
    bend(c,t,.35,300,.55+.25*sm(t/3));rr(c,330,560,300,190,14,pt('6B4E36'));rect(c,360,740,26,240,'5B4334');rect(c,574,740,26,240,'5B4334');text(c,'TRAILHEAD',480,650,58,'F6E9CF');c.drawPath(poly([(445,690),(515,690),(515,676),(545,700),(515,724),(515,710),(445,710)]),pt('F6E9CF'));b=wd(24,'and a')
    label(c,'NOT BACK IN TIME',760,130,t-.2 if T<b else -1,74);label(c,'A SEARCH BEGINS',760,130,T-b,74,bg=YE);clock(c,960,430,120,7+t*.12,back((t-.4)/.35) if T<b else 1)
    for i in range(4):
        u=T-b-.12*i
        if u>-.6:
            x=min(1960,760+260*i+90*u);y=990-8*i;c.drawPath(poly([(x+14,y-92),(x+330,y-190),(x+330,y-10)]),pt('FFF2B8',.28*sm((u+.6)/.5)));c.save();dot_man(c,x,y,2.*sm((u+.6)/.4),OR,t,0,step=t*6+i);c.restore()
@shot(v(25)-.2)
def found8(c,t,T):
    b=v(26)-.1;n=1-sm((t-.2)/2.6);bend(c,t,.1,420,n*.8);boulder(c,620,1000,620,330,'C98E68',44);X=man_(c,'f8',t,1010,1000,1.3,LO,f=1,pose=P(crouch=(.8,(b-T+t+.3,.7,0.)),bl=(1.3,3.2,5.1),gaze=(1,.2),arm=((44,-10),(b-T+t+.5,.4,(60,-150)))))
    c.save();c.translate(1240,985);c.rotate(88);rr(c,-26,-110,52,120,16,pt('BFE6F5',.75));rr(c,-14,-132,28,26,6,pt('E0523A'));c.restore();label(c,'AFTER A SECOND UNPLANNED NIGHT',780,130,t-.3 if T<wd(25,'he had') else -1,66);label(c,'NO FOOD OR WATER LEFT',780,130,T-wd(25,'he had')-.1 if T<b else -1,72,bg=YE)
    if T>b:[dot_man(c,1560+130*i,1000,2.3,OR,t,1.) for i in(0,1)];label(c,'FOUND ALIVE',780,130,T-b,90,bg='9BE08A')
@shot(v(27)-.2)
def items(c,t,T):
    b=v(28)-.1;dots(c,'B9D8E2','A9CCD8',t);k=back((T-wd(27,'emergency')+.2)/.4);panel(c,560,540,620,560,k);z=5*sin(t*2)
    if k>0:c.save();c.translate(560,540);c.scale(k,k);fill(c,poly([(-190,-130+z),(150,-160+z),(210,150+z),(-150,180+z)]),'E9B93C',12,.2);[c.drawPath(poly([(-190+i*85,-130-i*8+z),(-150+i*90,180-i*8+z)],False),ln('FBE7A0',6)) for i in range(1,4)];c.drawPath(poly([(150,-160+z),(210,150+z),(120,60+z)]),pt('C9D2DA'));c.restore()
    q=back((T-wd(27,'flashlight')+.2)/.4);panel(c,1360,540,620,560,q)
    if q>0:c.save();c.translate(1300,560);c.scale(q,q);c.rotate(-14);c.drawPath(poly([(96,-50),(330,-150),(330,150),(96,50)]),pt('FFF0B0',.7+.2*sin(t*3)));fill(c,poly([(-190,-34),(40,-34),(96,-60),(96,60),(40,34),(-190,34)]),'3A4468',9,.25);rr(c,-90,-46,60,20,8,pt('E0453A'));c.restore()
    label(c,'EMERGENCY BLANKET',560,890,T-wd(27,'emergency')-.2,60);label(c,'FLASHLIGHT',1360,890,T-wd(27,'flashlight')-.1,60);label(c,'MAY HAVE HELPED',780,130,T-b if T<wd(28,'although') else -1,74,bg=YE);label(c,'THE REPORT DOESN’T SAY WHAT DECIDED IT',800,130,T-wd(28,'although'),62,bg=YE)
@shot(v(29)-.2)
def linearea(c,t,T):
    b=v(31)-.1;dots(c,'2B4A5E','325468',t);q=sm((T-b)/2.)
    def m():
        path_(c,[(-560,220),(-300,120),(-80,140),(160,20)],sm((t-.8)/2.2),'E0453A',13);u_=min(1,max(0,(t-3.)/5.));P_=spline([(-560,220),(-300,120),(-80,140),(160,20)],40);p_=P_[int(u_*(len(P_)-1))];t>.9 and dot_man(c,float(p_[0]),float(p_[1])+8,1.5,'3E78B8',t,0.,step=t*7 if 0<u_<1 else 0);[dot_man(c,-520+i*190,300-(i%3)*150,1.1,'FFFFFF',t,0.,step=t*5+i) for i in range(6) if q>.9]
        if q>0:
            for i in range(14):
                for j in range(8):
                    d=math.hypot(i-7.5,j-3.5)/8;u=sm((q*1.5-d)/.3);u>0 and rr(c,-660+i*96,-370+j*96,86,86,12,pt(OR,.34*u))
    topo(c,900,580,1360,780,back((t-.1)/.4),9,'F0E3C4','D2BC8E',m);label(c,'ONE DAY HIKE: A LINE',560,110,t-1.2 if T<b else -1,68);label(c,'A SEARCH: A WHOLE LANDSCAPE',760,110,T-b,68,bg=YE)
