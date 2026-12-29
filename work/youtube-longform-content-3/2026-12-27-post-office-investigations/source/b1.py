from z import *
# ================================================================ opening
def carstuff(c,a=1):
    """parcels, sacks and the coffin on the floor of the mail car; what stands further back is drawn first"""
    parcel(c,730,850,150,120);parcel(c,880,850,110,80,'D2A574');parcel(c,1330,852,170,140,'B5835A');parcel(c,1500,856,120,90,'D2A574')
@shot(0.)
def nighttrain(c,t,T):
    b=v(1)-.1;V=430;nightland(c,t,170);[c.drawPath(ell((i*520-t*60)%2500-300,870,300,60),pt('0A1130')) for i in range(6)];rails(c,900)
    x=lerp(-700,1250,sm(min(1,t/5.4)))+10*t;__import__('fixes').night(c,x+430,x,t);c.drawPaint(pt('0B0F2C',.12));label(c,'JULY 1950',800,130,t-.5,84,bg=YE);recon(c,t-1.2);label(c,'A MAIL TRAIN IN THE MIDWEST',800,250,T-b-.3,54)
@shot(v(2)-.2)
def mailroom(c,t,T):
    b=wd(2,"there's a")-.1;z=lerp(1.,1.45,sm((T-b)/1.8));cam_(c,z,lerp(960,1000,sm((T-b)/1.8)),lerp(540,700,sm((T-b)/1.8)));mailcar(c,t);carstuff(c);sack(c,240,950,1.1);sack(c,440,985,1.,'C9B48A');coffin(c,1060,985,1.);px,py=lamp(c,t);dim(c,.45,px+60,740,600)
@shot(v(3)-.2)
def alive(c,t,T):
    e=sm(t/1.6);cam_(c,lerp(1.45,2.1,e),1000,lerp(700,860,e),960,lerp(540,560,e));mailcar(c,t);carstuff(c);sack(c,240,950,1.1);sack(c,440,985,1.,'C9B48A');k=sm((t-.3)/.7);coffin(c,1060,985,1.,cut=k,inner=lambda c:k>.02 and (c.saveLayerAlpha(None,int(255*k)),lying(c,t,heat=0.),c.restore()));px,py=lamp(c,t+5,a=.13);dim(c,.42,px+60,860,560);c.resetMatrix();label(c,'SOMEBODY IS INSIDE, ALIVE',800,120,T-wd(3,'inside'),70,bg=YE)
def lying(c,t,heat=1.):
    """the inspector on his back, who only just fits"""
    c.save();c.translate(6,-2);c.scale(1.08,1.1);br=2.4*sin(t*2.6);sk='F0BFA0';fill(c,tube([(-130,-54),(10,-52)],[43+br,38]),STR['jac'],7,.18);fill(c,tube([(10,-50),(130,-52),(222,-40)],[36,27,20]),STR['tro'],7,.18);fill(c,smooth([(220,-24),(222,-80),(240,-84),(246,-24)],24),'5B3A2A',3,.2);c.drawPath(tube([(-120,-80-br),(-60,-96-br),(0,-82-br)],[14,12,11]),pt(dk(STR['jac'],.1)));c.drawCircle(2,-84-br,13,pt(sk));fill(c,ell(-196,-64,38,36),sk,5,.16);c.drawPath(smooth([(-226,-44),(-240,-70),(-226,-98),(-200,-106),(-206,-88),(-214,-66),(-206,-44)],40),pt(STR['hair']));b=max([0]+[1-abs((t%4.6)-q)/.1 for q in(1.2,3.7)]);c.drawPath(ell(-184,-82,max(.8,5*(1-b)),4.4),pt('17152E'));c.drawPath(ell(-176,-100,6,8),pt(dk(sk,.12)));c.drawLine(-166,-74,-160,-66,ln('9A5A48',4));heat>0 and [drop(c,-214+i*17,-92+((t*.55+i*.31)%1)*52,6,'7FD0F0',heat*min(1,4*(1-(t*.55+i*.31)%1))) for i in range(4)];c.restore()
