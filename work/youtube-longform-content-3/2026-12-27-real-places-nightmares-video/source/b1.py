from w import *
# ================================================================ opening
@shot(0)
def wake(c,t,T):
    c.save();cam_(c,1.12-.05*sm(t/5),960+20*sin(t*.4),600,960,560);town(c,260,t,S=[(0,'5E6FA6'),(170,'8E8FBC'),(330,'D9A9A8'),(480,'F7CFA0')],door=.5+.45*sin(t*1.1),hill_='A88C86',gr='B99A7C');c.restore()
    c.drawPath(tube(spline([(200+t*150,905),(240+t*150,900)],4),1),pt('000000',0));x=250+t*190;r=54;a=t*3.4;y=905-abs(sin(t*3.2))*46;sh(c,x,935,50);[c.drawPath(poly(spline([(x+cos(a+q)*r,y+sin(a+q)*r),(x+cos(a+q+1.9)*r*.5,y+sin(a+q+1.9)*r*.5),(x+cos(a+q+3.4)*r,y+sin(a+q+3.4)*r)],12),False),ln('8A6B45',5)) for q in np.arange(9)*.7]
    k=sm((t-.35)/.5)*(1-.9*hump((t-1.35)/.45))*1.;k=k if t<1.8 else 1.;q=520*(1-k)
    if t<2.2:
        for sd in(-1,1):e=[(0-40,540-sd*0)]+[(xx,540+sd*(620*k*sin(pi*min(1,max(0,(xx+400)/2720)))+0)) for xx in np.linspace(-40,1960,30)];c.drawPath(poly(e+[(1960,540+sd*900),(-40,540+sd*900)]),pt('2A1840'))
@shot(v(1)-.2)
def cavewood(c,t,T):
    a=wd(1,'or a lake');u=T-a
    if u<0:
        z=1+.9*sm(t/4.4)**1.4;cam_(c,z,960,700,960,640);sky(c,[(0,'A9CFC0'),(170,'BFDCC4'),(330,'D3E6C8'),(480,'E6EDCF')]);g=np.random.default_rng(4)
        for L,(h,w,n) in enumerate((('9DBFA0',30,13),('6F9C7C',46,9))):[c.drawPath(tube([[i*(1980/n)+g.uniform(-30,30)-20,760],[i*(1980/n)-10,-60]],[w,w*.7]),pt(h)) for i in range(n)];[c.drawCircle(i*230-40,30+40*(i%2)+40*L,150,pt(lt(h,.05))) for i in range(10)]
        rect(c,-900,740,3800,900,'6E9A5E');fill(c,smooth([(380,820),(430,600),(620,470),(960,420),(1300,480),(1490,620),(1540,820),(1200,880),(700,880)],90),'8D8A98',26,.2);c.drawPath(smooth([(640,850),(660,690),(790,590),(960,565),(1130,590),(1262,700),(1290,850),(960,880)],80),pt('201A38'));c.drawPath(smooth([(740,860),(760,740),(860,660),(960,645),(1070,662),(1165,745),(1190,860),(960,880)],80),pt('0D0B20'))
        [c.drawPath(tube([[700+i*66,590+abs(i-4)*10],[702+i*66,640+(i%3)*24+abs(i-4)*8]],[11,1]),pt('6F6C80')) for i in range(9)];[leafy(c,x,y,s,t) for x,y,s in((330,900,1.4),(1590,910,1.5),(520,930,1.),(1420,940,1.),(960,1010,.8))]
    else:
        cam_(c,1+.03*u,960,640,960,640);playa(c,t);rocks_(c)
def leafy(c,x,y,s,t,h='4E8A52'):
    for i,a in enumerate(np.linspace(-1.3,1.3,9)):
        e=(x+sin(a)*120*s+4*sin(t*1.5+i),y-cos(a)*105*s);m=(x+sin(a)*70*s,y-cos(a)*105*s);c.drawPath(tube([(x,y),m,e],[9*s,15*s,2],16),pt(h if i%2 else dk(h,.15)))
