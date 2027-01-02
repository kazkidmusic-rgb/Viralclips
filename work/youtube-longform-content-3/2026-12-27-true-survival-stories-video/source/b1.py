"""opening and numbers 10, 9 and 8"""
from fx import *
# ================================================================ opening
@shot(0)
def dusk(c,t,T):
    n=.25+.6*sm(T/5.5);c.save();z=1.+.055*t;cam_(c,z,960+30*t*.4,600);mtn(c,n);snow_(c,800,n);x=560+46*t
    for i in range(12):
        q=x-60-44*i;a=1-sm((T-v(1)-.1*(11-i))/.7)
        q>-40 and c.drawPath(ell(q,858+(i%2)*13+8*sin(q*.01),15,6),pt(mixc('9FB3D2','1E2850',n),a))
    dot_man(c,x,860,1.5,VI['jac'],t,0,step=t*6,h='FFFFFF');glow(c,x+20,790,230,'FFD98A',.32*n);snow_(c,930,min(1,n+.12),18,2.);c.restore()
    blow(c,t,int(40+18*t),'FFFFFF',.55,1100+90*t);fog(c,t*4,880,.35+.25*sm((T-v(1))/2),mixc('FFFFFF','7F90BE',n),8,3);flakes(c,t,60,1300);vign(c,.45+.4*n)
    u=T-v(2);u>0 and c.drawPaint(pt('060A1E',.45*sm(u/2.6)))
_G=[(lambda c,t:(yos(c,t),dot_man(c,960,900,3.,'E0453A',t,1.))),(lambda c,t:(slot(c,t),dot_man(c,960,800,3.,'E8A23E',t))),(lambda c,t:(bend(c,t,0.,0.,.7),dot_man(c,960,930,3.,'3E78B8',t,step=t*6))),(lambda c,t:(josh(c,t,200),dot_man(c,960,930,3.,'4C8C9A',t,step=t*6))),(lambda c,t:(mtn(c,.4),snow_(c,800,.4),dot_man(c,960,900,3.,VI['jac'],t,step=t*6),blow(c,t,60))),(lambda c,t:(olym(c,t),dot_man(c,960,960,3.,'3E78B8',t,1.))),(lambda c,t:(seven(c,t),dot_man(c,960,900,3.,'E8A23E',t,1.))),(lambda c,t:(dena(c,t),dot_man(c,960,880,3.,'2E9E8C',t))),(lambda c,t:(antar(c,t),dot_man(c,960,960,3.,'8A6B4A',t,step=t*6))),(lambda c,t:(ele(c,t),dot_man(c,960,930,3.,'6B5A46',t,1.)))]
@shot(v(3)-.45)
def ten(c,t,T):
    c.drawPaint(pt('0A1130'));n=len(_G);w=1920/n
    for i in range(n):
        u=t-.12-.33*i-(.0 if i<3 else .55);k=sm(u/.22)
        if k<=0:continue
        x=i*w;c.save();c.translate(0,(1-k)*(1150 if i%2 else -1150));p=poly([(x+44,-20),(x+w+36,-20),(x+w-52,1100),(x-44,1100)]);c.clipPath(p,skia.ClipOp.kIntersect,True);c.translate(x+w/2,540);z=.86+.02*t;c.scale(z,z);c.translate(-960,-600);_G[i](c,t);c.restore();u<.5 and c.drawPath(p,pt('FFFFFF',.55*(1-u/.5)))
    vign(c,.7);label(c,'TEN TRUE STORIES',800,140,T-v(3)-.1,96,bg=YE)
@shot(v(5)-.3)
def beamq(c,t,T):
    c.save();cam_(c,1.+.07*t,960,680);olym(c,t,0,0);c.drawPaint(pt('0B1640',.66));a=52+34*sin(t*1.25+2.6);hel(c,960+330*sin(t*.55-1.2),540,.8,t);beam(c,970+330*sin(t*.55-1.2),590,a+38,760,130,.6);glow(c,1240,840,70,'FFD98A',.25);dot_man(c,1240,890,1.25,'F2B23A',t,1.);c.restore();fog(c,t*3,930,.4,'9FC0B0',9,5);vign(c,.8);label(c,'WILL HELP COME IN TIME?',800,140,T-v(5)-.1,88)
