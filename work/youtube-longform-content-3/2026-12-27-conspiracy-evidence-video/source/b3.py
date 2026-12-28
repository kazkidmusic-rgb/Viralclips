from x import *
import ending
# ================================================================ 3 the Cardiff Giant
card(ve(75)+.45,3)
@shot(v(76)-.2)
def dug(c,t,T):
    farm(c,t);c.drawPath(ell(960,960,560,118),pt('7A5032'));c.drawPath(ell(960,978,516,94),pt('5E3A24'));c.save();c.clipPath(ell(960,970,522,100),skia.ClipOp.kIntersect,True);giant(c,960,1000+90*(1-sm((t-1.)/2.)),.98);c.restore()
    for i,x in enumerate((290,1630)):man_(c,'dg%d'%i,t,x,1010,1.25,OLD[i],f=1 if i==0 else -1,pose=P(awe=(0.,(1.+.4*i,.4,1.)),smile=.1,gaze=(1,.6),arm=((60,-10),(1.+.4*i,.4,(84,-60)),(2.6,.5,(50,0))),bl=(1.4,4.)))
    label(c,'CARDIFF, NEW YORK, 1869',800,120,t-.4 if T<wd(76,'was unc')+.6 else -1,72,bg=YE);label(c,'A HUGE FIGURE IN THE GROUND',800,120,T-wd(76,'was unc')-.6,68)
@shot(v(77)-.2)
def show(c,t,T):
    from math import sin
    farm(c,t);X,Y,Z=1230,980,1.75                       # the tent stands with its open side to the left: people go in there and are gone behind the cloth
    c.save();c.translate(X,Y);c.scale(Z,Z);c.drawPath(ell(0,2,360,20),pt(NV,.18));c.drawPath(poly([(-330,0),(-330,-150),(-292,-182),(-120,-182),(-120,0)]),pt('2E2230'));c.restore()
    L=X-330*Z                                           # left edge of the tent
    P_=[(k,L+40-118*k+58*t) for k in range(9)];C_=('4A5A7A','7A4A5A','5E6E4E','8A6A4A','6E7A8A','9A5A4A','4A5A7A','8A6A4A','5E6E4E')
    c.save();c.clipRect(skia.Rect.MakeLTRB(-50,0,L+112*Z,1080));[dot_man(c,x,968,2.3,C_[k],t,0,step=t*5+k*1.3) for k,x in reversed(P_) if x<L+140*Z];c.restore()
    c.save();c.translate(X,Y);c.scale(Z,Z);H_=('F6EEDC','D9583E')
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
@shot(v(78)-.2)
def bury(c,t,T):
    b=wd(78,'and secretly')-.1
    if T<b:
        c.drawPaint(pt('8A6A52'));[rect(c,i*200,0,8,820,'7A5A44') for i in range(11)];rect(c,-20,800,1960,300,'6B4E3A');rr(c,500,700,1100,40,10,pt('A8703E'));[rect(c,q,738,44,150,'8A5A32') for q in(540,1040,1516)];giant(c,1040,716,1.1);man_(c,'cv',t,370,1010,1.4,OLD[3],hold=tools(1.4,370,(592,648),t),pose=lambda q:dict(gaze=(1,.3),lean=.06,arm=(84,-66),arm2=(34-20*abs(sin(q*4.2)),-78-8*abs(sin(q*4.2)))));0<t and spark(c,592,640,(t*1.33)%1.,'FFFFFF',n=5,R=46,seed=1);label(c,'CARVED FROM GYPSUM',800,120,t-.2,76,bg=YE)
    else:
        u=T-b;cut_(c,t,1.);c.drawPath(poly([(640,560),(1280,560),(1256,800),(664,800)]),pt('3E2A24'));giant(c,960,790,.62);f=sm((u-.9)/1.9);c.save();c.clipRect(skia.Rect.MakeLTRB(400,lerp(810,560,f),1500,820));c.drawPath(poly([(640,560),(1280,560),(1256,802),(664,802)]),pt('6E4A34'));c.restore();[man_(c,'by%d'%i,t,x,566,.78,OLD[(3,2)[i]],f=1-2*i,pose=P(gaze=(1,.8),arm=(70,-10),bl=(1.5,))) for i,x in enumerate((520,1400))];label(c,'1868: SECRETLY BURIED',800,120,u-.1,76,bg=YE);label(c,'OUR ILLUSTRATION, SEEN FROM THE SIDE',1400,985,u-.3,44)
    badge(c,'ev',t-.4,620 if T<b else 70)
