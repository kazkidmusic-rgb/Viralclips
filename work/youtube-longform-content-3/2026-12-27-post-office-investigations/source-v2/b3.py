from y import *
from b1 import judge,house,spk,tagp
import ending
def field(c,t):
    sky(c,[(0,'8FB8D8'),(300,'DCE4DA'),(560,'F6E3B8')]);clouds(c,t,8,130,n=3);wavy(c,620,'8DAA6A',18,.003,.6);wavy(c,720,'7F9E5C',14,.005,1.4);rect(c,-20,860,1960,300,'93AE66');[c.drawLine(i*150-40,1090,i*150-10,1020,ln('7E9A54',6)) for i in range(14)]
def heldtrain(c,t,x=0,op=0.,smoke_=.6):
    rails(c,860);[rcar(c,x+390-690*i+0,858,1.,0.,('5E3A3E','4E3A4E')[i%2]) for i in range(0,2)];steamer(c,x+1120,858,1.02,0.,t,smoke_=smoke_);op>0 and rr(c,x+350,640,84,166,4,pt('241A26'))
# ================================================================ 3 Rondout
card(ve(103)+1.05,3)
@shot(v(104)-.2)
def rondout(c,t,T):
    a=v(105)-.1;b=wd(105,'a mail train')-.1;d=v(106)-.1;field(c,t);rails(c,860);x=lerp(-1500,0,1-(1-min(1,t/(b-v(104)+1.)))**2);[rcar(c,x+390-690*i,858,1.,x,('5E3A3E','4E3A4E')[i%2]) for i in range(2)];steamer(c,x+1120,858,1.02,x,t,smoke_=.9 if t<5 else .4)
    if T>b+.6:[rr(c,60+i*690-300+260,640,84,166,4,pt('241A26')) for i in (0,1) if 0];rr(c,346,650,88,158,4,pt('241A26'));[env(c,430+i*105,960+(i%3)*34,.34,-14+9*i,back((T-b-.7-.1*i)/.3)) for i in range(7)];sack(c,260,1000,.7,flat_=1.)
    label(c,'JUNE 1924',800,120,t-.2 if T<a else -1,84,bg=YE);label(c,'NEAR RONDOUT, ILLINOIS',800,120,T-a if T<b+.7 else -1,68);label(c,'A MAIL TRAIN: ROBBED',800,120,T-b-.8 if T<d else -1,72,bg=YE);label(c,'ONE OF THE BIGGEST EVER',800,120,T-d,70);recon(c,t-1.)
def bureau(c,t):
    room(c,t,'A8A07E','9F9774','5E4636',830,150);rr(c,1180,190,560,430,8,pt('7A5A3E'));rr(c,1200,210,520,390,4,pt('C9A46E'));shelf(c,90,330,520,lambda c,x,y,i:rr(c,x-34,y-86,68,86,4,pt(('8A6A4A','6E7A5A','8A4A3E')[i%3])),7)
@shot(v(107)-.2)
def fahy(c,t,T):
    b=v(108)-.1;d=wd(108,'because')-.1;bureau(c,t);who(c,'fa',t,900,1070,1.75,FAHY,1,smile=.6,joy=(0.,(b-T+t+.4,.5,.5)),arm=((40,-20),(.6,.5,(70,-60)),(2.6,.5,(40,-20))));[who(c,'fb%d'%i,t,x,1070,1.5,q,f,awe=(0.,(b-T+t+.2*i,.4,.6)),smile=.5,arm=((40,-20),(b-T+t+.3+.2*i,.4,(70,-140)))) for i,(x,q,f) in enumerate(((300,C24,1),(560,C24b,1),(1640,dict(C24,jac='6A4A5A',jac2='563C49'),-1)))];label(c,'INSPECTOR WILLIAM FAHY',800,120,T-wd(107,'William')+.3 if T<b else -1,68,bg=YE);T>d and [(rr(c,1235+i*165,250,140,190,4,pt('FFF8E6')),scrib(c,1250+i*165,290,105,9.,i),scrib(c,1250+i*165,330,90,9.,i+4),stamp_(c,1305+i*165,390,T-d-.25*i)) for i in range(3)];label(c,'HE SOLVES MAIL ROBBERIES',800,120,T-d,66)
def stamp_(c,x,y,u):
    if u>0:from b1 import stamp_ok;stamp_ok(c,x,y,u,38)
@shot(v(109)-.2)
def studies(c,t,T):
    b=wd(109,'and he')-.1;B=b-T+t;field(c,t);heldtrain(c,t,0,1.,.15);[env(c,520+i*120,985+(i%2)*40,.34,-14+9*i) for i in range(6)];who(c,'fc',t,330 if 0 else 60,1030,1.45,FAHY,1,w=(0,720,.1,B+.2),focus=1.,head=(.05,(B,.5,.34)),lean=(.05,(B,.5,.3)),crouch=(0.,(B,.5,.7)),arm=((40,-20),(B+.2,.5,(110,-60))),gaze=(1,(.6)));T>b+.6 and lens(c,1000,900,120,lambda c:(c.drawPaint(pt('93AE66')),env(c,1000,900,.95,-8),foots(c,[(860,960),(1140,850)],9,'6E8A48',1.6)),sm((T-b-.6)/.3),NV,True);label(c,'HE STUDIES THE EVIDENCE',800,120,T-b,68)
