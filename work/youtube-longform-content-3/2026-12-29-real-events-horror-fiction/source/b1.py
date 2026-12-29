from h14 import *
from parts import part,spot
# ================================================================ opening
def boomup(c,h1,h2):
    """the pole lies above the head, in both hands"""
    a,b=np.array(h1,float),np.array(h2,float);u=nz(a-b);p,q=b-u*46,a+u*205
    spot(c,'hand:0',a);spot(c,'hand:1',b)
    for n in(0,1):
        with part(c,'boom:%d'%n) as k:
            if n==0 or k is not c:k.drawPath(tube([p,q],[4,3],4),pt('AEB4C6'))
    c.save();c.translate(*map(float,q));c.rotate(math.degrees(math.atan2(u[1],u[0]))+24);rr(c,-8,-13,74,26,13,pt('5A6078'));c.restore()
@shot(0.)
def filming(c,t,T):
    b=wd(0,'was filming');B=b-T+t;funhouse(c,t);figure(c);lampst(c,300,1010,1.12,1.)
    pp(c,'gi',t,1660,985,1.18,CREW[2],-1,arm=((50,-40),(B,.5,(112,-120)),(B+2.2,.5,(60,-60))),focus=.4)
    tripod(c,1210,1020,1.3,-1);pp(c,'op',t,1390,1030,1.3,CREW[0],-1,focus=.7,lean=.10,arm=((92,-96),),head=(.04,(2.,.6,0.),(4.,.6,.06)))
    with part(c,'sound') as q:pp(q,'so',t,520,1010,1.24,CREW[1],1,hold=boomup,arm=((62,-196),),arm2=(-34,-204),focus=.4,gaze=(1,-.6))
    T_(c,'LONG BEACH, CALIFORNIA · DECEMBER 1976',t-.2 if T<b else -1,60);T_(c,'A CREW IS FILMING IN A FUNHOUSE',T-b,64,bg=YE);rl(c)
@shot(v(1)-.2)
def stop1(c,t,T):
    b=wd(1,'and the filming')-.1;B=b-T+t;on=T<b;funhouse(c,t);figure(c,sw=0.);lampst(c,300,1010,1.12,1.)
    # the same shot goes on: everybody is where they were, and one of them walks to the figure
    pp(c,'mv',t,1660,985,1.18,CREW[2],-1,w=(0,559,.1,2.4),focus=.4,arm=((60,-60),(2.4,.5,(96,-120)),(B,.4,(84,-90))),awe=(0.,(B+.1,.4,.9)),lean=(0.,(2.4,.5,.06),(B,.4,-.04)))
    tripod(c,1210,1020,1.3,-1,1. if on else 0.);pp(c,'op2',t,1390,1030,1.3,CREW[0],-1,focus=(.7,(B,.4,0.)),awe=(0.,(B+.25,.4,.8)),lean=(.10,(B,.5,-.02)),arm=((92,-96),(B+.2,.5,(50,-60))),head=(.06,))
    with part(c,'sound') as q:pp(q,'so2',t,520,1010,1.24,CREW[1],1,hold=boomup,arm=((62,-196),(.2,.9,(52,-199))),arm2=((-34,-204),(.2,.9,(-36,-172))),focus=(.4,(B,.4,0.)),awe=(0.,(B+.35,.4,.7)),gaze=(1,-.6))
    T_(c,'ONE FIGURE IS IN THE WAY',t-.2 if on else -1,70);T_(c,'THE FILMING STOPS',T-b,84,bg=YE);rl(c)
@shot(v(2)-.2)
def number1(c,t,T):
    c.save();z=1.75+.04*sm(t/3);c.translate(960,600);c.scale(z,z);c.translate(-1000,-520);funhouse(c,t,.7);figure(c);c.restore();c.drawPaint(pt('080A1C',.30));T_(c,'WHAT THEY FOUND IS NUMBER 1',t-.25,76,bg=YE);rl(c)
# the ten things of this video on two boards: the opening shows them, the ending shows them again
OBJ=[o10,o9,o8,o7,o6,o5,o4,o3,o2,o1]
def tenshelf(c,t,on=None,nm='',k0=0.):
    """ten flat picture cards: symbols, not things on a shelf"""
    c.drawPaint(pt('26305E'));[rect(c,i*160,-10,80,1100,'2A3568') for i in range(12)]
    for n in range(10):
        r,i=divmod(n,5);x=300+330*i;y=528+400*r;w=0. if on is None else max(0.,1-abs(on-n)) if isinstance(on,float) else float(n==on);g=.5+.5*sin(t*1.1-n*.7)
        rr(c,x-143,y-262,302,330,26,pt(NV,.35));rr(c,x-151,y-270,302,330,26,pt(mixc(mixc('3A4A86','42549A',g),'5E74C0',w)));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-151,y-270,302,330),26,26),ln(mixc('6E80C4',YE,w),5+4*w))
        G(c,x,y+4,1.38);OBJ[n](c,nm) if n==9 else OBJ[n](c);c.restore();c.drawCircle(x-138,y-250,33,pt(mixc('FFFFFF',YE,w)));text(c,str(10-n),x-138,y-238,36,NV)
def tenmark(c,n,w):
    r,i=divmod(n,5);x=300+330*i;y=528+400*r;w>0 and (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-151,y-270,302,330),26,26),ln(YE,12,w)),c.drawCircle(x-138,y-250,33,pt(YE,w)),text(c,str(10-n),x-138,y-238,36,NV))
@shot(v(3)-.2)
def tenreal(c,t,T):
    b=wd(3,'and the first')-.1;d=wd(3,'tiny marks')-.1
    if T<d:tenshelf(c,t);T>b and None;tenmark(c,0,sm((T-b)/.5));T_(c,'TEN REAL EVENTS',t-.3 if T<b else -1,84);T_(c,'NUMBER 10 COMES FIRST',T-b,76,bg=YE)
    else:
        u=T-d;c.drawPaint(pt('39527A'));[rect(c,-20,i*150,1960,6,'334A70') for i in range(8)];rr(c,226,220,1492,800,34,pt(NV,.3));rr(c,214,206,1492,800,34,pt('F4EBD6'));screen_(c,960,590,1180,530,u,4,9,.2+u*2.4,'B8433E');c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(376,331,1168,518),66,66),True);x=300+u*330;c.drawPath(poly([(x,320),(x+130,320),(x-70,860),(x-200,860)]),pt('FFFFFF',.26));c.restore();label(c,'ENLARGED DRAWING',960,1004,9.,44);T_(c,'TINY MARKS ON THE GLASS',u,76,bg=YE)
