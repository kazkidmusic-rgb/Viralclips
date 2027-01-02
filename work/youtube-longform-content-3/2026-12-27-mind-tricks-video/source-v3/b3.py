from y import *
import gym
# ================================================================ 3
card(ve(100)+.35,3)
A3=v(105)-.1
@shot(v(101)-.2)
def change3(c,t,T):
    if T<A3:flick(c,int(round(t*24)));S=ve(103);T>S and ring(c,1860,1020,28,1-(T-S)/(v(104)-S-.1),w=9)
    elif T<v(106)-.1:n=int((T-A3)/.75);room3(c,n%2==0);c.drawPath(ell(LX,640,150,360),ln('FF5B4D',13))
    else:n=int((T-A3)/.75);room3(c,n%2==0);c.drawPath(ell(LX,640,150,360),ln('FF5B4D',13));label(c,'THE LAMP',800,80,T-v(106),76,bg=YE)
@shot(v(108)-.2)
def catches(c,t,T):
    b=v(109)-.1;dots(c,'CFE3F2','C0D7EA',t)
    if T<b:
        me(c,'ct',t,430,s=1.7,curious=(0.,(.8,.3,1.)),gaze=((1,.6),(.8,.15,(1,-.3))),head=(0.,(.8,.3,-.05)));panel(c,1230,560,820,560,back((t-.1)/.35))
        if t>.4:clip_(c,840,300,780,520,16,lambda:(c.save(),c.translate(1230,560),c.scale(.46,.46),c.translate(-1000,-560),room3(c,int(t/.75)%2==0),c.restore()))
        label(c,'MOVEMENT CATCHES YOUR EYE',800,130,T-wd(108,'catches'),66,bg=YE)
    else:
        u=T-b;w=wd(109,'so you')-.1;clip_(c,0,0,1920,1080,0,lambda:room3(c,True));c.saveLayer(None,None);c.drawPaint(pt('1B1F42',.82))
        L=[(270,320),(720,220),(1420,420),(800,700),(1420,900),(1780,640)];q=max(0,T-w)/.72;i=min(len(L)-1,int(q));j=min(len(L)-1,i+1);e=sm((q-i-.5)/.5) if i<len(L)-1 else 0;x,y=lerp(L[i][0],L[j][0],e),lerp(L[i][1],L[j][1],e);c.drawPath(ell(x,y,210),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear));c.restore();c.drawPath(ell(x,y,210),ln(YE,12));label(c,'THE GAP HIDES THE MOVEMENT',800,130,u-.1 if T<w else -1,66,bg=YE);label(c,'PIECE BY PIECE',800,130,T-w-.3,76,bg=YE)
@shot(v(110)-.2)
def s3(c,t,T):score(c,t,3,'lose' if T>v(111) else 'think')
# ================================================================ 2
card(ve(112)+.35,2)
@shot(v(113)-.2)
def twelve(c,t,T):
    spots(c);label(c,'ALL TWELVE ARE STILL THERE',960,330 if 0 else 420,T-v(117) if T<v(118)+1.6 else -1,56,bg=YE)
