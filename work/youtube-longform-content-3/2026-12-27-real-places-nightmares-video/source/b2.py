from w import *
# ================================================================ 8 Carlsbad
card(ve(25)+.45,num=8,name='CARLSBAD CAVERN',sp='New Mexico',credit='NPS / Anthony Mazzucco · public domain')
def desert(c,cam,t,y=700,S=None,h='D9B27C'):
    sky(c,S or [(0,'F09A62'),(170,'F7B482'),(330,'FBCFA0'),(480,'FDE6C4')]);band_hill(c,(cam,0),.08,600,'C98A78',40,2.,.0016);band_hill(c,(cam,0),.18,680,'D29C72',50,.4,.002);rect(c,-900,y,3800,1200,h)
    for i in range(12):
        x=(i*230-cam)%2700-300;yy=y+40+(i*67)%250;s=.6+(yy-y)/300
        if i%3:[c.drawPath(tube([(x,yy),(x+sin(a)*36*s,yy-cos(a)*46*s)],[5*s,1.5*s]),pt('7A9A5E')) for a in np.linspace(-1.2,1.2,7)]
        else:[c.drawPath(tube(q,11*s),pt('5E8A5A')) for q in([(x,yy),(x,yy-110*s)],[(x,yy-40*s),(x+34*s,yy-44*s),(x+34*s,yy-80*s)],[(x,yy-54*s),(x-32*s,yy-58*s),(x-32*s,yy-90*s)])]
def mouth(c,x,y,s,h='B98A66'):
    at(c,x,y,s);fill(c,smooth([(-520,30),(-470,-70),(-280,-150),(0,-176),(290,-146),(470,-60),(520,40),(300,130),(-280,130)],90),h,26,.2)
    for i,k in enumerate(('6B4A52','4A3446','2E2338','15112A')):q=1-.17*i;c.drawPath(smooth([(-400*q,30+i*6),(-340*q,-50*q+i*6),(-170*q,-104*q+i*8),(20,-118*q+i*8),(210*q,-98*q+i*8),(360*q,-40*q+i*6),(400*q,36+i*6),(200*q,86*q),(-200*q,86*q)],80),pt(k))
    c.restore()
@shot(v(26)-.2)
def hole(c,t,T):z=1+1.5*sm(t/4.6)**1.6;cam_(c,z,960,lerp(700,770,min(1,(z-1)/1.2)),960,600);desert(c,0,t);mouth(c,960,790,1.);ex(c,('ho',1),t,330,g=900,s=.62,w=(0,170,-.6,2.))
def stal(c,x,y,l,w,h,up=False,sd=1):
    d=-1 if up else 1;fill(c,poly(np.concatenate([spline([(x-w,y),(x-w*.55,y+d*l*.35),(x-w*.2,y+d*l*.75),(x,y+d*l)],14),spline([(x,y+d*l),(x+w*.25,y+d*l*.7),(x+w*.6,y+d*l*.3),(x+w,y)],14)])),h,w*.4,.25)
@shot(v(27)-.2)
def trail(c,t,T):
    a=v(27)+.9;DN=min(4.6,v(28)-.2-2.9-a);k=sm((T-a)/DN);tag(c,'ILLUSTRATION');q=700*k;c.save();c.translate(0,-q*.62);c.drawPaint(pt('F9D7A8'));rect(c,-20,240,W+40,1900,'A87C62');[rect(c,-20,240+i*170,W+40,40,'B98A6E' if i%2 else '966B56') for i in range(11)]
    c.drawPath(smooth([(560,230),(900,232),(1010,420),(1330,560),(1420,820),(1300,1010),(1500,1200),(1440,1490),(1000,1560),(560,1480),(640,1260),(480,1030),(620,800),(480,560)],130),pt('2B2140'));P_=np.array([(700,250),(1040,480),(620,650),(1240,820),(640,1000),(1290,1190),(760,1330),(1010,1440)],float);c.drawPath(poly(P_,False),ln('E8C99A',20));c.drawPath(poly(P_,False),ln('B98A66',6))
    [stal(c,x,y,l,w,'6E5A78') for x,y,l,w in((540,900,120,26),(1330,900,120,30),(1180,560,90,24))];[stal(c,x,1500,l,w,'6E5A78',True) for x,l,w in((640,150,40),(1330,190,46))]
    ln_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))];d=ln_[-1]*k;x=np.interp(d,ln_,P_[:,0]);y=np.interp(d,ln_,P_[:,1]);c.drawCircle(x,y-26,44,pt('FFF1B8',.25));c.drawCircle(x,y-26,26,pt('FFF1B8',.45));c.drawPath(tube([(x,y-6),(x,y-34)],[7,9]),pt('FFC93B'));c.drawCircle(x,y-46,9,pt('E9A57C'));c.drawPath(ell(x,y-53,15,5),pt('F7B733'));c.restore();tag(c,'ILLUSTRATION')
    if T>a-.4:
        rr(c,1500,300,330,250,26,pt(NV));text(c,f'{int(round(750*k/10)*10)}',1665,430,140,YE);text(c,'FEET DOWN',1665,510,64,'FFFFFF');label(c,'750 FEET = ABOUT 230 METERS',900,130,T-a-DN-.1,70,bg=YE)