# ================================================================ 10 Puget Sound
card(ve(3)+.95,10)
@shot(v(4)-.2)
def pits(c,t,T):
    b=wd(4,'noticed small')-.1;B=b-T+t;wet54(c,t);drizzle(c,t);car54(c,900,985,1.12,'B8433E',1)
    pp(c,'wi',t,1200,1016,1.22,W54,-1,smile=.3,curious=(0.,(B,.4,1.)),lean=(.12,(B,.5,.22)),arm=((92,-86),(.6,.4,(80,-112)),(1.2,.4,(96,-82)),(1.8,.4,(80,-110)),(2.4,.4,(96,-84)),(3.,.4,(80,-110)),(B,.4,(60,-60))),hold=hk(lambda c:c.drawPath(smooth([(-16,-10),(12,-16),(18,8),(-10,14)],20),pt('F4EBD6')),-1))
    u=T-b;k=back((u-.35)/.4)
    if k>0:lens(c,1560,500,250,lambda c:screen_(c,1560,520,900,620,u,4,10,max(0,u-.6)*2.2,'B8433E',False),k);label(c,'TINY PITS · ENLARGED VIEW',1530,790,9.,42)
    T_(c,'BELLINGHAM, WASHINGTON · SPRING 1954',t-.2 if T<b else -1,60,x=790);T_(c,'SMALL PITS IN THE WINDSHIELD',T-b,68,bg=YE);rl(c)
@shot(v(5)-.2)
def spread(c,t,T):
    b=wd(5,'until they')-.1;m=PSM();psmap(c,m,t);P_=[m(-122.48,48.75),m(-122.33,48.42),m(-122.18,48.2),m(-122.20,47.98),m(-122.30,47.62)];k=(t-.4)/max(.5,b-v(5)+.6);p=dashp(c,P_,k,'B8433E',12)
    [(lambda q,z:z>0 and (G(c,q[0]+(44 if i%2 else -44)*0,q[1]-20,.15*back(z/.3)),car54(c,0,0,1.,('5E7A9A','C98A3E','5E8A6A')[i],1,shadow=False),c.restore()))(q,t-.7-.45*i) for i,q in enumerate(P_[1:4])]
    city(c,m,-122.48,48.75,'BELLINGHAM',t-.1,-190,0,54);label(c,'TOWNS ALONG THE COAST',1480,430,t-1.0,46);city(c,m,-122.30,47.62,'SEATTLE',T-b,180,0,64,YE);T_(c,'THE REPORTS MOVE SOUTH',t-.2,70);rl(c,s='SIMPLIFIED MAP',y=1010)
@shot(v(6)-.2)
def deps(c,t,T):
    b=wd(6,'and found')-.1;B=b-T+t;wet54(c,t+9,520);G(c,0,0);[car54(c,240+i*500,800,.44,h,1) for i,h in enumerate(('5E7A9A','C98A3E','7A8A6A','B8A090'))];c.restore();car54(c,1180,1010,1.05,'6A8A9E',1,old=True)
    pp(c,'d1',t,330,1030,1.24,DEP[0],1,w=(0,230,.1,1.7),focus=.6,hold=hk(clipb(['CARS','PITS']),1),arm=((70,-70),(1.8,.4,(84,-84)),(B,.4,(88,-80)),(B+.6,.3,(82,-86))),gaze=(1,.4));pp(c,'d2',t,1000,1040,1.24,DEP[1],1,focus=.6,lean=(.02,(.8,.6,.16)),arm=((40,-20),(.9,.5,(96,-96)),(3.2,.5,(84,-110))))
    T_(c,'MORE THAN 15,000 CARS CHECKED',T-wd(6,'more than fif')+.2 if T<b else -1,66);T_(c,'DAMAGE ON MORE THAN 3,000',T-b,70,bg=YE);rl(c)
@shot(v(7)-.2)
def mayor(c,t,T):
    B=wd(7,'asked')-T+t;room(c,t,'4E6470','566E7A','5A4638',850,180);window_(c,170,200,300,360,lambda c:(rect(c,160,190,320,380,'A6B1BC'),skyline_day(c)));desk_(c,150,830,850,b=1100);tpaper(c,1310,560,800,700,[('To President Eisenhower:',62),None,('Windshields all around',58),('Seattle are damaged.',58),('We do not know why.',58,None,'FFE38A','We do not know why.',B+1.2),None,('Please help us.',68),('The mayor of Seattle',46)],t-.3,back((t-.1)/.35))
    pp(c,'ma',t,600,1010,1.4,cl('4A4A66','33344A','8A8078','F0BFA0',mo='8A8078'),1,sad=.3,focus=.5,shade=False,arm=((60,-60),(.5,.4,(98,-70)),(2.2,.5,(84,-58))),hold=hk(lambda c:(c.save(),c.rotate(28),rr(c,4,-46,8,56,3,pt('2E3450')),rect(c,5,8,6,9,'C9A860'),c.restore()),1));desk_(c,150,830,870,b=1100);T_(c,'SEATTLE ASKS THE PRESIDENT FOR HELP',t-.2,62);
def skyline_day(c):[rect(c,170+i*42,420+(i*37)%70,40,200,('7E8C98','8E9AA4')[i%2]) for i in range(8)]
@shot(v(8)-.2)
def carlots(c,t,T):
    b=v(9)-.1;B=b-T+t;wet54(c,t+4,500);u=T-b
    for i,(x,s,h,o) in enumerate(((380,'USED CARS','8A7A66',True),(1500,'NEW CARS','4E9AB8',False))):
        [car54(c,x+q,g,z,hh,1 if i==0 else -1,old=o) for q,g,z,hh in((40,770,.42,dk(h,.1)),(-20,985,.72,h))];rect(c,x-6,560,12,130,'5A4E48') if 0 else None;plate(c,s,x,250,9.,56,bg='7A4A2E' if i==0 else '2F5E7A')
    pp(c,'po',t,945,1035,1.22,POL54,1 if 0 else -1,curious=(.2,(.8,.5,1.)),arm=((40,-20),(.7,.5,(62,-122)),(B+.1,.4,(100,-90))),head=(0.,(1.2,.4,.05),(2.2,.4,-.04)))
    if u>0:
        for i,(x,n,w_) in enumerate(((380,4,0.),(1500,0,wd(9,'and new')-b))):k=back((u-w_-.1)/.35);lens(c,x,494,170,lambda c:screen_(c,x,530,620,430,u,n,11,9.,'8A7A66' if i==0 else '4E9AB8',False),k);label(c,('PITS','NO PITS')[i],x,712,u-w_-.35,64,bg=YE if i==0 else 'FFFFFF')
    T_(c,'SOMETHING ODD AT THE CAR LOTS',t-.2,66);rl(c)
