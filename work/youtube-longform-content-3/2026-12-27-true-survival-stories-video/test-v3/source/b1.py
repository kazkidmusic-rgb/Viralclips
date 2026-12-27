"""Test of a new, more exciting way of telling: opening + Mount Rainier. The camera stays with the people, the light follows the danger."""
from w import *
from s1 import cam_
VI=dict(jac='A24BE0',jac2='7E35B8',tro='2E3A5E',hair='7A4A32',skin='F0BFA0',hat='FFFFFF',band='E77C8A',beanie=1)
SN='E9F1FA'
def shake(t,a):return a*(sin(t*31)+.6*sin(t*47+1)),a*(sin(t*37+2)+.6*sin(t*53))
def vign(c,k=.75,h='060A1E'):
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(960,540),1180,[col(h,0),col(h,0),col(h,k)],[0,.45,1.]));c.drawPaint(p)
def glow(c,x,y,r,h,a):c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(float(x),float(y)),float(r),[col(h,a),col(h,0)])))
def beam(c,x,y,ang,L,w,a=.5,h='FFF1B8'):
    c.save();c.translate(float(x),float(y));c.rotate(float(ang));p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(float(L),0)],[col(h,a),col(h,0)]));c.drawPath(poly([(0,-6),(L,-w),(L,w),(0,6)]),p);c.restore()
def mtn(c,n=0.,z=0.):
    """the mountain; n = how dark"""
    a,b=mixc('B9C9E2','1B2550',n),mixc('E8EEF6','33406E',n);sky(c,[(0,a),(420,b)]);m=lambda h,q:mixc(h,q,n)
    peak(c,1180,980,2100,860-z,m('9DB0D2','27335F'),.62,3,.9,m('FFFFFF','6E7FAE'));peak(c,280,1000,1300,430,m('8FA3C8','222D57'),.5,5,1.,m('F4F8FF','5E6F9E'))
def snow_(c,y,n=0.,amp=26,ph=.6):wavy(c,y,mixc(SN,'3A4877',n),amp,.0032,ph)
def flakes(c,t,n=90,v=900,a=.9,y1=1080,seed=8):
    g=np.random.default_rng(seed)
    for i in range(n):z=g.uniform(.4,1.5);x=2050-(g.uniform(0,2200)+t*v*z)%2200;y=(g.uniform(0,1200)+t*150*z)%1200-60;y<y1 and c.drawCircle(x,y,3+4.5*z,pt('FFFFFF',a))
# ---------------------------------------------------------------- opening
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
    vign(c,.7);q=T-v(4);label(c,'TEN TRUE STORIES',800,140,T-v(3)-.1,96,bg=YE)
@shot(v(5)-.3)
def beamq(c,t,T):
    c.save();cam_(c,1.+.07*t,960,680);mtn(c,1.);snow_(c,800,1.);x=960;a=52+34*sin(t*1.25+2.6)
    heli(c,960+330*sin(t*.55-1.2),470,.6,t);beam(c,970+330*sin(t*.55-1.2),510,a+38,760,130,.6);glow(c,1240,840,70,'FFD98A',.25);dot_man(c,1240,890,1.15,VI['jac'],t,1.,h='FFFFFF');snow_(c,960,1.,14,3.);c.restore();blow(c,t,70,'C9D6F2',.5,1200);flakes(c,t,60,1400,.6);vign(c,.85);label(c,'WILL HELP COME IN TIME?',800,140,T-v(5)-.1,88)
card(ve(5)+.8,6)
# ---------------------------------------------------------------- Mount Rainier
@shot(v(7)-.1)
def lost(c,t,T):
    b=v(8)-.1;u=sm((T-b)/3.2);c.save();cam_(c,1.+1.5*u,lerp(960,870,u),lerp(560,735,u));mtn(c,.12);snow_(c,790,.06);dot_man(c,870+12*t,850,.95,VI['jac'],t,0,step=t*5,h='FFFFFF');snow_(c,900,.0,16,2.);c.restore()
    blow(c,t,int(30+70*u),'FFFFFF',.8,1100);fog(c,t*5,760,.3+.4*u,'FFFFFF',11,4,1.6);flakes(c,t,90,1300);vign(c,.35,'23305E')
    label(c,'MOUNT RAINIER, MARCH 2020',780,130,t-.2 if T<b else -1,74,bg=YE);label(c,'LOST, HIGH ABOVE PARADISE',780,130,T-b-.1,74)
