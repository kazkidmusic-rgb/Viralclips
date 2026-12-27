from w import *
from b2 import stal
from b3 import fortsea
# ================================================================ 2 Norris
card(ve(86)+1.,num=2,name='NORRIS GEYSER BASIN',sp='Yellowstone, Wyoming',credit='NPS / Jim Peaco · public domain')
NS=[(0,'8FBFE0'),(170,'AFD2E6'),(330,'D0E3E2'),(480,'EDEBD6')]
def basin(c,t,cam=0.,y=640,S=None):
    sky(c,S or NS);clouds(c,t,cam=cam,n=4,y0=60);band_hill(c,(cam,0),.1,540,'8FA89A',44,1.,.0018);[pine(c,(i*83-cam*.2)%2100-90,y+8+8*sin(i*1.7),.8+.25*(i%3),('4A7358','3C6450','557F62')[i%3],t) for i in range(26)];rect(c,-900,y,3800,1300,'E9E1CF')
    for i,(x,yy,a,b,h) in enumerate(((300,760,260,40,'D9C7A6'),(1500,730,330,36,'E2B98A'),(900,980,520,70,'D9CDB8'),(1750,900,260,50,'D6A878'))):c.drawPath(ell(x-cam*.6,yy,a,b),pt(h))
def pool(c,x,y,a,t,h='6FC7D6',rim='E2A56A'):
    fill(c,ell(x,y,a*1.18,a*.34),rim,0,0);c.drawPath(ell(x,y,a*1.06,a*.29),pt('F2D9A0'));c.drawPath(ell(x,y,a,a*.26),pt(h));c.drawPath(ell(x,y+4,a*.6,a*.14),pt(dk(h,.22)));g=np.random.default_rng(int(x)%97)
    for i in range(7):u=(t*g.uniform(.5,.9)+g.uniform())%1;px=x+g.uniform(-.7,.7)*a;py=y+g.uniform(-.13,.13)*a;u<.8 and c.drawPath(ell(px,py,a*.09*u/.8,a*.045*u/.8),ln('FFFFFF',3,1-u))
def mud(c,x,y,a,t,h='B9A79C',seed=0):
    fill(c,ell(x,y,a*1.16,a*.40),'D6C7AE',0,0);fill(c,ell(x,y,a,a*.33),h,8,.12);g=np.random.default_rng(seed+int(a))
    for i in range(6):
        u=(t*g.uniform(.28,.42)+g.uniform())%1;px=x+g.uniform(-.66,.66)*a;py=y+g.uniform(-.17,.17)*a;R=a*g.uniform(.10,.17)
        if u<.62:k=sm(u/.6);fill(c,skia.Path().addArc(skia.Rect.MakeLTRB(px-R*k,py-R*k,px+R*k,py+R*k),180,180),lt(h,.16),R*.18*k+.1,.2);c.drawCircle(px-R*.3*k,py-R*.55*k,R*.12*k,pt('FFFFFF',.7))
        elif u<.74:v_=(u-.62)/.12;[c.drawCircle(px+q*R*1.1*v_,py-R*(1.1+1.2*v_*(1-v_)*4)+R*v_,R*.16,pt(lt(h,.1))) for q in(-1,-.3,.4,1)]
        w_=(u-.62)/.38
        if w_>0:[c.drawPath(ell(px,py,R*(1+1.7*max(0,w_-.15*j)),R*.36*(1+1.7*max(0,w_-.15*j))),ln(dk(h,.18),4*(1-w_)+.5,1-w_)) for j in(0,1,2)]
def boards(c,y,t=0,h='9A7B5C'):rect(c,-20,y,W+40,46,h);[rect(c,q,y,4,46,dk(h,.3)) for q in range(-10,1960,62)];rect(c,-20,y+46,W+40,14,dk(h,.35));[rect(c,q,y+50,22,90,dk(h,.3)) for q in range(90,1960,330)];[rect(c,q,y-120,16,124,dk(h,.12)) for q in range(60,1960,310)];rect(c,-20,y-124,W+40,14,dk(h,.05));rect(c,-20,y-66,W+40,9,dk(h,.05))
def jet(c,x,y,h_,t,k,w=60,seed=1):
    """water column + steam; k = strength"""
    if k<=0:return
    g=np.random.default_rng(seed);H_=h_*k
    for i in range(24):u=(t*g.uniform(.35,.6)+g.uniform())%1;c.drawCircle(x+g.uniform(-1,1)*w*(1+2.2*u)+110*u*u,y-H_*(.35+.85*u),w*(.6+1.3*u)*min(1,k*1.4),pt('FFFFFF',.34*sin(pi*u)))
    for i in range(40):u=(t*g.uniform(.8,1.2)+g.uniform())%1;d=g.uniform(-1,1);hh=H_*g.uniform(.55,1.);px=x+d*w*1.7*u;py=y-hh*4*u*(1-u);c.drawPath(tube([(px,py+26*(1-2*u)),(px,py)],[g.uniform(3,7),g.uniform(6,13)]),pt(('FFFFFF','D3F1FA','A9E0F2')[i%3],.95))
    c.drawPath(tube([(x,y),(x+4*sin(t*9),y-H_*.5),(x+9*sin(t*7),y-H_*.92)],[w*.42,w*.36,w*.16],16),pt('E9F9FF',.95))
