from x import *
# ================================================================ opening
@shot(0.)
def three(c,t,T):
    dots(c,'2B4A5E','325468',t);photo(c,VK,360,480,470,420,back(t/.35),(.53,.27,3.),-3,'NASA, 1976')
    a=T-v(1)+.15;k=back(a/.35);k>0 and (c.save(),c.translate(960,500),c.scale(k,k),c.rotate(2),rr(c,-250,-230,520,470,20,pt(NV,.2)),rr(c,-262,-242,520,470,20,pt('FFFFFF')),clip_(c,-242,-222,480,430,12,lambda:(c.translate(-520,-440),c.scale(.62,.62),loch(c,t),humps(c,1100,790,1.1,t))),c.restore())
    a=T-v(2)+.15;paper(c,1560,540,.72,'THE SUN','LIFE ON THE MOON?',a,back(a/.35),3);[label(c,s,x,y,T-v(i)-.1,56,bg=YE) for i,s,x,y in((0,'A FACE?',360,850),(1,'A MONSTER?',960,850),(2,'LIFE ON THE MOON?',1540,920))]
@shot(v(3)-.2)
def clues(c,t,T):
    dots(c,'3E2F5E','483868',t);b=wd(3,'and some')-.1;rr(c,640,190,1080,700,26,pt('B98A5A'));rr(c,664,214,1032,652,16,pt('D9B07E'));Q_=[(840,370,-5),(1200,340,4),(1520,400,-3),(880,680,5),(1240,690,-4),(1540,690,4)]
    for i,(x,y,r) in enumerate(Q_):
        k=back((t-.2-.25*i)/.3)
        if k>0:
            c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);rr(c,-120,-100,240,200,8,pt('FFFDF6'))
            if i==0:c.drawPath(ell(0,-6,60,74),pt('D9774A'));[c.drawCircle(d*22,-20,9,pt('6B3A2A')) for d in(-1,1)]
            if i==1:[c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-90+q*58,-40,-26+q*58,50),180,180),pt('2E4A5A')) for q in range(3)]
            if i==2:[rr(c,-90,-70+q*28,180 if q%2 else 130,12,6,pt('A89A84')) for q in range(5)]
            if i==3:c.drawPath(poly([(-70,60),(0,-60),(80,50)]),pt('4FA3C7'))
            if i==4:c.drawPath(ell(0,0,84,24),pt('8E7BEA'));c.drawPath(ell(0,-18,40,34),pt('BDF3FA'))
            if i==5:c.drawCircle(0,0,62,pt('C9CDD8'));[c.drawCircle(q,p,r_,pt('9AA0B0')) for q,p,r_ in((-20,-14,14),(24,10,18),(-6,30,9))]
            c.drawCircle(0,-92,12,pt('E0453A'));c.restore()
    if t>1.8:u=min(1,(t-1.8)/2.);P_=spline([(840,390),(1200,360),(1520,420),(1540,680),(1240,680),(880,670)],30);c.drawPath(poly(P_[:max(2,int(u*len(P_)))],False),ln('E0453A',6))
    ex(c,('cl',1),t,330,g=1040,s=1.65,pose=P(curious=(0.,(.9,.5,1.)),head=(0.,(.9,.6,.12)),lean=(.05,(.9,.6,.14)),arm=((40,-20),(1.,.5,(90,-120)),(4.,.4,(60,-60))),gaze=(1,-.6),bl=(1.4,3.6,6.)));label(c,'CLUES IN A MYSTERY',860,110,t-.4 if T<b else -1,72);label(c,'SOME START WITH SOMETHING REAL',860,110,T-b,68,bg=YE)
@shot(v(4)-.2)
def original(c,t,T):
    c.drawPaint(pt('4A3A4E'));[(rect(c,60+i*380,60,340,860,'6B4E3E'),[rect(c,60+i*380,150+j*150,340,16,'8A6750') for j in range(6)],[rr(c,76+i*380+q*52,60+j*150+(q*7+j*5+i)%16,42,88-(q*7+j*5+i)%16,4,pt(('B5483E','4C7A5E','C9973E','4A5A8A','E8DCC0','8A5A7A')[(q+j+i)%6])) for j in range(6) for q in range(6)]) for i in range(5)];rect(c,-20,920,1960,300,'33283C');k=back((t-.5)/.5);u=sm((t-.5)/.7);board(c,1180,570,620,760,back((t-.3)/.35));c.save();c.translate(1180,lerp(640,570,u));__import__('readable').parch(c,0,0,1.0*max(.01,k),1,-3,[('Newspapers from 1835',46),('Photos of Mars, 1976',46),('Tests on a skull, 1953',46),('Reports from 1869',46),('Moon rocks, 1969–1972',46)],t-.9);c.restore();ex(c,('or',1),t,500,g=1040,s=1.7,pose=P(curious=(0.,(.5,.4,1.)),lean=(.05,(.6,.6,.18)),head=.08,arm=((40,-20),(.5,.5,(92,-110))),gaze=(1,-.4),bl=(1.5,)));label(c,'THE ORIGINAL RECORDS',820,110,t-.5,74,bg=YE)