@shot(v(10)-.2)
def uw(c,t,T):
    b=wd(10,'examined')-.1;d=wd(10,'and found')-.1;B=b-T+t;lab54(c,t);u=T-d
    pp(c,'bo',t,560,1010,1.36,UW[0],1,shade=False,focus=.7,lean=(.04,(B,.5,.16)),arm=((70,-60),(B-.2,.5,(100,-88))),gaze=(1,.5));pp(c,'ku',t,1290,1010,1.36,UW[1],-1,shade=False,curious=.7,lean=(.02,(B+.3,.5,.12)),arm=((60,-50),(B+.4,.4,(96,-60)),(B+2.,.5,(76,-90))),gaze=(1,.5));table(c,610,1240,840,1070);G(c,930,826,1.);rr(c,-150,-14,300,16,5,pt('BFE0EA'));rect(c,-150,-14,300,5,'FFFFFF');c.restore();G(c,1010,826,1.);c.drawLine(120,0,120,-190,ln('4A5468',9));c.drawLine(120,-190,20,-210,ln('4A5468',9));c.drawPath(poly([(-14,-220),(44,-220),(62,-176),(-32,-176)]),pt('4E8A6E'));c.drawPath(poly([(-32,-176),(62,-176),(110,-14),(-80,-14)]),pt('FFF3C8',.32));c.restore()
    if u>0:
        k=sm(u/.4);G(c,925,320,1.,0);c.saveLayerAlpha(None,int(255*k));rr(c,-352,-132,720,272,22,pt(NV,.25));rr(c,-360,-140,720,272,22,pt('FFFFFF'));c.save();c.clipRect(skia.Rect.MakeXYWH(-344,-124,688,240));grad_(c,-344,-124,688,240,'D6E6EC','A3C0CE');[pit(c,x,y,r,back((u-.25-.2*i)/.4)) for i,(x,y,r) in enumerate(((-210,-40,16),(40,-66,11),(-60,40,20),(190,10,13),(280,-70,8)))];c.restore();label(c,'ENLARGED VIEW',0,134,9.,42);c.restore();c.restore()
    T_(c,'UNIVERSITY OF WASHINGTON',t-.2 if T<b else -1,70);T_(c,'BOVEE AND KUSIAN LOOK CLOSER',T-b if u<0 else -1,66);T_(c,'ORDINARY MARKS FROM SMALL, HARD THINGS',u,60,bg=YE);rl(c)
@shot(v(11)-.2)
def looking(c,t,T):
    b=wd(11,'people started')-.1;B=b-T+t;wet54(c,t+20,500);[car54(c,x,770,.42,h,1) for x,h in((260,'5E7A9A'),(800,'C98A3E'),(1360,'7A8A6A'),(1840,'9A7A8A'))]
    [pp(c,'lk%d'%i,t,x+150,792,.46,ST[i],-1,shade=False,lean=(0.,(B+.2*i,.5,.34)),arm=((40,-20),(B+.2*i,.5,(98,-84)))) for i,x in enumerate((260,800,1360))]
    [(car54(c,x,1000,.86,h,1),pp(c,'lm%d'%i,t,x+262,1030,.95,ST[j],-1,curious=.6,lean=(.02,(B+.3+.3*i,.6,.36)),arm=((40,-20),(B+.3+.3*i,.6,(98,-86))))) for i,(x,h,j) in enumerate(((400,'B8433E',3),(1330,'4E8A8A',4)))]
    T_(c,'MOST OF THE MARKS WERE OLD',t-.2 if T<b else -1,72);T_(c,'NOW EVERYBODY WAS LOOKING',T-b,76,bg=YE);rl(c)
# ================================================================ 9 Brown Mountain
card(ve(11)+.95,9)
@shot(v(12)-.2)
def ridge9(c,t,T):
    b=wd(12,'called Brown')-.1;nightm(c,t,640);[rlight(c,x+6*sin(t*.5+i),y,4.5,sm((t-1.-.5*i)/.6)*(.7+.3*sin(t*1.3+i*2))) for i,(x,y) in enumerate(((620,520),(1010,505),(1330,540),(840,548)))]
    porch(c,t);[pp(c,'na%d'%i,t,x,g,s,NCF[i],f,curious=.8,awe=(0.,(1.2+.3*i,.5,.5)),arm=((40,-20),(1.4+.5*i,.5,q)),gaze=(1,-.5)) for i,(x,g,s,f,q) in enumerate(((420,1040,1.36,1,(112,-122)),(720,1046,1.28,1,(60,-60)),(1560,1044,1.34,-1,(74,-90))))]
    T_(c,'NORTH CAROLINA',t-.2 if T<b else -1,76);T_(c,'BROWN MOUNTAIN',T-b,84,bg=YE);rl(c)
@shot(v(13)-.2)
def trains9(c,t,T):
    nightm(c,t+5,560,60);rect(c,-20,800,1960,400,'101C3A');rect(c,-20,792,1960,14,'5A5468');[rect(c,i*70-20,806,40,10,'33304A') for i in range(29)];x=lerp(-260,520,sm(t/5.4));loco(c,x,794,.40,t);label(c,'A HEADLIGHT REACHES FAR AT NIGHT',1080,985,T-wd(13,'because'),54);T_(c,'TRAINS SEEMED A GOOD EXPLANATION',t-.2,64,bg=YE);rl(c,y=60 if 0 else 1010,x=300)
@shot(v(14)-.2)
def flood9(c,t,T):
    b=wd(14,'and people said')-.1;B=b-T+t;nightm(c,t+9,560,60);[rlight(c,x,y,5,sm((T-b-.35*i)/.6)*(.75+.25*sin(t*1.3+i))) for i,(x,y) in enumerate(((420,452),(640,436),(1010,446),(850,466)))]
    station9(c,t);rect(c,-20,850,1960,300,'2A3350');rect(c,1060,846,900,20,'6E6078');rect(c,-20,880,1080,300,'33507A')      # water beside the platform, no height is claimed
    [c.drawPath(poly(spline([(i*190%1040-20+18*sin(t*1.2+i),905+(i*53)%160),(i*190%1040+50+18*sin(t*1.2+i),896+(i*53)%160),(i*190%1040+120+18*sin(t*1.2+i),905+(i*53)%160)],8),False),ln('7F9CC4',5,.7)) for i in range(13)];[c.drawPath(ell(260+q+30*sin(t*.4),930+z,60,8),pt('8A6A4A')) for q,z in((0,0),(330,50))]
    pp(c,'ag',t,1240,1000,1.24,cl('3E4A6A','2A3148','6A5A4A','F0BFA0',hk='police',hat='3E4A6A',band='E8C27A',mo='6A5A4A'),-1,sad=.5,curious=(0.,(B,.5,.9)),awe=(0.,(B+.4,.5,.6)),arm=((40,-20),(B+.3,.5,(108,-124))),hold=None);board9(c,1610,650)
    T_(c,'1916: A FLOOD STOPS THE TRAINS',t-.2 if T<b else -1,68);T_(c,'PEOPLE STILL REPORT LIGHTS',T-b,72,bg=YE);rl(c,x=300)