@shot(v(79)-.2)
def october(c,t,T):
    cut_(c,t,0.);q=sm(t/1.6);c.drawPath(poly([(640,560),(1280,560),(1256,800),(664,800)]),pt('6E4A34'));c.save();c.clipRect(skia.Rect.MakeLTRB(400,550,1500,lerp(560,804,q)));c.drawPath(poly([(640,560),(1280,560),(1256,800),(664,800)]),pt('4A3228'));giant(c,960,790,.62);c.restore();[man_(c,'oc%d'%i,t,x,566,.78,OLD[i],f=(1,1,-1)[i],pose=P(awe=(0.,(.5+.3*i,.4,1.)),smile=.2,gaze=(1,.6),arm=((40,-20),(.6+.3*i,.4,(92,-150 if i!=1 else -70))),bl=(1.4,3.))) for i,x in enumerate((300,520,1400))];label(c,'OCTOBER 1869: “DISCOVERED”',800,120,t-.2,74,bg=YE)
@shot(v(80)-.2)
def guide_(c,t,T):
    dots(c,'B9D8D2','A9CCC5',t);guide(c,'gg',t,360,s=1.5,at=(.9,));board(c,980,560,600,740,back(t/.35));__import__('readable').rep(c,984,552,.94,t,back(t/.4),'SUMMARY',[('Made of gypsum',50),('Carved in 1868',50),('Secretly buried in 1868',50),('“Found” in October 1869',50),None,('American Antiquarian',38,'6B5C50'),('Society',38,'6B5C50')]);k=back((t-1.6)/.35);k>0 and (c.save(),c.translate(1555,560),c.scale(k*.4,k*.4),rr(c,-500,-260,1000,440,60,pt('FFFFFF')),giant(c,0,60,.9),c.restore());label(c,'THE DISCOVERY WAS STAGED',800,120,t-.5,74,bg=YE);badge(c,'ev',t-.7,1400)
@shot(v(81)-.2)
def press(c,t,T):
    b=wd(81,'including')-.1;d=wd(81,'record the')-.1;dots(c,'5E3E4E','6A4858',t)
    for i,x in enumerate((380,960,1540)):a=t-.4*i;__import__('readable').news(c,x,590,.78,('THE NEWS','JOURNAL','GAZETTE')[i],'1869' if i!=1 else 'DECEMBER 1869',((('A GIANT',84),('IS DUG UP',84),None,('Farm in Cardiff,',56),('New York',56)),(('WHO MADE',84),('THE GIANT?',84),None,('People argue',56),('about the find',56)),(('IS IT REAL?',84),None,('Some say yes.',56),('Some say it is',56),('a trick.',56)))[i],a,back(a/.35),(-4,2,4)[i]);i==1 and T>b+.4 and c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-140,394,280,46),12,12),ln('E0453A',9,min(1,(T-b-.4)*4)))
    label(c,'PAPERS FROM THAT TIME',800,110,t-.4 if T<b else -1,70);label(c,'DECEMBER 1869',800,110,T-b if T<d else -1,76,bg=YE);label(c,'THEY RECORD THE CONTROVERSY',800,110,T-d,68,bg=YE);label(c,'DRAWN EXAMPLES',1690,1010,t-.6,40)
@shot(v(82)-.2)
def saying(c,t,T):
    b=v(83)-.1;dots(c,'F2D9A8','EACF9A',t);k=back(t/.35);__import__('readable').news(c,480,560+6*sin(t*1.5),.86,'THE NEWS','1869',(('A GIANT',84),('IS DUG UP',84),None,('Farm in Cardiff,',56),('New York',56)),t,k,-3+1.8*sin(t*1.2));label(c,'WHAT PEOPLE SAID',480,960,t-.5,60);label(c,'DRAWN EXAMPLE',1690,1010,t-.6,40);q=back((T-b)/.35);panel(c,1360,560,780,440,q);q>.8 and (giant(c,1350,650,.78),lens(c,1090+520*(.5+.5*sin((T-b)*.9-1.4)),590,88,lambda c:(c.drawPaint(pt('FFFFFF')),c.save(),c.translate(1090+520*(.5+.5*sin((T-b)*.9-1.4)),590),c.scale(1.7,1.7),c.translate(-(1090+520*(.5+.5*sin((T-b)*.9-1.4))),-590),giant(c,1350,650,.78),c.restore()),1,NV,True));label(c,'WHAT THE OBJECT SHOWS',1360,960,T-b-.3,60,bg=EVD);label(c,'CHECK ONE AGAINST THE OTHER',800,120,T-b-.5,70,bg=YE)
