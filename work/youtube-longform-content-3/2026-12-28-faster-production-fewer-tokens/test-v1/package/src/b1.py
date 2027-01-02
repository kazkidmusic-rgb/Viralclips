from x import *
import ending
card(ve(0)+.45,3)
def spade(dx,dy):
    def hold(c,h1,h2):x,y=float(h1[0])+dx,float(h1[1])+dy;c.drawLine(x,y-70,x,y+104,ln('A8703E',9));c.drawLine(x-15,y-70,x+15,y-70,ln('A8703E',9));c.drawPath(poly([(x-19,y+100),(x+19,y+100),(x+17,y+146),(x,y+162),(x-17,y+146)]),pt('8E99A8'))
    return hold
@shot(v(1)-.2)
def dug(c,t,T):
    farm(c,t);c.drawPath(ell(960,960,560,118),pt('7A5032'));c.drawPath(ell(960,978,516,94),pt('5E3A24'));c.save();c.clipPath(ell(960,970,522,100),skia.ClipOp.kIntersect,True);giant(c,960,1000+90*(1-sm((t-1.)/2.)),.98);c.restore()
    for i,x in enumerate((290,1630)):man_(c,'dg%d'%i,t,x,1010,1.25,OLD[i],f=1 if i==0 else -1,pose=P(awe=(0.,(1.+.4*i,.4,1.)),smile=.1,gaze=(1,.6),arm=((66,-24),(1.+.4*i,.4,(70,-34)),(2.6,.5,(66,-24))),bl=(1.4,4.)),hold=spade(*((0,0),(62,-6))[i]))
    label(c,'CARDIFF, NEW YORK, 1869',800,120,t-.4 if T<wd(1,'was unc')+.6 else -1,72,bg=YE);label(c,'A HUGE FIGURE IN THE GROUND',800,120,T-wd(1,'was unc')-.6,68)
@shot(v(2)-.2)
def show(c,t,T):
    from math import sin
    farm(c,t);X,Y,Z=1230,980,1.75                       # the tent stands with its open side to the left: people go in there and are gone behind the cloth
    c.save();c.translate(X,Y);c.scale(Z,Z);c.drawPath(ell(0,2,360,20),pt(NV,.18));c.drawPath(poly([(-330,0),(-330,-150),(-292,-182),(-120,-182),(-120,0)]),pt('2E2230'));c.restore()
    L=X-330*Z                                           # left edge of the tent
    P_=[(k,L+40-118*k+58*t) for k in range(9)];C_=('4A5A7A','7A4A5A','5E6E4E','8A6A4A','6E7A8A','9A5A4A','4A5A7A','8A6A4A','5E6E4E')
    c.save();c.clipRect(skia.Rect.MakeLTRB(-50,0,L+112*Z,1080));[dot_man(c,x,968,2.3,C_[k],t,0,step=t*5+k*1.3) for k,x in reversed(P_) if x<L+140*Z];c.restore()
    c.save();c.translate(X,Y);c.scale(Z,Z);rect(c,-331,-152,113,68,'D8C9A8');H_=('F6EEDC','D9583E')
    for k in range(5):c.drawPath(poly([(0,-420),(-220+k*110,-150),(-110+k*110,-150)]),pt(H_[(k+1)%2]));rect(c,-220+k*110,-152,111,152,('E8DEC8','BF4A34')[(k+1)%2])
    c.drawPath(poly([(0,-420),(-330,-150),(-220,-150)]),pt(H_[0]));c.drawLine(-328,0,-328,-152,ln('6B4E36',9))   # roof above the open side, with its pole
    c.drawPath(poly([(-222,-150),(-222,0),(-196,0),(-206,-80)]),pt('8E3226'))
    c.drawLine(0,-420,0,-500,ln('6B4E36',8));c.drawPath(poly([(0,-498),(45,-490+8*sin(t*4)),(90,-494),(90,-452),(45,-448+8*sin(t*4)),(0,-452)]),pt('FFCD40'));c.restore()
    label(c,'“A REMARKABLE FIND”',700,120,t-.2,76);badge(c,'claim',t-.4,1380)
def carve(c,t,x=560,y=640):
    giant(c,x,y,.8);man_(c,'cv',t,x+20,y+10,.95,OLD[3],pose=lambda q:dict(gaze=(-1,.8),arm=(70,-30-40*abs(sin(q*5))),lean=.12));spark(c,x-40,y-120,(t*1.0)%1.25*.8,'FFFFFF',n=6,R=70)