# ================================================================ 10 Yosemite
card(ve(5)+.8,10)
YA=dict(HK);YB=dict(jac='4C9A66',jac2='38784E',tro='3A3458',hair='2B1D2E',skin='B87A52')
RK='CFCBC2'
wz=lambda K,**z:dict(K,wear=z)
def wall(c,t,n=0.,cam=0.,top=620,x0=560,x1=1560):
    """the steep granite face; one narrow ledge at y = top; the valley lies far below on the left"""
    N=lambda h,q=.75:mixc(h,'141B4A',q*n);sky(c,[(0,N('7EC3EA',.95)),(300,N('A7D8F0',.9)),(620,N('D3ECF2',.8))]);n>.4 and stars(c,t,70);peak(c,60,900,900,420,N('B9BECB'),.0,5,.9);rect(c,-60,880,900,400,N('86A86B'));[fir(c,-40+44*i,930+30*(i%3),.2,N('4B7A54'),t) for i in range(11)];c.drawPath(poly(spline([(-60,1010),(160,990),(300,1020),(460,1000)],16),False),ln(N('6FC0CF'),16))
    k=N(RK);c.drawPath(poly([(x0-330,1260),(x0-250,980),(x0-270,top+190),(x0-190,top+40),(x0-150,top-160),(x0-60,top-330),(x0-10,-60),(2000,-60),(2000,1260)]),pt(k));c.drawPath(poly([(x0-330,1260),(x0-250,980),(x0-270,top+190),(x0-190,top+40),(x0-150,top-160),(x0-60,top-330),(x0-10,-60),(x0+60,-60),(x0+10,top-300),(x0-70,top-130),(x0-110,top+60),(x0-180,top+200),(x0-160,980),(x0-230,1260)]),pt(lt(k,.35)))
    for i in range(8):q=x0+90+i*190;c.drawPath(poly(spline([(q,-40),(q-26,top-300),(q+8,top-60)],12),False),ln(dk(k,.10),8));c.drawPath(poly(spline([(q+30,top+80),(q-10,top+300),(q+20,top+640)],12),False),ln(dk(k,.10),8))
    c.drawPath(poly([(x0-60,top+6),(x0+80,top+58),(x1-60,top+50),(x1+60,top+4)]),pt(dk(k,.24)));c.drawPath(poly([(x0-80,top-6),(x1+80,top-10),(x1+60,top+12),(x0-60,top+14)]),pt(lt(k,.6)))
@shot(v(7)-.15)
def y_wall(c,t,T):
    b=v(8)-.1;u=sm((T-b)/2.6);c.save();cam_(c,1.+1.5*u,lerp(960,1010,u),lerp(540,560,u));wall(c,t,0.,30*t,620,900,1080);dot_man(c,950,618,.62,YA['jac'],t);dot_man(c,1040,618,.62,YB['jac'],t);c.restore();vign(c,.25+.3*u);lab(c,[(t and v(7),'YOSEMITE, JUNE 2013',74,YE),(b,'STUCK ON A STEEP WALL',74)],T)
@shot(v(9)-.2)
def y_night(c,t,T):
    n=sm((t+.2)/1.6);c.save();cam_(c,1.08+.03*t,1050,600);wall(c,t,n,30,760,480,1560);pers(c,'ya1',t,900,762,1.05,YA,crouch=.92,gaze=(1,.4),head=.12,smile=-.8,fear=.4,bl=(1.,2.3));pers(c,'yb1',t,1220,762,1.05,YB,f=-1,crouch=.92,gaze=(1,.2),smile=-.8,fear=.3,bl=(.7,1.8));c.restore();vign(c,.4+.4*n);label(c,'A NIGHT ON THE ROCK',780,130,t-.4,76,bg=YE)
@shot(v(10)-.2)
def y_try(c,t,T):
    c.save();cam_(c,1.12+.03*t,960,620);wall(c,t,.55*(1-sm(t/3)),30,760,480,1560);pers(c,'ya2',t,1020,762,1.05,wz(YA,dirt=.45),f=-1,w=(0,-330,.3,4.6) if 0 else None,lean=(0.,(.5,.6,.22)),arm=((40,-20),(.6,.5,(96,-30)),(1.6,.5,(70,-50)),(2.3,.5,(98,-24))),gaze=((1,.2),(.5,.3,(1,.9))),crouch=(.0,(.6,.6,.3)),smile=-.7,fear=.45,bl=(1.4,2.9));pers(c,'yb2',t,1370,762,1.05,wz(YB,dirt=.45),f=-1,gaze=(1,.1),arm=((40,-20),(1.4,.5,(76,-60))),smile=-.6,fear=.5,bl=(1.,2.6));[c.drawCircle(560-60*q-20*i,770+520*q*q+14*i,7+2*i,pt('B5B1AA')) for i in range(5) for q in [t-1.7-.12*i] if 0<q<1.2];c.restore();vign(c,.55);label(c,'LOOKING FOR A WAY OUT',780,130,t-.4,74)
