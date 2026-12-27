from w import *
# ================================================================ 5 Racetrack Playa
card(ve(57)+.45,num=5,name='RACETRACK PLAYA',sp='Death Valley, California',credit='Norris et al. · PLOS ONE · CC BY 4.0')
from b1 import rocks_
@shot(v(58)-.2)
def play1(c,t,T):
    cam_(c,1.12-.10*sm(t/6),960,640,960,620);playa(c,t);rocks_(c);k=sm((T-wd(58,'at the ends')+.3)/.6);[c.drawCircle(d[0],d[1]-26*s,96*s*k*(1+.04*sin(t*4)),ln('FF5B4D',8,k)) for a,b,d,w0,w1,s,sd in RK_]
from b1 import RK as RK_
@shot(v(59)-.2)
def how(c,t,T):
    k=.5+.5*cos(t*2.1);D0=[(0,'6FA6D8'),(150,'93BFE2'),(290,'BFD8E6'),(400,'E9E3CF')];N0=[(0,'141B4D'),(150,'232C66'),(290,'3A4A8A'),(400,'6A6CA6')];playa(c,t,S=land.lerpsky(N0,D0,k));track(c,[(1500,1090),(1300,860),(1090,740)],46,20);stone(c,1090,745,1.35,3);k<1 and c.drawPaint(pt('141B4D',.38*(1-k)))
    ex(c,('hw',1),t,560,g=930,s=1.,pose=P(crouch=(0.,(.2,.6,.55)),lean=(.05,(.2,.6,.35)),arm=(None,(.3,.1,(30,-40)),(.4,.5,(70,-150))),bl=(1.8,)));question(c,1090,520,270,(T-wd(59,'how'))/.4)
@shot(v(60)-.2)
def recipe(c,t,T):
    stripes(c,'BFE3F2','CDEBF6',t);X=(420,960,1500);W_=(wd(60,'shallow')-.2,wd(60,'thin floating')-.2,wd(60,'light wind')-.2);S_=('SHALLOW WATER','THIN ICE','LIGHT WIND')
    label(c,'WHAT MOVED THE ROCKS?',900,150,t-.2,84,bg=YE)
    for i,x in enumerate(X):
        k=back((T-W_[i])/.4);q_=back((t-.3-.25*i)/.4)
        if k<1 and q_>0:c.save();c.translate(x,500+8*sin(t*2.4+i));c.scale(q_,q_);c.drawCircle(0,0,212,pt('FFFFFF'));c.drawCircle(0,0,196,pt('22306E'));c.rotate(6*sin(t*2.2+i));text(c,'?',0,80,230,YE);c.restore()
        if k<=0:continue
        c.save();c.translate(x,500);c.scale(k,k);c.drawCircle(0,0,212,pt('FFFFFF'));c.save();c.clipPath(ell(0,0,196));c.drawPaint(pt(('E2CBA0','8FC1DC','9CC8E6')[i]))
        if i==0:q=np.arange(-220,221,20.);c.drawPath(poly(np.concatenate([np.stack([q,30+6*np.sin(q*.04+t*2.4)],1),[[220,240],[-220,240]]])),pt('5FA9D0',.85));stone(c,-10,60,1.2,3)
        elif i==1:[fill(c,poly([(a+4*sin(t+j),b) for a,b in q]),'EAF8FF',9,.12) for j,q in enumerate(([(-180,-90),(-20,-110),(-40,20),(-170,40)],[(0,-112),(170,-80),(150,30),(-14,20)],[(-150,60),(-30,40),(0,150),(-120,150)],[(10,40),(150,54),(120,150),(24,160)]))]
        else:
            for j in range(4):y=-90+j*56;o=(t*170+j*90)%560-280;c.drawPath(poly(spline([(o-130,y),(o-40,y-16),(o+50,y+10),(o+130,y-6)],20),False),ln('FFFFFF',13))
        c.restore();c.restore();label(c,S_[i],x,790,T-W_[i]-.15,72,bg=('FFFFFF',CY,YE)[i])
        if i:text(c,'+',(X[i]+X[i-1])/2,545,150,NV,min(1,k))
def ice(c,P_,h='EAF8FF',a=.72):q=poly(P_);c.drawPath(q,pt(h,a));c.drawPath(q,ln('FFFFFF',5,.9))
SH0=[(0,'8FB4DA'),(150,'A9C8E4'),(290,'CFE0EA'),(400,'F2E8DA')]
G_=[(330,620,.34),(520,700,.55),(760,640,.36),(1010,760,.75),(1290,640,.4),(1500,720,.6),(1680,660,.42),(220,820,.85),(660,880,1.05),(1360,900,1.1)]
@shot(v(61)-.2)
def sixty(c,t,T):
    playa(c,t,S=SH0,wet=.8);mv=26*max(0,t-.8);g=np.random.default_rng(4)
    for i in range(18):
        x=(i*157+mv*1.0)%2300-180;y=560+(i*83)%430;s=.35+(y-560)/430;w=130*s;ice(c,[(x-w,y-24*s),(x+w*.6,y-34*s),(x+w*1.05,y+10*s),(x+w*.2,y+34*s),(x-w*.9,y+22*s)],a=.55)
    for x,y,s in sorted(G_,key=lambda q:q[1]):x+=mv*s*1.4;c.drawPath(tube([(x-mv*s*1.4-6,y+6*s),(x,y+6*s)],16*s),pt('8A7A6A',.7));stone(c,x,y,s*.95,int(x*0+y))
    label(c,'DECEMBER 2013',400,150,t-.4,80);k=back((T-wd(61,'more than'))/.4)
    if k>0:c.save();c.translate(1150,155);c.scale(k,k);rr(c,-380,-80,760,160,30,pt(NV));text(c,'60+ ROCKS MOVING',0,35,104,YE);c.restore()
