from h14 import *
from parts import part,spot
# ================================================================ 6 Kentucky
card(ve(39)+.95,6)
def farm6(c,t):
    sky(c,[(0,'4FA3D8'),(260,'86C4E8'),(480,'C4E4F0')]);wavy(c,540,'7FB06A',34,.0026,.4);wavy(c,590,'94C278',20,.004,1.6);G(c,430,690,1.);rect(c,-190,-200,380,200,'C9A06E');[c.drawLine(-190,-180+26*i,190,-180+26*i,ln('A8804E',5)) for i in range(7)];c.drawPath(poly([(-230,-192),(230,-192),(150,-320),(-150,-320)]),pt('7A5E4A'));rect(c,110,-350,50,90,'9A8A7E');rr(c,-36,-140,72,140,3,pt('5E4030'));[rr(c,q,-130,56,56,3,pt('BFE0EE')) for q in(-140,86)];c.restore()
    rect(c,-20,680,1960,500,'A9CF7E');[c.drawPath(poly(spline([(i*197%1900,720+(i*61)%320),(i*197%1900+10,702+(i*61)%320),(i*197%1900+22,720+(i*61)%320)],6),False),ln('86B45E',6)) for i in range(30)];rail6(c,1150,1940,760,.8)
def rail6(c,x0,x1,y,s):
    """a split rail fence, 1.2 m"""
    H_=1.2*M*s;[rect(c,x,y-H_,16*s,H_+8,'8A6A44') for x in range(int(x0),int(x1)+1,int(230*s))];[rect(c,x0,y-H_*q,x1-x0,13*s,'A07E54') for q in(.88,.55,.22)]
def kettle(c,x,g,s,t,stir=0.):
    """an iron kettle on three legs over a low fire, rim at .8 m"""
    fire(c,x-20*s,g-2,.34*s,t);fire(c,x+34*s,g-2,.28*s,t+1);G(c,x,g,s);[c.drawPath(tube([(q,-70),(q*1.25,0)],[8,6],4),pt('2A2C38')) for q in(-70,70)];fill(c,smooth([(-104,-172),(-112,-110),(-70,-56),(0,-44),(70,-56),(112,-110),(104,-172)],60),'3A3E4E',12,.25);c.drawPath(ell(0,-172,110,20),pt('23252F'));c.drawPath(ell(0,-170,96,14),pt('E9DFB8'));[c.drawPath(ell(52*cos(t*1.8+i*2.1),-170+8*sin(t*1.8+i*2.1),12,4),pt('FFF8E0')) for i in range(3)]
    with part(c,'liquid') as q:q is not c and q.drawPath(ell(0,-170,96,14),pt('FFFFFF'))
    c.restore()
def kettlef(c,x,g,s):
    """the front rim again, over everything that goes into the kettle"""
    G(c,x,g,s);c.save();c.clipRect(skia.Rect.MakeLTRB(-130,-172,130,-130));c.drawPath(ell(0,-171,103,17),ln('3A3E4E',9));c.restore();c.restore()
def chunk(c,x,y,s,r=0.,i=0):
    """a piece of about five centimetres; brownish, no blood"""
    G(c,x,y,s,r);c.drawPath(smooth([(-11,-3),(-5,-9),(6,-8),(12,-1),(7,7),(-6,7)],24),pt(('A8665A','96584E','B87668')[i%3]));c.drawPath(poly(spline([(-6,-2),(0,-4),(6,-2)],6),False),ln('D9A498',2.4));c.restore()
CH=[(700,1000,1.2),(1290,960,1.5),(520,960,2.),(1420,1030,2.3),(860,1050,2.6),(1160,1040,2.9),(330,1040,3.2),(1640,970,3.5),(1000,1062,3.8),(1530,1060,4.1),(620,1050,4.4),(1760,1040,4.6),(420,1040,2.2),(780,975,2.5),(1350,1045,2.7),(1590,1010,3.0),(250,985,3.3),(1230,1066,3.6),(940,1066,1.7),(1700,1000,1.9),(560,1020,3.7),(1450,975,4.0)]
def fall6(c,t,t0,n=22,s=.95):
    for i,(x,g,a) in enumerate(CH[:n]):
        u=t-t0-(a-1.2)
        if u>0:y=min(g,-40+1500*u*u*.62+300*u);chunk(c,x,y,s,i*50+(0 if y>=g else u*200),i)
@shot(v(40)-.2)
def press6(c,t,T):
    b=wd(40,'that was hard')-.1;B=b-T+t;room(c,t,'8A6E54','806549','4E3A2C',850,200);window_(c,180,220,250,320,lambda c:rect(c,170,210,280,340,'BFE0EE'));[c.drawLine(x,0,x,0,ln('5E4636',4)) for x in()]
    G(c,560,1010,1.4);[rect(c,q,-300,24,300,'3A3E4E') for q in(-130,106)];rect(c,-150,-190,300,34,'4A5064');rect(c,-150,-320,300,30,'3A3E4E');rect(c,-10,-292,20,60,'8E99A8');rect(c,-90,-234,180,24,'5E6680');rect(c,-110,-204,220,14,'F4E9C8');c.restore()
    pp(c,'pr6',t,840,1010,1.36,cl('6E8A6A','4A4038','4A3226','E9B592',mo='4A3226'),-1,shade=True,focus=.6,curious=(0.,(B,.5,.8)),lean=(.10,(.8,.5,.02)),head=(0.,(1.4,.4,.08),(2.6,.4,-.05),(3.8,.4,.08),(5.,.4,-.04)),arm=((104,-60),(.8,.5,(74,-84)),(2.2,.5,(88,-112)),(3.7,.5,(72,-80)),(B,.5,(80,-96))),hold=hk(lambda c:(rr(c,-60,-44,64,84,2,pt('F4E9C8')),rect(c,-52,-34,48,8,'3A3034'),[rect(c,-52,-18+11*i,48,4,'8E8478') for i in range(5)]),-1))
    tpaper(c,1400,580,680,720,[('BATH COUNTY,',60),('KENTUCKY',60),None,('Something fell',62),('from a clear sky.',62),None,('A woman saw it',56),('in her own yard.',56)],t-.5,back((t-.3)/.35),1.,bg='F3E7CC',head='MARCH 1876');T_(c,'A REPORT IN THE NEWSPAPERS',t-.2 if T<b else -1,70);T_(c,'HARD TO BELIEVE',T-b,84,bg=YE)
