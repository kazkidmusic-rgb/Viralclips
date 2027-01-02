"""numbers 7, 6, 5 and 4"""
from fx import *
# ================================================================ 7 Joshua Tree
card(ve(45)+.6,7)
wz=lambda K,**z:dict(K,wear=z)
RO=dict(HK,jac='4C8C9A',jac2='3A7482',tro='6B5A46',hair='8A8F98',skin='F0BFA0',hat='F4EEDC',band='7A5C44')
def heat(c,t,k=1.):
    glow(c,1480,190,760,'FFF6D8',.55*k)
    for i in range(3):c.drawPath(poly([(x,760+34*i+7*sin(x*.02+t*4+i)) for x in range(-20,1960,40)],False),ln('FFFFFF',5,.22*k))
@shot(v(47)-.15)
def j_start(c,t,T):
    b=v(48)-.1;d=v(49)-.1;o=d-T+t;c.save();cam_(c,1.+.015*t,960,640);josh(c,t,60*t);heat(c,t);pers(c,'j1',t,330,1010,1.25,RO,w=(0,760,0,9.),hat=True,smile=(.4,(o+.6,.6,-.5)),gaze=((1,0),(o+1.2,.2,(-1,0)),(o+2.2,.2,(1,-.3))),bl=(1.4,4.,6.8,8.8));c.restore();vign(c,.2+.3*sm((T-d)/3));lab(c,[(v(47),'JOSHUA TREE, SEPTEMBER 2010',68,YE),(b,'EDWARD ROSENTHAL, 64',74),(wd(48,'and this'),'A DAY HIKE',80),(d,'A WRONG TURN',84,YE)],T,740)
@shot(wd(49,"and now")-.1)
def j_wide(c,t,T):
    c.save();cam_(c,1.4-.3*sm(t/2.6),1010,700);josh(c,t,520);heat(c,t,1.3);dot_man(c,1010,930,.9,RO['jac'],t,0,h='F4EEDC',leg='6B5A46',step=t*3);c.restore();vign(c,.35,'6B3A1E');label(c,'LOST IN THE DESERT',740,130,t-.4,84)
@shot(v(50)-.2)
def j_shade(c,t,T):
    b=v(51)-.1;q=sm((T-b)/.7);o=b-T+t
    if T<b+.35:c.save();cam_(c,1.12,960,660);josh(c,t,700+90*t);heat(c,t,1.4);pers(c,'j2',t,700,1010,1.35,wz(RO,dirt=.35,red=.4),w=(0,300,0,5.),hat=True,lean=.2,head=.2,smile=-.9,fear=.2,gaze=(1,.6),bl=(.7,1.5));c.restore();vign(c,.3,'6B3A1E')
    if q>0:
        c.save();c.translate(1920*(1-q),0);c.clipRect(skia.Rect.MakeWH(1920,1080));cam_(c,1.08+.02*t,960,640);josh(c,t,980);heat(c,t,1.);boulder(c,660,1010,900,620,'C98E68',52);c.drawPath(poly([(840,1016),(1000,700),(1100,760),(1500,1016)]),pt('5A3A4A',.42));pers(c,'j3',t,1130,1012,1.3,wz(RO,dirt=.5,red=.6),f=-1 if 0 else 1,crouch=.94,hat=True,head=.12,gaze=(1,.4),smile=-.6,arm=(40,-40),bl=(1.,2.5,4.1));c.restore();vign(c,.35,'6B3A1E')
    lab(c,[(v(50),'HE KEEPS WALKING',76),(b,'THEN HE STAYS IN THE SHADE',72,YE)],T,740)
@shot(v(52)-.2)
def j_hat(c,t,T):
    b=v(53)-.1;d=v(54)-.1;o=b-T+t;c.save();cam_(c,1.02+.02*t,960,600);josh(c,t,980,.45);boulder(c,240,1090,1100,900,'B97E5C',53);c.drawPaint(pt('5A3A4A',.22))
    def hat_(c,_,h2):
        c.save();c.translate(float(h2[0])+4,float(h2[1])-12);c.rotate(-8);fill(c,ell(0,0,56,13),'F4EEDC',4,.16);fill(c,smooth([(-30,-2),(-28,-26),(-12,-36),(12,-36),(28,-26),(30,-2),(0,4)],40),'FBF6E8',4,.14);c.drawPath(poly(spline([(-30,-6),(0,0),(30,-6)],10),False),ln('7A5C44',5));[c.drawLine(-16,-26+7*j,14,-26+7*j,ln('3A4468',1.8)) for j in range(3) if T>b+1+j];c.drawPath(ell(-30,3,9,5.5),pt(RO['skin']));c.restore()
    def held(c,h1,h2):
        p=h1+np.array([1.,2.]);q=p+np.array([15.,17.]);c.drawPath(tube([p-np.array([9.,10.]),q],[3.2,1.6]),pt('E0453A'));c.drawPath(ell(float(p[0]),float(p[1]),9.5,8.5),pt(RO['skin']));c.drawPath(tube([p+np.array([-1.,5.]),p+np.array([8.,8.])],[4,3.2]),pt(dk(RO['skin'],.12)))
    held.under=hat_
    man_(c,'j4',t,560,1190,2.1,wz(RO,dirt=.6,red=.7),wind=(-10,60),D=16,hold=held,pose=lambda q:dict(P(crouch=.5,smile=(-.4,(.5,.8,.35),(o+.3,.5,0.)),head=(.05,(o+.2,.5,.26)),gaze=((1,-.4),(o+.2,.3,(1,1))),arm2=((58,-34),(o,.5,(82,-34))),bl=(1.5,3.5,5.4,6.6))(q),arm=(lambda k,w:(lerp(44,60+4*w,k),lerp(-30,-76+1.5*sin(q*17),k)))(sm((q-o-.2)/.5),sin(q*2.4) if q>o+.7 else 0.)))
    k=back((T-b)/.45)
    if k>0:
        panel(c,1330,620,820,640,k,'CFE3EA');c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1330-410*k,620-320*k,820*k,640*k),34,34),skia.ClipOp.kIntersect,True);c.translate(1330,650);c.scale(1.15*k,1.15*k);c.rotate(-6+1.5*sin(t*1.4));c.drawPath(ell(0,84,300,96),pt(NV,.14));fill(c,ell(0,50,300,92),'F4EEDC',12,.16);fill(c,smooth([(-170,40),(-160,-110),(-70,-170),(70,-166),(160,-106),(172,40),(0,74)],60),'FBF6E8',14,.14);c.drawPath(poly(spline([(-168,22),(0,62),(170,22)],20),False),ln('7A5C44',26))
        u=max(0,T-b-.5)
        LL=('To my family:','I think of you','all the time.');W_=[font(52).measureText(q) for q in LL]
        for j in range(3):
            e=min(1,max(0,u*.95-1.0*j));n=int(len(LL[j])*e+.5);n and text(c,LL[j][:n],-138,-98+52*j,52,'3A4468',1.,'l')
        e=u*.95
        if u>0 and e<3.1:j=min(2,int(e));x=-138+W_[j]*min(1,max(0,e-j));y=-98+52*j;c.drawPath(tube([(x,y),(x+44,y+52)],[4,8]),pt('E0453A'));c.drawPath(tube([(x+66,y+86),(x+190,y+230),(x+330,y+420)],[34,46,56]),pt(RO['jac']));c.drawPath(ell(x+58,y+72,36,30),pt(RO['skin']));[c.drawPath(tube([(x+66+q*4,y+58+q*12),(x+32+q*3,y+48+q*11)],[11,9]),pt(dk(RO['skin'],.05+.05*q))) for q in(0,1,2)]
        c.restore();label(c,'ENLARGED · OUR OWN WORDS',1330,944,T-b-.4,40)
    c.restore();vign(c,.45);lab(c,[(v(52),'HE THINKS ABOUT HIS FAMILY',70),(b,'HE WRITES TO THEM ON HIS HAT',68,YE),(d,'DAYS PASS',84)],T,740)