@shot(v(62)-.2)
def push(c,t,T):
    a=wd(62,'broke')-.1;b=wd(62,'that pushed')-.1;tag(c,'ILLUSTRATION');sky(c,SH0);ridge(c,0,0,470,180,21,'8E7F9E',st=150);W0=690;rect(c,-20,470,W+40,300,'D9C3A0');rect(c,-20,W0,W+40,500,'7FB6D4');rect(c,-20,820,W+40,400,'C9AE84');rect(c,-20,820,W+40,16,'A98E68');d=75*max(0,T-b);d=min(d,75*(ve(62)-b)+90);X=1000+d
    c.drawPath(tube([(1000-20,838),(X,838)],15),pt('8A7050'));[fill(c,ell(X+90+i*20,828-abs(sin(i*2.))*6,24,13),'A98E68',4,.2) for i in range(3) if d>4];c.save();c.translate(X,824);c.rotate(1.2*sin(d*.12));fill(c,smooth([(-130,0),(-124,-110),(-70,-190),(30,-204),(110,-150),(140,-60),(124,4)],70),'6B5B58',24,.3);c.restore()
    g=np.random.default_rng(3);x0=X-130;th=30
    for i in range(6):
        gap=0 if T<a else 16*sm((T-a-.1*i)/.5);x1=x0-i*330-(gap*i);rk=0 if T<a else 2.0*sin(t*1.7+i);c.save();c.translate(x1-160,W0);c.rotate(rk*.5);fill(c,poly([(-160,-th*.7),(158,-th*.7),(150,th*.3),(-152,th*.3)]),'EAF8FF',7,.14);c.drawPath(poly([(-160,-th*.7),(158,-th*.7)],False),ln('FFFFFF',6));c.restore()
    for i in range(3):gap=20*sm((T-a)/.6);x1=X+160+i*340+gap*i;c.save();c.translate(x1+150,W0);c.rotate((0 if T<a else 1.)*sin(t*1.5+i));fill(c,poly([(-150,-th*.7),(150,-th*.7),(144,th*.3),(-146,th*.3)]),'EAF8FF',7,.14);c.restore()
    if T<b:label(c,'ICE: 3 TO 6 MILLIMETERS',620,520,T-wd(62,'three')+.1,82,bg=YE);T>wd(62,'three') and c.drawPath(tube([(620,580),(620,660)],5),pt(NV))
    else:[c.drawPath(poly(spline([((t*300+i*420)%2400-300,250+i*44),((t*300+i*420)%2400-160,236+i*44),((t*300+i*420)%2400,254+i*44)],14),False),ln('FFFFFF',11,.8)) for i in range(5)];arrow(c,(x0-420,590),(x0-60,590),'FF5B4D',sm((T-b)/.5),20);label(c,'PUSH',x0-250,500,T-b-.2,88)
@shot(v(63)-.2)
def explains(c,t,T):
    a=wd(63,'and may')-.1;playa(c,t);rocks_(c);drift(c,t*2,'FFF1CF',30,170,480,1060,a=.9);[c.drawPath(ell((x0+190*t)%2400-240,y,150,17),pt('F3E2BE',.55)) for x0,y in((200,560),(1100,700),(1900,900))];cam_(c,1,960,540)
    for i,(x,s,h,u) in enumerate(((520,'THESE ROCKS','3DBE74',t-.3),(1370,'OTHER TRACKS','F79A4B',T-a))):
        k=back(u/.35)
        if k>0:c.save();c.translate(x,330);c.scale(k,k);rr(c,-330,-150,660,300,34,pt('FFFFFF'));text(c,s,60,-22,82,NV);text(c,('OBSERVED','MAYBE TOO')[i],60,72,70,h);c.restore();(check(c,x-240,330,48,(u-.4)/.4) if i==0 else question(c,x-245,330,190,(u-.4)/.35,'F79A4B'))
@shot(v(64)-.2)
def slow(c,t,T):
    a=v(65)-.1;playa(c,t,S=SH0,wet=.35);u=t;x=760+34*u;track(c,[(-60,900),(300,880),(x,850)],30,30,'9A7D5A');stone(c,x,856,2.3,3);k=back((T-wd(65,'fixed')+1.)/.35)
    if k>0:c.save();c.translate(1130,870);c.scale(k,k);rect(c,-9,-260,18,270,'8A5A3A');c.drawPath(poly([(9,-256),(130,-220),(9,-184)]),pt('FF5B4D'));c.restore();c.drawPath(tube([(x+140,930),(1112,930)],4),pt(NV));label(c,'FIXED POINT',1330,560,T-wd(65,'fixed')+.6,74)
    label(c,'VERY SLOW',560,220,T-a-.2,96,bg=YE);ex(c,('sl',1),t,1590,g=960,s=1.,f=-1,pose=P(crouch=.5,lean=.25,arm=(60,-100),bl=(1.2,2.9,4.6)))