RK=[((300,1060),(560,760),(700,640),30,10,.55,3),((1700,1080),(1450,800),(1230,690),36,12,.7,4),((900,1100),(980,860),(900,740),40,18,1.05,1),((1500,620),(1380,580),(1270,556),9,5,.3,6),((420,640),(520,590),(640,560),9,5,.28,7)]
def rocks_(c,k=1.):
    for a,b,d,w0,w1,s,sd in sorted(RK,key=lambda q:q[2][1]):track(c,[a,b,d],w0,w1);stone(c,d[0],d[1]+4,s*1.15,sd)
@shot(v(2)-.2)
def ten_map(c,t,T):cam_(c,1+.02*t,960,540);usmap(c,t,lambda n:(t-.25-.13*(10-n))/.4)
@shot(v(3)-.2)
def shadow(c,t,T):
    a=wd(3,'when you know');k=sm((T-a)/.7);c.drawPaint(pt('4B4A78'));rect(c,-20,850,W+40,300,'35345C')
    c.save();c.drawPath(ell(1180,470,560,430),pt('E9C98E',.9));cl='2B2550';sw=6*sin(t*1.6);bare_sh(c,1180,900,760,cl,sw);c.restore()
    if k>0:c.save();c.saveLayerAlpha(None,int(255*k));rect(c,-20,850,W+40,300,'6F9A5E');bare(c,1180,905,700,'8A6B52',5,sway=sw*.004);c.restore();c.restore()
    X=ex(c,('sh',1),t,330,g=960,s=1.45,pose=P(arm=((60,-70),(a-(v(3)-.2)-.2,.7,(98,-104))),head=(-.05,(a-v(3),.6,-.16)),crouch=(.22,(a-v(3),.6,0.)),gaze=(1,-.3),bl=(1.2,2.9)),hold=lambda c,h,h2:(c.drawPath(tube([h,(h[0]+42,h[1]-6)],[11,17]),pt('2B2A40')),beam(c,h[0]+44,h[1]-8,-.17,900,.36)));label(c,'JUST A SHADOW?',1180,140,t-.1 if k<.5 else -1,76);label(c,'JUST A TREE',1180,140,T-a-.5,76,bg=YE)
def bare_sh(c,x,y,s,h,sw):bare(c,x,y,s,h,5,sway=sw*.004)
@shot(v(4)-.2)
def twoends(c,t,T):
    a=wd(4,'to a mountainside');k=sm((T-a+.5)/1.3);c.save();c.translate(-W*k,0);c.clipRect(skia.Rect.MakeWH(W,H));bay(c,t);c.restore();c.save();c.translate(W*(1-k),0);c.clipRect(skia.Rect.MakeWH(W,H));breath(c,t);c.restore()
def bay(c,t,isl=(1080,650,1.15),cam=0.):
    sky(c,[(0,'6C86B8'),(170,'8EA4C8'),(330,'B9C2D2'),(480,'E2D6C6')]);clouds(c,t,n=4,y0=60,h='DCE2EE');band_hill(c,(cam,0),.05,600,'8A90AE',34,1.,.002);water(c,610,t,'7F9DBE','35608E');alca(c,*isl,t)
def breath(c,t):
    b=sin(t*1.5);sky(c,[(0,'8FB8D2'),(170,'AFCBD6'),(330,'D3DCD2'),(480,'EDE4C8')]);ridge(c,0,0,620,330,5,'8C93A8','F2F6FA');x=np.arange(-40,1961,30.);Y=780-90*np.sin(x*.0021)-(16+13*b)*np.exp(-((x-1000)/380)**2);c.drawPath(poly(np.concatenate([np.stack([x,Y],1),[[1960,1300],[-40,1300]]])),pt('E2D4B4'));c.drawPath(poly(np.concatenate([np.stack([x,Y+90],1),[[1960,1300],[-40,1300]]])),pt('D2BD96'))
    for i,(X,yy) in enumerate(((640,775),(1000,748),(1330,802))):c.drawPath(ell(X,yy-13*b*(i==1),44,13),pt('6B5B58'));steam(c,X,yy-10,t+i*3,8,20,330,.30+.22*max(0,b),.75,i,60)