@shot(v(110)-.2)
def notice(c,t,T):
    b=v(111)-.1;d=wd(111,"he'd started")-.1;B=d-T+t;bureau(c,t);who(c,'fd',t,1400,1070,1.75,FAHY,-1,smile=(.2,(B,.4,.8)),arm=((40,-20),(B,.4,(84,-124)),(B+2.,.4,(70,-60)),(B+3.,.4,(88,-120))));[who(c,'fe%d'%i,t,x,1080,1.6,q,1,curious=(0.,(.6+.3*i,.4,1.)),head=(0.,(1.+.4*i,.4,.1)),lean=(0.,(1.+.4*i,.4,.1)),arm=((40,-20),(1.2+.4*i,.4,(60,-150)))) for i,(x,q) in enumerate(((300,C24),(580,C24b)))]
    if T>d:
        for i,(x,y) in enumerate(((1130,870),(1220,760),(1090,700),(1650,860),(1700,740),(1610,650))):bill(c,x,y+10*sin(t*2+i),.75,-12+7*i,back((T-d-.22*i)/.3))
    label(c,'HIS COLLEAGUES NOTICE',800,120,t-.4 if T<b else -1,68);label(c,'BEFORE THE ROBBERY...',800,120,T-b if T<d else -1,68);label(c,'...A LOT MORE SPENDING',800,120,T-d,70,bg=YE)
@shot(v(112)-.2)
def points(c,t,T):
    b=wd(112,'and it was')-.1;B=b-T+t;dots(c,'5B3A3A','654242',t);k=T-b;P0=[(330,380),(300,620),(420,850)];[sheet(c,x,y,.36,back((t-.15*i)/.3),-6+6*i) for i,(x,y) in enumerate(P0)];u=sm((t-.6)/(2.2));[dashp(c,[(x+110,y),(800,(y+600)/2),(1180,600)],u,YE,12) for x,y in P0];x=who(c,'ff',t,1430,1070,1.8,FAHY,-1,focus=(1.,(B,.3,0.)),fear=(0.,(B,.3,1.)),lean=(.12,(B,.3,-.14)),arm=((90,-70),(B,.3,(60,-150))));T<b and c.drawPaint(pt('5B3A3A',0));k>0 and [spk(c,1420+130*cos(a),500+130*sin(a),34*back(k/.3)*(1-sm((k-.8)/.5)),YE) for a in np.linspace(pi,2*pi,6)];label(c,'ONE DIRECTION',800,120,t-.4 if T<b else -1,72);label(c,'STRAIGHT AT HIM',800,120,T-b,78,bg=YE)
@shot(v(113)-.2)
def fcourt(c,t,T):
    b=v(114)-.1;d=v(115)-.1;D=d-T+t;court(c,t);judge(c,t);gavel(c,1240,516,T-b-.4,1.);who(c,'fg',t,420,1080,1.55,FAHY,1,fear=(.6,(D,.4,0.)),sad=(0.,(D,.4,1.)),head=(-.02,(D+.2,.5,.26)),arm=((60,-80),(.6,.4,(100,-120)),(1.6,.4,(70,-80)),(2.4,.4,(100,-110)),(D,.4,(40,-20))));desk_(c,230,830,850);[who(c,'fh%d'%i,t,x,1090,1.3,q,-1,sad=.2) for i,(x,q) in enumerate(((1110,C24),(1020,C24b))) if 0];label(c,'HE SAYS HIS COLLEAGUES SET HIM UP',800,120,t-.3 if T<b else -1,58);label(c,'THE COURT DOESN’T BELIEVE HIM',800,120,T-b if T<d else -1,60);label(c,'25 YEARS',800,120,T-d,96,bg=YE)
@shot(v(116)-.2)
def irony(c,t,T):
    b=v(117)-.1;B=b-T+t;dots(c,'2B3A66','33447A',t);q=sm((T-b)/.6)
    for i in range(4):
        x=560+270*i;me=i==2;rr(c,x-110,430,220,300,10,pt('F0DDB0'));c.save();c.clipRect(skia.Rect.MakeXYWH(x-95,445,190,250));rect(c,x-95,445,190,250,'D9BE88');silh(c,x,700,.72,'5B4334',False,not(me and T>b),9.);me and q>0 and (c.save(),c.clipRect(skia.Rect.MakeXYWH(x-95,445,190,250*q)),rect(c,x-95,445,190,250,YE),who(c,'fi',t,x-10,1010,1.55,FAHY,1,sad=1.,head=.1),c.restore());c.restore()
    who(c,'fj',t,250,1080,1.6,FAHY,1,focus=(1.,(B,.4,0.)),fear=(0.,(B,.4,.8)),arm=((84,-130),(B,.4,(44,-30))),arm2=(76,-110),head=(0.,(B+.4,.5,.2))) if T<b+.0 else None;T<b and lens(c,470,640,80,lambda c:c.drawPaint(pt('BFE6F5')),1.,NV,True);label(c,'SENT TO FIND THEM',800,120,t-.2 if T<b else -1,72);label(c,'THE COURT SAW HIM AS PART OF THE PLOT',800,120,T-b,64,bg=YE)