def bigroom(c,t,cam=0.,glow=1.,h0='3A2C52'):
    c.drawPaint(pt(mixc('0B0A1E',h0,glow)));q=lambda h:mixc('0B0A1E',h,glow);g=np.random.default_rng(5)
    c.drawPath(ell(960,620,900,430),pt(q('6A4E6E')));c.drawPath(ell(960,690,620,280),pt(q('8E6A74')));c.drawPath(ell(960,740,360,160),pt(q('B98A7C')))
    for L,(par,hh,y0,y1,n,l) in enumerate(((.2,'54406A',150,870,16,150),(.5,'443358',70,960,13,230),(1.,'2E2344',-20,1100,9,330))):
        x=np.arange(-60,1990,40.);Y=y0+30*np.sin(x*.004+L*2)+14*np.sin(x*.013+L);c.drawPath(poly(np.concatenate([np.stack([x,Y],1),[[1990,-300],[-60,-300]]])),pt(q(hh)));Y=y1-26*np.sin(x*.0036+L)-12*np.sin(x*.011);c.drawPath(poly(np.concatenate([np.stack([x,Y],1),[[1990,1400],[-60,1400]]])),pt(q(hh)))
        for i in range(n):xx=(i*2300/n+g.uniform(-60,60)-cam*par)%2300-190;ll=l*g.uniform(.35,1.);stal(c,xx,y0+8,ll,16+ll*.10,q(lt(hh,.06)));xx=(i*2300/n+g.uniform(-60,60)+70-cam*par)%2300-190;(L<2 or i%2) and stal(c,xx,y1+14,ll*g.uniform(.4,.9),22+ll*.14,q(lt(hh,.09)),True)
@shot(v(28)-.2)
def room(c,t,T):
    z=1.35-.35*sm(t/4.);c.save();cam_(c,z,960,700,960,640);bigroom(c,t,60*t);ex(c,('ro',1),t,860,g=905,s=.22,w=(0,500,-.5,9.),D=13,shade=False);c.drawCircle(930+5.5*t*2.2,850,60,pt('FFF1B8',.18));c.restore()
    label(c,'THE BIG ROOM',960,180,T-wd(28,'Big Room')+.2 if T<wd(29,'largest')-.2 else -1,100,bg=YE);u=T-wd(29,'largest')
    if u>0:label(c,'LARGEST SINGLE CAVE CHAMBER',900,170,u,76,bg=YE);label(c,'BY VOLUME IN NORTH AMERICA',900,290,u-1.,64);label(c,'Source: National Park Service',900,985,T-wd(29,'according'),50)
def drape(c):
    """a natural rock ledge with stone curtains of very different widths and lengths, above flowstone"""
    g=np.random.default_rng(11);c.drawPath(smooth([(330,470),(560,380),(900,400),(1240,360),(1600,470),(1660,640),(1500,820),(1120,870),(700,850),(400,790),(290,640)],100),pt('2B1F3C'))
    X=290
    while X<1640:
        w=g.uniform(60,230);l=g.uniform(50,330)*(1 if g.random()>.25 else .4);u=np.linspace(0,1,24);y0=430+30*np.sin(X*.006);h=mixc('B98A7C','DDB6A2',g.uniform(0,1));edge=y0+l*(.55+.45*np.sin(pi*u)**.7)*(1+.16*np.sin(u*9+X))
        fill(c,poly(np.concatenate([np.stack([X+w*u,np.full(24,y0-70)],1),np.stack([X+w*(.08+.84*u),edge],1)[::-1]])),h,6,.16)
        for i in range(1,int(w/38)):q=X+w*i/int(w/38);c.drawPath(poly(spline([(q,y0-50),(q+8,y0+l*.25),(q-5,y0+l*.6)],10),False),ln(dk(h,.16),5))
        X+=w*g.uniform(.7,1.05)
    fill(c,smooth([(-120,230),(200,265),(470,205),(760,250),(1080,195),(1400,262),(1700,215),(2040,250),(2040,640),(1830,560),(1680,470),(1420,425),(1180,455),(930,410),(690,460),(430,430),(250,520),(90,690),(-120,740)],160),'A97D74',24,.22)
    for x,y,w,q in((470,900,230,70),(820,935,300,55),(1210,905,260,95),(1540,930,220,60),(80,960,330,150),(1870,960,300,170)):fill(c,smooth([(x-w,y+70),(x-w*.6,y-q*.3),(x-w*.1,y-q),(x+w*.45,y-q*.45),(x+w,y+70)],50),'9A7070',16,.2)