def board9(c,x,y):rr(c,x-120,y-70,250,140,8,pt('23283E'));text(c,'NO TRAINS',x+5,y+4,56,'FFE9B8');text(c,'LINE FLOODED',x+5,y+46,36,'C9D2DA')
@shot(v(15)-.2)
def sci9(c,t,T):
    b=wd(15,'with a telescope')-.1;B=b-T+t;nightm(c,t,560);[rlight(c,x,y,4.5,.8) for x,y in((1180,455),(1420,470))];rect(c,-20,860,1960,300,'1E2C48');[c.drawPath(poly(spline([(i*233%1900,900+(i*41)%150),(i*233%1900+9,880+(i*41)%150),(i*233%1900+20,900+(i*41)%150)],6),False),ln('2E4266',6)) for i in range(20)]
    [c.drawLine(x,820,x+d,1030,ln('8A6A4A',12)) for x,d in((330,-30),(700,30))];G(c,515,820,1.);c.drawPath(poly([(-260,-16),(260,-16),(290,16),(-290,16)]),pt('A8784A'));c.drawPath(poly([(-190,-15),(190,-15),(216,12),(-216,12)]),pt('F2E6C4'));c.drawPath(poly(spline([(-170,4),(-60,-8),(40,6),(180,-6)],12),False),ln('8AA06A',4));[c.drawPath(ell(q,-14,22,12),pt('8E8A96')) for q in(-176,178)];c.restore();G(c,650,804,.7);o4(c);c.restore();glow(c,650,760,240+26*sin(t*5.)+14*sin(t*8.3),'FFC86A',.33+.06*sin(t*6.1));fog(c,t*2.2,690,.32,'8FA0CC')
    scope9(c,1240,1020,1.36,-14);pp(c,'sc',t,930,1034,1.36,SCI,1,w=None,focus=.6,curious=(0.,(B,.5,.6)),head=(0.,(.7,.5,.12),(1.7,.5,-.05)),lean=(.02,(B,.6,.13)),arm=((60,-50),(.5,.5,(92,-30)),(1.8,.5,(60,-60)),(B-.1,.5,(96,-112))),gaze=(1,-.3))
    T_(c,'1922: A GOVERNMENT SCIENTIST ARRIVES',t-.2 if T<b else -1,62);T_(c,'A TELESCOPE AND A MAP',T-b,74,bg=YE);rl(c)
@shot(v(16)-.2)
def moves9(c,t,T):
    b=v(17)-.1;B=b-T+t;k=sm((T-b)/.5);nightm(c,t,560);dx=60*sin(t*.9);rlight(c,1010+dx*(1-k),452+14*sin(t*1.3)*(1-k),7,1.);rect(c,-20,860,1960,300,'1E2C48')
    [pp(c,'mo%d'%i,t,x,1030,1.34,NCF[j],1,awe=(.4,(B+.4,.5,0.)),curious=(.6,(B+.5,.5,1.)),arm=((40,-20),(.4+.3*i,.4,(112,-128)),(B+.6,.5,(50,-50))),gaze=(1,-.5)) for i,(x,j) in enumerate(((300,2),(560,0)))]
    if T<b:c.drawPath(poly(spline([(900,392),(1010,372),(1120,392)],16),False),ln('FFFFFF',8,.8));arrow(c,(1090,384),(1140,402),'FFFFFF',1.,10);label(c,'WHAT THEY SAW',1010,310,t-.7,50)
    else:
        u=T-b;lens(c,1360,560,290,lambda c:(rect(c,1000,200,800,720,'0D1838'),c.drawPath(poly([(1000,700),(1700,680),(1700,940),(1000,940)]),pt('16264A')),rlight(c,1360,560,15,1.),c.drawLine(1060,560,1330,560,ln('8FB0E8',4)),c.drawLine(1390,560,1660,560,ln('8FB0E8',4)),c.drawLine(1360,260,1360,530,ln('8FB0E8',4)),c.drawLine(1360,590,1360,860,ln('8FB0E8',4))),back(u/.4),'C9973E');label(c,'IN THE TELESCOPE',1360,905,u-.4,50)
    T_(c,'“I SEE IT MOVE”' if 0 else 'TWO PEOPLE ARE SURE: IT MOVES',t-.2 if T<b else -1,68);T_(c,'IT STANDS PERFECTLY STILL',T-b,76,bg=YE);rl(c,x=300)