def tools(s,x,tip,t):
    """a chisel whose point stays on the gypsum, and a mallet that taps its other end; positions in the carver's own units"""
    def hold(c,h1,h2):
        p=np.array([(tip[0]-x)/s,tip[1]/s]);h=np.array([float(h1[0]),float(h1[1])]);u=(p-h)/np.linalg.norm(p-h);e=h-u*24;c.drawLine(*map(float,h),*map(float,p),ln('8A929C',7));c.drawLine(*map(float,e),*map(float,h+u*14),ln('C9973E',11))
        q=abs(sin(t*4.2));m=e-u*(6+34*q)+np.array([0,-10*q]);g=np.array([float(h2[0]),float(h2[1])]);c.drawLine(*map(float,g),*map(float,m),ln('7A5A3E',8));c.save();c.translate(*map(float,m));c.rotate(math.degrees(math.atan2(u[1],u[0])));rr(c,-26,-17,26,34,5,pt('5B4334'));c.restore()
    return hold
@shot(v(3)-.2)
def bury(c,t,T):
    b=wd(3,'and secretly')-.1
    if T<b:
        c.drawPaint(pt('8A6A52'));[rect(c,i*200,0,8,820,'7A5A44') for i in range(11)];rect(c,-20,800,1960,300,'6B4E3A');rr(c,500,700,1100,40,10,pt('A8703E'));[rect(c,q,738,44,150,'8A5A32') for q in(540,1040,1516)];giant(c,1040,650,1.1);man_(c,'cv',t,370,1010,1.4,OLD[3],hold=tools(1.4,370,(592,582),t),pose=lambda q:dict(gaze=(1,.3),lean=.06,arm=(84,-66),arm2=(34-20*abs(sin(q*4.2)),-78-8*abs(sin(q*4.2)))));0<t and spark(c,592,574,(t*1.33)%1.,'FFFFFF',n=5,R=46,seed=1);label(c,'CARVED FROM GYPSUM',800,120,t-.2,76,bg=YE)
    else:
        u=T-b;cut_(c,t,1.);c.drawPath(poly([(640,560),(1280,560),(1256,800),(664,800)]),pt('3E2A24'));giant(c,960,790,.62);f=sm((u-.9)/1.9);c.save();c.clipRect(skia.Rect.MakeLTRB(400,lerp(810,560,f),1500,820));c.drawPath(poly([(640,560),(1280,560),(1256,802),(664,802)]),pt('6E4A34'));c.restore();[man_(c,'by%d'%i,t,x,566,.78,OLD[(3,2)[i]],f=1-2*i,pose=P(gaze=(1,.8),arm=(70,-10),bl=(1.5,))) for i,x in enumerate((520,1400))];label(c,'1868: SECRETLY BURIED',800,120,u-.1,76,bg=YE);label(c,'OUR ILLUSTRATION, SEEN FROM THE SIDE',1400,985,u-.3,44)
    badge(c,'ev',t-.4,620 if T<b else 70)
@shot(v(4)-.2)
def october(c,t,T):
    cut_(c,t,0.);q=sm(t/1.6);c.drawPath(poly([(640,560),(1280,560),(1256,800),(664,800)]),pt('6E4A34'));c.save();c.clipRect(skia.Rect.MakeLTRB(400,550,1500,lerp(560,804,q)));c.drawPath(poly([(640,560),(1280,560),(1256,800),(664,800)]),pt('4A3228'));giant(c,960,790,.62);c.restore();[man_(c,'oc%d'%i,t,x,566,.78,OLD[i],f=(1,1,-1)[i],pose=P(awe=(0.,(.5+.3*i,.4,1.)),smile=.2,gaze=(1,.6),arm=((40,-20),(.6+.3*i,.4,(92,-150 if i!=1 else -70))),bl=(1.4,3.))) for i,x in enumerate((300,520,1400))];label(c,'OCTOBER 1869: “DISCOVERED”',800,120,t-.2,74,bg=YE)
@shot(v(5)-.2)
def guide_(c,t,T):
    dots(c,'B9D8D2','A9CCC5',t);guide(c,'gg',t,360,s=1.5,at=(.9,));board(c,980,560,600,740,back(t/.35));__import__('readable').rep(c,984,552,.94,t,back(t/.4),'SUMMARY',[('Made of gypsum',50),('Carved in 1868',50),('Secretly buried in 1868',50),('“Found” in October 1869',50),None,('American Antiquarian',38,'6B5C50'),('Society',38,'6B5C50')]);k=back((t-1.6)/.35);k>0 and (c.save(),c.translate(1555,560),c.scale(k*.4,k*.4),rr(c,-500,-260,1000,440,60,pt('FFFFFF')),giant(c,0,60,.9),c.restore());label(c,'THE DISCOVERY WAS STAGED',800,120,t-.5,74,bg=YE);badge(c,'ev',t-.7,1400)
