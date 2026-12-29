from h6 import *
A=lambda i:v(i)-.1
# ================================================================ opening
@shot(0.)
def station(c,t,T):
    c.drawPaint(pt('101A44'));stars(c,t,130);globe(c,960,1500,900,115+t*1.5,-24);u=sm(t/4.4);skylab(c,lerp(1500,820,u),lerp(330,600,u),lerp(.7,1.15,u),-20+34*u,0.);label(c,'JULY 1979',800,110,t-.4,70)
    label(c,'A LITTERING FINE FOR NASA',800,225,T-wd(0,'littering'),66,bg=YE)
@shot(v(1)-.2)
def museum(c,t,T):
    b=wd(1,'turned up')-.1;mus(c,t);u=sm((t-.9)/.5);portrait(c,700,470,1.5) if u<.02 else None;u>0 and ghost(c,700,470,1.5,u)
    ex(c,('mv',1),t,1240,g=1040,s=1.62,f=-1,cols=PER_G,hatless=True,pose=P(curious=(.2,(1.,.3,1.)),head=(0.,(1.,.4,-.05)),arm=((44,-20),(1.2,.4,(70,-120))),gaze=(1,-.6)));label(c,'GONE FROM THE LOUVRE',800,110,t-.2 if T<b else -1,70);label(c,'FOUND IN FLORENCE',800,110,T-b,74,bg=YE)
PER_G=cl('2F4A6E','23304A','3A2A22','E9B592')
def mus(c,t):
    room(c,t,'8A3E4A','96485A','6E4A34',850,240);rect(c,-20,800,1960,20,'C9973E')
    for x,w,h,k in((210,260,340,'5E7A8A'),(1640,250,320,'7A8A5E')):rr(c,x-w/2-24,470-h/2-24,w+48,h+48,6,pt('C9973E'));rect(c,x-w/2,470-h/2,w,h,k);wavy_in(c,x-w/2,470+20,w,h/2-20,dk(k,.25))
def wavy_in(c,x,y,w,h,k):c.drawPath(poly([(x,y+h),(x,y+20)]+[(x+w*q/8,y+18*sin(q*1.3)) for q in range(9)]+[(x+w,y+h)]),pt(k))
@shot(v(2)-.2)
def pigopen(c,t,T):
    b=wd(2,'soldiers')-.1;B=b-T+t;garden(c,t);pig(c,700,900,.78,t,1,0,eat=sm((t-.6)/.5)*(1-sm((T-b)/.4)));label(c,'ONE PIG',800,110,t-.2 if T<b else -1,84)
    [pp(c,'so%d'%i,t,2060+i*170,1030+8*i,.98,(USA,USB,USA)[i],-1,w=(0,820,B,B+2.2),focus=.8,shade=True) for i in range(3)];label(c,'AND SOLDIERS',800,110,T-b,84,bg=YE)
@shot(v(3)-.2)
def ten(c,t,T):
    b=v(4)-.1;dots(c,'23356E','2C4080',t);on=((min(9,int((t-1.)/.42)),) if t>1. else ()) if T<b else (0,9) if T>wd(4,'finish') else (0,);tiles(c,t,on);label(c,'ALL TEN REALLY HAPPENED',800,110,t-.3 if T<b else -1,70,bg=YE);label(c,'FIRST: MASSACHUSETTS, 1801',800,110,T-b if T<wd(4,'finish') else -1,64);label(c,'LAST: TWO TELEGRAPH OPERATORS',800,110,T-wd(4,'finish'),62)
IC=[lambda c:cheese(c,0,70,.72),lambda c:(rect(c,-140,60,280,40,'DCEAF4'),stallt(c,0,64,.27,'FAIR','B8463E',1)),lambda c:emu(c,-20,96,.5,1.),lambda c:guitar(c,0,14,.38),lambda c:(rect(c,-150,-150,300,300,'9FB4CC'),c.drawCircle(40,-30,56,pt('FFE08A')),rect(c,-150,70,300,90,'F4F8FC'),[c.drawCircle(-110+i*37,-90+(i*53)%150,7,pt('FFFFFF')) for i in range(7)]),lambda c:skylab(c,-6,0,.52,-14),lambda c:portrait(c,0,-4,1.),lambda c:(rect(c,-150,-150,300,300,'CFD6DA'),tank(c,0,96,.036),rect(c,-150,94,300,60,'8A8580')),lambda c:pig(c,-10,80,.62,1.),lambda c:tele(c,0,50,.95,.1,0)]
def tiles(c,t,on=()):
    for i,f in enumerate(IC):
        k=back((t-.02-.05*i)/.3);x=230+365*(i%5);y=440+370*(i//5);o=i in on
        if k>0:G(c,x,y,k*(1.08 if o else 1));rr(c,-140,-140,290,290,26,pt(NV,.2));rr(c,-148,-148,290,290,26,pt(YE if o else 'FFFFFF'));c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-148,-148,290,290),26,26),skia.ClipOp.kIntersect,True);f(c);c.restore();c.drawCircle(-120,-120,40,pt(NV));text(c,str(10-i),-120,-104,46,'FFFFFF');c.restore()