@shot(v(5)-.2)
def sorting(c,t,T):
    stripes(c,'2A3A80','30428C',t);b=v(6)-.1
    for i,(x,s,h) in enumerate(((560,'EVIDENCE',CY),(1360,'STORIES',YE))):
        k=back((T-b+.1-.25*i)/.4)
        if k>0:c.save();c.translate(x,760);c.scale(k,k);fill(c,poly([(-270,-60),(270,-60),(236,200),(-236,200)]),h,14,.15);rect(c,-290,-86,580,44,dk(h,.2));text(c,s,0,108,104,NV);c.restore()
    q=1-sm((T-b+.3)/.4)
    if q>0:
        c.save();c.translate(960,470);c.scale(q,q);c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-330,-330,330,330),180,180),ln('FFFFFF',84));[c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-330,-330,330,330),182+i*36,32),ln(('7CC98A','C9D66E',YE,'F79A4B','E0453A')[i],62)) for i in range(5)];a=pi+pi*(.12+.78*sm((t-.3)/1.)+.012*sin(t*9));c.drawPath(tube([[0,0],[cos(a)*270,sin(a)*270]],[17,4]),pt(NV));c.drawCircle(0,0,34,pt('FFFFFF'));text(c,'HOW UNSETTLING?',0,150,96,'FFFFFF');c.restore()
    for i in range(6):
        u=(T-b-.5-.42*i)/.6
        if 0<u<1:e=i%2;x=lerp(960,(560,1360)[e],sm(u));y=lerp(-60,690,u*u)-150*sin(pi*u);c.save();c.translate(x,y);c.rotate((-1,1)[e]*40*u);c.clipRect(skia.Rect.MakeLTRB(-300,-300,300,max(1,690-y)) if u>.9 else skia.Rect.MakeLTRB(-300,-300,300,300));rr(c,-70,-92,140,184,10,pt('FFFFFF'));[rect(c,-50,-62+30*j,(100,80,96,60)[j],10,'A9B2D0') for j in range(4)];c.restore()
# ================================================================ 10 Alcatraz
card(ve(6)+.45,num=10,name='ALCATRAZ',sp='San Francisco Bay, California',credit='William Warby · CC BY 2.0')
@shot(v(7)-.2)
def view(c,t,T):
    a=v(8)-.2;z=1+.75*sm((T-a)/2.);c.save();cam_(c,z,lerp(960,1180,z-1),lerp(540,600,min(1,(z-1)*1.3)));bay(c,t,(1230,655,.62));
    for i in range(3):gull(c,(300+i*420+t*60)%2100-80,190+80*(i%2)+20*sin(t+i),.7,t+i)
    c.restore()
    if T<a+1.6:
        c.save();k=sm((T-a)/1.2);c.translate(-500*k,240*k);rect(c,-20,968,1100,200,'8A6A4C');[rect(c,-20+i*110,968,6,200,'6B4E38') for i in range(11)];[rect(c,60+i*240,820,22,170,'6B4E38') for i in range(5)];rect(c,-20,820,1080,20,'7B5B40');ex(c,('vw',1),t,330,g=968,s=1.2,w=(0,200,-.6,1.2),pose=P(head=-.05,bl=(1.6,3.5,6.),arm=(None,(4.2,.1,(30,-60)),(4.3,.6,(98,-110)))));c.restore()
    label(c,'SAN FRANCISCO BAY',520,150,t-1.,70);label(c,'CLOSE ENOUGH TO REACH?',760,985,T-a-.8,72,bg=YE)
@shot(v(9)-.2)
def corr(c,t,T):cells(c,t*.95,t)
@shot(wd(10,'and the walls'))
def steps(c,t,T):
    X0=360;cam=170*t;cellrow(c,cam+100,t);X=ex(c,('st',1),t,X0,g=960,s=1.15,w=(0,1200,-1,5.2),cam=cam,pose=P(head=-.03,bl=(1.4,3.)));n=int(t/.62)
    for j in range(n-1,n+1):q=(t-j*.62)/1.25;j>=0 and echo(c,X0+1.15*200*j*.62-cam+60,950,q,430,'FFFFFF',11)