# ================================================================ 2 something heavy
card(ve(117)+1.2,2)
@shot(v(118)-.2)
def melcroft(c,t,T):
    b=v(120)-.1;B=b-T+t;snowwood(c,t);usps(c,900,880,1.15,t,snow=1);o=sm((T-b-1.2)/.4);o>0 and rr(c,832,656,136*o,224,4,pt('1E2233'));snowfall(c,t,70,a=.8);who(c,'pa',t,100,1010,1.4,PM79,1,w=(0,560,.2,B+.6),fear=(0.,(B+2.2,.35,1.)),arm=((40,-20),(B+.7,.4,(108,-70)),(B+2.2,.35,(60,-150))),arm2=((30,-10),(B+2.2,.35,(74,-140))));label(c,'MELCROFT, PENNSYLVANIA',800,120,t-.2 if T<v(119)-.1 else -1,68);label(c,'JANUARY 1979',800,120,T-v(119) if T<b else -1,80,bg=YE);label(c,'SOMETHING IS MISSING...',800,120,T-wd(120,'and something'),70)
@shot(v(121)-.35)
def safegone(c,t,T):
    b=v(122)-.1;room(c,t,'C9D6DE','BFCDD6','7E8791',820,140);[[rr(c,90+i*92,190+j*92,80,80,5,pt('8FA3B5')) for i in range(5)] for j in range(4)];rr(c,960,800,460,90,6,pt('6E7680')) if 0 else c.drawPath(ell(1190,905,230,34),pt('5E6670'));safe(c,1190,905,1.7,ghost=.95)
    if T<b:label(c,'THE SAFE!',800,120,t-.2,92,bg=YE)
    else:u=T-b;k=back(u/.35);safe(c,1190,905-0,1.7*max(.01,k));label(c,'1,200 POUNDS',800,110,u-.2,88,bg=YE);label(c,'ABOUT 544 KG',800,240,u-.9,60)
    who(c,'pb',t,440,1060,1.7,PM79,1,fear=1.,arm=(60,-150),arm2=(74,-140),lean=-.05)
@shot(v(123)-.2)
def snowtrail(c,t,T):
    b=v(124)-.1;B=b-T+t;snowwood(c,t);P_=[(150,1040),(620,960),(1000,1010),(1400,860),(1960,760)];q=spline(np.array(P_,float),80);[c.drawPath(poly([(x,y+d*22) for x,y in q],False),ln('C3D3E6',13)) for d in(-1,1)];usps(c,300,800,.62,t,snow=1);T<b and lens(c,lerp(300,1300,sm((t-.6)/2.6)),lerp(1000,900,sm((t-.6)/2.6)),130,lambda c:(c.drawPaint(pt('EEF4FB')),[c.drawPath(poly([(x,y+d*30) for x,y in q],False),ln('A9BCD6',22)) for d in(-1,1)]),1.,NV,True);[who(c,'pc%d'%i,t,x,1040+20*i,1.3,z,1,w=(0,1000,B,B+4.8),focus=.8,arm=((40,-20),(B+.4,.4,(108,-110))) if i==0 else (40,-20),head=.12) for i,(x,z) in enumerate(((-80,IN79),(-280,IN79b)))];snowfall(c,t,50,a=.7);label(c,'THE SNOW HOLDS CLUES',800,120,T-wd(123,'and the')+.1 if T<b else -1,70);label(c,'FOLLOW THE TRAIL',800,120,T-b,72,bg=YE)
def lakev(c,t):
    snowwood(c,t);c.drawPath(ell(1260,850,900,170),pt('A9CFE2'));c.drawPath(ell(1260,846,880,156),pt('CFE8F3'));[c.drawPath(poly(spline([(800+i*190,770+(i%3)*40),(880+i*190,790+(i%2)*30),(930+i*190,776+(i%3)*36)],12),False),ln('A9CFE2',5)) for i in range(6)]
@shot(v(125)-1.5)
def lake(c,t,T):
    a=v(125)-.1;b=v(126)-.1;d=v(127)-.1;e=v(128)-.1;A=a-T+t;E=e-T+t;z=lerp(1.5,1.,sm((T-b+.2)/1.6));cam_(c,z,lerp(500,960,sm((T-b+.2)/1.6)),lerp(800,540,sm((T-b+.2)/1.6)),);lakev(c,t);P_=[(-60,1040),(160,1010),(360,960)];q=spline(np.array(P_,float),40);[c.drawPath(poly([(x,y+k*18) for x,y in q],False),ln('BCCDE2',12)) for k in(-1,1)];[who(c,'pd%d'%i,t,x,1030+16*i,1.3,z_,1,w=(-300,0,.0,A),curious=(0.,(A,.4,.9),(E+1.3,.4,.2)),sad=(0.,(E+1.3,.5,.6)),head=(0.,(E,.4,-.04),(E+1.4,.4,.16)),arm=((40,-20),(E+.1,.4,(64,-158)),(E+2.,.4,(40,-20)))) for i,(x,z_) in enumerate(((330,IN79),(140,IN79b)))];snowfall(c,t,40,a=.7);c.resetMatrix();label(c,'THE TRAIL ENDS',800,120,T-a if T<b else -1,72);label(c,'A LAKE',800,120,T-b if T<d else -1,84);label(c,'FROZEN',800,120,T-d if T<e else -1,84);label(c,'NO SAFE ON IT',800,120,T-e,76,bg=YE)
