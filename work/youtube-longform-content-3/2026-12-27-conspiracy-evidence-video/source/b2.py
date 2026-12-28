from x import *
# ================================================================ 7 Bermuda Triangle
card(ve(40)+.45,7)
@shot(v(41)-.2)
def triangle(c,t,T):
    b=wd(41,'ships and')-.1;smap(c,t,sm((t-.6)/2.4));n=.45*sm((T-b)/1.);c.drawPaint(pt('141C3E',n));u=T-b
    if u>0:q=1-sm((u-1.6)/1.8);q>0 and (c.saveLayerAlpha(None,int(255*q)),tship(c,1000+30*u,740-8*u,1.5,-14),tplane(c,1080+60*u,560-26*u,1.4,-24),c.restore());u>3 and question(c,1100,660,240,(u-3)/.4)
    [label(c,s,x,y,t-1.-.4*i,44) for i,(s,x,y) in enumerate((('FLORIDA',420,770),('BERMUDA',1560,330),('PUERTO RICO',1510,965)))];label(c,'“SHIPS AND AIRCRAFT VANISH HERE”',800,110,u,66);badge(c,'claim',u-.2)
@shot(v(42)-.2)
def noaa(c,t,T):
    b=wd(42,'than in other')-.1;dots(c,'2B6E94','337AA2',t);Q_=[(420,'THE TRIANGLE',YE,0.),(960,'BUSY SEA A','8CD6F2',1.),(1500,'BUSY SEA B','8CD6F2',1.5)]
    for i,(x,s,h,a) in enumerate(Q_):
        u=(t-.2) if i==0 else T-b-.3*i+.3;k=back(u/.35)
        if k<=0:continue
        panel(c,x,500,480,480,k,'4FA3C7')
        if k>.7:clip_(c,x-230,270,460,460,28,lambda x=x,i=i:([c.drawLine((j*97+t*16)%560+x-280,300+j*42,(j*97+t*16)%560+x-220,300+j*42,ln('8CCBE6',5,.6)) for j in range(11)],[tship(c,x-280+((j*131+t*(42+9*j)+i*60)%560),330+j*84,.9,0) for j in range(5)]));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-236,264,472,472),30,30),ln(h,10))
        label(c,s,x,800,u-.2,54,bg=h)
    label(c,'NO EVIDENCE OF MORE FREQUENT DISAPPEARANCES',800,120,T-wd(42,'no evidence'),62,bg=YE);badge(c,'ev',t-.5);label(c,'NOAA',1560,985,t-.6,52)
@shot(v(43)-.2)
def traffic(c,t,T):
    b=v(44)-.1;c.drawPaint(pt('3E8FB4'));[c.drawLine((i*211+t*20)%2100-100,(i*83)%1080,(i*211+t*20)%2100,(i*83)%1080,ln('7FC3DE',6,.5)) for i in range(26)];c.drawLine(960,-20,960,1100,ln('FFFFFF',8,.7));n=0
    for i in range(16):
        x=-200+(t*250+0)-i*190+420;y=300+(i*137)%600;x>960 and (n:=n+1);tship(c,x,y,1.5,0,('F4F6F8','FFE08A','F28AB0')[i%3])
    rect(c,1230,-20,720,1120,'1B2A56');rect(c,1230,-20,8,1120,'7FC3DE');rr(c,1290,620,460,230,30,pt(NV));text(c,'PASSED',1520,690,52,CY);text(c,str(n),1520,820,140,'FFFFFF');label(c,'COUNT THE TRAFFIC TOO',800,120,t-.3 if T<b else -1,76,bg=YE);label(c,'HOW MUCH, AND OVER WHAT PERIOD?',800,120,T-b,68,bg=YE);T>b+1.6 and clock(c,1520,400,130,2+(T-b)*1.4,back((T-b-1.6)/.4))