@shot(v(55)-.2)
def j_tracks(c,t,T):
    b=v(56)-.1;d=wd(55,'find')-.1;c.drawPaint(pt('E8C99C'));[c.drawPath(ell((i*379)%1960,(i*227)%1090,26+(i*13)%44,7+(i*5)%9),pt(('DDB888','F1D8B0')[i%2])) for i in range(70)];c.save();cam_(c,1.+.02*t,960,600)
    for i in range(6):
        x,y=210+300*i,(680 if i%2 else 520);c.save();c.translate(x,y);c.rotate(84);c.scale(.62,.62);c.drawPath(smooth([(-26,24),(-42,-20),(-40,-70),(-10,-104),(26,-92),(42,-50),(34,0),(22,26)],50),pt('BC8E5A'));c.drawPath(smooth([(-26,48),(22,48),(28,86),(0,106),(-30,88)],40),pt('BC8E5A'));[c.drawLine(-22,q+6,24,q-4,ln('9C7040',8)) for q in(-70,-44,-18)];c.restore()
    c.drawPath(ell(1380-60*sm(t/2),900,330,120),pt('6B4A3E',.28));k=sm((T-d)/.5);k>0 and c.drawPath(ell(1128,680,140*k,90*k),ln('FFFFFF',12));k>.9 and question(c,1130,470,170,(T-wd(55,'may be'))/.4);c.restore();dk_(c,.6*sm((T-b)/1.),'14163A');vign(c,.35);lab(c,[(v(55),'LATE TUESDAY: TRACKS',74,YE),(b,'WEDNESDAY: NOTHING',78)],T,740)
@shot(v(57)-.2)
def j_ravine(c,t,T):
    b=v(58)-.1;d=v(59)-.1;u=sm((T-b)/2.3);c.save();cam_(c,1.+1.3*u,lerp(960,1010,u),lerp(540,800,u));josh(c,t,420,.15);c.drawPath(poly([(400,600),(700,640),(1000,625),(1300,640),(1580,555),(1400,900),(1230,990),(730,990),(560,820)]),pt('C48A62'));[c.drawPath(poly(spline([(520+i*50,690+i*90),(900,676+i*90),(1440-i*50,700+i*85)],14),False),ln('B27A54',9)) for i in range(3)];c.drawPath(poly([(-60,1300),(-60,560),(420,600),(600,820),(730,985),(1230,985),(1370,850),(1560,560),(2020,520),(2020,1300)]),pt('D9A070'));c.drawPath(poly([(420,600),(600,820),(730,985),(860,985),(700,800),(560,620)]),pt('B97A56'));c.drawPath(poly([(800,985),(1230,985),(1370,850),(1500,650),(1160,830)]),pt('7A4E4A',.6));T>b-.6 and dot_man(c,1010,980,1.,RO['jac'],t,1.*(T>d),h='F4EEDC',leg='6B5A46');x=lerp(-500,760,sm(t/3.6));hel(c,x,360,1.,t,tilt=7*(1-sm((t-2.6)/.8)));c.restore();u>.8 and pulse(c,960,850,150,170,T-b-1.7);vign(c,.3)
    lab(c,[(v(57),'THURSDAY, SIX DAYS LATER',72),(b,'',1),(b+1.,'IN THE SHADE: A MAN',74,YE),(d,'ALIVE',110,GR)],T,740)
# ================================================================ 6 Mount Rainier
card(ve(59)+1.2,6)
@shot(v(61)-.1)
def lost(c,t,T):
    b=v(62)-.1;u=sm((T-b)/3.);c.save();cam_(c,1.+1.5*u,lerp(960,870,u),lerp(560,735,u));mtn(c,.12);snow_(c,790,.06);dot_man(c,870+12*t,850,.95,VI['jac'],t,0,step=t*5,h='FFFFFF');snow_(c,900,.0,16,2.);c.restore()
    blow(c,t,int(30+70*u),'FFFFFF',.8,1100);fog(c,t*5,760,.3+.4*u,'FFFFFF',11,4,1.6);flakes(c,t,90,1300);vign(c,.35,'23305E');lab(c,[(v(61),'MOUNT RAINIER, MARCH 2020',74,YE),(b,'LOST, HIGH ABOVE PARADISE',74)],T)
