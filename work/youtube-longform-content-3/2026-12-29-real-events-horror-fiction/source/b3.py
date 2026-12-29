from h14 import *
from parts import part,spot
import ending
from fx import flakes
from b1 import tenshelf,tenmark
# ================================================================ 3 Baychimo
card(ve(67)+.95,3)
def bay(c,x,y,L,lit=0.,ice=0.,a=1.):
    """a cargo steamer, 70 m long: 10 units are one metre. y = the ice line"""
    c.save()
    if a<1:c.saveLayerAlpha(None,int(255*a))
    G(c,x,y,L/700.)
    for q in(-190,190):c.drawPath(tube([(q,-70),(q,-300)],[6,4],4),pt('4A4048'));c.drawLine(q,-110,q-88,-210,ln('6A5A58',5));c.drawLine(q,-110,q+88,-210,ln('6A5A58',5));c.drawLine(q,-290,q-88,-210,ln('3A3440',2));c.drawLine(q,-290,q+88,-210,ln('3A3440',2))
    c.drawLine(-190,-296,190,-296,ln('3A3440',2));rect(c,-86,-136,172,70,'E6DFD0');rect(c,-100,-160,120,30,'D6CDBC');rect(c,-104,-166,130,8,'6A5A58');[rr(c,-76+i*30,-122,16,16,3,pt('FFD98A' if lit>0 else '46526A')) for i in range(6)];rect(c,38,-226,34,92,'8A4038');rect(c,38,-226,34,16,'2A2834')
    fill(c,poly([(-346,-92),(-286,-92),(-280,-74),(252,-74),(262,-102),(352,-108),(334,-50),(322,4),(-296,4),(-318,-30),(-340,-60)]),'2E3248',6,.2);rect(c,-290,-74,560,6,'C9C0B0');rect(c,-316,-14,648,18,'7A3A36')
    ice>0 and (c.drawPath(smooth([(-350,-86),(-200,-90-16*ice),(0,-168*min(1,ice)-6),(90,-150*min(1,ice)),(230,-84-10*ice),(352,-104-8*ice),(340,-84),(200,-66),(60,-66-50*ice),(-60,-66-50*ice),(-300,-70)],70),pt('F4F8FC',.55+.4*ice)),[c.drawPath(poly([(q,-70),(q+16,-70),(q+8,-70+30*ice+(i%3)*10*ice)]),pt('E9F2F8')) for i,q in enumerate(range(-280,280,34))])
    c.restore();a<1 and c.restore();c.restore()
def icef(c,t,hor=500,mist=0.,st=0.,seed=1):
    a,b=('B9CCDA','DCE7EE') if st<=0 else (mixc('B9CCDA','6A7890',st),mixc('DCE7EE','8E9CB0',st));sky(c,[(0,dk(a,.12)),(200,a),(380,b)]);rect(c,-20,hor,1960,600,mixc('EDF3F7','A9B8C8',st));wavy(c,hor+2,mixc('DDE8EF','9AAABC',st),5,.012,seed)
    for i in range(16):y=hor+16+(i/15)**2*520;x=(i*397+seed*131)%1900;w=60+i*22;c.drawPath(poly([(x,y),(x+w*.4,y-5-i*1.5),(x+w,y-2),(x+w*.8,y+5+i)]),pt(mixc('CFDEE8','8E9EB2',st)))
    [c.drawPath(poly(spline([(x0,hor+20),(x0+90*d,hor+120),(x0+40*d,hor+260),(x0+240*d,hor+600)],14),False),ln(mixc('BCD0DD','8090A6',st),5)) for x0,d in((180,1),(1720,-1))]
def pressr(c,x0,x1,y,s=1.):
    """broken ice pushed up against the ship"""
    for i,x in enumerate(np.arange(x0,x1,34*s)):h=(18+(i*37)%26)*s;c.drawPath(poly([(x,y+10*s),(x+8*s,y-h),(x+30*s,y-h*.7),(x+44*s,y+12*s)]),pt(('F6FAFC','D9E6EE','E9F1F6')[i%3]))
@shot(v(68)-.2)
def stuck3(c,t,T):
    b=wd(68,'got stuck')-.1;icef(c,t,470);k=sm((T-b)/2.2);bay(c,920,640,1120,1.);pressr(c,350,1500,648,1.1+.4*k)
    [dot_man(c,x+(12*sin(t*.7+i)),y,s,h_,t,0,step=t*3*(i%2)+i) for i,(x,y,s,h_) in enumerate(((430,690,.40,'3E5A7A'),(520,706,.42,'8A4A3E'),(980,700,.41,'5E6A4A'),(1300,712,.42,'3E5A7A'),(1390,700,.41,'7A6A4A')))]
    T_(c,'NORTHERN ALASKA · OCTOBER 1931',t-.2 if T<b else -1,66);T_(c,'STUCK IN THE SEA ICE',T-b,84,bg=YE);rl(c)
def hut3(c,x,g,s,t,k=1.,smoke=True):
    """a wooden hut, 5 m wide, door 1.9 m; k = how far it is built"""
    m=M*s;w=2.5*m;n=9;G(c,x,g)
    for i in range(n):
        if k*n>i:rect(c,-w,-(i+1)*2.1*m/n,2*w,2.1*m/n-2,('9A7450','8E6A48')[i%2])
    rect(c,-w-6,-2.1*m,16,2.1*m,'6E5038');rect(c,w-10,-2.1*m,16,2.1*m,'6E5038')
    if k>.75:rect(c,-.5*m,-1.9*m,.9*m,1.9*m,'5E4230');c.drawCircle(.28*m,-.95*m,5,pt('C9A860'));rr(c,1.05*m,-1.55*m,.7*m,.55*m,4,pt('FFD98A'));rr(c,-1.9*m,-1.55*m,.7*m,.55*m,4,pt('FFD98A'))
    if k>=1:c.drawPath(poly([(-w-40,-2.05*m),(w+40,-2.05*m),(w-60,-2.75*m),(-w+60,-2.75*m)]),pt('F2F7FA'));c.drawPath(poly([(-w-40,-2.05*m),(w+40,-2.05*m),(w+36,-1.98*m),(-w-36,-1.98*m)]),pt('6E5038'));rect(c,1.4*m,-3.2*m,22,.8*m,'3A3A48');smoke and steam(c,1.4*m+11,-3.2*m,t,7,34,230,.4,.9,2,dr=70,h='8E9AAA')
    c.restore()