@shot(v(45)-.2)
def storm(c,t,T):
    st=.55+.45*sm(t/1.5);swell(c,t,st);freighter(c,860+20*sin(t),730+34*sin(t*1.4),1.25,t,7*sin(t*1.4+.7));rainf(c,t,110,sl=-60);label(c,'STORMS AND HAZARDS CAN MATTER',800,130,t-.3,70,bg=YE);0<(t-2.2)%9<.14 and c.drawPaint(pt('FFFFFF',.35))
@shot(v(46)-.2)
def stories(c,t,T):
    dots(c,'4A3A5E','54446A',t);H_=['LOST AT SEA!','GONE!','NO TRACE!','A MYSTERY!','VANISHED!']
    for i in range(5):a=t-.35*i;paper(c,440+(i%3)*170,470+(i//3)*150+20*(i%2)+6*sin(t*1.4+i),.62,'THE NEWS',H_[i],9,back(a/.3),(-9,5,-3,8,-6)[i]+1.6*sin(t*1.2+i*1.3),date='')
    b=wd(46,"can't")-.1;T>b and (panel(c,1390,560,520,420,back((T-b)/.35)),text(c,'RATE = ?',1390,600,120,NV));label(c,'DRAMATIC STORIES ALONE…',800,110,t-.3 if T<b else -1,70);label(c,'…CAN’T SHOW AN UNUSUAL RATE',800,110,T-b,70,bg=YE)
@shot(v(47)-.2)
def busy(c,t,T):
    b=wd(47,'even if')-.1;q=[(500,20,'BUSY SEA'),(1380,5,'QUIET SEA')];c.drawPaint(pt('235E80'))
    for x,n,s in q:
        k=back(t/.4);c.save();c.translate(x,500);c.scale(max(.01,k),max(.01,k));c.translate(-x,-500);panel(c,x,500,780,560,1,'4FA3C7')
        def d(x=x,n=n):
            for i in range(n):a=((i//5)*225+(i%5)*83+t*(46+7*(i%5)))%900-450;y=305+(i%5)*102;tship(c,x+a,y,.95,0);(i%5==0 if n>4 else i==0) and (c.drawCircle(x+a,y-46,24,pt(CLM)),text(c,'!',x+a,y-30,44,'FFFFFF'))
        clip_(c,x-380,230,760,540,30,d);c.restore();label(c,s,x,850,t-.4,60)
    label(c,'MORE TRIPS, MORE STORIES',800,120,t-.5 if T<b else -1,74,bg=YE);label(c,'SAME RISK PER JOURNEY',800,120,T-b,74,bg=YE);label(c,'MADE-UP EXAMPLE: 1 STORY PER 5 TRIPS' if 0 else 'OUR EXAMPLE',1640,985,t-.6,46)
@shot(v(48)-.2)
def rate(c,t,T):
    dots(c,'F2D9A8','EACF9A',t);b=wd(48,'a rate')-.2
    for i,(x,s,u,h) in enumerate(((500,'COUNT: HOW MANY?',t-.2,'8CD6F2'),(1360,'RATE: HOW MANY PER TRIP?',T-b,YE))):
        k=back(u/.35);panel(c,x,520,700,480,k)
        if k<.8:continue
        if i==0:[(rect(c,x-190+j*220,680-n*70,150,n*70,(CLM,'8E9BC4')[j]),text(c,str(n),x-115+j*220,660-n*70,80,NV)) for j,n in enumerate((4,1))]
        else:[(text(c,'%d / %d'%n,x-160+j*320,500,90,NV),c.drawCircle(x-160+j*320,610,54,pt((CLM,'8E9BC4')[j])),text(c,'1/5',x-160+j*320,630,56,'FFFFFF')) for j,n in enumerate(((4,20),(1,5)))]
        label(c,s,x,850,u-.2,58,bg=h)
    label(c,'TWO DIFFERENT QUESTIONS',800,120,t-.4,74,bg=YE);label(c,'OUR EXAMPLE NUMBERS',1600,985,t-.6,46)
# ================================================================ 6 the face on Mars
card(ve(48)+.45,6)
@shot(v(49)-.2)
def viking(c,t,T):
    c.drawPaint(pt('0E1230'));stars(c,t,140);marsball(c,240,900,520,t);sat(c,lerp(300,560,min(1,t/6)),lerp(330,260,min(1,t/6)),1.1,-16);k=back((t-.8)/.4);photo(c,VK,1240,560,860,600,k,(.53,.3,1.+1.3*sm((t-2.6)/2.4)),2,'REAL PHOTO: VIKING 1, NASA / JPL, 1976');label(c,'1976: A FACE IN THIS LIGHT?',760,110,t-.6,72,bg=YE)
@shot(v(50)-.2)
def built(c,t,T):
    mars(c,t);c.save();c.translate(1130,860);k=sm((t-.4)/1.2);c.scale(1,max(.01,k));fill(c,smooth([(-330,40),(-300,-240),(-170,-400),(0,-440),(170,-400),(300,-240),(330,40)],90),'C9774E',16,.25);[c.drawPath(ell(d*110,-230,54,34),pt('7A3A24')) for d in(-1,1)];c.drawPath(poly([(0,-220),(-34,-110),(34,-110)]),pt('A85A38'));rr(c,-100,-70,200,24,12,pt('7A3A24'));[c.drawLine(-290+i*0,-330+i*90,290,-330+i*90,ln('A85A38',4,.6)) for i in range(4)];c.restore();ex(c,('bu',1),t,520,g=936,s=.5,pose=P(awe=(0.,(1.,.4,1.)),smile=.1,gaze=(1,-.6),arm=((40,-20),(1.2,.4,(88,-96))),bl=(1.6,3.6)));label(c,'“SOMEBODY BUILT IT”',800,130,t-.3,78);badge(c,'claim',t-.5,560);label(c,'DRAWING OF THE CLAIM',1600,985,t-.7,46)
@shot(v(51)-.2)
def surveyor(c,t,T):
    c.drawPaint(pt('0E1230'));stars(c,t,140);marsball(c,900,1300,820,t);a=-1.9+.16*t;x,y=900+cos(a)*1010,1300+sin(a)*1010;c.drawPath(poly([(x,y+50),(x-90,y+320),(x+90,y+320)]),pt('FFF3C4',.25+.08*sin(t*5)));sat(c,x,y,1.5,math.degrees(a)+90);p=ln('FFFFFF',5,.4);p.setPathEffect(skia.DashPathEffect.Make([20,18],0));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-110,290,1910,2310),200,140),p);label(c,'MARS GLOBAL SURVEYOR LOOKS AGAIN',800,120,t-.4,68,bg=YE)
def two(c,t,k1=1.,k2=1.,z=0.):
    photo(c,VK,490,530,760,600,k1,(.53,.28,2.6-.3*z),-1.5,'VIKING 1, NASA / JPL');photo(c,MG,1390,530,760,600,k2,(.47,.51,1.+.05*z),1.5,'MARS GLOBAL SURVEYOR, NASA / JPL / MSSS',32)
@shot(v(52)-.2)
def dates(c,t,T):
    dots(c,'8A3F28','964A30',t);two(c,t,back(t/.35),back((t-.35)/.35),min(1,t/6));label(c,'1976',490,960,T-wd(52,'nineteen')+.1,88,bg=YE);label(c,'2001',1390,960,T-wd(52,'two thousand'),88,bg=YE);label(c,'TWO REAL PHOTOS',800,110,t-.4,72)
@shot(v(53)-.2)
def ridges(c,t,T):
    dots(c,'8A3F28','964A30',t);photo(c,MG,760,560,1000,790,back(t/.35),(.47,.5,1.+.06*min(1,t/6)),0,'REAL PHOTO: MARS GLOBAL SURVEYOR, NASA / JPL / MSSS, 2001');b=v(53)+2.2;arrow(c,(1560,330),(905,420),YE,sm((T-b)/.5));arrow(c,(1560,700),(520,700),YE,sm((T-b-.7)/.5));label(c,'RIDGES',1620,330,T-b,58,bg=YE);label(c,'SLOPES',1620,700,T-b-.7,58,bg=YE);label(c,'A NATURAL-LOOKING HILL',760,80,t-.5,66);badge(c,'ev',t-.6,1380)
@shot(v(54)-.2)
def conditions(c,t,T):
    dots(c,'F0C9A0','E8BD92',t)
    for i,(x,s) in enumerate(((330,'LIGHT'),(900,'ANGLE'),(1470,'DETAIL'))):
        u=t-.4-.7*i;k=back(u/.35);panel(c,x,520,480,460,k)
        if k>.8:
            if i==0:a=t*.8;[c.drawLine(x+cos(q+a)*96,520+sin(q+a)*96,x+cos(q+a)*150,520+sin(q+a)*150,ln('F2A03D',14)) for q in np.arange(8)*pi/4];c.drawCircle(x,520,74,pt(YE))
            if i==1:q=.5+.35*sin(t*1.3);c.drawPath(poly([(x-170,660),(x+170,660)],False),ln(NV,12));c.drawLine(x-170,660,x-170+340*cos(q),660-340*sin(q),ln('E0453A',12));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-270,560,x-70,760),-math.degrees(q),math.degrees(q)),ln(YE,10));sat(c,x-170+340*cos(q),660-340*sin(q),.5,-30)
            if i==2:n=(4,6,9,14)[int(t*1.4)%4];z=320/n;g=np.random.default_rng(2);[rect(c,x-160+a*z,360+b_*z,z+1,z+1,mixc('7A3A24','F2B98A',.5+.5*sin(a*z*.03)*cos(b_*z*.035))) for a in range(n) for b_ in range(n)]
        label(c,s,x,830,u-.2,64,bg=YE)
    label(c,'DIFFERENT CONDITIONS',800,120,t-.2,76)