@shot(v(84)-.2)
def lines2(c,t,T):
    b=v(85)-.1;d=v(86)-.1;dots(c,'2E4A66','365474',t);X=lambda m:260+m*62           # months since January 1868
    k=sm(t/.9);c.drawLine(260,380,260+1400*k,380,ln('FFFFFF',10));[(c.drawLine(X(m),362,X(m),398,ln('FFFFFF',8)),text(c,s,X(m),340,50,'BFD6E6')) for m,s in((0,'1868'),(12,'1869')) if k>.3+.05*m];a=wd(84,'reported')-.1
    label(c,'WHAT THE PUBLIC SAW',560,250,t-.5,52);u=T-a;u>0 and (c.drawCircle(X(21.5),380,30*back(u/.3),pt(CLM)),label(c,'OCTOBER 1869: “FOUND”',X(19.4),470,u-.1,54))
    if T>b:
        q=sm((T-b)/.9);c.drawLine(260,740,260+1400*q,740,ln('FFFFFF',10));label(c,'WHAT REALLY HAPPENED',570,610,T-b-.1,52,bg=EVD);u=T-wd(85,'carving')+.1
        for m,s,z,off in((4,'CARVED',0,0),(10.5,'BURIED, 1868',.6,0),(21.5,'DUG UP',1.2,0)):u_=u-z;u_>0 and (c.drawCircle(X(m),740,30*back(u_/.3),pt(EVD)),label(c,s,X(m),830,u_-.1,54))
        q>.9 and u>1.6 and c.drawLine(X(21.5),520,X(21.5),700,ln(YE,6))
    label(c,'SAME FIGURE, TWO VERY DIFFERENT STORIES',860,985,T-d,60,bg=YE);label(c,'TWO TIMELINES' if 0 else 'PUT IT ON A TIMELINE',800,120,t-.2,72,bg=YE)
# ================================================================ 2 the Donation of Constantine
card(ve(86)+.45,2)
@shot(v(87)-.2)
def grant(c,t,T):
    _=8;rome(c,t);sheet(c,1010,668,.30,1,-3,t=9,seal=True);rr(c,1080,560,280,420,20,pt('B8863E'));rr(c,1110,590,220,300,16,pt('B5332F'));man_(c,'em',t,1220,1000,1.45,dict(ped('B5332F','C9B9A4'),tro='F3E7CF'),f=-1,pose=P(arm=(92,-60),bl=(1.6,4.4)));c.save();c.translate(1220,1000-1.45*352);k_=1;[c.drawPath(ell(d*40*cos(q),-20*0-34*sin(q)+0,13,7,d*(50-30*q)),pt('7AA84E')) for d in(-1,1) for q in(.1,.6,1.1)];c.restore();q=0;k=back((t-1.)/.4);k>0 and (board(c,360,510,500,620,k),__import__('readable').parch(c,360,500,.84*min(1,k),1,-2,__import__('readable').LAT,t-1.2,seal=True));man_(c,'rc',t,815,1000,1.35,ped('F3E7CF','6B5644'),pose=P(arm=((40,-20),(1.4,.5,(96,-58))),gaze=(1,-.1),bl=(1.3,3.9)));label(c,'“A GIFT FROM THE EMPEROR”',800,110,t-.8,72);badge(c,'claim',t-1.,1500)
@shot(v(88)-.2)
def valla(c,t,T):
    b=wd(88,'by examining')-.1;study(c,t);man_(c,'va',t,600,1090,1.75,ped('4A2F5E','3A2A22'),pose=P(focus=(1.,(b-T+t+1.6,.5,0.)),curious=(0.,(b-T+t+1.6,.5,1.)),smile=.1,head=.1,gaze=(1,.6),lean=(.05,(.8,.6,.12)),arm=((60,-30),(b-T+t+.3,.5,(92,-60))),bl=(1.4,4.,6.8)));rect(c,820,872,1140,300,'6A3E26');rect(c,800,852,1160,30,'B87A48');fill(c,poly([(930,850),(1130,850),(1160,866),(910,866)]),'F2DFB4',0,0);[c.drawLine(950+i*4,853+i*4,1112+i*6,853+i*4,ln('8A6E4C',2)) for i in range(3)];c.drawLine(1035,846,1060,740,ln('F4EBD6',6));board(c,1090,440,500,550,1.);__import__('readable').parch(c,1090,434,.74,1,2,__import__('readable').two());T>b and lens(c,lerp(1030,lerp(1050,1140,sm((T-b-2.6)/1.4)),sm((T-b-1.7)/.6)),lerp(331,441,sm((T-b-1.7)/.6)),104,lambda c:(c.drawPaint(pt('F2DFB4')),__import__('readable').big(c,lerp(1030,lerp(1050,1140,sm((T-b-2.6)/1.4)),sm((T-b-1.7)/.6)),lerp(331,441,sm((T-b-1.7)/.6)),1090,434,.74,2)),back((T-b)/.35),'C9973E',True);label(c,'LORENZO VALLA, CENTURIES LATER',800,1000 if 0 else 90,t-.4 if T<b else -1,64,bg=YE);label(c,'HE CHECKS THE LANGUAGE',800,90,T-b if T<wd(88,'historical') else -1,70,bg=YE);label(c,'AND THE HISTORICAL DETAILS',800,90,T-wd(88,'historical'),68,bg=YE);badge(c,'ev',T-b-.3,1240)