def plank(c,h1,h2):a=np.array(h1,float);c.save();c.translate(a[0],a[1]);c.rotate(-8);rect(c,-120,-9,260,18,'A07850');c.restore()
SHIP3=(540,556,800);HUT3=(1390,900,.62)
@shot(v(69)-.2)
def hut3a(c,t,T):
    b=wd(69,'so they')-.1;u=T-b
    if u<0:
        icef(c,t,500);bay(c,*SHIP3,1.);pressr(c,150,960,560,.8);hut3(c,*HUT3,t,.62);k=sm((t-1.3)/.7);an=lerp(-8,-79,k)
        def hold(c,h1,h2):
            spot(c,'hand',h1)
            with part(c,'plank') as q:q.save();q.translate(float(h1[0]),float(h1[1]));q.rotate(an);rect(q,-226,-9,470,18,'A07850');rect(q,-226,4,470,5,'7A5636');q.restore()
        with part(c,'man') as q:pp(q,'b1',t,540,914,.66,ARC[0],1,w=(0,535,0,2.),hold=hold,arm=((64,-62),(1.3,.7,(70,-43))),arm2=(30,-52),focus=.3)
        pp(c,'b2',t,1560,922,.68,ARC[1],1,arm=((60,-60),(.6,.3,(84,-110)),(1.1,.3,(74,-80)),(1.6,.3,(84,-110)),(2.1,.3,(74,-80)),(2.8,.3,(84,-110))),focus=.3)
    else:
        icef(c,t,470,seed=3);bay(c,470,520,620,1.);pressr(c,170,780,524,.65);hut3(c,1330,960,.80,t,1.);pp(c,'b1b',u,560,1016,.98,ARC[0],-1,curious=.4,focus=.3,arm=((30,-20),(.4,.5,(96,-140))));pp(c,'b2b',u,790,1000,.94,ARC[1],-1,curious=.3,arm=((40,-30),(1.2,.5,(60,-100))));label(c,'LATER',300,1010,9.,42)
    T_(c,'FIFTEEN MEN, ONE HUT ON THE ICE',t-.2 if T<b else -1,70);T_(c,'THEY KEEP AN EYE ON THE SHIP',u,72,bg=YE);rl(c)
@shot(v(70)-.2)
def storm3(c,t,T):
    c.translate(3*sin(t*11),0);room(c,t,'7E5E42','745538','4A3628',860,96);[c.drawLine(-20,170+i*96,1940,170+i*96,ln('6A4C34',6)) for i in range(8)];window_(c,1220,280,260,220,lambda c:(rect(c,1210,270,280,240,'6A7890'),[c.drawCircle(1210+(i*53+t*900*(1+i%3*.2))%280,280+(i*71+t*160)%230,5,pt('FFFFFF',.9)) for i in range(34)]),'5A4030');q=12*sin(t*2.6);G(c,820,40,1.,q);c.drawLine(0,0,0,210,ln('3A2E28',5));rect(c,-24,210,48,60,'FFD98A');rect(c,-30,200,60,12,'4A4438');rect(c,-30,268,60,12,'4A4438');c.restore();glow(c,820-sin(math.radians(q))*235,40+cos(math.radians(q))*235,520,'FFC86A',.36)
    G(c,1595,1000,1.);rr(c,-80,-190,160,170,14,pt('33343F'));rr(c,-46,-150,92,70,8,pt('FF9A4A'));rect(c,-16,-1000,32,820,'33343F');c.restore()
    [pp(c,'st%d'%i,t,x,g,s,ARC[j],f,fear=.55,curious=.5,head=(-.06,(.8+i*.3,.5,-.14),(2.+i*.3,.5,-.04)),arm=((40,-20),(.5+.2*i,.5,(60,-104)))) for i,(x,g,s,j,f) in enumerate(((430,1000,1.26,0,1),(1080,1006,1.24,1,-1)))];pp(c,'st3',t,740,1030,1.3,ARC[2],1,crouch=.3,fear=.5,sad=.2,arm=((50,-90),))
    T_(c,'A MONTH LATER: A STORM',t-.2,76,bg=YE);rl(c)
@shot(v(71)-.2)
def gone3(c,t,T):
    b=wd(71,'a ship')-.1;d=wd(71,'was gone')-.1;B=d-T+t;icef(c,t,500);c.drawPath(poly([(150,560),(930,552),(1180,528),(1200,516),(1120,516),(300,524)]),pt('5E7E94'));pressr(c,120,960,574,.7);k=sm((T-b)/.7)*1.;k>0 and (c.save(),c.saveLayerAlpha(None,int(110*k*(1-.0*k))),bay(c,*SHIP3,0.),c.restore(),c.restore()) if T<d+.3 else None
    if b<T<d+.3:[c.drawLine(140,430,140+800*k,430,ln('2E3A52',6)),c.drawLine(140,415,140,445,ln('2E3A52',6)),c.drawLine(140+800*k,415,140+800*k,445,ln('2E3A52',6))];label(c,'ABOUT 70 METERS',540,372,T-b-.3,54)
    hut3(c,*HUT3,t);pp(c,'g1',t,760,1010,.80,ARC[0],-1,awe=(0.,(.8,.4,.9)),arm=((30,-20),(1.,.5,(64,-140))));pp(c,'g2',t,1000,960,.72,ARC[1],-1,awe=(0.,(1.1,.4,.8)),arm=((40,-20),(B+.2,.5,(100,-124))));T_(c,'WHEN THE STORM IS OVER…',t-.2 if T<d else -1,72);T_(c,'…THE SHIP IS GONE',T-d,84,bg=YE);rl(c,x=300)
@shot(v(72)-.2)
def hunt3(c,t,T):
    b=wd(72,'but then')-.1;d=wd(72,'with nobody')-.1;e=v(73)-.1;B=b-T+t;icef(c,t,520,seed=3);c.drawPath(ell(1230,566,520,34),pt('7FA0B6'));k=sm((T-b)/1.6);bay(c,1230+t*5,566,560,0.,.25,a=.25+.75*k);[fog(c,t,q,.55*(1-.7*k)) for q in(500,590)]
    pp(c,'h1',t,330,1000,1.06,HUN[0],1,curious=.6,arm=((40,-20),(B,.5,(112,-120)),(B+3.,.5,(60,-60))));pp(c,'h2',t,640,1014,1.04,HUN[1],1,curious=.4,awe=(0.,(B+.6,.4,.7)),arm=((40,-20),(B+.8,.5,(50,-136))));sled(c,940,1030,.95)
    T_(c,'DID THE SHIP SINK?',t-.2 if T<b else -1,76);T_(c,'HUNTERS REPORT: STILL FLOATING',T-b if T<d else -1,70);T_(c,'WITH NOBODY ON BOARD',T-d if T<e else -1,80,bg=YE);T_(c,'IT IS SEEN AGAIN AND AGAIN',T-e,72);rl(c)