@shot(v(129)-.2)
def below(c,t,T):
    b=v(130)-.1;d=v(131)-.1
    if T<b:B=b-T+t;dots(c,'3A4A7E','43548C',t);panel(c,960,600,1000,620,back(t/.3));k=min(1,back(t/.3));rr(c,640,420,640,360,10,pt('CFE8F3'));c.drawPath(ell(960,600,230,110),pt('8FC4DC'));question(c,960,680,180,(t-1.)/.35) if T<b-.5 else cross_(c,960,600,46,(T-b+.5)/.3);hand(c,lerp(1700,1230,sm((t-1.1)/.7)),720,.8,-1,'E9B592',cuff='6A5A7A');label(c,'SOMEONE IS ARRESTED, AND HELPS',800,120,t-.3,60)
    else:
        u=sm((T-b)/1.5);cam_(c,1.,960,540+0,960,lerp(1080,540,u));under_ice(c,t);safe(c,1100,1010,1.25);c.drawPath(ell(1100,1010,190,20),pt('1A2430'));c.resetMatrix();label(c,'YES.',800,120,T-b if T<d else -1,90);label(c,'IT’S DOWN THERE',800,120,T-d,80,bg=YE)
@shot(v(132)-.2)
def team(c,t,T):
    b=v(133)-.1;d=v(134)-.1;e=wd(134,'and it')-.1
    if T<d:lakev(c,t);X=b-T+t;[who(c,'pe%d'%i,t,x,1040,1.3,z,1,curious=.6,head=.1) for i,(x,z) in enumerate(((180,IN79),(380,IN79b)))] if T<b else None;x=lerp(-420,620,sm((T-b)/1.4));T>b and van(c,x,1000,1.6);[who(c,'pf%d'%i,t,-300,1040+14*i,1.3,cl('23283A','23283A','23283A',s_,hk='knit',hat='23283A',band='FFCD40'),1,w=(0,1200+230*i,X+.3,X+3.1),focus=.7) for i,s_ in enumerate(('E9B592','8A5636'))] if T>b else None;label(c,'SOMEBODY HAS TO GET IT',800,120,t-.1 if T<b else -1,68);label(c,'A SPECIAL UNDERWATER TEAM',800,120,T-b,66,bg=YE)
    else:
        u=T-d;w=lerp(60,420,sm(u/2.4));under_ice(c,t,300,(900,w));safe(c,1330,1010,1.15);diver(c,lerp(820,1040,sm(u/3.6)),lerp(430,850,sm((u-.6)/3.)),.95,t);[drop(c,900+(i-2)*w*.2,270-60*abs(sin(t*4+i)),9,'BFEFFF',.9) for i in range(5)];k=T-e;[cal(c,250+i*200,560,.62,'WEEK '+str(i+1),'',back((k-.35*i)/.3)) for i in range(0)] if 0 else None;label(c,'THROUGH THE ICE',800,110,u if T<e else -1,70);label(c,'IT TOOK WEEKS',800,110,k,80,bg=YE)
@shot(v(135)-1.6)
def upit(c,t,T):
    a=v(135)-.1;b=v(136)-.1;A=a-T+t;lakev(c,t);c.drawPath(ell(1150,860,260,60),pt('2A6A8A'));u=sm((T-a+.5)/1.5);c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,1920,868));safe(c,1150,lerp(1270,868,u),1.35,4*sin(t*1.6)*(u),wet=u,t=t);c.restore();yy=lerp(1270,868,u)-378;c.drawLine(1150,-20,1150,yy,ln('4A4258',9));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(860,800,1440,922),0,180),ln('BFEFFF',9));[who(c,'pg%d'%i,t,x,1040,1.35,z,f,joy=(0.,(A+.6,.4,1.)),relief=(0.,(A+2.,.4,.6)),arm=((50,-50),(A+.6,.4,(60,-190))) if i!=1 else ((50,-50),(A+.8,.4,(90,-130)))) for i,(x,z,f) in enumerate(((330,IN79,1),(580,IN79b,1),(1650,PM79,-1)))];label(c,'AND THERE IT WAS',800,120,T-a if T<b else -1,74);label(c,'ONE POST OFFICE SAFE',800,120,T-b,74,bg=YE)
# ================================================================ 1 the coffin
card(ve(136)+1.35,1)
def car1(c,t,x=1040,lid=0.,cut=0.,inner=None,dk_=.5,extra=True,a=.10,r=560):
    mailcar(c,t);[parcel(c,*q) for q in((700,810,150,110),(1330,812,170,130,'B5835A'),(1800,960,190,150))] if extra else None;coffin(c,x,960,1.,lid,cut,inner=inner);extra and (sack(c,240,950,1.1),sack(c,420,980,1.,'C9B48A'));px,py=lamp(c,t,a=a);dk_ and dim(c,dk_,px+40,700,r)
@shot(v(137)-.2)
def again(c,t,T):
    b=wd(138,'and the coffin')-.1;z=lerp(1.,1.5,sm((T-b+.2)/1.8));cam_(c,z,lerp(960,1010,z-1),lerp(540,720,sm((T-b+.2)/1.8)));car1(c,t);c.resetMatrix();label(c,'JULY 1950',800,120,t-.1 if T<b else -1,84,bg=YE);recon(c,t-.7)
def cloth(c,x,y,s,h,k=0,r=0.):
    G(c,x,y,s,r)
    if k==0:fill(c,smooth([(-60,-70),(-20,-80),(0,-66),(20,-80),(60,-70),(110,-20),(80,6),(58,-16),(58,80),(-58,80),(-58,-16),(-80,6),(-110,-20)],90),h,8,.18)
    elif k==1:fill(c,poly([(-54,-80),(54,-80),(66,90),(14,90),(0,-20),(-14,90),(-66,90)]),h,8,.18)
    else:fill(c,smooth([(-70,10),(-60,-40),(0,-70),(60,-40),(70,10)],50),h,6,.18);rr(c,-78,0,156,34,12,pt(lt(h,.4)));c.drawCircle(0,-72,18,pt(lt(h,.4)))
    c.restore()
