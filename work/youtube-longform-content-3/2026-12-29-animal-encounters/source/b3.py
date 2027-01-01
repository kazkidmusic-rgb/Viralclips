from h16 import *
import ending
# ================================================================ 3 Hvaldimir
card(ve(69)+.95,3)
def boatmen(c,t,x=620,y=760,s=.80,a=None,aw=0.):
    """two fishermen in an open boat of about 6 m; people first, then the hull in front of them"""
    b=4*sin(t*1.1);c.save();c.translate(0,b);ax=a or((50,-50),);pp(c,('fm1',a is None),t,x-150,y-10,s*1.28,FISH3[0],1,curious=.6,awe=aw,shade=False,arm=ax,gaze=(1,.5));pp(c,('fm2',a is None),t,x+110,y-10,s*1.28,FISH3[1],1,curious=.7,awe=aw,shade=False,arm=((60,-30),(1.4,.6,(100,-70))),gaze=(1,.6),lean=.10);c.restore();fboat(c,x,y,s,t)
def surfb(c,x,y,s,t,harn=0.,f=1,r=0.,up=.42,mouth=0.):
    """the beluga at the surface: what is under water shines through"""
    b=6*sin(t*1.3);beluga(c,x,y+b,s,t,f,r,harn);c.save();c.clipRect(skia.Rect.MakeLTRB(-20,y+b-46*CM*s*up+20*s,1940,1100));wtint(c);c.restore();c.drawPath(ell(x-10*s,y+b-46*CM*s*up+20*s,430*s,9),ln('F2F8FA',5,.7))
def wtint(c):c.drawPaint(pt('4E7486',.52))
@shot(v(70)-.2)
def visit3(c,t,T):
    b=wd(70,'had a visitor')-.1;fjord(c,t);boatmen(c,t);k=sm((T-b)/1.2)
    if k>0:c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,1920,850));beluga(c,1480-60*k,850+90*(1-k)+5*sin(t*1.3),1.0,t,-1,harn=1.);c.restore();[c.drawPath(ell(1420,853+7*i,(430+60*i)*k,8),ln('F2F8FA',5,.6-.18*i)) for i in range(3)]
    T_(c,'NORTHERN NORWAY · APRIL 2019',t+1,70);rl(c)
@shot(v(71)-.2)
def beluga3(c,t,T):
    fjord(c,t);boatmen(c,t);x=lerp(1560,1400,sm(t/2.6));surfb(c,x,860,1.0,t,1. ,-1);T_(c,'A WHITE BELUGA',t-.15,84,bg=YE);label(c,'MORE THAN 4 METERS LONG',1390,1000,t-1.4,48) if 0 else label(c,'MORE THAN 4 METERS LONG',1390,1010,t-.9,46);rl(c,300)
@shot(v(72)-.2)
def wear3(c,t,T):sea3(c,t);beluga(c,880+20*sin(t*.5),620+10*sin(t*.9),1.55,t,1,harn=1.);T_(c,'IT IS WEARING SOMETHING',t-.15,78,bg=YE);rl(c)
def sea3(c,t):
    sky(c,[(0,'6E9AAE'),(200,'5A889E'),(460,'48748C'),(740,'3A6078')]);rays(c,t,420,.10);specks(c,(0,0),t,60,8,.35)
@shot(v(73)-.2)
def harn3(c,t,T):
    b=wd(73,'and it looked')-.1;sea3(c,t+3);beluga(c,840+16*sin(t*.5),640+8*sin(t*.9),2.5,t,1,harn=1.);k=sm((T-b)/.5);X,Y=840+16*sin(t*.5)+72*CM*2.5,640+8*sin(t*.9)-13*CM*2.5;k>0 and c.drawCircle(X,Y,104,ln_(YE,9,(20,16),k));label(c,'IT LOOKED LIKE A CAMERA MOUNT',X-60,Y-190,T-b-.3,50);T_(c,'A HARNESS AROUND ITS BODY',t-.15,74,bg=YE);rl(c)