@shot(v(55)-.2)
def predict(c,t,T):
    b=v(56)-.1;dots(c,'2B3A66','33447A',t)
    for i,(x,s,h) in enumerate(((480,'IF SOMEBODY BUILT IT',CLM),(1380,'IF IT IS A HILL',EVD))):
        k=back((t-.6-1.4*i)/.4);panel(c,x,540,760,520,k,'E9A878')
        if k<.8:continue
        def d(x=x,i=i):
            rect(c,x-380,690,760,120,'AE5934');sat(c,x-460+920*((t*.11+.35*i)%1.),370,.42,-20)
            if i==0:[fill(c,poly([(x-250+j*70,690-j*100),(x+250-j*70,690-j*100),(x+215-j*70,590-j*100),(x-215+j*70,590-j*100)]),'C9774E',6,.2) for j in range(3)];[rect(c,x-190+j*110,620,50,70,'7A3A24') for j in range(4)]
            else:fill(c,smooth([(x-330,700),(x-240,560),(x-110,470),(x+20,440),(x+150,490),(x+260,600),(x+330,700)],80),'C2683F',14,.25);[c.drawPath(poly(spline([(x-120+j*90,480+j%2*20),(x-150+j*110,570),(x-190+j*130,680)],12),False),ln('964A2C',8)) for j in range(4)]
        clip_(c,x-366,294,732,492,26,d);label(c,s,x,240,t-.8-1.4*i,58,bg=h);label(c,('EXPECT WALLS AND CORNERS','EXPECT RIDGES AND SLOPES')[i],x,860,t-1.6-1.4*i,54)
    if T>b:stamp(c,'NOT SEEN',480,540,T-b-.2,120);k=back((T-b-1.2)/.35);k>0 and (c.drawCircle(1380,540,120*k,pt(EVD)),check(c,1380,540,58,k,'FFFFFF'))
    label(c,'WHAT SHOULD A BETTER VIEW SHOW?',800,110,t-.3 if T<b else -1,66,bg=YE);label(c,'THE NEW IMAGE',800,110,T-b,74,bg=YE)
