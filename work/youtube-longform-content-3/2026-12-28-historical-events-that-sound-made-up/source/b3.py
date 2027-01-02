from h6 import *
import ending
from kit import burst
A=lambda i:v(i)-.1
# ================================================================ 3 molasses
card(ve(66)+.95,3)
MOL='5A2E1C';clamp01=lambda q:max(0.,min(1.,q))
def city19(c,t,s=.2,tank_=True):
    """the street at scale s (a person of 1.75 m is 380 s px; the tank of 15.2 m is 3298 s px)"""
    sky(c,[(0,'A9B8C6'),(420,'CFD6DA'),(760,'E6E2DA')]);clouds(c,t,6,90,n=3,h='E2E6EA');houses(c,-60,900,s,12 if s<.25 else 8,1);tank_ and tank(c,1150,900,s)
@shot(v(67)-.2)
def tankup(c,t,T):
    b=wd(67,'ruptured')-.1;u=T-b;city19(c,t,.2,u<=0)
    if u>0:
        k=sm(u/2.6);w=595;c.drawPath(smooth([(1150-520,905),(1150-500,420+300*k),(1150-200,300+420*k),(1150+200,310+410*k),(1150+500,420+300*k),(1150+520,905)],50),pt(MOL))
        for d in(-1,1):c.save();c.translate(1150+d*w,900);c.translate(0,150*k);c.rotate(d*(8*k));c.translate(-(1150+d*w)-0,-900);c.clipRect(skia.Rect.MakeLTRB(1150 if d>0 else 0,0,1920 if d>0 else 1150,905));c.translate(d*60*sm(u/.8),0);tank(c,1150,900,.2);c.restore()
    rect(c,-20,900,1960,300,'8A8580')
    if u>0:q=sm((u-.1)/2.4);c.drawPath(smooth([(1150-360-900*q,1000),(1150-300-840*q,910),(1150-200-500*q,850),(1150,820+30*q),(1150+200+400*q,850),(1150+300+620*q,910),(1150+360+640*q,1000),(1150,1050)],70),pt(MOL));c.drawPath(poly(spline([(1150-160-460*q,872),(1150,846+24*q),(1150+160+360*q,874)],20),False),ln('8A4E30',9))
    label(c,'BOSTON · JANUARY 15, 1919',800,110,t-.2 if u<0 else -1,68);label(c,'THE TANK BREAKS',800,110,u,76,bg=YE);label(c,'OUR OWN RECONSTRUCTION',1600,1010,u-.3,38)
@shot(v(68)-.2)
def howbig(c,t,T):
    b=wd(68,'and held')-.1;dots(c,'35506E','3D5A7A',t);rect(c,-20,900,1960,300,'2A405A');tank(c,1150,900,.2);label(c,'DIAGRAM: BEFORE THE RUPTURE',800,110,9,64);[pp(c,'sm%d'%i,t,470+i*64,904,.2,q,1 if i else -1,shade=False) for i,q in enumerate((WRK,W2))];y0=900;k=sm((T-wd(68,'fifteen'))/.9);X=500-20
    if k>0:c.drawLine(740,y0,740,y0-660*k,ln(RD,10));[c.drawLine(715,z,765,z,ln(RD,10)) for z in(y0,y0-660*k)];label(c,'ABOUT 15 METERS',360,430,T-wd(68,'fifteen')-.5,66,bg=YE)
    label(c,'8.7 MILLION LITERS',1150,560,T-b,74);label(c,'OF MOLASSES',1150,670,T-wd(68,'of molasses')+.1,74,bg=YE)
    label(c,'PEOPLE',502,965,t-.7,42)
@shot(v(69)-.2)
def rush(c,t,T):
    b=v(70)-.1;k=sm((t-.2)/3.6);city19(c,t,.3,False);rect(c,-20,900,1960,300,'8A8580');g=np.random.default_rng(3);[G(c,1150+a,900-0,1.,r) or (c.drawPath(poly([(-60,0),(60,-6),(66,-90),(-50,-84)]),pt('6E7686')),c.restore()) for a,r in((-330,-14),(-90,8),(150,-6),(360,16))]
    x0=1960-2240*k;X_=[(x0,1010),(x0+16,930),(x0+90,866+6*sin(t*2)),(x0+260,848),(2300,846),(2300,1180),(x0+150,1180),(x0+40,1090)];c.drawPath(smooth(X_,80),pt(MOL));c.drawPath(poly(spline([(x0+80,884),(max(x0+300,900),866+5*sin(t*2)),(2100,864)],20),False),ln('8A4E30',9))
    x1=x0;x0=2000;
    wa=T>b;ca=sm((T-b)/1.);[(G(c,q-70*sm((q+110-x1)/500)-60*ca,985-14*sm((q+110-x1)/300)-26*ca,1.35,(-4*sin(t*2.1+i)*sm((q+110-x1)/300)-9*ca)*(1 if i else -1)),cartw(c),c.restore()) for i,q in enumerate((760,330))];c.save();c.clipRect(skia.Rect.MakeXYWH(max(-20,x1+44),960,2200,300));c.drawPath(smooth([(x1+30,1000),(x1+110,968+4*sin(t*2)),(x1+400,962),(2300,960),(2300,1190),(x1+60,1190)],60),pt(mixc(MOL,'8A4E30',.12)));c.restore()
    label(c,'SWEET SYRUP FILLS THE STREETS',800,110,t-.2 if T<b else -1,64);label(c,'IT HITS BUILDINGS AND VEHICLES',800,110,T-b,64,bg=YE);label(c,'OUR OWN RECONSTRUCTION',1600,1010,t-.6,38)