@shot(v(9)-.25)
def allwhite(c,t,T):
    a,b,d=(sm((T-v(i)+.1)/.9) for i in(9,10,11));sx,sy=shake(t,2.);c.save();c.translate(sx,sy);cam_(c,1.+.035*t,960,560);mtn(c,.12);c.drawPaint(pt('F6F9FD',b));snow_(c,760,.0);c.drawRect(skia.Rect.MakeLTRB(-60,740,2000,1200),pt('F6F9FD',.75*a))
    for i in range(9):q=1-sm((T-v(11)-.13*(8-i))/.55);c.drawPath(ell(560-78*i,1012+(i%2)*26,34,12),pt('A9BDDB',q))
    c.restore();man_(c,'lw',t,820,1180,2.5,VI,hatless=False,pose=P(smile=-1.1,lean=.14,head=.06,gaze=(-1,0) if T>v(11)-.2 else(1,-.3),arm=((40,-20),(.5,.4,(74,-116))),bl=(1.6,3.2,4.9)),wind=(-420,30))
    blow(c,t,130,'DCE7F5',.9,1700,0,1080);flakes(c,t,120,1700);c.drawPaint(pt('FFFFFF',.30*d))
@shot(ve(11)+.55)
def dark(c,t,T):
    n=sm((T-v(12)+.7)/1.8);b=v(13)-.1;c.save();sx,sy=shake(t,2.5*n);c.translate(sx,sy);cam_(c,1.+.05*t,900,640);mtn(c,n);snow_(c,800,n);c.restore();man_(c,'dk',t,800,1060,1.75,VI,hatless=False,pose=P(smile=-1.1,lean=.2,head=.14,crouch=.18,gaze=(1,.2),arm=((40,-20),(.4,.5,(66,-104))),bl=(1.4,3.,4.4)),wind=(-460,30));blow(c,t,130,mixc('FFFFFF','A9BBE6',n),.75,1700);flakes(c,t,110,1700,.8);vign(c,.35+.5*n)
@shot(v(14)-.25)
def dig(c,t,T):
    c.save();sx,sy=shake(t,1.8);c.translate(sx,sy);cam_(c,1.12+.05*t,960,700);mtn(c,1.);snow_(c,780,.95);k=min(1,t/3.6);X=1010
    c.drawPath(ell(X+50,985,190*(.35+.65*k),64*(.35+.65*k)),pt('1C2650'));c.drawPath(smooth([(X+190,990),(X+240,990-90*k),(X+330,990-130*k),(X+430,990-70*k),(X+480,1000)],50),pt('8FA2D0'));f=t*1.55%1.;ph=int(t*1.55)
    man_(c,'dg',t,X-170,1010,1.5,VI,hatless=False,pose=lambda q:dict(P(smile=-1.1,bl=(1.,2.6)) (q),lean=.42+.10*sin(q*2*pi*1.55),head=.2,crouch=.72,gaze=(1,1),arm=(74+20*sin(q*2*pi*1.55),-22-34*max(0,sin(q*2*pi*1.55))),arm2=(70-20*sin(q*2*pi*1.55),-18-34*max(0,-sin(q*2*pi*1.55)))),wind=(-460,30))
    g=np.random.default_rng(ph)
    for i in range(16):a=g.uniform(-1.25,-.35);r=g.uniform(260,560);c.drawCircle(X+70+cos(a)*r*f,960+sin(a)*r*f*1.1+620*f*f,g.uniform(6,17),pt('E9F1FF',1-f*.7))
    c.restore();blow(c,t,120,'A9BBE6',.75,1700);flakes(c,t,90,1700,.7);vign(c,.8);label(c,'SHE DIGS',780,130,T-v(14)-.3,84,bg=YE)
def cave(c,t,lit=.25,storm=1.,open_=0.):
    """cut through the snow: storm above, a small hole below; lit = light inside; open_ = 0..1 hole opened from above"""
    c.drawPaint(pt('18224C'));stars=0;blow(c,t,int(110*storm),'A9BBE6',.8,1800,-20,330);c.drawPath(poly([(-20,1200),(-20,330)]+[(x,330+14*sin(x*.006+1)) for x in range(0,1960,50)]+[(1960,1200)]),pt('41538A'));[c.drawPath(poly(spline([(-20,440+i*120),(700,424+i*120),(1300,452+i*120),(1960,436+i*120)],24),False),ln('4C5F98',9)) for i in range(6)]
    c.drawPath(poly([(1230,520),(1420,310),(1590,310),(1440,620)]),pt('27336A'));H_=[(470,960),(440,700),(600,520),(930,460),(1270,500),(1440,690),(1420,950),(960,1010)];c.drawPath(smooth(H_,90),pt('27336A'));c.drawPath(smooth([(x*.95+48,y*.95+40) for x,y in H_],90),pt(mixc('33427C','8E9FD6',lit)));glow(c,930,800,520,'FFD98A',.5*lit)