@shot(v(41)-.2)
def soap6(c,t,T):
    b=v(42)-.1;B=b-T+t;farm6(c,t);kettle(c,1080,1000,1.3,t);fall6(c,T,b+.05)
    # the stick goes from the hand, over the back rim, to a point ON the liquid; what is below the surface is hidden
    M0=c.getTotalMatrix();ts=min(t,B+.6);w_=ts*2*pi/1.;EX,EY=1080+46*sin(w_),779+8*cos(w_)
    def st(c,h1,h2):
        I=skia.Matrix();c.getTotalMatrix().invert(I);m=skia.Matrix.Concat(I,M0);p=m.mapPoints([skia.Point(EX,EY)])[0];e=np.array([p.x(),p.y()]);h=np.array(h1,float)+np.array([4.,2.]);u=nz(e-h)
        spot(c,'end',e,5)
        with part(c,'stick') as q:q.drawPath(tube([h-u*52,e],[5,5],4),pt('A8703E'))
        c.drawPath(ell(e[0],e[1]+1,13,4),pt('FFF8E0'));T<B+t-t and None
    A_=[(87,-74)]+[(q*.125,.125,(87+13*sin(q*.125*2*pi),-74-3*cos(q*.125*2*pi))) for q in range(1,90) if q*.125<=B+.6]+[(B+.9,.4,(74,-92))]
    pp(c,'cr6',t,900,1022,1.36,KEN[0],1,smile=(.6,(B+.4,.3,0.)),focus=.2,awe=(0.,(B+.5,.4,1.)),head=(0.,(B+.5,.4,-.16)),gaze=((1,.4),(B+.4,.3,(1,-1))),lean=(.08,(B+.6,.4,-.04)),arm=tuple(A_),hold=st);kettlef(c,1080,1000,1.3)
    T_(c,'MRS. CROUCH IS MAKING SOAP',t-.2 if T<b else -1,70);T_(c,'SOMETHING FALLS FROM THE SKY',T-b,72,bg=YE);rl(c)
@shot(ve(42)-.04)
def meat6(c,t,T):
    """a drawing on its own, not a place: the piece much larger than life, with its size"""
    c.drawPaint(pt('4E6A4E'));[rect(c,-20,i*150,1960,6,'466046') for i in range(8)];rr(c,392,206,1160,790,34,pt(NV,.28));rr(c,380,192,1160,790,34,pt('F4EBD6'))
    c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(410,222,1100,560),22,22),True);rect(c,400,210,1120,590,'A9CF7E');[c.drawPath(poly([(400+i*76,790),(414+i*76+9*sin(t*1.8+i*.6),590+34*sin(i*2.1)),(440+i*76,790)]),pt('86B45E')) for i in range(15)];chunk(c,960,500,16.5+.25*sin(t*2.1),7+1.2*sin(t*1.3),0);c.restore()
    k=sm((t-.2)/.6);x0,x1=770,1156;c.drawLine(x0,694,x0+(x1-x0)*k,694,ln(NV,9));c.drawLine(x0,672,x0,716,ln(NV,9));k>.98 and c.drawLine(x1,672,x1,716,ln(NV,9));label(c,'5 CM',963,740,9.,46)
    label(c,'SOME REPORTED PIECES: ABOUT 5 CM ACROSS',960,868,9.,58);label(c,'ENLARGED DRAWING',960,980,9.,42);T_(c,'IT LOOKED LIKE MEAT',t-.05,84,bg=YE)
@shot(v(44)-.2)
def taste6(c,t,T):
    b=wd(44,'and thought')-.1;B=b-T+t;flip(c,lambda:farm6(c,t+12));[chunk(c,x,g,.95,i*50,i) for i,(x,g,a) in enumerate(CH) if x not in(860,1000,1160)]
    pp(c,'t1',t,700,1010,1.42,KEN[1],1,curious=.5,focus=(0.,(1.6,.4,.7)),head=(0.,(.9,.3,-.05),(1.6,.3,.04),(2.,.3,-.03),(2.4,.3,.04),(2.8,.3,-.03),(3.2,.3,.03)),arm=((60,-50),(.4,.45,(46,-146)),(1.4,.4,(60,-60)),(B+.4,.5,(96,-110))),hold=lambda c,h1,h2:chunk(c,h1[0]+4,h1[1]-8,1.,0,0) if t<1.1 else None);pp(c,'t2',t,1240,1010,1.4,KEN[2],-1,curious=.9,awe=(0.,(1.,.5,.4),(B,.4,0.)),lean=(.02,(.6,.5,.10)),arm=((50,-40),(B+.8,.4,(80,-110))))
    T_(c,'TWO MEN REPORTEDLY TASTED IT',t-.2 if T<b else -1,70);label(c,'MUTTON?',700,330,T-wd(44,'mutton')+.1,72);label(c,'VENISON?',1240,330,T-wd(44,'venison')+.1,72,bg=YE);rl(c)