@shot(v(18)-.2)
def map9(c,t,T):
    c.drawPaint(pt('6E4A34'));[rect(c,-20,i*150,1960,6,'5E3E2C') for i in range(8)];G(c,830,590,1.,-.6);rr(c,-620,-370,1260,770,8,pt(NV,.3));rr(c,-632,-384,1260,770,8,pt('F2E6C4'))
    c.drawPath(smooth([(-430,-130),(-200,-190),(80,-180),(330,-120),(380,-60),(100,-40),(-240,-50),(-440,-70)],80),pt('CFC79A'));[c.drawPath(smooth([(lerp(-20,x,z),lerp(-115,y,z)) for x,y in((-430,-130),(-200,-190),(80,-180),(330,-120),(380,-60),(100,-40),(-240,-50),(-440,-70))],80),ln('A89A6A',4)) for z in(1.,.7,.4)];text(c,'BROWN MOUNTAIN',-20,-104,40,'6A5A34');c.drawPath(poly(spline([(-620,250),(-300,180),(60,240),(300,150),(620,200)],30),False),ln_('5A5468',9,(18,10)));c.drawPath(poly(spline([(-620,60),(-260,90),(120,60),(620,40)],30),False),ln('B98A5E',9))
    O=(-90,318);c.drawCircle(*O,14,pt('2F5E7A'));text(c,'TELESCOPE',O[0]+20,O[1]+48,32,'2F5E7A',al='l');L=[(-440,76,0),(-160,80,0),(150,60,0),(420,48,0),(560,46,0),(-430,206,1),(-40,226,1),(330,146,1),(-300,-10,2),(470,-170,3)];n=max(0,(t-.3)*3.2)
    for i,(x,y,k) in enumerate(L):
        e=sm(n-i)
        if e>0:c.drawLine(*O,lerp(O[0],x,e),lerp(O[1],y,e),ln('2F5E7A',3,.55));z=back((n-i-.7)/.5);z>0 and (c.drawCircle(x,y,22*z,pt(NV)),c.drawCircle(x,y,17*z,pt(SHARE[k][2])))
    RL=spline([(-620,250),(-300,180),(60,240),(300,150),(620,200)],30);RD=spline([(-620,60),(-260,90),(120,60),(620,40)],30)
    for P,h,o,z in((RL,'6FC3E8',0.,.075),(RL,'6FC3E8',.5,.075),(RD,'FFB640',.2,.1),(RD,'FFB640',.7,.1)):q=((t*z+o)%1)*(len(P)-1);j=int(q);a,b_=P[j],P[min(j+1,len(P)-1)];X,Y=lerp(a[0],b_[0],q-j),lerp(a[1],b_[1],q-j);glow(c,X,Y,56,h,.75);rr(c,X-20,Y-9,40,18,8,pt(NV));c.drawCircle(X+16,Y,7,pt('FFF3C0'))
    c.restore();T_(c,'LIGHT BY LIGHT',t-.15 if T<v(19)-.1 else -1,76)
    y=330
    for i,(s,p,h) in enumerate(SHARE):
        a=(wd(19,'Almost'),wd(19,'and about'),wd(20,'stationary'),wd(20,'and brush'))[i];u=T-a;k=back(u/.3)
        if k>0:G(c,1690,y+i*150+10,k);rr(c,-206,-62,420,128,18,pt(NV,.35));rr(c,-212,-68,420,128,18,pt('FFFFFF'));c.drawCircle(-160,-4,30,pt(NV));c.drawCircle(-160,-4,24,pt(h));text(c,s,-112,-8,min(46,46*180/font(46).measureText(s)) if 0 else (46 if len(s)<8 else 36),NV,al='l');text(c,('ALMOST HALF','ABOUT A THIRD','ABOUT A TENTH','ABOUT A TENTH')[i],-112,36,32,'46507A',al='l');c.restore()
    T_(c,'OF THE LIGHTS HE MEASURED',T-v(19)+.1,66,bg=YE);rl(c,s='SIMPLIFIED MAP',x=300)
@shot(v(21)-.2)
def made9(c,t,T):
    b=wd(21,'but the ones')-.1;B=b-T+t;nightm(c,t,620,80);d=wd(21,'or by fire')-.1
    if T<b:[rlight(c,x,y,4.5,.7+.3*sin(t+i)) for i,(x,y) in enumerate(((560,500),(1010,486),(1350,520)))];c.save();scope9(c,1160,1020,1.36,-14);pp(c,'s2',t,860,1034,1.36,SCI,1,curious=.6,head=(0.,(1.,.4,.06),(1.6,.4,-.06),(2.3,.4,0.)),arm=((90,-104),(1.,.5,(50,-40))));c.restore()
    else:
        u=T-b;x=lerp(330,760,sm(u/6));c.save();c.clipRect(skia.Rect.MakeXYWH(-20,560,1960,560));loco(c,x-420,850,.17,u,1,1.);c.restore();rect(c,-20,850,1960,8,'5A5468');rect(c,-20,940,1960,200,'33405E');[(G(c,lerp(a,z,sm(u/6)),985,.2),car22(c),c.restore()) for a,z in((1100,1560),(700,1160))];house9(c,1650,850,.42);G(c,1240,850,1.);fire(c,0,0,.5,t,sm((T-d+.4)/.5)) if T>d-.4 else None;T>d-.4 and steam(c,0,-60,t,7,26,300,.35,1.,3,dr=60,h='8A92B4');c.restore();[label(c,s,x,y,T-a,52) for s,x,y,a in(('TRAINS',330,672,b+.2),('CARS',575,1018,b+.6),('HOUSES',1650,560,b+1.),('FIRES',1240,690,d))]
    T_(c,'HE COULDN’T EXPLAIN EVERY LIGHT EVER SEEN',t-.2 if T<b else -1,58);T_(c,'BUT HE FOUND THE CAUSE OF THESE',T-b,64,bg=YE);rl(c,x=300,y=1030)
def car22(c):
    c.drawPath(poly([(330,-170),(1500,-300),(1500,60),(330,-120)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(330,0),skia.Point(1500,0)],[col('FFF1C0',.6),col('FFF1C0',0)])));rect(c,-300,-420,330,250,'2A3050');rect(c,-320,-440,400,26,'1A1E38');rect(c,30,-250,290,130,'2A3050');rect(c,-330,-170,680,60,'2A3050');[c.drawCircle(q,-70,72,ln('8E99B8',18)) for q in(-210,230)]
def house9(c,x,g,s):G(c,x,g,s);rect(c,-200,-240,400,240,'3A3450');c.drawPath(poly([(-240,-230),(0,-400),(240,-230)]),pt('262238'));[rr(c,q,-170,80,80,4,pt('FFD98A')) for q in(-150,70)];c.restore()
# ================================================================ 8 Los Angeles
card(ve(21)+.95,8)
@shot(v(22)-.2)
def alarm8(c,t,T):
    b=wd(22,'an air raid')-.1;B=b-T+t;u=T-b;room(c,t,'2A3050','2E3558','1E2238',850,200);window_(c,1230,200,330,380,lambda c:(rect(c,1220,190,350,400,'0E1430'),skyline(c,640,'070A1C',.8*(1-sm((u-2.2)/.8)),t)),'4A3E4A');bed8(c,620,1000,1.7,'5E6E9A')
    # awake: the two sit up behind the blanket
    c.save();c.clipRect(skia.Rect.MakeXYWH(200,0,900,780));k=sm((u-.1)/.8)
    for i,(x,q) in enumerate(((470,LA[0]),(690,LA[1]))):c.save();c.translate(0,250*(1-k));pp(c,'be%d'%i,t,x,1130,1.5,q,1,shade=False,awe=(0.,(B+.3,.4,.9)),head=(0.,(B+1.2,.5,-.05)),gaze=(1,-.4));c.restore()
    c.restore();G(c,620,1000,1.7);rr(c,-120,-140,338,72,18,pt('5E6E9A'));rr(c,-216,-134,440,50,14,pt('5E6E9A'));c.restore()
    table(c,1010,1130,800,1000,'5E4034');G(c,1070,788,1.);rect(c,-7,-70,14,70,'C9973E');c.drawPath(poly([(-44,-60),(44,-60),(26,-128),(-26,-128)]),pt('FFE3A0' if u>.9 and u<3. else '6A6478'));c.restore();q=sm((u-.9)/.5)*(1-sm((u-2.4)/.6));q>0 and glow(c,1070,700,420,'FFD98A',.35*q)
    [echo(c,1395,300,(u*.45+i*.33)%1,300,'FFFFFF',8,1) for i in range(3)] if u>0 else 0;T_(c,'LOS ANGELES · FEBRUARY 1942',t-.2 if T<b else -1,70);T_(c,'AN AIR RAID ALARM',u,84,bg=YE);rl(c)
