from w import *
from b2 import walkers
import ending
# ================================================================ 3 Denali
card(ve(75)+.45,3)
def climber(c,k,t,x,gy,i,s=1.15,w=None,**q):return man_(c,k,t,x,gy,s,SUIT[i],w=w,hatless=False,**q)
@shot(v(76)-.2)
def dnotice(c,t,T):
    dena(c,t);f=ridge(c,960,760);b=wd(76,'noticed')-.1;X=climber(c,'d1',t,760,lambda x:f(x)+6,0,w=(0,150,0,4.),pose=P(gaze=((1,0),(b-T+t+.3,.3,(1,.8))),head=(0.,(b-T+t+.3,.5,.16)),arm=((40,-20),(b-T+t+.6,.5,(88,-50))),bl=(1.3,3.9)));Y=climber(c,'d2',t,420,lambda x:f(x)+6,1,w=(0,150,0,4.),pose=P(bl=(2.,5.)))
    c.drawPath(poly(spline([(Y+16,f(Y)-140),((X+Y)/2,f((X+Y)/2)-96),(X-8,f(X)-140)],16),False),ln('E0453A',7));q=sm((T-b-.4)/.6);q>0 and (c.save(),c.saveLayerAlpha(None,int(255*q)),bundled(c,1480,1010,.62,t),c.restore(),c.restore());pulse(c,1530,985,190,84,T-b-.8)
    label(c,'THOMAS LAEMMLE AND HIS PARTNER',760,120,t-.4 if T<b else -1,66);label(c,'SOMETHING OFF THEIR ROUTE',760,120,T-b-.1,72,bg=YE)
@shot(v(77)-.2)
def dhelp(c,t,T):
    dena(c,t);ridge(c,1000,960);bundled(c,860,1010,1.25,t);climber(c,'e1',t,690,1005,0,1.25,pose=P(crouch=.75,gaze=(1,.8),head=.2,arm=((60,10),(1.,.5,(86,20)),(2.6,.5,(60,10))),bl=(1.2,3.2)));climber(c,'e2',t,1440,1005,1,1.25,f=-1,pose=P(crouch=(0.,(.6,.7,.7)),gaze=(1,.8),head=.2,arm=((40,-20),(1.6,.5,(84,10))),bl=(1.6,)));label(c,'A CLIMBER WHO NEEDS URGENT HELP',760,120,T-wd(77,'they found'),68,bg=YE)
@shot(v(78)-.2)
def djoin(c,t,T):
    b=wd(78,'and park')-.1;dena(c,t);f=ridge(c,980,620);x0=1230;y=f(x0);[dot_man(c,x0-90+70*i,f(x0-90+70*i)+6,1.5,SUIT[i]['jac'],t) for i in(0,1)];c.save();c.translate(x0+110,f(x0+110)+4);c.scale(.34,.34);c.drawPath(smooth([(-30,-6),(60,-80),(320,-30),(60,8)],50),pt('B03A5E'));c.restore()
    for i in range(3):u=sm((T-wd(78,'Other')-.5*i)/3.);x=lerp(1960+90*i,1440+85*i,u);dot_man(c,x,f(x)+6,1.5,('8B5FC4','3E78B8','4C9A66')[i],t,0,step=t*7 if u<1 else 0)
    for i in range(3):
        u=max(0,T-b-.3*i);x=min(980-90*i,-60-90*i+190*u) if u<1.2 else min(980-90*i,168-90*i+150*(u-1.2));dot_man(c,x,f(x)+6,1.5,OR,t,0,step=t*7)
    label(c,'OTHER CLIMBERS JOIN IN',760,120,t-.4 if T<b else -1,70);label(c,'RANGERS WORK THEIR WAY UP',760,120,T-b,70,bg=YE)
