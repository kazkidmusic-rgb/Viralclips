"""numbers 3, 2 and 1, and the end"""
from fx import *
import ending
YL='F2C230'
wz=lambda K,**z:dict(K,wear=z)
DS=[dict(q,wear=dict(snow=.7,red=.6),short=1,beanie=1,hat=('E0453A','3E78B8','4C9A66')[i],band='FFFFFF') for i,q in enumerate(SUIT)]
# ================================================================ 3 Denali
card(ve(110)+1.4,3)
def climber(c,k,t,x,gy,i,s=1.15,f=1,w=None,wind=(-200,40),**p):return pers(c,k,t,x,gy,s,DS[i],f=f,w=w,hat=True,wind=wind,**p)
def axe(c,x,y,s,r=0.):
    """ice axe, about 65 cm: 140 px beside a person s=1"""
    c.save();c.translate(float(x),float(y));c.rotate(r);c.scale(s,s);c.drawLine(0,20,0,-120,ln('3A4468',9));c.drawPath(ell(0,20,26,7),pt('FFFFFF'));fill(c,poly([(-52,-112),(-8,-128),(40,-124),(40,-112),(6,-110),(-10,-106)]),'9AA6BA',4,.2);c.restore()
@shot(v(112)-.1)
def d_up(c,t,T):
    b=wd(113,'when they')-.1;o=b-T+t;c.save();cam_(c,1.02+.015*t,960,600);dena(c,t);f=ridge(c,980,800);g=lambda x:f(x)+6;X=climber(c,'d1',t,560,g,0,1.2,w=(0,560,0,o),gaze=((1,0),(o-.2,.3,(1,.9))),head=(0.,(o-.2,.4,.2)),lean=.12,bl=(1.3,3.9,6.));Y=climber(c,'d2',t,170,g,1,1.2,w=(0,560,0,o),lean=.12,bl=(2.,5.));c.drawPath(poly(spline([(Y+30,f(Y)-170),((X+Y)/2,f((X+Y)/2)-110),(X-8,f(X)-170)],16),False),ln('E0453A',7));T>b-.6 and axe(c,X+250,g(X+250),1.2,14);T>b and pulse(c,X+262,g(X+250)-70,110,120,T-b-.2);c.restore();blow(c,t,30,'FFFFFF',.7,900);vign(c,.25);lab(c,[(v(112),'2002',84),(v(113),'THOMAS LAEMMLE AND HIS PARTNER',66),(wd(113,'nineteen thousand')-.1,'NEAR 19,500 FEET',78,YE),(b,'AN ABANDONED ICE AXE',72)],T,740)
@shot(v(114)-.2)
def d_yellow(c,t,T):
    b=v(115)-.1;d=v(116)-.1;o=d-T+t;c.save();cam_(c,1.02+.02*t,1000,600);dena(c,t);f=ridge(c,940,880);c.drawPath(poly([(1480,870),(1510,856),(1548,858),(1566,872)]),pt(YL));pulse(c,1524,862,86,56,T-wd(114,'something'));X=climber(c,'dy',t,460,lambda x:f(x)+6,0,1.35,w=(0,560,o,o+4.5),gaze=(1,.05),arm=((40,-20),(.9,.4,(92,-120)),(o-.3,.4,(40,-20))),head=(0.,(.8,.4,.06)),bl=(1.8,4.));c.restore();vign(c,.4);lab(c,[(v(114),'SOMETHING YELLOW',84,YE),(b,'PROBABLY A PIECE OF GEAR',70),(d,'HE GOES TO LOOK',78)],T,740)
