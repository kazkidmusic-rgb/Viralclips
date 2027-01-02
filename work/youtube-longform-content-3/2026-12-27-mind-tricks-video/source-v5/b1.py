from y import *
E_=lambda i:ve(i)+.25
def quiet(c,h='23305E',b='2A3868',t=0.):dots(c,h,b,t)
# ================================================================ opening
@shot(0.)
def warmup(c,t,T):dots(c,'FFF6E2','F6E9CC',0.);warm(c)
@shot(v(3)-.2)
def strange(c,t,T):
    dots(c,'F7C9B8','F3B9A4',t);b=v(4)-.1;me(c,'st',t,560,s=1.8,awe=(0.,(.1,.3,1.),(1.9,.4,0.)),head=(0.,(.2,.3,-.08),(2.,.3,.04)),arm=((40,-20),(.3,.35,(50,-150)),(1.9,.4,(40,-20))),gaze=((1,-.6),(1.8,.2,(1,.1))));brain(c,1330,620,1.5,t,'smug',(-1,.2));label(c,'WARM-UP',1330,250,T-b,96,bg=YE)
@shot(v(5)-.2)
def tentimes(c,t,T):
    b=wd(5,'fool you')-.1;dots(c,'2A2A5E','33336E',t);brain(c,960,560,2.05,t,'sly',(0,.1));
    for i in range(10):
        a=2*pi*i/10-pi/2;q=back((T-b-.09*i)/.3)
        if q>0:c.save();c.translate(960+640*cos(a),540+395*sin(a));c.scale(q,q);c.rotate(4*sin(t*2+i));c.drawCircle(0,0,68,pt(YE if i<9 else 'F49AB0'));text(c,str(10-i),0,31,88,NV);c.restore()
@shot(v(6)-.2)
def teasers(c,t,T):
    b=v(7)-.15;d=v(8)-.15;D_=T-d
    if T<b:
        dots(c,'E9E4DA','DED8CC',t);[(c.save(),c.translate(420+360*i,560+18*sin(t*2+i)),c.scale(back((t-.2-.15*i)/.35),back((t-.2-.15*i)/.35)),c.drawCircle(0,0,130,pt(mixc('BDBDBD',h,sm((t-.9-.25*i)/.7)))),c.restore()) for i,h in enumerate(('E0483A','F2C230','4FAE4A','8B45C4'))];label(c,'COLORS THAT AREN’T THERE',800,130,t-.3,76,bg=YE)
    elif T<d:
        u=T-b;dots(c,'CFE3F2','C0D7EA',t);me(c,'t2',u,470,s=1.7,curious=(0.,(.2,.4,1.)),lean=(.05,(.3,.5,.2)),gaze=(1,.1));c.drawCircle(1290,520,120,pt(RD,1-sm((u-1.2)/.7)));c.drawPath(ell(1290,520,120),ln('8FA9C8',7,sm((u-1.2)/.7)));label(c,'A DOT THAT VANISHES',800,130,u-.2,76,bg=YE)
    else:
        dots(c,'D9C9F0','CDBBE8',t);k=back(D_/.4);text(c,'1',640,900,900*k if k>.05 else 1,'8B45C4');me(c,'t3',D_,1290,g=1010,s=1.7,f=-1,curious=(0.,(1.4,.5,1.)),head=(0.,(1.5,.5,.12)),arm=((40,-20),(1.6,.5,(30,-170))),gaze=(1,-.3));label(c,'IT LOOKS SO SIMPLE',900,130,T-wd(8,'so simple')+.1,76)
@shot(ve(8)+.55)
def notice(c,t,T):
    c.drawPaint(pt('23305E'));label(c,'BEFORE WE START',960,170,9,84,bg=YE)
    for i,(n,s_) in enumerate((('7','A MARK FLASHES ONCE A SECOND'),('4','A SPIRAL TURNS ON THE WHOLE SCREEN'),('3','THE PICTURE BLINKS'))):
        y=350+130*i;c.drawCircle(420,y,50,pt(YE));text(c,n,420,y+24,68,NV);text(c,s_,510,y+24,68,'FFFFFF',al='l')
    text(c,'SENSITIVE TO FLASHES OR MOVEMENT? SKIP THESE THREE.',960,820,62,YE);text(c,'EACH NUMBER CARD SHOWS WHERE TO GO ON. SKIPPED ROUNDS DON’T COUNT.',960,910,54,'FFFFFF')