@shot(v(66)-.2)
def fragile(c,t,T):
    a=v(67)-.1;b=wd(67,'or drive')-.05
    if T<a:
        c.drawPaint(pt('E2CBA0'));g=np.random.default_rng(5);[crack(c,g.uniform(0,1920),g.uniform(0,1080),420,g.uniform(0,6),g,'C2A274',7) for i in range(26)];y=540-520*(1-sm((t-.2)/.4));c.save();c.translate(960,540);k=sm((t-.55)/.3);[c.drawPath(smooth(q,40),pt('A5845A',k)) for q in([(-90,-210),(0,-250),(90,-210),(100,-40),(60,60),(-60,60),(-100,-40)],[(-70,110),(70,110),(80,220),(0,260),(-80,220)])];[rect(c,-84,-180+i*44,168,14,'8E6E48',k) for i in range(9) if i not in(5,)];c.restore();label(c,'FRAGILE',960,130,t-.5,110,bg='FF5B4D',h='FFFFFF')
    else:
        playa(c,t);u=T-a;stone(c,520,800,2.,3);track(c,[(-40,1000),(200,900),(430,810)],34,30);
        for sd in(-1,1):c.save();c.translate(520+sd*150,770-30*abs(sin(u*3)));c.scale(sd,1);c.drawPath(tube([(260,-190),(60,-20),(0,10)],[34,28,24],14),pt('FFC93B'));c.drawPath(tube([(24,0),(-26,20)],[24,17]),pt('E9A57C'));c.restore()
        crossed(c,520,740,190,u-.55)
        if T>b-.3:x=1960-620*sm((T-b+.3)/.9);car(c,x,860,1.15,t,-1);[c.drawPath(tube([(x+150,868+q*34),(1960,900+q*44)],9),pt('B08F62')) for q in(0,1)];crossed(c,1370,770,200,T-b-.75)
        label(c,"DON'T MOVE THE ROCKS",520,300,u-.3,66);label(c,"DON'T DRIVE HERE",1370,300,T-b-.2,66)
def car(c,x,y,s,t,fx=1,h='4E8FA8'):
    at(c,x,y,s,fx);fill(c,smooth([(-230,-20),(-226,-110),(-130,-124),(-80,-210),(90,-212),(140,-120),(228,-104),(234,-20),(0,-10)],80),h,16,.22);[c.drawPath(poly(q),pt('DFF3FB')) for q in([(-96,-128),(-62,-194),(0,-196),(0,-128)],[(18,-128),(18,-196),(80,-194),(114,-128)])]
    for q in(-140,140):c.drawCircle(q,-14,48,pt('2B2A40'));c.drawCircle(q,-14,22,pt('B9C1D4'));[c.drawPath(tube([(q,-14),(q+cos(t*9+a)*20,-14+sin(t*9+a)*20)],3),pt('5A607C')) for a in(0,2.1,4.2)]
    c.restore()
@shot(v(68)-.2)
def sunrise(c,t,T):
    k=sm(t/6);playa(c,t,S=land.lerpsky([(0,'5E6FA6'),(150,'8E8FBC'),(290,'D9A9A8'),(400,'F7CFA0')],[(0,'7FB0DE'),(150,'A9CDE6'),(290,'F3DDC0'),(400,'FFE9B0')],k));c.drawCircle(1380,lerp(330,215,k),66,pt('FFF1C4'));rocks_(c);ex(c,('su',1),t,150,g=990,s=1.05,w=(0,260,-.5,3.),pose=P(head=(-.03,(4.,.8,.08)),bl=(1.5,3.9,6.4)))
    label(c,'LEAVE NO TRACKS',960,150,T-wd(68,'without'),96,bg=YE)
# ================================================================ 4 Fort Jefferson
card(ve(68)+.45,num=4,name='FORT JEFFERSON',sp='Dry Tortugas, Florida',credit='TheOmnibus · CC0')
BR='B5654A'
def hexa(cx,cy,R,sq=.62,rot_=.26,z=0):a=rot_+np.arange(6)*pi/3;return np.stack([cx+np.cos(a)*R*np.array([1,1,.94,1,1,.94]),cy+np.sin(a)*R*sq-z],1)
def fortsea(c,cx,cy,s,t,k=1.,built=1.):
    """the six-sided fort from above, with its moat"""
    c.save();c.translate(cx,cy);c.scale(s,s);[c.drawPath(smooth(hexa(20,30,r,.62),70),pt(h,a)) for r,h,a in((620,'5FC4C8',.55),(540,'8FDCD0',.7),(470,'F2E2B4',1.))]
    q=hexa(0,0,400);c.drawPath(poly(hexa(0,8,440)),pt('D9B99A'));c.drawPath(poly(hexa(0,8,424)),pt('3F9FB8'));h=72;t0=hexa(0,0,380,z=h);b0=hexa(0,0,380);ti=hexa(0,0,318,z=h);bi=hexa(0,0,318)
    c.drawPath(poly(b0),pt('8FB26A'));n=int(6*built+.999)
    for i in range(6):
        j=(i+1)%6
        if built<1 and i>=n:continue
        # inner faces (far side visible)
        if bi[i][1]+bi[j][1]<0:c.drawPath(poly([bi[i],bi[j],ti[j],ti[i]]),pt(dk(BR,.12)));[c.drawPath(poly([lerp(bi[i],bi[j],u)+[-8,0],lerp(bi[i],bi[j],u)+[8,0],lerp(bi[i],bi[j],u)+[8,-34],lerp(bi[i],bi[j],u)+[-8,-34]]),pt('4A2B34')) for u in np.linspace(.08,.92,10)]
    for i in range(6):
        j=(i+1)%6
        if built<1 and i>=n:continue
        c.drawPath(poly([t0[i],t0[j],ti[j],ti[i]]),pt('D08A66'))
        if b0[i][1]+b0[j][1]>0:c.drawPath(poly([b0[i],b0[j],t0[j],t0[i]]),pt(mixc(BR,dk(BR,.25),.5+.5*cos(i*1.4))));[[c.drawPath(poly([lerp(b0[i],b0[j],u)+[-6,-12-34*r],lerp(b0[i],b0[j],u)+[6,-12-34*r],lerp(b0[i],b0[j],u)+[6,-28-34*r],lerp(b0[i],b0[j],u)+[-6,-28-34*r]]),pt('4A2B34')) for u in np.linspace(.07,.93,13)] for r in(0,1)]
    [c.drawCircle(x,y,r,pt('5E8A4E')) for x,y,r in((-90,-30,24),(-50,10,20),(60,-46,22),(120,26,26),(0,60,18))];rect(c,-170,20,90,34,'E2C9A0');rect(c,60,60,120,28,'E2C9A0');c.drawPath(tube([(270,-190),(270,-270)],[8,6]),pt('2B2A40'));c.drawCircle(270,-276,11,pt('FFF1B8'));c.restore()