@shot(v(89)-.2)
def anach(c,t,T):
    b=v(90)-.1;d=wd(90,'and Valla')-.1;dots(c,'3E5A4A','486654',t);k=sm(t/1.);c.drawLine(220,600,220+1480*k,600,ln('FFFFFF',14))
    X=lambda y:220+(y-300)*2.6;[(c.drawLine(X(y),582,X(y),618,ln('FFFFFF',8)),text(c,str(y),X(y),670,46,'D9E6DC')) for y in(300,400,500,600,700,800) if k>.15+(y-300)/700]
    q=T-wd(89,'claimed date')+.1 if 1 else 0;k=back((t-.6)/.35);k>0 and (c.save(),c.translate(X(330),410),c.scale(k,k),sheet(c,0,0,.42,1,-3+3*sin(t*1.2),t=9,seal=True),c.restore());label(c,'CLAIMED DATE: 300s',X(330)+150,770,t-.9,54)
    q=T-wd(89,'impossible')+.2;q>0 and T<b+9 and (lambda z:(c.drawLine(X(330)-70*z,340,X(330)+70*z,480,ln('E0453A',22)),c.drawLine(X(330)+70*z,340,X(330)-70*z,480,ln('E0453A',22))))(sm(q/.25));u=T-b;k=back((u-.3)/.35);k>0 and (c.save(),c.translate(X(750),410),c.scale(k,k),sheet(c,0,0,.42,1,3+3*sin(t*1.2+1),t=9,seal=True),c.restore());label(c,'WRITTEN IN THE 700s',X(750)-60,770,u-.4,58,bg=EVD);label(c,'WORDS FROM THE WRONG TIME',800,120,t-1.2 if T<b else -1,72);label(c,'AN EIGHTH-CENTURY FORGERY',800,120,u if T<d else -1,74,bg=YE);label(c,'THE LANGUAGE DIDN’T FIT THE EMPEROR’S ERA',800,120,T-d,60,bg=YE);badge(c,'ev',u-.2)
@shot(v(91)-.2)
def clue_(c,t,T):
    b=v(92)-.1;d=wd(92,'while containing')-.1;dots(c,'E6CFA6','DCC396',t);__import__('readable').parch(c,820,570,1.25,back(t/.4),-1,__import__('readable').two(T-d+t if 0 else t,d-T+t),t);u=t-.8;g=sm((u-1.6)/.7);x,y=lerp(730,720+190*sm((u-2.4)/1.6),g),lerp(396,582,g);T<d and lens(c,x,y,168,lambda c:(c.drawPaint(pt('F2DFB4')),__import__('readable').big(c,x,y,820,570,1.25,-1)),back(u/.35),NV,True)
    label(c,'THE CLUE WAS IN THE TEXT',800,110,t-.2 if T<b else -1,74,bg=YE);label(c,'IT CAN LOOK OLD…',800,110,T-b if T<d else -1,76);label(c,'…AND STILL USE LATER WORDS',800,110,T-d,70,bg=YE);label(c,'AT THE CLAIMED DATE:',1610,284,T-d-.5,44,bg=YE);T>d and [(arrow(c,(1340,p),(p2[0],p2[1]),'E0453A',sm((T-d-.4-.5*i)/.4)),label(c,s,1610,p-34,T-d-.6-.5*i,44),label(c,q,1610,p+36,T-d-.6-.5*i,44)) for i,(p,p2,s,q) in enumerate(((430,(880,400),'NOT A ROMAN TITLE','AT THAT TIME'),(690,(1090,594),'NOT A PATRIARCHAL','SEE THEN')))]
@shot(v(93)-.2)
def twoq(c,t,T):
    b=wd(93,'and dating')-.1;dots(c,'2F4A6E','37557C',t)
    for i,(x,u,s) in enumerate(((500,t-.2,'WHEN WAS THIS COPY MADE?'),(1370,T-b,'WHEN WERE THE WORDS WRITTEN?'))):
        k=back(u/.35);panel(c,x,520,640,520,k)
        if k>.8:
            if i==0:__import__('readable').parch(c,x-60,530,.62,1,-4,__import__('readable').LET,bg='FFFDF6');clock(c,x+190,640,80,3+t*.8)
            else:c.drawPath(poly([(x-180,700),(x+150,330),(x+200,376),(x-120,720)]),pt('FFFFFF'));c.drawPath(smooth([(x-150,690),(x+40,400),(x+190,300),(x+210,360),(x+110,520),(x-110,700)],60),pt('8CB4E0'));c.drawLine(x-190,730,x+180,320,ln('5E7FA8',9));c.drawPath(poly(spline([(x-190,730),(x-60+20*sin(t*3),742),(x+80,730),(x+200,738)],14),False),ln(NV,8))
        label(c,s,x,850,u-.2,52,bg=YE)
    label(c,'TWO SEPARATE QUESTIONS',800,120,T-b-.9,74);label(c,'MADE-UP EXAMPLE',1640,1010,t-.5,40)
