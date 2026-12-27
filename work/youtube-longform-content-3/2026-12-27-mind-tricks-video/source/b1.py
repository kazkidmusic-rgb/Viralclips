from w import *
# ================================================================ opening: one shelf, one change
def shelf(c,t,new=False,wall='BFE3DF'):
    c.drawPaint(pt(wall));[rect(c,i*160,0,70,1080,'B1D9D4') for i in range(13)];rect(c,-20,930,1960,200,'A9714B');rect(c,-20,912,1960,24,'FFF4E2')
    for y in(420,760):rr(c,250,y+8,1300,30,8,pt(NV,.2));rr(c,240,y,1300,30,8,pt('9A6440'))
    # top: plant, clock, books, radio
    fill(c,poly([(320,420),(440,420),(456,320),(304,320)]),'E07A4F',8,.2);[c.drawPath(smooth([(380,325),(380+q*60,250-abs(q)*-20),(380+q*120+6*sin(t*1.4+q),190+abs(q)*50),(380+q*40,300)],30),pt(('3E9458','57AD62')[int(q*2)%2])) for q in(-1,-.5,0.05,.5,1)]
    c.drawCircle(640,310,104,pt(NV));c.drawCircle(640,310,90,pt('FFFFFF'));[c.drawLine(640+76*cos(a),310+76*sin(a),640+86*cos(a),310+86*sin(a),ln(NV,5)) for a in np.arange(12)*pi/6];c.drawLine(640,310,640+44*cos(-.6),310+44*sin(-.6),ln(NV,10));a=t*pi/30-1;c.drawLine(640,310,640+70*cos(a),310+70*sin(a),ln('E0453A',5))
    for i,(w,h,k) in enumerate(((44,210,'E0453A'),(38,180,'3F63C9'),(50,226,YE),(36,190,'8B45C4'),(46,204,'2E9E4F'))):rr(c,840+[0,46,86,138,176][i],420-h,w,h,5,pt(k));rect(c,840+[0,46,86,138,176][i],420-h+28,w,10,'FFFFFF',.7)
    rr(c,1140,270,310,150,20,pt('D9583E'));c.drawCircle(1220,350,52,pt('FFF4E2'));[c.drawLine(1180+i*16,320,1180+i*16,380,ln('D9583E',5)) for i in range(6)];rr(c,1300,300,120,44,8,pt(NV));c.drawCircle(1330,384,16,pt(YE));c.drawCircle(1386,384,16,pt(YE));c.drawLine(1400,270,1450,190,ln(NV,6))
    # bottom: mug (or teapot), bowl of oranges, cat, frame
    mx,my=400,760
    if new:fill(c,smooth([(300,700),(330,630),(400,610),(470,630),(500,700),(460,758),(340,758)],50),'3F63C9',10,.2);c.drawPath(poly(spline([(494,670),(560,650),(570,610)],12),False),ln('3F63C9',22));c.drawPath(poly(spline([(306,660),(254,670),(262,724),(316,726)],16),False),ln('3F63C9',16));c.drawCircle(400,602,14,pt(YE))
    else:rr(c,330,640,130,120,16,pt('E0453A'));c.drawPath(poly(spline([(458,664),(506,668),(500,728),(456,730)],16),False),ln('E0453A',16));c.drawPath(ell(395,642,62,12),pt('FFF4E2'))
    fill(c,smooth([(600,680),(880,680),(840,758),(640,758)],50),'7FB7A6',9,.2);[fill(c,ell(x,y,44,44),'F08A1C',7,.2) for x,y in((670,662),(752,650),(826,664))]
    b=3*sin(t*2);fill(c,smooth([(1010,758),(1000,660-b),(1060,600-b),(1150,600-b),(1230,670-b),(1240,758)],60),'4A4A66',10,.2);fill(c,smooth([(960,640),(966,560),(982,600),(1040,600),(1056,560),(1062,640),(1010,690)],50),'4A4A66',8,.2);w=bl(t,1.6,4.4,8.8,12.6);[c.drawPath(ell(1010+q*24,636,9,10*(1-w)+1),pt(YE)) for q in(-1,1)];c.drawPath(tube(spline([(1230,740),(1310,730),(1330,680+14*sin(t*1.8))],16),12),pt('4A4A66'))
    rr(c,1370,570,150,190,8,pt('C98A3B'));rr(c,1386,586,118,158,4,pt('A9D8EE'));c.drawPath(poly([(1386,744),(1440,650),(1504,744)]),pt('3E9458'));c.drawCircle(1476,622,14,pt(YE))