def cartw(c):
    """an empty delivery wagon, 3.4 m long at s=.24"""
    rect(c,-92,-60,184,34,'D9B27A');rect(c,-92,-66,184,8,'A8804E');[(c.drawCircle(d*58,-20,24,ln('E8D2A8',7)),[c.drawLine(d*58,-20,d*58+22*cos(a),-20+22*sin(a),ln('E8D2A8',3)) for a in np.linspace(0,2*pi,9)[:-1]]) for d in(-1,1)];c.drawLine(92,-48,150,-26,ln('A8804E',6))
@shot(v(71)-.2)
def victims(c,t,T):
    c.drawPaint(pt('23283A'));glow(c,960,620,700,'4A5470',.5);label(c,'21 PEOPLE DIED',960,480,T-wd(71,'Twenty')+.05,110);label(c,'ABOUT 150 WERE INJURED',960,650,T-wd(71,'about a hundred')+.1,70);[(rect(c,x-13,800,26,90,'F4EBD6'),fire(c,x,802,.26,t+x)) for x in(860,960,1060)]
def wreck(c,t,lv=1.):
    sky(c,[(0,'A9B8C6'),(420,'CFD6DA'),(760,'E6E2DA')]);houses(c,-80,760,.3,5,1);houses(c,1100,760,.3,5,3);rect(c,-20,756,1960,400,'8A8580');lv>0 and c.drawPath(poly(spline([(-20,850),(400,836),(900,850),(1400,838),(1940,852)],30).tolist()+[(1940,1100),(-20,1100)]),pt(MOL,lv));[c.drawPath(tube([(x,870),(x+130,850-h)],[11,9],6),pt(k)) for x,h,k in((300,40,'8A5E3C'),(380,-10,'7A5236'),(1500,50,'8A5E3C'),(1570,0,'96683F'))]
@shot(v(72)-.2)
def helpers(c,t,T):
    wreck(c,t)
    for i,(q,x,w_) in enumerate(((POL,560,'Police'),(CAD,960,'naval'),(RCR,1360,'the Red'))):
        e=T-wd(72,w_);x0=x-900 if i<2 else x+800;pp(c,'he%d'%i,t,x0,1000,1.3,{**q,'mud':MOL,'wear':dict(dirt=lambda t:clamp01(.1+.12*t))},1 if i<2 else -1,w=(0,(900 if i<2 else 800)/1.3,.1+.4*i,2.2+.5*i),focus=.8,arm=((50,-40),(2.4+.5*i,.4,(104,-70))));label(c,('POLICE','NAVAL CADETS','RED CROSS')[i],x,470,min(e-.05,t-1.7-.5*i),56,bg=YE if i==1 else 'FFFFFF')
    label(c,'HELP ARRIVES',800,110,t-.2,80)
@shot(v(73)-.2)
def sticky(c,t,T):
    b=wd(74,'used water')-.2;B=b-T+t;k=sm((T-b)/3.);wreck(c,t,1-.75*k)
    if T<b:[pp(c,'wk%d'%i,t,x,1010,1.36,{**q,'mud':MOL,'wear':dict(dirt=lambda t:clamp01(.55+.09*t))},f,focus=.7,sad=.3,lean=((.05,(.6+i*.3,.5,.22),(1.5+i*.3,.5,.05),(2.6+i*.3,.5,.22))),arm=((90,-26),(1.5+i*.3,.5,(72,-44)),(2.6+i*.3,.5,(94,-22))),hold=shovel) for i,(x,q,f) in enumerate(((560,WRK,1),(1300,cl('5A6A7A','33383E','4A3226','E9B592',hk='cap',hat='3A3E4A'),-1)))];[c.drawPath(poly([(x0+dx-w,y+q),(x0+dx+w,y-q),(x0+dx+w+4,y+15-q),(x0+dx-w+4,y+15+q)]),pt(h)) for x0 in(850,1010) for dx,y,w,q,h in((0,930,66,8,'9A6A42'),(14,908,50,-14,'7F5434'),(-6,890,38,10,'B07C4E'))];label(c,'THE SYRUP MAKES CLEARING HARD',800,110,t-.2,62)
    else:
        u=T-b;pp(c,'ho',u,420,1010,1.4,{**WRK,'mud':MOL,'wear':dict(dirt=.95)},1,focus=.8,hold=hose,arm=((96,-60),));label(c,'WATER FROM THE HARBOR HELPS',800,110,u,64,bg=YE)