@shot(v(94)-.2)
def letter(c,t,T):
    a=v(95)-.1;b=v(96)-.1;d=v(97)-.1;dots(c,'E9B7A0','E0AA92',t)
    if T<d:
        __import__('readable').parch(c,440,560,.88,back(t/.35),-3+2*sin(t*1.2),__import__('readable').LET);arrow(c,(690,560),(860,560),NV,sm((t-.7)/.5));__import__('readable').parch(c,1130,560,.88,back((t-1.1)/.35),2+2*sin(t*1.2+1),__import__('readable').LET,bg='FFFFFF');label(c,'OLD LETTER',440,900,t-.3,56);label(c,'MODERN COPY',1130,900,t-1.2,56);label(c,'MADE-UP EXAMPLE',1640,1010,t-.5,40);label(c,'NEW PAPER, OLD WORDS',800,120,T-a if T<b else -1,76,bg=YE);T>b and (stamp(c,'FALSE NAME',532,696,T-b-1.2,50),arrow(c,(690,690),(860,690),'E0453A',sm((T-b-2.)/.5)));label(c,'OR THE OLD TEXT WAS ALREADY FALSE',800,120,T-b,66,bg=YE)
    else:
        u=T-d;sheet(c,500,540,.8,back(u/.35),-3,t=9,lines=0);k=back((u-.5)/.35);k>0 and (c.save(),c.translate(1300,540),c.scale(k,k),__import__('readable').rows_(c,__import__('readable').LET,-230,-260,460,9.),c.restore());label(c,'THE OBJECT',500,900,u-.2,60);label(c,'THE CONTENTS',1300,900,u-.7,60);c.drawLine(900,300,900,800,ln(NV,8));label(c,'EXAMINE BOTH',800,120,u-.3,78,bg=YE);label(c,'MADE-UP EXAMPLE',1640,1010,T-d-.3,40)
# ================================================================ 1 Apollo
card(ve(97)+.45,1)
@shot(v(98)-.2)
def staged(c,t,T):
    dots(c,'4A3F5E','54486A',t);rr(c,470,210,1010,640,24,pt('2A2246'));clip_(c,500,240,950,540,10,lambda:(c.translate(500,240),c.scale(.5,.5),luna(c,t,100)));[c.drawLine(x,850,x+d*60,1010,ln('6B4E36',18)) for x,d in((560,-1),(1390,1))];c.save();c.translate(1706,900);[c.drawLine(0,-250,d*90,60,ln(NV,14)) for d in(-1,0,1)];rr(c,-120,-370,210,140,16,pt(NV));rr(c,-180,-330,70,60,8,pt('5B6B9A'));[c.drawCircle(-60+q*100,-400,46,pt('3A4468')) for q in(0,1)];c.restore();c.drawPath(poly([(230,230),(420,330),(330,400)]),pt('FFCD40'));c.drawPath(poly([(420,330),(980,560),(700,760),(330,400)]),pt('FFF3C4',.16));label(c,'“IT WAS ALL STAGED”',800,120,t-.3,78);badge(c,'claim',t-.4);label(c,'DRAWING OF THE CLAIM',960,985,t-.6,46)
@shot(v(99)-.2)
def happened(c,t,T):
    luna(c,t,0,False);u=sm(t/1.4);lander(c,560,lerp(620,930,u),1.25,1-sm((t-1.2)/.3),t);t<1.7 and [c.drawPath(ell(560+d*(60+260*((t*1.4+j/4)%1)),940,40,14),pt('C9CDD8',.5*(1-(t*1.4+j/4)%1))) for d in(-1,1) for j in range(4)];label(c,'THE LANDINGS HAPPENED',780,120,t,84,bg=EVD);badge(c,'ev',t)
@shot(v(100)-.2)
def numbers(c,t,T):
    b=wd(100,'the return')-.1;d=wd(100,'weighing')-.1;luna(c,t,0,False)
    if T<b:
        for i in range(6):k=back((t-.1-.03*i)/.3);k>0 and (c.save(),c.translate(270+i*275,820+(i%2)*110),c.scale(k,k),lander(c,0,0,.72),c.restore())
        label(c,'6 CREWED LANDINGS',780,130,t-.05,88,bg=YE)
    else:
        [rocks(c,260+(i*137)%1400,1030-(i%3)*50,.55+.1*(i%4),i+2,('8A8F9E','6E7386','A3A8B5')[i%3]) for i in range(int(min(18,(T-b)*6)))];astro(c,960,1000,1.7,t,arm=sm((T-b-.4)/.6)*(.86+.14*cos((T-b)*1.6)),rock_=True);k=back((T-b)/.35);n=2196;c.save();c.translate(480,420);c.scale(k,k);rr(c,-330,-130,660,260,36,pt(NV));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-330,-130,660,260),36,36),ln(YE,8));text(c,f'{n:,}',0,30,170,YE);text(c,'SAMPLES',0,102,60,'FFFFFF');c.restore()
        k=back((T-d)/.35);k>0 and (c.save(),c.translate(1530,560),c.scale(k,k),rr(c,-300,-130,600,260,36,pt(NV)),c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300,-130,600,260),36,36),ln(CY,8)),text(c,'~382 KG',0,30,150,CY),text(c,'BROUGHT BACK',0,102,56,'FFFFFF'),c.restore())
    badge(c,'ev',t-.3)