@shot(v(11)-.2)
def twolives(c,t,T):
    a=wd(11,'before');k=pv(T,a-.1,.9);b=v(12)-.1;sky(c,[(0,mixc('A98F70','6C86B8',k)),(200,mixc('C3A982','93A8CA',k)),(400,mixc('DCC69C','C6CCD6',k))]);water(c,860,t,mixc('9A8A6E','7F9DBE',k),mixc('6F6350','35608E',k));alca(c,960,870,1.75,t,mixc('8A7A62','6E7286',k))
    [gull(c,(x0+f*70*t)%2100-90,y+16*sin(t*.8+x0),z,t+x0) for x0,y,z,f in((200,470,1.1,1),(900,390,.8,1),(1600,520,1.,1))]
    text(c,'ILLUSTRATION',90,98,42,'FFFFFF',.9,'l')
    for i,(s,u) in enumerate(((['MILITARY','PRISON'],t-.3),(['FEDERAL','PENITENTIARY'],T-a-.1))):sign(c,(720,1290)[i],200,s,84,('F0DDB0','F4F7FF')[i],k=back(u/.4))
    if T>a+.2:arrow(c,(920,200),(1000,200),'FFFFFF',sm((T-a-.1)/.5))
    if T>b:label(c,'CLOSED IN 1963',960,985,T-b-.5,92,bg=YE);lk(c,960,680,back((T-b-1.3)/.35),1-sm((T-b-1.7)/.25))
def lk(c,x,y,k,op=0.):
    if k<=0:return
    c.save();c.translate(x,y);c.scale(k,k);c.save();c.translate(0,-30*op);c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-52,-140,52,-20),180,180),ln('8FA0A8',22));rect(c,-63,-82,22,60,'8FA0A8');rect(c,41,-82,22,60 if op<.1 else 26,'8FA0A8');c.restore();fill(c,poly([(-84,-40),(84,-40),(84,80),(-84,80)]),YE,12,.2);c.drawCircle(0,8,17,pt(NV));rect(c,-7,8,14,44,NV);c.restore()
@shot(v(13)-.2)
def tour(c,t,T):
    cam=70*t;cellrow(c,cam,t,wall='E2D6B4',op=lambda i:1. if i==2 else 0.);[c.drawPath(poly([(x-cam*.9,-10),(x+190-cam*.9,-10),(x+560-cam*.9,1090),(x+240-cam*.9,1090)]),pt('FFF6D0',.17)) for x in(-200,500,1200,1900)]
    for i,(x,s,f,w) in enumerate(((1530,1.02,-1,None),(700,1.0,1,None),(1240,.74,-1,None))):ex(c,('to',i),t,x,g=950+8*i,s=s,f=f,cam=cam,cols=VIS[i],hatless=True,seed=3+i,pose=P(head=(-.05,(1.+i,.8,-.12)),bl=(1.+i*.4,3.6+i*.3),arm=(None,(1.5+i*.6,.1,(20,-60)),(1.6+i*.6,.6,(80,-100)))));
    ex(c,('to',9),t,200,g=985,s=1.2,w=(0,420,-.8,5.),cam=cam);label(c,'NOW OPEN TO VISITORS',960,180,t-1.2,78)
@shot(v(14)-.2)
def rows(c,t,T):
    cells(c,8+.35*t,t,.18);k=sm((t-1.)/2.2)
    for i in range(7):x=lerp(-700,260,k)+i*250;c.drawPath(poly([(x,1090),(x+60,1090),(960+(x-960)*.16+8,690),(960+(x-960)*.16,690)]),pt('0B1026',.30))