def shovel(c,h1,h2):a=np.array(h1,float);c.drawPath(tube([(a[0]-54,a[1]-60),(a[0]+60,a[1]+70)],[5,5],4),pt('A8703E'));c.drawPath(poly([(a[0]+48,a[1]+76),(a[0]+76,a[1]+52),(a[0]+104,a[1]+104),(a[0]+84,a[1]+120)]),pt('8E99A8'))
def hose(c,h1,h2):a=np.array(h1,float);c.drawPath(tube([(a[0]-120,a[1]+190),(a[0]-60,a[1]+60),(a[0],a[1]+4),(a[0]+30,a[1]-4)],[9,9,9,8],16),pt('7A4A3A'));c.drawPath(tube([(a[0]+20,a[1]-2),(a[0]+52,a[1]-10)],[10,7],4),pt('C9973E'));[c.drawPath(poly(spline([(a[0]+52,a[1]-10),(a[0]+250,a[1]-56+i*7),(a[0]+430,a[1]+20+i*9),(a[0]+520,a[1]+168+i*8)],24),False),ln('9FDCF2',7,.8)) for i in(-1,0,1)];[c.drawPath(ell(a[0]+520+i*26,a[1]+176,16,6),pt('BFE8F6')) for i in(-2,-1,0,1,2)]
@shot(v(75)-.2)
def walls(c,t,T):
    dots(c,'4A5A70','536479',t);b=wd(75,'too thin')-.1;B=b-T+t
    for i,(x,w,s,k) in enumerate(((530,14,'WHAT THEY BUILT','E0453A'),(1330,46,'WHAT IT NEEDED','3DBE74'))):
        e=back((t-.3-.5*i)/.35)
        if e<=0:continue
        G(c,x,600,e);rr(c,-320,-290,640,580,20,pt('F4EBD6'));rr(c,-306,-276,612,552,14,pt('DCE6EC'));q=8*sin(t*3) if i==0 else 0;rect(c,-306,-160,306+q,436,MOL);[arrow(c,(-200,-60+j*110),(-60,-60+j*110),'E8C27A',1,12) for j in range(3)];rect(c,0+q,-250,w,526,'6E7686');c.restore();label(c,s,x,960,t-.6-.5*i,50,bg=k if 0 else 'FFFFFF')
    label(c,'THE STEEL WALLS, CUT OPEN',800,110,t-.2 if T<b else -1,64);label(c,'TOO THIN FOR THE LOAD',800,110,T-b,72,bg=YE);label(c,'NOT TO SCALE',930,1030,t-1.,38)
@shot(v(76)-.2)
def court3(c,t,T):
    b=v(77)-.1;court(c,t);judge(c,t);pp(c,'at',t,380,1010,1.45,TEL[0],1,focus=.7,arm=((60,-50),(.8,.4,(108,-120)),(2.2,.4,(70,-80)),(3.4,.4,(108,-110)),(6.,.4,(60,-60)),(8.,.4,(100,-110)),(9.6,.4,(66,-70)),(11.,.4,(108,-118)),(12.6,.4,(72,-80)),(13.8,.4,(104,-112))));u=T-b
    pcard(c,835,600,.94,T-b,[('AUDITOR, 1925',62),None,('The cause:',56),('the owners’',60),('negligence',74,'A8432E','FFE38A','negligence',wd(77,'negligence')-b)],back(u/.35),-1.5+1.3*sin(u*1.7),head='FINDING');label(c,'THE COURT LOOKS INTO IT',800,110,t-.2 if T<b else -1,70);label(c,'THE OWNERS ARE RESPONSIBLE',800,110,T-wd(77,'found the')+.1,66,bg=YE);label(c,'OUR OWN WORDS',830,950,u-.6,38)
# ================================================================ 2 pig war
card(ve(77)+.95,2)
def rifle(c,h1,h2):
    a=np.array(h1,float);b=np.array(h2,float);d=a-b;n=np.hypot(*d);d=d/n if n>14 else np.array([.8,.6]);q=np.array([-d[1],d[0]]);p=lambda u,w:tuple(a+d*u+q*w)
    c.drawPath(tube([p(-92,14),p(-60,6),p(-30,0),p(8,0)],[15,10,8,7]),pt('6E4630'));c.drawLine(*p(-34,-4),*p(104,-4),ln('3A3F4C',6))
@shot(v(78)-.2)
def pig1(c,t,T):
    b=wd(78,'shot a')-.1;d=wd(78,'that had')-.1
    if T<wd(78,'an American')-.1:c.save();m=SJM();sjmap(c,m,T);c.restore();x,y=m(-123.07,48.53);pulse(c,x,y,t);label(c,'SAN JUAN ISLAND',int(x),int(y+110),t-.5,56,bg=YE);label(c,'JUNE 1859',800,110,t-.2,80);label(c,'SIMPLIFIED MAP',1700,1010,t-.5,38)
    else:
        u=T-wd(78,'an American')+.1;B=b-T+u;garden(c,u);[plantp(c,300+i*150+20*(j%2),812+j*44,1.,1. if i in(3,4) and j<2 else 0) for j in range(3) for i in range(6)];pig(c,780,880,.8,u,1,0,eat=1.);pp(c,'cu',u,-160,1015,1.05,CUT,1,w=(0,480,.1,2.3),awe=(0.,(2.,.4,.9)),focus=(0.,(2.9,.3,1.)),arm=((46,-60),(B-.5,.4,(96,-82))),arm2=((30,-70),(B-.5,.4,(40,-128))),hold=rifle)
        T>b and c.drawPaint(pt('101830',.62*sm((T-b)/.5)))
        label(c,'LYMAN CUTLAR, SETTLER',800,110,u if T<b else -1,64);label(c,'HE SHOOTS THE PIG',800,110,T-b,74,bg=YE)