@shot(v(57)-.2)
def shadow(c,t,T):
    b=v(58)-.1;dots(c,'3A2A3E','443248',t);az=200+(0 if T<b else 0);el=lerp(16,70,sm((t-2.4)/1.8)) if T<b else 70;k=1 if T<b else .55+.45*abs(cos((T-b)*1.1));el=el if T<b else 24;hillshade(c,800,560,860,az,el,k);a=math.radians(180+(90-el)*.9-60);sx,sy=1560,lerp(690,240,(el-16)/54) if T<b else 690;[c.drawLine(sx+cos(q+t*.5)*80,sy+sin(q+t*.5)*80,sx+cos(q+t*.5)*122,sy+sin(q+t*.5)*122,ln('F2A03D',12)) for q in np.arange(8)*pi/4];c.drawCircle(sx,sy,62,pt(YE));label(c,'LOW SUN: LONG SHADOWS',800,130,t-.3 if t<2.6 else -1,72,bg=YE);T<b and label(c,'HIGH SUN: THE FACE FADES',800,130,t-2.6,72,bg=YE);label(c,'ANOTHER ANGLE, ANOTHER IMPRESSION',800,130,T-b,64,bg=YE);label(c,'OUR OWN MODEL, NOT MARS',1560,985,t-.5,46)