def lying(c,x,y,s):
    """a climber in a yellow suit, lying in the snow, seen from the side; face turned away"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);c.drawPath(ell(30,8,240,16),pt(NV,.16));c.drawPath(tube([(60,-26),(150,-52),(224,-14)],[30,25,18]),pt(dk(YL,.2)));c.drawPath(tube([(60,-24),(160,-24),(236,-10)],[30,24,18]),pt(YL));fill(c,smooth([(232,-32),(262,-30),(282,-4),(236,2)],24),'3A4468',4,.2);fill(c,smooth([(-110,-6),(-116,-54),(-60,-78),(50,-66),(90,-30),(70,2)],60),YL,8,.2);c.drawPath(tube([(-70,-50),(-20,-14),(46,-2)],[19,16,13]),pt(dk(YL,.12)));c.drawCircle(54,-4,15,pt('3A4468'));fill(c,ell(-146,-34,38,36),dk(YL,.16),7,.2);[c.drawPath(smooth([(a-w,y_+4),(a-w*.5,y_-7),(a+w*.4,y_-8),(a+w,y_+3),(a,y_+1)],24),pt('F4F8FF')) for a,y_,w in((-146,-66,24),(-60,-76,34),(20,-70,26),(110,-50,28),(196,-34,22))];c.drawPath(smooth([(-184,-4),(-150,-22),(-60,-6),(90,-10),(250,-2),(262,14),(-180,14)],50),pt('F4F8FF'));c.restore()
@shot(v(117)-.25)
def d_person(c,t,T):
    b=v(118)-.1;u=sm((T-b-.3)/2.2);z=lerp(1.9,.95,u);c.save();cam_(c,z if z>1 else 1.+.0*z,960,lerp(840,600,u));dena(c,t,.25);ridge(c,960,930);S=lerp(1.,.42,u);lying(c,1010,950,S);c.restore();blow(c,t,50,'FFFFFF',.7,1100);vign(c,.45);lab(c,[(v(117),'A PERSON',100,YE),(b+.5,'ALONE, AND NOT MOVING',76)],T,740)
@shot(v(119)-.2)
def d_dead(c,t,T):
    b=v(120)-.1;o=b-T+t;c.save();cam_(c,1.22+.03*t,960,740);dena(c,t,.25);ridge(c,960,930);climber(c,'dd2',t,640,966,1,1.15,crouch=.7,head=(.26,(o+.5,.3,.1)),gaze=(1,.8),smile=(-1.,(o+.6,.3,.3)),fear=(.4,(o+.3,.2,.8)),arm=((50,-10),(o+.5,.3,(86,-20))),bl=(1.,2.4));lying(c,1010,962,1.08);climber(c,'dd1',t,1405,966,0,1.15,f=-1,crouch=.7,head=(.26,(o+.3,.3,.04)),gaze=(1,.8),smile=(-1.,(o+.4,.3,.5)),fear=(.3,(o+.2,.2,.7)),arm=((60,0),(o+.3,.3,(84,-30))),bl=(1.5,));u=T-b
    if u>0:
        for j in range(3):q=((u-.1-.9*j));0<q<1.4 and [c.drawCircle(850-46*q-14*i,900-50*q-8*i,(10+22*q)*(1-.2*i),pt('FFFFFF',.85*(1-q/1.4))) for i in range(3)]
    c.restore();vign(c,.6-.25*sm(u/.6));lab(c,[(v(119),'AT FIRST THEY THINK HE’S DEAD',66),(b,'HE’S ALIVE',104,GR)],T,740)
@shot(v(121)-.2)
def d_help(c,t,T):
    b=v(122)-.1;d=v(123)-.1;e=wd(123,'and to')-.1;k=sm((T-b)/.8)*(1-sm((T-d)/1.2));c.save();cam_(c,1.02+.015*t,960,620);dena(c,t,k);f=ridge(c,980,860);(T<d+1.7) and lying(c,1090,f(1090)+8,.42);[dot_man(c,x,f(x)+6,1.55,SUIT[i]['jac'],t) for i,x in((0,950),(1,1240))]
    for i in range(4):x=lerp(-160-110*i,(820,700,580,460)[i],sm((t-.15*i)/3.));dot_man(c,x,f(x)+6,1.55,('8B5FC4','E0453A','4C9A66','3E78B8')[i],t,0,step=t*7 if t<3 else 0)
    if T>d:u=T-d;hx=lerp(2300,1090,sm(u/1.4)) if u<1.9 else lerp(1090,-500,sm((u-1.9)/2.8));hy_=lerp(520,430,sm((u-1.9)/2.));u<1.7 and u>1.1 and c.drawLine(1090,hy_+60,1090,f(1090)-20,ln('3A4468',5));hel(c,hx,hy_,1.3,t,fx=-1,n=0)
    c.restore()
    if T>e:
        q=sm((T-e)/.45);c.saveLayerAlpha(None,int(255*q));c.drawPaint(pt('2A4A7A'));panel(c,960,590,900,620,1.,'CFE3EA');rect(c,540,800,840,70,'8FA2B8');rr(c,680,430,560,372,14,pt('F6F8FB'));[rr(c,722+i*132,j_,84,70,8,pt('6FB7D9')) for i in range(4) for j_ in(560,662) if not(j_==662 and i in(1,2))];rr(c,872,674,176,128,8,pt('3E78B8'));c.drawLine(960,674,960,802,ln('F6F8FB',6));rr(c,900,452,120,88,14,pt('3E78B8'));c.drawPath(poly([(936,472),(936,520)],False),ln('FFFFFF',13));c.drawPath(poly([(984,472),(984,520)],False),ln('FFFFFF',13));c.drawLine(936,496,984,496,ln('FFFFFF',13));c.restore();c.save();c.restore()
    fog(c,t*5,640,.95*k,'E6ECF2',13,12,2.4);T<e+.2 and blow(c,t,int(20+70*k),'FFFFFF',.7,1100);vign(c,.3+.2*k);lab(c,[(v(121),'OTHER CLIMBERS COME TO HELP',70),(b,'CLOUDS SLOW THEM DOWN',74),(d,'OFF THE MOUNTAIN',80,YE),(e,'TO A HOSPITAL',80)],T,740)
@shot(v(124)-.2)
def d_report(c,t,T):
    def board(c,x,y,w,h,k=1.,tag='ENLARGED',bg='22305E'):
        if k<=0:return
        c.save();c.translate(float(x),float(y));c.scale(float(k),float(k));rr(c,-w/2+10,-h/2+14,w,h,30,pt(NV,.25));rr(c,-w/2,-h/2,w,h,30,pt('F4EBD6'));rr(c,-w/2+14,-h/2+14,w-28,h-28,22,pt(bg));c.restore();tag and k>.9 and label(c,tag,x,y+h/2+4,9,40)
    b=v(125)-.1;d=v(126)-.1
    if T<d:
        dots(c,'2B4A5E','325468',t);u=back(t/.4)*(1-sm((T-b)/.35));u>.01 and (board(c,1180,610,700,790,u),__import__('readable').rep(c,1184,612,.98,t,u,'THE REPORT, IN SHORT',[('Denali, 2002',52),('Found: an ice axe',52),('Then: a climber, alive',52),('Other climbers help',52),('Taken to a hospital',52),None,('How well he recovered:',46),('NOT IN THE REPORT',52,'B8332F','FFE27A','NOT IN THE REPORT',1.9)]));k=back((T-b)/.4);k>0 and (panel(c,1180,610,860,520,k),c.save(),clip_(c,1180-414*k,610-244*k,828*k,488*k,20,lambda:(c.translate(1180,610),c.scale(.62*k,.62*k),c.translate(-960,-690),dena(c,t,.5),ridge(c,960,930),lying(c,960,962,.9))),c.restore());pers(c,'dr',t,460,1180,1.9,VIS[0],gaze=(1,.2),arm=((40,-20),(.6,.5,(84,-66))),smile=(-.2,(b-T+t+.4,.5,.4)),bl=(1.4,3.4,5.6));vign(c,.4)
    else:
        u=T-d;c.save();cam_(c,2.0-.9*sm(u/3.),1500,840) if 0 else cam_(c,1.7-.6*sm(u/3.2),lerp(1500,960,sm(u/3.2)),lerp(840,600,sm(u/3.2)));dena(c,t);f=ridge(c,940,880);c.drawPath(poly([(1480,870),(1510,856),(1548,858),(1566,872)]),pt(YL));pulse(c,1524,862,70,46,u);dot_man(c,560,f(560)+6,1.5,SUIT[0]['jac'],t);c.restore();vign(c,.35)
    lab(c,[(v(124),'HOW HE RECOVERED: NOT IN THE REPORT',58),(b,'WITHOUT LAEMMLE: PROBABLY NOT',66),(d,'JUST SOMETHING YELLOW',76,YE)],T,740)
# ================================================================ 2 Mawson
card(ve(126)+1.4,2)
def crev(c,x,w,y,k0='CBDAF2'):
    """a deep crack in the ice, seen from the side, from y down"""
    c.drawPath(poly([(x-w*.55,y-2),(x+w*.55,y-2),(x+w*.42,1300),(x-w*.4,1300)]),pt('3E5C9A'));c.drawPath(poly([(x-w*.55,y-2),(x-w*.36,y+90),(x-w*.44,y+300),(x-w*.3,y+560),(x-w*.4,1300),(x-w*.62,1300),(x-w*.74,y+560),(x-w*.58,y+330),(x-w*.76,y+150),(x-w*.62,y+50),(x-w*.66,y-2)]),pt('9DBBE4'));c.drawPath(poly([(x+w*.55,y-2),(x+w*.38,y+130),(x+w*.46,y+360),(x+w*.32,y+620),(x+w*.42,1300),(x+w*.6,1300),(x+w*.72,y+600),(x+w*.6,y+390),(x+w*.77,y+190),(x+w*.6,y+70),(x+w*.67,y-2)]),pt('86A7D6'));glow(c,x,y+60,w*.9,'DDF0FF',.35)
def cut_(c,y):
    rect(c,-60,y,2040,700,'DCE8F8');rect(c,-60,y,2040,14,'FFFFFF');[c.drawPath(poly(spline([(-60,y+90+i*90),(500,y+80+i*90),(1000,y+98+i*90),(1980,y+84+i*90)],24),False),ln('C2D4EE',6)) for i in range(5)]
def frame_(c,x,y,s,a=-170,b=190):
    """the empty sledge, from a to b along its length"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);c.clipRect(skia.Rect.MakeLTRB(a,-200,b,60));c.drawPath(poly(spline([(-170,0),(120,0),(190,-34)],14),False),ln('5E4634',13));[c.drawLine(q,0,q,-36,ln('5E4634',9)) for q in(-130,-46,60,120)];c.drawLine(-160,-38,140,-38,ln('8A6A4C',14));c.restore()