# ================================================================ 10 cheese
card(ve(4)+.95,10)
def church(c,t):
    sky(c,[(0,'8FCFE6'),(420,'E6F1EC')]);clouds(c,t,8,120,n=4);wavy(c,600,'7FA868',22,.003,.4);G(c,300,770,1.);rect(c,-150,-330,300,330,'F4EFE4');c.drawPath(poly([(-176,-326),(0,-450),(176,-326)]),pt('8A5E4A'));rect(c,-34,-560,68,170,'F4EFE4');c.drawPath(poly([(-46,-556),(0,-680),(46,-556)]),pt('8A5E4A'));rr(c,-44,-190,88,190,4,pt('6E4630'));[rr(c,q,-230,50,110,20,pt('9CC4D6')) for q in(-122,72)];c.restore();rect(c,-20,765,1960,400,'9AC07A')
@shot(v(5)-.2)
def leland(c,t,T):
    b=wd(5,'to make a')-.1;B=b-T+t;church(c,t)
    pp(c,'le',t,640,990,1.32,LEL,1,joy=(0.,(.6,.4,.7),(3.4,.5,.2),(B,.4,.8)),lean=(0.,(.5,.4,.06)),arm=((50,-50),(.5,.4,(110,-150)),(2.4,.4,(80,-90)),(4.2,.4,(112,-140)),(6.,.4,(70,-70)),(B,.4,(120,-120))))
    [pp(c,'wo%d'%i,t,1080+i*250,1000+(i%2)*14,1.24,q,-1,curious=(.6,(5.+.3*i,.4,0.)),joy=(0.,(5.+.3*i,.4,.7),(B+.3,.4,1.)),smile=.6,arm=((40,-20),(5.2+.3*i,.4,(70,-90)),(B+.2+.2*i,.4,(96,-150)))) for i,q in enumerate((W1,W2,W3))]
    label(c,'CHESHIRE, MASSACHUSETTS · 1801',800,110,t-.2 if T<b else -1,62);label(c,'THE IDEA: A GIANT CHEESE',800,110,T-b,66,bg=YE)
@shot(v(6)-.2)
def honor(c,t,T):
    b=wd(6,'religious')-.1;church(c,t+9);board(c,1240,560,760,640,back((t-.1)/.35),None)
    if t>.35:c.save();c.clipRect(skia.Rect.MakeXYWH(876,256,728,608));sky(c,[(256,'DCE9F2'),(864,'F4EBD6')]);pp(c,'je',t,1240,1080,1.75,PRES,-1,smile=.6,blink=0.,arm=((50,-50),(1.2,.4,(74,-90))));c.restore();plate(c,'THOMAS JEFFERSON',1240,828,t-.4,58)
    pp(c,'le6',t,520,1000,1.32,LEL,1,joy=.7,arm=((50,-50),(.3,.4,(116,-140))));label(c,'A GIFT FOR JEFFERSON',800,110,t-.2 if T<b else -1,70);label(c,'FOR SUPPORTING RELIGIOUS FREEDOM',800,110,T-b,60,bg=YE)