@shot(v(5)-.2)
def tenclaims(c,t,T):
    dots(c,'1E7F8C','27909C',t);b=wd(5,'what research')-.1
    for i in range(10):
        k=back((t-.12*i)/.3);x=190+(i%5)*190;y=390+(i//5)*300
        if k>0:c.save();c.translate(x,y);c.scale(k,k);rr(c,-78,-110,156,220,18,pt('FFFFFF'));rr(c,-78,-110,156,60,18,pt(CLM));rect(c,-78,-70,156,20,CLM);text(c,'?',0,-66,52,'FFFFFF');text(c,str(10-i),0,60,110,NV);q=back((T-b-1.2-.1*i)/.3);q>0 and (c.save(),c.scale(q,q),c.drawLine(74,108,96,132,ln(NV,13)),c.drawCircle(62,96,28,pt(NV)),c.drawCircle(62,96,20,pt('BFE6F5')),c.restore());c.restore()
    k=back((T-b)/.4);__import__('readable').rep(c,1450,560,1.05,T-b,k,'THE RECORDS',[('NASA',60),('NOAA',60),('CIA',60),('Library of Congress',54),('Natural History Museum',54),('University of Otago',54)]);label(c,'TEN CLAIMS',570,170,t-.4,76,bg=YE);badge(c,'claim',t-.8);T>b+.6 and (c.save(),c.translate(1190,0),badge(c,'ev',T-b-.6),c.restore())
@shot(v(6)-.2)
def bins(c,t,T):
    a=v(7)-.1;b=v(8)-.1;dots(c,'F2D9A8','EACF9A',t)
    for i,(x,h,s,q) in enumerate(((500,CLM,'DELIBERATE HOAX',t-.1),(1240,EVD,'REAL OBSERVATION',T-a))):
        k=back(q/.35)
        if k<=0:continue
        c.save();c.translate(x,640);c.scale(k,k)
        for j in range(3):
            u=((t*.45+j*.33+i*.2)%1);y=-372+332*u*u;u<.92 and (c.saveLayerAlpha(None,int(255*min(1,u*5))),c.translate(30*sin(j*2),y),c.rotate(12*sin(t*2+j)),rr(c,-50,-64,100,128,8,pt('FFFDF6')),[rr(c,-34,-44+p*22,68-(p%2)*20,9,4,pt('B9BFCC')) for p in range(4)],c.restore())
        fill(c,poly([(-230,-60),(230,-60),(190,230),(-190,230)]),h,12,.22);rect(c,-246,-84,492,40,dk(h,.2))
        if i==0:c.drawPath(ell(0,90,92,62),pt('FFFFFF'));[c.drawPath(ell(d*38,78,20,14),pt(NV)) for d in(-1,1)];c.drawPath(poly(spline([(-40,112),(0,130),(40,112)],10),False),ln(NV,8))
        else:c.drawPath(smooth([(-100,90),(0,30),(100,90),(0,150)],50),pt('FFFFFF'));c.drawCircle(8*sin(t),90,34,pt('3E8FC9'));c.drawCircle(8*sin(t),90,16,pt(NV))
        c.restore();label(c,s,x,960,q-.15,62)
    if T>b:k=back((T-b)/.4);c.save();c.translate(1680,330);c.scale(k,k);c.drawCircle(0,0,150,pt(NV));c.save();c.clipPath(ell(0,0,140),skia.ClipOp.kIntersect,True);c.translate(-190,-200);c.scale(.34,.34);luna(c,t,300);c.restore();c.restore();label(c,'OUR FINAL EXAMPLE SHOWS WHY',800,120,T-b-.1,68,bg=YE);arrow(c,(1300,150),(1500,260),NV,sm((T-b-.4)/.5),12)
# ================================================================ 10 Earth's shape
card(ve(8)+.45,10)
@shot(v(9)-.2)
def beach(c,t,T):
    b=v(10)-.1;coast(c,t);c.drawPath(poly([(-20,1100),(-20,880),(700,905),(1300,960),(1960,1080),(1960,1100)]),pt('EBD6A6'));x=lerp(1500,1180,min(1,t/9));freighter(c,x,652,.34,t);man_(c,'be',t,430,985,1.35,VIS[0],pose=P(gaze=(1,-.1),arm=((40,-20),(1.,.5,(60,-150)),(3.4,.5,(40,-20))),bl=(1.6,4.4)))
    k=sm((t-1.)/1.2);k>0 and T<b and (c.drawLine(560,640,560+1300*k,640,ln('E0453A',8)));label(c,'FROM HERE IT LOOKS FLAT',800,140,t-.5 if T<b else -1,74)
    if T>b:
        q=back((T-b-.2)/.4);c.save();c.translate(880,400);c.scale(q,q);rr(c,-330,-170,660,300,60,pt('FFFFFF'));[c.drawCircle(-250-46*j,160+46*j,28-9*j,pt('FFFFFF')) for j in(0,1)];c.drawPath(ell(0,20,230,54),pt('8A5E3C'));c.drawPath(ell(0,0,230,50),pt('2B9BE0'));c.drawPath(ell(-60,-4,80,20),pt('6CCB6B'));c.drawPath(ell(90,10,60,14),pt('6CCB6B'));c.restore();label(c,'“SO THE WHOLE PLANET MUST BE FLAT”',800,130,T-b-.1,66);badge(c,'claim',T-b-.3,700)
@shot(v(11)-.2)
def scale_(c,t,T):
    b=v(12)-.1;u=sm((T-b)/3.4);R=lerp(330,9000,u**2.2);sky(c,[(0,'16204A'),(540,'233468'),(900,'34508C')]);stars(c,t,120);cy=lerp(625,700,u);curve_(c,960,cy-330*(1-u),R+16,'8CD6F2');curve_(c,960,cy-330*(1-u)+16,R,'2B9BE0');u<.55 and [c.drawPath(ell(960+x,cy-330*(1-u)+330+y,w,h),pt('6CCB6B',max(0,1-u*3))) for x,y,w,h in((-120,-60,110,70),(130,60,90,110),(20,-210,90,30))]
    [c.drawPath(ell(960+x+40*sin(t*.7+q),cy-330*(1-u)+330+y,w,13),pt('FFFFFF',.85*max(0,1-u*3))) for q,(x,y,w) in enumerate(((-150,40,80),(120,-110,70),(40,170,95)))]
    dot_man(c,960,cy-330*(1-u)+4,1.1+1.1*u,VIS[0]['jac'],t);pulse(c,960,cy-330*(1-u)-40,70+80*u,70+40*u,t-1.2);label(c,'THE PROBLEM IS THE SCALE',800,140,t-.3 if T<b else -1,74,bg=YE);label(c,'A SMALL PART LOOKS ALMOST LEVEL',800,140,T-b,72,bg=YE);u>.5 and arrow(c,(300,980),(1620,980),'FFFFFF',sm((u-.5)*2),10);label(c,'SEEN FROM NEAR',960,940,T-b-2.4,56)
@shot(v(13)-.2)
def bulge(c,t,T):
    b=v(14)-.1;dots(c,'14204A','1B2A5A',t);k=sm((T-wd(13,'slightly'))/1.);c.save();c.translate(860,590);c.scale(1+.13*k,1);globe(c,0,0,300,t*16);c.restore()
    if k>0:x=300*(1+.13*k)+36;c.drawPath(ell(860,590,300,300),ln('FFFFFF',5,.8*k));c.drawLine(860-x,960,860+x,960,ln(YE,10));[c.drawLine(860+d*x,935,860+d*x,985,ln(YE,10)) for d in(-1,1)]
    q=sm((T-wd(13,'from pole'))/.6);q>0 and (c.drawLine(360,290,360,890,ln(CY,10,q)),[c.drawLine(335,y,385,y,ln(CY,10,q)) for y in(290,890)])
    label(c,'SLIGHTLY WIDER AT THE EQUATOR',860,1010,T-wd(13,'slightly')-.4,56,bg=YE);label(c,'CLOSE TO A SPHERE',800,130,T-b,78);label(c,'BULGE DRAWN MUCH TOO LARGE',1530,560,T-wd(13,'slightly')-.8,44,bg='FFFFFF') if 0 else None;label(c,'BULGE DRAWN TOO LARGE',1560,300,T-wd(13,'slightly')-.9,50);badge(c,'ev',t-.3) if 0 else None;rr_=T-b-1.;rr_>0 and c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(700,250,1020,320),200,240*sm(rr_/.8)),ln('FF8FB0',10))