@shot(v(139)-.2)
def clothes(c,t,T):
    b=v(140)-.1;d=wd(140,'and the')-.1;D=d-T+t
    if T<b:dots(c,'2F7F8A','388A95',t);[cloth(c,x,y,2.,h,k,r) if (t-.1-.12*i)>0 else None for i,(x,y,h,k,r) in enumerate(((430,560,'E0703A',0,-8),(960,600,'3A5E9A',1,4),(1450,560,'C8344A',2,6)))];label(c,'IT STARTED WITH CLOTHES',800,120,t-.1,70)
    else:
        sky(c,[(0,'6E8FC0'),(300,'BFD0E4'),(560,'F3E3D8')]);[peak(c,x,720,w,h,'6E86AE',.6,q,1.) for x,w,h,q in((300,900,430,3),(1050,1000,500,4),(1720,900,420,5))];wavy(c,740,'F2F7FC',12,.004,1.);G(c,1480,870,1.5);rect(c,-170,-190,340,190,'8A5E3C');[c.drawLine(-170,-30-32*i,170,-30-32*i,ln('6E482E',5)) for i in range(5)];c.drawPath(poly([(-220,-180),(220,-180),(0,-320)]),pt('F6FAFF'));rr(c,-34,-126,68,126,4,pt('5B3A2A'));rr(c,70,-140,64,56,4,pt('FFE3A0'));c.restore();[who(c,'ak%d'%i,t,x,1040,1.4,q,-1,curious=(1.,(D,.4,0.)),sad=(0.,(D+.2,.5,1.)),head=(-.02,(D+.2,.5,.2)),arm=((60,-155),(D+.2,.5,(36,-20)))) for i,(x,q) in enumerate(((760,cl('C2563E','3A4668','2B1D2E','C98F68',hk='knit',hat='3E8FC9',band='FFFFFF')),(1000,cl('3E7A5A','3A3648','4A3226','E9B592',hk='knit',hat='E8A23E',band='FFFFFF'))))];snowfall(c,t,40,a=.7);c.drawRect(skia.Rect.MakeXYWH(300,850,190,150),ln_('4A5E8A',9,(24,18),sm((T-d)/.3)));label(c,'ALASKA',800,120,T-b if T<d else -1,84);label(c,'THE PACKAGES NEVER CAME',800,120,T-d,68,bg=YE)
LINE=[(-87.6,41.9),(-90.2,43.8),(-93.1,44.95),(-100.8,46.8),(-108.5,46.5),(-117.4,47.7),(-122.3,47.6)]
def rmap(c):
    m=Mp(-105.5,46.5,41,960,600);usmap(c,m);P_=[m(*q) for q in LINE];q=spline(np.array(P_,float),160);c.drawPath(poly(q,False),ln('7A5A48',14));[c.drawLine(q[i][0]-0,q[i][1]-13,q[i][0],q[i][1]+13,ln('7A5A48',6)) for i in range(0,160,4)];return m,q
@shot(v(141)-.2)
def complaints(c,t,T):
    b=v(142)-.1;d=wd(142,'and somewhere')-.1;m,q=rmap(c)
    for i,(s,lo,la,x,dx,dy) in enumerate((('SEATTLE',-122.3,47.6,wd(141,'Seattle'),50,-60),('SPOKANE',-117.4,47.7,wd(141,'Spokane'),30,66),('ST. PAUL',-93.1,44.95,wd(141,'Saint'),40,-60),('CHICAGO',-87.6,41.9,wd(142,'Chicago'),-60,66))):
        k=T-x+.15;X,Y=m(lo,la);city(c,m,lo,la,s,k,dx,dy,54,YE if i==3 else 'FFFFFF');i<3 and env(c,X+dx*.6,Y-175-6*sin(t*3+i),.42,6*sin(t*2+i),back((k-.25)/.3)*(1 if T<b+.4 else max(0,1-(T-b-.4)*3)))
    if T>b+.4:
        u=(T-b-.4)/(ve(142)-b-.4);w=min(1,u);i=int(4+w*112);p=q[i];a=1-sm((u-.62)/.12);G(c,p[0],p[1]-6,.24);c.scale(-1,1);rcar(c,-690,0,1.,-w*4000,name='');steamer(c,0,0,1.,-w*4000,t,smoke_=0);c.restore();a>0 and cloth(c,p[0]+90,p[1]-120,.5*a,'E0703A',0);u>.66 and question(c,p[0]+90,p[1]-90,110,(u-.66)/.08)
    label(c,'COMPLAINTS',800,120,t-.1 if T<b else -1,74);label(c,'SOMEWHERE ON THE WAY: GONE',800,120,T-d,64,bg=YE)