@shot(v(79)-.2)
def patch(c,t,T):
    b=v(80)-.1
    if T<b:garden(c,t+3);[plantp(c,300+i*150+20*(j%2),812+j*44,1.,1. if i in(3,4) and j<2 else 0) for j in range(3) for i in range(6)];c.drawPath(poly([(240,770),(1200,770),(1330,960),(120,960)]),ln_('FFCD40',12,(30,22),sm((t-.3)/.4)));label(c,'OUR LAND',720,650,t-.9,80);label(c,'SAYS THE HUDSON’S BAY COMPANY',800,110,t-.2,60,bg=YE)
    else:u=T-b;m=SJM();sjmap(c,m,T);x,y=m(-123.07,48.53);flag(c,x-600,y-120,1.2*back((T-wd(80,'Britain'))/.3+.001) if 1 else 1,t,'uk');flag(c,x+500,y-120,1.2*back((T-wd(80,'and the United'))/.3) if T>wd(80,'and the United') else .001,t);question(c,x,y+20,190,(u-1.6)/.35);label(c,'TWO COUNTRIES, ONE ISLAND',800,110,u,66)
@shot(v(81)-.2)
def treaty(c,t,T):
    b=wd(81,'depending')-.1;m=SJM();sjmap(c,m,T)
    if T<b:pcard(c,960,600,.96,t-.2,[('The border runs',60),('through',60),('“the channel”',72,'A8432E','FFE38A','“the channel”',1.6),None,('Which one?',66)],back((t-.1)/.35),-1.5+1.3*sin(t*1.7),head='THE TREATY');label(c,'THE TREATY IN SHORT, OUR WORDS',960,955,t-.6,40)
    else:dashp(c,[m(*q) for q in HARO],(T-b)/1.1,'E0453A',13);dashp(c,[m(*q) for q in ROS],(T-b-1.1)/1.1,'2F4F8E',13);label(c,'HERE?',*[int(q) for q in (m(-123.24,48.61)[0]-120,m(0,48.61)[1])],T-b-.4,60);label(c,'OR HERE?',int(m(-122.755,48.58)[0]+170),int(m(0,48.58)[1]),T-b-1.5,60);x,y=m(-123.07,48.53);label(c,'SAN JUAN',int(x),int(y),t-.2,46,bg=YE)
    label(c,'ONE TREATY, TWO POSSIBLE BORDERS',800,110,t-.2,58)
def office(c,t):room(c,t,'6E5E4A','786850','4A3A30',850,170);window_(c,820,220,260,320,lambda c:(rect(c,800,200,300,360,'BFE0EE'),wavy_(c)));rect(c,1540,330,300,190,'E9D6A4');rect(c,1530,322,320,14,'7A5A3E');text(c,'HUDSON’S BAY',1690,425,50,'5A4030');text(c,'COMPANY',1690,485,50,'5A4030')
def wavy_(c):c.drawPath(poly([(800,470),(900,440),(1010,466),(1100,446),(1100,560),(800,560)]),pt('6E9E6A'))
@shot(v(82)-.2)
def offer(c,t,T):
    b=v(83)-.1;B=b-T+t;office(c,t);pp(c,'gr',t,1420,1010,1.44,GRI,-1,shade=False,focus=(.4,(B,.4,1.)),arm=((60,-50),(B,.4,(112,-130)),(B+1.4,.4,(70,-80))));desk_(c,1150,1780,850,'6E4630',1100);pp(c,'cu2',t,-200,1015,1.44,CUT,1,w=(0,1080/1.44,.1,2.6),hold=coins if t>2.8 else None,smile=.5,awe=(0.,(B+.4,.4,.8)),arm=((50,-40),(2.6,.4,(110,-80)),(B+.6,.4,(60,-60))));label(c,'CHARLES GRIFFIN, COMPANY MANAGER',800,110,t-.2 if T<wd(82,'and offered') else -1,58);label(c,'CUTLAR OFFERS TO PAY',800,110,T-wd(82,'and offered') if T<b else -1,68,bg=YE);label(c,'GRIFFIN: YOU CAN’T LIVE HERE',800,110,T-b,60);recon(c,t-.8,480,235)
def coins(c,h1,h2):a=np.array(h1,float);[c.drawCircle(a[0]+8+q*9,a[1]-14-6*(q%2),8,pt('FFCD40')) for q in range(3)]
@shot(v(84)-.2)
def threat(c,t,T):
    b=v(85)-.1;B=b-T+t;garden(c,t);[plantp(c,300+i*150+20*(j%2),812+j*44,1.,1. if i in(3,4) and j<2 else 0) for j in range(3) for i in range(6)]
    if T<b:
        [pp(c,'of%d'%i,t,2100+i*150,1030+5*i,1.02,(ADM,GRI,LON[0],PEA)[i],-1,w=(0,(1200-10*i)/1.02,.1+.1*i,3.4+.1*i),focus=.9,arm=((50,-50),(3.4+.1*i,.3,(104,-120) if i==0 else (70,-60)))) for i in range(4)];pp(c,'cu4',t,520,1030,1.05,CUT,1,awe=(0.,(1.2,.4,.6)),focus=(0.,(4.4,.4,.8)),arm=((50,-50),(4.6,.4,(90,-90))));label(c,'FOUR OFFICIALS COME TO THE FARM',800,110,t-.2 if T<wd(84,'threatened') else -1,58);label(c,'PAY $100, OR BE ARRESTED',800,110,T-wd(84,'threatened'),64,bg=YE);recon(c,t-.8,330,235)
    else:
        u=T-b;[pp(c,'am%d'%i,u,360+i*250,1030+6*(i%2),1.02,(CUT,W1,FAR[1])[i],(1,1,-1)[i],focus=.6,arm=((50,-50),(.4+.2*i,.4,(90,-140)))) for i in range(3)];label(c,'THEY ASK FOR SOLDIERS',800,110,u,74,bg=YE)