@shot(v(63)-.25)
def allwhite(c,t,T):
    a,b,d=(sm((T-v(i)+.1)/.9) for i in(63,64,65));e=v(65)-v(63);sx,sy=shake(t,2.);c.save();c.translate(sx,sy);cam_(c,1.+.035*t,960,560);mtn(c,.12);c.drawPaint(pt('F6F9FD',b));snow_(c,760,.0);c.drawRect(skia.Rect.MakeLTRB(-60,740,2000,1200),pt('F6F9FD',.75*a));c.restore();man_(c,'lw',t,820,1180,2.5,wz(VI,snow=.45,red=.5),hatless=False,pose=P(smile=-1.1,fear=(.35,(e+.2,.5,1.)),lean=(.14,(e+.2,.5,.04)),head=(.06,(e+.2,.5,-.06),(e+1.3,.5,.1)),gaze=((1,-.3),(e+.2,.3,(-1,0)),(e+1.3,.3,(1,.2))),arm=((40,-20),(.5,.4,(74,-116))),bl=(1.6,3.2,4.9)),wind=(-420,30))
    blow(c,t,90,'DCE7F5',.55,1100,0,1080);flakes(c,t,70,1100,.5);c.drawPaint(pt('FFFFFF',.30*d))
@shot(v(66)-.25)
def dark(c,t,T):
    n=sm((T-v(66)+.3)/1.8);c.save();sx,sy=shake(t,2.5*n);c.translate(sx,sy);cam_(c,1.+.05*t,900,640);mtn(c,n);snow_(c,800,n);c.restore();man_(c,'dk',t,800,1060,1.75,wz(VI,snow=.75,red=.6),hatless=False,pose=P(smile=-1.1,fear=.8,lean=.2,head=.14,crouch=.18,gaze=(1,.2),arm=((40,-20),(.4,.5,(66,-104))),bl=(1.4,3.,4.4)),wind=(-460,30));blow(c,t,130,mixc('FFFFFF','A9BBE6',n),.75,1700);flakes(c,t,110,1700,.8);vign(c,.35+.5*n);label(c,'NO SHELTER',780,130,T-v(67),78)
@shot(v(68)-.25)
def dig(c,t,T):
    c.save();sx,sy=shake(t,1.8);c.translate(sx,sy);cam_(c,1.12+.05*t,960,700);mtn(c,1.);snow_(c,780,.95);k=min(1,t/3.6);X=1010
    c.drawPath(ell(X+62,990,150*(.45+.55*k),50*(.45+.55*k)),pt('1C2650'));c.drawPath(smooth([(X+190,990),(X+240,990-90*k),(X+330,990-130*k),(X+430,990-70*k),(X+480,1000)],50),pt('8FA2D0'));f=t*1.55%1.;ph=int(t*1.55)
    man_(c,'dg',t,X-150,1010,1.5,wz(VI,snow=1.,red=.7),hatless=False,pose=lambda q:dict(P(smile=-1.1,fear=.45,bl=(1.,2.6)) (q),lean=.80+.05*sin(q*2*pi*1.55),head=-.1,crouch=.95,gaze=(1,1),arm=(92+8*sin(q*2*pi*1.55),-44-24*max(0,sin(q*2*pi*1.55))),arm2=(98-8*sin(q*2*pi*1.55),-46-24*max(0,-sin(q*2*pi*1.55)))),wind=(-460,30))
    g=np.random.default_rng(ph)
    for i in range(16):a=g.uniform(-1.25,-.35);r=g.uniform(260,560);c.drawCircle(X+10+cos(a)*r*f,950+sin(a)*r*f*1.1+620*f*f,g.uniform(6,17),pt('E9F1FF',1-f*.7))
    c.restore();blow(c,t,120,'A9BBE6',.75,1700);flakes(c,t,90,1700,.7);vign(c,.8);label(c,'SHE DIGS',780,130,T-v(68)-.3,84,bg=YE)
@shot(v(70)-.6)
def incave(c,t,T):
    b=v(70)-.1;e=.5;c.save();z=1.+.10*t;cam_(c,z,960,lerp(430,700,sm(t/2.)));cave(c,t,.18);man_(c,'cv',t,900,975,1.5,wz(VI,snow=.9,red=.6),hatless=False,pose=P(smile=-1.1,fear=(.9,(e+.4,1.2,.25)),crouch=.98,head=(.0,(e+.4,1.2,.16)),gaze=((1,-1),(e+.4,1.,(1,.5))),arm=(34,-40),bl=(1.,2.4)),wind=(-10,60));g=np.random.default_rng(4);[c.drawCircle(g.uniform(560,1360),470+(g.uniform(0,520)+t*50)%520,3.5,pt('FFFFFF',.7)) for i in range(16)];c.restore();vign(c,.75);label(c,'OUT OF THE STORM',780,130,T-b,78)
@shot(v(71)-.3)
def search(c,t,T):
    c.save();sx,sy=shake(t,1.6);c.translate(sx,sy);cam_(c,1.04+.03*t,960,700);mtn(c,1.);snow_(c,790,.95);
    for i in range(5):
        x=180+250*i+24*t;y=930-22*(i%2);dot_man(c,x,y,2.2,OR,t,0,step=t*5+i*1.6,h='FFE08A');q=(t-.5-.55*(i%3))%2.4;i%2==0 and 0<q<1.2 and echo(c,x+24,y-180,q/1.2,170,'FFE08A',8,2,-70,40)
    snow_(c,1010,.85,14,1.);c.restore();fog(c,t*6,820,.3,'8FA0CC',12,6,2.);blow(c,t,130,'DCE7FF',.7,1700);flakes(c,t,110,1700,.8);vign(c,.7);label(c,'WHISTLES IN THE DARK',780,130,T-wd(71,'blowing'),76,bg=YE)
@shot(v(72)-.2)
def lights(c,t,T):
    """down at Paradise: rescue vehicles on the parking lot; the mountain is far behind"""
    c.save();cam_(c,1.+.03*t,960,620);mtn(c,1.);snow_(c,760,.95);[fir(c,x,800,.55,'22345A',t,True) for x in(60,190,1700,1840)];rect(c,-60,900,2040,300,'2A3566');c.drawPath(poly([(-60,900),(1980,880),(1980,910),(-60,930)]),pt('8FA2D0'))
    for i,(x,k_) in enumerate(((330,'E9EEF6'),(1010,'E0523A'))):
        W_=460;y=990;rr(c,x,y-176,W_,140,18,pt(k_));rr(c,x+W_-150,y-120,196,84,18,pt(k_));rr(c,x+W_-128,y-160,96,60,12,pt('6FB7D9'));rect(c,x+10,y-92,W_-20,16,('3E78B8','FFFFFF')[i]);[(c.drawCircle(q,y-30,40,pt('10183F')),c.drawCircle(q,y-30,17,pt('8FA2D0'))) for q in(x+100,x+W_-30)];rr(c,x+W_-240,y-206,90,30,10,pt('FFE9A8'));glow(c,x+W_-195,y-200,330,'FFE9A8',.4);beam(c,x+W_+40,y-70,-24-6*i,900,150,.55);glow(c,x+W_+40,y-70,70,'FFF1B8',.9)
    dot_man(c,236,990,2.2,OR,t,h='FFE08A');c.restore();blow(c,t,90,'DCE7FF',.6,1500);flakes(c,t,90,1500,.8);vign(c,.6);label(c,'EMERGENCY VEHICLES SHINE THEIR LIGHTS',760,130,t-.4,60,bg=YE)