@shot(v(143)-.2)
def streich(c,t,T):
    b=v(144)-.1;d=v(145)-.1
    if T<b:
        dots(c,'3A4A7E','43548C',t);who(c,'st',t,520,1070,1.95,STR,1,focus=.6,smile=.4,arm=((40,-20),(1.,.5,(70,-60))));k=T-wd(143,'almost')+.2;label(c,'JOHN STREICH, INSPECTOR',800,120,t-.2,66);k>0 and (rr(c,900,420,780,360,30,pt('FFFFFF')),text(c,'ALMOST',1290,530,80,NV),text(c,str(int(400*sm(k/1.2))),1290,720,210*min(1,back(k/.3)),RD),label(c,'ARRESTS',1290,830,k-.4,64,bg=YE))
    else:
        m,q=rmap(c);k=sm((T-b-.5)/1.2);A,B=int(lerp(4,58,k)),int(lerp(155,104,k));c.drawPath(poly(q[A:B],False),ln(YE,34,.65));c.drawPath(poly(q[A:B],False),ln(RD,14));city(c,m,-87.6,41.9,'CHICAGO',9.,-60,66,54);city(c,m,-122.3,47.6,'SEATTLE',9.,60,-60,54);z=q[(A+B)//2];T>d and (pulse(c,*z,T-d,YE,110),silh(c,z[0],z[1]-40+6*sin(t*2),.7,long=False,t=T-d));label(c,'WHICH PART OF THE LINE?',800,110,T-b if T<d else -1,68);label(c,'SOMEBODY HERE HELPS HIMSELF',800,110,T-d,62,bg=YE);label(c,'OUR OWN SKETCH, NOT THE EXACT STRETCH',600,1010,T-b-.6,40)
@shot(v(146)-.2)
def howto(c,t,T):
    a=v(147)-.1;b=v(148)-.1;d=wd(148,'and nobody')-.1;A=a-T+t;B=b-T+t;mailcar(c,t);sack(c,560,960,1.1);sack(c,760,980,1.,'C9B48A');lamp(c,t)
    if T<b:
        [who(c,'th%d'%i,t,x,1050,1.45,q,f,smile=(.2,(A+1.7,.3,.6)),fear=(0.,(A+.9,.3,.5),(A+1.7,.4,0.)),lean=(.12,(A+.9,.3,-.03)),arm=((84,-40),(A+.9,.3,(36,-20)),(A+1.8,.4,(60,-150) if i==0 else (36,-20))),head=(.18,(A+.9,.3,-.04))) for i,(x,q,f) in enumerate(((360,TH[0],1),(980,TH[1],-1)))];T>a and who(c,'sv',t,1960,1050,1.5,STR,-1,w=(0,440,A+.1,A+1.4),focus=.8);label(c,'HOW DO YOU CATCH THEM?',800,120,t-.1 if T<a else -1,70);label(c,'IF THEY SEE HIM: NOTHING',800,120,T-a-.8,68)
    else:u=T-b;dim(c,.45,1000,640,620);who(c,'sx',u,1080,1060,1.7,STR,1,curious=.8,focus=.4,arm=((40,-20),(.4,.5,(60,-140))),head=(.1,(1.6,.5,-.1),(3.,.5,.1)),gaze=((1,.3),(1.6,.3,(1,-.6)),(3.,.3,(1,.5))));clock(c,430,480,130,8+u*1.1,back(u/.3));label(c,'IN THIS CAR, FOR HOURS',800,120,u if T<d else -1,70);label(c,'AND NOBODY CAN KNOW',800,120,T-d,74,bg=YE)
@shot(v(149)-.2)
def twice(c,t,T):
    b=ve(149);z=lerp(1.,1.9,sm(t/2.6));cam_(c,z,lerp(960,1040,sm(t/2.6)),lerp(540,830,sm(t/2.6)));car1(c,t);c.resetMatrix();label(c,'WHO LOOKS TWICE AT A COFFIN?',800,120,t-.2,64,bg=YE)
def lying(c,t,D=0.,heat=1.):
    """the inspector on his back, only just fitting"""
    br=2.4*sin(t*2.6);sk='F0BFA0';fill(c,tube([(-130,-54),(10,-52+0)],[43+br,38]),STR['jac'],7,.18);fill(c,tube([(10,-50),(130,-52),(226,-40)],[36,27,20]),STR['tro'],7,.18);fill(c,smooth([(224,-24),(228,-84),(250,-88),(256,-24)],24),'5B3A2A',3,.2);c.drawPath(tube([(-120,-80-br),(-60,-96-br),(0,-82-br)],[14,12,11]),pt(dk(STR['jac'],.1)));c.drawCircle(2,-84-br,13,pt(sk));fill(c,ell(-196,-64,38,36),sk,5,.16);c.drawPath(smooth([(-226,-44),(-240,-70),(-226,-98),(-200,-106),(-206,-88),(-214,-66),(-206,-44)],40),pt(STR['hair']));b=max([0]+[1-abs((t%4.6)-q)/.1 for q in(1.2,3.7)]);c.drawPath(ell(-184,-82,max(.8,5*(1-b)),4.4),pt('17152E'));c.drawPath(ell(-176,-100,6,8),pt(dk(sk,.12)));c.drawLine(-166,-74,-160,-66,ln('9A5A48',4));[drop(c,-214+i*17,-92+((t*.55+i*.31)%1)*52,6,'7FD0F0',heat*min(1,4*(1-(t*.55+i*.31)%1))) for i in range(4)]
@shot(v(150)-1.)
def inside_(c,t,T):
    a=v(150)-.1;b=v(151)-.1;d=v(152)-.1;h=[v(153)-.1,v(154)-.1,v(155)-.1];z=lerp(1.5,2.5,sm((T-a+.4)/1.6));cam_(c,z,1040,lerp(820,880,sm((T-a+.4)/1.6)));q=sm((T-a)/.7);car1(c,t,cut=q,inner=lambda c:q>.02 and (c.saveLayerAlpha(None,int(255*q)),lying(c,t,heat=sm((T-d)/1.)),c.restore()),a=.12);c.resetMatrix()
    label(c,'SO HE GOT IN',800,120,T-a if T<b else -1,76,bg=YE);label(c,'HE CAN HARDLY MOVE',800,120,T-b if T<d else -1,70);label(c,'JULY HEAT',800,120,T-d if T<h[0] else -1,76);T>h[0]-.2 and clock(c,330,300,130,10+sum(sm((T-x)/.9) for x in h)+max(0,T-h[2]-1)*.05,back((T-h[0]+.2)/.3));[label(c,s,800,120,T-x if T<y else -1,76,bg=YE) for s,x,y in(('ONE HOUR',h[0],h[1]),('TWO HOURS',h[1],h[2]),('THREE',h[2],999))]
@shot(v(156)-.2)
def time_(c,t,T):
    z=lerp(1.25,1.4,sm(t/5.));cam_(c,z,1020,720);car1(c,t,dk_=.58);c.resetMatrix();label(c,'MORE THAN FOUR HOURS',800,120,t-.1 if T<ve(156)+1. else -1,72)
MEN=lambda c,t,B,O:[who(c,'m%d'%i,t,x0,1040,1.4,TH[i],-1,w=(0,d,.2+.25*i,.2+.25*i+D),smile=(.4,(O,.3,0.)),fear=(0.,(O,.3,1.)),lean=(.03,(B,.5,.2 if i==0 else .06),(O,.3,-.08)),head=(.02,(B,.5,.2 if i==0 else .1),(O,.3,-.1)),arm=((40,-20),(B,.5,(104,-10) if i==0 else (50,-40)),(O,.25,(60,-150)))) for i,(x0,d,D) in enumerate(((1700,807,3.0),(1900,721,3.0),(2100,686,3.)))]
@shot(v(157)-.3)
def comein(c,t,T):
    b=v(158)-.1;o=v(159)+.9;B=b-T+t;O=o-T+t;k=sm((T-v(159)-.05)/3.6);z=lerp(1.,1.12,sm((T-v(159))/3.));cam_(c,z,lerp(960,1000,(z-1)/.12),600);mailcar(c,t);lamp(c,t);coffin(c,1480,900,.95,lid=k,inner=lambda c:c.drawPath(smooth([(-216,-150),(-206,-150-60*k),(-160,-164-66*k),(-120,-150)],30),pt('5B4334')) if k>.35 else None);dim(c,.34,960,700,800);sack(c,440,985,1.15);sack(c,250,960,1.,'C9B48A');T>b+.7 and [env(c,440-40+34*i,800-14*(i%2)-30*sm((T-b-.7)/.5),.32,-10+9*i) for i in range(3)];MEN(c,t,B,O);c.resetMatrix();label(c,'ONE OF THEM OPENS THE MAILBAGS',800,120,T-b if T<ve(158)+.6 else -1,60);label(c,'BEHIND THEM...',800,120,T-v(159) if T<ve(159)+.3 else -1,74,bg=YE)
@shot(v(160)-.35)
def outhe(c,t,T):
    b=v(161)-.1;d=v(162)-.1
    if T<b:
        mailcar(c,t);lamp(c,t);dim(c,.25,1300,600,800);coffin(c,1400,940,1.1,lid=1.);c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,1920,782));u=back(t/.45);who(c,'so',t,1400,lerp(1260,1040,min(1.1,u)),1.55,STR,-1,relief=.6,focus=.6,arm=((60,-60),(.5,.35,(110,-112))),smile=.4);c.restore();coffin_front(c,1400,940,1.1);[who(c,'mf%d'%i,t,300+i*270,1050,1.45,TH[i],1,fear=1.,lean=-.12,head=-.08,arm=(60,-150),arm2=(76,-138)) for i in range(3)];label(c,'INSPECTOR STREICH!',800,120,t-.5,80,bg=YE)
    else:
        X=(0,760,(d-T+t)-.4,(d-T+t)+2.8);mailcar(c,t);lamp(c,t);coffin(c,1480,930,.95,lid=1.);[who(c,'mg%d'%i,t,1360-i*215,1050,1.42,q,-1,w=X,sad=1. if i%2 else 0.,head=.24 if i%2 else 0.,focus=0. if i%2 else .6) for i,q in enumerate((C24b,TH[0],INS12,TH[1],COP,TH[2]))][:0];[who(c,'mg%d'%i,t,1500-i*225,1050,1.42,q,-1,w=X,sad=1. if i%2 else 0.,smile=-.3,head=(.1,(d-T+t-.9,.5,.3)) if i%2 else 0.,focus=0. if i%2 else .8,arm=(30,-34) if i%2 else ((96,-70),(d-T+t-.2,.4,(70,-60))),arm2=(34,-30) if i%2 else (30,-20)) for i,q in enumerate((C24b,TH[0],INS12,TH[1],COP,TH[2]))];label(c,'THE MEN ARE ARRESTED',800,120,T-wd(161,'and the') if T<d else -1,72);label(c,'GUILTY. AND TO PRISON.',800,120,T-d,72,bg=YE)
