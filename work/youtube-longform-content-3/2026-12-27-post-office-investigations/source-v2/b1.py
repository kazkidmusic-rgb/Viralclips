from y import *
# ================================================================ opening
@shot(0.)
def nighttrain(c,t,T):
    b=v(1)-.1;V=430;nightland(c,t,170);[c.drawPath(ell((i*520-t*60)%2500-300,870,300,60),pt('0A1130')) for i in range(6)];rails(c,900)
    x=lerp(-700,1250,sm(min(1,t/5.4)))+10*t;d=x*1.;[rcar(c,x-250-690*i,900,1.,d,('5E3A3E','6A4034','4E3A4E')[i%3]) for i in range(1,5)];diesel(c,x+430,900,1.,d,t);c.drawPaint(pt('0B0F2C',.12));label(c,'JULY 1950',800,130,t-.5,84,bg=YE);recon(c,t-1.2);T>b and label(c,'THE MIDWEST, AT NIGHT',800,250,T-b-.6,54)
@shot(v(2)-.2)
def mailroom(c,t,T):
    b=wd(2,"there's a")-.1;z=lerp(1.,1.45,sm((T-b)/1.8));cam_(c,z,lerp(960,1000,sm((T-b)/1.8)),lerp(540,700,sm((T-b)/1.8)));mailcar(c,t);[parcel(c,*q) for q in((700,810,150,110),(1330,812,170,130,'B5835A'),(1800,960,190,150))];sack(c,240,950,1.1);sack(c,420,980,1.,'C9B48A');parcel(c,620,960,190,140,'D2A574');parcel(c,1540,980,200,160,'BD8B5E');coffin(c,1040,960,1.);px,py=lamp(c,t);dim(c,.5,px+40,700,560)
@shot(v(3)-.2)
def alive(c,t,T):
    e=sm(t/5.);cam_(c,lerp(1.45,2.05,e),1000,lerp(700,820,e));mailcar(c,t);sack(c,240,950,1.1);sack(c,420,980,1.,'C9B48A');parcel(c,620,960,190,140,'D2A574');parcel(c,1540,980,200,160,'BD8B5E');coffin(c,1040,960,1.);px,py=lamp(c,t+5,a=.13);dim(c,lerp(.5,.66,e),px+30,820,480)
@shot(v(4)-.2)
def hours(c,t,T):
    b=v(5)-.1;c.save();mailcar(c,t);sack(c,180,960,1.);parcel(c,360,980,170,130);coffin(c,1200,980,1.15);px,py=lamp(c,t,1200);dim(c,.45,px,760,560);c.restore()
    if T<b:clock(c,480,440,150,9+t*.9,back((t-.1)/.35));label(c,'HOURS',480,680,t-.4,70,bg=YE);label(c,'HE CAN’T COME OUT YET',1150,130,T-wd(4,'and he'),64)
    else:
        u=T-b;ex(c,('hr',1),u,470,g=1010,s=1.6,pose=P(curious=(0.,(.2,.5,1.)),lean=(.03,(.3,.6,.2)),head=(0.,(.4,.5,.12)),arm=((40,-20),(.5,.5,(74,-70)),(2.,.4,(30,-170))),gaze=(1,.2),bl=(1.6,)));[question(c,1080+130*i,560-60*(i%2),150+30*i,(u-.5-.35*i)/.35) for i in range(3)]