def crate3(c,x,y,s):G(c,x,y,s);rect(c,-60,-90,120,90,'A07850');[c.drawLine(-60,-90+i*30,60,-90+i*30,ln('7A5636',5)) for i in range(4)];c.drawLine(-60,-90,60,0,ln('7A5636',8));c.restore()
@shot(v(74)-.2)
def aboard3(c,t,T):
    b=wd(74,'and took')-.1;d=wd(74,'but they')-.1;B=b-T+t;A_=T<b-.1;icef(c,t,470,seed=9 if A_ else 5);A_ or (G(c,250,486,.30),bay(c,0,0,700,1.),c.restore());c.save();A_ and c.translate(-480,0);S=.98;gy=1010;ry=442
    # deck people first, then the hull in front of them
    pull=sm((T-b-.3)/2.4);cy=lerp(ry+190,1046,pull);pp(c,'a1',t,1210,ry+190,S,ARC[1],-1,shade=False,focus=.5,lean=.12,arm=((60,-60),(B-.2,.4,(104,-76))));T>b-.1 and pp(c,'a3',t,1690,ry+190,S,ARC[2],-1,shade=False,curious=.5,arm=((40,-30),(1.,.5,(80,-90))))
    fill(c,poly([(900,ry),(2600,ry-10),(2600,gy+20),(1010,gy+20),(930,ry+300)]),'33384E',10,.2);rect(c,900,ry-6,1700,20,'C9C0B0');[c.drawLine((914,944,978,1006,1010)[i],ry+110+i*110,2600,ry+104+i*110,ln('2A2E42',5)) for i in range(4)];rect(c,1010,gy-70,1590,96,'7A3A36');[c.drawPath(poly([(q,ry+12),(q+22,ry+12),(q+11,ry+50+(q%5)*9)]),pt('EDF4F8')) for q in range(930,2560,64)]
    lx=1700;R_=lambda j:ry+30+44*j;[c.drawLine(q,ry,q,gy,ln('C9A878',7)) for q in(lx-34,lx+34)];[c.drawLine(lx-34,R_(i),lx+34,R_(i),ln('A8885E',9)) for i in range(13)]
    if T<b-.1:
        # one rung at a time: the hands hold a rung while the body goes up, then one hand takes the next rung
        L=max(.4,(B-.5)/5)
        def st_(q):
            p=min(4.999,max(0.,(q-.3)/L));n=int(p);f=p-n;up=2*sm((f-.6)/.35);g=R_(11.)-44*(n+sm(f/.55));return g,5-2*((n+1)//2)-(up if n%2==0 else 0),4-2*(n//2)-(up if n%2 else 0),(1 if n%2==0 else 0) if f>=.55 else 0
        G0=st_(0)[0];rel=lambda q,i:(R_(st_(q)[i])-st_(q)[0])/S+182;Q=[.06*i for i in range(1,int((B+.3)/.06))]
        with part(c,'rung:0') as q:q is not c and [q.drawLine(lx-34,R_(i),lx+34,R_(i),ln('A8885E',9)) for i in range(13)]
        def hands(c,h1,h2):spot(c,'hand:0',(h1,h2)[st_(t)[3]])          # the hand that holds on while the other one moves
        c.save();c.translate(0,st_(t)[0]-G0)
        with part(c,'man') as q:pp(q,'a5',t,lx-30,G0,S,ARC[2],1,shade=False,focus=.5,gaze=(1,-1),hold=hands,arm=((30,rel(0,1)),)+tuple((x-.06,.06,(30,rel(x,1))) for x in Q),arm2=((24,rel(0,2)),)+tuple((x-.06,.06,(24,rel(x,2))) for x in Q))
        c.restore()
    pressr(c,940,2580,gy+30,1.5);c.drawPath(smooth([(860,1090),(900,1040),(1010,1022),(1160,1022),(1260,1044),(1300,1090)],60),pt('F2F7FA'))
    if T>b-.1:
        e=B+2.9;c.drawPath(ell(1100,1050,86*pull,10*pull),pt(NV,.22*pull));c.drawLine(1100,ry-40,1100,cy-90,ln('C9A878',7))
        with part(c,'crate') as q:crate3(q,1100,cy,1.)
        with part(c,'ice') as q:q is not c and rect(q,960,1046,280,30,'FFFFFF')
    if not A_:
      with part(c,'man2') as q:pp(q,'a4',t,700,gy+34,S,ARC[0],1,w=(0,266,B+2.9,B+4.3),smile=.4,curious=.5,arm=((50,-40),(B+.4,.5,(110,-150)),(B+2.4,.5,(80,-60)),(B+4.3,.5,(118,-30))),gaze=(1,-.4))
    c.restore();flakes(c,t,50,130,.7);T_(c,'1933: PEOPLE CLIMB ABOARD',t-.2 if T<b else -1,72);T_(c,'THEY TAKE SOME THINGS WITH THEM',T-b if T<d else -1,66);T_(c,'BUT THE SHIP STAYS IN THE ICE',T-d,70,bg=YE);rl(c,x=300);A_ or label(c,'A LITTLE LATER',300,940,9.,42)
@shot(v(75)-.2)
def years3(c,t,T):
    b=wd(75,'almost thirty')-.1;L=T0_=9.;u=min(1,max(0,(t-.4)/3.2));icef(c,t,520,seed=7);yr=int(round(lerp(1933,1969,sm(u))));bay(c,960,640,1040,0.,.25+.75*sm(u),a=1.);pressr(c,430,1500,650,1.2);k=sm((T-b)/3.)
    [fog(c,t,q,.75*k,'E6EEF3') for q in(430,540,640)];cal(c,1600,700,.0001,'1','');G(c,360,330,1.);rr(c,-170,-80,340,150,20,pt(NV));text(c,str(yr),0,40,130,'FFFFFF');c.restore();T_(c,'LAST REPORTED IN 1969',t-.2 if T<b else -1,76);T_(c,'ALMOST 38 YEARS FROM LOSS TO LAST SIGHTING',T-b,60,bg=YE);rl(c,s='SYMBOLIC DRAWING')
@shot(v(76)-.2)
def drawer3(c,t,T):
    b=wd(76,'opened')-.1;d=wd(76,'and saw')-.1;e=v(77)-.1;f=wd(77,'and to the')-.1;h=v(78)-.1;B=b-T+t
    if T<h:
        room(c,t,'C9D2D6','BECACF','7A7F88',850,200);[(rect(c,60+i*330,330,300,540,'8E98A6'),[(rr(c,74+i*330,344+j*66,272,56,4,pt('A6B0BC')),rect(c,190+i*330,366+j*66,40,9,'5E6878')) for j in range(8)]) for i in range(4)]
        q=sm((T-b)/.8);Y=344+4*66;(q>0 and (rect(c,734,Y,272,56,'4A5262'),c.drawPath(poly([(734,Y+6),(1006,Y+6),(1006+30*q,Y+6+56*q),(704+0*q+30*(1-q),Y+6+56*q)]),pt('E9E2D2')),[rr(c,760+i*74,Y+14+8*q,52,28*q+1,3,pt(h_)) for i,h_ in enumerate(('B8946A','8E9CB0','C9A878'))],rr(c,704+30*(1-q),Y+6+56*q,302+30*q-30*(1-q)+0,58,4,pt('9AA6B4')),rect(c,834,Y+30+56*q,40,9,'5E6878')))
        pp(c,'mu',t,520,1010,1.36,MUS,1,curious=(.3,(B+.6,.4,1.)),smile=(0.,(d-T+t+.6,.4,.5)),lean=(.02,(B,.5,.10)),head=(0.,(.6,.4,-.08),(1.5,.4,.07),(2.6,.4,-.05)),arm=((40,-20),(.5,.5,(66,-104)),(1.7,.5,(44,-26)),(B-.5,.45,(112,-128)),(B+.1,.7,(100,-104)),(d-T+t+.3,.5,(60,-80))))
        K=back((T-d)/.35)
        if K>0:
            G(c,1420,420+5*sin(t*1.6),K,-2.+2.2*sin(t*1.5));c.drawLine(-190,-60,-300,-150,ln('8A6A4A',6));rr(c,-292,-116,600,236,18,pt(NV,.2));rr(c,-300,-126,600,236,18,pt('F0E2C0'));c.drawCircle(-250,-10,18,pt('8A6A4A'));text(c,'Beychimo',20,34,132,'4A3A34');c.restore();label(c,'LABEL REDRAWN BY US',1420,592,T-d-.4,42)
        if T>e:
            k_=sm((T-e)/.4);c.saveLayerAlpha(None,int(255*k_));rr(c,1138,668,580,282,26,pt(NV,.25));rr(c,1130,660,580,282,26,pt('FFFFFF'));c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1144,674,552,254),18,18),True);rect(c,1140,670,560,262,'BCD3E0');rect(c,1140,860,560,80,'8FB0C4');bay(c,1420+5*sin(t*1.1),866+4*sin(t*1.9),430,0.,.5);c.restore();label(c,'THE SHIP · SYMBOL',1420,944,9.,40);c.restore();arrow(c,(1420,622),(1420,656),NV,sm((T-e-.4)/.4),10)
        T_(c,'A MUSEUM IN FAIRBANKS, 2015',t-.2 if T<b else -1,70);T_(c,'ONE DRAWER…',T-b if T<d else -1,80);T_(c,'A MISSPELLED NAME',T-d if T<e else -1,80,bg=YE);T_(c,'IT LEADS TO THE GHOST SHIP',T-e if T<f else -1,72);T_(c,'AND TO WHAT PEOPLE TOOK IN 1933',T-f,66,bg=YE)
    else:
        u=T-h;icef(c,u+3,520,seed=7);c.drawPath(ell(960,640,560,32),pt('7FA0B6'));bay(c,960,640,1040,0.,1.,a=max(0,.7-.32*u));[fog(c,u,q,.6,'E6EEF3') for q in(430,540,640)];T_(c,'WHERE IS IT NOW? NOBODY KNOWS',u-.1,70,bg=YE)
    rl(c)