CH=8.1
@shot(0)
def look(c,t,T):
    z=1.02+.02*sin(t*.3);c.save();cam_(c,z,900,560,960,540);shelf(c,t,T>CH);c.restore();u=(T-7.)/2.4
    ex(c,('lo',1),t,1730,g=1000,s=1.25,f=-1,D=16,pose=P(gaze=((1,0),(7.,.2,(-1,-1))),head=(0.,(7.,.3,-.12),(9.4,.4,0.)),bl=(2.,5.5,11.)))
    if 0<u<1:                                     # a paper plane is where the eyes go
        x=lerp(2050,-150,u);y=330-190*sin(pi*u)+40*sin(u*14);c.save();c.translate(x,y);c.rotate(-10+16*sin(u*9));c.scale(1.7,1.7);c.drawPath(poly([(-110,0),(90,-52),(40,34)]),pt('FFFFFF'));c.drawPath(poly([(-110,0),(90,-52),(-10,30)]),pt('E3EAF4'));c.drawPath(poly([(-110,0),(-10,30),(0,64)]),pt('C4D0E2'));c.restore()
    label(c,'LOOK AT THE SHELVES',900,110,T-.5 if T<5. else -1,76);ask(c,'WHAT CHANGED?',860,110,T,wd(2,'Now imagine')+5.2,13.3)
@shot(13.33)
def found(c,t,T):
    dots(c,'2A3A80','30428C',t)
    for i,s in enumerate(('BEFORE','AFTER')):
        k=back((t-.1-.25*i)/.4)
        if k>0:c.save();c.translate(500+920*i,520);c.scale(k,k);rr(c,-430,-330,860,660,24,pt('FFFFFF'));c.save();c.clipRect(skia.Rect.MakeXYWH(-410,-310,820,520));c.scale(1.5,1.5);c.translate(-410,-650);shelf(c,T,i==1);c.restore();text(c,s,0,292,76,NV);t>1. and c.drawPath(ell(-10,40,240,190),ln('FF5B4D',14,sm((t-1.)/.3)));c.restore()
@shot(v(5)-.2)
def ten(c,t,T):
    dots(c,'1E9E8C','2BB09D',t)
    for i in range(10):
        n=10-i;x=260+350*(i%5);y=364+434*(i//5);q=back((t-.1-.16*i)/.4)
        if q>0:c.save();c.translate(x,y);c.rotate(1.6*sin(t*2+i));c.scale(q,q);rr(c,-150,-190,300,380,30,pt('FFFFFF'));rr(c,-136,-176,272,270,22,pt(HT[i]));c.save();c.clipRect(skia.Rect.MakeXYWH(-136,-176,272,270));icon(c,n,t+i*.3);c.restore();text(c,str(n),0,172,78,NV);c.restore()
HT=('9ED6EA','F2E2B8','CDE8C2','2A3A80','D9C9F0','F7C9B8','FFFFFF','BFD9F5','A9D8EE','D9A066')
def icon(c,n,t):
    c.translate(0,-40)
    if n==10:c.drawCircle(0,0,70,ln(NV,20));rr(c,-92,-6,44,90,18,pt('E0453A'));rr(c,48,-6,44,90,18,pt('E0453A'));rect(c,-110,0,220,140,'9ED6EA',0)
    if n==9:c.save();c.scale(.34,.34);flowers(c,0,0,True);mid(c,0,0);c.restore()
    if n==8:rect(c,-136,-136,136,270,'3A3A4A');rect(c,0,-136,136,270,'F4F0E4');patch(c,-62,0,70);patch(c,62,0,70)
    if n==7:x=90*sin(t*1.2);c.drawLine(-120,40,120,40,ln('FFFFFF',5,.4));rr(c,x-12,4,24,76,8,pt(CY));rr(c,-12,-90,24,76,8,pt('FFFFFF'))
    if n==6:hand(c,0,34,.62,0,cuff='8B45C4')
    if n==5:lips(c,0,0,.62,.25+.3*max(0,sin(t*4)),0,0)
    if n==4:text(c,'RED',0,-16,92,INK[2][1]);text(c,'BLUE',0,72,92,INK[0][1])
    if n==3:text(c,'?',0,74,210,'E0453A')
    if n==2:[(c.drawCircle(q*52,-20,34,pt('4C9A66')),rr(c,q*52-42,22,84,90,26,pt('4C9A66'))) for q in(-1,1)]
    if n==1:c.drawCircle(0,0,72,pt('F08A1C'));c.drawCircle(0,0,72,ln(NV,7));c.drawLine(-72,0,72,0,ln(NV,7));c.drawLine(0,-72,0,72,ln(NV,7))
@shot(v(6)-.2)
def tryit(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t);ex(c,('tr',1),t,430,g=1000,s=1.9,pose=P(arm=(None,(.4,.4,(92,-150))),smile=1.,bl=(1.1,3.)));k=back((t-.4)/.4)
    if k>0:c.save();c.translate(1180,560);c.scale(k,k);c.drawCircle(0,0,230,pt(NV,.15));c.drawCircle(0,-10,230,pt(NV));c.drawCircle(0,-10,206,pt('FFFFFF'));q=min(1,max(0,(t-.8)/4.));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-170,-180,170,160),-90,360*q),ln('E0453A',34));c.drawLine(0,-10,150*sin(2*pi*q),-10-150*cos(2*pi*q),ln(NV,16));c.drawCircle(0,-10,20,pt(NV));rr(c,-34,-290,68,56,12,pt(NV));c.restore()
    label(c,'TRY IT YOURSELF',1180,160,t-.9,92,bg=YE);label(c,'TAKE YOUR TIME',1180,930,T-v(7)+.6,76)