@shot(v(15)-.2)
def inside(c,t,T):
    a=wd(15,'someone else');b=wd(15,'when yours');c.drawPaint(pt('8D866F'));c.save();c.clipRect(skia.Rect.MakeLTRB(330,120,1590,1000));cellrow(c,150,t,g=850);rect(c,300,850,1400,300,'BDB4A2')
    ex(c,('in',1),t,1230,g=905,s=1.05,f=-1,cols=dict(jac='46527E',jac2='38436A',tro='2B3457',hair='2B1D2E',skin='D9A27C',nopack=1),hatless=True,shade=True,D=9,w=(0,260,.2,2.2),pose=P(bl=(1.,3.),smile=-.2,arm=((20,-20),(1.6,.5,(52,-52)))),hold=lambda c,h,h2:(c.drawPath(ell(h[0]+4,h[1]+8,17),ln('E8C25A',5)),[c.drawPath(tube([[h[0]+4+q*9,h[1]+22],[h[0]+4+q*15,h[1]+54+3*sin(t*5+q)]],4),pt('E8C25A')) for q in(-1,0,1)]));c.restore()
    c.save();c.clipRect(skia.Rect.MakeLTRB(330,120,1590,1000));c.drawPath(poly([(1000+26*sin(t*.5),110),(1330+26*sin(t*.5),110),(900+40*sin(t*.5),1010),(420+40*sin(t*.5),1010)]),pt('FFF4CF',.22));drift(c,t*1.6,'FFF9E2',34,40,150,980,a=.8);c.restore()
    k=sm((T-v(15)-.3)/1.4);o=-1290*(1-k)
    c.save();c.clipRect(skia.Rect.MakeLTRB(330,120,1590,1000));[(c.drawPath(tube([[380+j*145+o,110],[380+j*145+o,1010]],23),pt('56626E')),c.drawPath(tube([[373+j*145+o,110],[373+j*145+o,1010]],8),pt('A9BAC2'))) for j in range(9)];[rect(c,330+o,y,1290,42,'64727C') for y in(330,690)];c.restore()
    for q in([(0,0),(330,120),(330,1000),(0,1080)],[(1920,0),(1590,120),(1590,1000),(1920,1080)]):c.drawPath(poly(q),pt('7A7460'))
    c.drawPath(poly([(0,0),(1920,0),(1590,120),(330,120)]),pt('5F5A4B'));c.drawPath(poly([(0,1080),(1920,1080),(1590,1000),(330,1000)]),pt('6B6553'));label(c,'WHO DECIDES?',960,220,T-b+.55,96,bg=YE)
# ================================================================ 9 Kennecott
card(ve(15)+.45,num=9,name='KENNECOTT',sp='Alaska',credit='Sueswim03 · public domain',cy=.42)
@shot(v(16)-.2)
def ken1(c,t,T):cam_(c,1.18-.12*sm(t/5),1000,560,960,560);alaska(c,60*t,t);mill(c,1080-40*t,850,.86,t);ground(c,(90*t,0),lambda x:850+14*sin(x*.003),'8FA878');[pine(c,(i*260-t*140)%2300-160,960+20*(i%3),1.7+.3*(i%2),mixc('3C6450','2F5242',(i%3)/2),t) for i in range(9)]
@shot(v(17)-.2)
def ken2(c,t,T):
    a=v(18)-.1;k=pv(T,a,1.6);gr=pv(T,wd(18,'for decades')-1.,1.8);alaska(c,200,t,tone=.42*(1-k));mill(c,1130,860,.98,t,lit=1-k,old=.5*k);q=lambda h:mixc(h,'C99A6B',.42*(1-k));ground(c,(0,0),flat(858),q('9AA780'));rect(c,-20,950,W+40,14,'5B4A44');[rect(c,(i*90),964,40,14,'7B6455') for i in range(-1,23)]
    s=1-sm((T-a)/1.);tr=t*250 if T<a else (a-(v(17)-.2))*250+125*min(1,T-a)*(2-min(1,T-a));[cart(c,(j*230+tr)%2300-160,950,1.05,t,1 if T<a or j%2 else 0,roll=tr/20) for j in range(9)]
    if k<1:steam(c,1130+40,860-760,t,9,24,300,.5*(1-k),1.,3,70,'6B6470')
    if gr>0:
        g=np.random.default_rng(3)
        for i in range(46):x=g.uniform(0,1920);y=g.uniform(950,1050);h=g.uniform(40,120)*gr;[c.drawPath(poly(spline([(x,y),(x+d*8,y-h*.6),(x+d*18+3*sin(t*1.5+i),y-h)],8),False),ln(('6E8A4E','8FA45A','577A48')[i%3],5)) for d in(-1,0,1)]
    label(c,'EARLY 1900s',330,190,T-wd(17,'early')+.1 if k<.5 else -1,84);label(c,'ABANDONED FOR DECADES',500,190,T-wd(18,'abandoned')-.5,72,bg=YE)