@shot(v(6)-.2)
def press(c,t,T):
    b=wd(6,'including')-.1;d=wd(6,'record the')-.1;dots(c,'5E3E4E','6A4858',t)
    for i,x in enumerate((380,960,1540)):a=t-.4*i;__import__('readable').news(c,x,590,.78,('THE NEWS','JOURNAL','GAZETTE')[i],'1869' if i!=1 else 'DECEMBER 1869',((('A GIANT',84),('IS DUG UP',84),None,('Farm in Cardiff,',56),('New York',56)),(('WHO MADE',84),('THE GIANT?',84),None,('People argue',56),('about the find',56)),(('IS IT REAL?',84),None,('Some say yes.',56),('Some say it is',56),('a trick.',56)))[i],a,back(a/.35),(-4,2,4)[i]);i==1 and T>b+.4 and c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-140,394,280,46),12,12),ln('E0453A',9,min(1,(T-b-.4)*4)))
    label(c,'PAPERS FROM THAT TIME',800,110,t-.4 if T<b else -1,70);label(c,'DECEMBER 1869',800,110,T-b if T<d else -1,76,bg=YE);label(c,'THEY RECORD THE CONTROVERSY',800,110,T-d,68,bg=YE);label(c,'DRAWN EXAMPLES',1560,690,t-.6,40)
@shot(v(7)-.2)
def saying(c,t,T):
    b=v(8)-.1;dots(c,'F2D9A8','EACF9A',t);k=back(t/.35);__import__('readable').news(c,480,542+4*sin(t*1.5),.86,'THE NEWS','1869',(('A GIANT',84),('IS DUG UP',84),None,('Farm in Cardiff,',56),('New York',56)),t,k,-3+1.8*sin(t*1.2));label(c,'WHAT PEOPLE SAID',480,945,t-.5,60);label(c,'DRAWN EXAMPLE',480,1018,9,40);q=back((T-b)/.35);panel(c,1360,560,780,440,q);q>.8 and (giant(c,1350,650,.78),lens(c,1090+520*(.5+.5*sin((T-b)*.9-1.4)),590,88,lambda c:(c.drawPaint(pt('FFFFFF')),c.save(),c.translate(1090+520*(.5+.5*sin((T-b)*.9-1.4)),590),c.scale(1.7,1.7),c.translate(-(1090+520*(.5+.5*sin((T-b)*.9-1.4))),-590),giant(c,1350,650,.78),c.restore()),1,NV,True));label(c,'WHAT THE OBJECT SHOWS',1360,960,T-b-.3,60,bg=EVD);label(c,'CHECK ONE AGAINST THE OTHER',800,120,T-b-.5,70,bg=YE)
@shot(v(9)-.2)
def lines2(c,t,T):
    b=v(10)-.1;d=v(11)-.1;dots(c,'2E4A66','365474',t);X=lambda m:260+m*62           # months since January 1868
    k=sm(t/.9);c.drawLine(260,380,260+1400*k,380,ln('FFFFFF',10));[(c.drawLine(X(m),362,X(m),398,ln('FFFFFF',8)),text(c,s,X(m),340,50,'BFD6E6')) for m,s in((0,'1868'),(12,'1869')) if k>.3+.05*m];a=wd(9,'reported')-.1
    label(c,'WHAT THE PUBLIC SAW',560,250,t-.5,52);u=T-a;u>0 and (c.drawCircle(X(21.5),380,30*back(u/.3),pt(CLM)),label(c,'OCTOBER 1869: “FOUND”',X(19.4),470,u-.1,54))
    if T>b:
        q=sm((T-b)/.9);c.drawLine(260,740,260+1400*q,740,ln('FFFFFF',10));label(c,'WHAT REALLY HAPPENED',570,610,T-b-.1,52,bg=EVD);u=T-wd(10,'carving')+.1
        for m,s,z,off in((4,'CARVED',0,0),(10.5,'BURIED, 1868',.6,0),(21.5,'DUG UP',1.2,0)):u_=u-z;u_>0 and (c.drawCircle(X(m),740,30*back(u_/.3),pt(EVD)),label(c,s,X(m),830,u_-.1,54))
        q>.9 and u>1.6 and c.drawLine(X(21.5),520,X(21.5),700,ln(YE,6))
    label(c,'SAME FIGURE, TWO VERY DIFFERENT STORIES',860,985,T-d,60,bg=YE);label(c,'TWO TIMELINES' if 0 else 'PUT IT ON A TIMELINE',800,120,t-.2,72,bg=YE)
@shot(ending.start(wd(12,'join')))
def outro(c,t,T):ending.draw(c,t)