# ================================================================ 10 selective listening
card(ve(7)+.45,10)
def party(c,t,dim=0.):
    room(c,'6E5A9E','4A3B6E',820,'78649F','8E7AB8');[c.drawLine(200+i*380,0,200+i*380,150,ln('4A3B6E',6)) for i in range(5)];[(c.drawCircle(200+i*380,176,120,pt('FFE9A8',.12)),c.drawPath(poly([(160+i*380,190),(240+i*380,190),(222+i*380,140),(178+i*380,140)]),pt(YE))) for i in range(5)]
def waves(c,x,y,t,h,fx=1,n=5,A=60,L=360):
    u=np.linspace(0,1,60);c.drawPath(poly(np.stack([x+fx*u*L,y+A*np.sin(u*n*6.28-t*7)*np.sin(pi*u)*(.6+.4*sin(t*5))],1),False),ln(h,11))
@shot(v(8)-.2)
def two(c,t,T):
    party(c,t);k=T-v(9);m=sm((T-wd(9,'and the other'))/.4);talk=lambda o:P(arm=((44,-20),(.4+o,.4,(80,-70)),(1.6+o,.4,(44,-20)),(2.8+o,.4,(84,-90)),(4.2+o,.4,(44,-20))),smile=.9,bl=(1.4,3.6))
    ex(c,('t1',1),t,330,g=980,s=1.35,cols=VIS[0],hatless=True,pose=talk(0));ex(c,('t2',1),t,1590,g=980,s=1.35,f=-1,cols=VIS[1],hatless=True,pose=talk(.8));ex(c,('t3',1),t,940,g=1000,s=1.35,pose=P(gaze=((0,0),(2.9,.3,(-1,0)),(5.2,.2,(1,0))),head=(0.,(2.9,.3,-.05),(5.2,.2,.06)),bl=(1.,4.4),smile=(.6,(5.2,.3,-.4))))
    waves(c,430,520,t,YE,1,5,54,360);waves(c,1490,520,t+.4,'FF8FA3',-1,7,40+50*m,360);label(c,'FOLLOW THIS ONE',420,250,T-v(9)-.2,64,bg=YE);label(c,'BLAH BLAH BLAH',1440,250,T-wd(9,'and the other')-.1,64,bg='FF8FA3')
def reel(c,x,y,r,a,h='D9DEE8'):
    c.drawCircle(x,y,r,pt(h));c.drawCircle(x,y,r*.93,pt('6B4A34'));c.drawCircle(x,y,r*.5,pt(h))
    for i in range(3):q=a+i*2.094;c.drawCircle(x+cos(q)*r*.28,y+sin(q)*r*.28,r*.13,pt(NV))
    c.drawCircle(x,y,r*.09,pt(NV))
def tape(c,x,y,t,s=1.):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-330,-250,660,500,30,pt(NV,.2));rr(c,-340,-262,680,500,30,pt('5E7C8E'));rr(c,-320,-242,640,330,20,pt('A9BAC2'));reel(c,-160,-80,130,t*1.6);reel(c,160,-80,130,t*1.6);c.drawLine(-150,56,150,56,ln('6B4A34',8));rr(c,-50,20,100,56,8,pt(NV));[c.drawCircle(-230+i*76,160,26,pt((YE,'E0453A','FFFFFF','FFFFFF')[i])) for i in range(4)];rr(c,110,120,190,80,10,pt('FFF4E2'));c.drawLine(205,192,205+70*sin(sin(t*5)*.7),192-60*cos(sin(t*5)*.7),ln('E0453A',6));c.restore()
def head(c,x,y,s,t,phones=True):
    """a listener from the front"""
    c.save();c.translate(x,y);c.scale(s,s);fill(c,smooth([(-230,400),(-250,260),(-90,190),(90,190),(250,260),(230,400)],50),'E8A23E',12,.2);fill(c,tube([(0,110),(0,220)],[62,70],8),dk('B87A52',.14),5,.15);fill(c,smooth([(-150,-80),(-120,-200),(0,-240),(120,-200),(150,-80),(140,40),(80,140),(0,170),(-80,140),(-140,40)],90),'B87A52',12,.14)
    b=bl(t,1.2,3.9,6.6,8.8);[(c.drawPath(ell(q*60,-50,26,17*(1-.9*b)),pt('FFFFFF')),b<.5 and c.drawCircle(q*60,-50,11,pt('17152E')),c.drawPath(poly(spline([(q*36,-92),(q*62,-102),(q*90,-90)],10),False),ln('2B1D2E',9))) for q in(-1,1)];c.drawPath(poly(spline([(6,-30),(16,10),(-8,22)],10),False),ln(dk('B87A52',.3),7));c.drawPath(poly(spline([(-40,78),(0,90),(40,78)],10),False),ln(dk('B87A52',.45),8))
    fill(c,smooth([(-158,-60),(-140,-210),(0,-272),(140,-210),(158,-60),(110,-160),(0,-180),(-110,-160)],70),'2B1D2E',9,.2)
    if phones:c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-186,-290,186,120),180,180),ln(NV,26));[(rr(c,q*178-34,-120,68,150,28,pt(NV)),rr(c,q*178-22,-104,44,118,20,pt('E0453A'))) for q in(-1,1)]
    c.restore()