@shot(v(101)-.2)
def jodrell(c,t,T):
    b=wd(101,'and listened')-.1;n=1.;sky(c,[(0,'141A3E'),(420,'26305E'),(760,'3E4A72')]);stars(c,t,130);c.drawCircle(1450,300,120,pt('F2EAD0'));[c.drawCircle(1450+x,300+y,r,pt('D9CFAE')) for x,y,r in((-40,-30,24),(46,20,30),(-6,64,16))];wavy(c,850,'2E4A3E',14,.004,1.);wavy(c,940,'263E36',10,.005,2.);dish(c,560,960,1.35,34);echo(c,830,440,(t*.4)%1.,560,'35E0F2',8,3,-60,20)
    if T<b:panel(c,1330,690,600,330,back((t-1.2)/.4),'14204A');t>1.6 and (c.drawPath(poly(spline([(1070,580),(1200,600),(1330,680),(1440,760),(1590,800)],30)[:max(2,int(30*4*min(1,(t-1.6)/4.)))],False),ln(CY,9)),c.drawLine(1060,810,1600,810,ln('FFFFFF',5,.6)));label(c,'APOLLO 11’S DESCENT',1330,890,t-1.4,52)
    else:
        panel(c,1330,690,600,330,1,'14204A');P_=[(1060+i*9,690+70*sin(i*.7+t*9)*sin(i*.13+t*2)) for i in range(61)];c.drawPath(poly(P_,False),ln('9BE08A',8));label(c,'ASTRONAUTS ON THE MOON',1330,890,T-b,52)
    T>0 and label(c,'JODRELL BANK, BRITAIN',760,110,t-.2 if t<2.4 else -1,72,bg=YE);label(c,'TRACKED INDEPENDENTLY',760,110,t-2.4 if T<b else -1,72,bg=YE);label(c,'AND LISTENED',760,110,T-b,76,bg=YE);badge(c,'ev',t-.6,1160)
@shot(v(102)-.2)
def still(c,t,T):
    b=wd(102,'using')-.1;lab(c,t,'D6E0F2','C6D2E8');rr(c,980,330,560,470,24,pt('F4F6F8'));rr(c,1010,360,500,260,20,pt('9CC4DA',.6));[c.drawCircle(1130+q*260,690,58,pt('3A4468')) for q in(0,1)];rr(c,1130,600,260,20,8,pt('6B7A92'));rocks(c,1260,604,.7,5);rect(c,1000,790,60,14,'8FA0B8');rect(c,1460,790,60,14,'8FA0B8');man_(c,'st',t,660,1070,1.6,ped('F4F6F8','2B1D2E','B87A52'),pose=P(gaze=(1,-.1),arm=((40,-20),(.7,.5,(94,-60))),bl=(1.4,4.)));label(c,'STILL STUDIED TODAY',800,120,t-.4 if T<b else -1,76,bg=YE);label(c,'WITH METHODS FROM LONG AFTER APOLLO',800,120,T-b,62,bg=YE);badge(c,'ev',t-.6)
@shot(v(103)-.2)
def kinds(c,t,T):
    a=v(104)-.1;b=v(105)-.1;dots(c,'2B3A66','33447A',t);E_=[('PHOTOS',0,t-.3),('SAMPLES',1,T-wd(104,'samples')+.1),('INSTRUMENTS',2,T-wd(104,'instruments')+.1),('TRACKING',3,T-wd(104,'instruments')-.8)]
    P_=[(290+430*i,540) for i in range(4)]
    if T>b:[c.drawLine(P_[i][0]+150,540,P_[i+1][0]-150,540,ln(YE,14*sm((T-b-.3*i)/.4))) for i in range(3) if T-b>.3*i];[c.drawCircle(P_[0][0]+1290*((T*.22+q/3)%1.),540,17,pt('FFFFFF')) for q in range(3) if T-b>1.3];label(c,'COMPARE THEM WITH EACH OTHER',800,930,T-b-.3,66,bg=YE)
    for (x,y),(s,i,u) in zip(P_,E_):
        k=back(u/.35);panel(c,x,y,340,380,k)
        if k>.8:
            c.save();c.translate(x,y)
            if i==0:rr(c,-120,-100,240,200,10,pt('0E1230'));c.drawPath(poly([(-120,100),(-120,40),(0,20),(120,46),(120,100)]),pt('A9AEBC'));c.save();c.translate(0,64);astro(c,0,0,.5,t);c.restore()
            if i==1:rocks(c,0,80,1.6,4)
            if i==2:rr(c,-100,30,200,60,8,pt('E0AE48'));[c.drawCircle(-70+q*46,60,16,pt('BFE6F5')) for q in range(4)];c.drawLine(0,30,0,-90,ln('8E96A8',10));c.drawPath(ell(0,-100,60,20,-20),pt('E9EEF4'))
            if i==3:dish(c,0,110,.42,-20+9*sin(t*1.1))
            c.restore()
        label(c,s,x,780,u-.2,52)
    label(c,'LOOK BEYOND ONE PHOTO',800,120,t-.2 if T<a else -1,74,bg=YE);label(c,'SEVERAL KINDS OF EVIDENCE',800,120,T-a,74,bg=YE)