@shot(v(59)-.2)
def around(c,t,T):
    b=wd(59,'look at')-.1;dots(c,'8A3F28','964A30',t);q=sm((T-b)/1.2);z=2.6-1.6*q
    photo(c,VK,490,530,760,600,1,(.53+(.5-.53)*q,.28+(.5-.28)*q,z),-1.5,'VIKING 1, NASA / JPL, 1976');photo(c,MG,1390,530,760,600,1,(.47,.51,1.06-.06*q),1.5,'MARS GLOBAL SURVEYOR, NASA / JPL / MSSS, 2001',30)
    label(c,'SIDE BY SIDE',800,110,t-.2 if T<b else -1,74);label(c,'LOOK AT THE LANDSCAPE AROUND IT',800,110,T-b,66,bg=YE);T>b+1.4 and [pulse(c,*p,58,50,T-b-1.4-.4*i) for i,p in enumerate(((610,560),(275,670)))]
# ================================================================ 5 Area 51
card(ve(59)+.45,5)
@shot(v(60)-.2)
def visitors(c,t,T):
    nev(c,t,1.,0,False);[man_(c,'v%d'%i,t,210+350*i,1000,1.25,(VIS[2],VIS[0])[i],f=1,pose=P(awe=(0.,(.7+.6*i,.4,1.)),smile=.1,gaze=(1,-.9),arm=((40,-20),(.8+.6*i,.4,(96,-150))),bl=(1.4,3.2))) for i in(0,1)];u=t-.5;x=1150+140*sin(t*.9);y=300+30*sin(t*1.7);k=sm(u/.5);[c.drawCircle(x,y,r,pt('FFF3C4',a*k)) for r,a in((110,.1),(60,.22),(24,.9))];k=back((t-1.8)/.4);k>0 and (c.save(),c.translate(1480,620),c.scale(k,k),rr(c,-230,-170,460,330,70,pt('FFFFFF')),c.save(),c.scale(.6,.6),s1.ufo(c,0,-90,1.,t,1.),c.restore(),c.restore());label(c,'“VISITORS FROM OTHER WORLDS”',800,130,t-1.6,70);badge(c,'claim',t-1.8,760)
@shot(v(61)-.2)
def testing(c,t,T):
    nev(c,t,0.,20*t);x=lerp(-300,1500,min(1,t/6.));y=lerp(700,260,sm((t-1.2)/4.));spy(c,x,y,1.5,t,-14*hump(min(1,max(0,(t-1.)/4.6))),'5A6684');label(c,'SECRET SPY PLANES, TESTED HERE',800,120,t-.6,70,bg=YE);badge(c,'ev',t-.8);label(c,'CIA HISTORY',1600,985,t-1.,48)