@shot(v(73)-.2)
def close(c,t,T):
    k=sm((T-wd(73,'and still')+1.)/2.6);g=sm((T-v(74)+.2)/1.6);c.drawPaint(pt('18224C'));c.save();cam_(c,1.2+.02*t,lerp(840,1090,k),lerp(500,620,k));mtn(c,1.);snow_(c,560,.85,16,1.)
    for i in range(3):x=300+150*i+34*min(t,4.6)-120*max(0,t-4.6);dot_man(c,x,610-14*(i%2),1.5,OR,t,0,step=t*5+i,h='FFE08A')
    c.drawPath(poly([(-60,1300),(-60,640)]+[(x,640+12*sin(x*.006)) for x in range(-40,2000,50)]+[(2000,1300)]),pt('41538A'));[c.drawPath(poly(spline([(-60,760+i*110),(700,744+i*110),(1300,772+i*110),(2000,756+i*110)],24),False),ln('4C5F98',8)) for i in range(5)]
    c.drawPath(poly([(1370,740),(1450,630),(1540,630),(1500,780)]),pt('27336A'));c.drawPath(ell(1310,850,220,130),pt('27336A'));glow(c,1310,850,300,'FFD98A',.3*(1-.7*g));dot_man(c,1290,960,1.55,VI['jac'],t,h='FFFFFF');c.restore();fog(c,t*6,430,.55,'8FA0CC',9,6,1.6);blow(c,t,110,'DCE7FF',.7,1700,0,620);vign(c,.7+.25*g);lab(c,[(wd(73,'and still')-.1,'CLOSE BY CAN STILL BE HIDDEN',74,YE),(v(74)+.2,'NOBODY FINDS HER',84)],T)
@shot(v(75)-.45)
def call(c,t,T):
    def board(c,x,y,w,h,k=1.,tag='ENLARGED',bg='22305E'):
        if k<=0:return
        c.save();c.translate(float(x),float(y));c.scale(float(k),float(k));rr(c,-w/2+10,-h/2+14,w,h,30,pt(NV,.25));rr(c,-w/2,-h/2,w,h,30,pt('F4EBD6'));rr(c,-w/2+14,-h/2+14,w-28,h-28,22,pt(bg));c.restore();tag and k>.9 and label(c,tag,x,y+h/2+4,9,40)
    a1=v(76)-v(75);a2=v(77)-v(75);L=.85+.12*sin(t*2.2);c.drawPaint(pt('4A6AA6'));c.drawPath(smooth([(-200,1300),(-120,240),(420,60),(1300,40),(1980,260),(2100,1300)],90),pt('6F8FC8'));glow(c,1560,60,900,'EAF4FF',.75);glow(c,1240,600,620,'DDF3FF',.35*L)
    held=lambda c,h1,h2:(c.save(),c.translate(float(h1[0])+7,float(h1[1])-9),c.rotate(12),rr(c,-8,-17,17,34,4,pt('0B1232')),rr(c,-6,-14,13,28,2,pt('BFE0F2')),c.restore())
    man_(c,'ph',t,560,1330,2.9,wz(VI,snow=.5,red=.7),hold=held,hatless=False,pose=P(smile=-.6,fear=(.7,(.9,.5,.0),(a1+.4,.4,.75),(a2+1.,.6,.1)),joy=(0.,(a2+2.6,.6,.55)),crouch=.2,lean=(.05,(.8,.5,.16)),head=(.2,(.8,.4,.04)),gaze=((1,1),(.8,.3,(1,.3))),arm=((40,-30),(.5,.5,(86,-70))),bl=(1.9,4.3,6.4,8.2)),wind=(-10,60))
    board(c,1290,600,470,590,back((t-.5)/.4));kb=back((t-.5)/.4);c.save();c.translate(1290,600);c.scale(max(.001,.68*kb),max(.001,.68*kb));rr(c,-190,-350,380,700,48,pt('0B1232'));rr(c,-168,-318,336,632,26,pt(mixc('8FA9C8','F2FAFF',L)));on=1+int(t*2.2)%3 if T<v(77) else 1+int(t*1.3)%2;[rr(c,-108+i*58,-190-28*i,42,64+28*i,8,pt('2E9E4F' if i<on else 'B4C2D2')) for i in range(4)];q=T-v(77)-.4
    if q>0:pin(c,0,80,q/.35,s=1.2);[c.drawCircle(-100+i*40,165+50*j,11,pt('23305E',sm((q-.4-j-.16*i)/.15))) for i in range(6) for j in(0,1)]
    c.restore();vign(c,.45);lab(c,[(v(75),'THE NEXT MORNING: A SIGNAL',72),(v(76),'A PATCHY LINE',76),(v(77)+.4,'HER COORDINATES',80,YE)],T)
@shot(v(78)-.3)
def morning(c,t,T):
    b=v(80)-.15;c.save();sx,sy=shake(t,1.2);c.translate(sx,sy);cam_(c,1.02+.025*t,960,700);mtn(c,.25);snow_(c,790,.12);team(c,t,60+26*t,850,1.6,4,330,5,1);team(c,t+1,160+30*t,960,2.1,5,300,5,1);snow_(c,1030,.06,14,1.);c.restore();fog(c,t*6,820,.45+.35*sm((T-b)/.8),'F2F6FC',12,6,2.);blow(c,t,120,'FFFFFF',.85,1700);flakes(c,t,110,1700,.9);vign(c,.45,'23305E');lab(c,[(v(78),'NOW THEY KNOW WHERE TO LOOK',72,YE),(v(79),'VOLUNTEERS ARE SEARCHING',74),(b,'HOURS PASS',84)],T)