@shot(v(45)-.2)
def issue6(c,t,T):
    b=wd(45,'and a joke')-.1;c.drawPaint(pt('7A5A40'));[rect(c,-20,i*150,1960,6,'6A4C34') for i in range(8)];k=back((t-.05)/.4)
    if k>0:
        G(c,900,590,k*.97,-.8);rect(c,-690,-400,1400,830,NV,.25);rect(c,-704,-416,1400,830,'F3E7CC');text(c,'THE SAME NEWSPAPER, MARCH 1876',0,-336,70,'3A3030');rect(c,-660,-306,1312,5,'3A3030');rect(c,-6,-280,4,650,'8A7A6A');rows_(c,[('THE REPORT',76),None,('Pieces fell in a yard',58),('in Bath County.',58),('Two men tasted them.',58),('They are being',58),('examined.',58)],-650,-290,610,t-.3,.12)
        if T>b:rows_(c,[('THE FORECAST',76,'A8432E'),None,('Tomorrow: clear skies,',58),('with some meat.',58,None,'FFE38A','with some meat.',.9)],40,-290,610,T-b,.12);G(c,330,220,1.5*back((T-b-.7)/.35));fill(c,smooth([(-110,10),(-90,-60),(-10,-78),(80,-54),(108,6),(60,52),(-50,56)],60),'B8665A',8,.2);c.drawPath(smooth([(-78,2),(-62,-40),(-4,-52),(60,-34),(74,4),(40,30),(-36,32)],50),pt('D08A7C'));c.drawCircle(-10,-8,17,pt('F4E9DC'));c.restore()
        c.restore()
    pp(c,'rd6',t,1768,1010,1.2,cl('5A6E8A','3A4050','4A3226','E9B592'),-1,curious=(.6,(b-T+t+.8,.4,.1)),smile=(0.,(b-T+t+.8,.4,.9)),head=(0.,(1.4,.5,.06),(3.,.5,-.04),(b-T+t+1.6,.25,.08),(b-T+t+1.95,.25,-.05),(b-T+t+2.3,.25,.06),(b-T+t+2.7,.4,0.)),arm=((40,-20),(1.,.5,(56,-116)),(b-T+t+.9,.4,(40,-24)),(b-T+t+2.,.4,(80,-90))));label(c,'OUR SUMMARY, NOT THE REAL PAGE',900,1024,9.,40);T_(c,'A SERIOUS REPORT…',t-.2 if T<b else -1,72);T_(c,'…AND A JOKE',T-b,80,bg=YE)
@shot(v(46)-.2)
def sample6(c,t,T):
    b=wd(46,'but the')-.1;e=v(47)-.1;u=T-e
    if u<0:
        B=b-T+t;room(c,t,'6E8A8E','7A969A','5A4A3E',850,200);window_(c,180,220,250,320,lambda c:rect(c,170,210,280,340,'BFE0EE'));pp(c,'ex6',t,640,1010,1.4,cl('3E3A44','33303A','8A8078','F0BFA0',gl=1,bd='8A8078'),1,shade=False,focus=.7,curious=(0.,(B,.5,.8)),lean=(.14,(1.7,.5,.05),(2.8,.5,.15),(B,.5,.02)),head=(0.,(B+.4,.3,.05),(B+.8,.3,-.05),(B+1.2,.3,0.)),arm=((96,-66),(1.6,.5,(66,-40)),(2.7,.5,(98,-70)),(B,.5,(60,-60)),(B+1.4,.5,(58,-118)),(B+3.,.5,(62,-60))));table(c,520,1500,830,1040,'6E4A34');G(c,860,818,.85);rect(c,-46,-12,92,12,'2E3450');c.drawPath(tube([(20,-10),(40,-70),(6,-128)],[9,9,8],14),pt('2E3450'));c.save();c.translate(-6,-96);c.rotate(-24);rr(c,-14,-66,28,112,6,pt('C9973E'));rr(c,-10,-96,20,34,5,pt('2E3450'));c.restore();rect(c,-40,-34,66,7,'8E99A8');c.restore()
        [(G(c,1060+i*120,818,.5),rr(c,-40,-112,80,112,14,pt('CFE3EA',.75)),rr(c,-46,-128,92,24,7,pt('A8743E')),chunk(c,0,-22,2.2,i*30,i),c.restore()) for i in range(3)];T_(c,'THE SAMPLES ARE EXAMINED',t-.2 if T<b else -1,72);T_(c,'WHERE DID IT COME FROM? NOT CLEAR',T-b,64,bg=YE)
    else:
        room(c,t,'4A5A76','53647F','3A3644',850,200);rect(c,700,800,300,22,'8A5E40');rect(c,722,822,256,200,'6E4A34');rr(c,735,640,230,160,8,pt('CFE3F0',.16));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(735,640,230,160),8,8),ln('CFE3F0',5,.7));G(c,850,799,.52);o6(c);c.restore();lens(c,1300,560,250,lambda c:(rect(c,1000,300,600,540,'5E7298'),rect(c,1000,740,600,100,'8A5E40'),G(c,1300,742,2.7),o6(c),c.restore(),c.drawPath(poly([(1000+q,300),(1090+q,300),(970+q,840),(880+q,840)]) if (q:=(u*170)%760) else poly([(0,0),(1,0),(0,1)]),pt('FFFFFF',.20))),back((u-.5)/.35));label(c,'SAID TO BE FROM THAT DAY',1300,880,u-1.0,50);pp(c,'vi6',u,500,1010,1.4,cl('C98A3E','33405E','2B1D2E','B87A52'),1,curious=.9,lean=(.02,(.6,.5,.10),(2.4,.6,.02),(4.4,.6,.13)),head=(0.,(1.8,.4,.08),(3.,.4,-.06),(4.6,.4,.07)),arm=((40,-20),(.7,.5,(56,-120)),(2.3,.5,(44,-30)),(3.9,.5,(96,-80)),(5.4,.5,(56,-120))));T_(c,'ONE SAMPLE STILL EXISTS',u-.1,76,bg=YE)
    rl(c)