@shot(v(87)-.2)
def listen(c,t,T):
    b=sin(t*2.6);basin(c,t);x=np.arange(1000,1500,16.);c.drawPath(poly(np.concatenate([np.stack([x,800-(20+16*b)*np.sin(pi*(x-1000)/500)],1),[[1500,850],[1000,850]]])),pt('DCCBA8'));[crack(c,1250,795-14*b,160,q,np.random.default_rng(i),'A98E68',5) for i,q in enumerate((.2,2.6,-.3,3.4))];steam(c,1250,785-14*b,t,6,30,260,.34,.7);boards(c,930);[echo(c,1250,800,(t-.8-1.2*j)/1.7,430,'FF9A4A',11) for j in range(5)]
    ex(c,('li',1),t,560,g=932,s=1.15,pose=P(lean=(.05,(.5,.7,.42)),crouch=(0.,(.5,.7,.35)),arm=(None,(.6,.1,(30,-80)),(.7,.5,(46,-158))),gaze=(1,.6),bl=(1.6,3.9)));label(c,'BLUB…',1400,560,t-1.2,78,bg=YE)
@shot(v(88)-.2)
def cracks(c,t,T):
    a=v(89)-.1;b=wd(89,'break')-.1;u=T-a;sky(c,NS);[pine(c,i*88-20,296,.7,'4A7358',t) for i in range(23)];rect(c,-20,290,W+40,900,'B9A48E');rect(c,-20,290,W+40,34,'E9E1CF');[rect(c,-20,430+i*190,W+40,60,('AD9782','A28B77')[i%2]) for i in range(4)];c.drawPath(smooth([(-60,1000),(500,960),(1000,985),(1500,955),(1980,1000),(1980,1300),(-60,1300)],70),pt('E2573A'));c.drawPath(smooth([(-60,1035),(500,1000),(1000,1022),(1500,996),(1980,1035),(1980,1300),(-60,1300)],70),pt('FF9A4A'))
    CR=[[(420,980),(380,820),(470,660),(410,480),(440,310)],[(960,980),(1010,830),(900,700),(970,520),(950,320)],[(1500,980),(1460,800),(1560,640),(1490,470),(1520,310)],[(1010,830),(1180,700),(1300,600),(1490,470)]]
    for q in CR:Q_=spline(q,60);c.drawPath(tube(Q_,17),pt('5E4A48'));c.drawPath(tube(Q_,11),pt('5FB6D6'));[c.drawCircle(float(Q_[int(z*59)][0])+4*sin(t*4+i),float(Q_[int(z*59)][1]),4+5*z,pt('F2FBFF',.9)) for i in range(9) for z in[((t*.22+i/9)%1)]]
    k=pv(T,b-.6,1.6)
    if u>0:
        c.drawPath(smooth([(740-60*k,322),(760-40*k,322+150*k),(950,330+230*k),(1150+40*k,322+150*k),(1170+60*k,322)],60),pt('8E7A6E'));c.save();c.clipPath(smooth([(740-60*k,322),(760-40*k,322+150*k),(950,330+230*k),(1150+40*k,322+150*k),(1170+60*k,322)],60));g=np.random.default_rng(4);[fill(c,smooth([(x+cos(q)*r_*(1-.6*k),y+sin(q)*r_*.7*(1-.6*k)) for q in np.arange(6)*pi/3],24),'B9A48E',5,.2) for x,y,r_ in[(g.uniform(720,1180),330+g.uniform(0,220)+12*sin(t+i),g.uniform(16,40)) for i in range(22)]];c.restore();mud(c,955,330,230,t,'9A867A')
    for q in(440,1520):steam(c,q,300,t+q,7,18,230,.42,.6,int(q))
    label(c,'HEATED WATER + STEAM',1230,170,T-wd(88,'heated') if T<a else -1,78,bg=YE);label(c,'ACIDIC FLUIDS',420,170,u-.2 if u>0 else -1,78);label(c,'ROCK → MUD'.replace('→','TO'),1330,170,T-b-.2,78,bg=YE);tag(c,'ILLUSTRATION',y=1010)
def cone(c,x,y,s=1.):fill(c,smooth([(x-250*s,y+16),(x-120*s,y-40*s),(x-46*s,y-74*s),(x+40*s,y-70*s),(x+130*s,y-34*s),(x+260*s,y+18),(x,y+44)],70),'D6C3A4',14*s,.2)
@shot(v(90)-.2)
def steamboat(c,t,T):
    a=wd(90,'whose')-.1;k=sm((T-a)/1.2)*(1+.05*sin(t*5));basin(c,t,60);cone(c,1080,820,1.3);jet(c,1080,730,760,t,.08+.92*k,70);boards(c,960);ex(c,('sb',1),t,330,g=962,s=.9,pose=P(head=(-.05,(a-(v(90)-.2),.7,-.34)),gaze=((1,0),(a-(v(90)-.2),.7,(1,-1))),bl=(1.2,4.6)));label(c,'STEAMBOAT GEYSER',480,170,T-wd(90,'Steamboat'),88,bg=YE);label(c,'UNPREDICTABLE',470,310,T-wd(90,'unpredictable'),84)