@shot(v(106)-.2)
def detail(c,t,T):
    b=wd(106,'but it')-.1;c.drawPaint(pt('2E2A4A'));u=sm((T-b)/1.4);z=lerp(1.9,1.,u);g=[(i,j) for j in range(3) for i in range(5)];c.save();c.translate(960,580);c.scale(z,z);c.translate(-960,-580)
    for i,j in g:
        x,y=360+i*300,330+j*250;m=(i==2 and j==1)
        if not m and u<=0:continue
        c.save();c.translate(x,y);not m and c.scale(max(.01,back((T-b-.2-.05*(i+j))/.35)),max(.01,back((T-b-.2-.05*(i+j))/.35)));rr(c,-130,-105,260,210,14,pt('FFFFFF'));q=(i+j*2)%4
        if m or q==0:rr(c,-116,-91,232,182,8,pt('0E1230'));c.drawPath(poly([(-116,91),(-116,40),(116,30),(116,91)]),pt('A9AEBC'));c.save();c.translate(-30,70);astro(c,0,0,.42,t,arm=.5+.5*sin(t*1.6));c.restore()
        elif q==1:rocks(c,0,50,1.2,i+j)
        elif q==2:[rr(c,-100,-70+p*32,200-(p%3)*40,14,7,pt('B9C2D6')) for p in range(5)]
        else:dish(c,0,84,.34,-20)
        c.restore()
    c.restore();T<b-.02 and guide(c,'dt',t,380-900*sm((T-b+.8)/.8),g=1060,s=1.5);T<b+.5 and question(c,1230,470,190,(t-.8)/.35);label(c,'A CONFUSING DETAIL DESERVES AN ANSWER',800,110,t-.3 if T<b else -1,62);label(c,'THE LARGER RECORD IS STILL THERE',800,110,T-b,68,bg=YE);T>b+1. and pulse(c,960,580,150,125,T-b-1.)
@shot(v(107)-.2)
def retest(c,t,T):
    b=wd(107,'with a')-.1;d=v(108)-.1;lab(c,t,'E2E8D6','D3DBC4');q=sm((t-.4)/1.2);rr(c,120,440,340,360,20,pt('8FA0B8'));[rr(c,144,464+i*108,292,92,10,pt('B9C6D9')) for i in range(3)];rr(c,860,784,200,18,8,pt('6B7A92'));rocks(c,lerp(290,960,q),lerp(540,786,q)-160*sin(pi*q),.7,4);man_(c,'rt',t,620,1080,1.55,ped('F4F6F8','D9A24B','F2C9A8'),pose=P(gaze=(1,-.1),arm=((40,-20),(.3,.6,(92,-60))),bl=(1.4,4.4)));k=back((T-b)/.4)
    if k>0:rr(c,1096,310,26,492,8,pt('3A4468'));rr(c,1010,320,110,26,8,pt('3A4468'));rr(c,1050,786,120,18,6,pt('3A4468'));c.save();c.translate(960,470);c.scale(k,k);rr(c,-120,-210,240,170,24,pt('4A5A9A'));rr(c,-40,-44,80,50,10,pt('2B3A66'));c.drawPath(poly([(-16,10),(16,10),(40,250),(-40,250)]),pt('7CFFB2',.35+.2*sin(t*8)));c.restore();label(c,'NEW TECHNIQUE',1340,320,T-b-.1,50)
    k=back((T-d)/.4);k>0 and (panel(c,1530,570,440,380,k),label(c,'ILLUSTRATIVE CHART',1530,790,T-d-.3,42),k>.8 and [rect(c,1370+i*56,720-h*sm((T-d-.2-.1*i)/.5),38,h*sm((T-d-.2-.1*i)/.5)+.1,('E0703A','3E8FC9','5FAE6A','FFCD40','8E9BF0','F28AB0')[i]) for i,h in enumerate((90,190,60,240,130,170))]);label(c,'BACK TO AN OLD SAMPLE',800,110,t-.3 if T<b else -1,72);label(c,'A TECHNIQUE THEY DIDN’T HAVE THEN',800,110,T-b if T<d else -1,64,bg=YE);label(c,'IT CAN ANSWER NEW QUESTIONS',800,110,T-d,72,bg=YE)