def dairy(c,t):room(c,t,'D9C7A4','CFBB94','8A6A4A',850,170);window_(c,170,250,260,300,lambda c:(rect(c,150,230,300,340,'BFE0EE'),c.drawCircle(260,560,120,pt('8FBF7A'))));shelf(c,1500,430,330,lambda c,x,y,i:cheese(c,x,y+2,.36,('F0C24B','E9B53E')[i%2]),3)
@shot(v(7)-.2)
def weight(c,t,T):
    b=v(8)-.1;B=b-T+t;dairy(c,t);k=sm((T-b)/.7);x=880;s=1.62;g=1010;rect(c,x-270,g-8,540,22,'6E4A34');cheese(c,x,g-4,s)
    pp(c,'w1',t,330,1010,s,W1,1,joy=.5,smile=.8,arm=((40,-20),(.6,.4,(90,-60)),(B+.4,.4,(70,-110))));pp(c,'w2',t,1440,1010,s,W2,-1,joy=.3,curious=(0.,(B,.4,.8)),arm=((40,-20),(1.,.4,(80,-50))))
    w=1.334*M*s/2;q=.381*M*s
    if T<b:plate(c,'ABOUT 1,230 POUNDS',800,250,T-wd(7,'about'),74);label(c,'JEFFERSON WROTE IT DOWN LATER',800,110,t-.3,58)
    else:
        u=sm((T-wd(8,'four feet'))/.8);y=g-q-w*.2-40;e=sm((T-wd(8,'fifteen'))/.7)
        if u>0:c.drawLine(x-w*u,y,x+w*u,y,ln(RD,9));[c.drawLine(x+d*w*u,y-22,x+d*w*u,y+22,ln(RD,9)) for d in(-1,1)];label(c,'4 FEET 4½ INCHES ACROSS',x,y-60,T-wd(8,'four feet')-.2,54)
        if e>0:X=x+w+34;y0=g-w*.07;c.drawLine(X,y0,X,y0-q*e,ln(RD,9));[c.drawLine(X-20,z,X+20,z,ln(RD,9)) for z in(y0,y0-q*e)];label(c,'15 INCHES THICK',x,g-q*.5,T-wd(8,'fifteen')-.2,50,bg=YE)
        label(c,'DRAWN AT REAL SIZE',800,110,T-b,60)
@shot(v(9)-.2)
def papers9(c,t,T):
    b=wd(9,'very different')-.1;room(c,t,'6E7A8A','78848F','5A4638',850,180);k=back((t-.6)/.35);board(c,470,560,560,700,k,None);board(c,1240,560,560,700,back((t-1.2)/.35),None)
    k>.8 and pcard(c,470,556,.9,t-1.,[('A GIFT FROM',62),('THE PEOPLE',62),None,('Free farmers',56),('honor their',56),('president.',56,None,'FFE38A','president.',b-T+t+.6)],k,-1+1.5*sin(t*1.6),head='ONE SIDE')
    t>1.6 and pcard(c,1240,556,.9,t-1.6,[('A RIDICULOUS',60),('CHEESE',62),None,('All this fuss',56),('for one',56),('politician?',56,None,'FFB3A6','politician?',b-T+t+.9)],back((t-1.2)/.35),1.2+1.5*sin(t*1.6+1.4),head='OTHER SIDE')
    label(c,'THE NEWS SPREADS',800,110,t-.2 if T<b else -1,72);label(c,'TWO VERY DIFFERENT STORIES',800,110,T-b,66,bg=YE);label(c,'OUR OWN WORDS, NOT REAL PAGES',855,1005,t-1.6,44)
@shot(v(10)-.2)
def washington(c,t,T):
    b=wd(10,'presented')-.1;B=b-T+t
    if T<b:
        m=Mp(-75.2,40.8,122.,930,590);usmap(c,m);k=(t-.5)/2.4;p=dashp(c,[m(-73.16,42.56),m(-73.8,41.6),m(-74.6,40.6),m(-75.8,39.7),m(-77.04,38.9)],k);city(c,m,-73.16,42.56,'CHESHIRE',t-.2,190,-10,54);city(c,m,-77.04,38.9,'WASHINGTON',t-2.6,-40,72,54,YE);p is not None and cheese(c,p[0],p[1]+18,.34);label(c,'ON ITS WAY TO THE PRESIDENT',800,110,t-.3,62)
    else:u=T-b;hall(c,u);cheese(c,880,985,1.4);pp(c,'l10',u,420,985,1.4,LEL,1,joy=(0.,(.2,.4,.9)),lean=(.02,(.4,.4,.12)),arm=((50,-50),(.3,.4,(112,-60))));pp(c,'j10',u,1370,985,1.42,PRES,-1,joy=(0.,(.8,.4,.7)),awe=(.6,(1.2,.4,0.)),arm=((40,-20),(.8,.4,(86,-110))));label(c,'NEW YEAR’S DAY, 1802',800,110,u-.1,72,bg=YE)