@shot(v(15)-.2)
def measure(c,t,T):
    b=v(16)-.1;c.drawPaint(pt('14204A'));stars(c,t,130);globe(c,860,570,290,t*9+20)
    if T<b+.3:
        for i in range(8):
            a=i*pi/4+t*.22;k=back((t-.3-.14*i)/.35);p=(860+cos(a)*480,570+sin(a)*390)
            if k>0:c.drawLine(p[0],p[1],860+cos(a)*294,570+sin(a)*294,ln(YE,5,.5+.4*sin(t*5+i)));sat(c,*p,.62*k,math.degrees(a)+90)
        badge(c,'ev',t-.6)
    else:k=back((T-b-.3)/.4);dot_man(c,860,284,1.5*k,VIS[0]['jac'],t);c.drawPath(poly([(866,150),(1180,60),(1180,250)]),pt('FFFFFF',.25*k));question(c,1290,200,190,(T-b-.7)/.4)
    label(c,'MEASURE THE WHOLE PLANET',800,105,t-.5 if T<b else -1,70,bg=YE);label(c,'ONE VIEW CAN’T SETTLE IT',800,985,T-b-.2,72,bg=YE)
@shot(v(17)-.2)
def patch(c,t,T):
    b=v(18)-.1;u=sm((T-b)/3.);dots(c,'BFE0E6','B0D6DE',t);z=lerp(3.4,1.,u);c.save();c.translate(780,590);c.scale(z,z);c.translate(0,300*(1-u)*.96);globe(c,0,0,310,18);c.save();c.translate(0,-304);rr(c,-17,-9,34,14,3,pt('E0453A'));c.restore();c.restore();pulse(c,780,590-9*z-310*u*1-(0 if u<1 else 0)+(8*z*(1-u)),70+30*(1-u),46,t-1.)
    label(c,'THIS SMALL PATCH OF GROUND',780,300,t-.7 if T<b else -1,64,bg=YE);label(c,'ZOOM OUT: MORE OF THE CURVE',800,130,T-b-.1,68,bg=YE);label(c,'ILLUSTRATION',1640,990,t-.4,46)
    if T>b:c.save();c.translate(1560,560);k=back((T-b-.6)/.4);c.scale(k,k);rr(c,-46,-300,92,600,46,pt('FFFFFF'));text(c,'+',0,-230,90,NV);text(c,'–',0,274,90,NV);c.drawLine(0,-190,0,190,ln('C9D2DA',12));c.drawCircle(0,lerp(-180,180,u),30,pt('E0453A'));c.restore()