@shot(v(109)-.2)
def stands(c,t,T):
    b=v(110)-.1
    if T<b:
        dots(c,'1E7F6E','27907D',t);[c.drawPath(ell(960,900-i*12,430-20*i,60),pt(h)) for i,h in enumerate(('8A8F9E','A3A8B5','C3C8D2'))];k=back(t/.4);c.save();c.translate(960,840);c.scale(k,k);fill(c,smooth([(-190,0),(-210,-240),(-90,-420),(100,-430),(220,-230),(190,0)],70),EVD,18,.24);check(c,0,-210,90,(t-.5)/.4,'FFFFFF');c.restore()
        for i in range(5):
            u=(t-.9-.75*i)
            if 0<u<1.1:x=lerp(-60 if i%2==0 else 1980,740 if i%2==0 else 1180,min(1,u/.5));y=560-60*(i%3);x=x if u<.5 else x+(-1 if i%2==0 else 1)*400*(u-.5);y=y if u<.5 else y+700*(u-.5)**2*1.6;c.save();c.translate(x,y);c.rotate(200*u);rr(c,-56,-56,112,112,20,pt('FFFFFF'));text(c,'?',0,34,96,NV);c.restore()
        label(c,'EVIDENCE THAT SURVIVES EVERY CHECK',800,120,t-.4,66,bg=YE)
    else:
        u=T-b;dots(c,'F2C9D4','EBBBC8',t);n=int(min(3,max(0,(u-.5)/.9)));h=('E0517A','E8883A','8E7BEA','3E8FC9')[n];w=u*1.6;c.save();c.translate(1130+(70 if n%2 else 0),560);s_=1+.12*max(0,1-abs(((u-.5)/.9)%1-.0)*6);c.scale(s_,s_);fill(c,(ell(0,0,220,170),poly([(-220,150),(0,-210),(220,150)]),smooth([(-230,-60),(0,-200),(230,-60),(170,160),(-170,160)],50),ell(0,0,170,210))[n],h,18,.24);text(c,'CLAIM',0,30,100,'FFFFFF');c.restore();ex(c,('sd',1),t,470,g=1040,s=1.65,pose=P(focus=.7,smile=.1,head=(0.,(b-T+t+4.,.5,.12)),arm=((40,-20),(b-T+t+.5,.4,(94,-110)),(b-T+t+4.,.4,(56,-100))),gaze=(1,-.4),bl=(1.4,)));z=T-wd(110,'ask what')+.1;label(c,'A CLAIM THAT KEEPS CHANGING',800,120,u-.1 if z<0 else -1,70);label(c,'WHAT WOULD EVER COUNT AGAINST IT?',800,120,z,66,bg=YE)
# ================================================================ ending
@shot(v(111)-.2)
def most(c,t,T):
    dots(c,'2B5E9E','336AAE',t);W_=(lambda:coast(c,t),lambda:moonscape(c,t),lambda:(loch(c,t),humps(c,1200,800,1.2,t)),lambda:smap(c,t),lambda:(mars(c,t),photo(c,VK,960,500,760,600,1,(.53,.28,2.8))),lambda:nev(c,t),lambda:(pit(c,t),skull(c,960,560,1.4)),lambda:(farm(c,t),giant(c,960,900,1.4)),lambda:(rome(c,t),sheet(c,960,560,1.2,seal=True)),lambda:luna(c,t))
    for i in range(10):
        n=10-i;x=230+365*(i%5);y=400+400*(i//5);q=back((t-.07*i)/.35)
        if q>0:c.save();c.translate(x,y);c.scale(q,q);rr(c,-170,-170,340,350,26,pt('FFFFFF'));clip_(c,-156,-156,312,230,16,lambda:(c.scale(.215,.215),c.translate(-960,-540),W_[i]()));text(c,str(n),0,156,84,NV);c.restore()
    label(c,'WHICH CLAIM SURPRISED YOU MOST?',760,110,t-.2,64,bg=YE)
@shot(v(112)-.2)
def tell(c,t,T):
    dots(c,'3E2F6E','483880',t);ex(c,('te',1),t,480,g=1020,s=1.75,pose=P(arm=((40,-20),(.3,.3,(94,-130))),smile=1.,bl=(1.,)));panel(c,1230,480,860,280,back((t+.1)/.3));t>.1 and text(c,'MY PICK: NO. _',1230,512,90,NV);label(c,'TELL US IN THE COMMENTS',1230,760,t,62,bg=YE)
@shot(ending.start(wd(113,'join')))
def outro(c,t,T):ending.draw(c,t)