def hall(c,t):
    room(c,t,'E3D9C2','DCD0B6','8A6A4A',850,240);[window_(c,x,210,240,400,lambda c,x=x:(rect(c,x-20,190,300,440,'C9DCE9'),snowfall(c,t,30))) for x in(230,1330)];rr(c,820,560,240,290,6,pt('C9BCA4'));rect(c,800,544,280,24,'F4EFE4');rr(c,860,620,160,230,4,pt('4A3A34'));fire(c,940,846,.7,t)
@shot(v(11)-.2)
def paid(c,t,T):
    b=v(12)-.1;B=b-T+t;hall(c,t+5);cheese(c,900,985,1.4);pp(c,'j11',t,1380,985,1.42,PRES,-1,smile=.4,head=(0.,(.6,.2,.05),(.9,.2,-.05),(1.2,.2,.05),(1.5,.3,0.)),arm=((40,-20),(.4,.3,(104,-150)),(2.2,.3,(60,-60)),(B+.5,.5,(128,-84))),joy=(0.,(B+.6,.4,.7)));pp(c,'l11',t,430,985,1.4,LEL,1,curious=(0.,(.5,.3,.8),(B,.4,0.)),joy=(0.,(B+1.,.4,1.)),arm=((50,-50),(B+1.4,.5,(110,-90))))
    label(c,'HIS RULE: NO GIFTS',800,110,t-.2 if T<b else -1,76);label(c,'SO HE PAID FOR IT',800,110,T-b,76,bg=YE);k=T-wd(12,'two hundred')
    if k>0:q=back(k/.35);G(c,900,430,1.5*q,-2);rr(c,-150,-70,316,156,10,pt(NV,.22));rr(c,-158,-78,316,156,10,pt('F4E9C8'));rr(c,-146,-66,292,132,6,ln('B8A06A',4));text(c,'$200',0,34,104,'3A5A3E');c.restore()
# ================================================================ 9 frost fair
card(ve(12)+.95,9)
@shot(v(13)-.2)
def thames(c,t,T):
    frozen(c,t);snowfall(c,t,50,a=.7);B=wd(13,'set up')-T+t;press_(c,1010,1000,1.36);pp(c,'pr',t,2080,1000,1.36,LON[0],-1,w=(0,500,.2,3.2),focus=.6,arm=((60,-60),(B+.4,.4,(112,-130)),(B+1.6,.4,(112,-90)),(B+2.4,.4,(70,-60))));label(c,'LONDON · FEBRUARY 1814',800,110,t-.2 if T<wd(13,'on the frozen')-.1 else -1,70);label(c,'A PRINTING PRESS ON THE RIVER',800,110,T-wd(13,'on the frozen')+.1,62,bg=YE)
@shot(v(14)-.2)
def bridges(c,t,T):
    def wv_(c,t):
        [floe(c,(i*97+t*(46+9*(i%3)))%(470+0*i)-60,350+(i*131)%430,.62+.1*(i%3),12*sin(t*.8+i)+i*40) for i in range(6)];[c.drawPath(poly(spline([(x+20*sin(t*1.6+x),y),(x+44+20*sin(t*1.6+x),y-10),(x+88+20*sin(t*1.6+x),y)],8),False),ln('B5D3E4',6,.7)) for x in(1560,1690,1820) for y in(350,450,550,650,760)]
    b=v(14)+2.;c.drawPaint(pt('B9C4A8'));[rr(c,x,y,86,62,4,pt(('A89A8A','9A8E86','B5A898')[(x+y)%3])) for x in range(-20,1960,120) for y in(10,96,182,860,946,1032)];rect(c,-20,300,1960,520,'7FA9C4');wv_(c,t)
    k=sm(t/.8);c.save();c.clipRect(skia.Rect.MakeLTRB(420,300,1500,820));rect(c,420,300,1080,520,'EAF3FA');g=np.random.default_rng(4);[c.drawPath(poly([(float(x)+a,float(y)+q) for a,q in((0,0),(90,-24),(140,40),(60,90),(-30,56))]),ln('B9D2E4',6)) for x,y in zip(g.uniform(400,1450,34),g.uniform(290,780,34))];c.restore()
    for x,s in((390,'BLACKFRIARS BRIDGE'),(1470,'LONDON BRIDGE')):rect(c,x,250,64,620,'8A7E78');[rect(c,x,250+i*88,64,10,'6E645E') for i in range(8)];label(c,s,min(max(x+32,390),1500),905,t-.4,46)
    label(c,'ICE BLOCKS THE RIVER',930,560,t-1.1,76,bg=YE);label(c,'SEEN FROM ABOVE, NOT TO SCALE',800,110,t-.2,48)