@shot(v(79)-.2)
def dcond(c,t,T):
    dots(c,'2F62B4','3A6EC0',t);a=wd(79,'severe')-.1;b=wd(79,'possible')-.1
    for i,(q,s_,h) in enumerate(((a,'SEVERE HYPOTHERMIA','FF8FA3'),(b,'POSSIBLE ALTITUDE ILLNESS',YE))):
        k=back((T-q)/.4);x=500+920*i;panel(c,x,540,720,560,k)
        if k<=0:continue
        c.save();c.translate(x,540);c.scale(k,k)
        if i==0:z=sm((T-q-.4)/1.8);rr(c,-34,-210,68,350,34,pt('DDE6F2'));c.drawCircle(0,170,62,pt('DDE6F2'));g=lerp(-150,60,z);rr(c,-16,g,32,170-g,14,pt('3E8FC9'));c.drawCircle(0,170,44,pt('3E8FC9'));[c.drawLine(44,-160+j*56,76,-160+j*56,ln(NV,7)) for j in range(5)];arrow(c,(170,-120),(170,90),'3E8FC9',z,16)
        else:z=sm((T-q-.3)/1.6);c.drawPath(poly([(-290,200),(-40,-190),(60,-60),(130,-120),(300,200)]),pt('8FA6CE'));c.drawPath(poly([(-40,-190),(-110,-80),(-60,-100),(-20,-70),(30,-98)]),pt('FFFFFF'));[c.drawCircle(-250+(j*97)%500,190-((j*61+int(0))%440)-10*sin(t*1.6+j),lerp(9,9,z),pt(CY,.95*(1 if (j*61)%440<150 else .55 if (j*61)%440<290 else .2))) for j in range(34)];text(c,'LESS AIR',150,-190,54,NV)
        c.restore();label(c,s_,x,890,T-q-.2,58,bg=h)
    label(c,'WHAT THE REPORT DESCRIBES',780,130,t-.4,68)
@shot(v(80)-.2)
def dwind(c,t,T):
    k=sm(t/1.6);dena(c,t,k);f=ridge(c,960,800);[dot_man(c,560+130*i,f(560+130*i)+6,2.,(SUIT[i%3]['jac'],OR)[i%2],t) for i in range(5)];fog(c,t*4,620,.7*k,'E6ECF2',9,12,2.);blow(c,t,int(90*k),'FFFFFF',.8,1100);label(c,'WIND, CLOUD, THIN AIR' if 0 else 'WEATHER AND ELEVATION',760,130,t-.3,74,bg=YE)
@shot(v(81)-.2)
def dheli(c,t,T):
    dena(c,t);f=ridge(c,1000,900);[dot_man(c,300+120*i,f(300+120*i)+6,1.9,(SUIT[i%3]['jac'],OR)[i%2],t,1.*(t>3)) for i in range(4)];x=lerp(1120,2300,sm((t-2.4)/3.)) if t>2.4 else lerp(-300,1120,sm(t/1.8));y=lerp(700,300,sm((t-2.4)/2.)) if t>2.4 else lerp(300,700,sm(t/1.8));heli(c,x,y,1.2,t,band_='E0453A',tilt=8*sm((t-2.6)/.8));label(c,'FLOWN TO THE HOSPITAL',760,130,T-wd(81,'eventually')+.3,74,bg=YE)
@shot(v(82)-.2)
def dreport(c,t,T):
    dots(c,'BFD6EA','AFC9E0',t);guide(c,'dr',t,330,s=1.5,at=(1.2,));report(c,1060,600,1.05,t,back(t/.4),7,(5,6));pulse(c,1056,760,250,90,T-wd(82,"doesn't"));label(c,'FULL RECOVERY: NOT IN THE REPORT',780,130,T-wd(82,"doesn't"),66,bg=YE)