@shot(v(9)-.2)
def rules(c,t,T):
    dots(c,'CDE8C2','BFDFB2',t);a=v(11)-.1;b=v(12)-.1;panel(c,960,360,900,300,back((t-.1)/.35))
    if t>.3:text(c,'BRAIN',760,300,72,'D66E8C');text(c,'YOU',1170,300,72,'C98A1C');c.drawLine(960,240,960,480,ln('D5DAE6',7));n=sm((T-wd(11,'the point'))/.2);m=sm((T-wd(12,'is yours'))/.2);[(c.save(),c.translate(x,400),c.scale(1+.35*hump((T-w0)/.4),1+.35*hump((T-w0)/.4)),text(c,q,0,58,170,NV),c.restore()) for x,q,w0 in((760,'1' if n>.5 and T<ve(12)+.5 else '0',wd(11,'the point')),(1170,'1' if m>.5 and T<ve(12)+.5 else '0',wd(12,'is yours')))];label(c,'EXAMPLE',965,560,T-wd(11,'the point') if T<ve(12)+.5 else -1,54,bg=YE)
    brain(c,400,760,1.15,t,'happy' if a<T<b else 'lose' if T>b+.4 else 'smug',(.8,-.2));me(c,'ru',t,1500,g=1040,s=1.45,f=-1,joy=(0.,(b-T+t+1.,.3,1.)) ,sad=(0.,(a-T+t+1.6,.3,.7),(b-T+t,.3,0.)),arm=((40,-20),(b-T+t+1.,.35,(84,-150)),),arm2=((30,-10),(b-T+t+1.,.35,(66,-170))));label(c,'TEN ROUNDS, ONE POINT EACH',800,130,T-v(10)+.05,72,bg=YE)
# ================================================================ 10
card(ve(12)+2.1,10)
S10=ve(16)-.1
@shot(v(13)-.2)
def rone(c,t,T):
    b=v(14)-.1;dots(c,'FFF6E2','F6E9CC',t)
    if T<b:label(c,'ROUND ONE',800,300,t-.1,130,bg=YE);brain(c,960,700,1.5,t,'sly')
    else:squares(c,(T-b)/1.1);T>S10 and ring(c,1480,110,36,1-(T-S10)/(v(17)-S10-.2));label(c,'OUT LOUD, AS FAST AS YOU CAN',800,110,T-v(15) if T<S10+1. else -1,64,bg=YE)
@shot(v(17)-.2)
def easy(c,t,T):
    b=v(18)-.1;dots(c,'CDE8C2','BFDFB2',t)
    if T<b:me(c,'ea',t,700,s=1.9,joy=(0.,(.1,.3,1.)),arm=((40,-20),(.1,.3,(84,-140))));brain(c,1330,620,1.3,t,'think',(-.8,0))
    else:dots(c,'FFF6E2','F6E9CC',t);squares(c);label(c,'THE SAME TWELVE COLORS',800,110,T-b-.1,68,bg=YE)
S11=ve(21)-.1
@shot(v(19)-.2)
def wordsgo(c,t,T):dots(c,'FFF6E2','F6E9CC',t);words(c,t/1.1);label(c,'SAY THE INK',800,110,T-v(20) if T<S11+1. else -1,72,bg=YE);T>S11 and ring(c,1480,110,36,1-(T-S11)/(v(22)-S11-.2))
@shot(v(22)-.2)
def pushes(c,t,T):
    b=v(23)-.1;u=T-b;dots(c,'D9C9F0','CDBBE8',t)
    if u<0:me(c,'pu',t,620,s=1.8,fear=(0.,(.1,.3,.8)),head=(0.,(.2,.3,-.06)),arm=((40,-20),(.2,.3,(30,-165))));brain(c,1330,600,1.5,t,'happy')
    else:
        k=sm((T-wd(23,'pushes'))/.45);brain(c,1500,640,1.35,t,'think' if k<.5 else 'smug',(-1,0));rr(c,1040,360,30,430,8,pt('8A5C3C'));rr(c,1040,740,30,60,8,pt('8A5C3C'));x=lerp(-200,820,sm(u/2.6))+290*k;y=590;c.save();c.translate(lerp(330,560,sm(u/2.6)),760);rr(c,-120,-60,240,120,20,pt('2F6FE0'));c.restore();c.save();c.translate(x,y-60*hump((T-wd(23,'pushes'))/.45));c.rotate(-6*k);rr(c,-250,-90,500,180,24,pt('FFFFFF'));text(c,'RED',0,54,150,NV);c.restore();label(c,'THE COLOR',lerp(330,560,sm(u/2.6)),880,u-.4,50);label(c,'THE WORD',x,y-160,u-1.,50);label(c,'THE WORD GETS IN FIRST',800,130,T-wd(23,'pushes')-.2,76,bg=YE)