@shot(v(30)-.2)
def names(c,t,T):
    a=wd(31,'Devil')-.35;b=wd(31,'Whale')-.35;d=v(32)-.1;k=sm((T-b)/.6);bigroom(c,t,500,.75)
    if T<b+.7:
        c.save();c.translate(-W*k,0);x=960;fill(c,ell(x,930,430,86),'3E8FA8',12,.2);[c.drawPath(ell(x,930,120+90*((t*.4+j/3)%1)*3,(120+90*((t*.4+j/3)%1)*3)*.2),ln('BFF3FF',5,.5*(1-((t*.4+j/3)%1)))) for j in range(3)];fill(c,smooth([(x-330,930),(x-250,800),(x-210,650),(x-150,520),(x-130,380),(x-190,240),(x-260,90),(x-300,-40),(x+300,-40),(x+250,90),(x+170,240),(x+120,380),(x+150,520),(x+220,660),(x+260,800),(x+340,930),(x,968)],110),'C9A08E',30,.24);[c.drawPath(poly(spline([(x-230+i*92,900),(x-150+i*60,660),(x-90+i*36,430),(x-130+i*54,220),(x-210+i*84,0)],20),False),ln('A87F78',9)) for i in range(6)];u=(t*.9)%1;drop(c,x+10,40+230*u*u,11);c.restore();label(c,"DEVIL'S SPRING",400,180,T-a+.85 if k<.2 else -1,92)
    if k>0:
        c.save();c.translate(W*(1-k),0);drape(c);c.restore();label(c,"WHALE'S MOUTH",860,100,T-b-.4 if T<d else -1,92)
        [drop(c,x_,540+250*((t*.6+i*.37)%1)**1.6,9) for i,x_ in enumerate((610,900,1180,1390))]
        e=pv(T,d+.2,1.)
        if e>0:P_=np.array(spline([(215,650),(300,420),(620,330),(980,300),(1360,335),(1640,430),(1740,640)],24));[c.drawPath(poly(P_[q:q+6],False),ln('BFF3FF',7,.8)) for q in range(0,int(len(P_)*e)-5,9)]
        label(c,'JUST SHAPES IN THE STONE',960,985,T-d-.6,74,bg=YE)
    t<2.4 and label(c,'ILLUSTRATION',250,985,t,46)
@shot(v(33)-.2)
def dark(c,t,T):
    a=v(34)-.1;off=sm((T-wd(33,'without'))/1.);b=pv(T,v(35)-.2,1.);bigroom(c,t,800+12*t,1-off);c.drawPaint(pt('07071A',.72*off));X,g=700,930;r=230+10*sin(t*2)
    if off>0:c.save();q=ell(X+40,g-190,r*1.5,r*1.25);c.clipPath(q,skia.ClipOp.kIntersect,True);bigroom(c,t,800+12*t,.75);c.drawPaint(pt('FFE9A8',.10));c.restore();c.drawPath(q,ln('FFE9A8',46,.05))
    ex(c,('da',1),t,X,g=g,s=.72,pose=P(head=(0.,(2.6,.8,-.34)),gaze=((1,0),(2.6,.6,(1,-1))),arm=((40,-60),(2.6,.8,(66,-130))),bl=(1.,3.8,7.)),hold=lambda c,h,h2:(c.drawCircle(h[0]+6,h[1]-10,40,pt('FFF1B8',.35)),rr(c,h[0]-10,h[1]-28,32,42,8,pt('FFE07A')),rect(c,h[0]-12,h[1]-34,36,8,NV)))
    if T>a:
        k=sm((T-a-.3)/1.6);y=lerp(660,60+22*sin(t*1.4),k);[c.drawPath(tube([(X+70,660-i*46),(X+70,660-i*46-24)],5),pt('FFFFFF',.8*(1-i/16))) for i in range(int((660-y)/46))];question(c,X+230,300,230,(T-wd(34,'judge'))/.35);label(c,'HOW HIGH IS IT?',1360,560,T-wd(34,'judge')-.2,88)
# ================================================================ 7 Nahuku
card(ve(35)+.45,num=7,name='NĀHUKU',sp='Hawaiʻi',credit='Michael Szoenyi · public domain')
FG=('2F7A4E','3E9458','57AD62','247050')
def fern(c,x,y,s,t,a0=-pi/2,n=7,h='3E9458'):
    for i in range(n):
        a=a0+lerp(-1.35,1.35,i/(n-1));L=190*s*(1-.25*abs(i/(n-1)-.5));e=(x+cos(a)*L,y+sin(a)*L+abs(cos(a))*70*s+5*sin(t*1.3+i));Q_=spline([(x,y),(x+cos(a)*L*.55,y+sin(a)*L*.75),e],12);hh=h if i%2 else dk(h,.14)
        for j in range(2,12):p=Q_[j];d=nz(Q_[j]-Q_[j-1]);l=34*s*(1-j/13);[c.drawPath(tube([p,p+l*np.array([d[0]*.5-sd*d[1],d[1]*.5+sd*d[0]])],[5*s,1.5*s]),pt(hh)) for sd in(-1,1)]
        c.drawPath(poly(Q_,False),ln(dk(hh,.2),4*s))
