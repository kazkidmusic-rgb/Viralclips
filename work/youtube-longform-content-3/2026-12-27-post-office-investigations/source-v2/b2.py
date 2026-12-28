from y import *
from b1 import tagp,spk,office,judge,house
# ================================================================ 7 Marbury
card(ve(43)+.95,7)
def marb(c,t):
    sky(c,[(0,'8FCFE6'),(420,'DCEFEF')]);clouds(c,t,12,120,n=4);wavy(c,600,'7FA868',16,.004,.6);[(c.drawPath(tube([(x,720),(x+4,560)],[13,10]),pt('6B4A34')),c.drawCircle(x,500,86,pt('5E9450')),c.drawCircle(x-50,540,60,pt('6BA35A'))) for x in(80,1180,1840)];rect(c,-20,700,1960,400,'9AC07A');rect(c,-20,880,1960,240,'8A8F98');[rect(c,i*230-(0),978,120,12,'F3E3A8') for i in range(9)]
@shot(v(44)-.2)
def marbury(c,t,T):
    b=v(45)-.1;d=v(46)-.1;marb(c,t);usps(c,640,860,1.05,t);who(c,'en',t,960,900,1.15,ENN,1,fear=(0.,(b-T+t,.4,.7)),arm=((40,-20),(b-T+t+.4,.4,(84,-120)),(b-T+t+1.6,.4,(60,-60)),(b-T+t+2.3,.4,(90,-110))),arm2=((30,-20),(b-T+t+1.,.4,(70,-90))));u=sm((T-b-.5)/2.);x=lerp(2300,1500,u);T>b and police30(c,x,985,1.15,t,x,fx=-1);label(c,'MARBURY, MARYLAND · 2009',800,120,t-.2 if T<b else -1,70);label(c,'A REPORTED ROBBERY',800,120,T-wd(45,'reports') if T<d else -1,84,bg=YE);label(c,'GILBERT ENNIS, POSTMASTER',800,120,T-d,66)
def inside(c,t):
    room(c,t,'C9D6DE','BFCDD6','7E8791',820,140);[[rr(c,90+i*92,190+j*92,80,80,5,pt('8FA3B5')),] and [c.drawCircle(152+i*92,232+j*92,6,pt('E8C27A'))] for i in range(6) for j in range(4)];rr(c,760,230,560,90,10,pt('2F5EA8'));text(c,'POST OFFICE',1040,296,62,'FFFFFF');rr(c,1440,250,330,570,8,pt('5E6C84'));rr(c,1470,280,270,250,6,pt('BFE0EE'));c.drawCircle(1735,570,12,pt('E8C27A'))
@shot(v(47)-.2)
def look(c,t,T):
    a=v(48)-.1;b=v(49)-.1;A,B=a-T+t,b-T+t;inside(c,t);who(c,'e2',t,1500,1060,1.6,ENN,-1,fear=(.5,(B+.4,.3,1.)),arm=((70,-80),(.8,.4,(90,-120)),(1.8,.4,(60,-60)),(2.8,.4,(92,-110)),(A,.4,(44,-30))),arm2=((40,-30),(1.3,.4,(80,-90)),(A,.4,(36,-24))),head=(0.,(B+.5,.4,.12)))
    G1=((1,.2),(A,.3,(1,-.8)),(A+.7,.3,(1,.8)),(B,.3,(1,0)))
    who(c,'o1',t,390,1060,1.6,OIG,1,focus=.8,head=(0.,(A,.35,-.16),(A+.7,.35,.18),(B+.2,.35,0.)),lean=(.02,(B+.3,.5,.12)),gaze=G1,arm=((76,-86),),arm2=((60,-90),));who(c,'o2',t,720,1070,1.6,SHE,1,focus=.8,head=(0.,(A+.2,.35,.18),(A+.9,.35,-.16),(B+.3,.35,0.)),lean=(.02,(B+.4,.5,.12)),gaze=G1,arm=((50,-30),(B+.2,.4,(64,-160))));rr(c,470,868,74,94,6,pt('F6E7C4'));[rect(c,482,888+16*i,48,5,'8A7A66') for i in range(4)]
    label(c,'USPS OFFICE OF INSPECTOR GENERAL',400,300,t-.5 if T<a else -1,42);label(c,'COUNTY SHERIFF’S OFFICE',760,392,t-1.6 if T<a else -1,42);label(c,'THEY LOOK AROUND',800,120,T-a if T<b else -1,68);label(c,'THEN AGAIN',800,120,T-b,76,bg=YE)
def piece(c,x,y,s,h,knob,r=0.):
    G(c,x,y,s,r);p=skia.Path();p.moveTo(-150,-120);p.lineTo(150,-120);p.lineTo(150,-34)
    if knob=='o':p.cubicTo(230,-84,230,84,150,34)
    p.lineTo(150,120);p.lineTo(-150,120);p.lineTo(-150,-120);p.close();fill(c,p,h,10,.16);c.restore()