def seatop(c,t,h='2E8FB4'):
    c.drawPaint(pt(h));g=np.random.default_rng(3)
    for i in range(60):x=(g.uniform(0,2100)+t*14)%2100-90;y=g.uniform(0,1080);w=g.uniform(20,60);c.drawPath(poly(spline([(x-w,y),(x-w*.3,y-7),(x+w*.3,y+5),(x+w,y-2)],12),False),ln('9FDDE6',4,.45))
def ship(c,x,y,s,t,fx=1,h='7A4E3A'):
    r=.04*sin(t*1.5+x*.01);at(c,x,y+5*sin(t*1.3+x),s,fx,r);[c.drawPath(tube([(q,-20),(q,-250+30*abs(i-1))],6),pt('4A332B')) for i,q in enumerate((-90,0,90))];[fill(c,smooth([(q-46,-80-j*66),(q+44,-86-j*66),(q+52,-122-j*66),(q+36,-142-j*66),(q-42,-138-j*66),(q-30,-110-j*66)],40),'FFF6E2',8,.14) for q in(-90,0,90) for j in(0,1)];fill(c,smooth([(-190,-40),(-150,20),(130,24),(200,-52),(150,-26),(-130,-24)],60),h,12,.25);c.restore()
@shot(v(69)-.2)
def far(c,t,T):
    seatop(c,t);z=lerp(.14,1.,sm((t-.6)/4.4)**1.6);k=1-sm((t-1.)/2.)
    if k>0:c.save();c.translate(0,-700*(1-k));c.drawPath(smooth([(560,-60),(620,90),(700,190),(760,330),(850,380),(900,300),(880,150),(960,-60)],80),pt('F0DDB0'));text(c,'FLORIDA',740,110,64,NV);c.restore();label(c,'FAR FROM THE MAINLAND',1330,330,t-.1 if t<2.75 else -1,64)
    fortsea(c,960,lerp(820,580,z),z,t);label(c,'GARDEN KEY',960,985,T-wd(69,'Garden'),80,bg=YE)
def bricks(c,x,y,w,h,t=0,hh=BR,k=1.):
    n=int(h/32)
    for r in range(n):
        if r/n>k:break
        yy=y-(r+1)*32;[rr(c,x+i*76+(r%2)*38,yy+2,72,28,3,pt(mixc(hh,('C97A5A','9E5240')[(i*3+r)%2],.35*((i*7+r*5)%3)/2))) for i in range(int(w/76))]
@shot(v(70)-.2)
def build4(c,t,T):
    a=v(71)-.1;b=wd(71,'and during')-.1;sky(c,[(0,'6FB6DC'),(170,'93CBE4'),(330,'BFE2EA'),(480,'E6F1E2')]);clouds(c,t,n=4,y0=60);water(c,690,t,'5FBCCB','2E8FB4');rect(c,-20,880,W+40,300,'EAD7A8')
    k=.25+.55*sm(t/4.2);rect(c,470,892-20*32*k-6,1180,20*32*k+6,'8E4A3A');bricks(c,470,892,1200,640,k=k);[(c.drawPath(smooth([(x-60,892),(x-60,790),(x,745),(x+60,790),(x+60,892)],40),pt('4A2B34')),c.drawPath(poly(spline([(x-66,890),(x-64,790),(x,738),(x+64,790),(x+66,890)],30),False),ln('D9A084',11))) for x in(680,960,1240,1510)]
    top=892-20*32*k
    if T<b+.2:
        [ex(c,('bu',i),t,x,g=y,s=.72,f=f,cols=q|dict(hat='E8DCC4',band='8A6A4C'),seed=i,pose=lambda t,i=i:dict(arm=(lerp(40,80,hump((t*.7+i*.4)%1)),lerp(-60,-104,hump((t*.7+i*.4)%1))),lean=.12,blink=bl(t,1.+i*.4,3.)),hold=lambda c,h,h2:rr(c,h[0]-6,h[1]-22,58,26,3,pt('C97A5A'))) for i,(x,y,f,q) in enumerate(((300,950,1,VIS[0]),(1760,960,-1,VIS[3])))]
        for i in range(4):x=560+i*290;c.drawPath(tube([(x,top-160),(x+110,top-190)],7),pt('8A6A4C')) if 0 else None
    label(c,'STARTED 1846',400,170,T-wd(70,'eighteen')+.1 if T<a else -1,92,bg=YE);label(c,'NEVER COMPLETED',440,170,T-a if T<b+.35 else -1,88,bg='FF5B4D',h='FFFFFF')
    if T>b:
        k2=sm((T-b)/.7);[(c.save(),c.clipPath(smooth([(x-60,892),(x-60,790),(x,745),(x+60,790),(x+60,892)],40)),[rect(c,x-54+j*24,740-170*(1-k2),7,170,'A9BAC2') for j in range(5)],c.restore()) for x in(680,960,1240,1510)];label(c,'CIVIL WAR: MILITARY PRISON',640,170,T-b-.5,84)