def jungle(c,t,cam=0.):
    sky(c,[(0,'BFE6C4'),(170,'D0EECB'),(330,'E2F4D3'),(480,'EFF8DC')]);g=np.random.default_rng(8)
    for L,(h,w,par,n) in enumerate((('A5D3A8',24,.15,12),('6FB07E',36,.35,9),('3F7F5A',50,.6,6))):
        for i in range(n):x=(i*2400/n+g.uniform(-60,60)-cam*par)%2400-240;c.drawPath(tube(spline([(x,900),(x+20,500),(x-14,-60)],14),np.linspace(w,w*.6,14)),pt(h));[c.drawCircle(x+g.uniform(-120,120),g.uniform(-30,120),g.uniform(70,130),pt(lt(h,.05*j))) for j in range(3)]
    rect(c,-20,840,W+40,400,'5B8F4E');[fern(c,(i*270-cam*.8)%2400-240,900+30*(i%2),.9,t,h=FG[i%4]) for i in range(9)]
@shot(v(36)-.2)
def step_in(c,t,T):
    cam=70*t;jungle(c,t,cam);x0=1500-cam;fill(c,smooth([(x0-420,960),(x0-380,640),(x0-140,430),(x0+240,350),(x0+900,330),(x0+1500,1100),(x0-300,1100)],90),'6E5A62',26,.22);c.drawPath(smooth([(x0-190,960),(x0-170,700),(x0-40,590),(x0+130,590),(x0+250,700),(x0+260,960)],60),pt('1B1430'));[fern(c,x0-330+i*150,470-abs(i-3)*-6,.7,t,h=FG[i%4]) for i in range(7)]
    ex(c,('si',1),t,250,g=965,s=1.05,w=(0,1060,-.8,6.8),cam=0,D=7);c.save();c.clipRect(skia.Rect.MakeLTRB(x0+30,560,x0+262,962));c.restore();[fern(c,q-cam*1.5,1120,1.8,t,h=FG[3]) for q in(100,900,1900,2500)]