@shot(v(50)-.2)
def nofit(c,t,T):
    b=wd(50,"don't")-.1;dots(c,'2F7F8A','388A95',t);n=T-b;u=sm(t/1.);hit=abs(sin(max(0,n)*7))*math.exp(-max(0,n)*1.6)*46 if n>0 else 0;x1=lerp(260,650,u)-hit;x2=lerp(1660,1200,u)+hit*.8;piece(c,x1,570,1.2,'FFCD40','o');piece(c,x2,570,1.2,'E77C8A','o',180);text(c,'WHAT HE',x1-20,555,60,NV);text(c,'SAYS',x1-20,625,60,NV);text(c,'WHAT THEY',x2+20,555,60,NV);text(c,'FIND',x2+20,625,60,NV);n>.3 and cross_(c,928,840,70,(n-.3)/.35);label(c,'IT DOESN’T FIT',800,120,n,80,bg=YE)
@shot(v(51)-.2)
def himself(c,t,T):
    b=wd(51,'and the thief')-.1;B=b-T+t;inside(c,t);who(c,'o3',t,330,1060,1.6,OIG,1,focus=.8,head=(0.,(B,.4,0.)),arm=((60,-110),(B+.5,.4,(112,-104))));who(c,'o4',t,640,1070,1.6,SHE,1,focus=.8,arm=((40,-20),(B+.7,.4,(112,-104))));who(c,'e3',t,1420,1060,1.65,ENN,-1,fear=(.6,(B,.3,1.),(B+1.8,.5,.2)),sad=(0.,(B+1.8,.5,1.)),head=(0.,(B+1.7,.6,.3)),lean=(0.,(B,.3,-.12),(B+1.8,.5,.08)),gaze=(1,(0)));u=sm((T-b)/1.1);T<b and [question(c,960+130*i,430-50*(i%2),130,(t-.4-.3*i)/.35) for i in range(-1,2)];
    if u>0:P_=[(700,430),(960,330),(1240,350),(1415,440)];dashp(c,P_,u,RD,14);u>.97 and spk(c,1420,440,34,RD)
    label(c,'LOOKING FOR A THIEF...',800,120,t-.2 if T<b else -1,68);label(c,'...WHO CALLED THEM HIMSELF',800,120,T-b,66,bg=YE)