@shot(v(72)-.2)
def above(c,t,T):
    seatop(c,t);z=1.25-.25*sm(t/4.5);c.save();c.translate(960,560);c.rotate(-5+1.6*t);fortsea(c,0,40,z*.92,t);c.restore();e=pv(T,wd(72,'geometric')-.2,1.2)
    if e>0:c.save();c.translate(960,560);c.rotate(-5+1.6*t);q=hexa(0,40-66,380*z*.92);q=np.concatenate([q,q[:1]]);P_=np.concatenate([np.linspace(q[i],q[i+1],12) for i in range(6)]);neon(c,poly(P_[:max(2,int(72*e))],False),CY);c.restore()
@shot(v(73)-.2)
def lookup(c,t,T):
    """standing in the yard: brick walls close in around the sky"""
    k=sm(t/3.4);A=np.arange(6)*pi/3+.26+.05*t;R=lerp(760,330,k);s=[(960+cos(a)*R*1.15,470+sin(a)*R*.80) for a in A];o=[(960+cos(a)*1900,470+sin(a)*1500) for a in A];c.drawPaint(pt('8FCFEA'));clouds(c,t,sp=30,y0=280,n=5);gull(c,820+60*t,420,.7,t)
    for i in range(6):
        j=(i+1)%6;q=[s[i],s[j],o[j],o[i]];hh=mixc(BR,dk(BR,.4),.5+.5*sin(A[i]+.9));c.drawPath(poly(q),pt(hh));N=9
        for r in range(1,N):u=(r/N)**1.7;a_,b_=lerp(np.array(s[i]),np.array(o[i]),u),lerp(np.array(s[j]),np.array(o[j]),u);c.drawPath(poly([a_,b_],False),ln(dk(hh,.18),2+7*u))
        for r,(u0,u1) in enumerate(((.05,.13),(.22,.42))):
            for m in range(5):
                f=lambda w_,u:lerp(lerp(np.array(s[i]),np.array(o[i]),u),lerp(np.array(s[j]),np.array(o[j]),u),w_);w0,w1=(m+.28)/5,(m+.72)/5;c.drawPath(poly([f(w0,u0+.3*(u1-u0)),f((w0+w1)/2,u0),f(w1,u0+.3*(u1-u0)),f(w1,u1),f(w0,u1)]),pt('3A2230'))
        c.drawPath(poly([s[i],s[j]],False),ln('E2A888',10))
    label(c,'A SMALL PIECE OF SKY',960,985,T-wd(73,'smaller'),80,bg=YE)
@shot(v(74)-.2)
def route(c,t,T):
    a=v(75)-.1;seatop(c,t);c.drawPath(smooth([(330,-60),(470,120),(560,330),(690,470),(790,440),(780,260),(700,60),(740,-60)],80),pt('F0DDB0'));text(c,'FLORIDA',560,150,60,NV);c.drawPath(smooth([(520,1140),(700,1010),(1150,960),(1600,1010),(1900,1140)],60),pt('F0DDB0'));text(c,'CUBA',1220,1042,60,NV);c.drawPath(smooth([(-60,300),(60,420),(40,700),(-60,800)],40),pt('F0DDB0',0));fortsea(c,560,700,.20,t);text(c,'FORT JEFFERSON',560,840,46,'FFFFFF')
    P_=spline([(-120,560),(300,510),(560,520),(900,720),(1300,760),(1700,560),(2050,300)],200);[c.drawPath(poly(P_[i:i+4],False),ln('FFFFFF',9)) for i in range(int(200*sm((T-wd(74,'beside'))/1.4))-4) if i%8<1];g=sm((T-wd(74,'beside'))/.8)
    for i in range(4):
        u=(t*.045+i*.25+.04)%1
        if t>.3:p=P_[int(u*199)];ship(c,float(p[0]),float(p[1])+18,.42*sm((t-.3)/.4),t)
    label(c,'SHIPPING ROUTE',1270,480,T-wd(74,'shipping'),78,bg=YE);text(c,'SKETCH MAP, NOT TO SCALE',60,1035,40,'FFFFFF',.9,'l')
@shot(wd(75,'even as'))
def supply(c,t,T):
    sky(c,[(0,'5E7A9E'),(170,'7F98B4'),(330,'A9B9C6'),(480,'CDD3CF')]);clouds(c,t,sp=60,n=6,y0=60,h='B9C4D2');water(c,600,t*1.6,'5F93A8','2B5F80');x=420+60*t;ship(c,x,760,1.5,t*1.4);water_=0;c.save();c.translate(0,190);water(c,600,t*1.9+2,'3F7A96','244F70',n=4);c.restore();[rr(c,x-150+i*52+(j%2)*18,742-j*28,48,25,3,pt('C97A5A')) for i in range(5) for j in range(2)] if 0 else None
    fortm(c,1560,640,.5);label(c,'EVERY BRICK CAME BY SEA',0,0,-1);label(c,'DIFFICULT TO BUILD HERE',900,180,t-.4,84,bg=YE)