# ================================================================ 5 Kerala
card(ve(47)+.95,5)
def palm(c,x,y,s,t,h='3E8A4E'):
    G(c,x,y,s);c.drawPath(tube([(0,0),(14,-170),(-6,-350)],[17,13,10],20),pt('8A6A4A'));[c.drawPath(tube([(-6,-350),(-6+cos(a)*90,-392+sin(a)*40+4*sin(t*1.3+i)),(-6+cos(a)*170,-340+sin(a)*70+9*sin(t*1.3+i))],[8,18,3],16),pt(h if i%2 else dk(h,.15))) for i,a in enumerate((-2.9,-2.3,-1.7,-1.1,-.4,.1,3.0,3.4))];[c.drawCircle(-6+q,-342,13,pt('8A5E34')) for q in(-14,8,22)];c.restore()
def yard5(c,t,k=0.):
    """a courtyard in the south of India: tiled roof, palms, red earth"""
    sky(c,[(0,mixc('8FB8C0','6E8088',k)),(260,mixc('A9CCCC','84969A',k)),(480,mixc('C9DED2','9AA8A4',k))]);clouds(c,t,9,100,n=6,h=mixc('E3ECE8','A4AEB0',k));wavy(c,560,'4E8A56',30,.004,.3);[palm(c,x,640,s,t+x) for x,s in((110,1.),(760,.8),(1010,.95),(1840,1.05))];G(c,430,690,1.);rect(c,-250,-230,500,230,'E9D2A0');c.drawPath(poly([(-310,-216),(310,-216),(220,-360),(-220,-360)]),pt('B8573A'));[c.drawLine(-296+i*2,-232-20*i,296-i*2,-232-20*i,ln('9A4630',4)) for i in range(6)];rr(c,-50,-180,100,180,3,pt('4E6A5A'));[rr(c,q,-160,72,80,3,pt('4E6A5A')) for q in(-190,118)];[rect(c,q,-216,16,216,'C9A878') for q in(-240,224)];c.restore();rect(c,-20,680,1960,500,'B87A50');[c.drawPath(ell((i*211)%1900,740+(i*73)%310,46,8),pt('A66A44')) for i in range(14)]
def yardb(c,t,k=0.,wet=0.):
    """the same yard from the other side: the house is on the right; the ground gets wet"""
    c.save();c.translate(1920,0);c.scale(-1,1);G(c,0,-40,1.1);yard5(c,t,k);c.restore();c.restore();rect(c,-20,1020,1960,80,'B87A50')
    if wet>0:rect(c,-20,712,1960,400,'7E4E36',.34*wet);[(c.drawPath(ell(x,y,w*wet,w*.13*wet),pt('A9B6BC',.75)),c.drawPath(ell(x-w*.2,y-3,w*.5*wet,w*.04*wet),pt('D3DDE0',.7))) for x,y,w in((210,850,120),(690,800,90),(1240,840,130),(1640,930,150),(860,890,110),(1560,790,80))]
def wetcl(q,k):return {a:(mixc(b,dk(b,.34),k) if a in('jac','jac2','cuff','skirt','tro') and isinstance(b,str) else b) for a,b in q.items()}
def pot(c,x,g,s,h='AEB9C4',lv=0.,wc='BFE0EC'):
    """a round metal pot, 35 cm wide"""
    G(c,x,g,s);fill(c,smooth([(-26,-66),(-24,-56),(-42,-34),(-34,-8),(-14,0),(14,0),(34,-8),(42,-34),(24,-56),(26,-66)],60),h,8,.24);c.drawPath(ell(0,-66,28,8),pt(dk(h,.4)));lv>0 and c.drawPath(ell(0,-66+4*(1-lv),23*(.6+.4*lv),6),pt(wc));c.restore()
@shot(v(48)-.2)
def tap5(c,t,T):
    b=wd(48,'in Chang')-.1;yard5(c,t,.3);rect(c,1180,620,22,400,'7E8A98');c.drawPath(tube([(1191,630),(1130,628),(1106,652)],[11,11,9],12),pt('8E99A8'));rect(c,1132,596,36,10,'C2452E');rect(c,1144,600,10,20,'8E99A8');u=(t%2.1)/2.1;u>.5 and drop(c,1104,672+(u-.5)*2*(u-.5)*2*270,6,'BFEFFF');pot(c,1104,1000,1.5)
    pp(c,'in1',t,1330,1014,1.36,IND[0],-1,sad=.4,curious=(.5,(2.2,.5,0.)),lean=.06,arm=((60,-60),(.4,.4,(112,-126)),(1.1,.3,(108,-134)),(1.6,.3,(112,-126)),(2.4,.5,(60,-50))));pp(c,'in2',t,640,1014,1.34,IND[1],1,sad=.5,arm=((40,-30),(1.5,.5,(80,-70)),(3.4,.5,(44,-30))));pot(c,770,1010,1.5)
    T_(c,'JULY 2001: NO WATER FROM THE TAP',t-.2 if T<b else -1,66);T_(c,'CHANGANASSERRY, INDIA',T-b,76,bg=YE);rl(c)