def msg(c,x,y,s,h,k=1.,a=1.):
    if k>0:c.save();c.translate(x,y);c.scale(k,k);rr(c,-150,-58,300,116,40,pt(h,a));[rr(c,-112,-26+i*28,(224,150)[i],14,7,pt(NV,.75)) for i in(0,1)];c.restore()
@shot(v(10)-.2)
def cherry(c,t,T):
    dots(c,'BFD9E8','AFCDE0',t);tape(c,430,560,t);head(c,1450,560,1.25,t);c.drawPath(poly(spline([(760,640),(980,760),(1180,640),(1230,560)],30),False),ln(NV,9))
    for j in range(3):
        for q,h in((0,YE),(1,'FF8FA3')):u=(t*.34+j/3)%1;x=lerp(800,1210,u);msg(c,x,560-150*sin(pi*u)+(34 if q else -34),1,h,.62*sm(u*6)*(1-sm((u-.86)/.14)))
    label(c,'TWO MESSAGES, PLAYED TOGETHER',900,130,t-1.2,72);label(c,'COLIN CHERRY',430,930,T-wd(10,'Colin')+.1,64,bg=YE)
@shot(v(11)-.2)
def ears(c,t,T):
    dots(c,'BFD9E8','AFCDE0',t);head(c,960,560,1.5,t)
    for q,h in((-1,YE),(1,'FF8FA3')):
        for j in range(2):u=(t*.42+j/2)%1;msg(c,960+q*lerp(840,330,u),500,1,h,.8*sm(u*5)*(1-sm((u-.85)/.15)))
    label(c,'ONE MESSAGE IN EACH EAR',820,120,t-.5,80,bg=YE);label(c,'LEFT',300,820,t-.9,64);label(c,'RIGHT',1620,820,t-1.,64)
@shot(v(12)-.2)
def apart(c,t,T):
    dots(c,'2A3A80','30428C',t);k=sm((T-wd(12,'to help separate'))/1.2);u=np.linspace(0,1,160)
    for q,h,n in((-1,YE,7),(1,'FF8FA3',11)):c.drawPath(poly(np.stack([140+u*1640,560+q*190*k+84*np.sin(u*n*6.28-t*4)*np.sin(pi*u)*(.7+.3*np.sin(u*31+q))],1),False),ln(h,16))
    label(c,'DIFFERENCES HELP',900,140,T-wd(12,'differences'),72) if T<v(13)-.3 else label(c,'HOW YOU HEAR THEM MATTERS',900,140,T-v(13)+.1,72,bg=YE)
@shot(v(14)-.2)
def busy(c,t,T):
    party(c,t);
    for i,(x,s,f) in enumerate(((190,1.05,1),(430,1.05,-1),(1500,1.05,1),(1740,1.05,-1))):ex(c,('b%d'%i,1),t,x,g=930,s=s,f=f,cols=VIS[i%4],hatless=True,pose=P(arm=((44,-20),(.3+i*.5,.4,(80,-80)),(1.8+i*.5,.4,(44,-20)),(4.+i*.3,.4,(80,-80))),bl=(1.+i*.3,3.7)))
    ex(c,('b9',1),t,960,g=1010,s=1.45,pose=P(head=(0.,(1.,.5,.07),(4.,.5,-.06)),gaze=((1,0),(4.,.4,(-1,0))),bl=(1.2,5.)));[waves(c,x,380+40*(i%2),t+i,(YE,'FF8FA3',CY,'9BE08A')[i],f,6,42,280) for i,(x,f) in enumerate(((230,1),(420,1),(1500,-1),(1690,-1)))]
    label(c,'YOU CAN’T FOLLOW EVERY WORD',860,150,T-v(14)-.2,76) if T<v(15)-.2 else label(c,'WHAT YOUR EARS GET CHANGES THE TASK',860,150,T-v(15)+.1,72,bg=YE)