@shot(v(83)-.2)
def dmany(c,t,T):
    dena(c,t);ridge(c,1010,960);n=9;C=(960,560);c.drawCircle(960,560,350,pt(NV,.45));a0=t*.05
    for i in range(n):
        a=a0+2*pi*i/n-pi/2;q=sm((t-.5-.3*i)/.4);x,y=960+300*cos(a),560+300*sin(a)*.95
        if q>0:c.drawLine(960,560,lerp(960,x,q),lerp(560,y,q),ln('FFFFFF',6,.6));u=(t*.6+i*.23)%1;c.drawCircle(lerp(960,x,u*q),lerp(560,y,u*q),9,pt(YE));person_icon(c,x,y,1.15*q,(OR,'2E9E8C','E8A23E','8B5FC4')[i%4])
    c.drawCircle(960,560,74,pt('FFFFFF'));person_icon(c,960,560,1.2,'B03A5E');label(c,'MANY PEOPLE HAD TO COORDINATE',860,110,t-.6,66,bg=YE);label(c,'CONDITIONS WERE HARD FOR EVERYONE',860,1000,T-wd(83,'where each'),62)
@shot(v(84)-.2)
def dsum(c,t,T):
    dots(c,'BFD6EA','AFC9E0',t);guide(c,'ds',t,185,s=1.15,at=(1.1,4.6));panel(c,1050,570,1240,620,back(t/.4))
    for i,(s_,a) in enumerate((('OTHER CLIMBERS JOINED THE EFFORT',wd(84,'other')),('WEATHER AFFECTED THE RESPONSE',wd(85,'the weather')))):
        y=450+230*i;rr(c,510,y-54,108,108,20,ln(NV,9,sm((t-.2)/.3)));check(c,564,y,36,(T-a-.1)/.5);e=sm((T-a)/.4);e>0 and text(c,s_,670,y+26,68,NV,e,'l')
    label(c,'IN THE PARK’S SUMMARY',780,130,t-.4,70,bg=YE)
@shot(v(86)-.2)
def dteam(c,t,T):
    b=wd(86,'without')-.1;dena(c,t);ridge(c,1010,980);k=sm((T-b)/.5);climber(c,'t0',t,960,1000,0,1.45,pose=P(bl=(1.,3.4)));label(c,'NOT ONE HERO',760,130,t-.4 if T<b else -1,80);label(c,'A WHOLE GROUP',760,130,T-b,80,bg=YE)
    for i,(x,q) in enumerate(((760,1),(1160,2),(560,0),(1360,1),(360,2),(1560,0))):
        u=sm((T-b-.12*i)/.5)
        if u>0:c.save();c.saveLayerAlpha(None,int(255*u));climber(c,'t%d'%(i+1),t,x,1000,q,1.35,f=1 if x<960 else -1,pose=P(bl=(1.+.4*i,)));c.restore();c.restore()
# ================================================================ 2 Mawson
card(ve(86)+.45,2)
@shot(v(87)-.2)
def malone(c,t,T):
    antar(c,t,0,.8);b=wd(87,'a long')-.1;X=hooded(c,'m1',t,780,1000,1.25,w=(0,460,0,8.4),pose=P(lean=.2));sled(c,X-300,1006,.95);c.drawLine(X-120,966,X-14,870,ln('5E4634',6))
    for j,q in enumerate((0,-1,1)):
        e=1 if q==0 else 1-sm((T-b)/1.4)
        for i in range(12):x=X-470-i*62;e>0 and x>-40 and c.drawPath(ell(x,1010+46*q+(i%2)*14,15,6),pt('A9A0C0',.75*e))
    label(c,'DOUGLAS MAWSON, BACK TO BASE',760,120,t-.4 if T<b else -1,68);label(c,'A LONG WAY, ALONE',760,120,T-b-.1,76,bg=YE)