POTS=[(540,1000,1.6),(745,1036,1.8),(960,996,1.6),(1170,1040,1.8),(1385,1004,1.6)]
@shot(v(49)-.2)
def rain5(c,t,T):
    b=v(50)-.1;d=wd(50,'was red')-.2;yardb(c,t,.8,sm((t-.6)/5.)*.7);k=sm((T-d+.25)/.7);[pot(c,x,g,s,lv=sm((t-.4)/3.),wc=mixc('BFE0EC','C2452E',k) if i in(1,3) else 'BFE0EC') for i,(x,g,s) in enumerate(POTS)]
    pp(c,'in3',t,330,1020,1.36,wetcl(IND[1],round(sm((t-.6)/5.)*7)/10),1,smile=.5,curious=(0.,(d-T+t,.4,1.)),awe=(0.,(d-T+t+.3,.4,.8)),lean=(.02,(d-T+t,.5,.12)),arm=((60,-60),(.6,.5,(90,-110)),(2.,.5,(50,-40)),(d-T+t+.2,.5,(84,-90))));rain(c,t,.55*sm((t-.1)/.8),h='DCEBF0')
    if T>d:
        z=back((T-d-.3)/.35);lens(c,1420,480,210,lambda c:(rect(c,1200,260,440,440,'8A96A4'),c.drawPath(ell(1420,480,185,185),pt('AEB9C4')),c.drawPath(ell(1420,480,150,150),pt('C2452E')),[c.drawPath(ell(1420+70*sin(i*2.),470+60*cos(i*2.9),26+18*((t*1.2+i*.3)%1),(26+18*((t*1.2+i*.3)%1))*.6),ln('E0705A',5,1-(t*1.2+i*.3)%1)) for i in range(4)]),z)
    T_(c,'POTS CATCH THE RAIN',t-.2 if T<b else -1,76);T_(c,'JULY 25, 2001',T-b if T<d else -1,76);T_(c,'IN SOME POTS, THE RAIN IS RED',T-d,70,bg=YE);rl(c)
@shot(v(51)-.2)
def area5(c,t,T):
    b=wd(51,'about two')-.1;c.drawPaint(pt('7FB06E'));[c.drawPath(ell((i*283)%1980,(i*167)%1120,90+(i*31)%60,50+(i*17)%30),pt(('72A462','8ABB78')[i%2])) for i in range(40)];c.drawPath(poly(spline([(-40,820),(400,700),(900,760),(1400,560),(1980,600)],30),False),ln('E3D2AC',26));c.drawPath(poly(spline([(700,-40),(780,400),(900,760),(860,1120)],30),False),ln('E3D2AC',22))
    [(rect(c,x,y,44,34,('B8573A','C98A5E','D9D2C4')[i%3]),rect(c,x,y+15,44,4,dk('B8573A',.2))) for i in range(70) for x,y in [((i*149)%1860+20,(i*97)%1000+40)] if abs(y-760+(x-900)*.2)>50];k=sm((T-b+.6)/.9);k>0 and (c.drawPath(ell(980,560,430*k,290*k),pt('C2452E',.28)),c.drawPath(ell(980,560,430*k,290*k),ln_('C2452E',10,(28,20))));label(c,'ABOUT 2 SQUARE KILOMETERS',980,560,T-b,72,bg=YE);T_(c,'ONE SMALL SHOWER',t-.2,76);rl(c,s='DRAWING, NOT TO SCALE',x=1650)
def lab5(c,t):room(c,t,'DDE8E4','D2DFDA','8E9AA0',850,220);window_(c,200,200,280,340,lambda c:(rect(c,190,190,300,360,'BFD9CE'),palm(c,340,600,.9,t)));rect(c,1300,300,420,14,'8E99A8');[(rr(c,1320+i*80,300-h,50,h,5,pt(k))) for i,(h,k) in enumerate(((70,'7FB8C8'),(90,'E0C46A'),(60,'C98A8A'),(84,'8AB88A'),(66,'A8A0C8')))]
def petri(c,x,y,w,k=0.):
    """the dish from above; the patch grows in it, never over the rim"""
    c.drawPath(ell(x,y+10,w*1.04,w*.40),pt(NV,.18));c.drawPath(ell(x,y,w,w*.38),pt('D9EAF0'));c.drawPath(ell(x,y,w,w*.38),ln('9AB4C2',9));c.drawPath(ell(x,y+4,w*.88,w*.31),pt('F4EBCB'));[c.drawPath(ell(x+a*w*.8,y+4+b*w*.27,w*(.012+.10*k*q),w*(.006+.045*k*q)),pt(h)) for a,b,q,h in((-.45,-.2,1.,'C2452E'),(.1,.25,1.2,'B8573A'),(.5,-.1,.9,'C2452E'),(-.12,-.45,.7,'8E9A4A'),(.34,.55,.6,'B8573A'),(-.6,.4,.5,'8E9A4A'))]
@shot(v(52)-.2)
def labo5(c,t,T):
    b=wd(52,'and found')-.1;B=b-T+t;lab5(c,t);pp(c,'re5',t,600,1010,1.42,IND[2],1,shade=False,focus=(.2,(B-.6,.4,.8)),lean=(.02,(B-.6,.6,.18)),arm=((76,-70),(1.,.5,(90,-96)),(B-.6,.5,(100,-80))),hold=lambda c,h1,h2:(rr(c,h1[0]+0,h1[1]-26,13,40,5,pt('E3F0F4')),rr(c,h1[0]+2,h1[1]-8,9,20,4,pt('C2452E'))) if T<b-.6 else None);table(c,540,1500,830,1040,'7E8A98');mic5(c,860,818,.9)
    lens(c,1300,520,240,lambda c:(rect(c,1050,270,500,500,'F4E4DC'),[(c.drawPath(ell(1300+170*sin(i*2.4)+8*sin(t+i),520+165*cos(i*1.7)+8*cos(t*.8+i),15+(i%3)*4,12+(i%3)*3,i),pt('C2452E')),c.drawPath(ell(1300+170*sin(i*2.4)+8*sin(t+i),520+165*cos(i*1.7)+8*cos(t*.8+i),6,5,i),pt('E88A6A'))) for i in range(17)]),back((T-b-.1)/.35));label(c,'ENLARGED',1300,795,T-b-.5,44);T_(c,'THE WATER GOES TO A LABORATORY',t-.2 if T<b else -1,66);T_(c,'TINY PARTICLES',T-b,84,bg=YE);rl(c)