def tubeway(c,dz,t,lava=0.,light=0.,lv=0.,hot=0.,lamps=True,cx=960.,cy=500.):
    """walking through the lava tube: irregular rings of rock in perspective; lava = depth of the flow, light = daylight at the far end"""
    N=13;S=1.5;c.drawPaint(pt(mixc('140E22','FFF1C4',light)));A=np.linspace(0,2*pi,64,endpoint=False);off=lambda z:np.array([.7*sin(z*.23),.10*sin(z*.4)])
    for i in range(N)[::-1]:
        z=(i+1)*S-(dz%S);k=int(dz//S)+i;
        if z<.35:continue
        g=np.random.default_rng(k+50);r=1.55+.12*np.interp(A,np.linspace(0,2*pi,10),np.r_[(q:=g.uniform(-1,1,9)),q[0]]);p=np.stack([np.cos(A)*r*1.25,np.minimum(np.sin(A)*r,1.05)],1)+off(z+dz)-off(dz);X=cx+p[:,0]*760/z;Y=cy+p[:,1]*760/z
        sh_=min(1,z/13);b=mixc(('94707A','62464F')[k%2],'1B1430',sh_*.9);b=mixc(b,'FF7A3A',hot*(.45-.25*sh_));b=mixc(b,'FFE9B8',light*.35*sh_);q=skia.Path();q.setFillType(skia.PathFillType.kEvenOdd);q.addRect(skia.Rect.MakeLTRB(-3000,-3000,5000,5000));q.addPoly([skia.Point(float(a),float(d)) for a,d in zip(X,Y)],True);c.drawPath(q,pt(b));c.drawPath(poly(np.stack([X,Y],1)),ln(lt(b,.16),5/z**.6))
        fy=cy+(1.05+(off(z+dz)-off(dz))[1])*760/z;ox=cx+(off(z+dz)-off(dz))[0]*760/z
        if lava>0:w_=1.5*760/z;yy=fy-lava*760/z;[c.drawPath(poly([(ox-w_*1.6,yy),(ox+w_*1.6,yy),(ox+w_*4,yy+2400),(ox-w_*4,yy+2400)]),pt(mixc(('FF8A2E','FF6A2A')[k%2],'C93A2A',sh_*.6))) if i%1==0 else 0]
        elif lamps and k%3==0:c.drawCircle(ox-1.25*760/z,fy-.35*760/z,14/z**.5+4,pt('FFE9A8'));c.drawCircle(ox-1.25*760/z,fy-.35*760/z,170/z,pt('FFE9A8',.16))
@shot(v(37)-.2)
def nahuku(c,t,T):tubeway(c,t*1.05,t);label(c,'NĀHUKU',960,240,T-v(37)-.1,120,bg=YE);label(c,'also called THURSTON LAVA TUBE',960,390,T-wd(37,'also')-.1,62)
@shot(v(38)-.2)
def hotflow(c,t,T):
    a=v(39)-.1;d=sm((T-a-.3)/2.6);lv=.75*(1-d);tubeway(c,20+t*.25,t,lava=lv if lv>.02 else 0,hot=1-d,lamps=False)
    if lv>.02:
        g=np.random.default_rng(2)
        for i in range(30):u=(g.uniform()+t*.16)%1;z=lerp(9,1.,u);yy=500+(1.05-lv)*760/z;x=960+g.uniform(-1.3,1.3)*760/z;c.drawPath(ell(x,yy+14/z*3,70/z,14/z),pt(('FFD25A','B9352A')[i%2],.8*min(1,u*5)))
        for i in range(12):u=(t*.5+i*.31)%1;c.drawCircle((i*173)%1900+40*sin(t+i),900-700*u,5,pt('FFD25A',1-u))
    label(c,'MOLTEN LAVA',960,220,t-.5 if d<.1 else -1,100,bg=YE);label(c,'AN EMPTY TUBE',960,220,T-wd(39,'left')-.1,100)
@shot(v(40)-.2)
def section(c,t,T):
    a=v(41)-.1;b=v(42)-.1;cr=pv(T,a,1.4);e=wd(42,'lava can');dr=pv(T,e-.2,2.);wk=T-wd(42,'walk through')+1.3
    sky(c,[(0,'9A6B8E'),(150,'C98A8A'),(270,'F0B48A')]);tag(c,'ILLUSTRATION');x=np.arange(-40,1961,30.);yt=430+12*np.sin(x*.004);yb=850+10*np.sin(x*.005+1);c.drawPath(poly(np.concatenate([np.stack([x,yt-70*0],1),[[1960,1300],[-40,1300]]])),pt('5B4650'));[c.drawPath(poly(np.stack([x,yb+60+70*i+9*np.sin(x*.006+i)],1),False),ln('4A3844',12)) for i in range(3)]
    R_=lambda y0,y1:poly(np.concatenate([np.stack([x,y0],1),np.stack([x,y1],1)[::-1]]));c.drawPath(R_(yt,yb),pt('241A30'));lv=lerp(yt+8,yb-2,dr) if dr<1 else yb;
    if dr<1:
        c.save();c.clipPath(R_(yt,yb));c.drawPath(R_(lv,yb+4),pt('FF6A2A'));g=np.random.default_rng(3);sp_=230*(1-.0*dr)
        for i in range(44):y0=g.uniform(0,1);xx=(g.uniform(0,2200)+t*sp_*(.6+.7*sin(pi*y0)))%2200-140;yy=lerp(lv[0]+20,yb[0]-10,y0);c.drawPath(tube([(xx-90,yy),(xx,yy-6),(xx+70,yy)],[2,13,2],12),pt(('FFB23E','FFD25A','F04E2A')[i%3],.9))
        c.restore()
    th=lerp(0,88,cr);
    if cr>0:c.drawPath(R_(yt-6,yt+th+8*np.sin(x*.02)),pt('6E5560'));c.drawPath(R_(yb-th*.55+6*np.sin(x*.017),yb+6),pt('6E5560'));[c.drawPath(poly([(X,430+4),(X+14,430+th*.5),(X-6,430+th*.9)],False),ln('4A3844',5,cr)) for X in range(60,1920,170)];dr<1 and c.drawPath(R_(yt+th+8*np.sin(x*.02),yt+th+9+8*np.sin(x*.02)),pt('FF9A4A',1-dr))
    label(c,'FLOWING LAVA',960,640,t-.4 if T<a+.3 else -1,90,bg=YE);label(c,'OUTSIDE COOLS',560,250,T-a-.2 if dr<.1 else -1,82);label(c,'INSIDE KEEPS MOVING',1180,650,T-wd(41,'while') if dr<.05 else -1,82,bg=YE);label(c,'LAVA DRAINS AWAY',560,250,T-e if dr>=.1 else -1,82)
    if wk>-1.2:ex(c,('se',1),max(0,wk+1.2),-120,g=802,s=.72,w=(0,1100,0.,4.4),D=6,shade=False)
@shot(v(43)-.2)
def turnhead(c,t,T):
    """day behind, dark ahead: the camera glides across the entrance"""
    a=v(44)-.1;b=v(45)-.1;k=lerp(.42,.1,sm((T-a+.2)/.9));k=lerp(k,.95,sm((T-b+.2)/1.));cam=1500*k;c.save();c.translate(-cam,0);c.save();c.clipRect(skia.Rect.MakeLTRB(-40,-40,1600,1200));jungle(c,t);[c.drawPath(poly([(x,-20),(x+120,-20),(x-160,960),(x-420,960)]),pt('FFF8D0',.25)) for x in(500,900,1300)];c.restore()
    rect(c,1560,-40,2400,1200,'1B1430');fill(c,smooth([(1360,1100),(1330,700),(1400,300),(1560,60),(1900,-60),(2400,-100),(3800,-100),(3800,330),(2700,380),(2100,350),(1800,420),(1640,640),(1600,1100)],120),'5B4650',30,.25);c.drawPath(poly([(1480,1000),(3800,940),(3800,1300),(1400,1300)]),pt('3A2C3E'));[stal(c,1950+i*170,362+(i%3)*10,60+30*(i%2),16,'4A3844') for i in range(10)];[c.drawCircle(1980+i*330,900-i*8,70,pt('FFE9A8',.16)) for i in range(4)];[c.drawCircle(1980+i*330,900-i*8,13,pt('FFE9A8')) for i in range(4)];[fern(c,1400+i*56,380-i*90,.75,t,-pi/2-.3,h=FG[i%4]) for i in range(4)]
    ex(c,('tu',1),t,1330,g=1000,s=1.2,w=(0,700,3.9,8.),D=9,pose=P(head=(0.,(.5,.5,-.1)),bl=(1.1,2.6,4.)));c.restore();label(c,'BEHIND: DAYLIGHT',620,170,T-a-.4 if T<b else -1,84,bg=YE);label(c,'AHEAD: DARK',700,170,T-b-.5,84)
@shot(v(46)-.2)
def roots(c,t,T):
    a=wd(46,'so visitors');b=wd(46,'touching')-(v(46)-.2);c.drawPaint(pt('2B1F3A'));fill(c,smooth([(-60,-60),(1980,-60),(1980,250),(1500,330),(1000,270),(520,340),(-60,280)],90),'6B4E56',30,.25);[c.drawPath(poly(spline([(-40,380+i*110),(700,360+i*116),(1960,390+i*108)],30),False),ln('38294A',14)) for i in range(5)];rect(c,-20,960,W+40,200,'4A3844');g=np.random.default_rng(6)
    for i in range(34):x=30+i*57;l=g.uniform(150,470);y=290;c.drawPath(tube(spline([(x,y),(x+g.uniform(-14,14),y+l*.5),(x+10*sin(t*1.1+i)+g.uniform(-20,20),y+l)],16),np.linspace(6,1.5,16)),pt(('E2C9A8','C9A98A','D8B898')[i%3]))
    ex(c,('rt',1),t,760,g=985,s=1.35,pose=P(arm=((30,-40),(.6,.7,(88,-150)),(b,.5,(24,-30))),arm2=(None,(b,.1,(10,-30)),(b+.1,.4,(16,-34))),head=(-.05,(.6,.6,-.2)),gaze=(1,-.6),bl=(1.9,4.))) ;b+(v(46)-.2)<T and crossed(c,1090,560,90,T-wd(46,'touching')-.1);label(c,'LOOK, DON’T TOUCH',1390,880,T-wd(46,'touching')-.3,84,bg=YE)
# ================================================================ 6 Bodie
card(ve(46)+.45,num=6,name='BODIE',sp='California',credit='Jon Sullivan, PDPhoto.org · public domain')
@shot(v(47)-.2)
def bod1(c,t,T):town(c,60*t,t);ridge_=0;ex(c,('bo',1),t,250,g=955,s=1.,w=(0,420,-.8,3.4));drift(c,t,'E9D3A4',18,160,800,1040,a=.5);label(c,'SIERRA NEVADA, CALIFORNIA',760,130,t-.5,72)
@shot(v(48)-.2)
def bod2(c,t,T):
    a=v(49)-.1;b=v(50)-.1;pk=T<a;kp=lambda i:1. if i in(1,4) else 1-sm((T-a-.25-.28*i)/.5);sky(c,[(0,'8FB6D6'),(170,'B0CCDA'),(330,'D6DCCB'),(480,'F2E2B8')]);band_hill(c,(0,0),.1,560,'C9B08C',60,2.,.0015);g=np.random.default_rng(9)
    for r in range(4):
        for i in range(15):
            x=i*142+(r%2)*70-30;y=600+r*62;s=.26+.06*r;q=g.uniform();al=1. if q<.05 else 1-sm((T-a-.2-1.5*g.uniform())/.4)
            if al>0:c.save();al<1 and c.saveLayerAlpha(None,int(255*al));house(c,x,y,300*s*1.4,240*s*1.2,i%2,('A8835E','9A7A63','B28E68')[(i+r)%3],1 if pk else 0);al<1 and c.restore();c.restore()
    rect(c,-20,800,W+40,500,'D9BE8E');n=int(26*(1-sm((T-a)/1.4)))
    for i in range(n):x=(i*83+t*(40 if i%2 else -46))%2060-70;y=850+(i*37)%180;s=.34+.10*((i*37)%180)/180;h=('4C6A8E','8E4A4A','5B7A5A','7A5B8E','A8763E')[i%5];at(c,x,y,s,1 if i%2 else -1);b_=sin(t*7+i);[c.drawPath(tube([(0,-80),(q*26*b_,0)],[15,10]),pt('3A3450')) for q in(-1,1)];fill(c,smooth([(-34,-70),(-26,-190),(26,-190),(34,-70)],30),h,6,.2);c.drawCircle(4,-222,27,pt('E9B48C'));rect(c,-38,-250,80,9,'4A3A34');rect(c,-22,-282,46,34,'4A3A34');c.restore()
    if pk:label(c,'AT ITS PEAK',960,130,t-.4,66);u=sm((T-wd(48,'was home'))/1.);u>0 and (rr(c,560,205,800,170,30,pt(NV)),text(c,'NEARLY 10,000' if u>=.99 else f'{int(10000*u):,}',960,330,130,YE));text(c,'PEOPLE',960,440,70,NV,sm((T-wd(48,'people')+.4)/.3))
    else:label(c,'ONLY A FRACTION REMAINS',960,180,T-a-.6,88,bg=YE)
@shot(v(50)-.2)
def bod3(c,t,T):
    a=v(51)-.1;town(c,420,t);sign(c,1330,560,['BODIE','STATE HISTORIC PARK'],64,'8A5A3A','FFF1D8',post=400,k=back((t-.5)/.4)) if T<a+.2 else None
    if T<a+.2:drift(c,t,'FFF1CF',26,170,300,1040,a=.8);[gull(c,300+90*t+i*170,300+40*i,.7,t+i) for i in(0,1)]
    if T>=a+.2:
        c.drawPaint(pt('F2E2B8'));u=T-a-.2;cam_(c,1+.015*u,960,640,960,640);rect(c,-60,860,W+120,400,'D9BE8E');k=sm((T-wd(51,'arrested'))/.5);house(c,760,866,620,440,0,'9A7A63',0,lerp(.16,.09,sm(u/1.2)));c.drawPath(tube([(1230,880),(1052,560)],15),pt('D9A86C'));c.drawPath(tube([(1130,880),(1230,880)],12),pt('8A6A4C'))
        c.save();c.translate(1480,430);c.drawCircle(0,0,150,pt(NV));c.drawCircle(0,0,132,pt('FFF9E8'));[c.drawPath(tube([(cos(q)*108,sin(q)*108),(cos(q)*122,sin(q)*122)],5),pt(NV)) for q in np.arange(12)*pi/6];w=min(u,wd(51,'arrested')-a-.2);[c.drawPath(tube([(0,0),(cos(w*r-1.4)*l,sin(w*r-1.4)*l)],r_),pt(NV)) for r,l,r_ in((5.,96,6),(.6,62,9))];k>0 and (rr(c,-46*k,-52*k,30*k,104*k,8,pt('E0453A')),rr(c,16*k,-52*k,30*k,104*k,8,pt('E0453A')));c.restore();drift(c,t,'C9A878',26,170,300,1040,a=.8);label(c,'ARRESTED DECAY',960,150,T-wd(51,'arrested'),110,bg=YE)
@shot(v(52)-.2)
def timelapse(c,t,T):
    a=wd(53,'long after');k=1-sm((T-a)/1.8);dy=(t*.22)%1;S0=[(0,'8FB6D6'),(170,'B0CCDA'),(330,'D6DCCB'),(480,'F2E2B8')];town(c,120+14*t,t,lit=0,S=land.lerpsky(S0,GOLD,.5+.5*sin(t*.9)))
    for i,(x,f) in enumerate(((330,1),(620,-1),(980,1),(1300,-1),(1580,1),(1120,1))):
        d=2100 if (x>900)==(f>0) or i in(0,3) else 1500;ex(c,('tl',i),t,x,w=(0,d,-.5+.2*i,8.6+.2*i),g=890+22*(i%3),s=.8,f=f,cols=VIS[i%4]|dict(hat=('8A5A3A','4A3A34','C9A86A')[i%3],band='2B2436'),seed=i,D=11)
    label(c,'PEOPLE LEAVE',500,170,T-a-.3,80);label(c,'THE STREET STAYS',1230,170,T-a-1.5,80,bg=YE)
@shot(v(54)-.2)
def room6(c,t,T):
    b=v(55)-.1;c.drawPaint(pt('8E7664'));[rect(c,i*120-20,-20,5,900,'7A6454') for i in range(17)];rect(c,-20,860,W+40,300,'6B5548');[rect(c,-20,860+i*46,W+40,5,'5B483E') for i in range(5)];X,Y=1140,230;rect(c,X-24,Y-24,498,528,'D9C6A0');c.save();c.clipRect(skia.Rect.MakeXYWH(X,Y,450,480));c.translate(700,60);c.scale(.62,.62);town(c,300,t);c.restore();rect(c,X+216,Y,18,480,'D9C6A0');rect(c,X,Y+232,450,18,'D9C6A0')
    c.drawPath(poly([(X,Y),(X+450,Y),(X-160,1080),(X-900,1080)]),pt('FFE9B8',.20));g=np.random.default_rng(3);[c.drawCircle(g.uniform(400,1500)+16*sin(t*.5+i),(g.uniform(200,1000)+t*9)%1000,g.uniform(2,5),pt('FFF6DA',.7)) for i in range(46)]
    fill(c,poly([(330,640),(900,640),(900,676),(330,676)]),'5B3F34',6,.25);[c.drawPath(tube([(x,676),(x+q,930)],11),pt('4A332B')) for x,q in((370,-10),(860,10))];fill(c,poly([(560,640),(552,566),(648,566),(640,640)]),'B9C6CE',7,.2);c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(632,578,676,624),-90,180),ln('B9C6CE',8));fill(c,ell(760,632,70,11),'E2DCCB',3,.15);ch=.03*sin(t*1.1);c.save();c.translate(1010,930);c.rotate(math.degrees(ch));[c.drawPath(tube(q,10),pt('4A332B')) for q in([(-70,0),(-62,-150)],[(66,0),(62,-150)],[(66,-150),(84,-380)],[(-62,-150),(66,-150)],[(72,-250),(-0+72,-250)])];rect(c,62,-380,20,230,'5B3F34');c.restore()