@shot(v(62)-.2)
def reason(c,t,T):
    nev(c,t,.5+.5*sm(t/2),160,True);guide(c,'rs',t,330,g=1040,s=1.45,at=(.8,));board(c,1330,540,620,740,back((t-.2)/.35));__import__('readable').rep(c,1334,532,.95,t-.2,back((t-.2)/.4),'CIA',[('“a secret testing site for',46),('CIA’s highly classified',46),('U-2 and A-12 OXCART',46,None,'FFE27A','U-2 and A-12 OXCART',1.8),('reconnaissance aircraft',46),('programs”',46),None,('“What really went on at',36,'6B5C50'),('Area 51?”, cia.gov',36,'6B5C50')]);[label(c,s,760,y,T-a,54) for s,y,a in(('UNUSUAL ACTIVITY: EXPLAINED',430,wd(62,'unusual')),('SECRECY: EXPLAINED',550,wd(62,'secrecy')))] if 0 else None;label(c,'A DOCUMENTED REASON',800,120,t-.4,76,bg=YE);badge(c,'ev',t-.6,560)
@shot(v(63)-.2)
def which(c,t,T):
    nev(c,t,1.,60,False);L_=[(330,300,1),(730,230,0),(1130,330,0),(1450,420,1),(930,500,0)]
    for i,(x,y,ok) in enumerate(L_):
        x+=20*sin(t+i);[c.drawCircle(x,y,r,pt('FFF3C4',a)) for r,a in((60,.12),(34,.25),(14,.95))];u=t-1.-.4*i
        if u>0:(ok and spy(c,x+110,y+66,.42*back(u/.3),t,-6,'8E9BC4'));not ok and question(c,x+70,y+70,110,u/.3)
    [dot_man(c,520+170*i,1010,2.2,VIS[i%4]['jac'],t) for i in range(4)];label(c,'NOT EVERY SIGHTING HAS A KNOWN FLIGHT',800,120,t-.5,62,bg=YE)
@shot(v(64)-.2)
def rumor(c,t,T):
    dots(c,'3A2F5E','44386A',t);rr(c,90,420,330,330,30,pt('2A2246'));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(185,470,325,610),180,180),ln('C9973E',24));rr(c,165,540,180,140,18,pt('E0AE48'));c.drawCircle(255,600,18,pt(NV));label(c,'SECRET PROJECT',255,820,t-.3,54)
    for i in range(4):
        u=t-.7-.55*i;x=650+300*i;k=back(u/.3)
        if k>0:man_(c,'ru%d'%i,t,x,930,1.05,OLD[i] if 0 else VIS[i],f=1,pose=P(curious=(1.,.4,0.,0.)[i],awe=(0.,.8,.3,0.)[i],fear=(0.,0.,.6,1.)[i],smile=.1,gaze=(1,0),bl=(1.+.3*i,3.),arm=((40,-20),(.9+.55*i,.3,(60,-80)))));c.save();c.translate(x+60,480-12*i);s_=k*(.6+.22*i);c.scale(s_,s_);rr(c,-110,-80,220,150,50,pt('FFFFFF'));text(c,('?','?!','?!!','!!!')[i],0,30,100,CLM);c.restore()
    label(c,'A SECRET FEEDS SPECULATION',800,120,t-.5,72,bg=YE)
@shot(v(65)-.2)
def really(c,t,T):
    b=v(66)+.35;nev(c,t,0.,0,True);fence(c,t,0.);q=T-b;label(c,'THE SITE REALLY WAS SECRET',780,130,t if T<b else -1,74,bg=YE);T<b and badge(c,'ev',t-.05)
    if q>0:c.drawPaint(pt(NV,.45*sm(q/.4)));[(panel(c,430+520*i,470,440,340,back((q-.25*i)/.35)),q>.25*i+.3 and (c.save(),c.translate(430+520*i,470),[s1.ufo(c,0,-60,.5,t,1.) if i==0 else rr(c,-120,-80+j*46,240-(j%2)*70,18,9,pt('B9BFCC')) if i==1 else None for j in range(4 if i==1 else 1)],i==2 and question(c,0,20,200,1),c.restore())) for i in range(3)];label(c,'IS EVERY STORY ABOUT IT TRUE?',800,130,q-.1,72,bg=YE);label(c,'SECRECY ALONE CAN’T TELL US',950,1000,q-1.4,62)