@shot(wd(80,'before')-.1)
def waits(c,t,T):
    b=ve(80)-.25;o=b-T+t;u=sm((T-b)/1.);c.save();cam_(c,1.45+.07*t,930,780);cave(c,t,.35+.4*u,.3);glow(c,1500,330,520,'EAF4FF',.35);man_(c,'wt',t,900,975,1.5,wz(VI,snow=.6,red=.7),hatless=False,pose=P(smile=-1.3,fear=(.15,(o+.3,.3,.6),(o+1.,.4,.0)),joy=(0.,(o+1.,.4,.8)),crouch=.98,head=(.28,(o+.2,.35,-.1)),gaze=((1,.9),(o+.2,.2,(1,-1))),arm=(30,-30),bl=(.6,1.5)),wind=(-6,60));c.restore()
    if u>0:beam(c,1580,40,132,1500,330,.75*u);glow(c,1500,120,560,'FFF1B8',.6*u)
    vign(c,.85-.35*u)
@shot(v(81)-.35)
def found(c,t,T):
    b=v(82)-.1;c.save();cam_(c,1.30-.03*t,960,660);mtn(c,.1);snow_(c,790,.03);c.drawPath(ell(1070,1003,170,44),pt('9FB3D2'));man_(c,'fd',t,1050,1000,1.4,wz(VI,snow=.5,red=.8,scratch=.7),hatless=False,pose=P(joy=(.5,(.4,.4,1.)),crouch=.12,arm=((40,-20),(.4,.4,(66,-150)),(2.2,.5,(50,-40))),arm2=((40,-20),(.5,.4,(60,-140)),(2.4,.5,(46,-36))),gaze=(-1,-.2),bl=(1.6,3.9,5.6)),f=-1);man_(c,'s1',t,660,1005,1.4,SR_[0],w=(0,40,0,1.),pose=P(joy=(0.,(.3,.4,1.)),arm=((40,-20),(.9,.5,(92,-60))),bl=(2.,4.6)));man_(c,'s2',t,400,1010,1.35,SR_[1],pose=P(joy=(0.,(.5,.4,1.)),arm=((40,-20),(1.,.4,(40,-170)),(3.,.5,(40,-20))),bl=(1.2,4.)));man_(c,'s3',t,1450,1010,1.35,SR_[2],f=-1,pose=P(joy=(0.,(.7,.4,.9)),arm=((40,-20),(1.,.5,(80,-70))),bl=(1.7,5.)));c.restore()
    blow(c,t,14,'FFFFFF',.6,800);fog(c,t*3,860,.12,'FFFFFF',7,5);lab(c,[(v(81),'ALIVE',110,GR),(b,'ONLY MINOR INJURIES',78)],T,760,120)
@shot(v(83)-.3)
def down(c,t,T):
    c.save();u=sm((t-.6)/2.6);cam_(c,1.5-.4*u,lerp(900,960,u),lerp(820,600,u));mtn(c,0.);glow(c,380,260,900,'FFF1C8',.5);gy=lambda x:850+.09*(x-900)+8*sin(x*.01);c.drawPath(poly([(-60,1300)]+[(x,gy(x)) for x in range(-60,2020,40)]+[(2020,1300)]),pt(SN));[dot_man(c,q:=640+92*i+46*t,gy(q)+6,1.25,(OR,VI['jac'],OR,OR)[i],t,0,step=t*5+i,h=('FFE08A','FFFFFF')[i==1]) for i in range(4)];c.restore();blow(c,t,8,'FFFFFF',.6,500);label(c,'SHE WALKS DOWN WITH THEM',780,130,t-.6,76,bg=YE)
# ================================================================ 5 Olympic, Tim Bailey
card(ve(83)+1.6,5)
TB=dict(jac='3E78B8',jac2='2F6098',tro='5B4A3E',hair='4A3226',skin='F0BFA0',short=1)
def drain(c,t,n=0.,far=False):
    """cut through a deep ravine in the forest; floor at y = 985"""
    N=lambda h,q=.72:mixc(h,'16224A',q*n);(woods(c,t,0,n) if far else (olym(c,t,300,False),c.drawPaint(pt(mixc('DDEFC8','16224A',n),.35+.4*n))));c.drawPath(poly([(-60,1300),(-60,330),(420,350),(560,420),(760,860),(900,985),(1420,985),(1600,800),(1740,480),(2020,430),(2020,1300)]),pt(N('7C6A4E')));c.drawPath(poly([(-60,330),(420,350),(560,420),(560,452),(420,384),(-60,364)]),pt(N('6FA05A')));c.drawPath(poly([(1740,480),(2020,430),(2020,464),(1746,520)]),pt(N('6FA05A')));[boulder(c,x,y,w,w*.5,N(k),60+i) for i,(x,y,w,k) in enumerate(((880,1000,150,'9A927F'),(1450,1000,170,'8E8674')))];[fern(c,x,y,.45,t,N('5E9A4E')) for x,y in((180,345),(360,356),(1860,460))]
@shot(v(85)-.15)
def t_hike(c,t,T):
    b=wd(86,'when he')-.15;o=b-T+t;c.save();cam_(c,1.+.02*t,960,640);olym(c,t,50*t);e_=sm((T-b+.9)/.9)
    if e_>0:x_=1960-620*e_;c.drawPath(poly([(x_,1300),(x_-30,1100),(x_+6,1004),(x_+40,992),(2100,992),(2100,1300)]),pt('6E5D44'));c.drawPath(poly([(x_+14,996),(x_+80,1040),(x_+190,1180),(x_+260,1300),(2100,1300),(2100,-60),(x_+60,-60),(x_+60,700)]),pt('BFD8B8',.0));c.drawPath(poly([(x_+20,990),(2100,1300),(2100,860),(x_+320,880)]),pt('5B4C38'));c.drawPath(poly(spline([(x_+8,998),(x_+110,1050),(x_+260,1150),(2060,1290)],16),False),ln('8A7452',14));c.drawPath(ell(x_-10,1000,60,13),pt('6FA05A'))
    f_=max(0.,T-b-.25);c.save()
    if f_>0:c.translate(430+760,1005-150);c.translate(330*f_,420*f_*f_);c.rotate(min(95,150*f_));c.translate(-(430+760),-(1005-150))
    man_(c,'tb1',t,430,1005,1.3,wz(TB,dirt=lambda q:.6*sm((q-o-.3)/.5)),shade=f_<=0,wind=(-10,60),D=16,w=(0,760,0,o+.2),pose=P(bl=(1.3,4.),smile=(.5,(o,.2,-.6)),fear=(0.,(o,.15,1.)),lean=(.04,(o,.35,.5)),arm=(None,(o,.2,(96,-60))),arm2=(None,(o,.2,(120,-40)))));c.restore();[c.drawCircle(1200+60*i%170+260*q,1000+620*q*q-120*q,6+3*(i%3),pt('8A7452',1-q)) for i in range(12) for q in [(T-b-.2-.05*i)] if 0<q<1];c.restore();vign(c,.25+.5*sm((T-b)/.5));lab(c,[(v(85),'AUGUST 2012',74,YE),(v(86),'TIM BAILEY, DAY TWO OF THREE',68),(b,'HE FALLS',96)],T,740)