@shot(v(19)-.2)
def desk(c,t,T):
    b=wd(19,'and the meas')+.25;c.drawPaint(pt('F0C9A0'));rect(c,-20,840,1960,30,'A8703E');rect(c,-20,868,1960,300,'8A5A32');c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(520,220,1040,740),-80,200),ln('C9973E',20));c.drawLine(780,730,780,820,ln('C9973E',22));c.drawPath(ell(780,836,150,24),pt('A87A2E'));globe(c,780,480,215,t*26);ex(c,('de',1),t,330,g=1050,s=1.55,pose=P(arm=((40,-20),(.4,.5,(90,-90)),(2.,.5,(40,-20))),gaze=(1,-.4),bl=(1.5,4.)));label(c,'A SCALE MODEL',800,130,t-.05 if T<b else -1,74);T>b and (board(c,1420,540,560,640,back((T-b)/.35)),__import__('readable').rep(c,1424,535,.8,T-b,back((T-b)/.4),'MEASURED BY NASA',[('Middle to equator:',52),('6,378 km',72,'2F6B57'),None,('Middle to pole:',52),('6,357 km',72,'2F6B57')]),label(c,'THE MEASUREMENTS ESTABLISH THE SHAPE',800,130,T-b,64,bg=YE),badge(c,'ev',T-b-.4,620))