@shot(v(88)-.2)
def mthirty(c,t,T):
    antar(c,t,0,.4);hut(c,1420,900,1.05,t,.0);hooded(c,'m2',t,300,1000,1.2,w=(0,380,0,3.6),pose=P(lean=(.16,(3.,.5,.05))));n=int(min(30,max(0,(t-.3)*14)))
    for i in range(n):x,y=250+(i%15)*62,240+(i//15)*96;c.drawLine(x,y-32,x+4,y+32,ln(NV,10))
    label(c,'ABOUT 30 DAYS ALONE',700,120,t-.4,74,bg=YE);label(c,'THE BASE',1420,520,T-wd(88,'he reached'),60)
@shot(v(89)-.2)
def mship(c,t,T):
    antar(c,t,0,.2);rect(c,-20,690,1960,180,'6E86A8');[c.drawLine((i*271+t*30)%2100-120,715+(i*41)%130,(i*271+t*30)%2100-20,715+(i*41)%130,ln('C9D6E6',5,.7)) for i in range(16)];ship(c,1240+30*t,735,.52,t,1);c.drawPath(poly([(-20,1200),(-20,850),(500,858),(900,900),(1960,960),(1960,1200)]),pt('EFEAF1'));hooded(c,'m3',t,430,980,1.35,pose=P(arm=((40,-20),(.6,.5,(56,-160)))));label(c,'THE SHIP LEFT HOURS EARLIER',760,120,t-.2,74,bg=YE)
@shot(v(90)-.2)
def mwinter(c,t,T):
    k=sm((t-.2)/1.8);antar(c,t,k,.5*k);hut(c,960,900,1.25,t,k,.35);[dot_man(c,x,970,1.8,h,t) for x,h in((480,'8A6F52'),(570,'6E7A6A'),(1420,'7A5C5A'))];blow(c,t,int(50*k),'DCE6FF',.6,700);label(c,'ANOTHER WINTER AT THE BASE',760,120,T-wd(90,'had to')+.2,74,bg=YE)
@shot(v(91)-.2)
def mbig(c,t,T):
    dots(c,'B9A7C9','AE9ABF',t);b=wd(91,'within')-.1
    def m():
        c.drawPath(poly(spline([(-700,250),(-420,180),(-160,250),(120,160),(420,230),(700,150)],40)[:].tolist()+[(700,420),(-700,420)]),pt('8FB4D6'));pin(c,-40,150,(t-.7)/.35,'E0453A',1.2);pulse(c,-40,110,90,96,t-1.3) if T<b+1 else 0;P_=[(-460,-120),(-240,-260),(40,-300),(300,-240),(520,-90)]
        for i,p in enumerate(P_):k=sm((T-b-.35*i)/.8);path_(c,[(-40,150),((p[0]-40)/2-30,(p[1]+150)/2),p],k,(YE,OR,'2E9E8C','8B5FC4','3E78B8')[i],11);k>.95 and c.drawCircle(p[0],p[1],20,pt((YE,OR,'2E9E8C','8B5FC4','3E78B8')[i]))
    topo(c,900,590,1360,780,back(t/.4),15,'F4F6FB','D3DAE8',m);label(c,'THE BASE',1050,790,t-1.,54);label(c,'ONE PART OF A MUCH LARGER EXPEDITION',780,110,T-b,62,bg=YE)
@shot(v(92)-.2)
def mtwo(c,t,T):
    dots(c,'2B3A6E','344680',t);a=wd(93,'surviving')-.1;b=wd(93,'an unexpected')-.1
    for i,(q,s_,h) in enumerate(((a,'ONE ORDEAL SURVIVED','9BE08A'),(b,'AN UNEXPECTED DELAY','FF8FA3'))):
        k=back((T-q)/.4);x=500+920*i
        if k<=0:continue
        panel(c,x,560,720,540,k)
        def g():
            c.translate(x,560);c.scale(k,k);c.scale(.62,.62);c.translate(-960,-600)
            if i==0:antar(c,t,0,.4);hut(c,1180,900,1.,t);hooded(c,'mt',t,700,990,1.25,pose=P(arm=((40,-20),(.8,.5,(60,-150)))))
            else:antar(c,t,.75,.0);hut(c,960,900,1.1,t,1.);snowfall(c,t,50)
        clip_(c,x-335*k,560-245*k,670*k,490*k,24,g);label(c,s_,x,890,T-q-.2,60,bg=h)
    label(c,'THE TIMING MATTERS',780,130,t-.2,78,bg=YE)
@shot(v(94)-.2)
def mline(c,t,T):
    dots(c,'2B3A6E','344680',t);c.drawLine(200,600,200+1520*sm(t/1.2),600,ln('FFFFFF',14));a=wd(94,'the return')-.1;b=wd(94,'and the dep')-.1
    for x,q,s_,h,y in((880,b,'SHIP LEAVES',CY,770),(960,a,'MAWSON ARRIVES',YE,430)):
        k=back((T-q)/.35);k>0 and (c.drawCircle(x,600,34*k,pt(h)),c.drawLine(x,600,x,lerp(600,y,k),ln(h,8)));label(c,s_,x,y,T-q-.1,64,bg=h)
    label(c,'ONLY HOURS APART',780,130,T-wd(94,'sit')+.2,76,bg=YE)
@shot(v(95)-.2)
def mground(c,t,T):
    b=wd(95,'an entire')-.1;k=sm((T-b)/1.5);antar(c,t,k,.2+.4*k);hut(c,700,900,1.1,t,k,.2+.8*sm((T-b)/3));ship(c,1500+40*t,720,.3,t,1) if k<.6 else 0;hooded(c,'mg',t,1180,980,1.2,f=1 if 0 else -1,pose=P(bl=(1.,)));label(c,'A SMALL DIFFERENCE IN TIME',760,120,t-.3 if T<b else -1,70);label(c,'A WHOLE WINTER OF WAITING',760,120,T-b,76,bg=YE)
# ================================================================ 1 Elephant Island
card(ve(95)+.45,1)
@shot(v(96)-.2)
def elost(c,t,T):
    b=wd(96,'the expedition')-.1;sky(c,[(0,'9FB2C2'),(260,'BFCDD6'),(520,'E3E8E6')]);rect(c,-20,640,1960,500,'E6EDF3');[c.drawPath(poly([(x,y),(x+170,y-26),(x+300,y+10),(x+220,y+50),(x+40,y+46)]),pt(('F8FBFE','CFDCE8')[i%2])) for i,(x,y) in enumerate((( -60,720),(260,820),(1350,700),(1600,860),(900,900),(520,960),(60,980),(1260,990)))];c.drawPath(ell(900,740,420,46),pt('5E8A9C'));u=sm((t-.4)/3.);c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,1920,752));ship(c,900,730+150*u,1.15,t*.3,1,'3A3230',False,3,-9*u);c.restore();[c.drawPath(poly([(x,770),(x+60,690),(x+150,712),(x+200,780)]),pt('F8FBFE')) for x in(520,1140)]
    label(c,'THE ENDURANCE IS LOST',760,120,t-.3,72)
    q=sm((T-b)/.7)
    if q>0:c.save();c.translate(1960*(1-q),0);ele(c,t);[boat(c,500+330*i,850+20*(i%2),.62,t+i,6,.0) for i in range(3)];label(c,'ELEPHANT ISLAND',700,120,T-b-.4,80,bg=YE);c.restore()