# ================================================================ 2 the Brown family
card(ve(78)+.95,2)
def chair2(c,x,g,s,f=1):G(c,x,g,s);c.scale(f,1);[rect(c,q,-98,11,98,'6E5040') for q in(-46,36)];rect(c,-52,-106,104,13,'8A6650');[rect(c,-46,-214+z,12,120,'6E5040') for z in(0,)];rect(c,-46,-214,12,120,'6E5040');c.drawPath(tube([(-44,-206),(-30,-150),(-40,-100)],[7,6,6],8),pt('7A5A48'));c.restore()
SEAT=((290,1,1.22),(560,1,1.16),(820,1,1.18),(1230,-1,1.10),(1500,-1,1.14))      # where the hips are, looking right or left, and the size
FL2=1008
def chairs2(c):
    """seat top 84 units above the floor: a seated person's thighs lie on it"""
    for x,f,s in SEAT:G(c,x,FL2,s);c.scale(f,1);[rect(c,q,-80,10,80,'6E5040') for q in(-40,34)];rect(c,-46,-84,96,12,'8A6650');rect(c,-48,-204,11,126,'6E5040');c.drawPath(tube([(-44,-200),(-34,-150),(-42,-96)],[7,6,6],8),pt('7A5A48'));c.restore()
def sit2(c,t_,key,i,co,a=1.,**k):
    """really seated: hips on the chair, level thighs, upright shins, both feet on the floor"""
    if a<=0:return
    x,f,s=SEAT[i];a<1 and c.saveLayerAlpha(None,int(255*a))
    with part(c,'seated:%d'%i) as q:pp(q,key,t_,x+88*s*f,FL2,s,co,f,shade=False,sit=1,**k)
    a<1 and c.restore()
def table2(c):
    with part(c,'floor') as k:k is not c and rect(k,0,FL2,1920,40,'FFFFFF')
    rect(c,205,820,1390,24,'9A7458');rect(c,205,844,1390,13,'6E4E3C');[rect(c,x,850,24,186,'6E4E3C') for x in(214,1562)];[c.drawPath(ell(x,816,40,8),pt('E9E2D2')) for x in(440,705,965,1090,1360)]
def house2(c,t,k=0.):
    """a farm room, soft and muted; k = light of spring"""
    room(c,t,mixc('8E8A8C','B9B49E',k),mixc('86828A','B0AA94',k),mixc('5E5250','7A6A56',k),850,220);window_(c,1360,230,270,330,lambda c:(rect(c,1350,220,300,350,mixc('C2CCD6','CFE6EE',k)),wavy(c,470,mixc('B4BCC4','9ABF82',k),8,.01),bare(c,1500,520,220,mixc('6A6470','6E5A48',k),3,4,leaf=k,lc='7FB06A')),'5E4A42')
    rect(c,170,330,10,10,'000000') if 0 else None;c.drawPath(poly([(1360,560),(1630,560),(1500,1060),(1060,1060)]),pt('FFF6D8',.06+.12*k))
@shot(v(79)-.2)
def fam2(c,t,T):
    b=wd(79,'in 1883')-.1;d=wd(79,'and a daughter')-.1;house2(c,t)
    q=1-sm((T-b)/.9);q2=1-sm((T-d)/.9);chairs2(c)
    sit2(c,t,'fa',0,BRW[0],sad=.6,head=(.04,),arm=((92,-58),));sit2(c,t,'mo',1,cl('7A6A5A','5E5048','8A7A6A','F0BFA0',man=False,skirt='5E5048'),q,arm=((88,-58),));sit2(c,t,'ed',2,BRW[1],sad=.4,arm=((90,-60),));sit2(c,t,'me',4,BRW[2],sad=.4,arm=((88,-58),));sit2(c,t,'da',3,cl('7A8A7E','5E6A62','6B4A34','F0BFA0',man=False,skirt='5E6A62'),q2,arm=((88,-58),))
    table2(c)
    T_(c,'RHODE ISLAND: THE BROWN FAMILY',t-.2 if T<b else -1,66);T_(c,'1883: THE MOTHER DIES',T-b if T<d else -1,74);T_(c,'THE NEXT YEAR: A DAUGHTER',T-d,70,bg=YE);rl(c)
def bag2(c,h1,h2):a=np.array(h1,float);rr(c,a[0]-50,a[1]+12,104,74,10,pt('7A5636'));c.drawPath(poly(spline([(a[0]-20,a[1]+14),(a[0]+2,a[1]-6),(a[0]+24,a[1]+14)],8),False),ln('5E4028',7));rect(c,a[0]-50,a[1]+40,104,7,'5E4028')
@shot(v(80)-.2)
def train2(c,t,T):
    b=wd(80,'and he went')-.1;B=b-T+t;sky(c,[(0,'A9B6C4'),(300,'C9D0D6'),(520,'DAD9D2')]);wavy(c,560,'8E9A8E',18,.004);rect(c,-20,640,1960,240,'7E8478');mv=max(0,T-b-1.45);x=620-60*mv*mv
    # a passenger car of 3.6 m, its floor at the height of the platform
    G(c,x,0);rr(c,-900,330,1500,470,18,pt('5E3E42'));rect(c,-920,312,1540,26,'3E2C34');[rr(c,-840+i*190,430,120,150,8,pt('CFDCE2')) for i in range(6)];rect(c,-900,620,1500,12,'C9A860');rect(c,322,350,136,516,'3E2C34');[c.drawCircle(q,850,46,pt('2A2834')) for q in(-760,-620,240,400)];c.restore()
    rect(c,-20,860,1960,300,'A39A8E');rect(c,-20,860,1960,14,'C9C0B2');k0,k1=B-.6,B+.65;gy=lambda q:1000-134*sm((q-800)/190)
    # he walks to the door, steps in, and walks to his window inside the car: one path, no jump
    if t<k1:pp(c,'e2',t,776,gy,1.2,BRW[1],1,w=(0,200,k0,k1),sad=.6,head=(.08,),hold=bag2,arm=((24,-6),))
    else:
        c.save();c.translate(x-620,0);o=skia.Path();o.addRect(skia.Rect.MakeXYWH(942,350,136,516));o.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(730,430,120,150),8,8));c.clipPath(o,skia.ClipOp.kIntersect,True);pp(c,'e3',t,1027,866,1.2,BRW[1],-1,w=(0,200,k1,k1+.95),shade=False,sad=.6,hold=bag2,arm=((24,-6),));c.restore()
    pp(c,'f2',t,1400,1000,1.30,BRW[0],-1,sad=.6,arm=((40,-20),(.6,.5,(80,-90)),(B+1.,.4,(70,-150)),(B+1.5,.3,(96,-156)),(B+2.,.3,(70,-150)),(B+2.5,.3,(96,-156))));T_(c,'EDWIN GETS SICK TOO',t-.2 if T<b else -1,76);T_(c,'HE GOES TO COLORADO',T-b,76,bg=YE);rl(c)