@shot(v(23)-.2)
def drill8(c,t,T):
    b=wd(23,'and the city')-.1;B=b-T+t;room(c,t,'5A5E78','62667F','3E3A48',850,200)
    if T<b:tcal(c,960,560,t)
    else:
        window_(c,1210,190,380,430,lambda c:(rect(c,1200,180,400,450,'141B3E'),skyline(c,680,'0A0E24',.7,t),grad_(c,1200,180,400,lerp(0,450,sm((T-b-.6)/1.4)),'23202E','23202E')),'4A3E4A');pp(c,'dr1',t,980,1010,1.4,LA[0],1,focus=.7,arm=((60,-60),(B+.4,.4,(112,-150)),(B+1.6,.8,(112,-70))));pp(c,'dr2',t,560,1010,1.36,LA[1],1,smile=.5,arm=((60,-60),(B+.8,.5,(80,-100))),hold=hk(lambda c:rr(c,-4,-18,64,26,8,pt('C9D2DA')),1))
    T_(c,'AT WAR FOR LESS THAN THREE MONTHS',t-.2 if T<b else -1,64);T_(c,'EVERYBODY HAD PRACTICED FOR THIS',T-b,66,bg=YE);rl(c)
def tcal(c,x,y,t):[cal(c,x+(i-1.5)*360,y,1.12,s,m,back((t-.3-.35*i)/.35),'B8433E' if i==0 else '3E5A8A') for i,(s,m) in enumerate((('WAR','DEC 1941'),('1','JANUARY'),('2','FEBRUARY')))] if 0 else [cal(c,x+(i-1)*400,y,1.25,s,m,back((t-.3-.4*i)/.35),h) for i,(s,m,h) in enumerate((('WAR','DEC 1941','B8433E'),('1942','JANUARY','3E5A8A'),('1942','FEBRUARY','3E5A8A')))]
@shot(v(24)-.2)
def dark8(c,t,T):
    b=wd(24,'and wardens')-.1;B=b-T+t;lasky(c,t);stars(c,t,60);G(c,0,0)
    for i,(x,w,h) in enumerate(((180,360,430),(600,400,360),(1080,460,470),(1600,460,390))):
        k=('2E3354','353A5E','2A2F50','383C60')[i];rect(c,x-w/2,860-h,w,h,k);rect(c,x-w/2-10,860-h-14,w+20,18,dk(k,.3))
        for r in range(3):
            for q in range(int(w//110)):z=(i*5+r*3+q*7)%9;e=1-sm((t-.3-.22*z)/.5);X,Y=x-w/2+34+q*110,860-h+44+r*112;rr(c,X,Y,56,70,3,pt(mixc('191C34','FFD98A',e)))
    c.restore();rect(c,-20,860,1960,30,'4A4E68');rect(c,-20,890,1960,300,'262A44')
    for i,(x,f,d) in enumerate(((-160,1,560),(2080,-1,620))):pp(c,'wa%d'%i,t,x,1030+8*i,1.26,WARD if i==0 else {**WARD,'jac':'5A4A44','mo':'4A3226'},f,w=(0,d,.1+max(0,B-1.2),B+1.8),focus=.6,arm=((74,-40),),hold=tdown)
    T_(c,'THE WINDOWS GO DARK',t-.2 if T<b else -1,76);T_(c,'WARDENS WATCH THE STREETS',T-b,72,bg=YE);rl(c)
def tdown(c,h1,h2):a=np.array(h1,float);c.drawPath(poly([(a[0]+34,a[1]+2),(a[0]+190,a[1]+215-40),(a[0]+40,a[1]+215-40)]),pt('FFF1C0',.20));c.save();c.translate(a[0]+4,a[1]);c.rotate(52);rr(c,-8,-8,44,16,5,pt('8E99A8'));c.restore()
@shot(v(25)-.2)
def beams8(c,t,T):
    lasky(c,t);stars(c,t,70);clouds(c,t,6,170,h='2E3660',a=.8,n=6);[beam8(c,x,850,-pi/2+a+.20*sin(t*.42+i*1.4),1250,.04,.95*sm((t-.35-.55*i)/.8)) for i,(x,a) in enumerate(((280,.38),(760,-.10),(1230,.16),(1690,-.42)))];skyline(c,880);rect(c,-20,876,1960,300,'070A1C');T_(c,'SEARCHLIGHTS CROSS THE SKY',t-.2,74,bg=YE);rl(c)
@shot(v(26)-.2)
def hall8(c,t,T):
    b=wd(26,'as if')-.1;room(c,t,'3A3E5A','40456A','23263C',850,200);sh_=2.2*sin(t*19)*max(0,sin(t*2.3))**4;rect(c,560,300+sh_,760,18,'6E4A40');[(rr(c,600+i*92,300+sh_-h,58,h,6,pt(k))) for i,(h,k) in enumerate(((90,'8AA0C4'),(64,'C98A5E'),(110,'7A9A86'),(74,'D9C08A'),(96,'A87A8A'),(60,'8AA0C4'),(84,'C98A5E')))];[c.drawCircle(600+(i*97)%700,330+((t*70+i*61)%420),3.5,pt('D9D2C4',.6*(1-((t*70+i*61)%420)/420))) for i in range(26)]
    glow(c,960,760,520,'FFD98A',.16);pp(c,'h1',t,800,1010,1.4,LA[0],1,awe=.5,sad=.4,lean=.08,arm=((108,-86),),gaze=(1,-.6));pp(c,'h2',t,1080,1010,1.34,LA[1],-1,fear=.45,sad=.5,lean=.10,arm=((74,-120),),head=(.10,(1.5,.5,.02)));T_(c,'THE CITY’S DEFENSES ANSWER',t-.2 if T<b else -1,70);T_(c,'AS IF AN ATTACK HAD BEGUN',T-b,74,bg=YE);rl(c)
@shot(v(27)-.2)
def navy8(c,t,T):
    b=v(28)-.1;B=b-T+t;lasky(c,t,.9);skyline(c,800,'4A5478');rect(c,-20,796,1960,60,'8A8494');room_=0;rect(c,-20,850,1960,300,'5A4E5E')
    pp(c,'of',t,470,1010,1.4,OFC,1,focus=.4,head=(0.,(1.2,.4,.07),(2.2,.4,-.05),(3.4,.4,.06),(B+1.,.4,-.05),(B+2.2,.4,.05)),arm=((60,-50),(.5,.4,(104,-80)),(1.7,.5,(80,-46)),(2.9,.5,(108,-96)),(B+.3,.5,(84,-50)),(B+1.6,.5,(106,-92))));tpaper(c,1200,580,900,620,[('Night of February 1942',58),None,('Navy: a false alarm.',74,None,'FFE38A','a false alarm.',wd(27,'false')-T+t),None]+([('Enemy aircraft over the city:',58),('not confirmed',86,'A8432E')] if T>wd(28,'was never')-.2 else [('Enemy aircraft over the city:',58)] if T>b else []),9.,back((t-.1)/.35),-1.);T_(c,'WHAT THE NAVY LATER SAID',t-.2 if T<b else -1,66);T_(c,'NO ENEMY AIRCRAFT CONFIRMED',T-wd(28,'was never')+.1,70,bg=YE)
# ================================================================ 7 The Dark Day
card(ve(28)+.95,7)
@shot(v(29)-.2)
def fade7(c,t,T):
    b=wd(29,'and then')-.1;B=b-T+t;k=sm((T-b)/2.8);green7(c,t,k*.85);[sh(c,x+90*(1-k),g+6,150,.20*(1-k)) for x,g in((420,1000),(1330,1010))]
    pp(c,'c1',t,420,1000,1.24,COL[0],1,smile=(.5,(B,.4,0.)),curious=(0.,(B+.2,.5,1.)),awe=(0.,(B+1.4,.6,.7)),gaze=((1,0),(B,.5,(1,-1.))),head=(0.,(B+.2,.6,-.10)),arm=((50,-40),(B+1.2,.5,(70,-130))));pp(c,'c2',t,1330,1010,1.2,COL[1],-1,smile=(.5,(B+.4,.4,0.)),curious=(0.,(B+.5,.5,1.)),gaze=((1,0),(B+.4,.5,(1,-1.))),head=(0.,(B+.5,.6,-.10)),arm=((60,-40),))
    G(c,1330,1010,1.2);c.restore();T_(c,'NEW ENGLAND · MAY 19, 1780',t-.2 if T<b else -1,70);T_(c,'THE LIGHT FADES IN THE MORNING',T-b,68,bg=YE);rl(c)
@shot(v(30)-.2)
def noon7(c,t,T):
    room7(c,t);window_(c,500,190,300,360,lambda c:(sky(c,[(180,'5E4418'),(380,'7E5C20'),(520,'8E6A28')]),wavy(c,520,'3E3014',8,.01,0.)),'4A3420');longclock(c,1010,860,1.5,t)
    lk=sm((t-1.4)/.4);pp(c,'ca',t,400,1010,1.36,COL[1],1,shade=False,focus=.5,smile=.3,arm=((70,-70),(.5,.5,(104,-96)),(1.9,.6,(60,-50))),hold=hk(lambda c:(c.drawLine(0,0,34,-22,ln('C9A878',5)),(1.0<t<1.95) and c.drawCircle(37,-26,7,pt('FFD24B'))),1));table(c,150,760,800,1030,'6E4A2E');candle(c,590,788,1.3,t,lk)
    rect(c,1230,792,540,18,'D9A868');pp(c,'pl',t,1700,1010,1.36,COL[2],-1,shade=False,focus=.7,lean=(.18),arm=tuple([(96,-34)]+[(q*.6,.55,(70 if i%2 else 104,-34)) for i,q in enumerate(range(1,14))]),hold=hk(lambda c:(rr(c,-62,-2,84,24,5,pt('8A5A34')),rr(c,-20,-16,18,18,5,pt('6E4426'))),-1));[c.drawPath(poly(spline([(1290+i*46,790),(1300+i*46,772),(1316+i*46,776),(1308+i*46,788)],8),False),ln('F0CE98',5)) for i in range(min(6,int(t*1.6)))];table(c,1160,1840,820,1030,'6E4A2E')
    T_(c,'NOON, AND CANDLES ARE BURNING',t-.2,70,bg=YE);rl(c)
def coop7(c,X0=1240):
    rect(c,X0,520,420,400,'5E4426');[c.drawLine(X0,540+34*i,X0+420,540+34*i,ln('4A351C',4)) for i in range(12)];c.drawPath(poly([(X0-40,530),(X0+210,400),(X0+460,530)]),pt('38290F'));rr(c,X0+30,700,150,170,6,pt('1E160A'));rect(c,X0+20,866,170,12,'7A5A34');c.drawPath(poly([(X0+34,872),(X0-330,1006),(X0-318,1026),(X0+48,892)]),pt('8A683E'));[c.drawLine(X0+20-q*52,882+q*19.2,X0+30-q*52,896+q*19.2,ln('5E4426',6)) for q in range(1,7)]
@shot(v(31)-.2)
def hens7(c,t,T):
    b=wd(31,'and night')-.1;green7(c,t+3,.85);X0=1240;coop7(c,X0)
    for i in range(4):
        u=(t*.33-.24*i+.45);u=max(-.6,u);x=lerp(X0-330,X0+86,u) if u>0 else X0-330+u*600;y=lerp(1010,872,min(1,u)) if u>0 else 1010+4*i
        if u<.93:hen(c,x,y,1.25,t+i*.3,1,('B8643E','E9DCC4','8A5A3E','C98A4E')[i],1.)
        elif u<1.12:c.save();c.clipRect(skia.Rect.MakeXYWH(X0+30,700,150,170));hen(c,x,870,1.25,t,1,('B8643E','E9DCC4','8A5A3E','C98A4E')[i],1.);c.restore()
    owl(c,X0+300,452,1.15,t,abs(sin(t*3)) if T>b else 0);T>b and [echo(c,X0+320,380,((T-b)*.5+.5*i)%1,190,'F4E3B8',7,1,-70,10) for i in(0,1)]
    pp(c,'he',t,470,1010,1.26,COL[2],1,curious=.8,awe=(0.,(1.4,.5,.6)),head=(0.,(1.6,.6,-.08)),arm=((40,-20),(1.,.5,(80,-70))));T_(c,'THE CHICKENS GO TO BED',t-.2 if T<b else -1,76);T_(c,'NIGHT BIRDS START TO SING',T-b,72,bg=YE);rl(c)
@shot(v(32)-.2)
def why7(c,t,T):
    b=v(33)-.1;d=wd(33,'that it was')-.1;B=b-T+t;green7(c,t+7.17,.85);bk=lambda c:(rr(c,-8,-34,58,46,4,pt('4A2A22')),rect(c,-2,-30,46,38,'F0E4C8'),rect(c,20,-32,5,42,'C9973E'))
    # the same green, the same man, the same coop as before; the one with the book comes walking
    coop7(c);owl(c,1540,452,1.15,t+4.17,0)
    pp(c,'w8',t,470,1010,1.26,COL[2],1,curious=(.8,(B,.4,.9)),awe=(.6,(.6,.5,.1)),head=(-.08,(.8,.5,0.),(B+.3,.5,-.12)),gaze=((1,0),(B,.5,(1,-1))),arm=((80,-70),(.8,.5,(40,-20)),(B+.5,.5,(80,-140)),(B+2.6,.5,(108,-120))))
    pp(c,'w7',t,2040,1016,1.36,COL[3],-1,w=(0,560,0.,2.3),sad=.2,fear=.2,hold=hk(bk,-1),arm=((76,-70),(2.3,.5,(90,-86))),gaze=((1,-.6),(B,.5,(1,0))))
    T<b and label(c,'A SIGN FROM THE BIBLE?',1230,300,T-wd(32,'a sign'),60);label(c,'SMOKE FROM FAR AWAY?',560,300,T-d,60,bg=YE);T_(c,'WHAT IS HAPPENING?',t-.2 if T<v(34)-.1 else -1,74);T_(c,'AN IDEA IS NOT PROOF',T-v(34)+.1,78,bg=YE);rl(c)
@shot(v(35)-.2)
def scar7(c,t,T):
    a=wd(35,'scars');r_=ve(35)-.9;b=v(36)-.35;d=v(37)-.1;c.drawPaint(pt('4E6A6E'));[rect(c,-20,i*170,1960,7,'466064') for i in range(8)];rr(c,212,202,790,808,30,pt(NV,.28));rr(c,200,190,790,808,30,pt('F4EBD6'))
    X,Y,R=595,585,322;ringslab(c,X,Y,R,1.,sm((T-a)/.8));q=(X+R*.96*11/17*cos(-.3),Y+R*.96*11/17*sin(-.3))
    if T<d:label(c,'A SCAR FROM A FIRE',1330,330,T-a-.3,66,bg=YE);T>a+.3 and arrow(c,(1080,350),(q[0]+30,q[1]-10),NV,sm((T-a-.3)/.5),14);label(c,'1780',1330,590,T-b,150,bg=YE)
    else:u=T-d;tpaper(c,1370,600,620,560,[('May 19, 1780',66),None,('It is dark at noon.',58),('People light candles.',58),('Is it smoke?',58,None,'FFE38A','Is it smoke?',1.6)],u-.2,back(u/.35),1.2);label(c,'THE TREES: 1780',595,215,u,56);label(c,'THE OLD STORIES',1370,270,u-.3,56)
    label(c,'ENLARGED DIAGRAM · DRAWN BY US',595,990,9.,42)
    pp(c,'rs7',t,1790,1014,1.2,cl('E8ECF0','3A4666','4A3226','E9B592'),-1,curious=.6,arm=((40,-20),(1.2,.5,(76,-120)),(3.,.5,(50,-50)),(4.6,.5,(78,-116)),(d-T+t+.3,.5,(44,-30)),(d-T+t+1.6,.5,(70,-104))),head=(0.,(2.2,.5,.07),(3.6,.5,-.03),(5.4,.5,.05)));T_(c,'SOME TREES REMEMBER A FIRE',t-.2 if T<r_ else -1,70);T_(c,'TREE RINGS CAN DATE FIRE SCARS',T-r_ if T<d else -1,68);T_(c,'2007: RESEARCHERS COMPARE THE TWO',T-d,64,bg=YE)
@shot(v(38)-.2)
def ont7(c,t,T):
    b=wd(38,'and some of')-.1;e=v(39)-.1;m=Mp(-76.2,43.6,74.,900,590);usmap(c,m,'D9C79A','7FA9B8','CFCBA8')
    [cloud(c,(i*820+t*62+200)%2400-240,y,s_,'DCE8EC',.8,i) for i,y,s_ in((0,930,170),(1,900,150),(2,940,140))]
    c.drawPath(poly(spline([m(-74.7,45.0),m(-76.4,44.2),m(-79,43.45)],10),False),ln_('8A7A4E',5,(16,12)));F_=[(-79.6,44.7),(-77.9,45.1),(-78.8,45.5)];R_=[(-76.3,42.0)] if 0 else []
    for i,(lo,la) in enumerate(F_):p=m(lo,la);k=back((T-(wd(38,'Trees') if 0 else b)-.2*i)/.35);k>0 and (glow(c,p[0],p[1]-20,70*k,'FF8A2E',.5),fire(c,p[0],p[1],(.42+.05*sin(t*4+i))*k,t*1.3+i))
    if T<b:[(lambda p,k:k>0 and (G(c,p[0],p[1]-8*abs(sin(t*2.6+lo)),.19*k,14*sin(t*2.2+lo)),ringslab(c,0,0,200,1.,1.),c.restore()))(m(lo,la),back((t-.4-.3*i)/.35)) for i,(lo,la) in enumerate(F_)]
    k=sm((T-e)/2.6)
    if T>e:
        A_,Z_=m(-78.8,44.9),m(-71.2,42.6)
        for i in range(26):u=k*((i*.137)%1);x,y=lerp(A_[0],Z_[0],u),lerp(A_[1],Z_[1],u);c.drawPath(ell(x+46*sin(i*2.1+t*1.5),y+34*cos(i*1.7)+16*sin(t*1.3+i),62+60*u+8*sin(t*2+i),28+30*u),pt('6A5838',.24*sm(k*3)))
    label(c,'SOUTHERN ONTARIO, CANADA',int(m(-78.4,46.5)[0])+60,int(m(-78.4,46.5)[1])+20,T-b,54);city(c,m,-71.4,42.7,'NEW ENGLAND',t-.2,120,70,54);T_(c,'TREES THAT BURNED IN 1780',t-.2 if T<e else -1,72);T_(c,'MOST LIKELY: SMOKE',T-e,84,bg=YE);rl(c,s='SIMPLIFIED MAP, PLACES APPROXIMATE',x=1560)