def saw_(P0):
    """a hand saw: the grip is in the hand and the blade runs through the cut at P0"""
    def f(c,h1,h2):
        h=np.asarray(h1,float);u=nz(np.asarray(P0,float)-h);n=np.array([-u[1],u[0]]);Q=lambda a,b:tuple(h+u*a+n*b);c.drawPath(poly([Q(10,-9),Q(166,-3),Q(168,5),Q(10,15)]),pt('B9C4D2'));[c.drawPath(poly([Q(16+9*i,14.6-.6*i),Q(20.5+9*i,20-.6*i),Q(25+9*i,14.2-.6*i)]),pt('8E9BB0')) for i in range(16)];c.drawPath(tube([Q(-12,-9),Q(8,-10),Q(14,2),Q(8,14),Q(-10,13)],[5.5]*5),pt('7A5C44'));c.drawPath(ell(float(h[0]-u[0]*6),float(h[1]-u[1]*6),10,9),pt('D9A583'));[c.drawLine(*map(float,h-u*9+n*q),*map(float,h+u*1+n*q),ln('B9855F',2.4)) for q in(-3,3)]
    return f
def hsled(c,x,y,s,t=0):
    """half a sledge: about 1.7 m"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);c.drawPath(poly(spline([(-90,0),(60,0),(112,-30)],14),False),ln('5E4634',12));[c.drawLine(q,0,q,-34,ln('5E4634',9)) for q in(-66,46)];c.drawLine(-88,-36,70,-36,ln('7A5C44',12));fill(c,smooth([(-80,-42),(-74,-96),(0,-108),(56,-90),(62,-44)],50),'C9B48A',8,.2);c.drawLine(-10,-44,-6,-104,ln('7A5C44',6));c.restore()
@shot(v(128)-.1)
def m_three(c,t,T):
    b=v(130)-.1;o=b-T+t;c.save();cam_(c,1.02+.015*t,960,765);antar(c,t,0,.5);cut_(c,1002)
    if T>b-.05:crev(c,1390,250,1004)
    X=[hooded(c,'mt%d'%i,t,(330,660,1080)[i],1000,1.1,w=(0,310,0,o),cols=dict(HOOD,jac=('6E7A6A','8A6F52','7A5C5A')[i])) for i in(0,1)];sled(c,X[1]-190,1004,.7) if 0 else None
    if T<b+.05:hooded(c,'mt2',t,1080,1000,1.1,w=(0,310,0,o),cols=dict(HOOD,jac='7A5C5A'))
    else:
        u=T-b;u<.75 and (c.save(),c.translate(0,900*u*u+40*u),hooded(c,'mt2f',t,1390,1000,1.1,cols=dict(HOOD,jac='7A5C5A'),shade=False,pose=P(arm=(84,-170),arm2=(100,-150))),c.restore());[c.drawCircle(1390+(i%7-3)*34,1004+900*u*u*(.5+.1*(i%4)),10+4*(i%3),pt('F4F8FF')) for i in range(14) if u<1.1]
    c.restore();blow(c,t,50,'FFFFFF',.6,900);vign(c,.3+.4*sm((T-b)/.6));lab(c,[(v(128),'EARLIER: DECEMBER 1912',76,YE),(v(129),'THREE MEN ON THE ICE',76),(b,'ONE DISAPPEARS INTO A CREVASSE',64)],T,740)
@shot(v(131)-.2)
def m_ill(c,t,T):
    b=wd(131,'and on')-.1;d=v(132)-.1;q=sm((T-d)/1.)
    if q<1:
        c.drawPaint(pt('2A3358'));c.save();cam_(c,1.04+.02*t,960,640);c.drawPath(poly([(140,1010),(960,120),(1780,1010)]),pt('C9A878'));c.drawPath(poly([(960,120),(1780,1010),(1420,1010)]),pt('A98A60'));[c.drawLine(960,120,x,1010,ln('8A6E4C',7)) for x in(520,1420)];rect(c,-60,1008,2040,300,'DDE6F4');glow(c,960,620,520,'FFD98A',.32+.03*sin(t*8));bundled(c,960,1006,1.05,t,'7A6A4E');hooded(c,'mi',t,700,1006,1.1,pose=P(crouch=.9,head=.22,gaze=(1,.8),arm=((50,-10),(1.,.5,(66,0))),bl=(1.4,3.)));c.restore();dk_(c,.72*sm((T-b)/1.8));vign(c,.6)
    if q>0:c.save();c.saveLayerAlpha(None,int(255*q));antar(c,t,.2,.7);dot_man(c,980,980,1.1,'8A6F52',t,h='8A6F52',step=0);blow(c,t,70,'FFFFFF',.7,1100);vign(c,.5);c.restore();c.restore()
    lab(c,[(v(131),'THE SECOND ONE IS ILL',74),(b,'JANUARY 8: HE DIES',76),(d,'DOUGLAS MAWSON IS ALONE',74,YE)],T,740)
@shot(v(133)-.2)
def m_saw(c,t,T):
    b=wd(133,'and he')-.1;o=b-T+t
    if T<b:
        c.save();cam_(c,1.12+.02*t,900,700);antar(c,t,.1,.4);z_=sm((T-b+.55)/.35);fill(c,smooth([(1440,1004),(1446,924),(1520,900),(1620,914),(1660,1004)],50),'C9B48A',8,.2);c.drawLine(1540,906,1546,1000,ln('7A5C44',6));frame_(c,1120,1000,1.15,-190,0);c.save();c.translate(34*z_,0);c.rotate(3*z_,1240,1000);frame_(c,1120,1000,1.15,0,210);c.restore();CUT=((1120-930)/1.2,957/1.2);c.drawLine(1120,944,1120,944+min(1,t/max(.6,b-T+t-.5))*26,ln('3A2A22',4));w=2*pi*1.7;hooded(c,'ms',t,930,1002,1.2,cols=wz(HOOD,frost=.8),hold=saw_(CUT) if z_<1 else None,pose=lambda q:dict(P(bl=(1.,))(q),lean=.36+.04*sin(q*w),crouch=.62,head=.2,gaze=(1,1),arm=(72+13*sin(q*w),-22+7*sin(q*w)),arm2=(60,-6)));z_<.5 and [c.drawCircle(1118-46*q+9*(i%3),966+34*q,4.5,pt('D9B98A',1-.5*q)) for i in range(7) for q in [(t*1.7+i*.29)%1]];c.restore()
    else:
        u=T-b;c.save();cam_(c,1.03,960,640);antar(c,t,.1,.6);X=hooded(c,'mw',u,760,1000,1.15,w=(0,420,0,6.),cols=wz(HOOD,frost=.8),pose=P(lean=.24));hsled(c,X-330,1004,1.15);c.drawLine(X-205,964,X-10,860,ln('5E4634',5));c.restore()
    blow(c,t,60,'FFFFFF',.6,1000);vign(c,.35);lab(c,[(v(133),'HE CUTS HIS SLEDGE IN HALF',72),(b,'AND HE WALKS',80,YE)],T,740)
@shot(v(134)-.25)
def m_break(c,t,T):
    b=wd(134,'breaks')-.1;u=T-b;c.save();sx,sy=shake(t,5.*(0<u<.6));c.translate(sx,sy);cam_(c,1.08,960,765);antar(c,t,.1,.6);cut_(c,1000)
    if u<0:X=hooded(c,'mk',t,900,1000,1.15,w=(0,150,0,2.6),cols=wz(HOOD,frost=.8),pose=P(lean=.24));hsled(c,X-330,1004,1.15);c.drawLine(X-205,964,X-10,860,ln('5E4634',5))
    else:
        crev(c,1080,330,1000);c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,1920,1300));c.translate(0,900*u*u+60*u);hooded(c,'mk2',t,1080,1000,1.15,shade=False,cols=wz(HOOD,frost=.8),pose=P(arm=(84,-170),arm2=(100,-150)));c.restore();hsled(c,680,1004,1.15);c.drawLine(806,964,872,1000,ln('5E4634',5));y_=880+900*u*u+60*u;u<.8 and c.drawLine(872,1000,1066,y_,ln('5E4634',5));u>=.8 and c.drawLine(872,1000,930,1300,ln('5E4634',5));[c.drawCircle(1080+(i%9-4)*36,1000+800*u*u*(.6+.1*(i%5))-150*u,12+4*(i%3),pt('F4F8FF')) for i in range(18)]
    c.restore();vign(c,.4);T>b and label(c,'THE SNOW BREAKS OPEN',740,130,u,78)
@shot(v(135)-.2)
def m_hang(c,t,T):
    """scale: 119 px = 1 m, so 14 feet = 510 px of rope"""
    b=v(136)-.1;d=v(137)-.1;e=v(138)-.1;f=v(139)-.1;g=ve(139)-.45;sl=sm((T-b)/max(.1,d-b))
    if T<e:h=0.
    elif T<f:p=T-e;h=.62*sm(p/1.1)-.58*sm((p-1.35)/.35)
    else:p=T-f;h=lerp(lerp(.04,.7,sm(p/.8))-.28*sm((p-.85)/.25),1.,sm((p-1.2)/max(.3,g-f-1.2)))
    if T>=g:   # a clear cut: a close view on the ice, he sits well away from the edge and the sledge
        u=T-g;c.save();cam_(c,1.04+.02*u,900,760);antar(c,t,.2,.35);cut_(c,900);crev(c,1690,300,900);hsled(c,1290,904,1.35);c.drawPath(poly(spline([(1290+150,860),(1330,908),(1180,914),(1000,908),(860,916),(740,900),(640,800)],40),False),ln('5E4634',6)) if 0 else c.drawPath(poly(spline([(1170,868),(1100,912),(980,918),(860,910),(760,914),(640,790)],40),False),ln('5E4634',6));hooded(c,'mo',t,640,900,1.6,cols=wz(HOOD,frost=1.,tear=1.,snow=.5),pose=P(crouch=.98,head=(.3,(u*0+t-u+.5,.7,-.05)),gaze=(1,.1),arm=(34,-40),bl=(1.,)));c.restore();blow(c,t,40,'FFFFFF',.5,900,0,260);vign(c,.4);label(c,'HE’S OUT',1240,150,u,104,bg=GR);label(c,'ILLUSTRATION',1700,1010,9,38);return
    c.save();cam_(c,1.02+.05*sm(t/8),1000,475);antar(c,t,.35,.0);rect(c,-60,300,2040,1000,'DCE8F8');rect(c,-60,300,2040,14,'FFFFFF');[c.drawPath(poly(spline([(-60,430+i*120),(500,418+i*120),(1000,440+i*120),(1980,424+i*120)],24),False),ln('C2D4EE',7)) for i in range(7)];crev(c,1080,430,300);S=.62;sx_=lerp(560,815,sl);jit=0. if T<b or T>d else 2*sin(t*40)
    hsled(c,sx_,302+jit,S);c.drawLine(sx_+70,282,906,300,ln('5E4634',4));y=lerp(300+510,310,h);sw=16*sin(t*1.3)*(1-h);x=1010 if 0 else 960+sw
    if h<.995:
        from harness import hang;ph=0. if T<e else ((T-e)/1.1 if T<f else (T-f)/1.2);S2=S*1.75;c.drawLine(906,300,x,min(y-78*S2,300) if 0 else y-70*S2,ln('5E4634',4)) if y-70*S2>300 else c.drawLine(906,300,x,y-20,ln('5E4634',4))
        c.save();c.translate(x,y);c.scale(S2,S2);hang(c,t,dict(jac='8A6F52',tro='5B4A3E',skin='D9A583',belt='3A2E26',hood=1,goggles=1),kick=1. if T>e else .15,climb=ph if T>e else 0.);c.restore()
    else:hooded(c,'mo',t,760,304,S,pose=P(crouch=.9,head=.2,bl=(1.,)))
    k=sm((t-.4)/1.);T<b and (c.drawLine(1330,300,1330,300+510*k,ln('E0453A',9)),k>.95 and [c.drawLine(1300,q_,1360,q_,ln('E0453A',9)) for q_ in(300,810)]);c.restore();T<b and label(c,'14 FEET DOWN',1590,690,t-1.,66,bg=YE);T>b and T<d+1.4 and pulse(c,sx_-10,375,130,90,T-b,'E0453A');blow(c,t,50,'FFFFFF',.6,1000,0,260);vign(c,.6)
    lab(c,[(v(135),'HANGING ON ONE ROPE',76),(b,'THE SLEDGE SLIDES TOWARD THE EDGE',62),(d,'IT STOPS',96,YE),(e,'HE PULLS HIMSELF UP…',74),(e+1.25,'…AND SLIPS BACK',74),(f,'AGAIN, AND AGAIN',80),(g,'',76)],T,740,120);T<g and label(c,'ILLUSTRATION',1700,1010,9,38);T>g and label(c,'HE’S OUT',1240,150,T-g,104,bg=GR)
@shot(v(140)-.2)
def m_weeks(c,t,T):
    b=v(141)-.1;d=wd(141,'a blizzard')-.1
    if T<d:
        c.save();cam_(c,1.02+.02*t,960,640);n=.5-.5*cos(t*2.6);antar(c,t,.55*n if T<b else 0.,.6);X=dot_man(c,700+110*t,930,1.4,'8A6F52',t,step=t*6,h='8A6F52');hsled(c,700+110*t-112,932,.42);c.drawLine(700+110*t-66,917,700+110*t-4,880,ln('5E4634',3));T>b and hut(c,1690,800,.22,t);c.restore();blow(c,t,60,'FFFFFF',.6,1000);vign(c,.35)
    else:
        u=T-d;c.save();cam_(c,1.1+.02*u,960,700);cave(c,t,.3,1.4);hooded(c,'mb',t,900,975,1.45,cols=wz(HOOD,frost=1.,tear=1.,snow=.4),pose=P(crouch=.98,head=.22,gaze=(1,.7),arm=(34,-40),bl=(1.,2.6)));c.restore();vign(c,.75);[c.drawLine(1500+(i%7)*42,330,1504+(i%7)*42,400,ln(YE,11)) for i in range(int(min(7,max(0,(u-1.)*3.6))))]
    lab(c,[(v(140),'HE WALKS FOR WEEKS',78),(b,'THE HUT IS ALMOST IN REACH',68),(d,'A BLIZZARD: SEVEN MORE DAYS',68,YE)],T,740)
def bay(c,t,w=0.,st=0.):
    """the hut near the water; the ice slope in front; land edge at y = 850"""
    antar(c,t,w,0.);rect(c,-60,690,2040,180,mixc('6E86A8','2A3A66',w));[c.drawLine((i*271+t*30)%2100-120,715+(i*41)%130,(i*271+t*30)%2100-20,715+(i*41)%130,ln('C9D6E6',5,.6*(1-.6*w))) for i in range(16)];c.drawPath(poly([(-60,1300),(-60,850),(500,858),(900,900),(1980,960),(1980,1300)]),pt(mixc('EFEAF1','51699C',w)))
@shot(v(142)-.2)
def m_sight(c,t,T):
    b=v(143)-.1;d=v(144)-.1;o=b-T+t;c.save();u=sm((T-b)/1.8);cam_(c,1.02+.2*u,lerp(960,1010,u),lerp(620,640,u));bay(c,t);ship(c,1360+(26*max(0,T-d)),715,lerp(.34,.24,sm((T-d)/3.)),t,1);hut(c,980,905,.42,t);hooded(c,'mv',t,480,985,1.25,joy=0. if 0 else None) if 0 else hooded(c,'mv',t,480,985,1.25,cols=wz(HOOD,frost=1.,tear=1.,snow=.3),pose=P(gaze=(1,0),lean=(.05,(o+2.8,.4,.2)),head=(0.,(d-b+o+1.2,.6,.24)),arm=((40,-20),(.8,.4,(60,-150)),(o+.4,.4,(92,-110)),(d-b+o+.3,.4,(56,-165)),(d-b+o+1.5,.6,(36,-16)))));c.restore();vign(c,.3+.25*sm((T-d)/1.));lab(c,[(v(142),'FEBRUARY 8: THE HUT',78,YE),(b,'HIS SHIP',90),(d,'IT’S LEAVING WITHOUT HIM',74)],T,740)
@shot(v(145)-.2)
def m_stay(c,t,T):
    b=v(146)-.1;d=v(147)-.1;o=b-T+t;c.save();cam_(c,1.08+.015*t,960,680);antar(c,t,.1,.15);hut(c,2240,945,3.6,t);H=lambda q:dict(HOOD,jac=q);hooded(c,'my',t,540,1005,1.25,cols=wz(HOOD,frost=.9,tear=1.),pose=P(head=(0.,(o+1.6,.6,.24),(d-b+o+.3,.5,0.)),arm=((40,-20),(o+1.6,.5,(30,-20)),(d-b+o+.3,.4,(70,-50)))));[pers(c,'mz%d'%i,t,(1010,1270,1560)[i],1005,1.25,dict(HOOD,jac=('6E7A6A','7A5C5A','5E6E86')[i],short=1,hair=('4A3226','8A5636','2B1D2E')[i],skin=('E9B592','F0BFA0','D9A583')[i]),f=-1,smile=(.6,(o+.3,.4,-.5),(d-b+o+.2,.4,.7)),arm=((40,-20),(.8+.2*i,.4,(84,-60)),(o+.2,.4,(40,-20)),(o+.8,.4,(76,-40) if i==0 else (40,-20)),(d-b+o+.2,.4,(84,-60) if i<2 else (40,-20))),bl=(1.4+.5*i,4.,6.5)) for i in range(3)];c.restore();vign(c,.35);lab(c,[(v(145),'A FEW MEN STAYED BEHIND',74),(b,'THE SHIP LEFT JUST HOURS AGO',68,YE),(d,'HE’S SAVED',96,GR)],T,740)
@shot(v(148)-.2)
def m_winter(c,t,T):
    k=sm((t-.2)/2.);n=int(min(10,max(0,(T-wd(148,'on the'))*4)));bay(c,t,k);hut(c,960,935,1.3,t,k,.3+.6*sm(t/4));blow(c,t,int(50*k),'DCE6FF',.6,900);vign(c,.35);[c.drawCircle(1480+58*(i%5),400+62*(i//5),22,pt(YE if i<n else '46558A')) for i in range(10)];label(c,'TEN MORE MONTHS ON THE ICE',740,130,T-wd(148,'on the')+.3,70,bg=YE)
# ================================================================ 1 Elephant Island
card(ve(148)+1.4,1)
CO=('8A6F52','6E7A6A','7A5C5A','5E6E86')
def crowd(c,t,n,S=1.05,x0=330,y0=930,dx=84,wave=0.,per=12):[dot_man(c,x0+(i%per)*dx+(i//per)*40,y0+46*(i//per),S,CO[i%4],t+i*.4,wave,h=('6E573E','55604F','5E4644')[i%3]) for i in range(n)]
@shot(v(150)-.15)
def e_beach(c,t,T):
    b=v(151)-.1;q=sm((T-b)/1.8)
    c.save();z=lerp(1.02+.02*t,.9,0);cam_(c,z,960,640);ele(c,t);crowd(c,t,28,1.05,420,920,84,0.,14);c.restore();vign(c,.35)
    if q>0:
        c.save();c.saveLayerAlpha(None,int(255*q));rect(c,-20,-20,1960,1140,'2F5A6A');[c.drawPath(poly(spline([(-40,90+i*120+20*sin(i)),(500,70+i*120),(1100,100+i*120),(1960,80+i*120)],24),False),ln('3E6E7E',8)) for i in range(9)];k=1+.02*t;c.save();c.translate(960,600);c.scale(lerp(2.6,1.,sm((T-b)/2.6)),lerp(2.6,1.,sm((T-b)/2.6)));c.drawPath(smooth([(-120,10),(-80,-34),(10,-30),(90,-44),(130,-6),(60,30),(-40,34)],50),pt('6E6A6C'));c.drawPath(smooth([(-90,0),(-60,-26),(10,-22),(80,-34),(100,-8),(40,14),(-40,16)],50),pt('EAF2F4'));c.restore();pulse(c,960,600,190,110,T-b-2.);label(c,'ELEPHANT ISLAND',960,760,T-b-1.6,56);c.restore();c.restore();vign(c,.6)
    lab(c,[(v(150),'28 MEN ON A STRIP OF ROCK',72,YE),(b,'THEIR SHIP IS GONE',78),(wd(151,'and nobody'),'NOBODY KNOWS THEY’RE HERE',72)],T,740)
@shot(v(152)-.2)
def e_go(c,t,T):
    b=wd(152,'and he')-.1;c.save();cam_(c,1.03+.02*t,1000,640);ele(c,t);x=lerp(1180,320,sm((t-1.2)/6.4));c.save();c.clipRect(skia.Rect.MakeLTRB(-60,-60,1980,846));boat(c,x,816,.62,t,6,sm((t-2.4)/1.),-1,.5);c.restore();[c.drawPath(ell(x+q,846+2*sin(t*2+q),w_,5),pt('9CC0BC',.85)) for q,w_ in((-110,70),(20,90),(130,55))];crowd(c,t,22,1.1,640,985,88,1.*(t>3),11);c.restore();vign(c,.35);lab(c,[(v(152),'NINE DAYS LATER',76),(wd(152,'Ernest'),'ERNEST SHACKLETON TAKES FIVE MEN',62,YE),(b,'HE GOES FOR HELP',82)],T,740)
@shot(v(153)-.2)
def e_stay(c,t,T):
    b=v(154)-.1;d=v(155)-.1;k=sm((T-b-.2)/1.2);n=.5*sm((T-d)/1.6);c.save();cam_(c,1.02+.02*t,960,640);ele(c,t,night=n)
    if T<b:crowd(c,t,22,1.15,380,945,100,0.,11)
    else:
        [(c.save(),c.translate(0,1000),c.scale(1,max(.08,k)),c.translate(0,-1000),upboat(c,x,1000,.72,h),c.restore()) for x,h in((560,'E7DDCB'),(1130,'D9CDBB'))];[dot_man(c,x,1010+10*(i%2),1.22,CO[i%4],t+i,1.*(k<.95),h='6E573E') for i,x in enumerate((250,290,820,872,1400,1452,1500))];k>.9 and steam(c,860,900,t,5,8,220,.3,.6)
    c.restore();T>d and snowfall(c,t,60,a=.8);vign(c,.35+.35*n);lab(c,[(v(153),'22 STAY, WITH FRANK WILD IN CHARGE',62),(b,'TWO BOATS BECOME A SHELTER',68,YE),(d,'AND THEY WAIT',86)],T,740)
@shot(v(156)-.2)
def e_tries(c,t,T):
    """a sketch of the sea: three ships, three times ice"""
    c.drawPaint(pt('2F5A6A'));[c.drawPath(poly(spline([(-40,90+i*120+20*sin(i)),(500,70+i*120+6*sin(t+i)),(1100,100+i*120),(1960,80+i*120)],24),False),ln('3E6E7E',8)) for i in range(9)];g=np.random.default_rng(6)
    for i in range(58):
        a=g.uniform(0,2*pi);r=g.uniform(250,430);x,y=1330+cos(a)*r*1.2,650+sin(a)*r*.82+4*sin(t+i);q=g.uniform(26,60);c.drawPath(poly([(x-q,y),(x-q*.4,y-q*.5),(x+q*.6,y-q*.42),(x+q,y+q*.1),(x+q*.3,y+q*.5),(x-q*.6,y+q*.4)]),pt(('F4F8FB','DCE8F0')[i%2]))
    c.drawPath(smooth([(1210,660),(1250,616),(1340,620),(1420,606),(1460,644),(1390,680),(1290,684)],50),pt('6E6A6C'));c.drawPath(smooth([(1240,650),(1270,624),(1340,628),(1410,616),(1430,640),(1370,664),(1290,668)],50),pt('EAF2F4'));label(c,'THE ISLAND',1330,740,t-.2,44)
    for i,(j,e,y0) in enumerate(((156,157,330),(158,159,620),(160,160,900))):
        a=v(j)-.1;z=v(e)+(.2 if e!=j else 1.9);u=T-a
        if u<=0:continue
        k=sm(u/max(1.2,z-a));bk=sm((T-z-.3)/2.4);tx,ty=(860,500) if i==0 else (815,640) if i==1 else (880,800);x,y=lerp(lerp(150,tx,k),260,bk),lerp(lerp(y0,ty,k),y0,bk);path_(c,[(150,y0),((150+tx)/2,(y0+ty)/2-20),(tx,ty)],k,('FFCD40','35E0F2','FF8FA3')[i],8);ship(c,x,y,.32,t,1 if bk<.5 else -1,('3E5A72','6E4A3A','4A5A3E')[i],True,2);T>z and crossed(c,tx+40,ty,44,T-z,'FF4B3E');label(c,('MAY','JUNE','JULY')[i],150,y0+66,u,50,bg=YE)
    vign(c,.4);label(c,'SKETCH, NOT TO SCALE',1640,1010,t-.5,34,'FFFFFF',bg=NV);lab(c,[(v(156),'A SHIP TRIES TO REACH THEM',68),(v(157),'THE ICE STOPS IT',76,YE),(v(158),'A SECOND SHIP TRIES',72),(v(159),'THE ICE AGAIN',78,YE),(v(160),'A THIRD ONE TURNS BACK',74)],T,740)
@shot(v(161)-.2)
def e_food(c,t,T):
    b=v(162)-.1;d=v(163)-.1;o=d-T+t;H=lambda q:dict(HOOD,jac=q,wear=dict(soot=1.,patch=1.,frost=.6))
    c.save();cam_(c,1.08+.012*t,960,680);ele(c,t,night=.35);upboat(c,1430,1000,2.3);hooded(c,'ea',t,420,1015,1.3,cols=H(CO[0]),pose=P(crouch=.9,head=(.1,(o,.5,.24)),arm=((44,-20),(o+.3,.5,(66,-30))),bl=(1.,)));hooded(c,'eb',t,960,1015,1.3,f=-1,cols=H(CO[3]),pose=P(crouch=.9,head=(.1,(b-T+t,.5,.22)),arm=((44,-20),(o+.5,.5,(60,-40)))));fill(c,poly([(600,1018),(610,930),(770,930),(780,1018)]),'7A5C44',8,.2);c.drawPath(ell(690,930,80,16),pt('3A2A22'));T>b and [c.drawPath(smooth([(640+44*i,930),(646+44*i,904),(672+44*i,902),(680+44*i,930)],20),pt('9A5A4A')) for i in range(2 if T>d else 3)];c.restore();snowfall(c,t,60,a=.8);vign(c,.6)
    k=back((T-wd(163,'about')+.1)/.4)
    if k>0:c.save();c.translate(690,320);c.scale(.85*k,.85*k);rr(c,-250,-120,500,250,34,pt(NV,.9));text(c,'2 DAYS',0,20,120,YE);text(c,'OF MEAT LEFT, ABOUT',0,92,46,'FFFFFF');c.restore()
    lab(c,[(v(161),'THEY DON’T KNOW ANY OF THIS',70),(b,'THE FOOD IS RUNNING OUT',76,YE),(d,'THE END OF AUGUST',76)],T,740)
@shot(v(164)-.2)
def e_ship(c,t,T):
    b=wd(164,'and sees')-.1;d=v(165)-.1;e=v(166)-.1;o=b-T+t;f=wd(166,'so some')-.1;u=sm((T-b)/2.6)
    if T<e:
        c.save();cam_(c,1.04+.02*t,960,640);ele(c,t);T>b-.4 and ship(c,lerp(200,420,sm((T-b+.4)/6)),790,.26,t,1,'3E5A72',True,2);hooded(c,'es',t,1010,1000,1.35,f=-1,cols=wz(HOOD,soot=1.,patch=1.,frost=.6),pose=P(crouch=(.7,(1.3,.5,0.)),head=(.24,(1.2,.4,-.06)),gaze=((1,.8),(1.2,.3,(1,0))),arm=((40,-20),(o+.2,.35,(94,-110)),(o+1.2,.3,(60,-160)))));T>d and (smoke(c,1420,930,t,560*sm((T-d)/2.),.9),fire(c,1420,1006,1.*back((T-d)/.4),t),hooded(c,'ef',t,1640,1004,1.3,f=-1,cols=wz(dict(HOOD,jac=CO[2]),soot=1.,patch=1.),pose=P(arm=(80,-40),lean=.14)));c.restore();vign(c,.4-.2*u);T>b and pulse(c,lerp(200,420,sm((T-b+.4)/6))-10,690,130,90,T-b)
    else:
        k=sm((T-f-.3)/1.4);c.save();cam_(c,1.02,960,640);ele(c,t);ship(c,520,790,.34,t,1,'3E5A72',True,2);c.drawLine(1180,1010,1180,330,ln('6B5240',16));c.drawLine(1168,344,1168,960,ln('D9CBB0',4));[boulder(c,q_,1022,s_,s_*.6,h_,91+i) for i,(q_,s_,h_) in enumerate(((1146,86,'8A8486'),(1204,74,'77727A')))];y=lerp(860,470,k)
        # frozen flag: a stiff folded lump at the foot; the jersey goes up
        fill(c,smooth([(1190,1000),(1196,940),(1250,926),(1310,950),(1300,1004)],40),'9FB3C8',8,.2);[c.drawLine(1204+22*i,936,1210+22*i,998,ln('DDEBF5',5)) for i in range(4)]
        if T>f:
            w_=8*sin(t*4);c.save();c.translate(1186,y);fill(c,poly([(0,0),(110,8+w_),(118,130+w_),(6,130)]),'B04A3E',8,.2);fill(c,poly([(0,0),(-6,6),(20,84),(44,76),(30,2)]),'9A3E34',5,.2);fill(c,poly([(96,8+w_),(150,60+w_*1.5),(128,84+w_*1.5),(92,50+w_)]),'9A3E34',5,.2);c.restore()
        hooded(c,'ej',t,1062,1010,1.3,cols=wz(dict(HOOD,jac=CO[1]),soot=1.,patch=1.),pose=lambda q:dict(P(gaze=(1,-.6),head=-.12)(q),arm=(78,-112+(34*sin(q*5.2) if q>f-T+t+.2 and q<f-T+t+1.9 else 0)),arm2=(80,-78-(34*sin(q*5.2) if q>f-T+t+.2 and q<f-T+t+1.9 else 0))));c.restore();vign(c,.3)
    lab(c,[(b,'A SHIP!',110,GR),(d,'THEY LIGHT A FIRE',78),(e,'THE FLAG IS FROZEN STIFF',70),(f,'A JERSEY GOES UP',76,YE)],T,740)
def fire(c,x,y,s,t):
    import b2;b2.fire(c,x,y,s,t)
def smoke(c,x,y,t,L=520,s=1.):
    import b2;b2.smoke(c,x,y,t,L,s)
@shot(v(167)-.2)
def e_boat(c,t,T):
    b=v(168)-.1;d=v(169)-.1;e=v(170)-.1;c.save();cam_(c,1.02+.3*sm((T-b)/2.5)*(1-sm((T-e)/1.2)),lerp(960,820,sm((T-b)/2.5)*(1-sm((T-e)/1.2))),640);ele(c,t);ship(c,300,772,.3,t,1,'3E5A72',True,2);x=lerp(420,700,sm(t/6.));c.save();c.clipRect(skia.Rect.MakeLTRB(-60,-60,1980,846));T>b and dot_man(c,x+125,808,1.1,'2E3A5E',t,1.,h='4A3226',sh=0);boat(c,x,816,.62,t,4,0.,1,.5-.3*sm((t-5)/1.));c.restore();[c.drawPath(ell(x+q,846+2*sin(t*2+q),w_,5),pt('9CC0BC',.85)) for q,w_ in((-110,70),(20,90),(130,55))];crowd(c,t,22,1.2,1010,965,78,1.,11);c.restore();vign(c,.35-.2*sm((T-d)/1.));T>b and T<d and pulse(c,(x+125-820)*(1.32)+960,(745-640)*1.32+540,80,96,T-b-1.)
    k=back((T-wd(170,'all twenty'))/.4)
    lab(c,[(v(167),'A SMALL BOAT COMES CLOSER',70),(b,'SHACKLETON',96,YE),(d,'HE CAME BACK',96,GR),(e,'138 DAYS ON THE ISLAND',78),(wd(170,'all twenty'),'ALL 22 ALIVE',110,GR)],T,740)
# ================================================================ the end
TEN=('E0453A','E8A23E','3E78B8','4C8C9A',VI['jac'],'3E78B8','E8A23E','2E9E8C','8A6F52','6E7A6A')
@shot(v(171)-.25)
def three(c,t,T):
    c.drawPaint(pt('141B40'));W_=((wd(171,'one more hour'),'ONE MORE HOUR',lambda:(cave(c,t,.5,.6),man_(c,'e3a',t,900,975,1.5,VI,hatless=False,pose=P(crouch=.98,head=.1,arm=(34,-40)))),930,700,.62),(wd(171,'one more dec'),'ONE MORE DECISION',lambda:(bend(c,t,0.,640),c.drawPath(poly([(-60,1300),(-60,1100),(2020,390),(2020,1300)]),pt('D9A878')),pers(c,'e3b',t,900,lambda x:1080-.341*x+6,1.2,dict(HK,jac='3E78B8',jac2='2F6098',tro='6B5A46',hair='2B1D2E',skin='C98A5E'),w=(0,300,0,8.),lean=.22)),1000,560,.7),(wd(171,'or some'),'REFUSED TO GIVE UP',lambda:(ele(c,t),ship(c,420,790,.4,t,1,'3E5A72',True,2),hooded(c,'e3c',t,960,1000,1.35,f=-1,pose=P(arm=(60,-160)))),860,720,.7))
    if T<W_[0][0]-.15:
        rect(c,0,860,1920,220,'23356E')
        for i in range(10):
            k=back((t-.2-.12*i)/.35)
            if k>0:x=240+160*i;dot_man(c,x,880+30*(1-min(1,k)),2.6*min(1,k),TEN[i],t+i*.3,0.);label(c,str(10-i),x,960,t-.4-.12*i,48,bg=YE)
    for i,(a,s_,fn,cx,cy,z) in enumerate(W_):
        k=back((T-a+.15)/.4);x=350+610*i
        if k<=0:continue
        panel(c,x,590,570,640,k);c.save();clip_(c,x-265*k,590-300*k,530*k,600*k,24,lambda:(c.translate(x,590),c.scale(z*k,z*k),c.translate(-cx,-cy),fn()));c.restore();label(c,s_,x,960,T-a-.1,50,bg=YE)
    vign(c,.3);label(c,'TEN STORIES',760,130,t-.3,84)
@shot(v(172)-.2)
def most(c,t,T):
    dots(c,'2B4A5E','325468',t);W_=(lambda:yos(c,t),lambda:slot(c,t),lambda:bend(c,t),lambda:josh(c,t),lambda:(mtn(c,0.),snow_(c,800)),lambda:olym(c,t),lambda:seven(c,t),lambda:dena(c,t),lambda:antar(c,t),lambda:ele(c,t));H=('E0453A','E8A23E','3E78B8','4C8C9A',VI['jac'],'3E78B8','E8A23E','2E9E8C','8A6F52','6E7A6A')
    for i in range(10):
        n=10-i;x=230+365*(i%5);y=420+400*(i//5);q=back((t-.05*i)/.3)
        if q>0:c.save();c.translate(x,y);c.scale(q,q);rr(c,-170,-170,340,350,26,pt('FFFFFF'));clip_(c,-156,-156,312,230,16,lambda:(c.scale(.215,.215),c.translate(-960,-540),W_[i](),dot_man(c,960,1000,4.6,H[i],t)));text(c,str(n),0,156,84,NV);c.restore()
    label(c,'WHICH ONE WILL YOU REMEMBER?',760,120,t-.1,68,bg=YE)
@shot(v(173)-.15)
def tell(c,t,T):
    olym(c,t);pers(c,'te',t,480,1000,1.75,HK,arm=((40,-20),(.4,.4,(94,-130))),smile=1.,bl=(1.,3.));panel(c,1230,480,860,280,back((t-.1)/.4));t>.4 and text(c,'I’LL REMEMBER NO. _',1230,512,84,NV);label(c,'TELL US IN THE COMMENTS',1230,760,t-.3,62,bg=YE)
@shot(ending.start(wd(174,'join')))
def outro(c,t,T):
    _=8;ending.draw(c,t)