def fairset(c,t):frozen(c,t);stallt(c,330,880,.92,'ALE','B8463E',t);stallt(c,1000,870,.9,'PIES','3E6A8A',t);stallt(c,1640,880,.92,'PRINTS','C98A2E',t)
@shot(v(15)-.2)
def fair(c,t,T):
    fairset(c,t);[pp(c,'v%d'%i,t,x,(858,850,862)[i],.9,LON[j],-1 if i==1 else 1,shade=False,joy=.5,arm=((50,-40),(1.+i*.4,.4,(80,-90)),(2.4+i*.3,.4,(50,-40)))) for i,(x,j) in enumerate(((320,2),(1010,0),(1630,2)))];[counter(c,x,g,s) for x,g,s in((330,880,.92),(1000,870,.9),(1640,880,.92))]
    [(rr(c,x-14+j*44,672,24,30,4,pt('C9973E')) if x<400 else c.drawPath(ell(x+j*50,q-6,22,11),pt('D9A04E'))) for x,q in((280,690),(940,684)) for j in range(3)]
    pp(c,'fa',t,-120,1030,1.12,LON[3],1,w=(0,640,.1,3.6),joy=.5);pp(c,'fb',t,-300,1040,1.12,LON[2],1,w=(0,560,.1,3.8),joy=.7);pp(c,'fc',t,2040,1034,1.12,LON[0],-1,w=(0,700,.3,4.),smile=.8);label(c,'A WHOLE FAIR ON THE ICE',800,110,t-.2,72,bg=YE)
@shot(v(16)-.2)
def keepsake(c,t,T):
    b=v(17)-.1;frozen(c,t);press_(c,330,1000,1.36,sm((t-.5)/.4)*(1-sm((t-1.6)/.4)) if t<2.4 else sm((t-3.4)/.4)*(1-sm((t-4.4)/.4)));pp(c,'p16',t,690,1000,1.36,LON[0],-1,focus=.8,arm=((112,-130),(.5,.4,(112,-96)),(1.6,.4,(112,-130)),(3.4,.4,(112,-96)),(4.4,.4,(112,-130))))
    u=T-wd(16,'keepsakes');k=back(u/.35);board(c,1300,560,700,760,k,None)
    if k>.8:
        G(c,1300,556,.98*min(1,k));rect(c,-290,-330,580,660,'F7ECD2');[c.drawRect(skia.Rect.MakeXYWH(-270+q,-310+q,540-2*q,620-2*q),ln('5A4638',z)) for q,z in((0,8),(18,4))];[c.drawCircle(x,y,17,pt('5A4638')) for x in(-252,252) for y in(-292,292)]
        if T<b:rows_(c,[('PRINTED ON THE ICE',56),None,('for',46),('MARY COOPER',74,'A8432E'),('who walked across',48),('the Thames',48),None,('1814',62)],0,-268,470,u-.4,.22,'m')
        else:rows_(c,[('PRINTED ON THE ICE',56),None,('S. WARNER',84,'A8432E'),None,('February 4, 1814',66,None,'FFE38A','February 4, 1814',wd(17,'February')-b),None,('River Thames',52)],0,-256,470,T-b,.12,'m')
        c.restore();label(c,'OUR OWN DRAWING, NOT THE REAL SHEET',1230,985,u-.6,40)
    label(c,'YOUR NAME ON A CARD',800,110,t-.2 if T<b else -1,72);label(c,'ONE REAL SHEET STILL EXISTS',800,110,T-b,64,bg=YE)