def bay(c,t):sky(c,[(0,'8FCFE6'),(420,'E6F1EC')]);clouds(c,t,8,110,n=3);wavy(c,470,'8AB0A6',22,.004,.4);rect(c,-20,520,1960,260,'4F96B8');[c.drawPath(poly(spline([(x+20*sin(t+x),y),(x+60+20*sin(t+x),y-9),(x+120+20*sin(t+x),y)],8),False),ln('8FC7DE',5)) for x in range(0,1900,230) for y in(590,660,730)];wavy(c,770,'E0C68E',12,.004,.8);rect(c,-20,860,1960,300,'9AC07A')
def warship(c,x,y,s,t,k='uk'):
    G(c,x,y+4*sin(t*1.6),s);fill(c,poly([(-330,-60),(340,-60),(290,30),(-300,30)]),'2E3444',10,.2);rect(c,-326,-46,650,16,'F4F1E8');[rect(c,-270+i*76,-44,20,13,'2A2436') for i in range(8)];[(rect(c,q-5,-420,10,364,'7A5A3E'),[fill(c,poly([(q-w,yy),(q+w,yy),(q+w*1.08,yy+90),(q-w*1.08,yy+90)]),'F4EFE0',6,.12) for w,yy in((62,-400),(84,-296),(104,-190))]) for q in(-190,20,220)];flag(c,-350,-150,.5,t,k);c.restore()
def soldiers(c,t,key,n,x0,dx,g,s,f,cols,**p):[pp(c,f'{key}{i}',t,x0+i*dx,g+(i%2)*10,s,cols[i%len(cols)],f,focus=.6,**p) for i in range(n)]
@shot(v(86)-.2)
def pickett(c,t,T):
    b=wd(86,'and British')-.1;B=b-T+t;bay(c,t);k=sm((T-b)/2.2);k>0 and [warship(c,lerp(2200+i*400,(1430,1760)[i],k),(590,628)[i],(.34,.42)[i],t) for i in range(2)];soldiers(c,t,'us',5,-900,170,1000,1.02,1,(USA,USB),w=(0,1050/1.02,.1,3.8));flag(c,1020,560,1.5,t);label(c,'CAPTAIN PICKETT LANDS',800,110,t-.2 if T<wd(86,'with sixty') else -1,68);label(c,'WITH 64 SOLDIERS',800,110,T-wd(86,'with sixty') if T<b else -1,74,bg=YE);label(c,'BRITISH WARSHIPS COME CLOSE',800,110,T-b,64)
@shot(v(87)-.2)
def baynes(c,t,T):
    sky(c,[(0,'8FCFE6'),(420,'E6F1EC')]);clouds(c,t,8,130,n=3);rect(c,-20,560,1960,130,'4F96B8');wavy(c,580,'6E9E6A',18,.004,.6);rect(c,-20,680,1960,16,'E8C27A');[rect(c,i*150,690,16,110,'F4EFE0') for i in range(14)];rect(c,-20,796,1960,400,'A8784E');[c.drawLine(-20,840+i*52,1940,840+i*52,ln('8A5E3C',6)) for i in range(5)];rect(c,250,-20,40,830,'7A5A3E');B=wd(87,'refused')-T+t
    pp(c,'ba',t,680,1010,1.5,ADM,1,focus=(0.,(B,.3,1.)),head=(0.,(B+.1,.2,.07),(B+.4,.2,-.06),(B+.7,.2,.05),(B+1.,.3,0.)),arm=((60,-50),(B,.35,(116,-140)),(B+2.2,.4,(60,-70))));pp(c,'of',t,1300,1015,1.46,GBR,-1,curious=.5,arm=((50,-50),(.8,.4,(90,-90)),(B+.6,.4,(50,-50))));label(c,'ADMIRAL LAMBERT BAYNES',800,110,t-.2 if B-t>0 else -1,64);label(c,'NO WAR OVER A SMALL QUARREL',800,110,t-B,64,bg=YE);recon(c,t-.8,800,215)
@shot(v(88)-.2)
def hundreds(c,t,T):
    b=v(89)-.1;B=b-T+t
    if T<b:bay(c,t);[tent_(c,330+i*330,890,.62) for i in range(5)];flag(c,1010,470,1.7,t);[pp(c,f'hs{j}{i}',t,240+i*200+90*(j%2),930+j*52,.8+.06*j,(USA,USB)[(i+j)%2],1 if (i+j)%3 else -1,shade=False,focus=.4) for j in range(2) for i in range(8)];label(c,'END OF AUGUST: HUNDREDS OF SOLDIERS',800,110,t-.2,56)
    else:u=T-b;bay(c,u);warship(c,1330,690,1.,u);pp(c,'hb',u,560,1000,1.4,dict(ADM,hair='4A3226'),1,focus=.7,arm=((60,-50),(1.,.4,(50,-40))));label(c,'GEOFFREY HORNBY WAITS',800,110,u if T<wd(89,'rather than') else -1,68);label(c,'HE DOES NOT ATTACK',800,110,T-wd(89,'rather than'),76,bg=YE)