@shot(v(24)-.2)
def stroop(c,t,T):
    a=v(25)-.1;b=v(26)-.1;room(c,'E9DCC0','A9764C',800,'E1D1B0');man_(c,'jr',t,430,1000,1.6,dict(jac='4A5A6E',jac2='38465A',tro='33384A',hair='4A3226',skin='F0BFA0',nopack=1,short=1),pose=P(arm=((66,-90),),arm2=(50,-60),gaze=(1,.2),focus=.5,bl=(1.3,4.,7.,10.))) if 0 else man_(c,'jr',t,430,1000,1.6,dict(jac='4A5A6E',jac2='38465A',tro='33384A',hair='4A3226',skin='F0BFA0',nopack=1,short=1),pose=P(arm=(66,-90),arm2=(50,-60),gaze=(1,.2),focus=.5,bl=(1.3,4.,7.,10.)))
    c.drawCircle(545,840,40,pt('E8C27A'));c.drawCircle(545,840,31,pt('FFFFFF'));c.drawLine(545,840,545+24*sin(t*2),840-24*cos(t*2),ln(NV,5));label(c,'1935',800,130,t-.3,90,bg=YE);label(c,'JOHN RIDLEY STROOP',430,250,T-wd(24,'John'),54)
    if T>a-.6:
        panel(c,1240,560,1060,560,back((T-a+.6)/.35))
        for i,(s_,q,w0,h) in enumerate((('100 SQUARES',63.3,a+.5,'2E9E4F'),('100 WRONG WORDS',110.3,b+.4,RD))):
            if T>w0-.5:y=400+230*i;text(c,s_,770,y,60,NV,al='l');rr(c,770,y+24,860,66,16,pt('E3E8F2'));rr(c,770,y+24,max(30,860*q/120*sm((T-w0)/1.5)),66,16,pt(h));text(c,('ABOUT A MINUTE','ALMOST TWO MINUTES')[i],800,y+74,46,'FFFFFF',a=sm((T-w0-.9)/.3),al='l')
@shot(v(27)-.2)
def s10(c,t,T):score(c,t,10,'smug')
# ================================================================ 9
card(ve(28)+.35,9)
XL,XR=520,1390
def nine_bg(c):c.drawPaint(pt('F2E9DA'))
MV=(ve(33)+.1,ve(33)+1.4,ve(33)+2.9)               # the ring circles leave; the middles slide together; they lie on each other
@shot(v(29)-.2)
def circles(c,t,T):
    nine_bg(c);g=1-sm((T-MV[0])/.9);k=sm((T-MV[1])/1.4);bk=T-v(35)-.1
    if bk>0:g=sm((bk-1.)/.8);k=1-sm(bk/1.)
    xl,xr=lerp(XL,960,k),lerp(XR,960,k)
    if g>0:flowers(c,XL,560,True,a=g);flowers(c,XR,560,False,a=g)
    mid(c,xl,560);mid(c,xr,560);label(c,'WHICH ONE IS BIGGER?',800,110,t-.3 if T<ve(32) else -1,72,bg=YE)
    T<v(33) and [label(c,s_,x,1000,T-w0,60) for s_,x,w0 in(('LEFT',XL,wd(31,'Left')),('RIGHT',XR,wd(31,'right')),('NEITHER',1010,wd(31,'neither')))];T>ve(32) and T<v(33)-.1 and ring(c,1480,110,36,1-(T-ve(32))/(v(33)-.2-ve(32)));label(c,'EXACTLY THE SAME SIZE',800,110,T-v(34) if T<v(35)-.1 else -1,76,bg=YE)
@shot(v(36)-.2)
def stillwrong(c,t,T):
    nine_bg(c);b=v(37)-.1;flowers(c,XL,560,True);flowers(c,XR,560,False);mid(c,XL,560);mid(c,XR,560)
    if T>b:pulse(c,XL,560,400,400,T-b);pulse(c,XR,560,225,225,T-b);label(c,'JUDGED BY ITS NEIGHBORS',800,96,T-b-.4 if T<wd(37,'and knowing') else -1,66,bg=YE);label(c,'KNOWING DOESN’T ALWAYS HELP',800,96,T-wd(37,'and knowing'),66,bg=YE)
@shot(ve(37)+.35)
def s9(c,t,T):score(c,t,9,'happy')
# ================================================================ 8
card(ve(37)+2.75,8)
BR=v(42)+.5
@shot(v(38)-.2)
def board(c,t,T):
    g=sm((T-BR)/1.6)*(1-sm((T-v(45)-.4)/.9));board8(c,t,g)
    for w0,(i,j) in((v(38),A8),(v(39),B8)):
        x,y=mid8(i,j);u=T-w0;0<u<2.4 and c.drawPath(ell(x,y,120,74),ln('FF5B4D',11,1-sm((u-2.)/.4)))
    label(c,'WHICH ONE IS DARKER?',620,78,T-v(40) if T<v(41)-.1 else -1,60,bg=YE);label(c,'A, B, OR NEITHER?',620,78,T-v(41) if T<v(42)-.2 else -1,60,bg=YE);T>ve(41) and T<v(42)-.1 and ring(c,960+120,60,30,1-(T-ve(41))/(v(42)-.2-ve(41)));label(c,'ONE GRAY, ALL THE WAY',620,78,T-v(43) if T<v(45)-.1 else -1,60,bg=YE)