@shot(v(91)-.2)
def waiting(c,t,T):
    k=(t*.5)%1;a=t*1.9;S=land.lerpsky(NS,GOLD,.5-.5*cos(a));basin(c,t*3,60,S=S);c.drawCircle(1400-800*((t*.30)%1),330-230*sin(pi*((t*.30)%1)),56,pt('FFF1B8'));cone(c,1180,820,1.1);steam(c,1180,750,t,6,20,240,.4,.7);boards(c,960);ex(c,('wa',1),t,480,g=962,s=1.05,pose=lambda t:dict(arm=(58,-104) if (t%2)<1.1 else (30,-30),crouch=.06*sin(t*2)+.06,head=.16 if (t%2)<1.1 else -.08,gaze=(1,.8) if (t%2)<1.1 else (1,0),blink=bl(t,.9,2.2,3.)));c.save();c.translate(880,300);c.drawCircle(0,0,120,pt(NV));c.drawCircle(0,0,104,pt('FFF9E8'));[c.drawPath(tube([(0,0),(cos(t*r_-1.57)*l,sin(t*r_-1.57)*l)],w_),pt(NV)) for r_,l,w_ in((5.,82,6),(.42,52,9))];c.restore();question(c,1180,560,190,(t-1.6)/.4)
@shot(v(92)-.2)
def versus(c,t,T):
    a=v(93)-.1;q=wd(93,'underground')-.4;k=sm((T-a)/.9)
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,960,1080));c.save();c.translate(-480,0);c.drawPaint(pt('E9D9BE'));rect(c,-20,760,W+40,400,'D6C3A4');mud(c,960,820,330,t,'A8958A');steam(c,960,790,t,5,120,260,.25,.8);c.restore();c.restore()
    c.save();c.clipRect(skia.Rect.MakeLTRB(960,0,1920,1080));sky(c,NS);rect(c,900,470,1100,700,'B9A48E');rect(c,900,470,1100,30,'E9E1CF');c.drawPath(tube(spline([(1440,1120),(1430,960),(1500,830),(1390,720),(1450,600),(1440,480)],40),[34]*40),pt('5E4A48'));c.drawPath(smooth([(1300,880),(1400,800),(1540,810),(1600,900),(1520,980),(1360,970)],50),pt('5E4A48'));p=(T-a)%4.2 if T>a else 0;er=(sm((p-1.6)/.4)*(1-sm((p-3.3)/.7))) if T>a else 0;lv=lerp(.35,1.,sm(p/1.5)) if p<1.6 else lerp(1,.35,sm((p-1.6)/2.2))
    c.save();cp=tube(spline([(1440,1120),(1430,960),(1500,830),(1390,720),(1450,600),(1440,480)],40),26);cp2=smooth([(1312,882),(1404,812),(1534,820),(1588,900),(1514,970),(1364,960)],50);
    for z in(cp,cp2):c.save();c.clipPath(z);rect(c,1200,lerp(1000,486,lv),600,800,'5FB6D6');[c.drawCircle(1300+(i*47)%290,1080-((t*150+i*70)%620),7,pt('F2FBFF',.9)) for i in range(16)];c.restore()
    c.restore();c.drawPath(smooth([(900,1060),(1300,1030),(1700,1050),(2000,1040),(2000,1200),(900,1200)],40),pt('FF7A3A'));jet(c,1440,474,390,t,er,30);er<.05 and steam(c,1440,470,t,5,14,150,.4,.5);c.restore();rect(c,952,0,16,1080,'FFFFFF')
    label(c,'MUDPOT',480,230,t-.5,104,bg=YE);label(c,'GEYSER',1240,230,t-1.4,104,bg=CY);label(c,'UNDERGROUND PLUMBING',1440,1000,T-q,62);tag(c,'ILLUSTRATION',y=1010)
@shot(v(94)-.2)
def rhythm(c,t,T):
    b=v(95)-.1;stripes(c,'BFE3F2','CDEBF6',t)
    for r,(y,L,s,t0,h) in enumerate(((420,[.5,1.5,2.5,3.5,4.5],'FAIRLY REGULAR',t-.2,'3DBE74'),(860,[.9,1.2,2.9,4.9],'HARD TO PREDICT',T-b,'FF5B4D'))):
        k=back(t0/.35)
        if k<=0:continue
        c.save();c.translate(960,y);c.scale(k,k);rr(c,-800,-200,1600,350,34,pt('FFFFFF'));text(c,s,-750,-120,66,h,al='l');c.drawPath(tube([(-740,110),(740,110)],5),pt(NV))
        for i,q in enumerate(L):
            x=-700+q*280;e=back((t0-.35-q*.28)/.3)
            if e>0:hh=(120 if r==0 else (150,70,170,110)[i])*e;c.drawPath(tube([(x,106),(x,106-hh)],[17,9]),pt('5FB6D6'));[c.drawCircle(x+d*20,106-hh+abs(d)*9,16*min(1,e),pt('9ED6EA')) for d in(-1,0,1)]
        c.restore()