@shot(v(55)-.2)
def missing(c,t,T):
    town(c,700+20*t,t);I=((400,'WAGONS'),(960,'MUSIC'),(1520,'VOICES'))
    for i,(x,s) in enumerate(I):
        u=t-.5-.5*i;k=back(u/.35)
        if k<=0:continue
        f=sm((T-wd(55,'sounds')-.1*i)/1.);c.save();c.translate(x,430);c.scale(k,k);c.drawCircle(0,0,140,pt('FFFFFF',1-.55*f));al=1-.75*f
        if i==0:c.drawCircle(0,0,74,ln('8A5A3A',16,al));[c.drawPath(tube([(0,0),(cos(q+t*(1-f))*70,sin(q+t*(1-f))*70)],6),pt('8A5A3A',al)) for q in np.arange(8)*pi/4]
        elif i==1:[c.drawPath(ell(-34+q*70,52-8*q,24,17,-.3),pt(NV,al)) for q in(0,1)];[c.drawPath(tube([(-14+q*70,48-8*q),(-14+q*70,-66-8*q)],6),pt(NV,al)) for q in(0,1)];c.drawPath(tube([(-14,-62),(56,-70)],11),pt(NV,al))
        else:c.drawPath(smooth([(-84,-10),(-60,-64),(0,-74),(64,-60),(84,-6),(56,40),(-10,46),(-50,86),(-46,38)],60),pt('5B7AB8',al));[c.drawCircle(-36+q*36,-12,10,pt('FFFFFF',al)) for q in range(3)]
        c.restore();(1-f)>.05 and echo(c,x,430,(t*.6+i*.2)%1.2,250*(1-f)+60,'FFFFFF',9);f>.3 and c.drawPath(tube([(x-100,530),(x-100+200*min(1,(f-.3)/.5),530-200*min(1,(f-.3)/.5))],9),pt('E0453A'))
    label(c,'SILENCE',960,700,T-wd(55,'missing')+.2,110,bg=YE)