def coffin_front(c,x,y,s,h='8E5B36',hd='C9973E'):
    G(c,x,y,s);fill(c,poly([(-300,-150),(300,-150),(276,0),(-276,0)]),h,12,.24);[c.drawLine(-290+j*6,-108+j*50,290-j*6,-108+j*50,ln(dk(h,.18),4)) for j in(0,1)];[(c.drawCircle(q,-76,11,pt(dk(hd,.2))),c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(q-34,-96,q+34,-40),0,180),ln(hd,9))) for q in(-190,0,190)];c.restore()
@shot(v(163)-.2)
def smart(c,t,T):
    b=v(164)-.1;dots(c,'2B3A66','33447A',t);G(c,960,640,back(t/.4));rr(c,-520,-330,1040,660,20,pt('4E6A5A'));rr(c,-490,-300,480,600,6,pt('FFF8E6'));rr(c,10,-300,480,600,6,pt('FFF8E6'));[scrib(c,-440,-220+62*i,380,t-.2*i,i+2) for i in range(8)];c.restore();coffin(c,1210,740,.62,lid=.35*sm((T-b)/.8)+.03*sin(t*3)*(T>b),inner=lambda c:T>b+.5 and [c.drawCircle(-40+80*i,-172,13,pt('FFFFFF')) or c.drawCircle(-36+80*i,-172,6,pt(NV)) for i in range(2)]);label(c,'THEY STILL TELL THIS STORY',800,120,t-.2 if T<b else -1,66);label(c,'“SMART CORPSE”',800,120,T-b,92,bg=YE)