@shot(v(16)-.2)
def phone(c,t,T):
    dots(c,'F2E2B8','EAD6A2',t);c.save();c.translate(960,560);c.rotate(-7);rr(c,-196,-366,420,770,54,pt(NV,.2));rr(c,-210,-380,420,770,54,pt(NV));rr(c,-184,-330,368,670,26,pt('A9D8EE'));c.drawPath(poly([(-40,-60),(80,10),(-40,80)]),pt('FFFFFF'));rr(c,-60,358,120,14,7,pt('8E9BC4'));c.restore()
    for q in(0,.8):echo(c,1010,930,((t+q)%1.6)/1.4,300,NV,10,2)
    label(c,'ONE SPEAKER? JUST IMAGINE IT',900,110,t-.8,76)
DM=(ve(17)+.35,ve(17)+7.95)                                 # the two voices play in this time
def speaker(c,x,y,s,t,on,h):
    b=on*(.06*abs(sin(t*17))+.04*sin(t*29));c.save();c.translate(x,y);c.scale(s,s);rr(c,-138,-246,300,520,26,pt(NV,.22));rr(c,-150,-260,300,520,26,pt('6B4A34'));c.drawCircle(0,-140,56,pt(NV));c.drawCircle(0,-140,30*(1+b),pt(h));c.drawCircle(0,90,112,pt(NV));c.drawCircle(0,90,84*(1+b),pt(h));c.drawCircle(0,90,34,pt(NV));c.restore()
@shot(v(17)-.2)
def stereo(c,t,T):
    dots(c,'1E9E8C','2BB09D',t);on=1. if DM[0]<T<DM[1] else 0.;[speaker(c,960+q*650,590,1.15,t,on,h) for q,h in((-1,YE),(1,'FF8FA3'))];head(c,960,640,1.05,t,False)
    if on:[echo(c,960+q*560,690,((t+j)%1.5)/1.5,330,h,11,2,*((-50,50) if q<0 else (130,230))) for q,h in((-1,YE),(1,'FF8FA3')) for j in(0,.75)]
    label(c,'LEFT VOICE',310,200,t-.8,60,bg=YE);label(c,'RIGHT VOICE',1500,960,t-1.1,60,bg='FF8FA3')
    if T>DM[0]-.2:ask(c,'CAN YOU FOLLOW ONE VOICE?',900,110,T,DM[0]-.2,DM[1],72)
@shot(v(18)-.2)
def mono(c,t,T):
    dots(c,'1E9E8C','2BB09D',t);a=wd(18,'provide')-.2
    for q in(-1,1):
        k=back((t-.2-.3*(q>0))/.4)
        if k>0:c.save();c.translate(960+q*430,560);c.scale(k,k);rr(c,-380,-250,760,560,30,pt('FFFFFF'));text(c,('STEREO','MONO')[q>0],0,270,76,NV);c.restore()
    if t>.7:[speaker(c,530+q*220,500,.62,t,1,(YE,'FF8FA3')[q>0]) for q in(-1,1)]
    if t>1.:speaker(c,1390,500,.62,t,1,YE);c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(1321,460,1459,652),0,0),ln(NV,2));c.save();c.clipRect(skia.Rect.MakeXYWH(1390,300,200,400));speaker(c,1390,500,.62,t,1,'FF8FA3');c.restore()
    label(c,'TWO SIDES',530,160,t-.9,60,bg=YE);label(c,'BOTH VOICES, ONE PLACE',1330,930,T-a-.1,60,bg=YE)
@shot(v(19)-.2)
def notrec(c,t,T):
    dots(c,'BFD9E8','AFCDE0',t);b=wd(19,'not a')-.2;k=back((t-.2)/.4);k2=back((T-b)/.4)
    if k>0:c.save();c.translate(500,520);c.scale(k,k);rr(c,-330,-270,660,540,30,pt('FFFFFF'));[speaker(c,q*160,0,.72,t,1,(YE,'FF8FA3')[q>0]) for q in(-1,1)];c.restore();label(c,'OUR DEMONSTRATION',500,880,t-.6,64,bg=YE)
    if k2>0:c.save();c.translate(1400,520);c.scale(k2,k2);rr(c,-330,-270,660,540,30,pt('FFFFFF'));tape(c,0,10,t,.78);c.restore();label(c,'NOT THE ORIGINAL EXPERIMENT',1330,880,T-b-.3,60)