@shot(v(19)-.2)
def floors14(c,t,T):
    a=v(20)-.1;alaska(c,420,t);cam_(c,1.0,960,540);mill(c,1000,985,1.18,t,num=(t-.2)*7.2,lit=1 if T<wd(20,'shut down')+.2 else max(0,1-(T-wd(20,'shut down')-.2)*.8),old=.35*pv(T,a,2.));ground(c,(0,0),flat(980),'8FA878');ex(c,('f14',1),t,330,g=1010,s=.33,pose=P(head=-.3,gaze=(1,-1),bl=(1.,3.)));label(c,'14 STORIES',330,240,t-1.6 if T<a+.3 else -1,104,bg=YE);label(c,'SHUT DOWN IN 1938',430,240,T-wd(20,'shut down')-.1,84)
@shot(v(21)-.2)
def ore(c,t,T):
    c.drawPaint(pt('3A3658'));tag(c,'ILLUSTRATION');Y=[270,520,770,1000];X=[(1500,900),(560,1160),(1420,800)];c.drawPath(poly([(1720,170),(1720,300),(1180,300),(1180,550),(700,550),(700,170)]),pt('4A4670',0))
    for i in range(3):fill(c,poly([(300+i*60,Y[i]+20),(1680-i*30,Y[i]+20),(1680-i*30,Y[i]+44),(300+i*60,Y[i]+44)]),'7B5B48',6,.3)
    [rect(c,x,120,20,960,'6B4E42') for x in(300,1660)]
    for i,(cx,cy) in enumerate(((1280,200),(1280,232))):
        a=t*2.6*(1,-1)[i];x=1280+(-78,78)[i];c.save();c.translate(x,300);c.rotate(math.degrees(a));c.drawPath(poly([((74 if j%2 else 60)*cos(j*pi/10),(74 if j%2 else 60)*sin(j*pi/10)) for j in range(20)]),pt('9AA0B8'));c.drawCircle(0,0,22,pt('4A4670'));c.restore()
    c.save();c.translate(780+16*sin(t*14),540);c.rotate(-7);rect(c,-260,-12,520,24,'9AA0B8');[c.drawCircle(-230+j*38,0,6,pt('3A3658')) for j in range(13)];c.restore()
    wh=t*1.6;c.save();c.translate(1320,790);c.drawCircle(0,0,112,ln('C98A4B',20));[c.drawPath(tube([[0,0],[cos(wh+j*pi/3)*108,sin(wh+j*pi/3)*108]],7),pt('C98A4B')) for j in range(6)];c.restore();[c.drawPath(smooth([(430+j*120,1040),(424+j*120,950),(470+j*120,925),(516+j*120,950),(510+j*120,1040)],40),pt('D9C6A0')) for j in range(4)]
    PTH=np.array([(1430,110),(1290,190),(1280,390),(1060,480),(560,560),(520,690),(900,740),(1180,820),(860,860),(560,900)],float);s=spline(PTH,200)
    for j in range(16):
        u=((t*.115+j/16)%1);p=s[int(u*199)];r=30*(1-.72*sm((u-.12)/.1)*.6-.5*sm((u-.45)/.1)*.6);c.drawCircle(float(p[0])+7*sin(j*3),float(p[1]),max(6,r),pt(('4FA58C','C98A4B','6E8FA0')[j%3]))
    cart(c,1510,190,1.2,t,1)
    for i,(x,y,s_,w_) in enumerate(((1560,370,'CRUSH',.6),(330+170,440,'SORT',1.9),(1580,900,'MOVE',3.2))):label(c,s_,x,y,t-w_,66,bg=(YE,CY,'FFFFFF')[i])