@shot(v(46)-.2)
def shadow(c,t,T):
    b=v(47)-.1
    if T<b:
        dots(c,'2A2A5E','33336E',t);brain(c,480,620,1.7,t,'think' if T<wd(46,'without') else 'smug',(1,-.2));panel(c,1240,520,760,620,back((t-.2)/.35));k=sm((T-wd(46,'corrects'))/1.)
        if t>.45:clip_(c,890,240,700,560,20,lambda:(c.save(),c.translate(1240,520),c.scale(1.35,1.35),c.translate(-mid8(*B8)[0]+30,-mid8(*B8)[1]+30),board8(c,t,0,False),c.restore()));label(c,'IT SEES A SHADOW',1240,140 if 0 else 900,T-wd(46,'a shadow'),60,bg=YE)
    else:
        u=T-b;dots(c,'CFE3F2','C0D7EA',t);man_(c,'ad',u,440,1000,1.65,dict(jac='6A7A5A',jac2='536246',tro='3A4460',hair='A9A29A',skin='F0BFA0',gl=1,nopack=1,short=1),pose=P(arm=((40,-20),(.6,.4,(84,-100))),gaze=(1,0),smile=.8,bl=(1.4,4.)));label(c,'EDWARD ADELSON, MIT',800,130,T-v(47),72,bg=YE);panel(c,1230,570,860,560,back((u-.3)/.35));u>.5 and clip_(c,830,320,800,500,18,lambda:(c.save(),c.translate(1230,570),c.scale(.5,.5),c.translate(-960,-560),board8(c,t,0,True),c.restore()));label(c,'OUR OWN VERSION OF HIS IDEA',1230,930,T-wd(47,'this one'),46)
@shot(v(48)-.2)
def s8(c,t,T):score(c,t,8,'happy')
# ================================================================ 7
card(ve(48)+.35,7)
import math
N0=math.ceil((v(49)-.2)*24)
SF=[n for n in range(int((v(53)+1.)*24)-N0,int((v(53)+1.)*24)-N0+60) if n%P7==K7 and n+N0>=(ve(53)-.3)*24][0]     # the picture where the pointer stops: one with a mark
@shot(v(49)-.2)
def late(c,t,T):
    n=int(round(T*24))-N0;st=n>=SF;dial(c,n,SF if st else None,T>v(54)-.1,True if st else None)
    label(c,'EYES ON THE MIDDLE',400,110,T-v(50) if T<v(51)+2. else -1,54,bg=YE);[label(c,s_,330,400+130*i,T-wd(52,q) if T<v(53) else -1,56) for i,(s_,q) in enumerate((('BEHIND?','behind'),('AHEAD?','ahead'),('IN LINE?','exactly')))];label(c,'EXACTLY IN LINE',330,540,T-v(54),64,bg=YE)
@shot(v(55)-.2)
def flashlag(c,t,T):
    n=int(round(t*24));b=v(56)-.1;w=wd(56,'and scientists')-.1
    if T<w:dots(c,'23305E','2A3868',t);[(panel(c,x,570,640,600,back((t-.1-.3*i)/.35),'2C3B70'),t>.5+.3*i and (c.save(),c.translate(x,570),rr(c,-150,-14,190,28,14,pt(CY)) if i==0 else (c.save(),c.rotate(24),rr(c,-150,-14,190,28,14,pt(CY)),c.restore()),rr(c,70,-14,110,28,14,pt('FFF3C4')),c.drawCircle(-190,0,14,pt('FFFFFF')),c.restore()),label(c,s_,x,960,t-.6-.3*i,56)) for i,(x,s_) in enumerate(((560,'WHAT WAS THERE'),(1330,'WHAT MANY PEOPLE SEE')))];label(c,'THE FLASH-LAG EFFECT',800,130,T-v(56),76,bg=YE)
    else:
        u=T-w;dots(c,'F2E2B8','EAD6A2',t);[man_(c,'fl%d'%i,u,x,1000,1.6,MEN[i],f=f,pose=P(arm=((40,-20),(.2+.7*i,.3,(80,-110)),(1.2+.7*i,.3,(44,-40)),(2.+.5*i,.3,(80,-110))),focus=.8,bl=(1.2+i,3.4))) for i,(x,f) in enumerate(((560,1),(1330,-1)))];[label(c,s_,x,300,u-.3-.8*i,60) for i,(s_,x) in enumerate((('IT’S THIS…',560),('NO, IT’S THAT…',1330)))];label(c,'STILL NOT SETTLED',800,130,u-1.2,70,bg=YE)
@shot(v(57)-.2)
def s7(c,t,T):score(c,t,7,'think')