@shot(v(18)-.2)
def melt(c,t,T):
    b=v(19)-.1;u=sm((T-b)/3.2);frozen(c,t,mixc('E3EEF6','9CC4DC',u))
    if T<b:
        [stallt(c,x,900,.86,s,h,t) for x,s,h in((330,'ALE','B8463E'),(1640,'PRINTS','C98A2E'))];[counter(c,x,900,.86) for x in(330,1640)];days4(c,t);label(c,'FOUR DAYS',800,110,t-.2,84,bg=YE)
    else:
        q=T-b;rect(c,-20,640,1960,520,'5E9CC0');[c.drawPath(poly([(x+q*26+a*s,y+b_*s+5*sin(q*2+x)) for a,b_ in((-110,0),(-60,-34),(50,-40),(120,-6),(70,34),(-50,36))]),pt('EAF3FA')) for x,y,s in((160,740,1.1),(560,900,1.5),(980,760,1.2),(1420,920,1.6),(1760,730,1.),(300,1020,1.3),(1120,1040,1.2))];label(c,'THE ICE BREAKS UP',800,110,q,76);label(c,'AND THE MARKET IS GONE',800,225,T-wd(19,'the temporary'),58,bg=YE);pp(c,'mx',q,1920-250,0,.01,LON[0],-1) if 0 else None
def days4(c,t):
    for i in range(4):k=back((t-.5-.45*i)/.3);k>0 and (G(c,690+i*180,560,k),rr(c,-74,-84,160,190,12,pt(NV,.2)),rr(c,-80,-92,160,190,12,pt('FFFFFF')),rect(c,-80,-80,160,40,RD),text(c,str(i+1),0,68,110,NV),c.restore())
@shot(v(20)-.2)
def athome(c,t,T):
    room(c,t,'5E6E8A','687896','6E4A34',850,160);window_(c,1330,220,280,340,lambda c:(rect(c,1300,200,340,380,'9FB4CC'),snowfall(c,t,60)));rr(c,150,420,330,430,8,pt('8A7E78'));rr(c,200,560,230,290,6,pt('3A2A2E'));fire(c,315,846,.9,t);ex(c,('ho',1),t,720,g=1030,s=1.55,cols=dict(LON[3],hk=None),hatless=True,hold=inhand('letter','F7ECD2'),pose=P(joy=(.2,(1.5,.5,.7),(4.2,.6,.2)),smile=.8,head=(.08,(2.4,.5,-.06),(4.,.6,.06),(5.6,.5,-.05),(7.2,.5,.06)),arm=((74,-84),(2.2,.5,(80,-104)),(4.5,.5,(66,-80)),(6.1,.5,(84,-104)),(7.6,.5,(72,-84)))))
    k=back((t-.9)/.35);board(c,1270,640,640,560,k,None)
    if k>.8:G(c,1270,640,1.);rect(c,-280,-240,560,480,'F7ECD2');c.drawRect(skia.Rect.MakeXYWH(-262,-222,524,444),ln('5A4638',8));rows_(c,[('River Thames',74,None,'FFE38A','River Thames',wd(20,'date and place')-T+t),('February 1814',62,None,'FFE38A','February 1814',wd(20,'date and place')-T+t+.3),None,('“I was here,',56),('on the ice.”',56)],0,-196,460,t-1.2,.2,'m');c.restore();label(c,'OUR OWN DRAWING',1270,945,t-1.4,40)
    label(c,'THE SHEET WENT HOME',800,110,t-.2 if T<wd(20,'a fair that')-.1 else -1,72);label(c,'THE FAIR WAS GONE',800,110,T-wd(20,'a fair that')+.1,72,bg=YE)