def mic5(c,x,g,s):G(c,x,g,s);rect(c,-50,-12,100,12,'3A4058');c.drawPath(tube([(24,-10),(46,-70),(8,-128)],[10,10,9],14),pt('E9EEF2'));c.save();c.translate(-6,-96);c.rotate(-24);rr(c,-14,-66,28,112,6,pt('E9EEF2'));rr(c,-10,-96,20,34,5,pt('3A4058'));c.restore();rect(c,-40,-34,66,7,'3A4058');c.restore()
@shot(v(53)-.2)
def grow5(c,t,T):
    b=wd(53,'and waited')-.1;e=v(54)-.1;f=v(55)-.1;B=e-T+t;lab5(c,t+5.8);k=sum(sm((T-e-.55*i)/.45) for i in range(3))/3;pp(c,'re6',t,600,1010,1.42,IND[2],1,shade=False,focus=.5,smile=(.2,(B+.3,.4,.8)),joy=(0.,(B+.6,.4,.6)),lean=(.10,(B,.5,.16)),gaze=(1,.5),arm=((104,-84),(1.7,.5,(50,-50)),(B+.5,.5,(80,-100))),hold=lambda c,h1,h2:(c.drawPath(tube([(h1[0]-6,h1[1]-34),(h1[0]+22,h1[1]+26)],[7,3],4),pt('C98A8A')),) if t<1.8 else None);table(c,540,1500,830,1040,'7E8A98');mic5(c,860,818,.9);petri(c,755,811,24,k);lens(c,1260,540,265,lambda c:(rect(c,970,250,600,600,'B8C6CC'),petri(c,1260,550,232,k)),back((t-.7)/.35));label(c,'THE DISH, ENLARGED',1260,850,t-1.1,46)
    T_(c,'A DISH MADE FOR GROWING THINGS',t-.2 if T<b else -1,66);T_(c,'WAITING…',T-b if T<e else -1,80);T_(c,'THE PARTICLES START TO GROW',T-e if T<f else -1,70,bg=YE);T_(c,'THEY ARE LIVING MICROORGANISMS',T-f,68,bg=YE);rl(c)
@shot(v(56)-.2)
def alga5(c,t,T):
    b=v(57)-.1;u=T-b
    if u<0:
        dots(c,'3E6A5E','477468',t);lens(c,620,600,330,lambda c:(rect(c,280,260,700,700,'EAF0D8'),[(lambda x,y,i:[c.drawPath(ell(x+q*46*cos(.5*i),y+q*46*sin(.5*i),27,21,.5*i),pt('D9803E' if (q+i)%2 else 'C2602E')) or c.drawPath(ell(x+q*46*cos(.5*i),y+q*46*sin(.5*i),10,8),pt('F0B46A')) for q in range(6)])(400+110*i+6*sin(t+i),430+(i%3)*140,i) for i in range(5)]),back((t-.05)/.35));label(c,'ENLARGED DRAWING',620,985,9.,42);label(c,'AN ALGA',1390,520,T-wd(56,'alga')+.15,92);label(c,'TRENTEPOHLIA',1390,680,T-wd(56,'Trente')+.1,100,bg=YE)
    else:
        yardb(c,u+8,.8,1.);[pot(c,x,g,s,lv=1.,wc='C2452E' if i in(1,3) else 'BFE0EC') for i,(x,g,s) in enumerate(POTS)];pp(c,'in5',u,330,1020,1.36,wetcl(IND[1],1.),1,curious=1.,head=(0.,(.4,.5,-.14)),gaze=(1,-1),arm=((40,-20),(.7,.5,(52,-124))));rain(c,u,.5,h='DCEBF0');question(c,1080,400,330,(u-.3)/.4);T_(c,'HOW DID IT GET INTO THE RAIN?',u-.1,70,bg=YE);rl(c)
# ================================================================ 4 Mattoon
card(ve(57)+.95,4)
def bedr4(c,t,cur=1.):
    room(c,t,'3E3A54','46415C','2E2838',850,180);window_(c,1240,190,320,400,lambda c:(rect(c,1230,180,340,420,'1A1E38'),glow(c,1480,300,220,'FFC86A',.35),bare(c,1330,640,420,'0E1024',4,4)),'5A4A5E')
    [c.drawPath(poly([(x,170),(x+100*d,170),(x+(70+24*sin(t*1.3)*cur)*d,400),(x+(96+34*sin(t*1.3+.5)*cur)*d,610),(x,610)]),pt('8A7AA0',.92)) for x,d in((1220,1),(1580,-1))];rect(c,1200,160,400,12,'C9973E')
@shot(v(58)-.2)
def smell4(c,t,T):
    b=wd(58,'reported')-.1;B=b-T+t;bedr4(c,t);bed8(c,620,1000,1.7,'7E6A8E','5E4034');k=sm((T-b-.5)/.8);c.save();c.clipRect(skia.Rect.MakeXYWH(200,0,900,780))
    if k<.02:c.drawPath(ell(306,760,52,44),pt('F0BFA0'));c.drawPath(smooth([(248,770),(256,716),(306,706),(342,730),(300,740),(290,790)],30),pt('6B3A2A'));c.drawLine(318,752,334,756,ln('5A3A34',4))
    c.save();c.translate(-60*(1-k),190*(1-k));k>.02 and pp(c,'ma4',t,480,1130,1.5,MAT[0],1,shade=False,curious=(0.,(B+.6,.4,1.)),sad=(0.,(B+2.2,.5,.6)),head=(0.,(B+1.,.3,-.10),(B+1.6,.3,0.),(B+2.,.3,-.10)),arm=((40,-20),(B+2.4,.5,(46,-134))));c.restore();c.restore();G(c,620,1000,1.7);rr(c,-120,-140,338,72,18,pt('7E6A8E'));rr(c,-216,-134,440,50,14,pt('7E6A8E'));c.restore()
    if k<.02:c.drawPath(ell(306,752,52,40),pt('F0BFA0'));c.drawPath(smooth([(250,766),(256,712),(306,704),(340,724),(300,736),(288,786)],30),pt('6B3A2A'));c.drawLine(318,748,334,752,ln('5A3A34',4))
    T_(c,'MATTOON, ILLINOIS · SEPTEMBER 1944',t-.2 if T<b else -1,64);T_(c,'A SWEET SMELL IN THE HOUSE',T-b,72,bg=YE);rl(c)