@shot(v(97)-.2)
def esix(c,t,T):
    ele(c,t);x=lerp(1130,480,sm(t/5.4));boat(c,x,870,1.15,t,6,1.,-1);[dot_man(c,1130+95*i,985-14*(i%2),1.9,('8A6F52','6E7A6A','7A5C5A')[i%3],t,1.) for i in range(7)];label(c,'SIX PEOPLE GO FOR HELP',760,120,T-wd(97,'and five')+.2,76,bg=YE)
@shot(v(98)-.2)
def etwo(c,t,T):
    ele(c,t);n=22 if T>wd(98,'twenty') + 1.2 else int(max(0,min(22,(t-.3)*6)))
    for i in range(n):x,y=250+(i%11)*128+(i//11)*60,(960 if i<11 else 1040);dot_man(c,x,y,1.75,('8A6F52','6E7A6A','7A5C5A','5E6E86')[i%4],t+i,0.)
    label(c,'FRANK WILD IS IN CHARGE',700,130,t-.3 if T<wd(98,'twenty')-.1 else -1,72);label(c,'22 PEOPLE STAY BEHIND',700,130,T-wd(98,'twenty'),80,bg=YE)
@shot(v(99)-.2)
def e138(c,t,T):
    a=v(99)+.5;b=wd(99,'days')-.1;u=(T-a)/max(.1,b-a);n=.5-.5*cos(max(0,t-1.4)*2.2);n=n if T<b+.4 else n*max(0,1-(T-b-.4));ele(c,t,night=n);upboat(c,560,1000,1.05);upboat(c,1220,1010,1.05,'D9CDBB');steam(c,900,900,t,5,8,220,.4,.7);[dot_man(c,x,1040,1.6,h,t) for x,h in((900,'8A6F52'),(980,'6E7A6A'),(1660,'7A5C5A'))];snowfall(c,t,40,a=.7);label(c,'BOATS TURNED INTO SHELTERS',700,130,T-wd(99,'using'),70);label(c,'ON THE ISLAND: 15 APRIL – 30 AUGUST 1916',760,590,T-a-1.,58)
    if T>a:q=int(round(138*sm((T-a-.2)/max(.1,b-a+.5))));k=back((T-a)/.35);c.save();c.translate(760,360);c.scale(k,k);rr(c,-360,-150,720,290,40,pt(NV,.88));text(c,str(q),-20,86,250,YE,al='r');text(c,'DAYS',20,86,150,'FFFFFF',al='l',w=600);c.restore()
def seaside(c,t):
    sky(c,[(0,'7E98AE'),(260,'A5B8C2'),(520,'CBD6D6')]);rect(c,-20,620,1960,500,'44707E')
    for j in range(5):p=[(x,650+100*j+26*sin(x*.006+t*(1.2+.1*j)+j)) for x in range(-20,1960,50)];c.drawPath(poly([(-20,1200)]+p+[(1960,1200)]),pt(mixc('44707E','2E5464',j/5)));c.drawPath(poly(p,False),ln('A9CCD2',6,.6))
@shot(v(100)-.2)
def esplit(c,t,T):
    a=v(101)-.1;b=v(102)-.1;c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,955,1080));c.translate(-480,0);seaside(c,t);boat(c,960,800,1.05,t,6,1.,1,1.4);c.restore();c.save();c.clipRect(skia.Rect.MakeXYWH(965,0,955,1080));c.translate(480,0);ele(c,t,night=.15);upboat(c,900,1000,.95);[dot_man(c,580+90*i,1040,1.8,h,t) for i,h in enumerate(('8A6F52','6E7A6A'))];c.restore();rect(c,952,0,16,1080,'FFFFFF')
    label(c,'TWO DIFFERENT PROBLEMS',700,110,t-.3 if T<a else -1,72,bg=YE);label(c,'REACH HELP ACROSS THE SEA',478,960,T-a,56,bg=YE);label(c,'KEEP GOING, WITHOUT KNOWING…',1440,960 if 0 else 330,T-b,56,bg=YE)