@shot(v(81)-.2)
def letter2(c,t,T):
    b=wd(81,'his sister')-.1;d=v(82)-.1
    if T<d:
        B=b-T+t;room(c,t,'9A948E','908A86','5E5250',850,220);window_(c,200,220,380,360,lambda c:(sky(c,[(0,'B9CCDA'),(300,'DAE4EA')]),peak(c,390,560,420,250,'8E9CB0',.6,2),peak(c,260,580,300,170,'7E8CA2',.5,3)),'5E4A42');pp(c,'e4',t,760,1010,1.44,BRW[1],1,sad=(.3,(B+.6,.5,1.)),head=(.10,(B+1.,.6,.24)),lean=(.02,(B+1.,.6,.08)),arm=((96,-90),(B+1.6,.8,(80,-50))),hold=hk(lambda c:(rr(c,-20,-60,86,104,2,pt('FFF8E6')),[rect(c,-8,-44+i*16,60,5,'8E8478') for i in range(5)]),1))
        tpaper(c,1390,540,620,400,[('Dear Edwin,',68),None,('Mercy has died.',68),('January 1892',60)],T-b+.3,back((T-b+.35)/.35),1.5,own=False);label(c,'OUR WORDS, NOT THE REAL LETTER',1390,800,T-b-.2,40);T_(c,'WHILE HE IS AWAY…',t-.2 if T<b else -1,76);T_(c,'…HIS SISTER MERCY DIES',T-b,74,bg=YE)
    else:
        u=T-d;house2(c,u);door(c,430,850,1.3,'6E5040');pp(c,'e5',u,450,lambda q:890+110*sm((q-450)/260),1.36,BRW[1],1,w=(0,275,0.,1.7),sad=.6,lean=.10,head=(.10,),hold=bag2,arm=((24,-6),));pp(c,'f5',u,1270,1006,1.36,BRW[0],-1,sad=.4,relief=.3,arm=((40,-20),(.5,.6,(108,-110))));T_(c,'EDWIN COMES HOME, STILL SICK',u-.1,72,bg=YE)
    rl(c)
@shot(v(83)-.2)
def tb2(c,t,T):
    b=wd(83,'and at that')-.1;flip(c,lambda:house2(c,t+3));bed8(c,560,1000,1.7,'8A8E9A','6E5040');c.save();c.clipRect(skia.Rect.MakeXYWH(150,0,1000,790));pp(c,'e6',t,470,1130,1.46,BRW[1],1,shade=False,sad=.8,head=(.10,(2.,.3,.24),(2.3,.2,.12),(2.6,.2,.24),(3.,.4,.1),(4.7,.3,.24),(5.,.2,.12),(5.3,.2,.24),(5.7,.4,.1)),arm=((40,-20),(1.8,.4,(48,-134)),(3.4,.5,(40,-30)),(4.6,.4,(48,-134)),(6.,.5,(40,-30))));c.restore();G(c,560,1000,1.7);rr(c,-120,-140,338,72,18,pt('8A8E9A'));c.restore()
    pp(c,'f6',t,1230,1010,1.38,BRW[0],-1,sad=.7,head=(.02,(2.9,.4,.14),(4.4,.4,.02),(5.8,.4,.14)),lean=(.02,(2.8,.6,.09),(4.6,.6,.02)),arm=((50,-40),(1.,.5,(80,-70)),(2.8,.5,(110,-60)),(4.4,.5,(62,-110)),(6.,.5,(80,-60))));table(c,1480,1760,820,1010,'8A6650');[(rr(c,x,820-h,40,h-12,5,pt(k)),rect(c,x+10,820-h-16,20,16,'8A6A4A')) for x,h,k in((1530,96,'A8B8B0'),(1600,80,'C0B49A'))]
    T_(c,'THE ILLNESS: TUBERCULOSIS',t-.2 if T<b else -1,74);T_(c,'NO MEDICINE CAN CURE IT YET',T-b,72,bg=YE);rl(c)
@shot(v(84)-.2)
def neigh2(c,t,T):
    b=wd(84,'that the dead')-.1;d=v(85)-.1;e=wd(85,'and in the end')-.1;D=d-T+t;E_=e-T+t;room(c,t,'8E8A8C','86828A','5E5250',850,220);rect(c,1130,250,620,610,'4A3A36');rect(c,1160,280,560,580,'C2CCD6');wavy(c,620,'A4AEB6',10,.01) if 0 else rect(c,1160,640,560,220,'AEB6BC')
    [pp(c,'n%d'%i,t,x,g,s,NEI[j],-1,shade=i>1,focus=.4,anger=0. if 0 else .2,arm=((50,-50),(1.+.5*i,.4,(84,-100)),(2.2+.5*i,.4,(56,-60)),(D+.3*i,.4,(96,-104)),(D+1.8+.3*i,.5,(60,-60)))) for i,(x,g,s,j) in enumerate(((1330,900,1.16,1),(1580,904,1.14,3),(1210,1010,1.36,0),(1500,1018,1.32,2)))]
    pp(c,'f7',t,640,1010,1.42,BRW[0],1,sad=.6,fear=(0.,(D+.4,.4,.4)),head=(.02,(1.4,.3,-.08) if 0 else (1.4,.4,.06),(E_+.4,.7,.30)),lean=(.0,(D+.4,.5,-.05),(E_+.4,.7,.08)),arm=((40,-20),(D+.4,.4,(80,-96)),(E_,.6,(36,-20))));T_(c,'SOME NEIGHBORS BELIEVE SOMETHING OLDER',t-.2 if T<b else -1,64);T_(c,'CAN THE DEAD TAKE LIFE FROM THE LIVING?',T-b if T<d else -1,60);T_(c,'THEY PRESS HIM TO OPEN THE GRAVES',T-d if T<e else -1,64);T_(c,'IN THE END, HE AGREES',T-e,76,bg=YE);rl(c,x=300)