@shot(v(4)-.2)
def hours(c,t,T):
    b=v(5)-.1;mailcar(c,t);sack(c,170,960,1.);parcel(c,360,985,170,130);coffin(c,1230,1000,1.15);px,py=lamp(c,t,1200);dim(c,.42,px,780,600)
    if T<b:clock(c,480,440,150,9+t*.9,back((t-.1)/.35));label(c,'FOR HOURS',480,680,t-.4,70,bg=YE);label(c,'HE CAN’T COME OUT YET',1150,130,T-wd(4,'and he'),64)
    else:
        u=T-b;ex(c,('hr',1),u,560,g=1030,s=1.55,pose=P(curious=(0.,(.2,.5,1.)),lean=(.03,(.3,.6,.2)),head=(0.,(.4,.5,.12)),arm=((40,-20),(.5,.5,(74,-70)),(1.7,.4,(30,-170))),gaze=(1,.2),bl=(1.6,)));[question(c,1080+130*i,560-60*(i%2),150+30*i,(u-.3-.3*i)/.35) for i in range(3)];label(c,'ON PURPOSE?',800,120,T-wd(5,'on purpose'),80,bg=YE)
@shot(v(6)-.2)
def ten(c,t,T):
    b=v(7)-.1;dots(c,'23356E','2C4080',t)
    for i in range(10):
        n=10-i;x=230+365*(i%5);y=520+390*(i//5);q=back((t-.05-.06*i)/.35)
        if q<=0:continue
        hot=n==1 if T<b else T>b+.25+.28*i and n>1;G(c,x,y+5*sin(t*1.9+i*.9),q*(1+.06*(n==1 and T<b)),(-2,1.5,-1,2,-1.5)[i%5]+1.6*sin(t*1.5+i))
        rr(c,-140,-190,300,270,12,pt(NV,.25));rr(c,-150,-200,300,270,12,pt(YE if hot else ('D9A874','C99A66','E0B684')[i%3]));rect(c,-150,-80,300,14,'F3E3C8');rect(c,96,-200,14,270,'F3E3C8');rr(c,-120,-180,190,200,10,pt('FFFDF6'));text(c,str(n),-25,-20,190,NV);c.restore()
    label(c,'THE COFFIN: NUMBER ONE',800,120,t-.2 if T<b else -1,70,bg=YE);label(c,'FIRST: NINE OTHER REAL CASES',800,120,T-b,70)
def street(c,t):
    """a small street with a post office; people of size KP stand right in front of it"""
    sky(c,[(0,'8FCFE6'),(420,'DCEFEF')]);clouds(c,t,12,110,n=4);wavy(c,640,'7FA868',16,.004,.6);rect(c,-20,760,1960,400,'9AC07A');postoffice(c,700,900,t);rect(c,-20,898,1960,60,'C9C4B8');rect(c,-20,952,1960,240,'8A8F98');[rect(c,i*230,1046,120,10,'F3E3A8') for i in range(9)]
PIS=[(INS12,'1912'),(INS50,'1950'),(cl('3E5A7A','2E3A48','2B1D2E','8A5636'),'TODAY')]
@shot(v(8)-.2)
def detectives(c,t,T):
    b=v(9)-.1;d=wd(9,'or uses')-.1;e=wd(9,'they go')-.1;B,E=b-T+t,e-T+t;__import__('fixes').street(c,t)
    [pp(c,'in%d'%i,t,-330-i*210,960+6*i,.98,q,1,w=(0,1240,.1+.12*i,3.0+.12*i) if T<b else (0,0,0,1),focus=.4,smile=.5,arm=((40,-20),(3.+.2*i,.4,(56,-60)))) for i,(q,_) in enumerate(PIS)] if T<b else None
    if T<b:label(c,'POSTAL INSPECTORS',800,110,T-wd(8,'called postal'),80,bg=YE);label(c,'DETECTIVES OF THE POST OFFICE',800,215,T-wd(8,'called postal')-.5,48)
    else:
        u=T-b;pp(c,'th',u,1120,975,.98,cl('4A4A5E','2A2A3A','3A3A4A','E0B08E',hk='cap',hat='2E2E3E'),1,w=(0,1150,1.2,4.6),hold=inhand('env') if u>.55 else None,focus=.8,arm=((40,-20),(.2,.3,(100,-60)),(.6,.3,(60,-90))));mailbox(c,1300,940,.98)
        [pp(c,'ig%d'%i,u,560-i*190,966+5*i,.98,q,1,w=(0,820,e-b+.1*i,e-b+3.4+.1*i),focus=1.,arm=((40,-20),(e-b-.1,.3,(104,-104)),(e-b+.9,.3,(50,-60)))) for i,(q,_) in enumerate(PIS)]
        label(c,'STEALING THE MAIL',800,110,u-.2 if T<d else -1,72);label(c,'OR CHEATING PEOPLE WITH IT',800,110,T-d if T<e else -1,66);label(c,'THEY GO AFTER THEM',800,110,T-e,76,bg=YE)
def mailbox(c,x,g,s):
    """a street mailbox, about 1.3 m high"""
    G(c,x,g,s);[rect(c,q,-60,12,60,'1E3A6E') for q in(-52,40)];fill(c,smooth([(-60,-50),(-60,-230),(-44,-272),(0,-284),(44,-272),(60,-230),(60,-50)],60),'2F5EA8',8,.2);rr(c,-40,-236,80,16,5,pt('16305E'));text(c,'MAIL',0,-140,38,'FFFFFF');c.restore()
# ================================================================ 10 the psychic
card(ve(9)+.95,10)
MOM=cl('D9707E','3A4668','7A4A32','F0BFA0')
def kitchen(c,t):
    room(c,t,'CFE3D2','C1D8C6','A8764E',850);window_(c,120,190,330,300,lambda c:(sky(c,[(0,'8FCFE6'),(300,'D3ECEE')]),clouds(c,t,14,230,n=3),wavy(c,420,'86A86B',12,.01,1.)),'FFFFFF');rect(c,60,610,420,240,'E8EEE6');rect(c,50,596,440,20,'8A5E3C');[rr(c,74+i*136,636,120,190,8,ln('B9CDBE',5)) for i in range(3)];[rr(c,96+i*62,556-(i%2)*8,36,40+(i%2)*8,6,pt(('E0703A','F4F6F8','3E8FC9','FFCD40')[i])) for i in range(4)]
@shot(v(10)-.2)
def opens(c,t,T):
    a=v(11)-.1;b=v(12)-.1;d=wd(12,'and the')-.1;A,B=a-T+t,b-T+t;kitchen(c,t);reads(c,'op',t,640,1050,1.5,MOM,curious=(1.,(B,.5,0.)),smile=(.3,(A,.5,1.)),joy=(0.,(B+.2,.5,.9)),head=(.1,(B,.5,.02)),gaze=(1,.3))
    def fn(c):
        k=back((T-a)/.35);k>0 and (G(c,0,-262+36,k),c.restore())
    __import__('fixes').real(c,1330,570,t-.3,'JUST FOR YOU',[('I thought of you today.',44),('Good things are coming!',44),None,('Let me help you.',44),('My help is free.',44,None,'FFE27A','My help is free.',d-T+t)],t-1.8,w=600,h=760,s=1.06)
    label(c,'A LETTER FROM A PSYCHIC',800,120,t-.4 if T<a else -1,68);label(c,'IT SOUNDS WRITTEN JUST FOR YOU',800,120,T-a if T<b else -1,74);label(c,'GOOD THINGS ARE COMING...',800,120,T-b if T<d else -1,66);label(c,'...AND THE HELP IS FREE',800,120,T-d,70,bg=YE)
def house(c,x,y,s,h,k=1.):
    if k<=0:return
    G(c,x,y,s*k);rect(c,-60,-80,120,80,h);c.drawPath(poly([(-76,-76),(0,-142),(76,-76)]),pt(dk(h,.35)));rr(c,-16,-46,32,46,4,pt('5B3A2A'));[rr(c,q,-64,24,24,3,pt('FFF3C8')) for q in(-48,24)];c.restore()
def printer(c,x,y,t):
    """a machine that prints the same letter again and again"""
    G(c,x,y);rr(c,-330,-330,660,330,20,pt('5B6B9A'));rr(c,-330,-330,660,60,20,pt('7484B4'));rr(c,-290,-240,180,110,10,pt('22305E'));[c.drawCircle(-268+q*46,-96,14,pt(k)) for q,k in enumerate(('E0453A','FFCD40','3DBE74'))]
    [(c.drawCircle(q,-190,46,pt('3A4670')),[c.drawLine(q+cos(t*5+a)*40,-190+sin(t*5+a)*40,q-cos(t*5+a)*40,-190-sin(t*5+a)*40,ln('8E9BC4',7)) for a in(0,pi/2)]) for q in(20,150)];rr(c,250,-150,90,26,6,pt('22305E'));c.restore()
@shot(v(13)-.2)
def everybody(c,t,T):
    b=v(14)-.1;d=wd(14,'huge')-.1
    if T<b:
        room(c,t,'8E7BEA','8874E2','4A3A7E',860,150);panel(c,480,520,560,600,back(t/.35))
        if t>.1:silh(c,480,760,1.25,'4A3A7E',False,False);G(c,480,790,1.);c.drawPath(poly([(-130,0),(130,0),(150,36),(-150,36)]),pt('7A4A2E'));c.restore();ball(c,480,792,.42,t)
        T>wd(13,'psychic') and cross_(c,480,520,190,(T-wd(13,'psychic')-.1)/.3);printer(c,1340,900,t)
        for i in range(12):
            q=t*1.5-i
            if q>0:e=sm(q/.6);G(c,lerp(1560,1720,e),lerp(770,884-9*i,e*e),1.,6*e);rect(c,-60,-7,120,12,'FFFDF4');rect(c,-60,3,120,3,'C9C4B8');c.restore()
        board(c,1340,330,560,260,back((t-.5)/.35),None);t>.8 and [(rr(c,1110+i*160,226,130,196,4,pt('FFF8E6')),text(c,'JUST FOR YOU',1175+i*160,258,19,'4A3A34'),[c.drawLine(1126+i*160,280+22*j,1224+i*160-(j%2)*20,280+22*j,ln('A9A0B8',5)) for j in range(6)]) for i in range(3)]
        label(c,'NO PSYCHIC AT ALL',800,120,T-wd(13,'no psychic'),74,bg=YE)
    else:
        u=T-b;dots(c,'6BA8C9','74B2D2',t);z=lerp(2.2,1.,sm((T-b-.2)/2.));cam_(c,z,960,560)
        for i in range(32):
            x=170+226*(i%8);y=400+200*(i//8);house(c,x,y,1.05,('E8A23E','E77C8A','4C9A66','3E8FC9','D9583E')[i*3%5]);q=((t*.6+i*.37)%1);env(c,x+10*sin(i),y-250+120*q+0,.11,8*sin(t*3+i),min(1,4*q)*min(1,5*(1-q)))
        c.resetMatrix();label(c,'THE SAME LETTER...',800,120,u-.2 if T<d else -1,70);label(c,'...FOR HUGE NUMBERS OF PEOPLE',800,120,T-d,66,bg=YE)
@shot(v(15)-.2)
def demand(c,t,T):
    b=wd(15,'and they')-.1;d=wd(15,'that was')-.1;B=b-T+t;kitchen(c,t);table(c,1010,1880,860,1050);[(G(c,1560+(i%2)*18,846-15*i,min(1,max(0,(t-.2-.18*i)*6)),(-3,4,-2,5,-4,2)[i]),rect(c,-46,-5,92,11,('FFF8E6','F3E7CC')[i%2]),rect(c,-46,4,92,2,'B9AE98'),c.restore()) for i in range(6)]
    reads(c,'dm',t,640,1050,1.5,MOM,curious=(.5,(B,.4,0.)),fear=(0.,(B,.4,.5)),sad=(0.,(B+1.4,.6,1.)),head=(.08,(B+1.4,.6,.2)),arm2=((40,-20),(B+.5,.4,(70,-150))),gaze=(1,.3))
    __import__('fixes').real(c,1240,520,T-b,'NOW PAY',[('My help has a price',44),('after all. Send me',44),('money today.',44)],None,w=440,h=560,s=.78,fn=lambda c:(rr(c,-150,70,300,150,16,pt('FFE0DC')),text(c,'$ $ $',0,176,96,RD)))
    label(c,'MORE LETTERS',800,120,t-.2 if T<b else -1,74);label(c,'NOW THEY WANT MONEY',800,120,T-b-.1 if T<d else -1,70,bg=YE);label(c,'FOR HELP THAT WAS “FREE”',800,120,T-d,68)
@shot(v(16)-.2)
def money(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    b=v(17)-.1;d=wd(17,'more than')-.1;dots(c,'2B3A66','33447A',t);X=lerp(820,480,sm((T-b+.3)/.6));panel(c,X,560,560,620,back(t/.35));t>.25 and (silh(c,X,800,1.25,'4A4468',False,False),label(c,'GEORG INGENBLEEK',X,820,T-wd(16,'Georg'),54,bg=YE))
    if T>b:
        for i in range(48):
            q=(T-b-.05*i)/.3
            if q>0:x=1000+(i%6)*150+(i//6%2)*24;y=900-26*(i//6);G(c,x,lerp(y-300,y,sm(q)),1.);rr(c,-66,-24,136,28,4,pt(NV,.22));rr(c,-70,-28,136,28,4,pt(('8FBF8A','9CCB96')[i%2]));rect(c,-10,-28,18,28,'F3E3C8');c.restore()
    T>d and (rr(c,870,330,1000,210,40,pt('14204A')),text(c,'MORE THAN $13 MILLION',1370,468,98*min(1,back((T-d)/.35)),YE));label(c,'ONE OF THE MEN BEHIND IT',800,120,t-.4 if T<b else -1,66);label(c,'ACCORDING TO U.S. OFFICIALS',800,120,T-b,62)
@shot(v(18)-.2)
def away(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    b=wd(18,'but he')-.1;d=wd(18,'so nobody')-.1;court(c,t);judge(c,t);desk_(c,250,800,800,'8A5432',1100);rr(c,440,560,170,240,20,pt('5B3626'));rr(c,460,582,130,150,12,pt('8A3A44'));q=T-b;c.drawPath(ell(525,680,190,200),ln_('FFFFFF',8,(26,20),sm((q-.1)/.4)));label(c,'EMPTY',525,430,q-.3,62,bg=YE);cal(c,960,640,.9,'2020','YEAR',back((t-.3)/.35));label(c,'CHARGED',800,120,T-wd(18,'charged') if T<b else -1,80,bg=YE);label(c,'BUT HE ISN’T IN THE UNITED STATES',800,120,q if T<d else -1,60);label(c,'SO THERE’S NO TRIAL YET',800,120,T-d,70)
def italy(c,t):
    """a small town in the north of Italy: doors of 2.1 m at the scale of the people in front (s = .95)"""
    sky(c,[(0,'7EC3EA'),(300,'B9E0F0'),(620,'F6EBD2')]);clouds(c,t,10,120,n=4);[peak(c,x,760,w,h,'8E93B0',.45,q,.8) for x,w,h,q in((700,900,520,21),(1240,800,440,22))];wavy(c,720,'5E8A6A',16,.004,.5)
    for i,(x,w,h,k) in enumerate(((-140,600,860,'E8B06A'),(460,330,560,'D98A6A'),(1180,340,600,'E8C27A'),(1520,560,840,'DDA07A'))):
        rect(c,x,880-h,w,h,k);c.drawPath(poly([(x-20,880-h),(x+w+20,880-h),(x+w-24,880-h-50),(x+24,880-h-50)]),pt('A8503E'));n=2 if w>400 else 1
        for a in range(n):
            q=x+(a+.5)*w/n;[(rr(c,q-46,880-h+70+j*270,92,150,5,pt('5E7A8A')),rect(c,q-78,880-h+70+j*270,28,150,'4C7A5E'),rect(c,q+50,880-h+70+j*270,28,150,'4C7A5E')) for j in range(1 if h<700 else 2) if 880-h+70+j*270<400];rect(c,q-104,436,208,10,dk(k,.14));(rect(c,q-90,560,180,320,dk(k,.45)),c.drawPath(ell(q,562,90,78),pt(dk(k,.45))))
    rect(c,-20,878,1960,300,'CDBBA0');[c.drawLine(i*160-60,1090,i*160+80,880,ln('BBA88C',5)) for i in range(14)]
GEO=cl('7A7E92','3A3E52','C9C4BC','F0BFA0');CAR=cl('26365A','1F2A44','2B1D2E','D9A583',hk='police',hat='26365A',band='B03A3A')
@shot(v(19)-.2)
def italytown(c,t,T):
    b=wd(19,'police')-.1;B=b-T+t;italy(c,t);pp(c,'g1',t,1560,980,.98,GEO,-1,w=(0,430,.1,B+1.4),curious=(0.,(B+1.2,.4,.6)),fear=(0.,(B+1.6,.35,.7)),lean=(.05,(B+1.6,.35,-.08)),arm=((40,-20),(B+1.8,.4,(60,-140))));pp(c,'g2',t,-120,985,1.,CAR,1,w=(0,800,B-.3,B+1.6),focus=.8,arm=((40,-20),(B+1.7,.4,(88,-100))));pp(c,'g3',t,-330,1000,1.,dict(CAR,skin='8A5636'),1,w=(0,790,B-.2,B+1.8),focus=.8);cal(c,1050,230,.7,'2024','YEAR',back((t-.1)/.35)) if 0 else None;label(c,'2024: FOUR YEARS LATER',800,120,t-.1 if T<wd(19,'in the north') else -1,66);label(c,'THE NORTH OF ITALY',800,120,T-wd(19,'in the north'),72,bg=YE);recon(c,t-.6)
@shot(v(20)-.2)
def flown(c,t,T):
    b=wd(20,'and he')-.1;d=v(21)-.1;e=wd(21,'he got')-.1
    if T<b:
        m=Mp(-34,43,15.);atlantic(c,m);A,B=m(11,46),m(-74,41);P_=[A,(960,250),B];q=spline(np.array(P_,float),60);u=sm((t-.1)/1.9);dashp(c,P_,u,YE);i=int(u*58);e_=q[i+1]-q[i];tplane(c,*q[i],1.2,math.degrees(math.atan2(e_[1],e_[0])));city(c,m,11,46,'ITALY',9.,-20,70);city(c,m,-74,41,'UNITED STATES',t-.6,-70,70);label(c,'BACK FOR HIS TRIAL',800,110,t-.2,70,bg=YE)
    else:
        court(c,t);judge(c,t);u=T-b;gavel(c,1240,516,T-e-.4,1.);pp(c,'gc',u,520,1050,1.45,GEO,1,sad=(0.,(e-b,.5,1.)),head=(.05,(e-b,.6,.28)));desk_(c,300,820,850,'8A5432',1100);label(c,'HE PLEADED GUILTY',800,120,u if T<d else -1,72);label(c,'2026',800,120,T-d if T<e else -1,84);label(c,'ALMOST SIX YEARS IN PRISON',800,120,T-e-.2,66,bg=YE)
@shot(v(22)-.2)
def nofuture(c,t,T):
    b=wd(22,"he didn't")-.1;B=b-T+t;room(c,t,'4A3A7A','443472','2A2046',880,150);table(c,820,1180,800,1050,'7A4A2E');ball(c,1000,790,.42,t);u=sm((T-b)/.4);k=back((t-.3)/.35);board(c,1480,500,620,560,k)
    if k>.8:
        c.save();c.clipRect(skia.Rect.MakeXYWH(1184,234,592,532));c.drawPaint(pt('5A3E9A'));[c.drawPath(ell(1300+130*i+30*sin(t+i),420+60*(i%2)+30*cos(t*.8+i*2),150,70),pt('B79AF0',.35)) for i in range(4)];u<1 and [spk(c,1300+110*i,400+90*(i%2)+8*sin(t*2+i),46*(1-u),YE) for i in range(4)];u>0 and bars(c,1240,250,480,500*u,1.);c.restore();c.save();c.restore()
    ex(c,('nf',1),t,560,g=1050,s=1.5,pose=P(curious=(1.,(B,.3,0.)),smile=(.3,(B+.4,.4,1.)),lean=(.16,(B,.4,.0)),head=(.12,(B+.3,.4,-.04)),arm=((84,-80),(B+.3,.4,(60,-140))),gaze=(1,.3),bl=(1.2,3.8)));label(c,'SEEING THE FUTURE...',800,120,t-.3 if T<b else -1,72);label(c,'...BUT NOT THIS',800,120,T-b,76,bg=YE)
# ================================================================ 9 the bargain
card(ve(22)+.95,9)
SELL=cl('4A4A5E','2A2A3A','3A3A4A','E0B08E',hk='bowler',hat='23233A')
def cigars(c,t):
    """the shop: shelves on the wall, then the people, then the counter in front of the seller"""
    room(c,t,'8E4A3E','84433A','5B3A2A',850,150);shelf(c,80,360,620,lambda c,x,y,i:(rr(c,x-44,y-46,88,46,5,pt(('C9973E','E8C27A','A8503E','6E8A5A')[i%4])),rr(c,x-26,y-34,52,20,4,pt('FFF3DA'))),6);shelf(c,80,500,620,lambda c,x,y,i:[rr(c,x-30+q*14,y-44,9,44,4,pt('6B4226')) for q in range(5)],6)
    window_(c,1230,220,380,380,lambda c:(sky(c,[(0,'BFD8E0'),(400,'EFE3C8')]),[rect(c,1230+i*130,330-(i%2)*50,120,300,('B5785A','C99A72')[i%2]) for i in range(3)]),'4A2E22')
@shot(v(23)-.2)
def offer(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    n=v(24)-.1;a=v(25)-.1;b=wd(25,'for only')-.1;A,B=a-T+t,b-T+t;cigars(c,t);pp(c,'hz',t,430,1050,1.5,HERZ,curious=(0.,(A-1.5,.4,.8),(B,.4,0.)),joy=(0.,(B,.5,1.)),lean=(.03,(A-1.,.6,.1)),arm=((50,-40),(A,.4,(76,-70))),arm2=((40,-30),(B+.3,.4,(70,-140))),gaze=(1,.3));O=wd(24,'and somebody')-.3-T+t;pp(c,'sl',t,2080,1050,1.5,SELL,-1,w=(0,600,O-1.2,O+.6),smile=.8,arm=((40,-20),(O+.7,.4,(88,-70))));desk_(c,560,1050,870,'6E3E28')
    [stsheet(c,800+34*i,862-3*i,1.5,flat=True,r=0) for i in range(int(min(4,max(0,(t-O-.9)*4)))) ]
    k=back((T-a)/.35);board(c,1600,420,540,360,k);k>.8 and [wst(c,1420+90*i,390,.22) for i in range(5)];k>.8 and tagp(c,1610,520,'WORTH $115',1.,'FFFFFF',56);k=back((T-b)/.35);tagp(c,1610,700,'ONLY $100',k,YE)
    label(c,'1897',800,120,t-.1 if T<n else -1,90,bg=YE);label(c,'NATHAN HERZOG SELLS CIGARS',800,120,T-n if T<wd(24,'and some') else -1,62);label(c,'A DEAL ON STAMPS',800,120,T-wd(24,'and some'),70)
@shot(v(26)-.2)
def pays(c,t,T):
    b=wd(26,'so he')-.1;B=b-T+t;cigars(c,t);pp(c,'pz',t,430,1050,1.5,HERZ,joy=.8,arm=((60,-60),(B,.35,(92,-74)),(B+1.,.4,(60,-60))),gaze=(1,.2),smile=1.);pp(c,'ps',t,1180,1050,1.5,SELL,-1,smile=1.,arm=((60,-40),(B+.3,.4,(92,-74)),(B+1.1,.4,(50,-60))));desk_(c,560,1050,870,'6E3E28');[stsheet(c,700+30*i,862-3*i,1.5,flat=True) for i in range(4)];u=sm((T-b-.2)/.5);[note(c,lerp(580,930,u)+7*i,858-3*i,1.5,-4+3*i,True) for i in range(5)] if T>b+.1 else None
    label(c,'+ $15',960,340,T-wd(26,'fifteen'),130,bg='BDF0C8');label(c,'$15 FOR NOTHING?',800,120,t-.2 if T<b else -1,70);label(c,'HE BUYS THEM',800,120,T-b,74,bg=YE)
@shot(v(27)-.2)
def compare(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    b=v(28)-.1;d=wd(28,'worthless')-.1;B=b-T+t;cigars(c,t);board(c,1200,540,1100,700,1.,tag='');label(c,'ILLUSTRATIVE COMPARISON · NOT THE ORIGINAL STAMPS',1200,900,9,40)
    wst(c,930,520,.98,k=back((t-.05)/.3),r=-3);wst(c,1470,520,.98,'C23E58',3,fake=1.,k=back((t-.05)/.3));label(c,'REAL',930,790,t-.3,60,bg='BDF0C8');stamp(c,'FAKE',1470,772,T-wd(27,'fake'),84);pp(c,'cz',t,330,1050,1.5,HERZ,awe=(0.,(.7,.3,1.),(B+.4,.4,0.)),sad=(0.,(B+.4,.5,1.)),head=(0.,(B+.4,.5,.24)),lean=(0.,(B+.4,.5,.08)),arm=((60,-80),(.7,.3,(60,-150)),(B+.6,.5,(36,-20))));label(c,'THE STAMPS ARE FAKE',800,120,T-wd(27,'fake') if T<b else -1,72,bg=YE);label(c,'$100 FOR WORTHLESS PAPER',800,120,T-b-.1,66)
@shot(v(29)-.2)
def whoprints(c,t,T):
    cigars(c,t);pp(c,'wz',t,430,1050,1.5,HERZ,sad=.8,arm=((40,-20),(.4,.4,(92,-74)),(1.8,.4,(50,-40))));desk_(c,560,1050,870,'6E3E28');[stsheet(c,780+30*i,862-3*i,1.5,flat=True) for i in range(4)];pp(c,'wi',t,1950,1050,1.5,INS12,-1,w=(0,470,-.4,1.3),focus=1.,lean=(.04,(1.5,.4,.16)),head=(0.,(1.5,.4,.14)),arm=((40,-20),(1.5,.4,(76,-50))));label(c,'WHO’S PRINTING THEM?',800,120,T-wd(29,'who'),74,bg=YE)
@shot(v(30)-.2)
def border(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    b=wd(30,'to a company')-.1;m=Mp(-80.2,43.,58,960,560);usmap(c,m,'E9D6A4','4FA3C7','CFE0B4');A,B=m(-75.4,41.4),m(-79.87,43.25);P_=[A,m(-76.6,42.8),m(-78.6,42.75),B];q=[m(-83.1,42.1),m(-81.2,42.0),m(-78.95,42.9),m(-79.05,43.35),m(-76.6,43.9),m(-75,45),m(-71.5,45.1)];c.drawPath(poly(q,False),ln_('FFFFFF',9,(34,18)));u=sm((t-.2)/2.6);dashp(c,P_,u,RD,14);label(c,'UNITED STATES',m(-77.6,41.6)[0],m(-77.6,41.2)[1],9.,54);label(c,'CANADA',m(-80.6,45.2)[0],m(-80.6,44.9)[1],9.,60);T>b and pulse(c,*B,T-b);pin(c,*B,(T-b)/.35);label(c,'HAMILTON',B[0]-10,B[1]+60,T-b-.1,60,bg=YE);label(c,'THE TRAIL CROSSES THE BORDER',800,110,T-wd(30,'over'),62)
@shot(v(31)-.2)
def gone(c,t,T):
    b=wd(31,'and the company')-.1;c.drawPaint(pt('8FA3B5'));[rect(c,(i%14)*146-(i//14%2)*73-20,(i//14)*62,138,54,'A0B2C2') for i in range(14*15)];rect(c,-20,900,1960,200,'6E7A86');door(c,1400,902,1.4,'4E3A34','FFE3A0' if T<b else '3A4256');k=T-b
    if k<0 or k<1.:plate(c,'STAMP COMPANY',1400,190+(0 if k<0 else 700*k*k),9,58,r=0 if k<0 else 60*k)
    [pp(c,'gn%d'%i,t,x,1010+0*i,1.4,q,-1,w=(0,1700,.0,4.6),sad=.8 if i%2 else 0.,head=.22 if i%2 else 0.) for i,(x,q) in enumerate(((960,INS12),(1190,cl('5E5A72','3A3648','3A3A4A','E0B08E')),(1420,cl('7A5A5E','3A3648','6B4A34','F0BFA0')),(1660,COP)))];label(c,'THE LEADERS: ARRESTED',760,120,t-.2 if T<b else -1,72,bg=YE);label(c,'THE COMPANY: CLOSED DOWN',760,120,T-b,66,bg=YE);T>b+1. and label(c,'CLOSED',1400,560,T-b-1.,60)
@shot(v(32)-.2)
def thumb_(c,t,T):
    dots(c,'2F7F8A','388A95',t);b=wd(32,'the size')-.1;z=lerp(1.5,1.,sm((T-b)/.8));cam_(c,z,960,520);q=6*sin(t*1.4);G(c,960,1130+q,1.5);fill(c,smooth([(-150,40),(-160,-160),(-150,-330),(-110,-450),(0,-500),(110,-450),(150,-330),(160,-160),(150,40)],90),'F0BFA0',18,.16);fill(c,smooth([(-86,-330),(-80,-430),(0,-470),(80,-430),(86,-330),(0,-300)],60),'FBDCC8',8,.1);[c.drawPath(poly(spline([(-90,y),(0,y+16),(90,y)],14),False),ln('D9A088',6)) for y in(-180,-150)];c.restore();wst(c,960,555+q,.86,r=2);c.resetMatrix();label(c,'ILLUSTRATION · NOT AN ORIGINAL STAMP',960,1000,9,44);label(c,'ALL THAT WORK...',800,120,t-.2 if T<b else -1,72);label(c,'...FOR THIS',800,120,T-b,76,bg=YE)