@shot(v(74)-.2)
def buckle3(c,t,T):
    sea3(c,t+7);G(c,0,6*sin(t*.9),1.);buckle(c,960,560,1.35,t);c.restore();T_(c,'THE WORDS ON THE BUCKLE',t-.15,76);label(c,'OUR ILLUSTRATION · ENLARGED',960,900,9.,44)
@shot(v(75)-.2)
def who3(c,t,T):
    b=wd(75,'and who')-.1;fjord(c,t+9,.4);surfb(c,980,800,1.15,t,1.);T_(c,'WHERE DID IT COME FROM?',t+1 if T<b+.5 else -1,78);T_(c,'AND WHO PUT THAT ON?',T-b-.5,78,bg=YE);question(c,960,470,220,back((t-.3)/.4));rl(c)
@shot(v(76)-.2)
def spy3(c,t,T):
    b=wd(76,'but that')-.1;c.drawPaint(pt('5E6E80'));[rect(c,-20,i*150,1960,6,'56667A') for i in range(8)]
    for i,(x,y,r) in enumerate(((560,590,-4),(1330,600,4),(940,580,-1))):
        k=back((t-.1-.35*i)/.3)
        if k>0:
            G(c,x+3*sin(t*1.2+i),y,k,r+.5*sin(t*1.4+i*2));rect(c,-268,-338,560,740,NV,.2);rect(c,-280,-350,560,740,'F3E9D2');text(c,('DAILY NEWS','THE MORNING','WORLD TODAY')[i],0,-268,62,'3A3030');rect(c,-250,-244,500,5,'3A3030');text(c,'A SPY WHALE?',0,-160,84,'3A3030');rect(c,-240,-120,480,230,'8FB0C0');c.save();c.clipRect(skia.Rect.MakeXYWH(-240,-120,480,230));beluga(c,0,14,.48,t,1);c.restore();[rect(c,-240+q*250,140+j*32,230,12,'B5AA98') for q in(0,1) for j in range(7)];c.restore()
    k=back((T-b)/.35)
    if k>0:G(c,940,720,k,-5);rr(c,-370,-78,740,150,16,pt('FFFFFF'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-370,-78,740,150),16,16),ln(RD,10));text(c,'NEVER PROVEN',0,34,104,RD);c.restore()
    T_(c,'“SPY WHALE”' if 0 else 'THE PRESS CALLS IT A SPY WHALE',t-.15,68);label(c,'NEWSPAPERS DRAWN BY US',1640,1022,9.,38)
@shot(v(77)-.2)
def name3(c,t,T):
    a,b=wd(77,'mixing')-.1,wd(77,'with Vladimir')-.1;sea3(c,t+12);beluga(c,960+16*sin(t*.5),820+8*sin(t*.9),1.15,t,1,harn=1.)
    for x,s,n,q in((520,'HVAL','NORWEGIAN FOR WHALE',a),(1340,'VLADIMIR',"PUTIN'S FIRST NAME",b)):
        k=back((T-q)/.35);k>0 and (G(c,x,420,k),rr(c,-300,-100,600,200,26,pt('FFFFFF')),text(c,s,0,12,110,NV),text(c,n,0,68,42,'4A5678'),c.restore())
    text(c,'+',930,450,130,YE,sm((T-b)/.3));T_(c,'HVALDIMIR',t-.15,92,bg=YE);rl(c)