@shot(v(11)-.2)
def y_apart(c,t,T):
    b=wd(11,'about')-.1;yos(c,t,0,False);c.drawPath(poly([(-20,1200),(-20,240),(240,170),(700,130),(1200,150),(1660,210),(1940,280),(1940,1200)]),pt(RK));[c.drawPath(poly(spline([(150+i*210,230+30*(i%3)),(180+i*210,520),(140+i*210,860)],16),False),ln('B5B1AA',9)) for i in range(9)];[c.drawPath(poly(spline([(x,y),(x+110,y-12),(x+260,y+6)],8),False),ln('A5A19C',9)) for x,y in((300,760),(1290,540),(720,420))]
    p,q=(430,752),(1450,534);dot_man(c,*p,.24,YA['jac'],t);dot_man(c,*q,.24,YB['jac'],t);k=sm((T-b)/.9);pulse(c,p[0],p[1]-12,40,40,t-.4,w=7);pulse(c,q[0],q[1]-12,40,40,t-.7,w=7);k>0 and (arrow(c,(940,632),(500,724),'E0453A',k),arrow(c,(960,628),(1390,540),'E0453A',k))
    for i,(x,y,kk,co,f) in enumerate(((430,430,(t-.7)/.4,YA,1),(1450,870,(t-1.)/.4,YB,-1))):lens(c,x,y,150,lambda c,x=x,y=y,co=co,f=f,i=i:(rect(c,x-170,y-170,340,340,'B9D9EA'),pers(c,'yp%d'%i,t,x,y+400,1.15,wz(co,dirt=.6),f=f,smile=-.8,fear=.4,gaze=(1,.3),bl=(1.+i,3.))),back(kk))
    vign(c,.35);label(c,'ABOUT 500 FEET APART',940,740 if 0 else 130,T-b,78,bg=YE)
@shot(v(12)-.2)
def y_msg(c,t,T):
    b=wd(12,'down in')-.1;d=v(13)-.1;dots(c,'2B4A5E','325468',t);pers(c,'yr',t,330,1130,1.75,SR_[0],arm=((60,-60),(d-v(12)+.4,.4,(84,-90))),gaze=((1,.3),(d-v(12)+.3,.2,(1,-.6))),head=(.1,(d-v(12)+.3,.4,-.1)),smile=(.2,(d-v(12)+.3,.4,-.5)),bl=(1.2,3.6,5.9))
    k=back((t-.3)/.4);panel(c,1200,590,1160,760,k)
    def g():
        c.translate(1200,590);c.scale(k,k);rect(c,-600,-400,1200,800,'BFE3F2');fill(c,poly([(-600,420),(-600,250),(-60,262),(40,230),(180,-40),(300,-230),(420,-270),(600,-290),(600,420)]),RK,14,.2);rect(c,-600,254,520,200,'86A86B');[fir(c,q,262,.42,'4B7A54',t) for q in(-540,-470,-160)];c.drawLine(-30,238,20,180,ln('E8A23E',9));c.drawCircle(-30,238,14,pt('E8A23E'))
        pin(c,-110,252,(T-b)/.35,'3E8FC9',1.2);label(c,'ROPE ANCHOR',150,214,T-wd(12,'near a')-.1,36);u=T-d
        if u>0:c.drawLine(330,-248,250,-120 if 0 else -248,ln('FFFFFF',1));dot_man(c,390,-262,.9,YA['jac'],t,1.);pulse(c,390,-300,70,74,u)
    k>0 and clip_(c,1200-560*k,590-360*k,1120*k,720*k,24,g);label(c,'THE MESSAGE: DOWN HERE',990,980 if 0 else 900,T-b-.2,58);label(c,'THE HIKERS: UP HERE',1330,480 if 0 else 170,T-d-.1,66,bg=YE);label(c,'SKETCH, NOT TO SCALE',1590,1010,t-.8,34,CR if 0 else 'FFFFFF',bg=NV)
@shot(v(14)-.2)
def y_hours(c,t,T):
    b=v(15)-.1;k=sm(t/2.);wall(c,t,.18*k,40,700,820,1420);c.drawPaint(pt('F2A65E',.16*k));clock(c,330,400,160,11+7*sm(t/2.3),back(t/.35) if T<b+.3 else 1.);dot_man(c,1110,700,2.4,YA['jac'],t);vign(c,.5);label(c,'HOURS GO BY',780,130,t-.2 if T<b else -1,78);label(c,'ABOUT 6 P.M.',330,640,T-b,66,bg=YE)
@shot(wd(15,'some off')-.15)
def y_hear(c,t,T):
    b=v(16)-.1;yos(c,t,60);c.drawPaint(pt('F2A65E',.20));arm=((40,-20),(.7,.4,(104,-128)));o=b-(T-t);[pers(c,'yh%d'%i,t,430+300*i,1020,1.45,(dict(HK,jac='3E78B8',jac2='2F6098'),dict(VIS[1]))[i],gaze=((1,0),(.5+.2*i,.2,(1,-1))),head=(0,(.5+.2*i,.35,-.2)),arm=arm if i else ((40,-20),(o+.2,.35,(74,-150))),smile=(.2,(o+.3,.4,.8)),bl=(1.1,2.9)) for i in(0,1)]
    [echo(c,1640,330,((t+.6*j)%1.8)/1.5,560,'FFFFFF',11,3,120,200) for j in(0,1)]
    if T>b:lens(c,1370,470,270,lambda c:(rect(c,1050,150,640,640,RK),rect(c,1050,520,640,300,lt(RK,.3)),dot_man(c,1310,560,2.6,YA['jac'],t,1.),dot_man(c,1440,560,2.6,YB['jac'],t,1.)) if 0 else (rect(c,1050,150,640,640,RK),[c.drawLine(1080+i*120,150,1060+i*120,800,ln('B5B1AA',8)) for i in range(6)],rect(c,1050,556,640,20,lt(RK,.5)),dot_man(c,1370,560,2.6,YA['jac'],t,1.)),back((T-b)/.4))
    vign(c,.3);lab(c,[(v(15),'OFF-DUTY RESCUERS HEAR VOICES',66,YE),(b,'THERE!',96)],T,760)