# ================================================================ 4 Piltdown Man
card(ve(66)+.45,4)
@shot(v(67)-.2)
def gravel(c,t,T):
    b=wd(67,'evidence')-.6;pit(c,t);man_(c,'g1',t,560,1000,1.25,OLD[0],pose=P(crouch=(0.,(.6,.6,.6)),arm=(60,0),gaze=(1,.8),bl=(1.6,4.)));man_(c,'g2',t,1330,1000,1.25,OLD[1],f=-1,pose=P(gaze=(1,.5),bl=(1.,3.6)));c.save();c.translate(880,985);c.scale(.14,.14);c.rotate(-14);skull(c,0,0,1,.05,stain=.45);c.restore();k=back((t-1.)/.4);k>0 and (c.drawLine(890,955,930,560,ln('F4EBD6',6)),board(c,950,420,460,340,k),c.save(),c.translate(950,405),c.scale(.62*k,.62*k),c.rotate(-8),skull(c,0,0,1,.05,stain=.45),c.restore());label(c,'FOUND IN ENGLAND',800,120,t-.4 if T<b else -1,76);label(c,'“AN EARLY HUMAN ANCESTOR”',800,120,T-b,72);badge(c,'claim',T-b-.2)
@shot(v(68)-.2)
def oakley(c,t,T):
    lab(c,t);skull(c,860,772,.18,0,stain=.35);c.drawLine(885,740,1000,620,ln('22305E',6));board(c,1310,500,680,560,back((t-.2)/.35));t>.4 and skull(c,1330,490,.95,0,stain=.35);man_(c,'ok',t,470,1060,1.6,dict(ped('F4F6F8','6B5644')),pose=P(focus=(1.,(2.6,.4,0.)),awe=(0.,(2.6,.4,.9)),smile=.1,gaze=(1,0),arm=((40,-20),(.8,.5,(92,-70))),bl=(1.6,4.1)));lens(c,1230+50*sin(t),470,92,lambda c:(c.drawPaint(pt('22305E')),c.translate(1230+50*sin(t),470),c.scale(1.4,1.4),c.translate(-1230-50*sin(t),-470),skull(c,1330,490,.95,0,stain=.35)),back((t-.9)/.4),NV,True);label(c,'LATER TESTS QUESTION ITS AGE',800,120,t-.5,72,bg=YE);badge(c,'ev',t-.8,660)
@shot(v(69)-.2)
def pieces_(c,t,T):
    a=wd(69,'a human skull')-.1;b=wd(69,'orangutan')-.2;d=wd(69,'with altered')-.5;lab(c,t,'E6DCEB','DACCE0');rr(c,560,190,900,780,34,pt('FFFFFF'));q=sm((T-a)/1.);skull(c,960,480,1.,1.25*q,stain=.35*(1-q));label(c,'HUMAN SKULL',1560,390,T-a-.4,54,bg='E9D8B4');label(c,'ORANGUTAN JAW',1560,790,T-b,54,bg='F0A66A');label(c,'ALTERED TEETH',340,690,T-d,54);label(c,'ARTIFICIAL STAINING',310,390,T-d-.5,50);T>d and pulse(c,870,800,130,46,T-d-.2,'E0453A');label(c,'TWO DIFFERENT ANIMALS' if 0 else 'NOT ONE CREATURE',800,110,T-b-.8,72,bg=YE);badge(c,'ev',t-.4);label(c,'SIMPLE DRAWING',1620,985,t-.5,46)