@shot(v(78)-.2)
def coast3(c,t,T):
    b=wd(78,'and he even')-.1;u=T-b
    if u<0:
        m=Mp(13.5,66.2,46.,960,560);norway(c,m);P_=[(23.6,70.75),(22.4,70.2),(19.,69.2),(15.6,68.1),(12.6,66.4),(10.6,64.4),(7.4,63.0),(5.0,60.6),(5.6,58.7),(9.,58.1)]
        for i,p in enumerate(P_):k=back((t-.5-.28*i)/.3);k>0 and (c.drawCircle(*m(*p),15*k,pt(NV)),c.drawCircle(*m(*p),10*k,pt(YE)))
        label(c,'NORWAY',*m(12.4,62.4),9.,54);label(c,'SCHEMATIC · DOTS ARE NOT EXACT PLACES',1370,1010,9.,38);T_(c,'YEARS ALONG THE COAST',t-.15,78,bg=YE)
    else:
        fjord(c,t+20);[rect(c,q,820,26,330,'6E4E38') for q in(80,330,580)];rect(c,-20,800,760,34,'8A6446');pp(c,'hs1',t,470,802,1.24,MN[1],1,smile=.6,shade=True,arm=((50,-40),(b-T+t+.3,.5,(108,-140)),(b-T+t+1.5,.5,(108,-100)),(b-T+t+2.4,.5,(108,-140))),gaze=(1,.4));beluga_up(c,1180,860,t);T_(c,'HE RESPONDS TO HAND SIGNALS',u,72,bg=YE);rl(c)
def beluga_up(c,x,y,t):c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,1920,y));c.translate(x,y+130+8*sin(t*1.4));c.rotate(-58);beluga(c,-20,0,1.05,t,1,harn=0.,r=0.);c.restore();[c.drawPath(ell(x+20,y+4+8*i,170+50*i,10),ln('F2F8FA',5,.65-.2*i)) for i in range(3)]
def farboat(c,x,y,t):
    """a small fishing boat far away, with its lamp on"""
    G(c,x,y+4*sin(t*1.2),1.,1.2*sin(t*.9));fill(c,poly([(-120,-26),(110,-26),(84,26),(-130,26),(-150,-34)]),'4A4660',5,.2);rect(c,10,-86,62,60,'8A8CA4');rect(c,20,-74,18,20,'FFE0A0');rect(c,44,-74,18,20,'FFE0A0');c.drawLine(-40,-26,-40,-120,ln('5A5670',5));c.drawCircle(-40,-122,6,pt('FFE9B0'));glow(c,-40,-122,60,'FFE9B0',.35);c.restore();[c.drawPath(ell(x-10+20*i,y+30+9*i,150+20*i,4),ln('8A90AC',4,.6-.2*i)) for i in range(2)]
@shot(v(79)-.2)
def sea79(c,t,T):
    b=wd(79,'and Norwegian')-.1;fjord(c,t+30,.8);gulls(c,t+1,3,330,'C9CFDC');farboat(c,lerp(1480,1130,t/9.),716,t);T_(c,'FOUND DEAD IN 2024',t-.15 if T<b else -1,76);T_(c,'PROBABLE CAUSE: BACTERIAL INFECTION',T-b,62);rl(c)
@shot(v(80)-.2)
def table3(c,t,T):
    b=v(80)+2.3;room(c,t,'6E7C8E','66748A','4E4640',820,170);glow(c,960,520,620+20*sin(t*.8),'FFF3C8',.24+.03*sin(t*.8));table(c,330,1590,760,1070)
    with part(c,'harn') as c_:tharn(c_)
    with part(c,'tab') as q:q is not c and rect(q,330,748,1260,30,'FFFFFF')
    T_(c,'THE HARNESS WAS REAL',t-.15 if T<b else -1,78);T_(c,'WHO PUT IT THERE, AND WHY?',T-b,76,bg=YE);question(c,960,420,230,back((T-b)/.35));rl(c,1690,1022)
def tharn(c):
    G(c,960,700,1.);k='3A3E4A';[(c.drawPath(ell(q,-30+4*0,190,58),ln(k,24)),c.drawPath(ell(q,-30,190,58),ln('5A6070',5))) for q in(-210,210)];rect(c,-250,-6,500,34,k);rr(c,-66,-26,132,76,12,pt('A9B2BF'));rr(c,-46,-10,92,44,8,pt('4E5668'));rect(c,-6,-14,12,52,'DDE3EA');c.restore()