@shot(v(87)-.2)
def t_fall(c,t,T):
    """46 m = the full height at this scale: a person is about 40 px"""
    c.save();sx,sy=shake(t,3.*(t<1.6));c.translate(sx,sy);olym(c,t,300,False);c.drawPaint(pt('DDEFC8',.4));c.drawPath(poly([(-60,1300),(-60,150),(620,150),(700,190),(790,520),(880,800),(960,1000),(1480,1000),(1580,700),(1700,330),(2020,250),(2020,1300)]),pt('7C6A4E'));rect(c,-60,140,680,24,'6FA05A');[fir(c,x,150,.42,'3E6B52',t) for x in(60,170,300,430)];[c.drawPath(poly(spline([(-60,300+i*130),(400,290+i*130),(720+i*42,320+i*130)],12),False),ln('6E5D44',7)) for i in range(5)];[boulder(c,x,y,w,w*.5,k,60+i) for i,(x,y,w,k) in enumerate(((1300,1006,90,'9A927F'),))]
    X=spline([(610,150),(690,180),(790,500),(880,780),(970,985),(1060,1000)],40);q=sm((t-.1)/1.7);p=X[int(q*(len(X)-1))];c.save();c.translate(float(p[0])+8,float(p[1]));c.rotate(22*sin(pi*q));dot_man(c,0,0,.42,TB['jac'],t);c.restore();c.restore();k=sm((t-1.)/1.2);c.drawLine(1180,150,1180,150+850*k,ln('E0453A',9));k>.95 and [c.drawLine(1150,y,1210,y,ln('E0453A',9)) for y in(150,1000)];pulse(c,1068,985,48,44,t-2.,w=7);vign(c,.45);label(c,'ABOUT 150 FEET',1430,560,T-wd(87,'about'),80,bg=YE)
@shot(v(88)-.2)
def t_hurt(c,t,T):
    b=v(89)-.1;d=v(90)-.1;o=b-T+t;c.save();cam_(c,1.6+.02*t,1130,800);drain(c,t);pers(c,'tb2',t,1090,992,1.15,wz(TB,dirt=1.,tear=1.,scratch=1.),crouch=.92,smile=-1.1,fear=(.4,(o+.4,.5,.75)),head=(.24,(o+.3,.4,-.04),(o+3.4,.5,.1)),gaze=((1,1),(o+.3,.3,(1,-1)),(o+3.4,.3,(1,.2))),arm=((40,-10),(.4,.5,(62,8)),(o+3.4,.5,(36,-36))),bl=(1.,2.6,4.7,6.9));c.restore()
    k=back((T-b-.1)/.4)*(1-sm((T-d)/.3))
    if k>0:days(c,[('FRI',T-b,'DDEFC8','LEFT'),('SAT',T-b-.3,'FFB3A0','THE FALL'),('SUN',T-wd(89,'tomorrow'),YE,'DUE HOME')],470,T-b,230,1220,62)
    vign(c,.55);lab(c,[(v(88),'A HURT ANKLE, AND NO WAY OUT',68),(b,'DUE HOME SUNDAY',80,YE),(d,'SO HE STAYS WHERE HE IS',72)],T,740)
def fire(c,x,y,s,t):
    c.save();c.translate(float(x),float(y));c.scale(s,s);[c.drawPath(tube([(-46,4-6*i),(46,-10+12*i)],[8,8]),pt('5B4334')) for i in(0,1)]
    for r,h in((1.,'F0702A'),(.62,'FFCD40')):w=sin(t*9)*6;c.drawPath(smooth([(-34*r,-6),(-30*r,-44*r),(-8*r+w*.5,-70*r),(4*r+w,-112*r),(20*r+w*.4,-66*r),(34*r,-40*r),(32*r,-6)],50),pt(h))
    c.restore();glow(c,x,y-50*s,240*s,'FFB04A',.4+.06*sin(t*11))
def smoke(c,x,y,t,L=520,s=1.):
    for i in range(16):u=(t*.16+i/16)%1;c.drawCircle(x+70*u*u*s+16*sin(u*9+i),y-L*u,(12+58*u)*s,pt('E6E9EE',.75*(1-u)*min(1,u*8)))
@shot(v(91)-.2)
def t_fire(c,t,T):
    b=wd(91,'and he')-.1;o=b-T+t;n=.35*sm(t/3);c.save();cam_(c,1.5-.04*t,1160,760);drain(c,t,n);T>b+.3 and (smoke(c,1270,900,t,620*sm((T-b)/3),.7),fire(c,1270,992,.8*back((T-b-.3)/.5),t));pers(c,'tb3',t,1040,992,1.15,wz(TB,dirt=1.,tear=1.,scratch=1.,wrap=1.),crouch=.9,smile=-.2,gaze=((1,-1),(o+.2,.3,(1,.8))),head=(-.08,(o+.2,.4,.16)),arm=((44,-6),(.3,.4,(50,-160)),(1.1,.3,(74,-140)),(1.5,.3,(46,-165)),(o+.1,.4,(70,-30))),bl=(1.,3.));c.restore();vign(c,.5);lab(c,[(v(91),'EASY TO SEE',76),(b,'A SIGNAL FIRE',84,YE)],T,740)
@shot(v(92)-.2)
def t_days(c,t,T):
    w_=lambda i,s:T-wd(i,s);dots(c,'2F6B57','387762',t);days(c,[('SAT',t-.1,'FFB3A0','THE FALL'),('SUN',t-.3,YE,'MISSING'),('MON',-1,YE,''),('TUE',w_(93,'Tuesday'),OR,'SEARCH'),('WED',w_(94,'Wednesday'),GR,'')],470,t+.6,300);person_icon(c,360+300*min(4.,max(0,(t-.2)*.66)),760,1.7,CY);x=360+300*min(4.,max(0,(t-.2)*.66));c.drawLine(360,850,x,850,ln(CY,14));label(c,'ALONE IN THE RAVINE',960,950,t-.8,62);vign(c,.35);label(c,'REPORTED MISSING, THEN SEARCHED FOR',760,130,t-.4,62,bg=YE)