@shot(v(90)-.2)
def scott(c,t,T):
    b=v(91)-.1;d=wd(91,'while diplomats')-.1
    if T<b:office2(c,t);table(c,700,1220,800,1010);rr(c,800,772,320,18,3,pt('F2DFB4'));pp(c,'sc',t,560,1010,1.44,cl('2F4F8E','2F4F8E','D8D2CC','F0BFA0',mo='D8D2CC'),1,smile=.5,arm=((60,-50),(.8,.4,(112,-80)),(2.4,.4,(120,-60))));pp(c,'br',t,1370,1010,1.44,GBR,-1,smile=.5,arm=((60,-50),(1.8,.4,(110,-80))));label(c,'GENERAL WINFIELD SCOTT MAKES A DEAL',800,110,t-.2 if T<wd(90,'joint') else -1,56);label(c,'BOTH SIDES MAY STAY',800,110,T-wd(90,'joint'),74,bg=YE)
    else:
        u=T-b;m=SJM();m=Mp(-123.07,48.535,2700.,930,600);c.drawPaint(pt('3E8FB8'));m.land(c,spline([(-123.17,48.60),(-123.10,48.62),(-123.01,48.56),(-122.97,48.47),(-123.05,48.455),(-123.13,48.50),(-123.18,48.56)],80,True),'9AC07A',8)
        for (lo,la),k,s,h in(((-123.145,48.585),'uk','ENGLISH CAMP','F4F1E8'),((-123.02,48.47),'us','AMERICAN CAMP','F4EBD6')):x,y=m(lo,la);[tent_(c,x+40+i*90,y+20,.2,h) for i in(0,1)];flag(c,x-40,y-60,.6,t,k);label(c,s,int(x+60),int(y+76),u-.4,46)
        label(c,'TWO CAMPS ON ONE ISLAND',800,110,u if T<d else -1,66);label(c,'DIPLOMATS WORK ON THE BORDER',800,110,T-d,62,bg=YE);label(c,'SIMPLIFIED MAP',1700,1010,u-.5,38)
def office2(c,t):room(c,t,'5E6E7A','687884','4A3A30',850,170);flag(c,250,500,1.5,t);flag(c,1600,500,1.5,t,'uk')
@shot(v(92)-.2)
def settled(c,t,T):
    b=wd(92,'settled the')-.1;m=SJM();sjmap(c,m,T);x,y=m(-123.07,48.53);dashp(c,[m(*q) for q in HARO],(T-b)/1.4,'E0453A',15)
    T>b+1. and flag(c,x-20,y-140,1.2*back((T-wd(92,'United'))/.35) if T>wd(92,'United') else .001,t);label(c,'1872: THE GERMAN EMPEROR DECIDES',800,110,t-.2 if T<b else -1,58);label(c,'THE ISLAND GOES TO THE UNITED STATES',800,110,T-b,54,bg=YE);label(c,'BORDER',int(m(-123.24,48.61)[0]-150),int(m(0,48.61)[1]),T-b-1.,54);label(c,'SIMPLIFIED MAP',1700,1010,t-.5,38)
# ================================================================ 1 carrington
card(ve(92)+.95,1)
@shot(v(93)-.2)
def boston(c,t,T):
    b=wd(93,'found the')-.1;B=b-T+t;toff(c,t);pp(c,'t1',t,560,1010,1.46,TEL[0],1,shade=False,focus=.5,lean=(.05,(.6,.5,.14),(2.,.5,.04),(3.4,.5,.13)),curious=(0.,(B+.4,.4,1.)),awe=(0.,(B+2.,.4,.5)),head=(0.,(1.2,.4,.09),(2.6,.4,-.04),(4.,.4,.08),(5.2,.4,0.)),arm=((116,-50),(.8,.2,(110,-62)),(1.2,.2,(116,-50)),(1.8,.2,(108,-66)),(2.2,.2,(116,-50)),(3.,.2,(108,-66)),(3.4,.2,(116,-50)),(B+.4,.3,(80,-90)),(B+1.6,.3,(116,-50)),(B+3.2,.3,(70,-140))));table(c,640,1300,800,1010);tele(c,860,788,1.,t,1.,sm((T-b)/.4));k=sm((T-b)/.5);c.drawPath(poly([(1000+q*12,772+(13*sin(q*1.1+t*9)*k*sin(pi*q/23))) for q in range(24)]+[(1300,740),(1340,640),(1360,300),(1366,-10)],False),ln('8E99A8',5))
    label(c,'BOSTON · SEPTEMBER 2, 1859',800,110,t-.2 if T<b else -1,64);label(c,'THE LINE WON’T BEHAVE',800,110,T-b,72,bg=YE);recon(c,t-.8,1560,1010)