@shot(v(59)-.2)
def weak4(c,t,T):
    b=wd(59,'and some')-.1;B=b-T+t;room(c,t,'4A4460','534C6A','33293A',850,180);door(c,1120,850,1.5,'7A5A4A',op=1.);rect(c,1120-.465*M*1.5,850-2.1*M*1.5,.94*M*1.5,2.1*M*1.5,'2A2844');rect(c,900,250,30,600,'6E5046') if 0 else None;lamp(c,t,260,240,.03)
    pp(c,'mw',t,960,1000,1.42,MAT[1],1,sad=.8,relief=.1,lean=(.05,(B,.6,.20)),arm=((60,-50),(.4,.5,(76,-120)),),crouch=(0.,(B,.6,.22)));pp(c,'ww',t,720,1006,1.36,MAT[0],1,curious=.4,sad=.5,lean=(.02,(B,.5,.12)),arm=((60,-60),(B-.2,.5,(100,-90))))
    T_(c,'SOME FEEL SICK',t-.2 if T<b else -1,80);T_(c,'SOME CAN HARDLY MOVE',T-b,76,bg=YE);rl(c)
def lampd(c,x,g,s,t,k=1.):G(c,x,g,s);rect(c,-9,-900,18,900,'2A2A3E');rect(c,-24,-30,48,30,'2A2A3E');c.drawPath(tube([(0,-890),(40,-930),(100,-920)],[8,8,7],14),pt('2A2A3E'));c.drawPath(poly([(72,-918),(130,-918),(144,-884),(58,-884)]),pt('3A3A50'));c.restore();k>0 and (glow(c,x+101*s,g-876*s,330*s,'FFC23E',.5*k),c.drawPath(poly([(x+70*s,g-884*s),(x+132*s,g-884*s),(x+360*s,g),(x-170*s,g)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,float(g-884*s)),skia.Point(0,float(g))],[col('FFD66B',.34*k),col('FFD66B',.10*k)]))),c.drawPath(ell(x+101*s,g-882*s,30*s,8*s),pt('FFF1B8')))
def st4(c,t,n=0):
    """a street with wooden houses under yellow lamps"""
    sky(c,[(0,'141832'),(300,'1E2342'),(560,'2C2E4E')]);stars(c,t,50)
    for i,(x,w,h) in enumerate(((230,380,'4A4A62'),(800,420,'524A5E'),(1500,460,'464C64'))):rect(c,x-w/2,470,w,260,h);[c.drawLine(x-w/2,490+24*q,x+w/2,490+24*q,ln(dk(h,.18),3)) for q in range(10)];c.drawPath(poly([(x-w/2-26,480),(x,340),(x+w/2+26,480)]),pt('2A2A40'));rr(c,x-w*.34,540,72,90,3,pt('FFD98A' if (i+n)%2 else '262A44'));rr(c,x+w*.14,540,72,90,3,pt('262A44' if (i+n)%2 else 'FFD98A'));rr(c,x-26,590,56,140,3,pt('2E2A3E'))
    rect(c,-20,726,1960,60,'33364E');rect(c,-20,782,1960,12,'4A4C62');rect(c,-20,794,1960,400,'262940')
def shadowf(c,x,y,s,t,k=1.):
    """a branch in front of a lamp: could be somebody, could be a tree"""
    G(c,x,y,s);bare(c,0,0,430,'0E1024',11,4,sway=2.2*sin(t*1.1));c.restore()
@shot(v(60)-.2)
def curtain4(c,t,T):
    b=v(61)-.1;d=wd(61,'a figure')-.1;B=d-T+t;room(c,t,'3E3A54','46415C','2E2838',900,180);x0,y0,w,h=900,170,760,640;c.save();c.clipRect(skia.Rect.MakeXYWH(x0,y0,w,h));rect(c,x0,y0,w,h,'2E3250');glow(c,1500,360,430,'FFC23E',.55);k=sm((T-d+.5)/1.4)
    # behind the cloth: a trunk with a round crown of leaves. It never becomes a person
    c.saveLayerAlpha(None,int(200*k));G(c,1320,900,1.);bare(c,0,0,640,'14172E',7,5,leaf=.85,lc='14172E',sway=3*sin(t*1.1));c.restore();c.restore();[c.drawPath(poly([(x0+i*76,y0),(x0+i*76+38,y0),(x0+i*76+38+6*sin(t+i),y0+h),(x0+i*76+6*sin(t+i),y0+h)]),pt('9A8AB0',.34)) for i in range(11)];rect(c,x0,y0,w,h,'8A7AA0',.30);c.restore();c.drawRect(skia.Rect.MakeXYWH(x0,y0,w,h),ln('5A4A5E',20))
    pp(c,'cu1',t,360,1030,1.46,MAT[1],1,fear=(0.,(B,.4,.8)),curious=.6,lean=(.02,(B+.1,.4,-.06)),arm=((40,-20),(B+.3,.5,(108,-120))));pp(c,'cu2',t,640,1036,1.40,MAT[0],1,fear=(0.,(B+.2,.4,.9)),sad=.3,arm=((50,-50),(B+.3,.4,(48,-130))));T_(c,'THE PART THAT KEPT THE TOWN AWAKE',t-.2 if T<b else -1,62);T_(c,'A FIGURE OUTSIDE?',T-d,84,bg=YE);rl(c)