@shot(wd(94,'a team')-.15)
def t_hear(c,t,T):
    b=v(95)-.1;o=b-T+t;c.save();cam_(c,1.04+.02*t,960,640);olym(c,t,900);[pers(c,'th%d'%i,t,330+330*i,1010,1.45,SR_[i],w=(0,120,0,1.2),head=(0.,(1.4+.1*i,.3,-.1)),gaze=((1,0),(1.4,.2,(1,-.5))),arm=((40,-20),(1.5+.2*i,.4,((104,-128),(56,-150))[i]) ,(o+.1,.4,((84,-120),(60,-40))[i])),smile=(0.,(1.5,.3,-.3)),bl=(1.1,3.4,5.)) for i in(0,1)];c.restore();T<b and [echo(c,1880,520,((t-1.+.6*j)%1.8)/1.5,560,'FFFFFF',11,3,140,220) for j in(0,1) if t>1.];vign(c,.35);label(c,'SOMETHING IN THE DISTANCE',740,130,T-wd(94,'hears'),68)
def woods(c,t,cam=0.,n=0.):
    """over the tree tops: sky, hills and rows of firs"""
    N=lambda h:mixc(h,'16224A',.7*n);sky(c,[(0,N('8FC6DC')),(300,N('BFE0E0')),(560,N('E6F2DC'))]);peak(c,420-cam*.1,760,1300,340,N('7E9FA0'),0,31,.8);peak(c,1500-cam*.1,760,1400,430,N('6F9294'),.12,32,.8)
    for q,(y,s_,h) in enumerate(((700,.5,'5E8A72'),(800,.75,'477A60'),(930,1.05,'2F5D4A'))):
        wavy(c,y-10,N(dk(h,.1)),14,.004,q*1.7);[fir(c,(x-cam*(.3+.25*q))%2300-150,y+16*sin(x),s_,N(h),t) for x in range(40+37*q,2300,int(150*s_+30))]
@shot(v(95)-.2)
def t_look(c,t,T):
    c.save();cam_(c,1.+.02*t,960,560);woods(c,t,120*t);hel(c,lerp(-250,1150,sm(t/2.8)),430,.9,t,n=0,tilt=7*(1-sm((t-2.)/.8)));c.restore();vign(c,.3);label(c,'A HELICOPTER GOES TO LOOK',740,130,t-.3,68,bg=YE)
@shot(v(96)-.25)
def t_lift(c,t,T):
    b=v(97)-.1;n=.45*sm((T-b)/1.);u=T-b;c.save();cam_(c,1.06,960,560);drain(c,t,n,True);y=992;up=sm((u-1.4)/3.);from harness import lifted,close,RES;K_=dict(RES,jac=TB['jac'],tro=TB['tro'],skin=TB['skin'],head=TB['hair'],dirt=1,tear=1);T>b and glow(c,1286,y-60-lerp(0,430,up),170,'FFF6D8',.75);lifted(c,lerp(500,1270,sm(t/1.5)),365,.95,t,0 if u<0 else (lerp(60,y-365-115,sm(u/1.3)) if u<1.4 else lerp(y-480,150,up)),1 if u>1.4 else 0,(K_,),tilt=6*(1-sm((t-1.)/.6)));u<1.4 and dot_man(c,1286,y,.95,TB['jac'],t,1.);u<0 and pulse(c,1286,940,90,100,t-.5);c.restore();close(c,450,560,190,t,back((u-1.6)/.4),1,(K_,));vign(c,.35+.3*n);lab(c,[(v(96),'THERE HE IS',90,GR),(b,'LIFTED OUT THAT EVENING',72),(wd(97,'four days'),'FOUR DAYS AFTER HIS FALL',72,YE)],T,740)
# ================================================================ 4 Olympic, Jerren Fisher
card(ve(97)+1.4,4)
FI=dict(jac='E8A23E',jac2='C98430',tro='3A4A7A',hair='6B4A34',skin='F2C9A8',short=1)
@shot(v(99)-.15)
def f_gone(c,t,T):
    b=wd(99,'and he')-.15;o=b-T+t;q=sm((T-b)/.8);c.save();cam_(c,1.+.02*t,960,640);seven(c,t,.75*q,40*t);T<b+.7 and pers(c,'f1',t,lerp(760,760,0),1005,1.25,FI,w=(0,1500,0,o+1.9),bl=(1.3,)) if 0 else None;q_=min(1,t/4.4);x=640+620*q_;q_<1 and dot_man(c,x,985-150*q_,lerp(2.3,.35,q_**.7),FI['jac'],t,step=t*7,h='6B4A34',leg='3A4A7A');post(c,430,985,('TRAIL',),1.);c.restore();stormc(c,t,.8*q);rainf(c,t,int(80*q));vign(c,.25+.4*q);lab(c,[(v(99),'JERREN FISHER',78,YE),(b,'NOT BACK',90)],T,740)
@shot(v(100)-.2)
def f_teams(c,t,T):
    b=v(101)-.1;d=v(102)-.1;T_=T-b
    if T<b:c.save();dots(c,'4A4482','54509A',t);topo(c,900,590,1300,760,back(t/.4),14,'D6E4D8','9DB8A6',lambda:([arrow(c,p,q,OR,sm((T-wd(100,'from two')+.5-.3*i)/1.),20) for i,(p,q) in enumerate((((-560,-250),(-190,-60)),((560,260),(200,90))))],question(c,0,60,190,(t-.8)/.4)));c.restore();vign(c,.3)
    else:
        sx,sy=shake(t,2.);c.save();c.translate(sx,sy);cam_(c,1.05+.02*T_,960,680);seven(c,t,1.);[pers(c,'fs%d'%i,t,300+330*i,1010,1.35,wz(SR_[i],wet=1.,dirt=.35),w=(0,260,2.,12.),lean=.26,head=.2,smile=-.6,gaze=(1,.3),wind=(-460,30),arm=((40,-20),(3.4+i*.4,.5,(80,-120))) if i==1 else None,bl=(2.,4.,6.)) if i!=2 else pers(c,'fs2',t,960,1010,1.35,wz(SR_[2],wet=1.,dirt=.3),w=(0,260,2.,12.),lean=.26,head=.2,smile=-.6,gaze=(1,.3),wind=(-460,30),bl=(3.,5.)) for i in range(3)];c.restore();stormc(c,t,1.);rainf(c,t,200,.5,'C9D6EE',-90);blow(c,t,30,'DCE6FF',.4,1500);vign(c,.6)
    lab(c,[(v(100),'THURSDAY: IN FROM TWO SIDES',68,YE),(b,'COLD, RAIN, WIND',80),(d,'NO AIRCRAFT CAN HELP',74,YE)],T,740)