# ================================================================ 9 Great Moon Hoax
card(ve(19)+.45,9)
def boy(c,t,x,y,s):
    man_(c,'boy',t,x,y,s,ped('6E7A8A','8A5636','F0BFA0'),pose=P(arm=(90,-150),bl=(1.2,3.8,6.)));sw=6*sin(t*5);paper(c,x+128*s,y-262*s+sw,.135*s,'SUN','',9,1,8+sw*.6)
@shot(v(20)-.2)
def news(c,t,T):
    york(c,t);[dot_man(c,960+230*i+16*t*(1 if i%2 else -1),862+8*i,(47+8*i)*.0287,h,t,0,step=t*5+i) for i,h in enumerate(('4A5A7A','7A4A5A','5E6E4E','8A6A4A'))];boy(c,t,540,1010,1.4);label(c,'NEW YORK, 1835',800,120,t-.3 if T<wd(20,'series') else -1,78,bg=YE);label(c,'“DISCOVERIES” ON THE MOON',800,120,T-wd(20,'series'),70);badge(c,'claim',T-wd(20,'series')-.3)
@shot(v(21)-.2)
def hersch(c,t,T):
    b=v(22)-.1;f=.55*sm((T-b)/.4);sky(c,[(0,'141A3E'),(400,'26305E'),(760,'4A4A7A')]);stars(c,t,150);c.drawCircle(1450,300,130,pt('F2EAD0'));[c.drawCircle(1450+x,300+y,r,pt('D9CFAE')) for x,y,r in((-40,-30,26),(50,20,34),(-10,70,18))];wavy(c,860,'2E3A4E',10,.004,1.);scope2(c,516,548,300,26+2*sin(t*.9),1010,44);man_(c,'he',t,420,1010,1.4,ped('5A4A6A','C9B9A4'),pose=P(focus=.6,curious=(0.,(1.5,.5,1.)),gaze=(1,-.3),lean=.06,arm=(74,-86),bl=(1.6,4.)))
    k=back((t-1.6)/.4);T<b and k>0 and (c.save(),c.translate(1330,700),c.scale(k,k),rr(c,-250,-120,520,300,40,pt('FFFFFF')),clip_(c,-236,-106,492,272,30,lambda:(c.translate(-236,-120),c.scale(.26,.26),moonscape(c,t),batman_(c,800+260*sin(t*.8),480+60*sin(t*1.5),1.8,t),batman_(c,1250+200*sin(t*.7+2),660+50*sin(t*1.3),1.4,t+1))),c.restore())
    label(c,'CREDITED TO JOHN HERSCHEL',800,120,t-.4 if T<b else -1,70);T<b and badge(c,'claim',t-.7,1250);f>0 and (c.drawPaint(pt(NV,f)),stamp(c,'MADE UP',940,520,T-b-.1,210))
@shot(v(23)-.2)
def install(c,t,T):
    b=v(24)-.1;dots(c,'D9CDBB','CFC1AC',t)
    if T<b:guide(c,'lo',t,380,s=1.55,at=(.8,));board(c,1150,560,640,760,back(t/.35));__import__('readable').rep(c,1154,552,.98,t,back(t/.4),'LIBRARY OF CONGRESS',[('“a series of articles',56),('now known as the',56),('Great Moon Hoax”',56,None,'FFE27A','Great Moon Hoax”',1.6),None,('Folklife Today blog, 2014',38,'6B5C50')]);label(c,'A FAMOUS NEWSPAPER HOAX',800,120,t-.5,72,bg=YE);badge(c,'ev',t-.7,560)
    else:
        for i in range(5):a=T-b-.55*i;paper(c,270+345*i,600,.52,'THE SUN','PART %d'%(i+1),a,back(a/.35),(-3,2,-2,3,-1)[i],pic=(lambda c,i=i:(c.translate(-240,-150),c.scale(.26,.26),moonscape(c,t,.6),batman_(c,500+200*i,560,2.2,t) if i>1 else None)))
        label(c,'DAY AFTER DAY, NEW DETAILS',800,170,T-b-.3,70,bg=YE)