def fortm(c,x,y,s):at(c,x,y,s);rect(c,-420,-190,840,200,BR);[(rect(c,-390+i*92,-160+j*84,36,46,'4A2B34')) for i in range(9) for j in(0,1)];rect(c,-440,-206,880,24,'D08A66');fill(c,ell(0,16,520,30),'EAD7A8',0,0);c.restore()
@shot(v(76)-.2)
def embr(c,t,T):
    c.drawPaint(pt('5E3A3A'));bricks(c,-40,1100,2040,1120,hh='7A463C');q=poly([(620,900)]+[(960-340*cos(a),500-290*sin(a)) for a in np.linspace(0,pi,40)]+[(1300,900)]);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);sky(c,[(0,'7FA8CC'),(300,'A9C6D8'),(430,'E2DCC8')]);water(c,560,t,'6FA9C0','2E6F94');x=1120-22*t;ship(c,x,600,.22,t,-1);gull(c,760+30*t,380,.5,t);c.restore();c.drawPath(q,ln('D08A66',30));c.drawPath(poly([(620,900),(1300,900),(1420,1090),(500,1090)]),pt('8E5A4A'));ex(c,('em',1),t,430,g=1040,s=1.35,pose=P(head=-.04,smile=0.,bl=(1.6,4.)),shade=True)
@shot(v(77)-.2)
def respect(c,t,T):
    rect(c,-20,-20,W+40,1200,'8E5548');bricks(c,-40,900,2040,960,hh='A05E4C');rect(c,-20,900,W+40,300,'C9A98A');c.drawPath(poly([(700,-20),(1250,-20),(700,1100),(-100,1100)]),pt('FFE9B8',.20));fill(c,poly([(960,790),(1560,790),(1560,820),(960,820)]),'6B4A34',5,.25);[rect(c,x,820,24,110,'5B3F2E') for x in(1010,1480)]
    c.save();c.translate(1120,786);c.drawPath(poly([(-70,0),(50,0),(60,-22),(-20,-26)]),pt('9AA3B8'));c.drawPath(tube([(56,-14),(120,-20)],10),pt('8A5A3A'));c.restore();[rr(c,1270+i*4,762-i*26,74,25,3,pt('C97A5A')) for i in range(3)];c.save();c.translate(1440,790);fill(c,smooth([(-44,0),(-40,-60),(40,-60),(44,0)],30),'8FA0A8',7,.2);c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-40,-100,40,-20),180,180),ln('5A607C',6));c.restore()
    ex(c,('rs',1),t,560,g=985,s=1.4,pose=P(head=(0.,(.8,1.,.20)),gaze=(1,.7),smile=0.,bl=(1.4,3.6)));label(c,'REAL PEOPLE, REAL HISTORY',960,170,T-wd(77,'real people'),84)
# ================================================================ 3 Mammoth Cave
card(ve(77)+.45,num=3,name='MAMMOTH CAVE',sp='Kentucky',credit='NPS Photo · public domain')
LV=[(560,4),(650,3),(740,4),(830,3),(935,5)]
def karst(c,t,cam=0.,lv=0.,riv=0.,gl=1.,sun=1.):
    """ridge with forest above, limestone with five levels of passages below"""
    sky(c,[(0,'8FC6E6'),(120,'B3DAEA'),(230,'D8EDE4')]);clouds(c,t,n=3,y0=20);x=np.arange(-40,1961,20.);Y=390-70*np.sin(x*.0024+.4)-26*np.sin(x*.0061);c.drawPath(poly(np.concatenate([np.stack([x,Y],1),[[1960,1300],[-40,1300]]])),pt('6F9A5E'));[c.drawCircle(xx,390-70*sin(xx*.0024+.4)-26*sin(xx*.0061)-14-10*(i%2),34+8*(i%3),pt(('4E8A52','5F9A58','3F7A4C')[i%3])) for i,xx in enumerate(range(-20,1960,48))]
    c.drawPath(poly(np.concatenate([np.stack([x,Y+44],1),[[1960,1300],[-40,1300]]])),pt('C9A878'));c.drawPath(poly(np.concatenate([np.stack([x,Y+104],1),[[1960,1300],[-40,1300]]])),pt('B9B2A4'));[c.drawPath(poly([(-40,540+i*76),(1960,540+i*76)],False),ln('A39C90',5)) for i in range(8)];[c.drawPath(poly([(q,540+i*76),(q+6,616+i*76)],False),ln('A39C90',4)) for i in range(7) for q in range(60+(i%2)*110,1960,220)]
    for i,(y,n) in enumerate(LV):
        k=min(1,max(0,lv-i))
        if k<=0:continue
        g=np.random.default_rng(i+3);xs=np.linspace(260,1660,9);P_=spline([(q,y+g.uniform(-16,16)) for q in xs],80);m=max(2,int(80*k));c.drawPath(tube(P_[:m],26),pt('8D8578'));c.drawPath(tube(P_[:m],20),pt('241B33'))
        if i<4 and k>=1:q=float(P_[20+i*11][0]);c.drawPath(tube([(q,P_[20+i*11][1]),(q+18,LV[i+1][0])],[13,11]),pt('241B33'))
        if i==4 and riv>0:c.drawPath(tube(P_[:max(2,int(80*riv))]+[0,8],11),pt('4FB3DE'));[c.drawPath(tube([P_[j]+[-16,7],P_[j]+[10,7]],2.5),pt('DFF6FF')) for j in((np.arange(8)*10+t*9)%78).astype(int) if j<80*riv]