@shot(v(103)-.2)
def f_week(c,t,T):
    seven(c,t,1.,300);c.drawPaint(pt('141A44',.5));stormc(c,t,1.,60,'2E3654');rainf(c,t,110,.4);dot_man(c,960,1000,1.3,FI['jac'],t,h='6B4A34');n=int(min(7,1+max(0,(t-.2)*2.6)));[days(c,[(s_,t-.2-.36*i,'FFB3A0' if i<6 else YE,'') for i,s_ in enumerate(('1','2','3','4','5','6','7'))],470,t+.6,215,sz=92)];vign(c,.6);label(c,'ABOUT A WEEK',740,130,T-wd(103,'about'),84,bg=YE)
@shot(v(104)-.2)
def f_voice(c,t,T):
    b=v(105)-.1;d=v(106)-.1;e=v(107)-.1;o=b-T+t;c.save();cam_(c,1.04+.03*t,900,640);seven(c,t,.7);[pers(c,'fv%d'%i,t,330+310*i,1010,1.5,wz(SR_[(0,2)[i]],wet=.8,dirt=.5),gaze=((1,.2),(o+.3,.15,(1,-1))),head=(.1,(o+.25,.3,-.16)),smile=(-.5,(d-b+o,.4,.9),(e-b+o+.4,.5,-.4)),arm=((40,-20),(o+.4+.2*i,.35,((104,-128),(60,-60))[i]),(d-b+o,.35,((60,-150),(90,-120))[i]),(e-b+o+.5,.5,(40,-20))),wind=(-260,30),bl=(1.2,3.9,6.4,8.)) for i in(0,1)];c.restore();rainf(c,t,60,.35);T>b and T<e+.4 and [echo(c,1880,380,((T-b+.7*j)%2.)/1.6,620,YE,13,3,130,210) for j in(0,1)];T<b+.3 and clock(c,1420,470,170,4.6,back((t-.2)/.4));vign(c,.5);lab(c,[(v(104),'SUNDAY, 4:36 P.M.',82,YE),(b,'A VOICE',100),(d,'IT’S HIM',100,GR),(e,'HEARING ISN’T REACHING',74)],T,740)
def hill4(c,t,st=0.):seven(c,t,st);c.drawPath(poly([(640,1300)]+[(x,1030-.42*(x-700)+18*sin(x*.012)) for x in range(700,2021,40)]+[(2020,1300)]),pt('48776E'));[fir(c,x,1036-.42*(x-700)+18*sin(x*.012),.62,'2C5650',t) for x in(980,1130,1690,1850)]
hy=lambda x:1030-.42*(x-700)+18*sin(x*.012)
@shot(v(108)-.2)
def f_break(c,t,T):
    b=wd(108,'and the Coast')-.1;k=1-sm((t-.6)/2.4);seven(c,t,k,200);stormc(c,t,k,60,'5E6884');k>.15 and rainf(c,t,int(140*k));glow(c,1300,240,900,'FFE9B8',.5*(1-k));T>b and hel(c,lerp(-300,1250,sm((T-b)/2.8)),400,.9,t,band_=OR if 0 else None) if 0 else (T>b and heli(c,lerp(-400,1250,sm((T-b)/2.8)),400,.9,t,body='F4F6F8',band_='E0453A',tilt=6));[dot_man(c,300+130*i,1000,2.1,OR,t,1.*(T>b)) for i in(0,1)];vign(c,.3);lab(c,[(v(108),'A BREAK IN THE STORM',76,YE),(b,'THE COAST GUARD SENDS HELP',68)],T,740)
@shot(v(109)-.2)
def f_spot(c,t,T):
    b=wd(109,'on a hill')-.1;c.save();u=sm((t-2.2)/1.6);cam_(c,1.+.3*u,lerp(960,1200,u),lerp(540,640,u));hill4(c,t,.1);c.drawPaint(pt('4A3A7A',.22));dot_man(c,1410,hy(1410)+4,1.,FI['jac'],t,1.);heli(c,lerp(900,1300,sm(t/2.8)),462,.95,t,band_='E0453A');c.restore();T>b and pulse(c,1233,575,110,120,T-b-.6);t<2.6 and clock(c,330,430,140,7.25,back((t-.2)/.4)*(1-sm((t-2.2)/.3)));vign(c,.45);lab(c,[(v(109),'ABOUT 7:15 P.M.',84),(b,'ON A HILLSIDE',84,YE)],T,440)
@shot(v(110)-.2)
def f_lift(c,t,T):
    b=wd(110,'and he')-.1;c.save();cam_(c,1.06,1000,560);hill4(c,t);c.drawPaint(pt('4A3A7A',.25));y=hy(1410);k=.95;gone=min(1,max(0,(t-3.)/3.2))**1.6;x=1410-1900*gone;Y=340-20*gone
    from harness import lifted,close,RES;K_=dict(RES,jac=FI['jac'],tro=FI['tro'],skin=FI['skin'],head=FI['hair'],dirt=1);lifted(c,x,Y,1.,t,lerp(60,y-Y-115,sm(t/1.1)) if t<1.2 else lerp(y-Y-115,130,sm((t-1.2)/2.)),1 if t>1.2 else 0,(K_,),band_='E0453A',fx=-1,tilt=8*sm(gone*4));t<1.2 and dot_man(c,1410,y+4,.95,FI['jac'],t);c.restore();close(c,430,520,190,t,back((t-1.3)/.4)*(1-sm((t-3.1)/.4)),1,(K_,),'9C8FC8');vign(c,.4);lab(c,[(v(110),'LIFTED OUT',82,YE),(b,'IN STABLE CONDITION',76,GR)],T,740)