@shot(v(25)-.2)
def notproof(c,t,T):
    b=wd(25,"doesn't")-.1;dots(c,'2B3A66','33447A',t);__import__('readable').news(c,480,520,.98,'THE SUN','1835',[('A NEW',72),('DISCOVERY!',72),None,('There is life',48),('on the Moon,',48),('says this paper.',48)],t-.3,back(t/.4),-3);label(c,'DRAWN EXAMPLE',1700,1010,t-.4,40);k=back((T-b)/.4);k>0 and (c.save(),c.translate(1330,540),c.scale(k,k),c.drawCircle(0,0,300,pt('FFFFFF')),c.drawCircle(0,0,284,pt('C9CDD8')),[c.drawCircle(x,y,r,pt('AAB0BF')) for x,y,r in((-90,-90,60),(110,-30,80),(-60,110,70),(90,150,40),(-190,30,30),(30,-190,34))],c.restore());c.save();u=T-b;x=1330+90*sin(u*1.5);y=540+50*cos(u*1.2);u>.5 and (lens(c,x,y,110,lambda c:(c.drawPaint(pt('C9CDD8')),c.drawCircle(x-40,y+20,50,pt('AAB0BF'))),1,NV,True));c.restore();label(c,'IN THE PAPER',480,980,t-.5,64);label(c,'ON THE MOON: NOTHING',1330,920,T-b-.6,64,bg=YE)
@shot(v(26)-.2)
def chain(c,t,T):
    dots(c,'F0C9A8','E8BD9A',t);A=[(290,v(26)-.15),(900,v(28)),(1450,wd(28,'describing')+1.6)];b=v(29)-.1;label(c,'HOW THE CLAIM TRAVELS',800,120,t-.2 if T<b else -1,74)
    for i,(x,a) in enumerate(A):
        q=T-a;k=back(q/.35)
        if k<=0:continue
        if i:arrow(c,(A[i-1][0]+(330 if i==1 else 200),560),(x-160,560),NV,sm((q)/.5),14)
        c.save();c.translate(x,0);c.scale(k,1);c.restore()
        if i==0:scope2(c,x+72,434,124,24,840,20);man_(c,'c0',t,x-30,840,1.25,ped('5A4A6A','C9B9A4'),pose=P(gaze=(1,-.3),arm=(74,-86),bl=(2.,5.)))
        if i==1:man_(c,'c1',t,x,840,1.25,OLD[1],pose=P(gaze=(1,.4),arm=(70,-40),bl=(1.4,4.6)));rr(c,x+82,488+2*sin(t*8),62,84,6,pt('FFFDF6'));[rr(c,x+90,500+i_*16,46*min(1,max(0,q-.4*i_)),6,3,pt('8A92A8')) for i_ in range(4)]
        if i==2:man_(c,'c2',t,x,840,1.25,OLD[2],pose=P(gaze=(1,.2),arm=(74,-70),bl=(1.1,3.9)));paper(c,x+118,560,.17,'SUN','',9,1,6)
        label(c,('OBSERVER?','WRITER','READER')[i],x,920,q-.2,58)
        u=T-b-.4-.5*i
        if u>0:lens(c,x+(-34 if i==0 else 0),244+4*sin(t*2+i),58,lambda c,x=x:(c.drawPaint(pt('FFFDF6')),text(c,'?',x+(-34 if x==A[0][0] else 0),280,100,CLM)),back(u/.35),NV,True)
    label(c,'ASK AT EVERY STEP: IS THERE A RECORD?',800,120,T-b,64,bg=YE)
# ================================================================ 8 Loch Ness
card(ve(29)+.45,8)
@shot(v(30)-.2)
def shape(c,t,T):
    loch(c,t,.35,30*t);humps(c,1190+18*t,815,1.05,t,a=sm((t-.8)/1.2));c.drawPath(poly([(-20,1100),(-20,980),(760,955),(1000,1100)]),pt('3E4A3A'));[man_(c,'lw%d'%i,t,190+350*i,1000,1.2,(VIS[1],VIS[2])[i],pose=P(curious=(1.,(2.6+.4*i,.4,0.)),fear=(0.,(2.6+.4*i,.4,.7)),lean=(.12,(2.6+.4*i,.4,-.06)),gaze=(1,-.1),arm=((40,-20),(1.6+.5*i,.4,(96,-90))),bl=(1.,3.4))) for i in(0,1)];label(c,'REPORTS OF A STRANGE CREATURE',800,130,t-.4,70);label(c,'ILLUSTRATION OF REPORTS',1600,905,t-.8,44);badge(c,'claim',t-.7,y=1000) if 0 else (c.save(),c.translate(1080,0),badge(c,'claim',t-.7),c.restore())