# ================================================================ 2 leopard seal
card(ve(80)+.95,2)
@shot(v(81)-.2)
def ant2(c,t,T):
    sky(c,[(0,'8FB4D0'),(230,'B5CEDF'),(450,'E0EAEE')]);[peak(c,x,600,w,h,k,.9,i+7) for i,(x,w,h,k) in enumerate(((300,800,280,'8A9BB8'),(980,1000,340,'7F92B2'),(1660,800,260,'8A9BB8')))];rect(c,-20,592,1960,560,'4E86A6');[c.drawPath(ell((i*283+t*12)%2050-60,650+(i*61)%380,80+20*(i%3),6),pt('A9D0E0',.55)) for i in range(24)];[fill(c,smooth([(x-w,y),(x-w*.8,y-h),(x,y-h*1.25),(x+w*.8,y-h*.9),(x+w,y),(x,y+16)],40),'F2F8FC',10,.16) for x,y,w,h in((330,760,170,60),(1560,720,210,70),(1500,960,260,60))]
    b=4*sin(t*1.2);c.save();c.translate(0,b);pp(c,'pn1',t,900,820,1.02,cl('D98A2E','2E3A5E','4A3226','E9B592',hk='knit',hat='3A4A5E',band='C9D2DA'),1,smile=.3,focus=.4,shade=False,arm=((60,-60),(1.6,.6,(70,-124))),hold=hk(lambda c:(rr(c,-14,-24,58,44,8,pt('23283E')),c.drawCircle(46,-2,17,pt('3E4660')),c.drawCircle(50,-2,10,pt('8FD0E0'))),1),gaze=(1,-.1));c.restore();G(c,960,850+b,1.);fill(c,smooth([(-400,-70),(300,-76),(440,-120),(400,30),(-380,40)],60),'4A5468',12,.2);c.drawPath(tube([(-396,-54),(300,-60),(430,-100)],[24,24,18],20),pt('6A7488'));c.restore()
    T_(c,'PAUL NICKLEN · ANTARCTICA',t+1,74);rl(c)
@shot(v(82)-.2)
def enter2(c,t,T):
    b=wd(82,'and he was')-.1;polar(c,t);lseal(c,lerp(1700,1260,sm(t/4.)),470,1.05,t,-1);camdiver(c,500,730,1.02,t,1);T_(c,'IN THE WATER WITH A BIG HUNTER',t-.15,68,bg=YE);rl(c)
@shot(v(83)-.2)
def mouth2(c,t,T):
    b=wd(83,'around his camera')-.1;polar(c,t,.4);k=sm(t/1.5);sealface(c,960+14*sin(t*.8),lerp(760,640,k),lerp(.55,1.16,k),t,sm((t-.9)/1.)*.9);viewf(c,t);T_(c,'SHE OPENS HER MOUTH',t+1 if T<b+.4 else -1,78);T_(c,'AROUND THE CAMERA, HE SAYS',T-b-.4,74,bg=YE);rl(c,1560,975)
@shot(v(84)-.2)
def back2(c,t,T):
    b=wd(84,'she started')-.1;polar(c,t);u=T-b
    if u<0:q=(t/(b-T+t))**1.5;lseal(c,lerp(900,2400,q),lerp(640,300,q),1.15,t,1,r=-14);T_(c,'THEN SHE LETS GO',t-.15,82)
    else:lseal(c,lerp(2350,1200,sm(u/2.6)),560,1.15,t,-1);swimpeng(c,lerp(1790,640,sm(u/2.6)),600+8*sin(t*2),1.15,t,0,-1);T_(c,'AND BRINGS HIM PENGUINS',u,80,bg=YE)
    camdiver(c,330,800,.92,t,1);rl(c)