@shot(v(17)-.2)
def y_fly(c,t,T):
    c.save();x=lerp(-300,1080,sm(t/3.6));cam_(c,1.+.02*t,960,560);wall(c,t,.12,20*t,900,900,1650);c.drawPaint(pt('F2A65E',.18));from harness import lifted,close;lifted(c,x,400+12*sin(t),1.,t,280,2,tilt=7*(1-sm((t-2.2)/1.)));dot_man(c,1430,898,1.1,YA['jac'],t,1.);c.restore();close(c,1560,480,185,t,back((t-1.6)/.4),2);vign(c,.35);label(c,'TWO RANGERS ON A LONG ROPE',760,130,t-.4,68,bg=YE)
@shot(v(18)-.2)
def y_down(c,t,T):
    b=v(19)-.1;o=b-T+t;yos(c,t,90);c.drawPaint(pt('4A3A7A',.36));pers(c,'yd1',t,560,1010,1.35,wz(YA,dirt=.8,tear=.7),f=1,joy=(.2,(.5,.4,.8),(o+2.,.6,.3)),lean=(0.,(o+.6,.6,.12)),arm=((40,-20),(o+.2,.4,(76,-140)),(o+1.9,.5,(50,-30))),gaze=(1,.1),bl=(1.6,3.8,5.8));pers(c,'yd2',t,840,1010,1.35,wz(YB,dirt=.8),f=-1,joy=(.2,(.7,.4,.8)),arm=((40,-20),(1.,.4,(84,-60)),(2.3,.4,(40,-20))),bl=(1.1,4.2));pers(c,'yd3',t,1180,1010,1.4,SR_[1],f=-1,smile=.8,arm=((40,-20),(o+.1,.4,(84,-60))),bl=(2.,5.));pers(c,'yd4',t,1450,1010,1.4,SR_[0],f=-1,smile=.6,bl=(1.4,4.6))
    vign(c,.35);lab(c,[(v(18),'8:20 P.M., BACK ON THE GROUND',68),(b,'EXHAUSTED, AND SAFE',80,GR)],T,760)
# ================================================================ 9 Zion
card(ve(19)+.6,9)
ZA=dict(HK,jac='E77C8A',jac2='D9583E',tro='3A4A7A',hair='7A4A32',skin='F0BFA0',hat='E8A23E',band='8A4A2E');ZB=dict(HK,jac='2E9E8C',jac2='1F7E70',tro='24405E',hair='2B1D2E',skin='B87A52',hat='F4F6F8',band='2E9E8C')
@shot(v(21)-.15)
def z_walk(c,t,T):
    b=wd(22,'past')-.1;c.save();cam_(c,1.+.03*t,960,640);slot(c,t,.0,40*t);c.drawPath(poly([(-20,1200),(-20,960),(1960,960),(1960,1200)]),pt('C98452'));rect(c,-20,956,1960,12,'E2A878');[c.drawPath(ell((i*283)%1920,1000+(i*41)%70,40,8),pt('B06E42')) for i in range(9)];pers(c,'za1',t,560,1000,1.15,ZA,w=(0,430,0,9.),hat=True,bl=(1.4,4.,6.4));pers(c,'zb1',t,280,1000,1.2,ZB,w=(0,430,0,9.),hat=True,bl=(2.,5.));T>b-.5 and post(c,lerp(2300,1480,sm((T-b+.5)/.6)),985,('ROUTE','CLOSED'),1.15);c.restore();vign(c,.45);lab(c,[(v(21),'ZION, SEPTEMBER 2016',72,YE),(v(22),'DEEP IN ECHO CANYON',72)],T,760)
def ledge2(c,t,n):slot(c,t,n);cliff(c,900,mixc('D98A56','3A2A5A',n*.7),700,-1);cliff(c,1560,mixc('B9583A','2E2050',n*.7),-20,1)
@shot(v(23)-.2)
def z_edge(c,t,T):
    b=v(24)-.1;o=b-T+t;u=sm((T-b)/1.8);c.save();cam_(c,1.04+.10*u,lerp(920,960,u),lerp(500,470,u));ledge2(c,t,.0);pers(c,'ze1',t,690,702,1.05,ZA,hat=True,gaze=((-1,0),(o+.1,.2,(1,1))),head=(0.,(o+.1,.4,.24)),fear=(0.,(o+.3,.3,.7)),smile=-.5,arm=((40,-20),(o+.5,.3,(82,-20))),bl=(1.,3.4));pers(c,'ze2',t,420,702,1.1,ZB,hat=True,gaze=(1,.4),smile=-.5,fear=(0.,(o+.7,.3,.5)),bl=(1.6,4.));[c.drawCircle(915+30*q+9*i,712+900*q*q,7+2*i,pt('E2A878')) for i in range(5) for q in [T-b-.6-.13*i] if 0<q<1.1];c.restore();vign(c,.6);lab(c,[(v(23),'TOO FAR IN TO TURN BACK',72),(b,'THE GROUND JUST STOPS',78,YE)],T,740)