@shot(v(15)-.15)
def incave(c,t,T):
    b=v(16)-.1;c.save();z=1.+.10*t;cam_(c,z,960,lerp(430,700,sm(t/2.4)));cave(c,t,.18);man_(c,'cv',t,900,975,1.5,VI,hatless=False,pose=P(smile=-1.1,crouch=.98,head=.08,gaze=(1,-1),arm=(34,-40),bl=(1.,2.4)),wind=(-10,60));g=np.random.default_rng(4);[c.drawCircle(g.uniform(560,1360),470+(g.uniform(0,520)+t*50)%520,3.5,pt('FFFFFF',.7)) for i in range(16)];c.restore();vign(c,.75);label(c,'OUT OF THE STORM',780,130,T-b,78)
@shot(v(17)-.35)
def call(c,t,T):
    o=T<v(20)-.05;L=(.75+.25*sin(t*23)*(sin(t*3.1)>.2)) if o else 0;c.drawPaint(pt('0B1232'));glow(c,1130,600,900,'8FD0FF',.42*L);c.save();c.translate(0,20*sin(t*.9));man_(c,'ph',t,560,1330,2.9,VI,hatless=False,pose=P(smile=-1.1,crouch=.2,lean=.12,head=.10,gaze=(1,.5),arm=(86,-70),bl=(1.3,3.7,5.5,7.4)),wind=(-10,60));c.restore();not o and c.drawPaint(pt('060A1E',.62*sm((T-v(20)+.05)/.25)))
    c.save();c.translate(1240,600);c.rotate(4+1.4*sin(t*2.3));rr(c,-190,-350,380,700,48,pt('05081A'));rr(c,-168,-318,336,632,26,pt(mixc('10183F','DDEFFB',L if o else .02)))
    if o:
        on=1+int(t*2.2)%3 if T<v(19) else 1+int(t*1.3)%2;[rr(c,-108+i*58,-190-28*i,42,64+28*i,8,pt('2E9E4F' if i<on else 'B4C2D2',max(.3,L))) for i in range(4)];q=T-v(19)-.4
        if q>0:pin(c,0,80,q/.35,s=1.2);[c.drawCircle(-100+i*40,165,11,pt('23305E',sm((q-.4-.16*i)/.15))) for i in range(6)];[c.drawCircle(-100+i*40,215,11,pt('23305E',sm((q-1.4-.16*i)/.15))) for i in range(6)]
    c.restore();vign(c,.7);label(c,'A PATCHY LINE',780,130,T-v(17)-.6 if T<v(19) else -1,76);label(c,'HER COORDINATES',780,130,T-v(19)-.4 if o else -1,80,bg=YE)
def team(c,t,x0,y0,s,n=4,dx=170,sp=5,step=1):
    for i in range(n):x=x0+dx*i;y=y0-22*(i%2);a=5+15*sin(t*1.1+i*1.7);beam(c,x+16*s,y-84*s,a,760,150,.5);dot_man(c,x,y,s,OR,t,0,step=t*sp*step+i*1.6,h='FFE08A');glow(c,x+12*s,y-84*s,40,'FFF1B8',.8)
@shot(v(21)-.35)
def search(c,t,T):
    b=v(23)-.15;c.save();sx,sy=shake(t,1.6);c.translate(sx,sy);cam_(c,1.02+.03*t,960,700);mtn(c,.92);snow_(c,790,.8);n=4 if T<v(24) else min(8,4+int((T-v(24)+.2)/.28));team(c,t,120+26*t,930,2.,min(n,8),190);snow_(c,1010,.7,14,1.);c.restore();k=.62-.3*sm((T-b)/.8)+.25*sm((T-v(22))/.6)*(T<b);fog(c,t*6,820,k,'A9B8DC',12,6,2.);blow(c,t,130,'DCE7FF',.7,1700);flakes(c,t,110,1700,.8);vign(c,.7);label(c,'THEY CAN BARELY SEE',780,130,T-v(22) if T<b else -1,78);label(c,'VOLUNTEERS JOIN THE SEARCH',780,130,T-v(24),74,bg=YE)