@shot(v(85)-.2)
def alive2(c,t,T):polar(c,t+4);lseal(c,1480,620,1.9,t,-1);swimpeng(c,560-20*t,580+10*sin(t*2.),2.1,t,-4,-1);T_(c,'THE FIRST ONES WERE ALIVE',t-.15,74,bg=YE);rl(c)
@shot(v(86)-.2)
def dead2(c,t,T):polar(c,t+8,.6);lseal(c,1000+20*t,560,1.0,t,1);T_(c,'LATER ON, DEAD ONES',t-.15,74);rl(c)
@shot(v(87)-.2)
def days2(c,t,T):
    polar(c,t+12);lseal(c,1200-20*t,800,.9,t,-1);[(lambda k:k>0 and (G(c,510+i*300,430,k),rr(c,-110,-110,220,220,24,pt('FFFFFF')),rect(c,-110,-110,220,50,'2E6A8E'),text(c,'DAY',0,-72,42,'FFFFFF'),text(c,str(i+1),0,74,140,NV),c.restore()))(back((t-.2-.3*i)/.3)) for i in range(4)];T_(c,'FOUR DAYS OF DIVING',t-.15,80,bg=YE);rl(c)
@shot(v(88)-.2)
def feed2(c,t,T):polar(c,t+16);lseal(c,1290,520,1.0,t,-1);camdiver(c,480,720,1.05,t,1);T_(c,'HIS IDEA: SHE WAS FEEDING HIM',t-.15,70,bg=YE);rl(c)
@shot(v(89)-.2)
def guess2(c,t,T):polar(c,t+20);lseal(c,1100-46*t,650,1.2,t,-1);question(c,1000,400,220,back((t-.4)/.4));T_(c,"WHY? STILL ANYONE'S GUESS",t-.15,76,bg=YE);rl(c)
# ================================================================ 1 raccoon: the same tower and ledges as in the opening
card(ve(89)+.95,1)
from b1 import climb,towrac
def rac_(c,*a,**k):
    with part(c,'rac') as q:racfront(q,*a,**k)
def fl_(c,Y,qs,x=1330):
    for q in qs:y=Y(q*ST_+1.)-26;64<y<1040 and label(c,str(q),x,y,9.,50)
FN_='FLOOR NUMBERS ADDED BY US'
@shot(v(90)-.2)
def back1(c,t,T):h,ph,mv=climb(t,.3,14,1,.6,1.8);towrac(c,t,14.55*ST_+1,165,h,ph,mv,x=930,n=.12);T_(c,'BACK TO MINNESOTA',t-.15,80,bg=YE);rl(c)
@shot(v(91)-.2)
def monday1(c,t,T):
    b=wd(91,'when people')-.1;u=T-b;room_(c,t);c.save();c.clipRect(skia.Rect.MakeLTRB(1000,170,1740,850));c.translate(1370-1180*.86,660-470*.86-30);c.scale(.86,.86);niche(c,t,1180,470,1.);racfront(c,1180,470,1.28,t,look=.7*sin(t*.8));streettree(c,1540,960,t);c.restore();c.drawRect(skia.Rect.MakeLTRB(1000,170,1740,850),ln('F4EBD6',24));c.drawLine(1370,170,1370,850,ln('F4EBD6',10)) if 0 else None
    pp(c,'mo1',t,620,1030,1.42,MN[0],1,head=(0.,(1.4,.4,.05),(2.8,.4,-.04),(b-T+t,.4,-.08),(b-T+t+4.2,.4,.04)),curious=(.1,(b-T+t,.5,1.)),awe=(0.,(b-T+t+1.,.5,.6)),arm=((40,-20),(.7,.5,(60,-90)),(1.9,.5,(46,-30)),(b-T+t+.6,.6,(112,-116)),(b-T+t+1.6,.35,(98,-104)),(b-T+t+2.,.35,(114,-120)),(b-T+t+3.,.6,(60,-60)),(b-T+t+4.2,.5,(60,-140)),(b-T+t+5.4,.5,(52,-60))),gaze=(1,-.3));T_(c,'ST. PAUL · MONDAY, JUNE 2018',t-.15 if u<0 else -1,72);T_(c,'AN ANIMAL IN THE WALL',u,80,bg=YE);rl(c,1690,1022)