@shot(v(25)-.2)
def z_drop(c,t,T):
    c.save();u=sm(t/2.4);cam_(c,2.2-1.2*u,lerp(800,960,u),lerp(200,540,u));sky(c,[(0,'9FD4EC'),(180,'A86444')]);[c.drawLine(880+q,200,890+q,1000,ln('96563A',10)) for q in(90,220,330)];c.drawPath(poly([(-60,1250),(-60,130),(860,140),(880,400),(862,700),(884,1050),(890,1250)]),pt('D27A48'));c.drawPath(poly([(1240,1250),(1260,700),(1230,300),(1260,-60),(2000,-60),(2000,1250)]),pt('B65A38'));[c.drawPath(poly(spline([(-60,240+i*120),(400,226+i*120),(872,250+i*120)],12),False),ln('BE6A3C',8)) for i in range(7)];rect(c,-60,124,924,14,'EDB080');rect(c,860,1010,420,200,'E2A878');[dot_man(c,q,130,.2,k_,t) for q,k_ in((826,ZA['jac']),(790,ZB['jac']))];pulse(c,808,122,44,34,t-1.2,w=6);c.restore()
    k=sm((t-1.3)/1.5);c.drawLine(960,134,960,134+870*k,ln('FFFFFF',9));k>.95 and [c.drawLine(930,y,990,y,ln('FFFFFF',9)) for y in(134,1004)];vign(c,.4);label(c,'ABOUT 300 FEET',1330,560,T-wd(25,'about'),84,bg=YE)
@shot(v(26)-.2)
def z_ten(c,t,T):
    b=wd(26,'and they')-.1;dots(c,'7A3A2E','86443A',t);c.save();c.translate(-40,0);rr(c,520,260,150,72,12,pt(GR));k=sm((t-.9)/1.4);rr(c,900,260,150,72*(1+9.6*k) if 0 else lerp(72,740,k),12,pt('E0453A'));[c.drawLine(890,260+72*i,1060,260+72*i,ln('FFFFFF',5,.75)) for i in range(1,11) if 260+72*i<260+lerp(72,740,k)];c.restore();label(c,'THE BIGGEST DROP',480,400,t-.2,46);label(c,'THEY PLANNED FOR',480,462,t-.3,46);label(c,'THIS DROP',935,1040 if 0 else 210,t-1.4,48,bg=YE)
    u=T-b
    if u>0:k=back(u/.4);panel(c,1480,560,560,560,k);c.save();c.translate(1480,540);c.scale(k,k);[c.drawPath(ell(0,-60+i*16,150-6*i,60),ln(('FFE08A','E8A23E')[i%2],13)) for i in range(5)];c.drawPath(poly(spline([(140,-20),(180,60),(120,120),(150,170)],14),False),ln('FFE08A',13));c.drawLine(138,170,164,170,ln('E8A23E',13));c.restore();label(c,'NOT ENOUGH ROPE',1480,930,u-.2,58,bg=YE)
    label(c,'MORE THAN TEN TIMES DEEPER',780,110,t-1.9,66)
@shot(v(27)-.2)
def z_call(c,t,T):
    b=v(28)-.1;d=wd(28,'and the rangers')-.1;o=b-T+t;n=sm((T-b)/2.6);c.save();cam_(c,1.26+.015*t,800,450);ledge2(c,t,n);pers(c,'zc1',t,700,702,1.05,ZA,hat=True,gaze=((1,0),(o+.5,.3,(1,-1))),smile=(-.1,(o+.5,.4,-.8)),fear=(.3,(o+.6,.4,.5)),arm=((40,-20),(.2,.4,(74,-140)),(o+.6,.5,(40,-20))),bl=(1.5,3.4,5.2));pers(c,'zc2',t,430,702,1.1,ZB,hat=True,gaze=(1,.1),fear=.3,smile=-.4,bl=(1.,3.));c.restore();T<b+.6 and [echo(c,1200,260,((t+.55*j)%1.7)/1.4,420,n=2,a0=-70,a1=20) for j in(0,1)];vign(c,.45+.4*n);lab(c,[(v(27),'A CALL FOR HELP',76,YE),(b,'THE LIGHT IS FADING',74),(d,'RESCUE HAS TO WAIT UNTIL MORNING',62)],T,740)
@shot(v(29)-.2)
def z_night(c,t,T):
    c.save();cam_(c,1.3+.03*t,760,520);ledge2(c,t,1.);[pers(c,'zn%d'%i,t,(700,450)[i],702,1.05,wz((ZA,ZB)[i],dirt=.4),hat=True,f=(1,-1)[i] if 0 else 1,crouch=.94,head=.22,gaze=(1,.8),smile=-.7,arm=(34,-50),bl=(.8+i*.4,1.9,3.)) for i in(0,1)];c.restore();vign(c,.85);label(c,'ALL NIGHT ON THE EDGE',740,130,t-.3,76)