def scope(c):
    """the telescope throws the picture of the sun on a coated glass plate on a stand at its low end, so nobody looks into it"""
    [c.drawLine(930,680,930+q,1010,ln('5B3A2A',13)) for q in(-90,0,90)];G(c,930,650,1.,-31);c.drawLine(-190,30,-290,30,ln('5B3A2A',7));rr(c,-160,-26,330,52,10,pt('C9973E'));rr(c,160,-34,60,68,8,pt('A8782E'));rr(c,-200,-16,44,32,6,pt('5B3A2A'));rr(c,-300,-74,14,148,4,pt('BFE0E6'));c.drawPath(ell(-286,0,5,34),pt('FFD23F'));c.restore();c.drawLine(708,866,708,1006,ln('5B3A2A',11));c.drawLine(664,1008,752,1008,ln('5B3A2A',11))
@shot(v(94)-.2)
def carr(c,t,T):
    b=wd(94,'after astronomer')-.1;d=wd(94,'who observed')-.1
    if T<d:room(c,t,'3A3A5E','424268','3A2E30',850,170);window_(c,1130,200,420,460,lambda c:(rect(c,1100,180,480,500,'8FCFE6'),c.drawCircle(1370,380,64,pt('FFD23F'))));pp(c,'ca',t,526,1010,1.46,AST,1,curious=(.8,(1.2,.4,.3),(3.,.4,1.)),arm=(56,-42),arm2=None,lean=(.1,(.5,.6,.17),(2.2,.6,.09),(3.8,.6,.16)),head=(.16,(.6,.4,.26),(1.5,.4,.08),(2.6,.4,.24),(3.9,.4,.12)),gaze=(1,.5));scope(c);label(c,'SIMPLIFIED RECONSTRUCTION',1600,1010,9,38);label(c,'THE CARRINGTON STORM',800,110,t-.2 if T<b else -1,72,bg=YE);label(c,'NAMED AFTER RICHARD CARRINGTON',800,110,T-b,62)
    else:u=T-d;c.drawPaint(pt('17103A'));stars(c,u,80);sunb(c,820,600,320+7*sin(u*2.6),t,sm((u-.3)/.9)*(1+.1*sin(u*2.1)));[c.drawCircle(1080+((u*230+i*83)%620),430-((u*230+i*83)%620)*.62+30*sin(i*2.4),6+i%3*2,pt('FFB04A',.8*(1-((u*230+i*83)%620)/620))) for i in range(9) if u>1.1];label(c,'AN ERUPTION ON THE SUN',800,110,u,70,bg=YE)
@shot(v(95)-.2)
def induced(c,t,T):
    b=wd(95,'were inducing')-.1;sky(c,[(0,'101A44'),(420,'1E2E66'),(820,'2E3E7A')]);stars(c,t,60);aurora(c,t,.7*sm(t/1.),150,5);wavy(c,820,'1A2A40',18,.004,.4);P_=[160,640,1120,1600]
    for x in P_:rect(c,x-9,480,18,420,'5B4030');rect(c,x-60,510,120,12,'5B4030');[c.drawCircle(x+d*44,502,9,pt('BFE0EE')) for d in(-1,1)]
    W_=[]
    for a,z in zip([-320]+P_,P_+[2080]):q=[(lerp(a,z,i/16),502+46*sin(pi*i/16)) for i in range(17)];W_+=q;c.drawPath(poly(q,False),ln('C9D2DA',5))
    [c.drawPath(ell(960,760,520+i*230,200+i*90),ln('6BC0E0',6,.32+.12*sin(t*1.6-i))) for i in range(3)];k=sm((T-b)/.6)
    if k>0:
        for i in range(12):u=((t*.16+i/12)%1);p=W_[int(u*(len(W_)-1))];c.drawCircle(p[0],p[1],13,pt('FFCD40',k));glow(c,p[0],p[1],34,'FFCD40',.4*k)
    label(c,'EARTH’S MAGNETIC FIELD CHANGES',800,110,t-.2 if T<b else -1,62);label(c,'CURRENT STARTS TO FLOW IN THE WIRES',800,110,T-b,58,bg=YE);label(c,'OUR OWN DIAGRAM, NOT TO SCALE',960,1030,t-.6,38)
@shot(v(96)-.2)
def shocks(c,t,T):
    b=v(97)-.1;w=wd(96,'and some')-.1;B=w-T+t
    if T<b:toff(c,t,'4E5A6E','576478');pp(c,'t2',t,560,1010,1.46,TEL[1],1,shade=False,focus=.4,fear=(0.,(B+.8,.25,.8),(B+2.6,.5,.2)),lean=(.02,(B+.8,.25,-.14)),arm=((116,-50),(B+.75,.2,(56,-130))));table(c,640,1300,800,1010);tele(c,860,788,1.,t,0,.4);u=T-w-.7;u>0 and [burst(c,900,740,u-.0-q,'FFE08A') for q in(0.,1.1)];label(c,'OTHER LINES FAIL',800,110,t-.2 if T<w else -1,74);label(c,'SHOCKS AND SPARKS',800,110,T-w,76,bg=YE);recon(c,t-.8,1560,1010)
    else:
        u=T-b;m=Mp(-70.7,43.0,330.,930,590);c.drawPaint(pt('4FA3C7'));m.land(c,[(-76,46),(-76,40.6),(-71.6,40.9),(-70.7,41.5),(-70.0,41.7),(-70.1,42.05),(-70.6,41.95),(-71.0,42.3),(-70.85,42.55),(-70.62,42.65),(-70.82,42.85),(-70.7,43.07),(-70.55,43.3),(-70.2,43.6),(-69.8,43.75),(-69.0,44.0),(-68.2,44.3),(-67,44.6),(-67,46)],'E9D6A4',8);p=dashp(c,[m(-71.06,42.36),m(-71.0,42.85),m(-70.72,43.3),m(-70.26,43.66)],(u-.5)/1.,'8A4A2E',9);city(c,m,-71.06,42.36,'BOSTON',u-.1,-150,-10,56);city(c,m,-70.26,43.66,'PORTLAND, MAINE',u-.8,-300,-20,56);label(c,'TWO OPERATORS HAVE AN IDEA',800,110,u,66,bg=YE);label(c,'SIMPLIFIED MAP',1700,1010,u-.5,38)