def room_(c,t):room(c,t,'8FA3B8','869AB0','5A5468',880,160);rr(c,150,300,330,190,16,pt('2E3A5E'));text(c,'ON AIR',315,420,92,'FF8A7A');table(c,120,520,850,1070,'6E4E3E');G(c,300,838,1.);c.drawLine(0,0,30,-120,ln('3A4256',9));c.drawLine(30,-120,100,-160,ln('3A4256',9));rr(c,84,-196,44,70,20,pt('23283E'));c.restore()
@shot(v(92)-.2)
def expect1(c,t,T):niche(c,t,1250,370,.8);street(c,930,t);rac_(c,1250,370,1.0,t,look=sin(t*.9));pp(c,'ex1',t,740,1000,1.0,MN[0],1,curious=.6,gaze=(1,-1),head=-.08);dashp(c,[(1400,390),(1500,600),(1480,900)],sm((t-.5)/1.4),YE,11);T_(c,'IT WILL COME DOWN BY ITSELF',t-.15,72);rl(c)
@shot(v(93)-.2)
def still1(c,t,T):niche(c,t,1250,370,.8);street(c,930,t);rac_(c,1250,370,1.0,t,look=.8*sin(t*.7+2));T_(c,'TUESDAY: STILL THERE',t-.15,80,bg=YE);rl(c)
PA,PB=(390,952),(1000,505)
@shot(v(94)-.2)
def plank1(c,t,T):
    niche(c,t,1330,470,.58);street(c,930,t);racfront(c,1330,470,.74,t,look=-.9);L=6.1*M*.74          # 6.1 m at the size of the people here
    A=(348,952);R_=math.degrees(math.atan2(484-952,1206-348));an_=lambda q:lerp(-18,R_,sm((q-.5)/2.2));P_=lambda q,d:(A[0]+d*cos(math.radians(an_(q))),A[1]+d*sin(math.radians(an_(q))));B_=P_(t,L);X0=605
    def grip_(d):o=lambda q:((P_(q,d)[0]-X0)/.74-8,(P_(q,d)[1]+6-985)/.74+182);return (o(0),)+tuple((.5+.1*i,.1,o(.6+.1*i)) for i in range(22))
    pp(c,'pl2',t,190,985,.74,WORK[1],1,curious=.6,arm=((50,-40),(1.,.5,(84,-130)),(2.6,.5,(70,-140)),(3.7,.4,(56,-110)),(4.2,.4,(74,-150)),(5.4,.5,(50,-60)),(6.6,.5,(72,-140))),gaze=(1,-1),head=(0.,(3.,.4,-.08),(5.4,.4,.05),(6.6,.4,-.06)))
    with part(c,'plank') as k:plank(k,A,B_,11,'F0C98A')
    pass
    with part(c,'street') as k:k is not c and rect(k,-20,955,1960,40,'E6D3BA')
    with part(c,'man') as k:pp(k,'pl1',t,X0,985,.74,WORK[0],1,focus=.7,lean=(.12,(.8,1.6,.03)),arm=grip_(330)+((4.,.6,(44,-24)),(5.8,.5,(70,-150)),(7.,.5,(50,-60))),arm2=grip_(372)+((4.2,.6,(30,-20)),))
    label(c,'ABOUT 6 METERS',700,560,t-2.4,50);T_(c,'A PLANK, SO IT CAN WALK DOWN',t-.15,70,bg=YE);rl(c)
@shot(v(95)-.2)
def roof1(c,t,T):
    b=wd(95,'and from there')-.1;B=b-T+t;sky(c,[(0,'7F9CC8'),(260,'A9B4D0'),(520,'D9BFC0'),(760,'F0CDA8')]);m=70;clouds(c,t,34,190,'E6D3DC',.8,n=6,s0=130);cityb(c,t,420,440)
    c.save();c.translate(1000,0);c.save();c.clipRect(skia.Rect.MakeLTRB(0,-20,1000,1100));Y=tower(c,t,6.,150,.12,edge=960,wx=360,sky_=False);c.restore();c.restore();rect(c,-20,700,1500,500,'C9A78A');[c.drawLine(-20,752+i*52,1480,752+i*52,ln('B8967A',4)) for i in range(8)];rect(c,-20,676,1520,30,'E6D3BA');rect(c,-20,706,1520,10,'A88A70')
    u=T-b;k=sm((u+.5)/.7)
    if k<.5:x=lerp(470,1350,min(1,t/max(.5,B-.5)));c.save();c.translate(x+10,0);c.scale(1-1.3*k,1);c.translate(-x-10,0);raccoon(c,x,676,.80,t,1,wk=t*9. if u<-.5 else 0.);c.restore()
    else:racpiv(c,1360,676-max(0,u-.2)*105,.76,t,max(0,u)*8,k)
    T_(c,'IT GOES UP TO THE ROOF INSTEAD',t-.15 if T<b else -1,66);T_(c,'AND STARTS ON THE TOWER',T-b,76,bg=YE);rl(c,300)