@shot(v(78)-.2)
def ridge3(c,t,T):
    a=v(79)-.1;u=T-a;[0];karst(c,t,lv=max(0,(T-wd(78,"world"))*1.7) if T<a else 5,riv=sm((T-wd(79,'lowest'))/1.));[gull(c,(260+110*t+i*150)%2200-100,250+30*i+14*sin(t+i),.8,t+i) for i in range(3)]
    label(c,"WORLD'S LONGEST KNOWN CAVE SYSTEM",890,150,T-wd(78,"world")-.1 if T<a else -1,70,bg=YE)
    if u>0:
        for i,(y,_) in enumerate(LV):
            k=back((T-wd(79,'five')-.18*i)/.3)
            if k>0:c.save();c.translate(170,y);c.scale(k,k);c.drawCircle(0,0,36,pt(YE));text(c,str(i+1),0,17,50,NV);c.restore()
        k=sm((T-wd(79,'more than'))/.8)
        if k>0:yy=lerp(370,935,k);arrow(c,(1740,370),(1740,yy),'FF5B4D',1,14);label(c,'300+ FEET DOWN',1390,1004,T-wd(79,'three hundred'),74);label(c,'RIVER LEVEL',600,1004,T-wd(79,'river'),60,bg=CY)
    tag(c,'ILLUSTRATION')
@shot(v(80)-.2)
def dissolve(c,t,T):
    a=wd(80,'slowly')-.1;b=v(81)-.1;k=sm((T-a)/6.5);c.drawPaint(pt('C4BCAC'));[c.drawPath(poly([(-40,60+i*150),(1960,60+i*150)],False),ln('AFA696',9)) for i in range(8)];[c.drawPath(poly([(q,60+i*150),(q+8,210+i*150)],False),ln('AFA696',8)) for i in range(7) for q in range(100+(i%2)*190,1960,380)];g=np.random.default_rng(5);[fill(c,smooth([(x+cos(q)*26,y+sin(q)*18) for q in np.arange(6)*pi/3],24),'D9D2C2',5,.12) for x,y in g.uniform(0,1,(26,2))*[1900,1000]]
    w=lerp(9,150,k);yy=np.linspace(-60,560,40);X=960+34*np.sin(yy*.013)+14*np.sin(yy*.04);wd_=w*(.45+.55*yy.clip(0)/560);c.drawPath(poly(np.concatenate([np.stack([X-wd_,yy],1),np.stack([X+wd_,yy],1)[::-1]])),pt('2B2140'));R_=lerp(8,1,1);rx,ry=lerp(20,640,k),lerp(10,230,k);c.drawPath(smooth([(960+cos(q)*rx*(1+.07*sin(q*5)),700+sin(q)*ry*(1+.09*cos(q*4))) for q in np.linspace(0,2*pi,18)[:-1]],110),pt('2B2140'))
    if k>.02:
        c.save();c.clipPath(smooth([(960+cos(q)*rx*(1+.07*sin(q*5)),700+sin(q)*ry*(1+.09*cos(q*4))) for q in np.linspace(0,2*pi,18)[:-1]],110));q=np.arange(280,1650,24.);c.drawPath(poly(np.concatenate([np.stack([q,700+ry*.52+7*np.sin(q*.02+t*2.6)],1),[[1660,1100],[270,1100]]])),pt('4FB3DE'));[c.drawPath(tube([((t*130+i*230)%1500+220,700+ry*.70+9*(i%3)),((t*130+i*230)%1500+290,700+ry*.70+9*(i%3))],3),pt('DFF6FF')) for i in range(7)];c.restore()
    for i in range(9):u=(t*.42+i/9)%1;y=-40+(700+ry*.4)*u;x=960+34*sin(y*.013)+14*sin(y*.04)+(i%3-1)*w*.2;drop(c,x,y,10+3*(i%2),'6FC6EE')
    if k<.98:[c.drawCircle(960+sd*(wd_[int(39*q)]+6)+8*sin(t*3+q*9),float(yy[int(39*q)]),6,pt('EFE9DC',.9)) for sd in(-1,1) for q in((np.arange(5)/5+t*.12)%1)]
    label(c,'WATER',620,190,t-.4 if T<b else -1,80,bg=CY);label(c,'DISSOLVES LIMESTONE',470,330,T-a-.6 if T<b else -1,80,bg=YE);label(c,'STILL HAPPENING TODAY',470,190,T-b-.2,80,bg=YE);tag(c,'ILLUSTRATION')