# ================================================================ 8 emus
card(ve(20)+.95,8)
WA=[(114.0,-22.0),(113.4,-24.5),(114.2,-27.2),(115.0,-30.4),(115.7,-32.2),(115.0,-34.2),(118.0,-35.0),(121.9,-33.9),(124.0,-33.0),(129.0,-31.7),(129.0,-14.9),(126.8,-13.9),(124.4,-16.4),(122.2,-18.2),(119.0,-20.0)]
AU=[(129,-14.9),(131,-12),(137,-12.3),(135.7,-15),(140.9,-17.6),(142.5,-10.8),(145.4,-15),(149.5,-21.5),(153.3,-26),(152.5,-32.3),(150,-37.4),(146.3,-39),(143.5,-38.8),(139.5,-36.5),(137.6,-33),(135.6,-34.8),(131.2,-31.5),(129,-31.7)]
def aus(c,m):
    c.drawPaint(pt('3E8FB8'));[c.drawPath(poly(spline([(x,y),(x+50,y-12),(x+100,y)],8),False),ln('7FC3DE',5,.5)) for x in range(-60,2000,220) for y in range(60+(x//220%2)*60,1100,130)];m.land(c,AU,'E9D6A4',8);m.land(c,WA,'F2B84B',8)
@shot(v(21)-.2)
def emus1(c,t,T):
    b=wd(21,'faced')-.1;B=b-T+t
    if T<b:m=Mp(131,-26,27.,960,590);aus(c,m);label(c,'WESTERN AUSTRALIA',*[int(q) for q in m(121.5,-26)],T-wd(21,'Western'),48,bg=YE);label(c,'1932',800,110,t-.2,90)
    else:
        u=T-b;wheatf(c,u);[emu(c,-200-i*235+u*(150+8*i),820+(i*53)%130,.62+.0012*((i*53)%130),u,1,1.1) for i in range(9)];pp(c,'f1',u,1560,1000,1.,FAR[0],-1,awe=(0.,(.4,.4,1.)),arm=((40,-20),(.5,.4,(90,-150)),(2.2,.4,(60,-120))));label(c,'EMUS IN THE WHEAT',800,110,u,78,bg=YE)
@shot(v(22)-.2)
def settle(c,t,T):
    b=v(23)-.1;d=v(24)-.1;wheatf(c,t,1.,mixc('E0B24B','B59A6A',sm((T-b)/1.5)));G(c,1500,700,.62);rect(c,-300,-330,600,330,'A87A52');[c.drawLine(-300,-55*i,300,-55*i,ln('8A6040',5)) for i in range(1,6)];c.drawPath(poly([(-350,-320),(350,-320),(240,-440),(-240,-440)]),pt('8E99A8'));rr(c,-60,-456*.62,140,283,4,pt('5B3A2A'));c.restore()
    pp(c,'s1',t,520,1000,1.36,FAR[1],1,smile=.5,sad=(0.,(b-T+t+.3,.5,.8)),arm=((40,-20),(.6,.4,(74,-80))));pp(c,'s2',t,830,1010,1.32,FAR[0],-1,smile=.6,sad=(0.,(b-T+t+.6,.5,.6)),arm=((50,-50),))
    label(c,'AFTER THE WAR: A NEW FARM',800,110,t-.2 if T<b else -1,66);label(c,'NO RAIN',800,110,T-b if T<wd(23,'low wheat')-.1 else -1,84);u=T-wd(23,'low wheat')
    if u>0:label(c,'LOW PRICES',800,110,u,84);G(c,1100,450,1.*back(u/.35));rr(c,-170,-120,350,240,18,pt('FFFFFF'));text(c,'WHEAT',0,-50,60,NV);arrow(c,(-90,-10),(80,80),RD,min(1,u/.6),16);c.restore()
@shot(v(24)-.2)
def eats(c,t,T):
    b=wd(24,'damaging')-.1;wheatf(c,t,1.05);fence_(c,-40,1960,820,.8,(700,1150) if T>b else None);[emu(c,x,(930,900,960,915)[i],.86,t+i*.7,(1,-1,1,-1)[i],0,1. if (t+i*.8)%3.2<2.3 else 0) for i,x in enumerate((300,700,1120,1560))];label(c,'THEY EAT THE CROP',800,110,t-.2 if T<b else -1,76);label(c,'AND BREAK THE FENCES',800,110,T-b,72,bg=YE)
@shot(v(25)-.2)
def minister(c,t,T):
    B=wd(25,'asked')-T+t;room(c,t,'6E7A5E','78846A','5A4638',850,180);window_(c,820,210,260,330,lambda c:rect(c,800,190,300,370,'BFE0EE'));pp(c,'pe',t,1430,1010,1.42,PEA,-1,curious=(0.,(B+.3,.4,.8)),shade=False,arm=((60,-50),(B+1.2,.4,(74,-120))));desk_(c,1130,1800,850,b=1100);[pp(c,'fr%d'%i,t,-220-i*250,1020+i*10,1.42,q,1,w=(0,820,.1+.1*i,2.6+.1*i),focus=.5,sad=.3,arm=((50,-50),(B+.4*i,.4,(108,-110)),(B+1.4+.3*i,.4,(60,-60)))) for i,q in enumerate(FAR)]
    plate(c,'DEFENCE MINISTER',1465,960,t-.5,50);label(c,'GEORGE PEARCE',800,110,t-.2 if B-t>0 else -1,72);label(c,'THEY ASK FOR THE ARMY',800,110,t-B,76,bg=YE);recon(c,t-.8,500,235)
@shot(v(26)-.2)
def scatter(c,t,T):
    b=wd(26,'but they scattered')-.1;B=b-T+t;wheatf(c,t,.8)
    if T<b:truck(c,lerp(-700,620,sm(t/2.4)),900,.95);[pp(c,'ar%d'%i,t,960+i*200,980+6*i,.98,q,1,w=(0,360,2.2+.1*i,4.6+.1*i) if 0 else None,focus=.7,arm=((40,-20),(1.6+.3*i,.4,(110,-130)))) for i,q in enumerate(ARM)] if t>1.2 else None;label(c,'THE ARMY IS SENT IN',800,110,t-.2,74)
    else:
        u=T-b;[emu(c,960+d*(80+u*(230+30*i))+i*30*d,800+i*62,.6+.05*i,u+i*.3,d,1.6) for i in range(4) for d in(-1,1)];pp(c,'a2',u,960,1010,1.,ARM[0],1,awe=(0.,(.3,.3,.9)),curious=(0.,(1.4,.4,1.)),arm=((40,-20),(1.,.4,(60,-150))));label(c,'THE BIRDS RUN EVERY WAY',800,110,u,72,bg=YE)
@shot(v(27)-.2)
def opinion(c,t,T):
    b=v(28)-.1
    if T<b:
        dots(c,'5E7A8A','688696',t)
        for i,(x,y,s) in enumerate(((470,430,'LEAVE THEM ALONE'),(1200,470,'THIS IS CRUEL'),(640,700,'THEY’RE ONLY BIRDS'),(1330,640,'STOP THIS'))):label(c,s,x,y,t-.3-.35*i,56)
        [bust(c,250+i*350+9*sin(t*1.9+i*2),1090-26*abs(sin(t*3.1+i*1.3)),1.,(FAR[0],LON[3],INV[1],W2,INV[0])[i]['jac'],(FAR[0],LON[3],INV[1],W2,INV[0])[i]['skin']) for i in range(5)];label(c,'MANY PEOPLE WERE AGAINST IT',800,110,t-.2,66,bg=YE);label(c,'OUR OWN WORDS',800,205,9,38)
    else:
        u=T-b;wheatf(c,u,.9);[emu(c,1100+i*190-u*0,(960,900,985,920)[i],.78,u+i,(-1,1,-1,1)[i],0,1. if (u+i)%3<1.8 else 0) for i in range(4)];pcard(c,520,600,1.02,u-.3,[('Emus killed:',56),('fewer than',66),('1,000',150,'A8432E'),None,('Source: National Archives',42),('of Australia',42)],back((u-.2)/.35));label(c,'HOW IT ENDED',800,110,u-.1,72)
def bust(c,x,y,s,j,k):G(c,x,y,s);c.drawPath(smooth([(-150,20),(-138,-110),(-56,-150),(56,-150),(138,-110),(150,20)],50),pt(j));c.drawPath(tube([(0,-180),(0,-136)],[28,32]),pt(dk(k,.12)));c.drawPath(ell(0,-240,60,72),pt(k));c.drawPath(smooth([(-64,-236),(-62,-300),(0,-326),(62,-300),(64,-236),(40,-280),(-40,-280)],50),pt('3A2A22'));c.restore()
@shot(v(29)-.2)
def refused(c,t,T):
    b=v(30)-.1;B=b-T+t;room(c,t,'6E7A5E','78846A','5A4638',850,180);pp(c,'pe2',t,1430,1010,1.42,PEA,-1,shade=False,focus=(0.,(B,.3,.8)),head=(0.,(B+.1,.2,.06),(B+.4,.2,-.06),(B+.7,.2,.06),(B+1.,.3,0.)),arm=((60,-50),(B,.35,(96,-140))));desk_(c,1130,1800,850,b=1100);pp(c,'fr5',t,-200,1020,1.42,FAR[1],1,w=(0,697,.1,2.3),hold=inhand('letter'),focus=.4,sad=(0.,(B+.5,.4,.9)),arm=((60,-60),(2.4,.4,(118,-100)),(B+1.,.5,(60,-50))));label(c,'THEY ASK FOR HELP AGAIN',800,110,t-.2 if T<b else -1,66);label(c,'THE ANSWER: NO',800,110,T-b-.2,110,bg=YE)