# ================================================================ 9 size contrast
card(ve(19)+.45,9)
LX,RX_,EY=520,1390,560
def paper(c,t):dots(c,'F2E2B8','EDD9A9',t*0,120,7)
MV=(v(25)+.1,v(25)+2.2)
@shot(v(20)-.2)
def ebb(c,t,T):
    paper(c,t);flowers(c,LX,EY,False,a=sm((T-v(21)+.3)/.4));flowers(c,RX_,EY,True,a=sm((T-v(22)+.3)/.4));mid(c,LX,EY);mid(c,RX_,EY);ask(c,'WHICH MIDDLE CIRCLE LOOKS BIGGER?',880,105,T,v(23)-.1,ve(23)+4.7,76)
@shot(v(24)-.2)
def ebbname(c,t,T):
    paper(c,t);flowers(c,LX,EY,False,spread=6*sin(t*1.2));flowers(c,RX_,EY,True,spread=6*sin(t*1.2));mid(c,LX,EY);mid(c,RX_,EY);label(c,'THE EBBINGHAUS ILLUSION',860,105,T-wd(24,'Ebbinghaus')+.1,88);label(c,'WHAT IS AROUND IT CHANGES HOW BIG IT LOOKS',960,985,T-wd(24,'surrounding'),62,bg=YE)
@shot(v(25)-.2)
def merge(c,t,T):
    paper(c,t);k=sm((T-MV[0])/(MV[1]-MV[0]));a=1-.82*sm((T-v(25))/.6);flowers(c,LX,EY,False,a=a);flowers(c,RX_,EY,True,a=a);xa=lerp(LX,960-RM-12,k);xb=lerp(RX_,960+RM+12,k);mid(c,xa,EY);mid(c,xb,EY)
    if T>v(26):q=sm((T-v(26))/.5);[c.drawLine(960-330*q,EY+s_*RM,960+330*q,EY+s_*RM,ln(NV,5)) for s_ in(-1,1)]
    ruler(c,960,EY+RM+10,900,sm((T-wd(27,'put a ruler')+.3)/.6));label(c,'SAME SIZE',960,300,T-wd(26,'same')+.1,110,bg=YE)
    if T>wd(27,'both'):q=sm((T-wd(27,'both'))/.4);[(c.drawLine(x+s_*RM,EY+20,x+s_*RM,EY+RM+74,ln('E0453A',6,q))) for x in(xa,xb) for s_ in(-1,1)];label(c,'BOTH 8 MARKS WIDE',960,920,T-wd(27,'both')-.3,72)
    guide(c,'gm',t,235,at=(wd(26,'same')-v(25),wd(27,'both')-v(25)))
@shot(v(28)-.2)
def study(c,t,T):
    dots(c,'CDE8C2','BFDFB2',t);b=v(29)-.1
    ex(c,('sy',1),t,330,g=1000,s=1.4,pose=P(arm=((40,-60),(1.,.4,(28,-140))),gaze=(1,-1),bl=(1.6,4.,8.)));rr(c,620,214,1130,740,30,pt(NV,.2));rr(c,606,200,1130,740,30,pt('FFFDF6'));c.save();c.clipRect(skia.Rect.MakeXYWH(606,200,1130,740));c.translate(1170,530);c.scale(.62,.62);q=int(max(0,(T-b))/1.5)%4 if T>b else 0;W_=((0,True,0),(0,True,80),(0,False,0),(0,False,130))[q];flowers(c,-430,0,False);mid(c,-430,0);flowers(c,430,0,W_[1],spread=W_[2]);mid(c,430,0);c.restore()
    label(c,'YOUR IMPRESSION MAY DIFFER',1170,870,t-.6 if T<b else -1,64);label(c,'TESTED: SIZE AND ARRANGEMENT',1170,870,T-b-.2,64,bg=YE)
@shot(v(30)-.2)
def strength(c,t,T):
    paper(c,t)
    for i,(d,n_) in enumerate(((0,'ONE DESIGN'),(150,'ANOTHER DESIGN'))):
        x=500+920*i;c.save();c.translate(x,520);c.scale(.62,.62);flowers(c,0,0,True,spread=d) if i==0 else flowers(c,0,0,False,spread=d);mid(c,0,0);c.restore();label(c,n_,x,930,t-.3-.3*i,66)
    label(c,'STRONGER OR WEAKER EFFECT',860,105,t-.4,70,bg=YE)
    guide(c,'gs',t,960,s=.95,at=(.8,),gaze=(-1,-1))