def lant(c,h1,h2):a=np.array(h1,float);glow(c,a[0]+6,a[1]+42,120,'FFC23E',.45);c.drawPath(poly(spline([(a[0]-12,a[1]+16),(a[0]+6,a[1]-4),(a[0]+24,a[1]+16)],8),False),ln('4A4438',4));rect(c,a[0]-12,a[1]+18,36,44,'FFD98A');rect(c,a[0]-16,a[1]+12,44,8,'4A4438');rect(c,a[0]-16,a[1]+60,44,8,'4A4438')
@shot(v(62)-.2)
def watch4(c,t,T):
    b=wd(62,'and residents')-.1;e=v(63)-.1;B=b-T+t;st4(c,t);lampd(c,1180,790,.72,t);x=lerp(-420,2500,min(1,t/6.4));car54(c,x,905,.86,'2E3450',1,old=True);G(c,x,905,.86);c.restore();[c.drawPath(poly([(x+330,850),(x+980,800),(x+980,915),(x+330,870)]),pt('FFF1C0',.16))]
    rect(c,-20,935,1960,200,'33303E');[pp(c,'wt%d'%i,t,q,1050,1.34,MAT[j],f,focus=.4,fear=.15,hold=lant,arm=((66,-60),(1.+i,.5,(84,-84))),head=(0.,(1.4+i,.6,-.04),(3.+i,.6,.03))) for i,(q,j,f) in enumerate(((420,2,1),(1520,3,-1)))]
    T_(c,'POLICE AND RESIDENTS KEEP WATCH',t-.2 if T<e else -1,64);T_(c,'33 PEOPLE REPORT IT IN 12 DAYS',T-wd(63,'thirty')+.1,82,bg=YE);rl(c,s=REC)
@shot(v(64)-.2)
def chief4(c,t,T):
    b=v(65)-.1;d=wd(65,'and that fear')-.1;B=b-T+t;room(c,t,'5E5E70','68687C','4A3E3E',850,180);k=1.
    rr(c,820,190,980,650,12,pt('6E4A34'));rr(c,840,210,940,610,6,pt('EFE6CC'));[c.drawLine(840,300+i*130,1780,300+i*130,ln('CDBF9A',10)) for i in range(4)];[c.drawLine(900+i*150,210,900+i*150,820,ln('CDBF9A',10)) for i in range(6)]
    G(c,960,420,1.);rect(c,-60,-50,130,70,'8A5A4A');[c.drawPath(poly([(-60+i*43,-50),(-60+i*43,-76),(-17+i*43,-50)]),pt('8A5A4A')) for i in range(3)];rect(c,40,-120,20,72,'6E4438');c.restore();label(c,'FACTORY',965,500,9.,44)
    H_=[(1370,380),(1520,330),(1650,430),(1440,560),(1600,610),(1290,660)];[(z:=max(0.,sin(t*2.6-i*1.05))**6,z>.02 and glow(c,x,y-10,95,'F2B53A',.8*z),G(c,x,y,1+.35*z),rect(c,-26,-20,52,40,'5E7A9A'),c.drawPath(poly([(-36,-18),(0,-50),(36,-18)]),pt('3A4A66')),c.restore()) for i,(x,y) in enumerate(H_)];label(c,'HOUSES',1500,720,9.,44)
    u=T-wd(65,'was carrying');[arrow(c,(1080,390+i*44),(1250+20*sin(t*2+i),(370,430,540)[i]),'4E8A9E',sm((u-.15*i)/.8),13) for i in range(3)];label(c,'WIND?',1165,320,u-.3,62,bg=YE)
    pp(c,'co4',t,560,1010,1.44,COLE,1,focus=.5,curious=.3,head=(0.,(1.6,.4,.06),(2.8,.4,-.06),(4.,.4,.05)),arm=((50,-40),(.8,.5,(112,-120)),(2.,.5,(90,-70)),(3.1,.5,(114,-140)),(B+3.6,.5,(70,-90)),(B+5.,.5,(112,-110))));T_(c,'POLICE CHIEF C. E. COLE',t-.2 if T<b else -1,72);T_(c,'FUMES FROM A FACTORY?',T-b if T<d else -1,76,bg=YE);T_(c,'AND FEAR DOES THE REST?',T-d,74,bg=YE);rl(c,s='OUR OWN MAP, NOT TO SCALE',x=1540)
@shot(v(66)-.2)
def nobody4(c,t,T):
    b=v(67)-.1;d=wd(67,'or that')-.1;st4(c,t+7,1);lampd(c,700,900,.82,t);wind=.4+2.6*sm((T-d)/1.);x0,g=960,905
    # one tree and its own shadow on the road, away from the lamp: branches like arms, but nobody is there
    G(c,1225,905,1.24);bare(c,0,0,560,'14172E',7,5,leaf=1.,lc='1E2A3A',sway=wind*sin(t*1.7));c.restore();c.save();c.translate(1225,905);c.skew(-1.5,0);c.scale(1.,-.36) if 0 else c.scale(1.,.0001+.36);c.scale(1,-1);c.saveLayerAlpha(None,150);bare(c,0,0,560,'070918',7,5,leaf=1.,lc='070918',sway=wind*sin(t*1.7));c.restore();c.restore()
    T_(c,'NO ATTACKER WAS EVER CAUGHT',t-.2 if T<b else -1,72);T_(c,'WAS SOMEONE OUT THERE?',T-wd(67,'that someone')+.1 if T<d else -1,76);T_(c,'OR WAS NOBODY THERE?',T-d,78,bg=YE);rl(c)