@shot(v(31)-.2)
def team(c,t,T):
    b=wd(31,'environmental')-.1;loch(c,t,0,200+20*t);rboat(c,lerp(380,980,min(1,t/7)),880,1.25,t);label(c,'2019: UNIVERSITY OF OTAGO',800,130,t-.3 if T<b else -1,72,bg=YE);label(c,'ENVIRONMENTAL DNA IN THE LAKE',800,130,T-b,68);badge(c,'ev',T-b-.3)
@shot(v(32)-.2)
def sample(c,t,T):
    b=wd(32,'and compared')-.1
    if T<b:
        under(c,t);u=min(1,t/2.6);y=lerp(120,640,sm(min(1,t/1.5)));y=y if t<1.8 else lerp(640,420,sm((t-1.8)/1.4));x=820;c.drawLine(x,-20,x,y-140,ln('E8DCC0',6));bottle(c,x,y,1.5,1,dots_=int(14*sm((t-1.2)/1.)),t=t);[c.drawCircle(300+(i*173)%1400,300+(i*97)%560+10*sin(t+i),6,pt(('FFCD40','F28AB0','9BE08A')[i%3],.8)) for i in range(34)];label(c,'WATER SAMPLES',800,130,t-.3,76,bg=YE)
    else:
        lab(c,t);u=T-b;rr(c,300,290,1200,470,30,pt('FFFFFF'));R_=['FFCD40','9BE08A','F28AB0','8E9BF0','FFCD40','F28AB0','8E9BF0','9BE08A'];dna(c,900,390,1040,t*2,n=18,rows=R_);dna(c,900,640,1040,t*2,n=18,rows=R_ if u>1.6 else R_[::-1]);x=380+(u*420)%1040;rr(c,x-60,310,120,430,16,ln('E0453A',8));label(c,'FROM THE LAKE',1240,250,u-.2,48);label(c,'REFERENCE DATABASE',520,810,u-.5,48);u>1.7 and (c.drawCircle(1420,515,60*back((u-1.7)/.3),pt(EVD)),check(c,1420,515,30,(u-1.8)/.3,'FFFFFF'));label(c,'COMPARE THE DNA',800,130,u-.1,76,bg=YE)
@shot(v(33)-.2)
def eels(c,t,T):
    b=wd(33,'and no evidence')-.1;under(c,t)
    for i in range(5):
        k=min(1,max(0,(t-.12*i)/.5));P_=np.stack([np.linspace(0,1,40)*330,34*np.sin(np.linspace(0,7,40)-t*3.4+i*1.3)],1)+[(-500+t*(130+14*i)+i*410)%2500-420,(262,730,800,870,940)[i]];an.eel(c,P_,.55+.08*(i%3),t,op=1.)
    label(c,'PLENTY OF EEL DNA',800,130,t-.3 if T<b else -1,76,bg=YE);T>b and (humps_ghost(c,960,600,T-b),label(c,'NO EVIDENCE OF THE MONSTER IN THE DATA',800,130,T-b,62,bg=YE));badge(c,'ev',t-.5)
def humps_ghost(c,x,y,u):
    q=skia.DashPathEffect.Make([22,16],0);p=ln('FFFFFF',8,.9*sm(u/.5));p.setPathEffect(q);[c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-90+i*190,y-90,x+90+i*190,y+90),180,180),p) for i in range(3)];c.drawPath(poly(spline([(x-130,y),(x-190,y-150),(x-160,y-240),(x-230,y-250)],14),False),p)