@shot(v(31)-.2)
def gap(c,t,T):
    paper(c,t);flowers(c,LX,EY,False);flowers(c,RX_,EY,True);mid(c,LX,EY);mid(c,RX_,EY);k=sm((T-wd(31,'gap'))/.5)
    if k>0:[c.drawLine(x+RM*.0+s_*RM,EY,x+s_*(RM+(g)*k),EY,ln('E0453A',12)) for x,g in((LX,150-36-RM),) for s_ in(1,)];q=.52;[c.drawLine(RX_+cos(q)*RM,EY+sin(q)*RM,RX_+cos(q)*(RM+(258-128-RM)*k),EY+sin(q)*(RM+(258-128-RM)*k),ln('E0453A',12))]
    label(c,'LOOK AT THE GAPS',960,105,T-wd(31,'gap')+.1,84,bg=YE)
    guide(c,'gg',t,855,s=.85,at=(wd(31,'gap')-v(31),),gaze=(-1,-1),f=-1)
@shot(v(32)-.2)
def spread(c,t,T):
    paper(c,t);k=sm((T-wd(32,'spreading'))/2.2);flowers(c,960,EY,False,spread=230*k);mid(c,960,EY);b=v(33);label(c,'NEIGHBORS MOVE AWAY',420,160,T-wd(32,'spreading') if T<b-.2 else -1,64);label(c,'THE MIDDLE ONE STAYS PUT',420,160,T-b+.1,64,bg=YE)
    guide(c,'gp',t,235,at=(1.6,v(33)-v(32)+.3))
@shot(v(34)-.2)
def rule2(c,t,T):
    paper(c,t);flowers(c,LX,EY,False,a=.35);flowers(c,RX_,EY,True,a=.35);mid(c,LX,EY);mid(c,RX_,EY);u=sm((T-wd(34,'show'))/.8);xs=lerp(LX,RX_,sm((T-wd(34,'after'))/1.3));ruler(c,xs,EY-52,RM*4,u);[c.drawLine(xs+s_*RM,EY-150,xs+s_*RM,EY+110,ln('E0453A',7,u)) for s_ in(-1,1)];label(c,'8 MARKS',xs,EY+190,T-wd(34,'show')-.6,80,bg=YE);ex(c,('ru',1),t,960,g=1020,s=.95,pose=P(gaze=(-1,-1),bl=(1.,3.)))
# ================================================================ 8 brightness
card(ve(34)+.45,8)
DK_,LT_='26263A','F6F2E6'
PX=(560,1360)
def grays(c,k=0.,texture=0.):
    """k 0 = with the surroundings, 1 = covered"""
    bg='8FB4C4';rect(c,0,0,960,1080,mixc(DK_,bg,k));rect(c,960,0,960,1080,mixc(LT_,bg,k))
    if k<1:[(rect(c,i*120,0,60,1080,'34344C',.5*(1-k)),rect(c,960+i*120,0,60,1080,'EAE4D2',.8*(1-k))) for i in range(8)]
    patch(c,PX[0],560,260);patch(c,PX[1],560,260)
@shot(v(35)-.2)
def patches(c,t,T):
    grays(c);ask(c,'WHICH SQUARE LOOKS LIGHTER?',880,150,T,v(35)+.3,v(36)-.3,78)          # first the question: no word and no label about the answer
@shot(v(36)-.2)
def explain8(c,t,T):
    grays(c);label(c,'MAY LOOK LIGHTER',PX[0],860,T-wd(36,'look lighter')-.1,66);label(c,'MAY LOOK DARKER',PX[1],860,T-wd(36,'darker'),66)
    guide(c,'gr',t,215,s=.95,at=(1.2,))
def folded(c,x,y,s,t,k=1.):
    c.save();c.translate(x,y);c.scale(s,s);cols=(('F0CF87','C97B5A','F0CF87','C97B5A'),('C97B5A','F0CF87','C97B5A','F0CF87'))
    for j in range(4):
        for i in range(4):
            sk=.35*k*(1 if i%2 else -1);x0,y0=(i-2)*170,(j-2)*150;P_=[(x0,y0+(0 if i%2 else 170*.35*k)),(x0+170,y0+(170*.35*k if i%2 else 0)),(x0+170,y0+150+(170*.35*k if i%2 else 0)),(x0,y0+150+(0 if i%2 else 170*.35*k))];h=cols[j%2][i%4];c.drawPath(poly(P_),pt(dk(h,.34*k) if i%2 else h))
    c.restore()
@shot(v(37)-.2)
def adelson(c,t,T):
    dots(c,'2A3A80','30428C',t);folded(c,1290,520,1.05,t,.5-.5*cos(min(pi,t*.9)));ex(c,('ad',1),t,420,g=1000,s=1.5,pose=P(arm=((40,-60),(1.,.5,(70,-130))),gaze=(1,0),bl=(1.5,4.)));label(c,'EDWARD ADELSON',420,170,t-.4,72,bg=YE);label(c,'FLAT PATTERN OR FOLDED PAPER?',1230,980,T-wd(37,'organization'),64)