def movecam(c,t,h,ph,mv,n,m=150,dn=False,rng=range(1,26)):
    Y=tower(c,t,h+.6,m,n,wx=930);y=Y(h);fl_(c,Y,rng);glow(c,930,y-40,190,'FFF3C8',.42);racpiv(c,930,y,m/217.,t,ph,float(mv),dn,.8*sin(t))
    label(c,FN_,420,1010,9.,38);label(c,'FLOOR %d'%int((h-1.)/ST_+.03),1010,1010,9.,52,bg=YE);return Y
@shot(v(96)-.2)
def up23(c,t,T):
    b=wd(96,'until')-.1;B=b-T+t+.9;q=min(1,t/B);h=lerp(18.6,23,sm(q)*.35+q*.65)*ST_+1.;movecam(c,t,h,t*11,1-sm((t-B)/.7),.18);T_(c,'FLOOR AFTER FLOOR',t-.15 if T<b+.7 else -1,82);T_(c,'A STOP AT THE 23RD FLOOR',T-b-.7,76,bg=YE);rl(c)
@shot(v(97)-.2)
def down17(c,t,T):
    a=.7;b=wd(97,'as far')-.1;B=max(b-T+t+1.6,2.);q=min(1,max(0,t-a)/(B-a));h=lerp(23,17,sm(q))*ST_+1.;movecam(c,t,h,t*10,sm((t-a+.6)/.6)*(1-sm((t-B)/.7)),.32,dn=True);T_(c,'THEN IT TURNS AROUND',t-.15 if T<b else -1,78);T_(c,'DOWN TO THE 17TH',T-b,82,bg=YE);rl(c)
@shot(v(98)-.2)
def again1(c,t,T):h=17*ST_+1.+max(0,t-.6)*2.6;movecam(c,t,h,t*11,sm(t/.6),.45);T_(c,'AND UP AGAIN',t-.15,88,bg=YE);rl(c)
@shot(v(99)-.2)
def roof99(c,t,T):
    b=wd(99,'where a trap')-.1;night1(c,t);q=min(1,t/3.6);trap(c,1330,880,1.9,1.,True,False);raccoon(c,lerp(300,900,q),880,1.55,t,1,wk=t*8. if q<1 else 0.,head=6*sin(t*2) if q==1 else 0.);trap(c,1330,880,1.9,1.,False,True);label(c,'CAT FOOD',1400,670,T-wd(99,'with cat')+.1,50);T_(c,'2:45 IN THE MORNING',t-.15 if T<b else -1,82);T_(c,'A TRAP WITH CAT FOOD',T-b,80,bg=YE);rl(c)