@shot(v(96)-.2)
def path2(c,t,T):
    a=v(97)-.1;cam=60*t;basin(c,t,cam);pool(c,1500-cam*.8,760,190,t);mud(c,560-cam*.8,770,170,t);steam(c,1500-cam*.8,740,t,8,120,330,.36);steam(c,560-cam*.8,740,t+3,6,90,260,.3);boards(c,935);ex(c,('pa',1),t,260,g=938,s=1.12,w=(0,900,-.8,6.2),cam=0);label(c,'ACTIVE SYSTEM',560,170,t-.6 if T<a else -1,84);label(c,'STAY ON THE BOARDWALK',620,170,T-a-.3,84,bg=YE)
@shot(v(98)-.2)
def hidden(c,t,T):
    k=sm((T-wd(98,'how much')+.3)/2.4);c.save();c.translate(0,-640*k);sky(c,NS);rect(c,-20,560,W+40,3000,'B9A48E');rect(c,-20,560,W+40,40,'E9E1CF');[pine(c,i*88-20,566,.9,'4A7358',t) for i in range(23)];g=np.random.default_rng(8);[rect(c,-20,760+i*180,W+40,60,('AD9782','A28B77')[i%2]) for i in range(8)];c.drawPath(smooth([(-60,1540),(500,1490),(1000,1520),(1500,1480),(1980,1540),(1980,2100),(-60,2100)],70),pt('FF7A3A'))
    N_=[[(960,1500),(900,1300),(1040,1120),(930,900),(960,600)],[(900,1300),(640,1180),(420,1240),(260,1100)],[(1040,1120),(1300,1040),(1520,1130),(1700,960)],[(640,1180),(560,980),(640,820)],[(1300,1040),(1380,860),(1290,740)],[(420,1240),(330,1420)],[(1520,1130),(1580,1360),(1480,1500)]]
    for q in N_:Q_=spline(q,50);c.drawPath(tube(Q_,21),pt('5E4A48'));c.drawPath(tube(Q_,14),pt('5FB6D6'));[c.drawCircle(*map(float,Q_[int(((t*.2+i/8)%1)*49)]),6,pt('F2FBFF',.9)) for i in range(8)]
    [c.drawPath(ell(x,y,a_,a_*.5),pt('5E4A48')) or c.drawPath(ell(x,y,a_-9,a_*.5-9),pt('5FB6D6')) for x,y,a_ in((640,820,110),(1290,740,90),(260,1100,120),(1700,960,110))];mud(c,960,585,260,t);c.restore();label(c,'WHAT YOU SEE',420,250,t-.7 if k<.1 else -1,84);label(c,'WHAT YOU DON’T SEE',960,170,T-wd(98,'how much')-1.,92,bg=YE);k>.3 and tag(c,'ILLUSTRATION',y=1010)
# ================================================================ 1 Bumpass Hell
card(ve(98)+1.,num=1,name='BUMPASS HELL',sp='Lassen Volcanic National Park, California',credit='Don Graham · CC BY-SA 2.0')
LS=[(0,'6FA2CE'),(170,'94BEDC'),(330,'BED9E2'),(480,'EADFC4')]
def bump(c,t,cam=0.,y=660,S=None,st=True):
    sky(c,S or LS);clouds(c,t,cam=cam,n=3,y0=40);ridge(c,cam,.06,620,420,5,'8E93AA','F6FAFF');x=np.arange(-40,1961,24.);q=x+cam*.25;Y=y-120-60*np.sin(q*.0031)-22*np.sin(q*.009);c.drawPath(poly(np.concatenate([np.stack([x,Y],1),[[1960,1400],[-40,1400]]])),pt('D9BE92'));Y=y-34-44*np.sin(q*.004+2)-14*np.sin(q*.011);P_=poly(np.concatenate([np.stack([x,Y],1),[[1960,1400],[-40,1400]]]));fill(c,P_,'E9D9B8',0,0,extra=lambda c:[c.drawPath(ell((i*340-cam*.4)%2400-200,y+30+(i%3)*30,150,30),pt(('E2A56A','F2E9D6','D98F5E')[i%3],.8)) for i in range(8)]);[pine(c,(i*150-cam*.25)%2300-160,y-126-60*sin(((i*150-cam*.25)%2300-160+cam*.25)*.0031),.8,'4A7358',t) for i in range(8)]
    rect(c,-900,y+60,3800,1300,'EFE3CA');st and [steam(c,(q_-cam*.7)%2500-250,yy,t+i*2,8,40,380,.36,.9,i,60) for i,(q_,yy) in enumerate(((420,y+90),(1130,y+50),(1720,y+110)))]
@shot(v(99)-.2)
def bh1(c,t,T):
    cam=50*t;bump(c,t,cam);mud(c,900-cam,880,150,t);pool(c,1600-cam,870,190,t,'9CC9C6','C9B79A');boards(c,985);ex(c,('b1',1),t,260,g=988,s=1.05,w=(0,840,-.8,6.));label(c,'LASSEN VOLCANIC NATIONAL PARK',780,140,T-wd(99,'Lassen')+.2,66)