@shot(v(86)-.2)
def gate2(c,t,T):
    b=v(87)-.1;e=v(88)-.1;f=wd(88,'and Edwin')-.1
    if T<b:
        sky(c,[(0,'9AA6B4'),(300,'B9C2CA'),(520,'CFD4D6')]);wavy(c,560,'A9B2B8',16,.004,.6);bare(c,330,760,560,'6A6470',3,5);bare(c,1640,740,480,'6A6470',9,5);rect(c,-20,720,1960,440,'E3E8EA');wavy(c,724,'EDF1F2',8,.006)
        for x0,x1 in((-20,760),(1160,1940)):rect(c,x0,690,x1-x0,110,'8E8C90');[rr(c,x0+4+(i%2)*30+i*78,696+(i%3)*32,70,28,6,pt(('9A989C','A6A4A6')[i%2])) for i in range(int((x1-x0)/80))];rect(c,x0,680,x1-x0,16,'F4F7F8')
        [(rect(c,x,540,50,270,'7E7C82'),rect(c,x-8,528,66,18,'F4F7F8')) for x in(740,1130)];[c.drawLine(q,585,q,800,ln('2E2C38',6)) for q in range(804,1126,26)];[c.drawLine(794,y,1130,y,ln('2E2C38',7)) for y in(600,780)];c.drawPath(poly(spline([(794,590),(962,540),(1130,590)],16),False),ln('2E2C38',7))
        [pp(c,'q%d'%i,t,x,g,s,NEI[j],f_,focus=.2,head=(.12,)) for i,(x,g,s,j,f_) in enumerate(((800,980,1.,0,1),(960,1000,1.02,2,1),(1130,984,1.,3,-1)))];pp(c,'f8',t,330,1016,1.12,BRW[0],1,sad=.9,head=(.22,),lean=.06);flakes(c,t,40,120,.8);T_(c,'MERCY DIED ONLY TWO MONTHS AGO',t-.2,68)
    else:
        u=T-b;flip(c,lambda:house2(c,u+5));bed8(c,560,1000,1.7,'8A8E9A','6E5040');c.save();c.clipRect(skia.Rect.MakeXYWH(150,0,1000,790));pp(c,'e8',u,470,1130,1.46,BRW[1],1,shade=False,sad=.9,head=(.16,(1.6,.4,.05),(3.4,.4,.2),(5.4,.4,.08)),arm=((40,-20),(1.5,.5,(80,-70)),(3.2,.5,(40,-24))));c.restore();G(c,560,1000,1.7);rr(c,-120,-140,338,72,18,pt('8A8E9A'));c.restore();table(c,990,1200,800,1000,'8A6650');G(c,1090,788,1.15);rr(c,-24,-46,48,46,7,pt('E9E6DC'));c.drawPath(ell(26,-24,13,14),ln('E9E6DC',6));c.restore();pp(c,'f9',u,1330,1010,1.38,BRW[0],-1,sad=.8,head=(.12,(2.2,.4,.02),(4.,.4,.16),(5.6,.4,.04)),lean=(.02,(2.,.6,.08),(4.2,.6,.02)),arm=((50,-40),(.8,.7,(76,-70)),(2.6,.6,(52,-34)),(4.,.6,(104,-54)),(5.8,.6,(60,-44))));T_(c,'A FOLK REMEDY IS REPORTEDLY TRIED',u-.1 if T<e else -1,66);T_(c,'IT DOES NOT WORK',T-e if T<f else -1,80);T_(c,'EDWIN DIES IN MAY',T-f,80,bg=YE)
    rl(c)
@shot(v(89)-.2)
def spring2(c,t,T):
    b=wd(89,'while the')-.1;k=sm(t/3.);house2(c,t,k);chairs2(c);sit2(c,t,'fx',0,BRW[0],sad=.8,head=(.10,(2.4,.8,.24),(4.4,.6,.08),(6.,.6,.22)),lean=(0.,(2.4,.8,.05),(4.4,.8,0.)),arm=((92,-58),(1.4,.5,(56,-126)),(4.4,.6,(90,-60)),(6.4,.6,(56,-122))));table2(c)
    T_(c,'THE NEIGHBORS LOOK FOR SOMEONE TO BLAME',t-.2 if T<b else -1,62);T_(c,'THE FAMILY IS FIGHTING A DISEASE',T-b,68,bg=YE);rl(c)
# ================================================================ 1 Elmer McCurdy
card(ve(89)+.95,1)
@shot(v(90)-.2)
def back1(c,t,T):
    b=v(91)-.1;d=wd(91,'like any')-.1;funhouse(c,t,1.);figure(c);lampst(c,300,1010,1.12,1.);pp(c,'k1',t,1560,1000,1.24,CREW[0],-1,curious=.4,arm=((40,-20),(1.2,.5,(96,-110)),(3.,.5,(50,-40))));pp(c,'k2',t,560,1010,1.24,CREW[2],1,focus=.3,arm=((40,-30),(d-T+t,.5,(90,-104))));T_(c,'BACK TO THE FUNHOUSE',t-.2 if T<b else -1,76);T_(c,'COVERED IN PAINT, HANGING IN THE DARK',T-b if T<d else -1,62);T_(c,'JUST ANOTHER PROP?',T-d,80,bg=YE);rl(c)
@shot(v(92)-.2)
def faces1(c,t,T):
    """only the crew: what they look at is out of the picture"""
    b=wd(92,'and they')-.1;d=v(93)-.1;B=b-T+t;D=d-T+t;c.drawPaint(pt('141838'));[rect(c,i*240,-10,120,1100,('2C5A78','6A3560')[i%2],.35) for i in range(8)];glow(c,300,420,900,'FFE9B8',.30-.10*sm((T-d)/1.))
    [pp(c,'fc%d'%i,t,x,g,s,CREW[j],-1,shade=False,focus=(.6,(B,.4,0.)),curious=(.5,(B,.4,0.)),awe=(0.,(B+.2*i,.4,.9)),fear=(0.,(D+.1*i,.4,.45)),sad=(0.,(D+.8,.6,.5)),lean=(.06,(B+.15*i,.5,-.05)),arm=((60,-60),(B+.4+.2*i,.45,((44,-134),(40,-30),(70,-60))[i]),)) for i,(x,g,s,j) in enumerate(((760,1480,2.5,0),(1220,1470,2.4,1),(1640,1500,2.4,2)))]
    T_(c,'A PIECE COMES LOOSE',t-.2 if T<b else -1,78);T_(c,'THIS IS NOT AN ARTIFICIAL FIGURE',T-b if T<d else -1,68);T_(c,'IT IS A REAL PERSON',T-d,86,bg=YE);rl(c,x=300)
def namec(c,x,y,s,n=0.,T_i='NAME'):
    G(c,x,y,s,-1.5);rr(c,-292,-140,600,300,16,pt(NV,.2));rr(c,-300,-150,600,300,16,pt('FFF8E6'));c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300,-150,600,300),16,16),True);rect(c,-300,-150,600,76,'2F6B57');c.restore();text(c,T_i,0,-94,54,'FFFFFF');c.drawLine(-240,80,240,80,ln('B9A98E',5));n>0 and text(c,'Elmer McCurdy'[:int(n)],-236,56,86,'3A3034',al='l');c.restore()