def _hang(c,t):
    for i in range(4):y=lerp(-160-130*i,(702,702,560,520)[i],sm((t-.25*i)/2.6));x=(790,120,680,215)[i];c.drawLine(x,-200,x,y-200,ln('FFE08A',7));c.drawLine(x,y-200,x,y-120,ln('FFE08A',7));dot_man(c,x,y,3.4,OR,t,0,h='FFE08A',sh=y>701)
@shot(v(30)-.2)
def z_ropes(c,t,T):
    c.save();cam_(c,1.02+.02*t,960,560);ledge2(c,t,0.)
    for i in (3,2,1,0):
        td=.25*i+2.5;ed=(700,700,520,470)[i];y=lerp(-160-130*i,ed,sm((t-.25*i)/2.6));x=(810,215,1010,700)[i];q=sm((t-td)/.5) if i<2 else 0.;s=(.95,.95,.8,.8)[i];S_=dict(SR_[i%3],nopack=1)
        
        def grip(c,h1,h2,q=q):
            if q<1:
                a,b=(h1,h2) if h1[1]<h2[1] else (h2,h1);c.drawPath(poly([(a[0],a[1]-1400),tuple(a),tuple(b),(b[0]-14,b[1]+60)],False),ln('FFE08A',5));[c.drawPath(ell(float(z[0]),float(z[1]),9.5,8.5),pt(S_['skin'])) for z in(a,b)]
        c.save();c.translate(0,y-702);man_(c,'zd%d'%i,t,x,702,s,S_,hatless=False,f=1,wind=(-10,60),D=16,hold=grip,pose=P(crouch=(.62,(td,.5,0.)) if i<2 else .62,head=.1,gaze=(-1,.4),smile=.4,arm=(58,-104),arm2=(50,-62),bl=(1.2+.3*i,3.)));c.restore()
    [pers(c,'zr%d'%i,t,(410,590)[i],702,.95,wz((ZB,ZA)[i],dirt=.6),hat=True,gaze=(1,-1),head=-.16,joy=(0.,(.9,.4,.8)),arm=((40,-20),(1.+.2*i,.4,(56,-160))),bl=(1.6,3.2)) for i in(0,1)]
    c.restore();vign(c,.35);label(c,'FOUR RESCUERS',1600,470,t-.4,70,bg=YE);label(c,'COME DOWN',1600,580,t-.6,70,bg=YE)