@shot(v(100)-.2)
def bh2(c,t,T):
    a=wd(100,'steam vents')-.2;b=wd(100,'boiling')-.2;d=wd(100,'mudpots')-.1;bump(c,t,300,st=False);label(c,'BUMPASS HELL',760,150,t-.3 if T<a else -1,116,bg=YE);c.drawPath(ell(360,860,70,20),pt('5B4A44'));steam(c,360,850,t,12,26,560,.5,1.1,2,90);pool(c,960,850,230,t,'9CC9C6','C9B79A');steam(c,960,820,t,5,120,200,.25,.7,5);mud(c,1560,870,200,t);[label(c,s,x,y,T-q,76,bg=h) for s,x,y,q,h in(('STEAM VENTS',360,1000,a,'FFFFFF'),('BOILING POOLS',960,1000,b,CY),('MUDPOTS',1560,1000,d,YE))]
@shot(v(101)-.2)
def cycle(c,t,T):
    b=v(102)-.1;d=v(103)-.1;s=wd(101,'and snow')-.1;sky(c,[(0,'7F95B4'),(120,'9FB1C8'),(230,'C4CFD8')]);[cloud(c,x+14*t,170,190,'E9EEF6',1,i) for i,x in enumerate((180,560,1000,1420))];x=np.arange(-40,1961,20.);G=lambda q:430-90*np.sin(q*.0022+.2)-20*np.sin(q*.008);c.drawPath(poly(np.concatenate([np.stack([x,G(x)],1),[[1960,1300],[-40,1300]]])),pt('EFE3CA'));c.drawPath(poly(np.concatenate([np.stack([x,G(x)+40],1),[[1960,1300],[-40,1300]]])),pt('B9A48E'));[c.drawPath(poly(np.stack([x,G(x)+150+i*120],1),False),ln('A28B77',26)) for i in range(4)]
    for i in range(34):
        u=(t*.75+i*.137)%1;px=(i*173)%1900+10;y0=200;y1=float(G(px));y=lerp(y0,y1,u)
        if px<960:drop(c,px,y,8,'5FA9D8')
        else:c.drawCircle(px+10*sin(t*2+i),lerp(y0,y1,(t*.35+i*.137)%1),8,pt('FFFFFF'))
    hot=pv(T,b,.8);c.drawPath(smooth([(-60,1010),(500,960),(1000,985),(1500,950),(1980,1010),(1980,1300),(-60,1300)],70),pt(mixc('8E6E62','E2573A',hot)));c.drawPath(smooth([(-60,1050),(500,1006),(1000,1026),(1500,996),(1980,1050),(1980,1300),(-60,1300)],70),pt(mixc('9A7A6C','FF9A4A',hot)))
    for i,q in enumerate(([(260,400),(330,600),(420,760),(640,900)],[(1640,420),(1560,600),(1400,780),(1180,900)],[(760,360),(780,560),(700,740),(840,900)],)):
        Q_=spline(q,60);m=max(2,int(60*sm((t-.5-.2*i)/1.8)));c.drawPath(tube(Q_[:m],13),pt('6B564E'));c.drawPath(tube(Q_[:m],8),pt('5FB6D6'));m>40 and [drop(c,*map(float,Q_[int(((t*.3+j/5)%1)*59)]),7,'DFF6FF') for j in range(5)]
    w_=pv(T,v(101)+1.6,1.);w_>0 and (c.drawPath(ell(930,905,360*w_,44*w_),pt('6B564E')),c.drawPath(ell(930,905,346*w_,34*w_),pt(mixc('5FB6D6','9ED6EA',hot))));hot>0 and [c.drawCircle(640+i*52,930-60*((t*.7+i*.31)%1),7,pt('FFFFFF',.9*hot)) for i in range(12)]
    up=pv(T,d,1.2)
    if up>0:
        for q in([(1010,880),(1060,700),(1000,540),(1050,340)],[(1060,700),(1190,600),(1250,360)]):Q_=spline(q,50);m=max(2,int(50*up));c.drawPath(tube(Q_[:m],15),pt('6B564E'));[c.drawCircle(*map(float,Q_[min(m-1,int(((t*.5+j/8)%1)*49))]),9,pt('FFFFFF',.85)) for j in range(8)]
        up>.9 and [steam(c,q,G(q),t,7,18,230,.5,.7,int(q)) for q in(1050,1250)]
    label(c,'RAIN + SNOW',420,130,T-v(101)-.1 if T<b else -1,84);label(c,'HOT ROCK',420,985,T-b-.2,84,bg=YE);label(c,'STEAM RISES',620,130,T-d-.2,84,bg=YE);tag(c,'ILLUSTRATION',x=1640,y=1040)
@shot(v(104)-.2)
def roar(c,t,T):
    a=wd(104,'even when')-.1;sh_=5*sin(t*47)*(1-.0);bump(c,t,700,st=False);c.save();c.translate(0,0);c.drawPath(ell(1160,850,64,20),pt('4A3B38'));[steam(c,1160,845,t*2.4,16,14,700,.55,1.3,3,120),steam(c,1160,845,t*3,10,8,420,.6,.7,4,50)];[echo(c,1160,800,((t-.3-.5*j)%2.5)/2.,820,'FF7A3A',15,2) for j in range(3)];c.restore();boards(c,985);ex(c,('ro',1),t,420,g=988,s=1.15,pose=P(arm=(None,(.7,.1,(30,-90)),(.8,.35,(16,-158))),arm2=(None,(.7,.1,(30,-90)),(.8,.35,(30,-160))),lean=(.05,(.7,.4,-.12)),smile=-.3,bl=(1.4,3.)))
    label(c,'ROOOAR!',760+sh_,250,T-wd(104,'roaring'),130,bg='FF7A3A',h='FFFFFF');k=sm((T-a)/.4);k>0 and c.drawPath(ell(1160,850,120*k,54*k),ln('FF5B4D',9));label(c,'SMALL OPENING',1430,930,T-a-.2,64)