@shot(v(119)-.2)
def fade2(c,t,T):
    b=v(120)-.1
    if T<b:
        dots(c,'E9E4DA','DED8CC',t);k=sm((T-wd(119,'can fade'))/1.2);[(lambda g:(c.save(),[c.drawCircle(560+800*i,540,R,pt(('E77C8A','5B8FD0')[i],.10*(1-k*.85))) for R in range(60,230,17)],c.restore()))(0) for i in(0,1)];fix(c,960,540,14);label(c,'SOFT THINGS AT THE EDGE CAN FADE',800,130,T-wd(119,'soft'),62,bg=YE)
    else:
        u=T-b;dots(c,'CFE3F2','C0D7EA',t);g=lambda q:(9*sin(q*7)+(14 if int(q*1.7)%2 else -10),6*sin(q*5.3)+(8 if int(q*1.3)%2 else -6));dx,dy=g(u);c.drawPath(smooth([(460,560),(700,380),(960,330),(1220,380),(1460,560),(1220,730),(960,780),(700,730)],90),pt('FFFFFF'));c.save();c.clipPath(smooth([(460,560),(700,380),(960,330),(1220,380),(1460,560),(1220,730),(960,780),(700,730)],90),skia.ClipOp.kIntersect,True);c.drawCircle(960+dx,555+dy,170,pt('3B7A57'));[c.drawLine(960+dx+90*cos(a),555+dy+90*sin(a),960+dx+156*cos(a),555+dy+156*sin(a),ln('57A07A',7)) for a in np.arange(24)*pi/12];c.drawCircle(960+dx,555+dy,82,pt('17152E'));c.drawCircle(990+dx,520+dy,24,pt('FFFFFF'));c.restore();c.drawPath(smooth([(460,560),(700,380),(960,330),(1220,380),(1460,560),(1220,730),(960,780),(700,730)],90),ln('5B2A86',14));label(c,'TINY MOVEMENTS, ALL THE TIME',800,130,T-wd(120,'tiny'),66,bg=YE)
@shot(v(121)-.2)
def s2(c,t,T):score(c,t,2,'happy')
# ================================================================ 1
card(ve(122)+.35,1)
C1=ve(128)+.1                                      # the players start
@shot(v(123)-.2)
def count1(c,t,T):
    gym.play(c,max(0,T-C1));label(c,'COUNT YELLOW’S PASSES',620,78,T-v(124) if T<v(126)-.1 else -1,66,bg=YE);label(c,'IGNORE BLUE',620,78,T-v(126) if T<v(127)-.1 else -1,70);label(c,'READY?',620,78,T-v(127) if T<C1 else -1,80,bg=YE)
@shot(v(129)-.2)
def number(c,t,T):
    b=v(131)-.1;w=wd(131,'fourteen')-.1;dots(c,'2A2A5E','33336E',t);label(c,'WHAT’S YOUR NUMBER?',800,130,T-v(130) if T<b else -1,78,bg=YE);text(c,'?',960,760,560,YE) if T<w else None
    if T>w:k=back((T-w)/.35);c.save();c.translate(960,600);c.scale(k,k);text(c,str(gym.N_PASS),0,190,520,YE);c.restore();[(lambda a,q:q>0 and (c.save(),c.translate(960+560*cos(a),600+320*sin(a)),c.scale(q,q),c.drawCircle(0,0,36,pt('FFFFFF')),c.drawCircle(0,0,12,pt('C9D2DA')),c.restore()))(2*pi*i/gym.N_PASS-pi/2,back((T-w-.05*i)/.25)) for i in range(gym.N_PASS)]
    label(c,'WELL DONE',800,130,T-v(133),84,bg=YE)
@shot(v(134)-.2)
def busy(c,t,T):
    b=v(135)-.1;dots(c,'D9C9F0','CDBBE8',t)
    if T<b:brain(c,560,620,1.6,t,'sly',(1,0));me(c,'bu',t,1370,s=1.7,f=-1,curious=(0.,(.6,.4,1.)),head=(0.,(.8,.4,.1)));label(c,'JUST TO KEEP YOU BUSY',800,130,T-wd(134,'to keep'),72,bg=YE)
    else:
        u=T-b;w=T-wd(135,'penguin')+.1;c.drawCircle(960,560,330*back(u/.4),pt(YE))
        if w>0:c.save();c.clipPath(ell(960,560,330),skia.ClipOp.kIntersect,True);gym.penguin(c,960,930-20,1.05,u+9.,0.,sm((w-.5)/.3));c.restore()
        else:text(c,'?',960,690,380,NV)
        label(c,'DID YOU SEE THE PENGUIN?',800,130,w-.1,78,bg=YE)