@shot(wd(37,'the same patch')-.15)
def context(c,t,T):
    k=.5-.5*cos(max(0,t-.8)*1.25);m=lambda a,z:mixc(a,'5F93C4',2*k) if k<.5 else mixc('5F93C4',z,2*k-1);rect(c,0,0,1920,1080,m(DK_,LT_));[rect(c,i*120,0,60,1080,m('34344C','EAE4D2'),.6) for i in range(16)];patch(c,960,560,300);label(c,'SAME PATCH, CHANGING SURROUNDINGS',830,150,t-.4,72,bg=YE)
CV=(wd(38,'cover')-.1,wd(38,'cover')+1.6)
@shot(v(38)-.2)
def cover(c,t,T):
    grays(c,sm((T-CV[0])/(CV[1]-CV[0])));label(c,'IDENTICAL GRAY',960,250,T-wd(39,'identical')+.1,104,bg=YE)
    guide(c,'gr',t,215,s=.95,at=(wd(39,'identical')-v(38),))
@shot(v(40)-.2)
def alone(c,t,T):
    k=sm((T-wd(40,'you can compare'))/1.5);rect(c,0,0,1920,1080,'8FB4C4');x=lerp(PX[0],830,k);patch(c,x,560,260);patch(c,lerp(PX[1],1090,k),560,260);label(c,'ONE COLOR',960,250,T-wd(40,'directly'),104,bg=YE)
    guide(c,'gr',t,215,s=.95,at=(wd(40,'you can compare')-v(40),))
@shot(v(41)-.2)
def again(c,t,T):
    b=wd(42,'when')-.1;k=1-sm((t-.3)/1.2);grays(c,k);label(c,'DIFFERENT AGAIN?',960,200,T-wd(41,'they may') if T<v(42)-.1 else -1,84);label(c,'YOUR EYES USE THE SURROUNDINGS',860,200,T-v(42)-.3,76,bg=YE)
    guide(c,'gr',t,215,s=.95,at=(wd(41,'they may')-v(41),v(42)-v(41)+.6))
@shot(v(43)-.2)
def sheet(c,t,T):
    k=sm((t-.3)/1.4);b=v(44);sky(c,[(0,'8CC7E8'),(180,'A9D8EE'),(380,'CDE8F0')]);clouds(c,t,8,120,n=4,s0=120);rect(c,-20,600,1960,500,'9BC48A');rect(c,-20,600,1960,14,'8AB57A');c.drawPath(poly([(430,730),(1560,680),(1700,1100),(330,1100)]),pt('C98A5B'));[c.drawLine(420-i*22,820+i*84,1600+i*34,772+i*92,ln('B5784A',6)) for i in range(4)];c.save();c.translate(940,800);c.rotate(-4);rr(c,-310,-190,640,400,8,pt(NV,.2));rr(c,-320,-200,640,400,8,pt('FFFFFF'));[rect(c,-250,-120+i*56,500-90*(i%3),12,'B9C4D6') for i in range(6)];c.restore()
    c.save();c.translate(lerp(900,0,k),0);c.drawPath(poly([(420,1100),(560,640),(2100,600),(2100,1100)]),pt(NV,.36));c.restore();ex(c,('sh',1),t,260,g=1060,s=1.6,pose=P(gaze=(1,0),bl=(1.,3.2,6.),arm=((40,-20),(1.8,.5,(74,-60)))));rect(c,1690,480,70,240,'7B5B40');fill(c,smooth([(1500,560),(1480,400),(1570,250),(1720,210),(1900,260),(1960,420),(1900,560)],60),'3E9458',18,.2)
    label(c,'WHITE PAPER IN THE SHADE',900,120,T-v(43)-.1 if T<b-.1 else -1,72);label(c,'LESS LIGHT, STILL “WHITE”',900,120,T-wd(44,'usually'),76,bg=YE)
@shot(v(45)-.2)
def shadow(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t);k=sm((t-.6)/2.2);rr(c,390,150,1160,800,24,pt(NV,.18));rr(c,376,134,1160,800,24,pt('FFFDF6'));c.drawPath(ell(1010,790,330*k,60*k),pt('8E9BB8',.7));fill(c,ell(860,620,190,190),'E0453A',26,.28,light=np.array([-.7,-.7]));c.drawCircle(790,540,34,pt('FFFFFF',.6));ph=t*5;px,py=lerp(740,1330,k),790+34*sin(ph);c.save();c.translate(px,py);c.rotate(35);rr(c,-14,-330,28,290,6,pt(YE));c.drawPath(poly([(-14,-42),(14,-42),(0,0)]),pt('F0D2A8'));c.drawPath(poly([(-5,-14),(5,-14),(0,0)]),pt(NV));c.restore();label(c,'A DRAWN SHADOW CAN FOOL YOU TOO',900,120,T-wd(45,'makes'),70,bg=YE)