@shot(v(52)-.2)
def nine(c,t,T):
    b=v(53)-.1;d=wd(53,'and he had')-.1;dots(c,'2B3A66','33447A',t);who(c,'e4',t,400,1060,1.75,ENN,1,sad=1.,head=.24,lean=.08,gaze=(1,.7));sheetst(c,1140,520,.62,3,2,-3) if T<b else None;T<b and stamp(c,'GUILTY',1140,520,T-wd(52,'pleaded'),130);label(c,'STEALING STAMPS',1140,850,T-wd(52,'to stealing') if T<b else -1,70)
    if T>b:
        for i in range(9):cal(c,820+(i%5)*190,400+(i//5)*200,.6,str(i+1),'MONTH',back((T-b-.1-.12*i)/.3))
        T>d and tagp(c,1180,840,'PAY BACK: $59,958',back((T-d)/.35),YE);label(c,'NINE MONTHS IN PRISON',800,120,T-b-.5,70)
# ================================================================ 6 the will
card(ve(53)+1.05,6)
def farm(c,t,dusk=0.):
    f=lambda a,b:mixc(a,b,dusk);sky(c,[(0,f('8FBFD6','4A4A7E')),(300,f('C9DDE0','A86A7A')),(520,f('F3E3C0','F0A868'))]);clouds(c,t,8,140,n=3);wavy(c,560,f('8EA6A0','5A5070'),30,.003,.4);wavy(c,660,f('A3B870','6E6248'),18,.004,1.2);rect(c,-20,760,1960,400,f('8FAE5E','5E5A40'));[c.drawPath(poly([(960+(i-6)*70,760),(960+(i-6)*330,1100)],False),ln(f('7E9A50','524E38'),8)) for i in range(13)]
    G(c,560,800);rect(c,-250,-300,500,300,'F3EBDC');[c.drawLine(-250,-30-34*i,250,-30-34*i,ln('DDD2BE',4)) for i in range(8)];fill(c,poly([(-300,-290),(300,-290),(220,-440),(-220,-440)]),'5A4650',10,.2);rect(c,120,-520,56,110,'9A5A48');[(rr(c,q,-250,70,92,4,pt('FFE3A0' if dusk>.4 else '8FB4C4')),c.drawLine(q+35,-250,q+35,-158,ln('F3EBDC',5))) for q in(-210,-90,20,140)];rr(c,-44,-140,88,140,4,pt('6B4A3A'));rect(c,-280,-150,560,16,'DDD2BE');[rect(c,q,-140,14,140,'E8DECB') for q in(-270,-150,140,258)];c.restore()
NIE=[cl('3A3A48','2A2A34','C9C4BC','F0BFA0',hk='bowler',hat='23233A'),cl('4A3E4A','2E2A34','5B4334','E9B592'),cl('3E4656','2A2E3A','8A5636','F0BFA0')]
@shot(v(54)-.2)
def farmer(c,t,T):
    b=v(56)-.1;d=wd(56,'and nobody')-.1;farm(c,t);[who(c,'nf%d'%i,t,1050+i*230,1010,1.35,q,(1,-1,-1)[i],sad=(1.,(d-T+t,.5,.3)),curious=(0.,(d-T+t+.3*i,.4,.9)),head=(.24,(d-T+t+.2*i,.4,.02)),arm=((36,-20),(d-T+t+.4*i,.4,(60,-140)),(d-T+t+1.2+.3*i,.4,(70,-40)))) for i,q in enumerate(NIE)];label(c,'VIRGINIA · 1912',800,120,t-.2 if T<v(55)-.1 else -1,76,bg=YE);label(c,'GEORGE NICHOLAS HAS DIED',800,120,T-v(55) if T<b else -1,64)
    if T>b:q=back((T-d)/.35);label(c,'NO CHILDREN',800,120,T-b if T<d else -1,72);label(c,'NO WILL',800,120,T-d,84,bg=YE);q>0 and (G(c,1290,330,q),c.drawRect(skia.Rect.MakeXYWH(-90,-120,180,240),ln_('FFFFFF',9,(24,18))),question(c,0,40,170,1.),c.restore())
def study_(c,t,L=0.):
    room(c,t,'7A5A50','735349','4A342E',830,150);window_(c,1300,170,320,400,lambda c:(rect(c,1280,150,400,460,'2C3A66'),stars(c,t,30)),'3E2A24');rect(c,90,220,460,20,'4A342E');[rr(c,110+i*62,110+(i%3)*10,48,110-(i%3)*10,3,pt(('8A3A3E','3E5E8A','C9973E','4C6E5A')[i%4])) for i in range(7)]
@shot(v(57)-.2)
def paper_(c,t,T):
    b=v(58)-.1;study_(c,t);u=sm((t-.4)/1.3);desk_(c,-20,1960,880);letter(c,lerp(2300,960,u),620,.86,9.,lerp(30,-3,u),1,6,sig=T-b-.6);k=T-b-.1;k>0 and (G(c,952,432,1.,-3),text(c,'WILL',0,0,104*min(1,back(k/.3)),'4A3A34'),c.restore());cal(c,330,480,.95,'WEEKS','LATER',back((t-.3)/.35));label(c,'A PAPER TURNS UP',800,120,t-1.2 if T<b else -1,70);label(c,'“IT’S HIS WILL”',800,120,T-b,74,bg=YE)
@shot(v(59)-.2)
def ella(c,t,T):
    b=v(60)-.1;study_(c,t);z=lerp(1.,1.18,sm((T-b)/1.6));cam_(c,z,960,560);letter(c,560,640,1.05,9.,-4,sig=9.,head=True);q=sm((t-.7)/.6);rect(c,380,560,380*q,60,YE,.55);silh(c,1330,1010,1.9,q=T>b,t=T-b);c.resetMatrix();label(c,'ELLA McCLENDON',800,120,T-wd(59,'Ella')+.1 if T<b else -1,76,bg=YE);label(c,'WHO IS SHE?',800,120,T-b,80,bg=YE)
@shot(v(61)-.2)
def suspected(c,t,T):
    b=v(62)-.1;study_(c,t);desk_(c,-20,1960,900);G(c,560,650);rr(c,-280,-330,560,640,18,pt('4E6A5A'));rr(c,-250,-300,500,580,8,pt('FFF8E6'));text(c,'THEIR OWN',0,-180,76,'4E6A5A');text(c,'HISTORY',0,-96,76,'4E6A5A');k=T-wd(61,'poison')+.1;[scrib(c,-200,-10+56*i,380,9.,i+4) for i in range(5) if i not in(1,2)];rect(c,-222,30,444*sm(k/.4),88,YE,.75);k>0 and text(c,'POISON SUSPECTED',0,92,60,'4A3A34');c.restore()
    wallclock(c,960,380,t);silh(c,1330,880+3*sin(t*1.7),1.35,q=False);label(c,'ACCORDING TO THE INSPECTORS',800,120,t-.3 if T<b else -1,58);T>b and stamp(c,'NEVER CONVICTED',1330,640,T-wd(62,'never'),92,'2F7F5A');label(c,'NOT CONVICTED OF HIS DEATH OR WILL FRAUD',800,120,T-b-.3,58,bg='BDF0C8')
@shot(v(63)-.2)
def holds(c,t,T):
    b=v(64)-.1;d=v(65)-.1;court(c,t);judge(c,t);gavel(c,1240,516,T-b-.3,1.);x=560;letter(c,x,560,.62,9.,2*sin(t),sig=9.,head=True)
    if b<T<d:u=sm((T-b-.4)/.7);hand(c,lerp(-200,300,u),620,.8,1,'E9B592');hand(c,lerp(1400,830,u),660,.8,-1,'F0BFA0',cuff='4E5A54')
    if T>d:[bill(c,240+i*36,900-14*i,.9,-8+4*i) for i in range(5)];question(c,760,930,190,(T-d-.4)/.35)
    label(c,'A VIRGINIA COURT LOOKS AT IT',800,120,t-.2 if T<b else -1,62);label(c,'WHO MAY HOLD THE PAPER',800,120,T-b if T<d else -1,66,bg=YE);label(c,'WHO GETS THE MONEY: NOT DECIDED',800,120,T-d,60)
@shot(v(66)-.2)
def checks(c,t,T):
    b=v(67)-.1;d=v(68)-.1;dots(c,'3A4A7E','43548C',t)
    if T<d:
        T<b and (silh(c,960,960,1.7,q=False),bars(c,620,230,680,740*sm((t-1.)/.5)));label(c,'A LATER, SEPARATE CASE',800,120,T-wd(66,'but')+.1 if T<b else -1,64)
        if T>b:[check_(c,560+i*400,500+(i%2)*170,1.15,-6+5*i,back((T-b-.2*i)/.35)) for i in range(3)];stamp(c,'FORGED',960,600,T-wd(67,'forged'),150);label(c,'FORGED CHECKS',800,120,T-wd(67,'forged'),74,bg=YE)
    else:[cal(c,330+315*i,560,1.05,str(i+1),'YEAR',back((T-d-.16*i)/.32)) for i in range(5)];label(c,'FIVE YEARS',800,120,T-d,84,bg=YE)
@shot(v(69)-.2)
def unknown(c,t,T):
    b=v(70)-.1;study_(c,t);desk_(c,-20,1960,900);letter(c,1240,600,.8,9.,-3,sig=9.,head=True);question(c,1240,650,360,(t-.4)/.4,);ex(c,('uk',1),t,430,g=1060,s=1.7,pose=P(curious=(1.,(b-T+t+.4,.4,.3)),head=.1,arm=((70,-150),(b-T+t,.4,(86,-80))),arm2=((40,-20),(b-T+t,.4,(70,-84))),gaze=(1,.1)));label(c,'WHERE DID IT COME FROM?',800,120,t-.2 if T<b else -1,66);label(c,'OUR SOURCES DON’T SAY',800,120,T-b,70,bg=YE)
# ================================================================ 5 the diner
card(ve(70)+1.2,5)
def diner(c,t,z=0):
    room(c,t,'E6C9A0','DEBE92','7A4E3A',830,140);window_(c,130,170,480,360,lambda c:(rect(c,110,150,520,400,'C9DCE0'),rect(c,110,400,520,200,'A89A8A'),[rect(c,130+i*150,230-(i%2)*30,120,320,('B5785A','A8685A')[i%2]) for i in range(4)]),'7A4A2E');z or (rr(c,780,300,320,96,8,pt('C8344A')),text(c,'DINER',940,370,74,'FFF3DA'));rr(c,1500,230,280,600,8,pt('7A4A2E'));rr(c,1530,260,220,270,6,pt('BFE0EE'));c.drawCircle(1540,570,13,pt('E8C27A'));shelf(c,760,480,420,lambda c,x,y,i:(rr(c,x-22,y-44,44,44,8,pt(('F4F6F8','E77C8A','9CD0EA')[i%3]))),6)
def plate_(c,x,y,s,eggs=True):G(c,x,y,s);c.drawPath(ell(0,0,100,24),pt('FFFFFF'));c.drawPath(ell(0,-3,76,16),pt('E3E8EE'));eggs and [(c.drawPath(ell(q,-8,34,13),pt('FFFFFF')),c.drawPath(ell(q+2,-13,13,9),pt('FFB52E'))) for q in(-30,30)];c.restore()
def cup(c,x,y,t,s=1.):steam(c,x,y-50*s,t,4,14,90,.4,.5,int(x));rr(c,x-26*s,y-52*s,52*s,52*s,8,pt('F4F6F8'));c.drawCircle(x+32*s,y-28*s,13*s,ln('F4F6F8',7*s))
def stool(c,x,y):rect(c,x-8,y-150,16,150,'8A929C');rr(c,x-52,y-172,104,30,14,pt('C8344A'));rr(c,x-44,y-10,88,14,7,pt('6A7280'))
def counter(c,x0=520,x1=1330,y=800):rect(c,x0,y,x1-x0,300,'B5463E');rect(c,x0-24,y-14,x1-x0+48,30,'F3E3C8');[rect(c,x0+30+i*90,y+30,14,260,'C9584E') for i in range(int((x1-x0)//90))]
@shot(v(71)-.2)
def stop(c,t,T):
    b=wd(72,'so he')-.1;diner(c,t);W=(0,760,b-T+t-1.2,b-T+t+1.6);who(c,'c1',t,1580,1050,1.45,CALL,-1,w=(0,640,b-T+t-1.6,b-T+t+1.6),smile=.4);who(c,'c2',t,1880,1060,1.45,PAL,-1,w=(0,700,b-T+t-1.6,b-T+t+1.6),joy=.6);counter(c,300,700,870);cup(c,420,858,t);label(c,'ST. LOUIS · 1912',800,120,t-.2 if T<v(72)-.1 else -1,78,bg=YE);label(c,'DANIEL CALLAHAN AND A FRIEND',800,120,T-v(72),60);recon(c,t-1.)
@shot(v(73)-.2)
def wanted(c,t,T):
    b=v(74)-.1;d=v(75)-.1;e=v(76)-.1
    if T<d:
        dots(c,'5B3A3A','654242',t);k=back((t-.05)/.35);G(c,620,600,k,-3);rr(c,-270,-360,540,740,8,pt('F0DDB0'));text(c,'WANTED',0,-250,130,'5B3A2A');rect(c,-190,-210,380,400,'D9BE88');c.save();c.clipRect(skia.Rect.MakeXYWH(-190,-210,380,400));silh(c,0,200,1.15,'5B4334',False,False);c.drawPath(smooth([(-84,-140),(-70,-190),(0,-206),(74,-190),(90,-140),(0,-130)],40),pt('4A3428'));c.restore();text(c,'D. CALLAHAN',0,280,70,'5B3A2A');c.restore()
        T>b and (usps(c,1370,860,.8,t,h='A85A48'),stamp(c,'ROBBED',1370,560,T-wd(74,'was robbed'),110),label(c,'ONE YEAR EARLIER',1370,300,T-b,60));
    else:
        m=Mp(-44,43,17.);atlantic(c,m);A,B=m(-90.2,38.6),m(-.1,51.5);P_=[A,m(-74,40.6),(960,380),m(-8,49.8),B];u=sm((T-d-.2)/2.6);q=dashp(c,P_,u);q is not None and u<1 and steamship(c,*q,.6,t);city(c,m,-90.2,38.6,'ST. LOUIS',T-d,70);city(c,m,-.1,51.5,'LONDON',T-d-1.8,-40);T<e and stamp(c,'CAUGHT',800,820,T-wd(75,'there he'),120);T>e and stamp(c,'GOT AWAY',800,820,T-e,130,'2F5EA8')
    label(c,'A WANTED MAN',800,120,t-.1 if T<d else -1,76,bg=YE)
def seated(c,key,t,x,cols,f=1,**p):return who(c,key,t,x,960,1.5,cols,f,**p)
@shot(v(77)-.2)
def back_(c,t,T):
    b=wd(77,'sitting')-.1;z=lerp(1.,1.25,sm((t-.4)/3.2));cam_(c,z,lerp(960,900,(z-1)/.25),650);diner(c,t,1);seated(c,'c3',t,640,CALL,1,smile=.7,arm=((86,-46),(1.4,.5,(80,-120)),(2.4,.5,(86,-46))));who(c,'c4',t,1180,960,1.5,PAL,-1,joy=.8,arm=((84,-44),(.8,.5,(80,-90)),(1.8,.5,(84,-44))));counter(c);plate_(c,1040,784,.8);cup(c,780,784,t);c.resetMatrix();label(c,'BACK IN THE SAME CITY',800,120,t-.2,72,bg=YE)
@shot(ve(77)+1.2)
def other(c,t,T):
    b=v(79)-.1;diner(c,t);z=lerp(1.,1.3,sm((T-b)/1.));cam_(c,z,lerp(960,1000,(z-1)/.3),680);who(c,'i1',t,430,960,1.5,INS12,1,curious=(0.,(b-T+t,.4,1.)),arm=((80,-50),(.6,.5,(74,-140)),(1.4,.5,(80,-50))),head=(.14,(b-T+t,.4,.04)),gaze=(1,(.5)));seated(c,'c5',t,1000,CALL,1,smile=.6,arm=((86,-46),));who(c,'c6',t,1420,960,1.5,PAL,-1,joy=.7,arm=((84,-44),));counter(c,480,1400);plate_(c,600,784,.75,False);cup(c,1120,784,t);plate_(c,1290,784,.8);c.resetMatrix();label(c,'SOMEBODY ELSE...',440,195,t-.4 if T<b else -1,56);label(c,'HE LOOKS AT THE HAND',800,120,T-b,70)
@shot(ve(79)+.35)
def finger(c,t,T):
    b=v(81)-.1;d=wd(81,"because")-.1
    if T<b+.25:
        c.drawPaint(pt('F3E3C8'));[c.drawLine(-20,180+210*i,1940,180+210*i,ln('E3D0AE',7)) for i in range(5)];z=lerp(1.,1.22,sm(t/3.));cam_(c,z,960,600);c.drawCircle(1290,520,150,pt('FFFFFF'));c.drawCircle(1290,520,112,pt('6B4226'));c.drawCircle(1290,520,112,ln('E3E8EE',12));hand(c,860,620,2.1,1,missing=True);q=sm((T-v(80)-.8)/.4);q>0 and c.drawPath(ell(1000,474,92,76),ln_('E0453A',13,(30,22),q));c.resetMatrix();label(c,'ONE FINGER IS MISSING',800,120,T-v(80),74,bg=YE)
    else:
        cam_(c,1.7,520,700,760,620);diner(c,t,1);u=T-b-.25;who(c,'i2',u,430,960,1.5,INS12,1,awe=(1.,(1.4,.5,0.)),focus=(0.,(1.4,.5,1.)),head=.04,arm=((80,-50),),gaze=(1,.2));counter(c,480,1400);plate_(c,600,784,.75,False);c.resetMatrix();T<d+0 and [spk(c,1240+100*i,330+60*(i%2),40*back((u-.1-.1*i)/.3),YE) for i in range(3)];label(c,'HE KNOWS THAT HAND',800,120,u if T<d else -1,72);label(c,'HE’S A POSTAL INSPECTOR',800,120,T-d,70,bg=YE)
@shot(v(82)-.2)
def calm(c,t,T):
    a=v(83)-.1;b=v(84)-.1;d=wd(84,'and he walks')-.1;D=d-T+t;A=a-T+t;diner(c,t);seated(c,'c7',t,1000,CALL,1,smile=.6,arm=((86,-46),(2.,.5,(80,-120)),(3.,.5,(86,-46))));who(c,'c8',t,1330,960,1.5,PAL,-1,joy=.8,arm=((84,-44),(1.,.5,(80,-90)),(2.2,.5,(84,-44))));counter(c,480,1400);T<d and plate_(c,600,784,.75,False);cup(c,1120,784,t);plate_(c,1210,784,.75)
    who(c,'i3',t,390,1050,1.55,INS12,1,w=(0,1330,D,D+2.6),focus=.7,arm=((84,-64),(A,.35,(78,-146)),(A+.6,.35,(84,-64)),(A+1.,.35,(78,-146)),(A+1.5,.35,(40,-20))),head=(.1,(D,.3,0.)));label(c,'SO WHAT DOES HE DO?',800,120,t-.1 if T<a else -1,70);label(c,'HE FINISHES HIS FOOD',800,120,T-a if T<b else -1,70);label(c,'AND WALKS OUT',800,120,T-d,74,bg=YE)
@shot(ve(84)+.9)
def waitdoor(c,t,T):
    b=v(85)-.1;B=b-T+t;z=lerp(1.,1.12,sm(t/2.6)) if T<b else 1.12;cam_(c,z,lerp(960,1000,(z-1)/.12),620);diner(c,t);o=sm((T-b-.1)/.4);o>0 and (rect(c,1500,230,280,600,'BFD8E0'),rect(c,1500,560,280,270,'A89A8A'),rr(c,1500-40*o,230,280*(1-o)+40,600,6,pt('8A5636')))
    seated(c,'c9',t,760,CALL,-1 if T<b+1.2 else 1,smile=(.8,(B+1.2,.25,0.)),fear=(0.,(B+1.2,.25,1.)),arm=((86,-46),(.7,.4,(80,-120)),(1.8,.4,(86,-46)),(B+1.3,.3,(60,-130))),arm2=((40,-20),(B+1.3,.3,(80,-140))));who(c,'ca',t,430,960,1.5,PAL,1,joy=(.8,(B+1.4,.3,0.)),fear=(0.,(B+1.4,.3,.8)),arm=((84,-44),(1.2,.5,(80,-90)),(2.,.5,(84,-44))));counter(c,520,1100) if 0 else counter(c,480,960);plate_(c,600,784,.75);cup(c,690,784,t)
    if T>b:[who(c,'q%d'%i,t,2050+i*170,1050,1.5,q,-1,w=(0,560,B,B+2.2),focus=.9,arm=((40,-20),(B+2.2,.35,(104,-104) if i==0 else (44,-30)))) for i,q in reversed(list(enumerate((INS12,COP,COP2))))]
    c.resetMatrix();label(c,'WITH TWO POLICEMEN',800,120,T-wd(85,"and he's"),74,bg=YE)
@shot(v(86)-.2)
def ocean(c,t,T):
    b=v(87)-.1;d=wd(87,'and he')-.1
    if T<b:
        diner(c,t);X=(0,720,.2,4.2);[who(c,'oc%d'%i,t,1000-i*230,1050,1.5,q,1,w=X,sad=1. if i==1 else 0.,head=.26 if i==1 else 0.) for i,q in enumerate((COP,CALL,COP2))];stamp(c,'CONVICTED',620,480,T-wd(86,'and later'),120)
    else:
        m=Mp(-44,43,17.);atlantic(c,m);A,B=m(-90.2,38.6),m(-.1,51.5);dashp(c,[B,m(-8,49.8),(960,380),m(-74,40.6),A],sm((T-d+.3)/1.6),YE);city(c,m,-90.2,38.6,'THAT CITY',T-b,80);city(c,m,-.1,51.5,'LONDON',T-b,-40);label(c,'A WHOLE OCEAN',800,560,T-b-.3 if T<d else -1,80);label(c,'...AND HE CAME BACK',800,120,T-d,76,bg=YE)
@shot(v(88)-.2)
def eggs(c,t,T):
    b=v(89)-.1;d=wd(89,'and the friend')-.1;B=b-T+t;dots(c,'2F7F8A','388A95',t)
    if T<d:who(c,'ea',t,560,1040,1.8,CALL,1,curious=.5,arm=((60,-140),(B,.35,(112,-108))),lean=(0.,(B,.35,.1)));who(c,'eb',t,1340,1040,1.8,PAL,-1,joy=(.6,(B+.1,.3,0.)),fear=(0.,(B+.1,.3,.8)),lean=(0.,(B+.1,.3,-.1)),arm=((40,-20),(B+.2,.35,(70,-140))));label(c,'WHOSE FAULT WAS IT?',800,120,t-.2 if T<b else -1,72);label(c,'HIS FRIEND’S',800,120,T-b,76)
    else:u=back((T-d)/.4);plate_(c,960,640,5.*max(.01,u)+.15*sin(t*2));steam(c,960,560,t,7,300,300,.4,1.,9);label(c,'AND THE FRIED EGGS',800,120,T-d,80,bg=YE)
# ================================================================ 4 fruit
card(ve(89)+1.05,4)
FR=[cl('C9584E','3A3440','2B1D2E','E0B08E',hk='cap',hat='5B4A3E',mo='2B1D2E'),cl('4C8A66','2E3448','3A2A22','D9A583',hk='cap',hat='4A5468'),cl('C9973E','33384A','4A3226','E9B592',hk='bowler',hat='3A3440')]
def fruit(c,t,L=1.):
    sky(c,[(0,'8FCFE6'),(300,'DCEFEF')]);[(rect(c,x,200,w,660,h),[[rr(c,x+40+a*120,250+j*150,64,92,4,pt('5E6E84' if L>.5 else '1E2444')) for a in range(int(w//130))] for j in range(2)]) for x,w,h in((-20,420,'B5785A'),(1520,440,'C99A72'))];rect(c,400,130,1120,730,'9A6A52');rr(c,520,170,880,110,10,pt('FFF3DA'));text(c,'FRUIT',960,254,92,'3E7A4E')
    [c.drawPath(poly([(420+i*108,300),(528+i*108,300),(528+i*108+14,420),(420+i*108-14+14,420)]),pt('E0453A' if i%2 else 'FFF6E6')) for i in range(10)];rect(c,470,420,980,440,'3A2A34');rect(c,-20,858,1960,300,'B9A98E');[c.drawLine(i*220-40,1090,i*220+60,858,ln('A8987E',5)) for i in range(10)]
    [bunch(c,560+i*200,490,1.1) for i in range(5)];crate(c,640,900,340,lambda c:[orange(c,500+i*47,824-12*(i%2),34) for i in range(7)]);crate(c,1010,900,340,lambda c:[bunch(c,890+i*80,822,.8) for i in range(4)]);crate(c,1380,900,300,lambda c:[(c.drawCircle(1260+i*48,824-10*(i%2),32,pt('D23A44' if i%2 else '8CBF4A')),) for i in range(6)])
@shot(v(90)-.2)
def sellers(c,t,T):
    a=v(92)-.1;b=v(93)-.1;fruit(c,t);[who(c,'fr%d'%i,t,x,1050,1.45,q,f,joy=.7,arm=((50,-60),(1.+.4*i,.4,(96,-110)),(2.2+.4*i,.4,(54,-60)),(4.+.4*i,.4,(92,-120)))) for i,(x,q,f) in enumerate(((330,FR[0],1),(960,FR[1],1),(1620,FR[2],-1)))];label(c,'OHIO · 1909',800,90,t-.2 if T<v(91)-.1 else -1,72,bg=YE);T>b and (c.drawPaint(pt('14204A',.55*sm((T-b)/.3))),bunch(c,900,340,4.2*back((T-b)/.4)),label(c,'“THE SOCIETY OF THE BANANA”',900,640,T-b-.2,84,bg=YE))
@shot(ve(93)+1.)
def threat(c,t,T):
    b=v(95)-.1;k=.62*sm((t+.1)/.6);fruit(c,t,0.);c.drawPaint(pt('0F1434',k));u=sm((t-.3)/.5);env(c,960,lerp(1250,620,u),2.3,-5+1.5*sin(t),back_=True,seal='8A1E34');label(c,'BUT PEOPLE WERE GETTING LETTERS',800,120,t-.1 if T<b else -1,60);T>b and stamp(c,'PAY... OR ELSE',960,640,T-b,150)
@shot(v(96)-.2)
def sixteen(c,t,T):
    b=v(97)-.1;d=wd(97,'arrested')-.1
    if T<b:
        dots(c,'5B4334','644B3A',t);panel(c,1260,570,860,680,back(t/.35));P_=[(960,360),(1300,330),(1550,420),(1020,640),(1300,560),(1540,740),(1160,810)];[(c.drawLine(*P_[i],*P_[j],ln(RD,6)) if t>.8+.18*n else 0) for n,(i,j) in enumerate(((0,4),(1,4),(2,4),(3,4),(5,4),(6,4)))];[env(c,x,y,.5,-6+4*i,back((t-.3-.1*i)/.3)) for i,(x,y) in enumerate(P_) if i!=4];q=back((t-2.)/.35);q>0 and (G(c,1300,560,q),bunch(c,0,10,1.5),c.restore());who(c,'ol',t,440,1050,1.75,OLD_,1,focus=1.,arm=((60,-140),(1.6,.4,(112,-120))),lean=(.02,(1.6,.4,.1)));label(c,'INSPECTOR FRANK OLDFIELD',700,110,t-.2,58)
    else:
        dots(c,'2B3A66','33447A',t)
        for i in range(16):
            k=back((T-d-.09*i)/.28);x=230+208*(i%8);y=560+310*(i//8);k>0 and (G(c,x,y,k),rr(c,-88,-130,176,250,10,pt('F0DDB0')),c.save(),c.clipRect(skia.Rect.MakeXYWH(-78,-120,156,200)),rect(c,-78,-120,156,200,'D9BE88'),silh(c,0,84,.55,('5B4334','4A5468','6E4A3A')[i%3],False,False),c.restore(),bars(c,-78,-120,156,200,sm((T-d-.09*i-.4)/.3)),text(c,str(i+1),0,113,36,'5B3A2A'),c.restore())
        label(c,'DECEMBER 1909',800,120,T-b if T<d else -1,70);label(c,'SIXTEEN ARRESTS',800,120,T-d,80,bg=YE)
def oldoffice(c,t):
    room(c,t,'3E4A6A','3A4664','3A2A2E',830,160);window_(c,1300,170,330,390,lambda c:(rect(c,1280,150,400,430,'14204A'),snowfall(c,t,30,a=.7) if 0 else [c.drawCircle(1300+(i*83)%330+8*sin(t+i),170+((t*50+i*47)%390),4,pt('FFFFFF',.8)) for i in range(16)]),'2A2028')
@shot(v(98)-.2)
def ondesk(c,t,T):
    b=v(99)-.1;B=b-T+t;oldoffice(c,t);who(c,'o5',t,520,1060,1.75,OLD_,1,w=(-420,0,.1,2.6),curious=(0.,(3.,.4,.8),(B+.3,.4,0.)),fear=(0.,(B+.4,.4,.9)),head=(0.,(3.,.4,.16)),arm=((40,-20),(B,.45,(100,-100))),arm2=((30,-10),(B,.45,(80,-110))),gaze=(1,.4));desk_(c,900,1960,880);c.drawCircle(1560,700,260,pt('FFD98A',.10));c.drawCircle(1560,700,160,pt('FFD98A',.14));rr(c,1546,760,28,110,4,pt('8A929C'));c.drawPath(poly([(1480,770),(1640,770),(1600,690),(1520,690)]),pt('3E7A4E'));env(c,1190,850,.8,-4,back_=True,seal='8A1E34') if T<b+.3 else env(c,735,610,.6,4,back_=True,seal='8A1E34');label(c,'JANUARY',800,120,T-wd(98,'in January')+.1 if T<b else -1,74);label(c,'THIS ONE’S FOR HIM',800,120,T-b,74,bg=YE)
@shot(v(100)-.2)
def nowhim(c,t,T):
    b=v(101)-.1;oldoffice(c,t);dim(c,.45,760,600,640);cam_(c,lerp(1.,1.12,sm(t/6.)),760,640);who(c,'o6',t,560,1080,1.9,OLD_,1,fear=(.9,(3.2,.6,0.)),focus=(0.,(3.2,.6,1.)),head=(.18,(3.2,.6,.02)),arm=(100,-130),arm2=(82,-108),lean=.04,gaze=(1,(.3)));letter(c,860,680,.6,9.,4,1,5);c.resetMatrix();T<b and stamp(c,'A THREAT',1340,500,t-.2,130);label(c,'NOW HE’D GOT ONE HIMSELF',800,120,T-wd(101,'and now'),66,bg=YE);T>b and [env(c,1330+(i%3)*170,420+(i//3)*170,.55,-8+5*i,back((T-b-.14*i)/.3)) for i in range(6)]
@shot(v(102)-.2)
def broken(c,t,T):
    b=v(103)-.1;fruit(c,t);u=sm((T-b)/.7);u>0 and (rect(c,470,420,980,440*u,'7E858E'),[c.drawLine(470,420+i*30,1450,420+i*30,ln('6A7280',5)) for i in range(int(14*u))]);u>=1 and (label(c,'CLOSED',960,640,T-b-.75,90));who(c,'o7',t,300,1050,1.5,OLD_,1,relief=1.,smile=.6,arm=((40,-20),(b-T+t+.4,.4,(70,-60))));label(c,'IT DIDN’T SAVE THEM',800,90,t-.1 if T<b else -1,70);label(c,'THE MAIN GROUP: BROKEN UP',800,90,T-b,68,bg=YE)