@shot(v(103)-.2)
def esafe(c,t,T):
    ele(c,t);ship(c,lerp(-300,520,sm(t/2.6)),820,.75,t,1,'3E5A72',True,2);[dot_man(c,820+(i%8)*118,925+56*(i//8),1.4,('8A6F52','6E7A6A','7A5C5A','5E6E86')[i%4],t+i*.3,1.) for i in range(22)];label(c,'ALL 22 MADE IT BACK ALIVE',700,120,T-wd(103,'made')+.1,78,bg='9BE08A')
@shot(v(104)-.2)
def eboth(c,t,T):
    dots(c,'44707E','4E7C8A',t);b=wd(104,'and the people')-.1
    for i,(q,s_,n) in enumerate(((wd(104,'the people'),'THE PEOPLE WHO WAITED',22),(b,'THE PEOPLE WHO GOT HELP',6))):
        k=back((T-q)/.4);x=500+920*i;panel(c,x,560,740,520,k)
        if k<=0:continue
        c.save();c.translate(x,560);c.scale(k,k)
        if i==0:[person_icon(c,-270+(j%8)*77,-140+(j//8)*130,.95,('8A6F52','6E7A6A','7A5C5A')[j%3]) for j in range(22)]
        else:[person_icon(c,-270+j*108,-90,1.2,OR) for j in range(6)];boat(c,0,150,.62,t,6,0.,1,.4)
        c.restore();label(c,s_,x,890,T-q-.2,58,bg=(YE,OR)[i])
    label(c,'THE ENDING BELONGS TO BOTH',760,130,t-.3,72)
@shot(v(105)-.2)
def epics(c,t,T):
    b=v(106)-.1;dots(c,'D9CDBB','CFC1AC',t);q=sm((T-b)/1.2);d=lerp(120,0,q)
    for i,(a,r) in enumerate(((wd(105,'The island'),-3),(wd(105,'the boat')-.1,3))):
        k=back((T-a)/.4);x=500-d*.6+920*i+(d*1.2 if i else 0)
        if k<=0:continue
        c.save();c.translate(x,540);c.rotate(r*(1-q));c.scale(k,k);rr(c,-430,-300,880,640,18,pt(NV,.2));rr(c,-440,-312,880,640,18,pt('FFFFFF'))
        def g():
            c.scale(.44,.44);c.translate(-960,-540)
            if i==0:ele(c,t);upboat(c,800,990,1.1)
            else:seaside(c,t);boat(c,960,800,1.1,t,6,1.)
        clip_(c,-412,-284,824,480,8,g);text(c,('ISLAND','BOAT')[i],0,290,76,NV);c.restore()
    label(c,'SIDE BY SIDE: ONE LONG WAIT',780,110,T-b,72,bg=YE)
@shot(v(107)-.2)
def ewait(c,t,T):
    n=.25+.2*sin(t*.8);ele(c,t,night=n);[dot_man(c,330+120*i,990-10*(i%2),2.,('8A6F52','6E7A6A','7A5C5A','5E6E86')[i%4],t) for i in range(4)];k=sm((T-wd(107,"couldn't"))/.8);q=ln('FFFFFF',6,.8*k);q.setPathEffect(skia.DashPathEffect.Make([18,16],0));c.drawPath(poly([(880,790),(930,700),(1010,700),(1060,790)]),q);question(c,970,640,150,(T-wd(107,"couldn't")-.4)/.4);label(c,'NO WAY TO KNOW',700,130,T-wd(107,"couldn't"),80,bg=YE)
# ================================================================ ending
@shot(v(108)-.2)
def most(c,t,T):
    dots(c,'1E9E8C','2BB09D',t);W_=(lambda:yos(c,t),lambda:slot(c,t),lambda:bend(c,t),lambda:josh(c,t),lambda:rain_(c,t,.2),lambda:olym(c,t),lambda:seven(c,t),lambda:dena(c,t),lambda:antar(c,t),lambda:(ele(c,t),upboat(c,700,980,1.2)))
    for i in range(10):
        n=10-i;x=230+365*(i%5);y=400+400*(i//5);q=back((t-.07*i)/.35)
        if q>0:
            c.save();c.translate(x,y);c.scale(q,q);rr(c,-170,-170,340,350,26,pt('FFFFFF'));clip_(c,-156,-156,312,230,16,lambda:(c.scale(.215,.215),c.translate(-960,-540+0),W_[i]()));text(c,str(n),0,156,84,NV);c.restore()
    label(c,'WHICH ONE SURPRISED YOU MOST?',760,110,t-.2,66,bg=YE)
@shot(v(109)-.2)
def tell(c,t,T):
    olym(c,t);ex(c,('te',1),t,480,g=1000,s=1.75,pose=P(arm=((40,-20),(.4,.4,(94,-130))),smile=1.,bl=(1.,)));panel(c,1230,480,860,280,back((t-.2)/.4));t>.5 and text(c,'MY PICK: NO. _',1230,512,90,NV);label(c,'TELL US IN THE COMMENTS',1230,760,t-.4,62,bg=YE)
@shot(ending.start(wd(110,'join')))
def outro(c,t,T):ending.draw(c,t)