@shot(v(31)-.2)
def z_over(c,t,T):
    b=v(32)-.1;c.save();cam_(c,1.06,960,560);sky(c,[(0,'9FD4EC'),(180,'A86444')]);[c.drawLine(880+q,200,890+q,1000,ln('96563A',10)) for q in(90,220,330)];c.drawPath(poly([(-60,1250),(-60,130),(860,140),(880,400),(862,700),(884,1050),(890,1250)]),pt('D27A48'));c.drawPath(poly([(1240,1250),(1260,700),(1230,300),(1260,-60),(2000,-60),(2000,1250)]),pt('B65A38'));[c.drawPath(poly(spline([(-60,240+i*120),(400,226+i*120),(872,250+i*120)],12),False),ln('BE6A3C',8)) for i in range(7)];rect(c,-60,124,924,14,'EDB080');rect(c,860,1010,420,200,'E2A878')
    for i,k_ in enumerate((OR,ZA['jac'],OR,ZB['jac'],OR,OR)):
        y=lerp(136,1016,sm((t-.4-.3*i)/2.6));x=906+22*(i%2)+44*(i//2);t>.4+.3*i and c.drawLine(866,136,x,y-20,ln('FFE08A',2.5));dot_man(c,x if t>.4+.3*i else 850-24*i,y if t>.4+.3*i else 130,.3,k_,t,sh=0)
    c.restore();T>b and pulse(c,960,1030 if 0 else 1010,150,46,T-b);vign(c,.3);clock(c,1560,480,150,6+15*sm((t-.2)/3.8),back((t-.2)/.4));lab(c,[(v(31),'OVER THE EDGE, TOGETHER',72),(b,'AFTER 15 HOURS: DOWN',76,GR)],T,740)
# ================================================================ 8 Big Bend
card(ve(32)+.6,8)
LO=dict(HK,jac='3E78B8',jac2='2F6098',tro='6B5A46',hair='2B1D2E',skin='C98A5E')
def trail(c,k,P_=((-40,1010),(500,1000),(1000,990),(1500,985),(1960,980)),w=54):c.drawPath(poly(spline(P_,30),False),ln(k,w))
@shot(v(34)-.15)
def b_hike(c,t,T):
    b=wd(35,'when he')-.1;o=b-T+t;k=sm((T-b)/2.4);c.save();cam_(c,1.02+.02*t,960,640);bend(c,t,.55*k,30*t);trail(c,'F3D7A8');c.drawPath(poly(spline([(760,1010),(1100,1040),(1500,1130),(1700,1230)],20),False),ln('E2BE8C',48));pers(c,'bh',t,300,1016,1.2,LO,w=(0,900,0,9.),bl=(1.4,4.,6.5),smile=(.5,(o+.5,.5,-.4)));c.restore();stormc(c,t,.7*k);vign(c,.2+.35*k);lab(c,[(v(34),'BIG BEND, SEPTEMBER 2018',72,YE),(v(35),'EDILBERTO LOPEZ, OUT FOR THE DAY',64),(b,'A WRONG TURN',84,YE)],T,740)
def bolt(c,t,x=1300):
    f=t%2.3
    if f<.2:c.drawPaint(pt('DDE6FF',.5*(1-f/.2)));c.drawPath(poly([(x,120),(x-60,290),(x,290),(x-80,520)],False),ln('FFF6C8',13))
@shot(v(36)-.2)
def b_storm(c,t,T):
    sx,sy=shake(t,2.);c.save();c.translate(sx,sy);cam_(c,1.05+.04*t,900,640);bend(c,t,1.,200,.8);stormc(c,t,1.,90,'2E3654');bolt(c,t);pers(c,'bs',t,700,1030,1.5,wz(LO,wet=lambda q:sm(q/1.5)),lean=.2,head=.2,crouch=(.1,(1.2,.5,.4)),arm=((60,-150),(1.4,.4,(86,-120))),fear=.9,smile=-1.,gaze=(1,-.4),bl=(1.,2.),wind=(-420,30));c.restore();rainf(c,t,210,.55,'BFD2F0',-70);vign(c,.75);label(c,'THUNDERSTORM',740,130,t-.4,88,bg=YE)
@shot(v(37)-.2)
def b_shelter(c,t,T):
    b=wd(37,'and by')-.1;o=b-T+t;q=sm((T-b)/1.);n=1-q;c.save();cam_(c,1.12+.02*t,900,680);bend(c,t,1-.8*q,420,.85*n);boulder(c,470,1010,760,430,mixc('C98E68','3A3458',n*.6),44);c.drawPath(ell(660,1016,250,26),pt(NV,.22));pers(c,'bx',t,800,1012,1.25,wz(LO,wet=1.,dirt=.35),crouch=(.92,(o+.3,.6,0.)),gaze=((1,.6),(o+.9,.2,(1,0)),(o+1.7,.2,(-1,0))),head=(.2,(o+.3,.5,0.)),fear=(.7,(o+.9,.4,.45)),smile=-.8,arm=((34,-40),(o+1.,.4,(74,-116))),bl=(1.,2.3,4.));[ocot(c,q_,1000,.8,t,mixc('6E8A5A','2E3A54',n*.7)) for q_ in(1400,1680)];q>.6 and question(c,1390,520,250,(T-b-1.2)/.4);c.restore();n>.05 and rainf(c,t,int(190*n),.5,'BFD2F0',-70);vign(c,.3+.45*n);lab(c,[(v(37),'SHELTER, OFF THE TRAIL',74),(b,'WHERE IS THE TRAIL?',80,YE)],T,740)
@shot(v(38)-.2)
def b_search(c,t,T):
    b=v(39)-.1;d=v(40)-.1;e=wd(40,'but a')-.1;n=sm((T-e)/1.);bend(c,t,.25,30*t,.85*n);post(c,380,985,('TRAIL-','HEAD'),1.);T>b-.2 and T<e+.6 and walkers(c,[(560+110*i+60*max(0,T-b),1000-10*(i%2)) for i in range(5)],t,2.1);T<b+.2 and [dot_man(c,640+110*i,1000,2.1,k_,t) for i,k_ in enumerate(('4C9A66','8B5FC4','E8A23E'))]
    T>d and T<e+.6 and hel(c,lerp(-300,2300,(T-d)/(e+.5-d)),360,.7,t)
    if T>e:o=e-T+t;c.save();c.saveLayerAlpha(None,int(255*sm((T-e)/.6)));cam_(c,1.12,900,680);bend(c,t,.2,420,.85);boulder(c,470,1010,760,430,'5A4A5C',44);c.drawPath(ell(660,1016,250,26),pt(NV,.22));pers(c,'bn',t,800,1012,1.25,wz(LO,wet=.3,dirt=.6),crouch=.92,head=.22,gaze=(1,.6),smile=-.9,fear=.3,arm=(34,-40),bl=(o+.8,));c.restore();c.restore()
    vign(c,.25+.5*n);lab(c,[(v(38),'REPORTED MISSING',78),(b,'THE SEARCH BEGINS',78,YE),(d,'AND FROM THE AIR',76),(e,'A SECOND NIGHT',80)],T,740)
@shot(v(41)-.2)
def b_empty(c,t,T):
    b=v(42)-.1;o=b-T+t;q=sm((T-b)/.5);c.save();cam_(c,1.+.02*t,960,620);bend(c,t,.05,520);c.drawPaint(pt('FFE7B0',.18));boulder(c,350,1020,560,300,'C98E68',45);man_k=pers(c,'be',t,640,1016,1.45,wz(LO,dirt=.7),crouch=.9,gaze=((1,.6),(o+.4,.3,(1,.2))),head=(.2,(o+.4,.4,.04)),smile=(-1.,(o+.8,.4,-.1)),fear=.2,arm=((54,-50),(o+.3,.4,(74,-60))),bl=(1.,2.4,4.3,5.6));c.restore()
    if q<1:
        for i,(x,s_) in enumerate(((1200,'NO FOOD'),(1580,'NO WATER'))):
            k=back((T-wd(41,('no food','no water')[i])+.15)/.35)*(1-q)
            if k<=0:continue
            panel(c,x,560,330,380,k);c.save();c.translate(x,560);c.scale(k,k)
            if i==0:fill(c,smooth([(-90,-70),(90,-70),(78,90),(-78,90)],40),'E8A23E',9,.2);c.drawPath(poly([(-92,-72),(-60,-40),(-28,-76),(4,-38),(36,-74),(64,-40),(92,-72)],False),ln('FBE7A0',9))
            else:rr(c,-46,-90,92,200,24,pt('BFE6F5'));rr(c,-24,-124,48,38,8,pt('E0523A'))
            c.restore();crossed(c,x,560,130*min(1,k),10,'E0453A');label(c,s_,x,800,k-.2 if q==0 else -1,54)
    for i,(x,w_,s_) in enumerate(((1200,'an emergency','EMERGENCY BLANKET'),(1600,'a flashlight','FLASHLIGHT'))):
        k=back((T-wd(42,w_)+.15)/.35);panel(c,x,540,380,380,k)
        if k<=0:continue
        c.save();c.translate(x,540);c.scale(k,k);z=4*sin(t*2)
        if i==0:c.scale(.72,.72);fill(c,poly([(-190,-130+z),(150,-160+z),(210,150+z),(-150,180+z)]),'E9B93C',12,.2);[c.drawLine(-190+j*85,-130-j*8+z,-150+j*90,180-j*8+z,ln('FBE7A0',6)) for j in(1,2,3)]
        else:c.translate(-20,0);c.rotate(-14);c.scale(.62,.62);c.drawPath(poly([(96,-50),(270,-130),(270,130),(96,50)]),pt('FFF0B0',.8));fill(c,poly([(-190,-34),(40,-34),(96,-60),(96,60),(40,34),(-190,34)]),'3A4468',9,.25);rr(c,-90,-46,60,20,8,pt('E0453A'))
        c.restore();label(c,s_,x,790,T-wd(42,w_)-.1,42,bg=YE)
    vign(c,.35)
@shot(v(43)-.2)
def b_climb(c,t,T):
    c.save();cam_(c,1.04+.03*t,960,560);bend(c,t,0.,640);g=lambda x:1010-.34*(x-200)+12*sin(x*.013);c.drawPath(poly([(-60,1300)]+[(x,g(x)) for x in range(-60,2020,40)]+[(2020,1300)]),pt('D9A878'));c.drawPath(poly([(x,g(x)) for x in range(-60,2020,40)],False),ln('F3D7A8',14));[agave(c,x,g(x)+6,.6) for x in(260,1180,1700)];x0=420;pers(c,'bc',t,x0,lambda x:g(x)+6,1.05,LO,w=(0,520,0,7.),lean=.24,head=.02,smile=-.2,gaze=(1,-.5),arm=None,bl=(1.6,3.3,5.)) if 0 else pers(c,'bc',t,x0,lambda x:g(x)+6,1.05,wz(LO,dirt=.85,tear=.5),w=(0,560,0,8.),lean=.24,smile=-.2,gaze=(1,-.5),bl=(1.6,3.3,5.));c.restore();vign(c,.35);lab(c,[(v(43),'HE DECIDES TO CLIMB',78,YE),(wd(43,'back up'),'BACK TOWARD THE TRAIL',74)],T,740)
@shot(v(44)-.2)
def b_found(c,t,T):
    b=v(45)-.1;o=b-T+t;c.save();cam_(c,1.18-.02*t,960,640);bend(c,t,0.,760);trail(c,'F3D7A8');pers(c,'bf',t,820,1014,1.3,wz(LO,dirt=1.,tear=.6,scratch=.8),fear=(.5,(.5,.4,0.)),joy=(0.,(.6,.4,1.)),arm=((40,-20),(.7,.4,(60,-160)),(2.6,.5,(40,-20))),gaze=(1,0),bl=(1.3,3.6));[pers(c,'bt%d'%i,t,1500+250*i,1014,1.35,SR_[i],f=-1,w=(0,-300,0,2.6),joy=(0.,(1.,.4,.9)),bl=(1.6+i,4.)) for i in(0,1)];c.restore();vign(c,.2);lab(c,[(v(44),'FOUND BY A TEAM ON FOOT',72),(b,'IN GOOD CONDITION',84,GR)],T,740)