@shot(v(94)-.2)
def who1(c,t,T):
    b=v(95)-.1;d=wd(95,'to photographs')-.1;e=v(96)-.1;f=wd(96,'and in April')-.1;h=v(97)-.1
    if T<b:
        room(c,t,'5E6E7E','68788A','3E4450',850,200);pp(c,'i1',t,480,1010,1.42,INVS[0],1,focus=.6,arm=((60,-60),(.6,.5,(98,-90))));pp(c,'i2',t,1450,1010,1.40,INVS[1],-1,curious=.6,arm=((40,-20),(.9,.5,(56,-124))));table(c,480,1440,830,1040,'7E8A98');namec(c,960,560,.95);label(c,'STILL EMPTY',960,772,t-.9,46);G(c,760,816,1.);rr(c,-80,-70,160,70,5,pt('C9A878'));rect(c,-14,-70,28,70,'A8885E');c.restore();T_(c,'WHO WAS HE?',t-.2,92,bg=YE)
    else:
        u=T-b;c.drawPaint(pt('5E6E7E'));[rect(c,-20,i*180,1960,6,'546474') for i in range(7)];q=sm((T-d)/.5)
        k=back((u-.1)/.35);tpaper(c,540,600,620,680,[('OKLAHOMA',84),('1911',84),None,('Photographs and',58),('records made by',58),('a mortuary',58)],u,k,-2.,head='THE OLD FILE');g=back((T-e+.9)/.35);tpaper(c,1340,600,620,680,[('CALIFORNIA',84),('1976–1977',84),None,('What investigators',58),('found on the',58),('unknown man',58)],T-e+.9,g,2.,head='THE NEW FILE')
        if e<T:s=back((T-e)/.35);G(c,940,600,s);c.drawCircle(0,0,92,pt('2F9E6B'));c.drawPath(poly([(-42,2),(-12,34),(46,-32)],False),ln('FFFFFF',20));c.restore()
        pp(c,'i4',t,1806,1016,1.2,INVS[0],-1,focus=.5,arm=((40,-20),(d-T+t,.5,(70,-104)),(d-T+t+2.2,.5,(44,-30)),(e-T+t-.4,.5,(74,-108)),(e-T+t+1.8,.5,(40,-20))),head=(0.,(d-T+t-1.,.5,.07),(d-T+t+1.2,.5,-.04),(e-T+t+.3,.25,.09),(e-T+t+.6,.25,0.)));T_(c,'THE CLUES LEAD TO OKLAHOMA',u-.1 if T<e else -1,72);T_(c,'THEY MATCH',T-e if T<f else -1,88,bg=YE);T_(c,'APRIL 1977: HE HAS A NAME',T-f,74,bg=YE)
@shot(v(97)-.2)
def name1(c,t,T):
    b=wd(97,'Elmer')-.15;dots(c,'2B3A5E','30416A',t,120,6);namec(c,960,580,1.75,max(0,(T-b)/.09));T_(c,'THE MAN FROM THE FUNHOUSE',t-.2,72,bg=YE)
def curt1(c,x,y,w,h,t,k='7A2E3A'):
    rect(c,x-30,y-26,w+60,26,'C9973E');n=int(w/44);[c.drawPath(poly([(x+i*w/n,y),(x+(i+1)*w/n,y),(x+(i+1)*w/n+4*sin(t*.9+i),y+h),(x+i*w/n+4*sin(t*.9+i-1),y+h)]),pt(k if i%2 else dk(k,.18))) for i in range(n)]
@shot(v(98)-.2)
def five1(c,t,T):
    b=wd(98,'and people')-.1;B=b-T+t;room(c,t,'A08A6A','967F60','5E4836',850,160);curt1(c,1270,230,480,640,t)
    if T<b:table(c,960,1230,800,1010,'8A5A3E');rr(c,1010,712,132,90,8,pt('8E99A8'));rect(c,1044,712,64,8,'3A3E4E');pp(c,'o1',t,900,1012,1.34,OK[0],-1,shade=False,sad=.3,curious=.3,head=(0.,(1.8,.4,.1),(3.2,.4,-.04)),arm=((60,-60),(1.,.5,(90,-90)),(2.4,.5,(56,-116)),(3.8,.5,(86,-84))));tpaper(c,440,560,430,440,[('Claimed by:',56),None,('nobody',92,'B8433E')],t-.5,back((t-.5)/.35),1.,head='1911')
    else:
        u=T-b;[pp(c,'vq%d'%i,u,x-560,1010,1.34,co,1,w=(0,418,.1,2.),curious=.6,arm=((40,-20),(2.2+.6*i,.4,(84,-70)))) for i,(x,co) in enumerate(((240,NEI[2]),(520,NEI[1])))]
        def coin(c,h1,h2):
            for a in(1.05,3.35):
                if a-1.<u<a:
                    spot(c,'hand',h1)
                    with part(c,'coin') as q:q.drawCircle(float(h1[0])+9,float(h1[1])+7,12,pt('E3E6E8'));q.drawCircle(float(h1[0])+9,float(h1[1])+7,8,pt('B4BAC2'))
        table(c,960,1230,800,1010,'8A5A3E')
        for a in(1.05,3.35):
            y=649+9*1.34+1500*max(0,u-a)**2
            if a<=u and y<716:c.drawCircle(1076,y,16,pt('E3E6E8'));c.drawCircle(1076,y,11,pt('B4BAC2'))
        rr(c,1010,712,132,90,8,pt('8E99A8'));rect(c,1044,712,64,8,'3A3E4E')
        with part(c,'man') as q:pp(q,'vq9',u,900,1012,1.34,OK[0],1,shade=False,curious=.6,hold=coin,arm=((22,-60),(.25,.55,(118,-90)),(1.45,.5,(22,-60)),(2.5,.6,(118,-90)),(3.75,.5,(50,-40))))
        rr(c,1300,420,400,170,12,pt('FFF3DA'));text(c,'5 CENTS',1500,535,96,'7A2E3A')
    label(c,'ACCORDING TO THE MUSEUM THAT TELLS HIS STORY',760,222,9.,40);T_(c,'1911: NOBODY CLAIMS HIM',t-.2 if T<b else -1,74);T_(c,'PEOPLE PAY FIVE CENTS TO LOOK',T-b,70,bg=YE);label(c,REC,1690,1024,9.,36)