@shot(v(82)-.2)
def reach(c,t,T):
    a=v(83)-.1;u=T-a;bend=sm(u/1.4);cx=960+240*bend
    N=12;c.drawPaint(pt('0B0A1C'))
    for i in range(N)[::-1]:
        z=(i+1)*1.4-((t*.7)%1.4);k=i+int(t*.7//1.4)
        if z<.4:continue
        g=np.random.default_rng(k+90);A=np.linspace(0,2*pi,48,endpoint=False);r=1.5+.16*np.interp(A,np.linspace(0,2*pi,9),np.r_[(q:=g.uniform(-1,1,8)),q[0]]);ox=960+bend*70*z**1.25*(1 if 1 else 0);X=ox+np.cos(A)*r*1.45*700/z;Y=500+np.minimum(np.sin(A)*r,1.)*700/z;b=mixc(('C9B79A','A89880')[k%2],'0B0A1C',min(1,(z/8.5)**.8));q=skia.Path();q.setFillType(skia.PathFillType.kEvenOdd);q.addRect(skia.Rect.MakeLTRB(-3000,-3000,6000,5000));q.addPoly([skia.Point(float(a_),float(d)) for a_,d in zip(X,Y)],True);c.drawPath(q,pt(b))
    if u>wd(83,'the sound')-a-.1:s=(T-wd(83,'the sound')+.1);[echo(c,1290,560,(s-1.3*j)/1.6,760,'8FD8F2',12) for j in range(4)];[drop(c,1290,300+300*((s/1.3)%1)**2,12)]
    label(c,'WHAT COMES NEXT?',700,190,T-wd(83,'hides'),88);label(c,'DRIP…',1290,850,T-wd(83,'the sound')-.3,70,bg=CY)
@shot(v(84)-.2)
def network(c,t,T):
    c.drawPaint(pt('1B2A50'));[c.drawPath(poly([(-20,q),(1940,q)],False),ln('26386A',3)) for q in range(40,1080,80)];[c.drawPath(poly([(q,-20),(q,1100)],False),ln('26386A',3)) for q in range(40,1920,80)];g=np.random.default_rng(12);k=sm((T-wd(84,'much larger')+.6)/2.);z=lerp(1.9,1.,k);c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-540);L=[]
    for i in range(46):
        a=g.uniform(0,2*pi);p=np.array([960.+g.normal(0,110),540+g.normal(0,60)]);Q_=[p]
        for j in range(8):a+=g.normal(0,.55);p=p+np.array([cos(a)*95,sin(a)*52]);Q_.append(p)
        L.append(spline(Q_,40))
    for i,q in enumerate(L):
        m=int(40*sm(k*1.6-i*.012));m>2 and c.drawPath(poly(q[:m],False),ln('6E86C8',7))
    R_=spline([(800,520),(880,480),(960,540),(1060,520),(1130,580),(1040,640),(920,620),(840,580)],60,True);c.drawPath(poly(R_,True),ln(YE,13));u=(t*.09)%1;[c.drawCircle(*map(float,R_[int(((u+j*.02)%1)*59)]),9,pt('FFFFFF')) for j in range(5)];c.restore();label(c,'TOUR ROUTES',470,250,t-.5,82,bg=YE);label(c,'THE REST OF THE CAVE',1290,960,T-wd(84,'much larger')-.6,82);text(c,'SKETCH, NOT A REAL MAP',90,98,42,'FFFFFF',.85,'l')
def walk_(seed,x,y,a):
    g=np.random.default_rng(seed);p=np.array([float(x),y]);o=[p]
    for i in range(10):a+=g.normal(0,.38);p=p+np.array([cos(a)*150,sin(a)*95]);o.append(p)
    return spline(o,50)
WK=[walk_(j+1,x,y,a) for j,(x,y,a) in enumerate(((-40,480,.2),(200,1000,-.5),(1950,560,3.0),(1700,1000,-2.6),(760,140,.7),(-30,700,-.1)))]
@shot(v(85)-.2)
def under(c,t,T):
    a=v(86)-.1
    if T<a:
        karst(c,t,lv=5*sm(t/3.),riv=sm((t-2.)/1.));[drop(c,300+i*170,390+520*((t*.5+i*.23)%1),9,'6FC6EE') for i in range(8)];rr(c,560,60,560,120,24,pt(NV));text(c,'TIME PASSES…',840,142,84,YE);c.save();c.translate(1240,120);c.drawCircle(0,0,58,pt('FFFFFF'));[c.drawPath(tube([(0,0),(cos(t*r)*l,sin(t*r)*l)],5),pt(NV)) for r,l in((9.,44),(1.,28))];c.restore();return
    u=T-a;k=sm((T-wd(86,'beneath')+.4)/1.2);c.drawPaint(pt('8DB36E'));g=np.random.default_rng(2);[c.drawCircle(g.uniform(0,1920),g.uniform(0,1080),g.uniform(30,80),pt(('7BA35E','9CC07C')[i%2])) for i in range(40)]
    for q in([(-40,300),(500,330),(1000,240),(1500,330),(1960,300)],[(420,-40),(500,330),(560,700),(500,1120)],[(1500,-40),(1500,330),(1420,760),(1520,1120)],[(-40,800),(560,700),(1000,780),(1420,760),(1960,860)]):p=poly(spline(q,60),False);c.drawPath(p,ln('FFFFFF',50));c.drawPath(p,ln('6B7290',40));c.drawPath(p,ln('FFE9A8',4))
    x=-60+260*u;p=spline([(-40,300),(500,330),(1000,240),(1500,330),(1960,300)],100);i=min(99,int(max(0,x)/20));c.save();c.translate(*map(float,p[i]));rr(c,-34,-18,68,36,12,pt('E0453A'));rr(c,-10,-14,26,28,6,pt('DFF3FB'));c.restore()
    if k>0:c.drawPaint(pt('141B3A',.45*k));g=np.random.default_rng(21);[neon(c,poly(WK[j][:max(2,int(50*k))],False),CY if j%2 else 'FF9A4A',1,.8) for j in range(6)]
    label(c,'ROADS ABOVE',430,170,u-.6 if u>.5 else -1,82);label(c,'CAVE ROUTES BELOW',1200,960,T-wd(86,'beneath'),82,bg=YE);k>.5 and text(c,'SKETCH, NOT A REAL MAP',90,1035,40,'FFFFFF',.85,'l')