@shot(v(105)-.2)
def boiler(c,t,T):
    b=v(106)-.1;k=sm((T-wd(105,'measured'))/2.);bump(c,t,1100,st=False);c.drawPath(ell(700,860,150,42),pt('4A3B38'));steam(c,700,850,t*1.8,18,60,720,.55,1.6,3,130);x,y=1500,800;h=560;c.drawPath(tube([[x,y-h],[x,y]],50),pt(NV));c.drawCircle(x,y+30,84,pt(NV));c.drawPath(tube([[x,y-h],[x,y]],38),pt('FFFFFF'));c.drawCircle(x,y+30,68,pt('FF4B3E'));T_=lerp(20,161,k);c.drawPath(tube([[x,y-h*T_/180],[x,y+10]],24),pt('FF4B3E'))
    for q in(0,50,100,150):yy=y-h*q/180;rect(c,x+56,yy-3,30,6,NV);text(c,str(q),x+100,yy+15,44,NV,al='l')
    yb=y-h*100/180;c.drawPath(tube([(x-66,yb),(x-90,yb)],5),pt('3E7FA8'));rr(c,x-376,yb-52,284,104,20,pt('FFFFFF'));text(c,'WATER BOILS',x-234,yb-4,50,NV);text(c,'(AT SEA LEVEL)',x-234,yb+38,40,NV)
    label(c,'BIG BOILER',700,980,t-.3,84);q=T-wd(105,'one hundred')
    if q>0:e=back(q/.35);c.save();c.translate(760,240);c.scale(e,e);rr(c,-330,-125,660,250,36,pt(NV));text(c,f'{int(round(T_))}°C',0,26,170,YE);text(c,'STEAM, HIGHEST MEASURED' if T_>160 else '',0,92,50,'FFFFFF');c.restore()
@shot(v(106)-.2)
def notall(c,t,T):
    bump(c,t,1500,st=False);pool(c,470,850,240,t,'9CC9C6','C9B79A');pool(c,1330,880,280,t,'8FBFD0','D6A878');steam(c,470,820,t,5,120,200,.25,.7,5);steam(c,1330,850,t,5,140,220,.25,.8,6);[(label(c,'161°C',x,560,T-q,100),c.drawPath(tube([(x-150,560),(x-150+300*sm((T-q-.5)/.35),560)],7),pt('FF4B3E')) if T>q+.5 else 0) for x,q in((470,wd(106,'not the')-.1),(1330,wd(106,'not the')+.4))];label(c,'THAT WAS THE STEAM, NOT EVERY POOL',800,150,t-.5,66,bg=YE)
@shot(v(107)-.2)
def warn(c,t,T):
    a=wd(107,'and that')-.1;bump(c,t,1900);pool(c,1500,900,220,t,'B9C98A','C9B79A');steam(c,1500,870,t,9,150,420,.45,1.,7,40,'E9EFC0');X=(560,1090)
    for i,(x,q,L) in enumerate(((430,wd(107,'can be unstable')-.2,['UNSTABLE','GROUND']),(1000,a+.6,['ACIDIC WATER','AND GASES']))):
        k=back((T-q)/.4)
        if k>0:
            c.save();c.translate(x,470);c.scale(k,k);[rect(c,-10,150,20,400,'7B5B40')];c.drawPath(poly([(0,-190),(230,170),(-230,170)]),ln(NV,34));c.drawPath(poly([(0,-190),(230,170),(-230,170)]),pt(YE))
            if i==0:c.drawPath(tube([(-120,90),(-30,90)],9),pt(NV));c.drawPath(tube([(40,90),(124,90)],9),pt(NV));c.drawPath(poly([(-30,90),(-6,130),(10,100),(24,134),(40,90)]),pt(NV));arrow(c,(4,-60),(4,64),NV,1,12)
            else:[drop(c,q_*60,40+10*abs(q_),22,NV) for q_ in(-1,0,1)];[c.drawPath(poly(spline([(-90,110+j*28),(-30,98+j*28),(30,122+j*28),(90,110+j*28)],20),False),ln(NV,9)) for j in(0,1)]
            c.restore();label(c,' '.join(L),x,800,T-q-.2,58)