def twoends(c,t,on,bat,msg=0.,T=0.):
    """both offices at once: batteries below the tables (bat 1 = connected), the wire between them"""
    for i,(x0,h) in enumerate(((0,'5E4E42'),(980,'46566A'))):
        c.save();c.clipRect(skia.Rect.MakeXYWH(x0,0,940,1080));rect(c,x0,0,940,850,h);[rect(c,x0+q*170,0,85,850,lt(h,.05)) for q in range(6)];rect(c,x0,850,940,260,'3A2E2A');f=1 if i==0 else -1;xp=250 if i==0 else 1670;xt=560 if i==0 else 1360;pp(c,'e%d'%i,t,xp,1010,1.3,TEL[i],f,shade=False,focus=.6,curious=.3,joy=(0.,(T,.5,1.)) if T else 0.,arm=((110,-40),));table(c,xt-190,xt+190,800,1010);tele(c,xt,788,.9,t+i*.4,on)
        c.restore()
    rect(c,940,0,40,1080,NV);y=560;c.drawPath(poly([(650,745),(700,600),(780,y),(1140,y),(1220,600),(1270,745)],False),ln('C9973E',8))
    for i,x in enumerate((640,1130)):
        X=x+60*(1-bat)*(1 if i==0 else 1);battery(c,x+70,1006,.8,3);k=bat
        if k>.5:c.drawPath(poly([(x+70,900),(x+70,860),((630 if i==0 else 1290),800)],False),ln('4A3A34',7))
        else:c.drawPath(poly([(x+70,900),(x+90,876),(x+130,880)],False),ln('4A3A34',7));cross_(c,x+70,960,34,(.5-k)*2.2)
    label(c,'BOSTON',250,490 if 0 else 470,9.,50);label(c,'PORTLAND',1650,470,9.,50)
@shot(v(98)-.2)
def unplug(c,t,T):
    b=wd(98,'and checked')-.1;d=v(99)-.1;bat=1-sm((T-wd(98,'disconnected')-.2)/.5);twoends(c,t,1. if T>d else 0.,bat,T=d-T+t);on=T>d
    if T>b:[(c.drawCircle(780+360*((t*.35+i/4)%1),560,14,pt('FFCD40' if on else 'FFFFFF',1. if on else .6))) for i in range(4 if on else 3)]
    label(c,'NO MORE BATTERIES',800,110,t-.6 if T<b else -1,72);label(c,'CAN YOU READ ME?',800,110,T-b if T<d else -1,72);label(c,'IT WORKS!',800,110,T-d,96,bg=YE);label(c,'OUR OWN DIAGRAM',800,205,t-.6,38)
@shot(v(100)-.2)
def twoh(c,t,T):
    b=wd(100,'they sent')-.1;sky(c,[(0,'101A44'),(420,'1E2E66'),(820,'2E3E7A')]);stars(c,t,60);aurora(c,t+4,.9,140,6);wavy(c,800,'1A2A40',20,.004,.4)
    for x,s in((270,'BOSTON'),(1650,'PORTLAND')):rect(c,x-130,620,260,250,'7A5648');c.drawPath(poly([(x-160,626),(x,520),(x+160,626)]),pt('4A3228'));rr(c,x-90,680,70,80,4,pt('FFE3A0'));rr(c,x+16,680,60,190,4,pt('4A3228'));label(c,s,x,930,t-.3,50)
    [(rect(c,x-8,560,16,320,'5B4030'),rect(c,x-46,584,92,11,'5B4030')) for x in(640,960,1280)];W_=[]
    for a,z in zip((270,640,960,1280),(640,960,1280,1650)):W_+=[(lerp(a,z,i/16),580+34*sin(pi*i/16)) for i in range(17)]
    c.drawPath(poly(W_,False),ln('C9D2DA',5));[(lambda p:(c.drawCircle(p[0],p[1],13,pt('FFCD40')),glow(c,p[0],p[1],36,'FFCD40',.4)))(W_[int(((t*.22+i/7)%1)*(len(W_)-1))]) for i in range(7)];label(c,'ABOUT TWO HOURS',800,110,t-.2 if T<b else -1,76);label(c,'POWERED BY A STORM FROM THE SUN',800,110,T-b,62,bg=YE)
# ================================================================ close
from b1 import tiles
@shot(v(101)-.2)
def allq(c,t,T):dots(c,'2F7F8A','388A95',t);tiles(c,t+.0,(int(max(0,t-.9)*2.6)%10,) if t>.9 else ());label(c,'WHICH ONE IS HARDEST TO BELIEVE?',800,110,t-.05,60,bg=YE)
@shot(ending.start(ve(101)+.9+.2+ending.JOIN))
def outro(c,t,T):
    _=8;ending.draw(c,t)