@shot(v(23)-.2)
def repair(c,t,T):
    c.drawPaint(pt('BFDDEB'));clouds(c,t,n=3);fill(c,poly([(520,-20),(1960,-20),(1960,900),(520,900)]),'B5483C',0,0,extra=lambda c:[rect(c,520,i*58,1440,5,'97382F') for i in range(17)]);[(rect(c,x,170,230,330,'F4EBDD'),rect(c,x+22,192,186,286,'39395A'),rect(c,x+106,192,18,286,'F4EBDD'),rect(c,x+22,326,186,18,'F4EBDD')) for x in(1130,1530)]
    rect(c,-20,895,W+40,300,'9AA780');rect(c,610,690,430,38,'D9A86C');h=t*1.6%1;hit=max(0,1-abs(h-.5)/.12)
    ex(c,('rp',1),t,560,g=950,s=1.45,cols=dict(jac='6E8A5A',jac2='5B7549',tro='4F6B58',hat='C9A86A',band='6B4A34',hair='4A3228',nopack=1),hatless=False,pose=lambda t:dict(arm=(lerp(60,88,hump(((t*1.6)%1)/1.)**2),lerp(-150,-92,hump((t*1.6)%1)**2)),head=-.05,gaze=(1,-.2),blink=bl(t,1.1)),hold=lambda c,h,h2:(c.save(),c.translate(*map(float,h)),c.rotate(lerp(-30,40,hump((t*1.6)%1)**2)),rect(c,-6,-70,12,84,'8A5A3A'),rect(c,-20,-92,58,28,'7C8396'),c.restore()))
    spark(c,740,705,(h-.5)*.5 if h>.5 else -1,YE,R=90);label(c,'PRESERVING THE SITE',1330,760,t-.5,74)
@shot(v(24)-.2)
def unsafe(c,t,T):
    a=wd(24,"so don't");alaska(c,300,t);rect(c,-20,860,W+40,300,'8FA878');k=pv(T,wd(24,'unstable')-.2,1.2);house(c,1570,870,560,420,0,'B5483C',0,.02*k,door=.0)
    c.save();c.translate(1570,740);[c.drawPath(tube([[-90,q*66],[90,-q*66]],13),pt('F1D9A8')) for q in(-1,1)];c.restore();D_=70*k
    if k>0:c.drawPath(smooth([(860,925),(960,900),(1130,908),(1200,940),(1120,985),(950,992),(870,965)],60),pt('4A3B34',k));c.drawPath(smooth([(900,945),(980,925),(1100,930),(1160,952),(1090,985),(960,990)],60),pt('2B2030',k));g=np.random.default_rng(3);[crack(c,1030+80*cos(q),950+34*sin(q),190*k,q,g,'5B4A44',6) for q in np.arange(9)*.7]
    b=a-(v(24)-.2);ex(c,('us',1),t,250,g=985,s=1.25,w=(0,240,-.4,1.8),pose=P(arm=(None,(2.8,.1,(30,-60)),(2.9,.4,(76,-120)),(b,.4,(40,-30))),lean=(.05,(2.6,.4,-.12),(b,.6,.03)),head=(0.,(b,.5,-.05)),bl=(1.,2.9,5.5)));sign(c,900,540,['DANGER','UNSTABLE GROUND'],62,YE,post=390,k=back((T-wd(24,'unstable')+.1)/.4));
@shot(v(25)-.2)
def safe(c,t,T):alaska(c,500+20*t,t);mill(c,1240,800,.62,t,old=.3);rect(c,-20,800,W+40,400,'8FA878');[pine(c,x,850,1.3,'3C6450',t) for x in(1020,1530,1700,900)];rect(c,-20,985,W+40,200,'B79A78');[rect(c,x,820,20,190,'7B5B40') for x in range(40,1920,310)];[rect(c,-20,y,W+40,16,'8A6A4C') for y in(826,900)];ex(c,('sf',1),t,480,g=1010,s=1.3,pose=P(arm=((60,-140),(.3,.4,(64,-150))),arm2=((60,-140),(.3,.4,(60,-150))),bl=(9.,)),hold=lambda c,h,h2:(c.drawPath(tube([[h[0]-14,h[1]-2],[h[0]+30,h[1]-6]],[13,17]),pt('2B2A40'))));label(c,'SAFE VIEW',1240,180,t-.4,84,bg=YE)