@shot(v(70)-.2)
def years(c,t,T):
    dots(c,'2F5E57','38695F',t);k=sm(t/1.);c.drawLine(260,600,260+1400*k,600,ln('FFFFFF',14));a=wd(70,'nineteen forty')-.1;b=wd(70,'nineteen fifty')-.1;d=wd(70,'helped')-.1
    for x,q,y_ in((640,T-a,'1949'),(1220,T-b,'1953')):
        k=back(q/.35);k>0 and (c.drawCircle(x,600,40*k,pt(YE)),c.drawCircle(x,600,20*k,pt(NV)),c.save(),c.translate(x,400),c.scale(k,k),rr(c,-90,-96,180,210,20,pt('FFFFFF')),c.save(),c.scale(.42,.42),micro(c,0,170,1.),c.restore(),c.restore());label(c,y_,x,730,q-.1,90,bg=YE)
    label(c,'TESTS',800,120,t-.2 if T<d else -1,80);label(c,'THE FRAUD IS EXPOSED',800,120,T-d,76,bg=YE);T>d and stamp(c,'FRAUD',940,900,T-d-.3,110)
@shot(v(71)-.2)
def compare(c,t,T):
    b=v(72)-.1;dots(c,'F2C9A0','EBBB8C',t);ti=0 if T<b else sm((T-b)/.8);c.save();c.translate(900,470);c.drawPath(poly([(-60,440),(60,440),(16,0),(-16,0)]),pt('6B4E36'));c.rotate(10*ti+1.5*sin(t*1.5)*(1-ti));rr(c,-520,-16,1040,30,14,pt('8A6750'));c.drawCircle(0,0,30,pt('C9973E'))
    for d,s,h in((-1,'IDEA','FFFFFF'),(1,'EVIDENCE','FFFFFF')):c.save();c.translate(d*470,0);c.rotate(-10*ti);[c.drawLine(0,0,q,170,ln('6B4E36',5)) for q in(-130,130)];c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-150,90,150,260),0,180),pt('C9973E'));(sheet(c,0,80,.32,1,4,t=9) if d<0 else (micro(c,-50,172,.5),rr(c,30,70,46,100,10,pt('8E9BF0')),rr(c,86,96,40,74,10,pt('F28AB0'))));c.restore()
    c.restore();label(c,'FIRST INTERPRETATION',430,900,t-.5,54);label(c,'PHYSICAL AND CHEMICAL EVIDENCE',1330,900,t-1.,52,bg=YE);label(c,'THE TWO ARE COMPARED',800,120,t-.4 if T<b else -1,72);label(c,'THE INTERPRETATION HAD TO CHANGE',800,120,T-b,68,bg=YE)
@shot(v(73)-.2)
def order(c,t,T):
    a=v(74)-.1;b=v(75)-.1;dots(c,'4A5A8A','546596',t);label(c,'THE ORDER OF THE CHECKS',800,120,t-.1 if T<b else -1,72,bg=YE);label(c,'A LATER TEST: ANOTHER KIND OF EVIDENCE',800,120,T-b,62,bg=YE)
    k=back((t-.35)/.35);panel(c,340,520,420,440,k);k>.8 and (c.save(),c.translate(340,540),c.scale(.62,.62),skull(c,0,0,1,0,stain=.35),c.restore());label(c,'FIRST IDEA',340,800,T-a-.1,56)
    q=T-wd(74,'influence')+.1;arrow(c,(580,520),(700,520),'FFFFFF',sm(q/.4));k=back((q-.3)/.35);panel(c,940,520,420,440,k,'F6E2C2');k>.8 and (c.save(),c.translate(940,540),c.scale(.5,.5),c.saveLayerAlpha(None,int(120+60*sin(t*3))),skull(c,0,0,1,0,stain=.6),c.restore(),c.restore());label(c,'WHAT YOU EXPECT NEXT',940,800,q-.5,52)
    q=T-b;arrow(c,(1180,520),(1300,520),'FFFFFF',sm(q/.4));k=back((q-.3)/.35);panel(c,1540,520,420,440,k,'CFF0DA');k>.8 and micro(c,1540,700,.95);label(c,'LATER TEST',1540,800,q-.5,56,bg=EVD)