@shot(v(108)-.2)
def trails(c,t,T):bump(c,t,2300+90*t);mud(c,(1200-90*t),880,150,t);boards(c,985);ex(c,('tr',1),t,430,g=988,s=1.15,w=(0,520,-.8,3.5),cam=30*t,pose=P(arm2=None,bl=(1.,)));sign(c,1350-60*t,600,['STAY ON','THE TRAIL'],72,'8A5A3A','FFF1D8',post=390);
@shot(v(109)-.2)
def crust(c,t,T):
    a=v(110)-.1;b=wd(110,'can conceal')-.1;d=v(111)-.1;k=sm((T-b)/1.3);bump(c,t,2700,st=k>0)
    if T<a:
        q=back(t/.45);c.save();c.translate(960,470);c.scale(q,q);[c.drawPath(poly([(sd*60,120),(sd*170,360),(sd*110,340),(sd*70,390),(-sd*10,150)]),pt('FF5B4D')) for sd in(-1,1)];c.drawPath(poly([((230 if j%2 else 205)*cos(j*pi/18),(230 if j%2 else 205)*sin(j*pi/18)) for j in range(36)]),pt(YE));c.drawCircle(0,0,172,pt('FFFFFF'));text(c,'1',0,96,270,NV);c.restore();[spark(c,960+s_*340,430,t-.4,h,R=150) for s_,h in((-1,CY),(1,'FF7A3A'))];label(c,'THE HIDDEN DANGER',960,930,t-.4,100,bg=YE);return
    rect(c,-20,720,W+40,500,'EFE3CA');x=np.arange(-40,1961,24.)
    if k>0:
        c.save();c.clipRect(skia.Rect.MakeLTRB(0,lerp(1090,752,k),1920,1100));c.drawPath(smooth([(180,790),(600,764),(1200,768),(1740,790),(1800,900),(1500,1040),(960,1070),(420,1040),(120,900)],110),pt('6B564E'));q=smooth([(210,806),(600,782),(1200,786),(1710,806),(1765,900),(1480,1022),(960,1050),(440,1022),(155,900)],110);c.drawPath(q,pt('A8958A'));c.save();c.clipPath(q);g=np.random.default_rng(3)
        for i in range(40):u=(t*g.uniform(.3,.5)+g.uniform())%1;c.drawCircle(g.uniform(180,1740)+8*sin(t*2+i),1050-270*u,g.uniform(8,24)*(.4+.6*u),pt('D3C4B8',.9))
        c.restore();c.restore();[c.drawPath(poly([(0,752),(1920,752)],False),ln('B9A48E',6))]
    [crack(c,q_,738,110,z,np.random.default_rng(int(q_)),'C9B28E',5) for q_,z in((500,.1),(900,3.),(1300,.2))];label(c,'LOOKS SOLID',960,560,T-a-.2 if k<.4 else -1,96);label(c,'THIN CRUST',330,640,T-b-.8,68);label(c,'BOILING ACIDIC WATER OR MUD',960,915,T-b-1.,72,bg=YE)
    rr(c,1290,560,560,40,8,pt('9A7B5C'));[rect(c,q_,600,20,130,'7B5B40') for q_ in(1330,1790)];ex(c,('cr',1),t,1690,g=562,s=.8,f=-1,shade=False,pose=P(lean=(.05,(3.,.6,.18)),gaze=(1,.8),head=(0.,(3.,.6,.2)),bl=(1.6,4.)));tag(c,'ILLUSTRATION')
@shot(v(111)-.2)
def uneasy(c,t,T):
    b=sin(t*1.5);bump(c,t,2900+10*t);x=np.arange(-40,1961,24.);c.drawPath(poly(np.concatenate([np.stack([x,770-(12+10*b)*np.exp(-((x-1280)/300)**2)],1),[[1960,1200],[-40,1200]]])),pt('EFE3CA'));c.drawPath(ell(1280,772-20*max(0,b)*.6,66,17),pt('5B4A44'));steam(c,1280,756,t,10,26,460,.36+.16*max(0,b),1.,3,60);boards(c,960);ex(c,('un',1),t,560,g=962,s=1.35,pose=P(lean=(.05,(1.6,.7,-.10)),smile=-.2,bl=(1.,2.9,4.1),gaze=(1,.3),arm=(None,(.4,.1,(30,-80)),(.5,.6,(52,-138)),(2.4,.5,(36,-40)))))
# ================================================================ ending
def icon(c,n,x,y,t,s=1.):
    """a small moving symbol for each place"""
    c.save();c.translate(x,y);c.scale(s,s);c.clipRect(skia.Rect.MakeXYWH(-148,-193,296,330))
    if n==10:rect(c,-150,-200,300,340,'39405E');[rect(c,-120+i*46,-200,14,340,'A9BAC2') for i in range(6)]
    if n==9:rect(c,-150,60,300,90,'8FA878');mill(c,0,80,.30,t)
    if n==8:rect(c,-150,-200,300,340,'6A4E6E');[stal(c,-120+i*48,-200,110+40*(i%3),19,'3A2C52') for i in range(6)];[stal(c,-100+i*66,140,70+30*(i%2),24,'3A2C52',True) for i in range(4)]
    if n==7:rect(c,-150,-200,300,340,'3E9458');c.drawPath(ell(0,20,112,130),pt('1B1430'));[c.drawPath(ell(0,20,112-26*i,130-30*i),ln('6B4E56',7)) for i in range(1,4)]
    if n==6:rect(c,-150,70,300,90,'D9BE8E');house(c,0,76,190,130,1,'A8835E',0,.04*sin(t),'BODIE',.4+.3*sin(t))
    if n==5:rect(c,-150,-40,300,200,'E2CBA0');c.drawPath(tube([(-130,120),(-20,60),(40+6*sin(t),20)],[17,13,10]),pt('B8976A'));stone(c,44+6*sin(t),24,.95,3)
    if n==4:rect(c,-150,-200,300,340,'2E8FB4');fortsea(c,0,0,.25,t)
    if n==3:rect(c,-150,-200,300,340,'B9B2A4');[c.drawPath(tube(spline([(-120,-120+i*58),(0,-136+i*58),(120,-116+i*58)],20),11),pt('241B33' if i<4 else '4FB3DE')) for i in range(5)]
    if n==2:rect(c,-150,70,300,90,'E9E1CF');jet(c,0,76,210,t,.75+.25*sin(t*2),17)
    if n==1:rect(c,-150,60,300,90,'EFE3CA');c.drawPath(ell(0,80,60,15),pt('5B4A44'));steam(c,0,76,t,9,12,230,.7,.6,3,30)
    c.restore()