R1=ve(137)+.2;RS=5.6                               # the same clip again, from 5.6 s
@shot(v(136)-.2)
def again(c,t,T):
    q=RS+max(0,T-R1);gym.play(c,q,ring_=sm((q-7.9)/.4)*(1-sm((q-14.8)/.6)));label(c,'THE SAME CLIP',620,78,t-.2 if T<R1+2.5 else -1,68,bg=YE)
@shot(v(138)-.2)
def middle(c,t,T):
    gym.play(c,10.9+min(1.9,t*.6) if 0 else min(12.7,10.9+t*.55),ring_=.0);label(c,'RIGHT THROUGH THE MIDDLE',620,78,t-.1 if T<v(139)-.1 else -1,66,bg=YE);label(c,'IT EVEN WAVED',620,78,T-v(139),76,bg=YE)
@shot(v(140)-.2)
def gorilla(c,t,T):
    b=v(141)-.1;dots(c,'F2E2B8','EAD6A2',t)
    if T<b:
        [man_(c,'go%d'%i,t,300+300*i,1000,1.45,MEN[i],f=1,pose=P(arm=((40,-20),(1.+.6*i,.4,(80,-90))),bl=(1.2+i,3.6,6.))) for i in(0,1)];k=back((T-wd(140,'a gorilla suit')+.2)/.4);label(c,'1999',800,130,t-.3,90,bg=YE)
        if k>0:
            c.save();c.translate(1270,1000);c.scale(k*1.05,k*1.05);H='4A4350';c.drawPath(ell(0,4,170,16),pt(NV,.2));[fill(c,tube([(q*50,-200),(q*66,-90),(q*62,-20)],[58,50,46],14),H,10,.2) for q in(-1,1)];[fill(c,ell(q*70,-14,52,20),dk(H,.3),5,.2) for q in(-1,1)];fill(c,smooth([(-130,-240),(-150,-420),(-96,-540),(96,-540),(150,-420),(130,-240),(60,-180),(-60,-180)],80),H,14,.2);c.drawPath(ell(0,-380,82,96),pt('6A6170'));[fill(c,tube(spline([(q*120,-500),(q*200,-400),(q*(190 if q<0 else 110),-300 if q<0 else -330)],14),[46]*14),H,10,.2) for q in(-1,1)];fill(c,smooth([(-90,-580),(-84,-690),(0,-740),(84,-690),(90,-580),(0,-530)],60),H,12,.2);c.drawPath(ell(0,-610,66,58),pt('8A7F8E'));[c.drawCircle(q*24,-632,9,pt('17152E')) for q in(-1,1)];c.drawPath(poly(spline([(-30,-582),(0,-574),(30,-582)],10),False),ln('4A3A48',7));[c.drawLine(-0,-522+i*30,0,-508+i*30,ln('C9D2DA',5)) for i in range(8)];c.restore();label(c,'A PERSON IN A SUIT',1270,190 if 0 else 1035-10,T-wd(140,'a gorilla suit')-.3,48)
    else:
        n=T-wd(141,'about half');
        for i in range(10):
            x=300+330*(i%5);y=400+330*(i//5);h=i in(1,3,4,6,8);k=sm((n-.06*i)/.3);c.save();c.translate(x,y);c.drawCircle(0,-40,62,pt('E9B592' if i%2 else 'B87A52'));c.drawPath(smooth([(-100,130),(-84,50),(0,30),(84,50),(100,130)],40),pt(('3E78B8','4C9A66','E77C8A','E8A23E','8E9BC4')[i%5]));[c.drawCircle(q*22,-44,7,pt('17152E')) for q in(-1,1)];c.drawLine(-16,-12,16,-12,ln('17152E',5));h and k>0 and c.drawPaint is not None and c.drawPath(ell(0,-40,78),ln(RD,12,k));c.restore()
        label(c,'ABOUT HALF NEVER NOTICED IT',800,130,n,72,bg=YE)
@shot(v(142)-.2)
def nothing(c,t,T):
    b=v(143)-.1;d=v(144)-.1;dots(c,'D9C9F0','CDBBE8',t);h=T-t
    if T<b:me(c,'no',t,560,s=1.8,sad=(0.,(.2,.4,.6),(b-h-1.2,.4,0.)),relief=(0.,(b-h-1.2,.4,1.)),head=(0.,(.2,.4,.1),(b-h-1.2,.4,-.04)));c.drawPath(smooth([(1080,520),(1200,420),(1330,390),(1460,420),(1580,520),(1460,620),(1330,650),(1200,620)],70),pt('FFFFFF'));c.drawCircle(1330,520,92,pt('3B7A57'));c.drawCircle(1330,520,46,pt('17152E'));c.drawCircle(1348,500,14,pt('FFFFFF'));check(c,1330,800,90,(T-wd(142,'nothing wrong'))/.4)
    else:
        brain(c,1360,610,1.75,t,'think' if T<wd(143,'your brain') else 'sly' if T<d else 'smug',(-1,.1));k=sm((T-wd(143,'your brain'))/.6);u=T-b;c.save();c.translate(560,900);c.scale(1-.0*k,1);c.saveLayerAlpha(None,int(255*(1-.82*k)));gym.penguin(c,0,0,1.2,u+8.9,0.,0.);c.restore();c.restore();label(c,'LEFT OUT',560,960,T-wd(143,'left it out'),70,bg=YE);label(c,'AND IT DIDN’T TELL YOU',800,130,T-d,78,bg=YE)
@shot(v(145)-.2)
def s1_(c,t,T):score(c,t,1,'happy')
# ================================================================ ending
@shot(v(146)-.2)
def closing(c,t,T):
    b=v(147)-.1;d=wd(148,'and be honest')-.1;dots(c,'F7C9B8','F3B9A4',t);panel(c,960,430,980,470,back((t-.05)/.35))
    if t>.3:text(c,'BRAIN',740,320,80,'D66E8C');text(c,'YOU',1190,320,80,'C98A1C');c.drawLine(960,250,960,620,ln('D5DAE6',7));n=int(t*6)%11 if T<v(148) else None;[text(c,'?' if n is None else str(q),x,560,230,NV) for x,q in((740,n),(1190,10-n if n is not None else 0))]
    brain(c,330,810,1.1,t,'happy' if t<2 else 'smug',(.8,-.2));me(c,'cl',t,1600,g=1040,s=1.4,f=-1,joy=(0.,(.3,.3,.9)),arm=((40,-20),(.4,.35,(84,-140)),(2.6,.4,(40,-20))));label(c,'HOW MANY OUT OF TEN?',800,110,T-b if T<v(148)-.1 else -1,76,bg=YE);label(c,'TELL US IN THE COMMENTS',800,110,T-v(148) if T<d else -1,72,bg=YE);label(c,'BE HONEST ABOUT THE PENGUIN',800,110,T-d,68,bg=YE)
    if T>d:gym.penguin(c,1000,1040,.72,T-d+9.,0.,sm((T-d-.4)/.3))
@shot(v(149)-.2)
def friend(c,t,T):
    b=wd(149,"and don't")-.1;h=T-t;room(c,'CFE3F2','B9805A',820,'C0D7EA');me(c,'f1',t,620,s=1.65,joy=(0.,(.3,.3,.8),(b-h,.3,0.)),arm=((40,-20),(.3,.4,(96,-96)),(b-h+.2,.35,(50,-126))),smile=.8);man_(c,'f2',t,1320,1000,1.6,VIS[0],f=-1,pose=P(curious=(0.,(.6,.4,1.)),lean=(.05,(.6,.4,.16)),bl=(1.6,4.1)));T<b+.3 and phone(c,965,650,.72);label(c,'SHOW SOMEONE ELSE',800,130,t-.3 if T<b else -1,76,bg=YE);label(c,'NOT A WORD ABOUT NUMBER ONE',800,130,T-b,68,bg=YE)
import ending
@shot(ending.start(max(wd(150,'join'),ve(149)+.75+.2+ending.JOIN)))
def outro(c,t,T):ending.draw(c,t)