@shot(v(56)-.2)
def ghost(c,t,T):
    a=v(57)-.1;town(c,1000,t,S=[(0,'5E6FA6'),(170,'8E8FBC'),(330,'D9A9A8'),(480,'F7CFA0')],hill_='A88C86',gr='B99A7C',door=.4+.3*sin(t));k=sm((T-a)/.5);k<1 and label(c,'“GHOST TOWN”',960,200,t-.9 if k<=0 else -1,130)
    if k>0:
        c.save();c.translate(0,900*(1-k));rr(c,440,150,1040,620,34,pt('FFFFFF'));text(c,'GHOST TOWN = DECLINE',960,250,84,NV);c.drawPath(tube([(560,310),(560,690)],4),pt(NV));c.drawPath(tube([(560,690),(1390,690)],4),pt(NV));u=sm((T-a-.5)/1.5);Q_=spline([(570,680),(700,360),(800,350),(960,560),(1160,640),(1370,676)],80)[:max(2,int(80*u))];c.drawPath(poly(Q_,False),ln('E0453A',14));c.drawCircle(*map(float,Q_[-1]),17,pt('E0453A'));text(c,'POPULATION',590,740,42,'6B7290',al='l');text(c,'TIME (sketch)',1390,740,42,'6B7290',al='r');c.restore()