PROM=[cl('4E5A7E','2E3348','2B1D2E','E9B592',hk='fedora',hat='6E6A78',band='2A2A34',bd='2B1D2E'),cl('B08A4A','4A4038','6B3A2A','F0BFA0',hk='bowler',hat='5A4038',band='2E2420')]
@shot(v(99)-.2)
def two1(c,t,T):
    b=wd(99,'but they')-.1;B=b-T+t;u=T-b
    def land_():sky(c,[(0,'9CC4DA'),(320,'C9DEE4'),(560,'EFE2C0')]);wavy(c,620,'C9B27A',12,.004);rect(c,-20,690,1960,460,'D9C08A')
    if u<0:
        room(c,t,'8E8A78','847F6C','5A4838',850,170);window_(c,1290,240,300,330,lambda c:(rect(c,1280,230,320,360,'BFD9E4'),wavy(c,470,'C9B27A',12,.004)));rr(c,1230,640,440,300,8,pt('6E4E38'));rect(c,1210,622,480,26,'8A6446');rr(c,1350,560,190,62,5,pt('F4EBD6'));text(c,'OFFICE',1445,605,44,'4A3A34')
        pp(c,'c1',t,-40,1010,1.42,PROM[0],1,w=(0,423,0.,2.),sad=.5,arm=((50,-40),(2.,.5,(80,-100))));pp(c,'c2',t,300,1014,1.40,PROM[1],1,w=(0,429,0.,2.),sad=.4,arm=((50,-40),(1.9,.5,(74,-90))));label(c,'FAMILY?',730,300,T-wd(99,'they were his')+.1,80)
    else:
        land_();G(c,1370,905,1.12);[c.drawPath(ell(q,26,96,13),pt('6E5A34',.38)) for q in(-220,200)];rect(c,-330,20,650,9,'8A7446',.35);rr(c,-330,-330,640,260,12,pt('A8433E'));rect(c,-350,-352,680,30,'E0B45A');[c.drawPath(poly([(-330+i*64,-330),(-298+i*64,-330),(-298+i*64,-300),(-330+i*64,-300)]),pt('E0B45A')) for i in range(10)];text(c,'CARNIVAL',-10,-160,130,'FFF3DA')
        with part(c,'wagon') as k:[(k.drawCircle(q,-40,66,pt('5E3E2C')),k.drawCircle(q,-40,48,pt('D9C08A')),[k.drawLine(q-50*cos(a),-40-50*sin(a),q+50*cos(a),-40+50*sin(a),ln('5E3E2C',8)) for a in np.linspace(0,pi,5)[:-1]],k.drawCircle(q,-40,14,pt('5E3E2C'))) for q in(-220,200)]
        with part(c,'ground') as k:k is not c and rect(k,-330,26,650,30,'FFFFFF')
        c.restore()
        with part(c,'man') as k:pp(k,'c1b',u,400,1000,1.42,PROM[0],1,smile=(.3,(.2,.4,.8)),arm=((50,-40),(.3,.5,(90,-70))))
        pp(c,'c2b',u,740,1004,1.40,PROM[1],-1,smile=(.3,(.3,.4,.7)),arm=((50,-40),(.5,.5,(96,-90))))
    T_(c,'1916: TWO MEN COME FOR HIM',t-.2 if u<0 else -1,70);T_(c,'THEY ARE CARNIVAL PROMOTERS',u,70,bg=YE);rl(c)
POST=[('SIDESHOW','A8433E'),('ON TOUR','3E5A7A'),('EXHIBITION','5E7A4A'),('NEW SHOW','8A5A8E'),('FUNHOUSE','D9803E')]
@shot(v(100)-.2)
def tour1(c,t,T):
    b=wd(100,'until')-.1;c.drawPaint(pt('8A5E4A'));[(rr(c,(i%2)*70-60+j*140,i*62,130,52,4,pt(('94664F','845743')[(i+j)%2]))) for i in range(18) for j in range(15)]
    for i,(s,k) in enumerate(POST):
        q=back((t-.5-.85*i)/.3)
        if q>0:x,y,r=((450,530,-3),(850,560,2),(620,610,-1.5),(1030,520,3),(780,580,-1))[i];G(c,x,y,q,r+1.3*sin(t*2.1+i*1.4));rect(c,-222,-262,460,540,NV,.22);rect(c,-230,-270,460,540,'F6E6C2');rect(c,-210,-250,420,120,k);text(c,s,0,-168,min(76,380/max(1,font(76).measureText(s))*76),'FFFFFF');curt1(c,-150,-80,300,250,t+i,k);text(c,'TODAY',0,232,60,k);c.restore()
    label(c,'POSTERS DRAWN BY US',780,960,9.,42);[pp(c,'vv%d'%n,t,x+620,1010+8*n,1.3,(NEI[2],MAT[1],MAT[3])[n],-1,w=(0,477,.2+1.3*n,2.2+1.3*n),curious=.7,arm=((40,-20),(2.4+1.3*n,.5,(56,-120)))) for n,x in enumerate((1420,1610,1800))];T_(c,'ONE EXHIBITION AFTER ANOTHER',t-.2 if T<b else -1,70);T_(c,'UNTIL HE HANGS IN THE DARK IN CALIFORNIA',T-b,60,bg=YE);rl(c,x=300)
@shot(v(101)-.2)
def bury1(c,t,T):
    b=wd(101,'Elmer')-.1;d=v(102)-.1;sky(c,[(0,'6FB2DC'),(300,'A6D2E8'),(520,'E4EFE6')]);cloud(c,330+t*5,290,.9);cloud(c,1180+t*4,250,.7);wavy(c,590,'A9BF7A',22,.0026,.5);wavy(c,650,'B9CC86',14,.004,1.4);rect(c,-20,690,1960,460,'C4D592');bare(c,1660,740,430,'7A5E48',5,5,leaf=.9,lc='7FAE5E',sway=1.4*sin(t*.9))
    hatb=lambda k:(lambda c,h1,h2:(c.drawPath(ell(h1[0]+4,h1[1]+8,44,12),pt(k)),rr(c,h1[0]-20,h1[1]-26,48,32,12,pt(k))));G(c,960,930,1.);c.drawPath(ell(0,4,190,16),pt('8FA85E'));rr(c,-160,-250,320,254,26,pt('B9B4AE'));rr(c,-160,-250,300,254,26,pt('D2CEC8'));text(c,'ELMER',-10,-150,74,'4A4648');text(c,'McCURDY',-10,-76,74,'4A4648');c.restore()
    [pp(c,'bb%d'%i,t,x,g,s,co,f,head=(.14,),sad=.55,arm=((56,-60),),hold=hatb(k) if k else None) for i,(x,g,s,co,f,k) in enumerate(((300,990,1.24,cl('5A6478','3A4050','4A3226','E9B592'),1,'3A3E4A'),(560,1020,1.28,cl('8A7A6A','4A4440','8A8078','F0BFA0',mo='8A8078'),1,'5E4E3E'),(1390,1016,1.26,cl('4E6A62','36444A','2B1D2E','8A5636'),-1,'2E3A3A'),(1610,990,1.22,cl('9A6A74','6E4A54','6B4A34','F0BFA0',man=False,skirt='6E4A54'),-1,None)))]
    T_(c,'OKLAHOMA · APRIL 1977',t-.2 if T<d else -1,74);T_(c,'UNDER HIS OWN NAME',T-d,86,bg=YE);rl(c,x=960,y=1024)
# ================================================================ ending
@shot(v(103)-.2)
def shelf10(c,t,T):
    b=wd(103,'and some')-.1;d=v(104)-.1
    tenshelf(c,t+.2,None,'McCurdy');q=(T-b)/max(.1,d-b)*5;[tenmark(c,n,sm((q-i)/.5)*(1-sm((T-d)/.6))) for i,n in enumerate((1,4,5,6,7)) if T>b]
    T_(c,'TEN STORIES THAT SOUND LIKE FICTION',t-.2 if T<b else -1,64);T_(c,'SOME STILL HAVE NO ENDING',T-b if T<d else -1,74,bg=YE);T_(c,'WHICH ONE WOULD YOU HAVE BELIEVED?',T-d,64,bg=YE)
@shot(ending.start(ve(105)+.9+.2+ending.JOIN))
def outro(c,t,T):ending.draw(c,t)