H10=('9FB4D9','BFDDEB','D9C9F0','CDE8C2','F2E2B8','BFD9F5','9ED6EA','D8EDE4','BFE3F2','F7C9B8')
def tiles(c,t,k=None,hi=None,on=lambda n:1.):
    for i in range(10):
        n=10-i;x=260+350*(i%5);y=250+570*(i//5);q=.93*back((t-.12*i)/.4)
        if q>0:e=on(n);q*=1+.05*(e-1)*2 if hi else 1;c.save();c.translate(x,y);c.rotate(1.6*sin(t*2.4+i)*(e if hi else 0));c.scale(q,q);rr(c,-160,-205,320,430,30,pt('FFFFFF'));rr(c,-148,-193,296,330,24,pt(H10[i]));icon(c,n,0,0,t+i*.4);text(c,str(n),0,206,66,NV);hi and e<1 and rr(c,-160,-205,320,430,30,pt('2A3A80',.72*(1-e)));c.restore()
@shot(v(112)-.2)
def allten(c,t,T):
    stripes(c,'2A3A80','30428C',t);a=v(113)-.1;b=v(114)-.1;d=v(115)-.1;p=pv(T,a,.4)*(1-pv(T,b,.4));n_=pv(T,b,.4)*(1-pv(T,d,.4));on=lambda n:1-(p*(n not in(10,9,6,4)))-(n_*(n in(10,9,6,4)));tiles(c,t,hi=True,on=on);label(c,'WHICH ONE WOULD YOU NOT VISIT ALONE?',960,540,T-d,72,bg=YE)
@shot(v(116)-.2)
def tell(c,t,T):
    c.drawPaint(pt('1E9E8C'));[c.drawPath(poly([(j*190+t*30,-20),(j*190+80+t*30,-20),(j*190-420+t*30,1100),(j*190-500+t*30,1100)]),pt('2BB09D')) for j in range(-3,16)];k=back(t/.35)*(1+.018*sin(t*4.2));c.save();c.translate(1060,430+10*sin(t*2.6));c.scale(k,k);fill(c,smooth([(-520,-20),(-440,-190),(0,-215),(440,-190),(520,-20),(440,140),(-150,160),(-400,290),(-300,160),(-440,140)],120),'FFFFFF',10,.1);text(c,'YOUR PICK?',0,34,190,NV);c.restore();ex(c,('te',1),t,330,g=1010,s=1.5,pose=P(arm=(None,(.1,.1,(30,-60)),(.2,.4,(84,-140))),smile=1.,bl=(1.1,)))
    label(c,'TELL US IN THE COMMENTS',1100,870,t-.1,76,bg=YE)
@shot(v(117)-.2)
def outro(c,t,T):
    c.drawPaint(pt(NV));[c.drawPath(ell(960,540,w*(1+.02*sin(t*2)),w*.62),pt('22306E',a)) for w,a in((1250,.35),(950,.4),(650,.45))]
    [(c.save(),c.translate((i*271+40*sin(t*.5+i))%2000-40,(i*197+t*(34+9*(i%4)))%1240-80),c.rotate(20*sin(t*.8+i)+i*30),rr(c,-26,-34,52,68,7,pt((YE,CY,'FFFFFF')[i%3],.34)),c.restore()) for i in range(16)]
    a=wd(117,'join')-.2;k=back(t/.5);e=sm((T-a)/.8);c.save();c.translate(960,lerp(500,300,e));c.scale(k*lerp(1.7,1.1,e),k*lerp(1.7,1.1,e));land.logo(c,-20,-10,1,t);c.restore();s=back((T-a-.3)/.35)
    if s>0:c.save();c.translate(960,590+(6*sin(t*5)));c.scale(s,s);rr(c,-250,-62,500,124,62,pt('E0453A'));text(c,'SUBSCRIBE',0,29,84,'FFFFFF');c.restore()
    for i in(0,1):
        q=back((T-a-.8-.2*i)/.4)
        if q>0:x=480+960*i;c.save();c.translate(x,850);c.scale(q,q);rr(c,-300,-169,600,338,22,pt('22306E'));rr(c,-300,-169,600,338,22,ln((YE,CY)[i],9));c.drawPath(poly([(-34,-48),(56,0),(-34,48)]),pt('FFFFFF',.9));c.restore()