@shot(v(6)-.2)
def ten(c,t,T):
    b=v(8)-.1;dots(c,'23356E','2C4080',t)
    for i in range(10):
        n=10-i;x=230+365*(i%5);y=520+390*(i//5);q=back((t-.12-.13*i)/.35)
        if q<=0:continue
        G(c,x,y+5*sin(t*1.9+i*.9),q,(-2,1.5,-1,2,-1.5)[i%5]+1.6*sin(t*1.5+i));hot=n==1
        rr(c,-140,-190,300,270,12,pt(NV,.25));rr(c,-150,-200,300,270,12,pt(YE if hot else ('D9A874','C99A66','E0B684')[i%3]));rect(c,-150,-80,300,14,'F3E3C8');rect(c,96,-200,14,270,'F3E3C8');rr(c,-120,-180,190,200,10,pt('FFFDF6'));text(c,str(n),-25,-20,190,NV);c.restore()
        u=T-b-.12*i;T>b and stamp_ok(c,x+76,y+36,u)
    label(c,'THE COFFIN: NUMBER ONE',800,120,t-.2 if T<v(7)-.1 else -1,70,bg=YE);label(c,'FIRST: NINE OTHER CASES',800,120,T-v(7) if T<b else -1,70);label(c,'ALL TEN ARE REAL',800,120,T-b,84,bg=YE)
def stamp_ok(c,x,y,u,s=46):
    if u>0:k=1+1.2*(1-sm(u/.18));c.save();c.translate(x,y);c.scale(k,k);c.drawCircle(0,0,s,pt('FFFFFF'));c.drawCircle(0,0,s-7,pt(GR));check(c,0,0,s*.45,1,'FFFFFF');c.restore()
# ================================================================ 10 the psychic
card(ve(8)+.95,10)
MOM=cl('D9707E','3A4668','7A4A32','F0BFA0')
def kitchen(c,t):
    room(c,t,'CFE3D2','C1D8C6','A8764E',830);window_(c,1250,170,330,330,lambda c:(sky(c,[(0,'8FCFE6'),(300,'D3ECEE')]),clouds(c,t,14,260,n=3),wavy(c,430,'86A86B',12,.01,1.)),'FFFFFF');rect(c,60,300,560,18,'8A5E3C');[(rr(c,90+i*86,246-(i%2)*14,54,54+(i%2)*14,8,pt(('E0703A','F4F6F8','3E8FC9','FFCD40','8E7BEA','5FAE6A')[i]))) for i in range(6)]
@shot(v(9)-.2)
def opens(c,t,T):
    a=v(11)-.1;b=v(12)-.1;kitchen(c,t);o=t-.0;who(c,'op',t,560,1040,1.7,MOM,curious=(1.,(a-T+t,.5,0.)),smile=(.3,(a-T+t,.5,1.)),joy=(0.,(a-T+t+.3,.5,.9)),arm=((74,-104),(1.,.5,(84,-120))),arm2=((66,-84),(1.,.5,(74,-104))),head=(.1,(a-T+t,.5,.02)),gaze=(1,.2));u=sm((t-.4)/.6)
    env(c,lerp(760,1180,u),lerp(620,860,u),.9,lerp(-6,8,u),back_=True) if t<1.4 else None;desk_(c,900,1960,890,'C08552',1100,False);t>=1.4 and env(c,1180,870,.9,8,back_=True);k=back((t-.9)/.4);letter(c,lerp(740,790,u),lerp(660,590,u),.62*max(.01,k),t-1.,4,1,sig=t-2.4)
    if T>a:
        for i in range(9):q=(t*.35+i/9)%1;r=120+260*q;A=i*2.4;spk(c,800+cos(A)*r*1.1,560+sin(A)*r*.8,26*(1-q),YE)
    label(c,'“JUST FOR YOU”',800,120,T-v(10) if T<b else -1,74);label(c,'AND IT’S FREE!',800,120,T-b,84,bg=YE)
def spk(c,x,y,r,h):
    if r>1:c.drawPath(poly([(x+cos(i*pi/4)*(r if i%2==0 else r*.34),y+sin(i*pi/4)*(r if i%2==0 else r*.34)) for i in range(8)]),pt(h))
def house(c,x,y,s,h,k=1.):
    if k<=0:return
    G(c,x,y,s*k);rect(c,-60,-80,120,80,h);c.drawPath(poly([(-76,-76),(0,-142),(76,-76)]),pt(dk(h,.35)));rr(c,-16,-46,32,46,4,pt('5B3A2A'));[rr(c,q,-64,24,24,3,pt('FFF3C8')) for q in(-48,24)];c.restore()
@shot(v(13)-.2)
def everybody(c,t,T):
    a=v(14)-.1;b=wd(15,'they brought')-.1;d=wd(15,'more than')-.1;dots(c,'8E7BEA','9988EE',t);z=lerp(2.6,1.,sm((t-.3)/1.8));cam_(c,z,960,560)
    for i in range(24):
        x=165+225*(i%8);y=440+220*(i//8);house(c,x,y,1.,('E8A23E','E77C8A','4C9A66','3E8FC9','D9583E')[i*3%5],min(1,back((t-.02*i)/.3)));q=((t*.55+i*.37)%1);T<b and env(c,x,y-230+100*q,.26,8*sin(t*3+i),min(1,4*q)*min(1,5*(1-q)))
        if T>b:u=sm(min(1,((T-b)*.7+i*.13)%1.15));bill(c,lerp(x,960,u),lerp(y-40,980,u)-80*sin(pi*u),.32,40*u,1-u*.4)
    c.resetMatrix();label(c,'THE SAME KIND OF LETTER',800,120,t-1.6 if T<a else -1,70);label(c,'ABOUT FIVE YEARS',800,120,T-wd(14,'about') if T<b else -1,76,bg=YE);T>d and (rr(c,330,470,1260,240,40,pt(NV,.94)),text(c,'MORE THAN $13 MILLION',960,632,126*min(1,back((T-d)/.35)),YE));label(c,'ACCORDING TO U.S. OFFICIALS',800,120,T-b,60)
@shot(v(16)-.2)
def away(c,t,T):
    b=v(17)-.1;d=wd(17,'and for')-.1
    if T<b:
        dots(c,'2B3A66','33447A',t);cal(c,470,560,1.5,'2020','YEAR',back(t/.35));k=back((t-.6)/.4);k>0 and (panel(c,1200,560,700,560,k),k>.8 and (silh(c,1200,800,1.2,'4A4468',False,False),label(c,'GEORG INGENBLEEK',1200,790,t-1.,58)));t>1.8 and stamp(c,'CHARGED',1200,470,T-wd(16,'charged'),120)
    else:
        court(c,t);judge(c,t);desk_(c,250,800,700,'8A5432',1100);rr(c,450,470,150,240,20,pt('5B3626'));rr(c,468,490,114,150,12,pt('8A3A44'));q=T-b;c.drawPath(ell(525,600,190,190),ln_('FFFFFF',8,(26,20),sm((q-.3)/.4)));label(c,'EMPTY',525,340,q-.5,62,bg=YE)
        for i in range(4):cal(c,220+i*250,960,.72,str(2020+i+(i>0)*0) if 0 else 'YEAR '+str(i+1),'',back((T-d-.55*i)/.35))
        label(c,'NOT IN THE UNITED STATES',800,120,q-.2 if T<d else -1,66);label(c,'FOUR YEARS WITHOUT HIM',800,120,T-d,68,bg=YE)
def italy(c,t):
    sky(c,[(0,'7EC3EA'),(240,'B9E0F0'),(460,'F6EBD2')]);clouds(c,t,10,120,n=4);[peak(c,x,640,w,h,'8E93B0',.45,q,.8) for x,w,h,q in((300,900,430,21),(1050,1000,480,22),(1700,900,400,23))];wavy(c,600,'5E8A6A',16,.004,.5)
    for i,(x,w,h,k) in enumerate(((-20,330,440,'E8B06A'),(310,280,520,'D98A6A'),(590,330,400,'F0CF8E'),(920,300,500,'C9785E'),(1220,340,430,'E8C27A'),(1560,400,500,'DDA07A'))):
        rect(c,x,850-h,w,h,k);c.drawPath(poly([(x-16,850-h),(x+w+16,850-h),(x+w-20,850-h-46),(x+20,850-h-46)]),pt('A8503E'));n=int(w//100)
        for a in range(n):
            q=x+(a+.5)*w/n;[(rr(c,q-22,850-h+50+j*110,44,64,4,pt('5E7A8A')),rect(c,q-38,850-h+50+j*110,14,64,'4C7A5E'),rect(c,q+24,850-h+50+j*110,14,64,'4C7A5E')) for j in range(int((h-210)//110)+1)];c.drawPath(smooth([(q-34,850),(q-34,730),(q,694),(q+34,730),(q+34,850)],40),pt(dk(k,.45)))
    rect(c,-20,848,1960,300,'CDBBA0');[c.drawLine(i*160-60,1090,i*160+80,850,ln('BBA88C',5)) for i in range(14)]
GEO=cl('7A7E92','3A3E52','C9C4BC','F0BFA0');CAR=cl('26365A','1F2A44','2B1D2E','D9A583',hk='police',hat='26365A',band='B03A3A')
@shot(v(18)-.2)
def italytown(c,t,T):
    b=wd(18,'police')-.1;italy(c,t);W1=who(c,'g1',t,1500,1000,1.35,GEO,-1,w=(0,470,.2,3.4),curious=(0.,(3.1,.4,.6)),fear=(0.,(3.4,.35,.7)),lean=(.05,(3.4,.35,-.08)),gaze=(1,0));who(c,'g2',t,-120,1010,1.4,CAR,1,w=(0,470,b-T+t,b-T+t+2.),arm=((40,-20),(b-T+t+2.,.4,(88,-100))));who(c,'g3',t,-330,1040,1.4,dict(CAR,skin='8A5636'),1,w=(0,480,b-T+t+.1,b-T+t+2.2));cal(c,250,250,.95,'2024','YEAR',back((t-.3)/.35));label(c,'THE NORTH OF ITALY',850,120,T-wd(18,'in the north'),68,bg=YE);recon(c,t-1.)
@shot(v(19)-.2)
def flown(c,t,T):
    b=wd(19,'he pleaded')-.1;d=wd(19,'and in')-.1
    if T<b:
        m=Mp(-34,43,15.);atlantic(c,m);A,B=m(11,46),m(-74,41);P_=[A,(960,250),B];q=spline(np.array(P_,float),60);u=sm((t-.3)/2.6);dashp(c,P_,u,YE);i=int(u*58);e=q[i+1]-q[i];tplane(c,*q[i],1.6,math.degrees(math.atan2(e[1],e[0])));city(c,m,11,46,'ITALY',t-.1,-20,70);city(c,m,-74,41,'UNITED STATES',t-1.6,-70,70);label(c,'EXTRADITED',800,110,t-.6,74,bg=YE)
    else:
        court(c,t);judge(c,t);u=T-b;gavel(c,1240,516,T-d-.2,1.);who(c,'gc',u,420,1080,1.5,GEO,sad=(0.,(d-b,.5,1.)),head=(.05,(d-b,.6,.28)),gaze=(1,(0)));desk_(c,250,820,850,'8A5432',1100);label(c,'HE PLEADED GUILTY',800,120,u if T<d else -1,72);label(c,'2026: ALMOST SIX YEARS IN PRISON',800,120,T-d-.2,64,bg=YE)
@shot(v(20)-.2)
def nofuture(c,t,T):
    b=wd(20,"he didn't")-.1;dots(c,'3A2A66','443276',t);u=sm((T-b)/.5);ball(c,1200,990,2.3,t,1.,lambda c:u>0 and (c.save(),c.translate(0,-170),rect(c,-150,-150,300,300,'23284A',u),bars(c,-120,-140,240,280*u,1.),c.restore()));ex(c,('nf',1),t,430,g=1040,s=1.7,pose=P(curious=(1.,(b-T+t,.3,0.)),smile=(.3,(b-T+t+.4,.4,1.)),lean=(.2,(b-T+t,.4,.0)),head=(.12,(b-T+t+.3,.4,-.06)),arm=((92,-120),(b-T+t+.3,.4,(70,-150))),arm2=((40,-20),(b-T+t+.3,.4,(60,-150))),gaze=(1,.1),bl=(1.2,3.8)));label(c,'SEEING THE FUTURE...',800,120,t-.3 if T<b else -1,72);label(c,'...BUT NOT THIS',800,120,T-b,76,bg=YE)
# ================================================================ 9 the bargain
card(ve(20)+1.05,9)
def cigars(c,t):
    room(c,t,'8E4A3E','84433A','5B3A2A',830,150);shelf(c,80,330,760,lambda c,x,y,i:(rr(c,x-50,y-64,100,64,6,pt(('C9973E','E8C27A','A8503E','6E8A5A')[i%4])),rr(c,x-30,y-46,60,28,4,pt('FFF3DA'))),6);shelf(c,80,500,760,lambda c,x,y,i:[rr(c,x-36+q*18,y-70,12,70,5,pt('6B4226')) for q in range(5)],6)
    window_(c,1130,180,440,380,lambda c:(sky(c,[(0,'BFD8E0'),(400,'EFE3C8')]),[rect(c,1130+i*120,300-(i%2)*50,110,300,('B5785A','C99A72')[i%2]) for i in range(4)]),'4A2E22');plate(c,'N. HERZOG · CIGARS',800,130,t-.2,60)
@shot(v(21)-.2)
def offer(c,t,T):
    a=v(23)-.1;b=wd(23,'for only')-.1;cigars(c,t);who(c,'hz',t,420,1090,1.65,HERZ,curious=(0.,(a-T+t-1.5,.4,.8),(b-T+t,.4,0.)),joy=(0.,(b-T+t,.5,1.)),lean=(.04,(a-T+t-1.,.6,.14)),arm=((66,-70),(a-T+t,.4,(92,-96))),arm2=((60,-50),(b-T+t+.3,.4,(70,-150))),gaze=(1,.3));who(c,'sl',t,1560,1090,1.6,cl('4A4A5E','2A2A3A','3A3A4A','E0B08E',hk='bowler',hat='23233A'),-1,arm=((70,-60),(.8,.5,(96,-84))),smile=.8);desk_(c,560,1420,850,'6E3E28')
    [sheetst(c,860+i*56,800-10*i,.15,4,2,-4+3*i) for i in range(int(min(5,max(0,(t-1.3)*3)))) ];cal(c,230,250,.86,'1897','YEAR',back((t-.2)/.35)) if 0 else None;label(c,'1897',1330,650,t-.3 if T<v(22)+.6 else -1,70);k=back((T-a)/.35);k>0 and tagp(c,850,560,'WORTH $115',k,'FFFFFF');k=back((T-b)/.35);k>0 and tagp(c,1160,640,'ONLY $100',k,YE)
def tagp(c,x,y,s,k,bg):
    w=font(66).measureText(s);G(c,x,y,k,-4);c.drawPath(poly([(-w/2-60,0),(-w/2-24,-52),(w/2+30,-52),(w/2+30,52),(-w/2-24,52)]),pt(bg));c.drawCircle(-w/2-28,0,10,pt(NV));text(c,s,6,24,66,NV);c.restore()
@shot(v(24)-.2)
def pays(c,t,T):
    b=v(25)-.1;cigars(c,t);D_=v(26)-.2-v(24)+.2;who(c,'pz',t,520,1100,1.9,HERZ,joy=(.6,(b-T+t,.3,1.),(b-T+t+1.8,.4,0.)),curious=(0.,(b-T+t+1.8,.4,1.)),lean=(.02,(b-T+t+1.9,.5,.16)),head=(0.,(b-T+t+1.9,.5,.16)),arm=((60,-60),(.1,.35,(104,-80)),(b-T+t+1.5,.5,(94,-124))),arm2=((50,-40),(b-T+t+1.5,.5,(80,-110))),gaze=(1,.2));desk_(c,760,1960,870,'6E3E28');u=sm((t-.1)/.6);[bill(c,lerp(740,1500,u)+16*i,lerp(790,820,u)-12*i,.8,-6+3*i) for i in range(4)];sheetst(c,1080,800,.2,4,2,-4);t_=T-b-1.6;t_>0 and (wst(c,742,740,.24*min(1,back(t_/.3)),r=4),);label(c,'+ $15',1180,420,T-b if t_<0 else -1,130,bg='BDF0C8')
@shot(ve(25)+1.05)
def compare(c,t,T):
    b=wd(26,'the stamps')-.1;d=v(27)-.1;dots(c,'E8D3A4','E0C894',t);k=back((t+.1)/.3);wst(c,560,540,1.15,k=k,r=-3);wst(c,1240,540,1.15,'C23E58',3,fake=1.,k=k);label(c,'REAL',560,850,t-.2,66,bg='BDF0C8')
    x=lerp(1240,560,.5+.5*cos(t*1.9)) if T<b else 1276;y=470 if T>=b else 520;T<d and lens(c,x,y,150,lambda c:(c.drawPaint(pt('E8D3A4')),cam_(c,1.7,x,y,x,y),wst(c,560,540,1.15,r=-3),wst(c,1240,540,1.15,'C23E58',3,fake=1.)),1,NV,True)
    T>b+.4 and stamp(c,'FAKE',1240,860,T-b-.4,110);label(c,'- $100',900,190,T-d,120,bg='FFC9C4');label(c,'OLD STAMP OR NEW STAMP?',800,110,t-.3 if T<b else -1,64)
@shot(v(28)-.2)
def border(c,t,T):
    b=wd(28,'to a company')-.1;m=Mp(-80.2,43.,58,960,560);usmap(c,m,'E9D6A4','4FA3C7','CFE0B4');A,B=m(-75.4,41.4),m(-79.87,43.25);P_=[A,m(-76.6,42.8),m(-78.6,42.75),B];q=[m(-83.1,42.1),m(-81.2,42.0),m(-78.95,42.9),m(-79.05,43.35),m(-76.6,43.9),m(-75,45),m(-71.5,45.1)];c.drawPath(poly(q,False),ln_('FFFFFF',9,(34,18)));u=sm((t-.3)/3.2);e=dashp(c,P_,u);e is not None and u<1 and lensman(c,*e);label(c,'UNITED STATES',m(-77.6,41.6)[0],m(-77.6,41.2)[1],t,54);label(c,'CANADA',m(-80.6,45.2)[0],m(-80.6,44.9)[1],t-.2,60);T>b and pulse(c,*B,T-b);pin(c,*B,(T-b)/.35);label(c,'HAMILTON',B[0]-10,B[1]+60,T-b-.1,60,bg=YE);label(c,'OVER THE BORDER',800,110,T-wd(28,'over'),68)
def lensman(c,x,y):c.drawCircle(x,y,44,pt(NV));c.drawCircle(x,y,34,pt('BFE6F5'));c.drawLine(x+30,y+30,x+62,y+62,ln(NV,18))
@shot(v(29)-.2)
def gone(c,t,T):
    b=wd(29,'and the company')-.1;c.drawPaint(pt('8FA3B5'));[rect(c,(i%14)*146-(i//14%2)*73-20,(i//14)*62,138,54,'A0B2C2') for i in range(14*15)];rect(c,-20,900,1960,200,'6E7A86');rr(c,1010,250,360,660,10,pt('4E3A34'));rr(c,1050,300,280,360,8,pt('FFE3A0' if T<b else '3A4256'));c.drawCircle(1340,720,14,pt('E8C27A'));k=T-b
    if k<0 or k<1.:plate(c,'STAMP COMPANY',1190,190+(0 if k<0 else 700*k*k),9,64,r=0 if k<0 else 60*k)
    X=(0,-1500);[who(c,'gn%d'%i,t,x,1010,1.45,q,-1,w=(0,900,.2,5.),sad=.8 if i%2 else 0.,head=.22 if i%2 else 0.) for i,(x,q) in enumerate(((820,INS12),(1010,cl('5E5A72','3A3648','3A3A4A','E0B08E')),(1210,cl('7A5A5E','3A3648','6B4A34','F0BFA0')),(1400,COP)))];label(c,'ARRESTED',700,120,t-.2 if T<b else -1,80,bg=YE);label(c,'THE COMPANY WAS GONE',700,120,T-b,70,bg=YE);T>b+.8 and label(c,'FOR RENT',1190,480,T-b-.8,56)
@shot(v(30)-.2)
def thumb_(c,t,T):
    dots(c,'2F7F8A','388A95',t);b=wd(30,'the size')-.1;z=lerp(1.5,1.,sm((T-b)/.8));cam_(c,z,960,520);q=6*sin(t*1.4);G(c,960,1130+q,1.5);fill(c,smooth([(-150,40),(-160,-160),(-150,-330),(-110,-450),(0,-500),(110,-450),(150,-330),(160,-160),(150,40)],90),'F0BFA0',18,.16);fill(c,smooth([(-86,-330),(-80,-430),(0,-470),(80,-430),(86,-330),(0,-300)],60),'FBDCC8',8,.1);[c.drawPath(poly(spline([(-90,y),(0,y+16),(90,y)],14),False),ln('D9A088',6)) for y in(-180,-150)];c.restore();wst(c,960,555+q,.86,r=2);c.resetMatrix();label(c,'ALL THAT WORK...',800,120,t-.2 if T<b else -1,72);label(c,'...FOR THIS',800,120,T-b,76,bg=YE)
# ================================================================ 8 a very important letter
card(ve(30)+.95,8)
def office(c,t,wall='6E8A7A',st='668272',fl='6B4632'):
    room(c,t,wall,st,fl,830,170);rect(c,70,180,520,560,'5B3A2A');[[rr(c,90+i*46,200+j*138+(i*7%3)*6,38,112-(i*7%3)*6,3,pt(('8A3A3E','3E5E8A','C9973E','4C6E5A')[(i+j)%4])) for i in range(10)] for j in range(4)];[rect(c,70,316+j*138,520,14,'4A2E22') for j in range(4)];window_(c,1320,170,300,400,lambda c:(sky(c,[(0,'A9CDE0'),(400,'EFE6CE')]),peak(c,1470,570,420,190,'8E93B0',.4,5)),'4A2E22')
@shot(v(31)-.2)
def lawyer(c,t,T):
    a=v(32)-.1;b=v(33)-.1;office(c,t);who(c,'lw',t,620,1090,1.7,LAW,curious=(0.,(a-T+t,.5,.6),(b-T+t,.4,0.)),smile=(.3,(b-T+t,.4,.8)),arm=((70,-60),(.5,.5,(92,-122))),arm2=((60,-40),(.5,.5,(80,-100))),gaze=(1,.1));k=sm((t-.3)/.6);desk_(c,820,1960,870);letter(c,lerp(1100,870,k),lerp(780,610,k),.5,9.,4 if k>.5 else 60);rr(c,1500,760,40,110,8,pt(NV));rect(c,1440,846,190,22,'C9973E')
    if T>a-.1:q=back((T-a)/.4);panel(c,1330,480,640,430,q);T>a+.2 and (c.save(),c.clipRect(skia.Rect.MakeXYWH(1040,290,580,390)),letter(c,1330,250,1.5,9.,0,1,sig=T-a-.3),c.restore());label(c,'“POSTMASTER OF DENVER”',1330,745,T-wd(32,'postmaster')+.1,58,bg=YE)
    label(c,'THE SAME YEAR: 1897',800,120,t-.3 if T<b else -1,64);label(c,'YOU’D NORMALLY JUST ANSWER',800,120,T-wd(33,"so you'd"),62)
@shot(v(34)-.2)
def bothers(c,t,T):
    b=wd(34,'and he hands')-.1;office(c,t);q=sm((T-b-.2)/.8);who(c,'bw',t,560,1090,1.7,LAW,curious=(.5,(.4,.5,1.)),focus=(0.,(b-T+t,.4,.7)),head=(0.,(.4,.5,.14)),lean=(.03,(b-T+t,.6,.14)),arm=((92,-126),(b-T+t,.7,(108,-100))),arm2=(78,-100),gaze=(1,.1));who(c,'bc',t,1480,1090,1.65,CLRK,-1,arm=((40,-20),(b-T+t+.1,.6,(108,-98))),focus=.6);letter(c,lerp(770,1060,q),lerp(620,730,q),.42,9.,lerp(4,-8,q));T<b and question(c,960,330,190,(t-.7)/.35);label(c,'SOMETHING BOTHERS HIM',800,120,t-.3 if T<b else -1,68);label(c,'OVER TO THE AUTHORITIES',800,120,T-b-.1,66)
@shot(ve(34)+.3)
def list_(c,t,T):
    a=wd(35,'A. B.')-.1;b=v(36)-.1;d=v(37)-.1;e=v(38)-.1;c.drawPaint(pt('7A5236'));[c.drawLine(-20,y,1940,y+20,ln('6E482E',8)) for y in range(60,1100,120)];u=sm((T-b+.6)/2.2) if T>b-.6 else 0;rr(c,350,-60,820,1300,14,pt(NV,.25));rr(c,330,-80,820,1300,14,pt('FFF8E6'));text(c,'POST OFFICE · DENVER',740,70,60,'6B5C50')
    n=13
    for i in range(n):y=150+72*i;scrib(c,440,y,300+(i*67)%180,9.,i+1,'4A4A6A',.85,7);c.drawCircle(392,y,9,pt('C9B48A'));c.drawLine(380,y+32,1100,y+32,ln('E0D3B8',4))
    w=sm((T-(ve(34)+.4))/(ve(38)-ve(34)-1.2));y=lerp(140,1020,w);rect(c,350,y-32,780,64,YE,.45);hand(c,1330,y+30,.9,-1,'E9B592',r=8,cuff='5E7A6A');label(c,'A. B. POTTER?',1480,330,T-a,72,bg=YE);[(label(c,s,1500,q,T-x,50),) for s,q,x in(('NOT ON THE STAFF',470,b),('NOT THE POSTMASTER',590,d),('NOT ANYBODY',710,wd(38,'anybody')))];T>e+1.6 and cross_(c,1500,850,60,(T-e-1.6)/.3)
@shot(v(39)-.2)
def witness(c,t,T):
    a=v(40)-.1;b=v(41)-.1;d=wd(41,'and in')-.1
    if T<a:office(c,t);desk_(c,-20,1960,820);letter(c,960,640,1.25,9.,-3,sig=t-.4);G(c,960+lerp(-170,190,min(1,max(0,(t-.4)/1.2))),880,1.);c.drawLine(0,40,150,-190,ln('3A2A34',16));c.drawPath(poly([(-8,58),(4,24),(18,34)]),pt('C9973E'));c.restore();question(c,1500,420,240,(t-.6)/.35)
    else:
        u=T-a;room(c,t,'B9A8C9','AF9DC0','6B4632',850,160);D_=b-a;who(c,'wa',u,300,1070,1.5,cl('4C9A66','3A3648','7A4A32','F0BFA0',hk='bowler'),arm=((40,-20),(.3,.4,(100,-112))),focus=.6);who(c,'wb',u,530,1080,1.5,cl('C9793E','33384A','2B1D2E','8A5636'),arm=((40,-20),(.6,.4,(100,-112))),focus=.6);who(c,'jc',u,1300,1070,1.6,cl('5A4A5E','2E2A3A','2A1E1A','F0BFA0',mo='2A1E1A'),-1,smile=(.8,(D_,.3,.1)),fear=(0.,(D_,.3,.6),(d-a,.5,0.)),sad=(0.,(d-a,.5,1.)),head=(-.04,(d-a,.6,.3)),lean=(-.04,(d-a,.6,.12)));z=T-b-.1;f=abs(cos(min(1,max(0,z)/.5)*pi));nm='A. B. POTTER' if z<.25 else 'JOHN CURTAIN';c.save();c.translate(1290,985);c.scale(1,max(.05,f));plate(c,nm,0,0,9,70,bg='7A4A2E' if z<.25 else '2F5EA8');c.restore();label(c,'TWO WITNESSES KNOW HIS FACE',800,120,u-.1 if T<b else -1,64);label(c,'HE CONFESSES',800,120,T-d,76,bg=YE)
@shot(v(42)-.2)
def govt(c,t,T):
    b=v(43)-.1;d=wd(43,'in one')-.1;sky(c,[(0,'8FCFE6'),(300,'D3ECEE')]);clouds(c,t,10,100,n=4);rect(c,-20,880,1960,300,'9AB87A');G(c,960,890);rect(c,-560,-420,1120,420,'E9E2D2');c.drawPath(poly([(-620,-410),(620,-410),(0,-640)]),pt('D9CFB8'));[(rect(c,q-26,-400,52,390,'F8F4E8'),rect(c,q+10,-400,16,390,'D9CFB8')) for q in range(-480,500,160)];rect(c,-640,-20,1280,30,'CFC4AA');rr(c,-70,-230,140,220,6,pt('5B4A4E'));c.restore()
    if T<b:label(c,'“THE GOVERNMENT”',800,120,t-.2,72);G(c,960,560,back((t-.5)/.4));letter(c,0,0,.5,9.,-4,sig=t-.7);c.restore()
    else:u=T-b;c.drawPaint(pt('23284A',.9*sm(u/.4)));who(c,'jp',u,960,980,1.7,cl('8E9AA8','8E9AA8','2A1E1A','F0BFA0',mo='2A1E1A'),sad=1.,head=.26,lean=.1,gaze=(1,.8));bars(c,560,200,800,800*sm((T-b)/.45));label(c,'ONE YEAR',800,120,T-wd(43,'a year'),90,bg=YE)