@shot(v(25)-.2)
def close(c,t,T):
    k=sm((T-wd(25,'and still')+1.)/2.6);c.drawPaint(pt('18224C'));c.save();cam_(c,1.2+.03*t,lerp(840,1090,k),lerp(500,620,k));mtn(c,.95);snow_(c,560,.75,16,1.);team(c,t,300+34*t,610,1.5,3,150);c.drawPath(poly([(-60,1300),(-60,640)]+[(x,640+12*sin(x*.006)) for x in range(-40,2000,50)]+[(2000,1300)]),pt('41538A'));[c.drawPath(poly(spline([(-60,760+i*110),(700,744+i*110),(1300,772+i*110),(2000,756+i*110)],24),False),ln('4C5F98',8)) for i in range(5)]
    c.drawPath(poly([(1370,740),(1450,630),(1540,630),(1500,780)]),pt('27336A'));c.drawPath(ell(1310,850,220,130),pt('27336A'));glow(c,1310,850,300,'FFD98A',.3);dot_man(c,1290,960,1.55,VI['jac'],t,h='FFFFFF');pulse(c,1310,850,240,150,T-wd(25,'and still'),YE);c.restore();fog(c,t*6,430,.55,'A9B8DC',9,6,1.6);blow(c,t,110,'DCE7FF',.7,1700,0,620);vign(c,.7);label(c,'SO CLOSE, AND STILL HIDDEN',780,130,T-wd(25,'and still')+.1,74,bg=YE)
@shot(v(26)-.5)
def waits(c,t,T):
    b=v(27)-.35;u=sm((T-b)/1.5);c.save();cam_(c,1.45+.07*t,930,780);cave(c,t,.10+.5*u,.5);man_(c,'wt',t,900,975,1.5,VI,hatless=False,pose=P(smile=-1.1,crouch=.98,head=((0,.22),) if 0 else .20,gaze=(1,.8) if T<b+.5 else(1,-1),arm=(30,-30),bl=(.9,1.6,2.9,3.3)),wind=(-6,60));g=np.random.default_rng(4);[c.drawCircle(g.uniform(560,1360),470+(g.uniform(0,520)+t*40)%520,3.2,pt('FFFFFF',.6)) for i in range(14)];c.restore()
    if u>0:beam(c,1580,40,132,1500,330,.75*u);glow(c,1500,120,560,'FFF1B8',.6*u)
    vign(c,.88-.3*u)
@shot(v(28)-.55)
def found(c,t,T):
    n=1-sm((t+.2)/3.);c.save();cam_(c,1.26-.03*t,960,640);mtn(c,.55*n);glow(c,430,300,900,'FFD98A',.75*(1-n));snow_(c,790,.35*n);c.drawPath(ell(1070,1003,170,44),pt(mixc('9FB3D2','2A3768',n)));man_(c,'fd',t,1050,1000,1.35,VI,hatless=False,pose=P(crouch=.25,arm=((40,-20),(.5,.5,(70,-120)),(2.4,.5,(50,-40))),gaze=(-1,-.2),smile=1.6,bl=(1.6,3.9,5.6)),f=-1);man_(c,'s1',t,640,1005,1.35,SR_[0],w=(0,60,0,1.),pose=P(arm=((40,-20),(.9,.5,(92,-60))),smile=1.4,bl=(2.,4.6)));man_(c,'s2',t,440,1010,1.3,SR_[1],pose=P(arm=((40,-20),(1.3,.4,(40,-170)),(3.,.5,(40,-20))),smile=1.4,bl=(1.2,4.)));man_(c,'s3',t,1420,1010,1.3,SR_[2],f=-1,pose=P(arm=((40,-20),(1.,.5,(80,-70))),smile=1.4,bl=(1.7,5.)));c.restore()
    blow(c,t,int(60*n)+8,'FFFFFF',.6,800);fog(c,t*3,860,.35*n,'DCE7FF',7,5);vign(c,.45*n);label(c,'ALIVE',780,140,T-v(28),110,bg='9BE08A');
@shot(v(30)-.3)
def wide(c,t,T):
    c.save();cam_(c,1.7-.62*sm(t/3.6),1000,lerp(840,600,sm(t/3.6)));mtn(c,0.);glow(c,380,260,900,'FFD98A',.8);snow_(c,790,0.);c.drawPath(ell(1090,880,64,18),pt('8FA6CE'));[dot_man(c,900+62*i+10*t,872-6*(i%2),.95,(OR,VI['jac'],OR,'2E9E8C')[i],t,0,step=t*4+i,h=('FFE08A','FFFFFF')[i==1]) for i in range(4)];snow_(c,930,0.,16,2.);c.restore();blow(c,t,8,'FFFFFF',.6,500);label(c,'SHE SURVIVED BY DIGGING A HOLE',780,130,T-v(30)-.4,74,bg=YE);e=T-ve(30)-1.;e>0 and c.drawPaint(pt('060A1E',sm(e/1.2)))