# ================================================================ close
IC=[lambda c:ball(c,0,70,.42,1.),lambda c:wst(c,0,0,.36),lambda c:letter(c,0,-4,.2,9.,0,1,4,sig=9.),lambda c:police30(c,0,40,.33,1.),lambda c:letter(c,0,-4,.2,9.,0,1,6,sig=9.,head=True),lambda c:(G(c,0,10,1.),eggp(c),c.restore()),lambda c:bunch(c,0,6,.8),lambda c:steamer(c,0,60,.3,0.,1.,smoke_=0),lambda c:safe(c,0,68,.46),lambda c:coffin(c,0,48,.28)]
def eggp(c):c.drawPath(ell(0,0,84,44),pt('FFFFFF'));[(c.drawPath(ell(q,-4,32,22),pt('F3E3C8')),c.drawPath(ell(q+2,-6,14,11),pt('FFB52E'))) for q in(-28,30)]
@shot(v(165)-.35)
def closing(c,t,T):
    b=v(166)-.1;d=v(167)-.1
    dots(c,'2F7F8A','388A95',t) if T<d else None
    if T<d:
        hi={1:wd(166,'stamp'),5:wd(166,'diner'),8:wd(166,'lake'),9:wd(166,'coffin')}
        for i,f in enumerate(IC):
            k=back((t-.05-.07*i)/.3);x=230+365*(i%5);y=440+370*(i//5);on=i in hi and T>hi[i]-.1
            if k>0:G(c,x,y,k*(1+.12*sm((T-hi[i]+.1)/.25) if on else 1));rr(c,-140,-140,290,290,26,pt(NV,.2));rr(c,-148,-148,290,290,26,pt(YE if on else 'FFFFFF'));c.save();f(c);c.restore();c.drawCircle(-120,-120,40,pt(NV));text(c,str(10-i),-120,-104,46,'FFFFFF');c.restore()
        label(c,'TEN CASES',800,110,t-.1,80,bg=YE)
    else:
        u=T-d;m=wd(167,'from an')-.1;sky(c,[(0,'101A44'),(500,'2C3F78'),(900,'46558E')]);stars(c,t,80);rect(c,-20,900,1960,200,'16224E');P_=[(200,820),(520,500),(900,700),(1280,420),(1700,520)];dashp(c,P_,sm(u/2.6),YE);env(c,200,840+8*sin(t*2),.9,-6+5*sin(t*1.6),back(u/.3));coffin(c,1690,612+7*sin(t*2.2),.42*max(.01,back((u-2.)/.35)));label(c,'A LONG WAY FROM AN ENVELOPE',800,120,u-.4,64)
@shot(v(168)-.2)
def which(c,t,T):
    b=v(169)-.1;B=b-T+t
    if T<b:
        dots(c,'2F7F8A','388A95',t);j=int(t*7)%10
        for i,f in enumerate(IC):x=230+365*(i%5);y=440+370*(i//5);G(c,x,y,1.1 if i==j else 1);rr(c,-148,-148,290,290,26,pt(YE if i==j else 'FFFFFF'));c.save();f(c);c.restore();c.drawCircle(-120,-120,40,pt(NV));text(c,str(10-i),-120,-104,46,'FFFFFF');c.restore()
        label(c,'WHICH ONE WOULD YOU HAVE SOLVED?',800,110,t-.1,60,bg=YE)
    else:mailcar(c,t);lamp(c,t);dim(c,.35,1100,640,700);u=sm((T-b-.3)/1.);coffin(c,1280,970,1.1,lid=.75*u);ex(c,('wc',1),T-b,560,g=1040,s=1.65,pose=P(curious=(1.,(1.6,.4,0.)),fear=(0.,(1.6,.4,.7)),head=(.04,(1.6,.4,.12)),lean=(.02,(.7,.5,.16),(1.7,.4,-.08)),arm=((50,-40),(.6,.5,(96,-90)),(1.7,.4,(60,-150))),gaze=(1,.4)));label(c,'WOULD YOU CLIMB IN?',800,120,T-b-.2,80,bg=YE)
@shot(ending.start(ve(169)+.9+.2+ending.JOIN))
def outro(c,t,T):ending.draw(c,t)