@shot(v(34)-.2)
def limits(c,t,T):
    a=v(35)-.1;b=v(36)-.1;under(c,t);label(c,'WHAT THE STUDY CAN’T SAY',800,120,t-.1,72,bg=YE)
    for i,(x,q,s) in enumerate(((330,t-.1,'HOW BIG AN EEL IS'),(910,T-a,'WHAT EACH WITNESS SAW'),(1500,T-b,'THAT IT CAUGHT EVERY ANIMAL'))):
        k=back(q/.35)
        if k<=0:continue
        panel(c,x,520,500,480,k)
        if k>.6:
            def d(i=i,x=x):
                if i==0:P_=np.stack([np.linspace(0,1,40)*300,24*np.sin(np.linspace(0,6,40)-t*3)],1)+[x-150,470];an.eel(c,P_,.6,t);c.drawLine(x-190,620,x+190,620,ln(NV,9));[c.drawLine(x-190+q_*76,595,x-190+q_*76,620,ln(NV,7)) for q_ in range(6)];question(c,x+10,690,120,1)
                if i==1:rect(c,x-300,540,600,300,'33505E');humps(c,x-10,545,.75,t);question(c,x+150,420,130,1)
                if i==2:rect(c,x-300,250,600,600,'5E9AA8');[c.drawPath(smooth([(x+u+30,y),(x+u,y-14),(x+u-34,y-3),(x+u-56,y-18),(x+u-56,y+18),(x+u-34,y+3),(x+u,y+14)],26),pt(h)) for u,y,h in((-110+20*sin(t),380,'F2B26A'),(90+16*sin(t+1),450,'F28AB0'),(-60+18*sin(t+2),650,'9BE08A'))];bottle(c,x+40,600,.8,1,t=t);question(c,x-150,540,110,1)
            clip_(c,x-236,284,472,472,24,d)
        label(c,s,x,830+ (0),q-.2,46)
@shot(v(37)-.2)
def traces(c,t,T):
    under(c,t);L_=[(420,440,'F2B26A',0),(1000,620,'F28AB0',1),(1420,400,'9BE08A',2)]
    for x0,y,h,i in L_:
        x=x0+60*sin(t*.8+i*2);c.save();c.translate(x,y);c.scale(1.7,1.7);fill(c,smooth([(80,0),(30,-34),(-40,-24),(-74,-4),(-110,-32),(-110,32),(-74,4),(-40,24),(30,34)],50),h,6,.2);c.drawCircle(50,-6,6,pt(NV));c.restore()
        for j in range(9):u=(t*.35+j/9+i*.2)%1;c.drawCircle(x-190-150*u,y+40*sin(j*2.1)+60*u,8*(1-.5*u),pt(h,1-u))
    P_=np.stack([np.linspace(0,1,40)*420,36*np.sin(np.linspace(0,7,40)-t*3)],1)+[500+t*26,830];an.eel(c,P_,.8,t);[c.drawCircle(480+t*26-140*((t*.4+j/8)%1),830+30*sin(j*2.),7,pt('E88F45',1-((t*.4+j/8)%1))) for j in range(8)];label(c,'LIVING THINGS LEAVE TRACES',800,130,t-.5,74,bg=YE)
@shot(v(38)-.2)
def places(c,t,T):
    b=v(39)-.1;d=v(40)-.1;c.drawPaint(pt('86A86B'));[c.drawPath(ell((i*283)%1960,(i*197)%1100,120,60),pt('7A9C60')) for i in range(16)];L_=smooth([(170,900),(420,640),(800,480),(1180,330),(1560,170),(1700,230),(1500,420),(1120,600),(760,760),(420,960)],100);c.drawPath(L_,pt('3E6E84'));c.drawPath(L_,ln('CFE3E6',8));H_=[(420,800),(660,650),(900,560),(1160,430),(1420,310)]
    c.save();c.clipPath(L_,skia.ClipOp.kIntersect,True);[c.drawPath(poly(spline([(x,y),(x+45,y-9),(x+90,y)],8),False),ln('6E9CB0',6,.7)) for i in range(30) for x,y in [((i*331+t*34)%1700+120,190+(i*173)%800)]];c.restore()
    for i,(x,y) in enumerate(H_):
        k=back((t-.4-.35*i)/.35);k>0 and bottle(c,x,y+7*sin(t*1.7+i*1.1),.62,k,t=t+i,dots_=5);u=T-b-.15*i;u>0 and c.drawCircle(x,y,78,ln(YE,9,sm(u/.4)));u>.6 and T<d+99 and clock(c,x+74,y-74,36,3+i*2+0*t,back((u-.6)/.3))
    label(c,'SAMPLES FROM SEVERAL PLACES',700,120,t-.2 if T<b else -1,68,bg=YE);label(c,'EACH ONE: ONE PLACE, ONE MOMENT',720,120,T-b if T<d else -1,66,bg=YE)
    if T>d:c.drawPath(L_,pt('1A2440',.25*sm((T-d)/.5)));label(c,'WHAT CAN THE RESULT RULE OUT?',720,120,T-d,68,bg=YE);guide(c,'pl',t,1500,g=1070,s=1.35,f=-1,at=(8.6,))
    label(c,'SKETCH, NOT TO SCALE',270,260,t-.3,40)