def night1(c,t):
    sky(c,[(0,'141B3C'),(260,'1C2650'),(520,'2A3568'),(720,'3A447A')]);[c.drawCircle((i*197)%1920,(i*113)%560,2+(i%3)*.6,pt('FFFFFF',.5+.3*sin(t*1.2+i))) for i in range(60)];[(rect(c,i*110-20,760-(i*53)%120,84,400,'232D56'),[rect(c,i*110-6+18*(j%3),780-(i*53)%120+24*(j//3),9,12,'FFD98A' if (i*3+j)%4 else '3A447A') for j in range(9)]) for i in range(18)];rect(c,-20,880,1960,300,'6E6A80');rect(c,-20,868,1960,14,'8E8AA0');rr(c,120,640,240,240,6,pt('5E5A72'));[rect(c,140,664+i*30,200,12,'4A465E') for i in range(6)]
@shot(v(100)-.2)
def worked1(c,t,T):night1(c,t+5);raccoon(c,1300,874,1.3,t,1,head=16+5*sin(t*4)) if 0 else None;trap(c,960,880,2.6,0.,True,False);raccoon(c,930,870,1.45,t,1,head=10+4*sin(t*3));trap(c,960,880,2.6,0.,False,True);T_(c,'THAT WORKED',t-.15,90,bg=YE);rl(c)
@shot(wd(101,'and it was')-.2)
def free1(c,t,T):
    sky(c,[(0,'9CC8E0'),(240,'C6E0E6'),(470,'F0EED8')]);clouds(c,t,8,110,n=4);[(c.drawCircle(40+i*150,560-18*(i%3),90,pt(('6E9A5E','7FA868','5E8C56')[i%3])),rect(c,30+i*150,600,20,70,'6E5644')) for i in range(14)];rect(c,-20,650,1960,500,'9CC27A');trap(c,300,930,1.7,1.) if 0 else None
    raccoon(c,lerp(560,1360,min(1,t/5.4)),930,1.6,t,1,wk=t*8.5);g=np.random.default_rng(4);[c.drawPath(poly(spline([(x,y),(x+6+4*sin(t*1.4+x*.01),y-24),(x+16+7*sin(t*1.4+x*.01),y-46)],6),False),ln(('6E9A4E','86B060')[i%2],6)) for i,(x,y) in enumerate(zip(g.uniform(0,1920,150),g.uniform(935,1080,150)))];T_(c,'SET FREE ON PRIVATE LAND',t-.15,74,bg=YE);rl(c)
@shot(v(102)-.2)
def top1(c,t,T):
    b=wd(102,'and in the end')-.1;u=T-b
    if u<0:niche(c,t,1250,370,.8);street(c,930,t);[pp(c,'tp%d'%i,t,x,1000+4*i,1.0,q,1,curious=.6,arm=((40,-20),(.4+.3*i,.5,(100,-150))),gaze=(1,-1),head=-.08) for i,(x,q) in enumerate(((380,MN[0]),(640,MN[1]),(900,WORK[0])))];racfront(c,1250,370,1.0,t,look=-.8);T_(c,'EVERYBODY TRIED TO HELP IT DOWN',t-.15,66)
    else:topof(c,t,u);T_(c,'IT HAD TO REACH THE TOP FIRST',u,68,bg=YE)
    rl(c)
def topof(c,t,u):
    """the last metres: the top of the same tower against the evening sky"""
    sky(c,[(0,'141B3C'),(260,'1C2650'),(520,'2A3568'),(720,'3A447A')]);[c.drawCircle((i*197)%1920,(i*113)%560,2+(i%3)*.6,pt('FFFFFF',.55+.35*sin(t*1.8+i*2.4))) for i in range(60)];clouds(c,t,30,150,'2E3A6E',.8,n=6,s0=150);c.save();c.clipRect(skia.Rect.MakeLTRB(-20,520,1600,1100));tower(c,t,22.7*ST_+1,200,.6,edge=1500,wx=930,sky_=False);c.restore();rect(c,-20,500,1550,30,'8E8698');rect(c,-20,530,1550,12,'5E586E');racfront(c,930,500,.95,t,look=.8*sin(t*.8))
# ================================================================ ending
@shot(v(103)-.2)
def shelf10(c,t,T):
    b=wd(103,'and most')-.1;d=v(104)-.1;tenshelf(c,t+.2);[tenmark(c,n,sm((T-d-.12*n)/.4)) for n in range(10)]
    T_(c,'MOST NEVER EXPLAINED THEMSELVES',t-.2 if T<d else -1,66,bg=YE);T_(c,"WHICH ONE SOUNDS LEAST REAL?",T-d,68,bg=YE)
@shot(ending.start(ve(105)+.9+.2+ending.JOIN))
def outro(c,t,T):ending.draw(c,t)
