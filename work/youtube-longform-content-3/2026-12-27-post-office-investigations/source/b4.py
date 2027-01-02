from z import *
from b1 import lying,carstuff
import ending
# ================================================================ 3 Rondout
card(ve(101)+.95,3)
def field(c,t):
    """eye height of the people in front (s = 1.35, feet at 1040) lies at y = 555, so the train stands further away and is smaller"""
    sky(c,[(0,'8FB8D8'),(300,'DCE4DA'),(540,'F6E3B8')]);clouds(c,t,8,110,n=3);wavy(c,540,'8DAA6A',16,.003,.6);wavy(c,590,'7F9E5C',10,.005,1.4);rect(c,-20,640,1960,500,'93AE66');[c.drawLine(i*150-40,1090,i*150-10,1020,ln('7E9A54',6)) for i in range(14)]
TY,TS=800,1.12
def trainat(c,t,x,smoke_=.6,op=0.,d=None):
    """engine and two cars; the car door is 2 m, so a person beside it is s = .78"""
    rails(c,TY+2)
    for i in range(2):
        X=x+390*TS-690*TS*i;rcar(c,X,TY,TS,x if d is None else d,('5E3A3E','4E3A4E')[i]);G(c,X,TY,TS);rr(c,-48,-214,96,168,4,pt('241A26' if op>0 and i==0 else dk(('5E3A3E','4E3A4E')[i],.18)));op>0 and i==0 and rr(c,-48+90*op,-214,96,168,4,pt('74504E'));c.restore()
    steamer(c,x+1120*TS,TY,1.02*TS,x if d is None else d,t,smoke_=smoke_)
MASK=[cl('3A3A4A','2A2A34','23233A','C9C4BC',hk='cap',hat='2E2E3E'),cl('4A3E3A','2E2A34','23233A','C9C4BC',hk='fedora',hat='3A3034')]
@shot(v(102)-.2)
def rondout(c,t,T):
    _=6;a=v(103)-.1;b=wd(103,'robbers')-.1;d=v(104)-.1;B,D=b-T+t,d-T+t;field(c,t);u=min(1,t/(B+.6));x=lerp(-2100,-150,1-(1-u)**2);__import__('fixes').path_(c);T>=d and cam_(c,1.3,760,700);__import__('fixes').trainat(c,t,x,.9 if t<B+.6 else .4,sm((T-b-1.6)/.4))
    if T>b:[pp(c,'rb%d'%i,t,(2060,2230)[i],955+10*i,1.11,q,-1,w=(0,1230-90*i,B-.1,B+1.9),focus=1.,arm=((40,-20),(B+.4,.3,(98,-100)),(D,.4,(50,-40)))) for i,q in enumerate(MASK)]
    if T>=d:[sack(c,x,s_,k) for i,(x,s_,k) in enumerate(((370,905,.66),(490,925,.68),(245,930,.68)))]
    T>=d and c.resetMatrix();label(c,'JUNE 1924',800,120,t-.1 if T<a else -1,84,bg=YE);label(c,'NEAR RONDOUT, ILLINOIS',800,120,T-a if T<b else -1,68);label(c,'ROBBERS STOP A MAIL TRAIN',800,120,T-b if T<d else -1,68,bg=YE);label(c,'ONE OF THE BIGGEST EVER',800,120,T-d,70);recon(c,t-.8)
def bureau(c,t):
    room(c,t,'A8A07E','9F9774','5E4636',850,150);rr(c,1080,230,620,420,8,pt('7A5A3E'));rr(c,1100,250,580,380,4,pt('C9A46E'));rect(c,60,440,330,16,'6E4630');[rr(c,76+i*52,362+(i%2)*8,42,78-(i%2)*8,4,pt(('8A6A4A','6E7A5A','8A4A3E')[i%3])) for i in range(6)]
@shot(v(105)-.2)
def fahy(c,t,T):
    b=v(106)-.1;d=wd(106,'because')-.1;B=b-T+t;bureau(c,t);[(rr(c,1150+i*180,290,150,200,4,pt('FFF8E6')),text(c,'MAIL',1225+i*180,346,40,'4A4A6A'),text(c,'ROBBERY',1225+i*180,386,34,'4A4A6A'),stamp_ok(c,1225+i*180,445,T-d-.25*i,36)) for i in range(3)];pp(c,'fa',t,900,1050,1.5,FAHY,1,smile=.6,joy=(0.,(B+.4,.5,.5)),arm=((40,-20),(.6,.5,(66,-60)),(2.6,.5,(40,-20))));[pp(c,'fb%d'%i,t,x,1054,1.5,q,1,awe=(0.,(B+.2*i,.4,.6)),smile=.5,arm=((40,-20),(B+.3+.2*i,.4,(66,-130)))) for i,(x,q) in enumerate(((290,C24),(560,C24b)))];label(c,'INSPECTOR WILLIAM FAHY',800,120,T-wd(105,'William')+.6 if T<b else -1,68,bg=YE);label(c,'PEOPLE LOOK UP TO HIM',800,120,T-b if T<d else -1,68);label(c,'HE SOLVES MAIL ROBBERIES',800,120,T-d,66,bg=YE)
@shot(v(107)-.2)
def studies(c,t,T):
    _=6
    b=wd(107,'and he')-.1;d=v(108)-.1;e=v(109)-.1;B,D,E=b-T+t,d-T+t,e-T+t;field(c,t);__import__('fixes').path_(c,1000,40);__import__('fixes').trainat(c,t,-150,.15,1.);[sack(c,x,y,k) for x,y,k in((470,880,.62),)];foots(c,[(560,1010),(880,985),(1240,1012)],14,'6E8A48',.8)
    pp(c,'fc',t,-120,1036,1.35,FAHY,1,w=(0,560,-.2,B+.3),focus=(1.,(D,.4,.6)),head=(.05,(B,.5,.26)),lean=(.05,(B,.5,.2)),crouch=(0.,(B+.1,.5,.45)),arm=((40,-20),(B+.3,.4,(70,-40))));[pp(c,'fd%d'%i,t,2120+i*180,1040+4*i,1.35,q,-1,w=(0,480,D-.4,D+1.4),curious=(0.,(D,.4,1.)),head=(0.,(D+1.4+.2*i,.35,.1))) for i,q in enumerate((C24,C24b))] if T>d-.4 else None;label(c,'HE LOOKS FOR EVIDENCE',800,120,t-.2 if T<d else -1,68);label(c,'BUT HIS COLLEAGUES NOTICE SOMETHING',800,120,T-d,58,bg=YE)
FC=[cl('8A3A4A','3E3830','3A2A22','F0BFA0',hk='fedora',hat='F0E6D0',band='2E2620')]
@shot(v(109)-.2)
def spending(c,t,T):
    b=wd(109,'Fahy')-.1;d=v(110)-.1;B,D=b-T+t,d-T+t;sky(c,[(0,'8FCFE6'),(420,'DCEFEF')]);rect(c,-20,110,1300,790,'B5785A');rect(c,60,330,760,420,'3E2A24');rect(c,80,350,720,380,'FFE3A0');rr(c,60,240,760,76,8,pt('2F5EA8'));text(c,'FINE HATS AND WATCHES',440,298,52,'FFF3DA')
    for i in range(3):c.drawLine(200+i*230,730,200+i*230,640,ln('8A6A4A',10));G(c,200+i*230,640,1.35);c.translate(-2,48);h=('5A5248','8A3A3E','3E5E8A')[i];c.drawPath(smooth([(-36,-54),(-34,-84),(-18,-100),(4,-92),(26,-101),(38,-82),(40,-54)],70),pt(h));c.drawPath(smooth([(-58,-48),(-30,-56),(4,-53),(42,-56),(68,-45),(42,-44),(2,-43),(-34,-43)],60),pt(h));c.restore()
    door(c,1010,900,1.4,'5B3A2A','FFE3A0');rect(c,-20,898,1960,300,'C9C4B8');rect(c,-20,898,1960,12,'A8A294');[c.drawLine(i*220-40,1090,i*220+60,900,ln('B8B2A4',5)) for i in range(10)]
    pp(c,'fs',t,560,1040,1.4,FAHY,1,w=(0,130,.6,2.),joy=(0.,(B,.4,.9),(D,.4,.2)),arm=((40,-20),(B,.35,(88,-60)),(B+1.8,.4,(60,-60)),(B+2.6,.4,(88,-60))),hold=(lambda c,h1,h2:[note(c,float(h1[0])+14+5*i,float(h1[1])-6-4*i,1.,-20+16*i) for i in range(4)]) if T<d else None);[pp(c,'ft%d'%i,t,1540+i*190,1044,1.4,q,-1,curious=1.,head=(.02,(B+.4+.3*i,.35,.1)),arm=((40,-20),(B+1.+.2*i,.4,(60,-140)))) for i,q in enumerate((C24,C24b))];label(c,'EVEN BEFORE THE ROBBERY...',800,90,t-.1 if T<b else -1,64);label(c,'...HE WAS SPENDING A LOT MORE',800,90,T-b if T<d else -1,62,bg=YE);label(c,'THAT DOESN’T PROVE ANYTHING',800,90,T-d,62)
@shot(v(111)-.2)
def talk(c,t,T):
    a=wd(111,'and they')-.1;b=v(112)-.1;A,B=a-T+t,b-T+t;room(c,t,'6E7A8A','66727E','4A4650',850,160);table(c,760,1130,850,1056);[pp(c,'tk%d'%i,t,300+i*250,1050,1.5,dict(q,hk=None) if 0 else q,1,fear=(.5,(A,.4,0.)),arm=((40,-20),(A+.2*i,.4,(76,-70)),(A+1.2+.2*i,.4,(56,-40)),(B+.4,.4,(76,-80)))) for i,q in enumerate(MASK)];pp(c,'tl',t,1290,1050,1.5,INS50,-1,hold=inhand('letter'),arm=((74,-74),),curious=(0.,(B,.35,1.)),awe=(0.,(B+.4,.35,.6)));k=back((T-b-.3)/.35);board(c,1640,470,360,430,k,None);k>.8 and (c.save(),c.clipRect(skia.Rect.MakeXYWH(1474,269,332,402)),pp(c,'tm',t,1628,860,1.35,FAHY,1,smile=.3),c.restore());label(c,'SOME OF THE ROBBERS ARE CAUGHT',800,110,t-.1 if T<a else -1,60);label(c,'AND THEY TALK',800,110,T-a if T<b else -1,74);label(c,'THEY SAY FAHY WAS PART OF IT',800,110,T-b,74,bg=YE)
@shot(v(113)-.2)
def fcourt(c,t,T):
    a=v(114)-.1;b=v(115)-.1;d=wd(115,'and he got')-.1;D=d-T+t;court(c,t);judge(c,t);gavel(c,1240,516,T-b-.4,1.);pp(c,'fg',t,430,1050,1.45,FAHY,1,fear=(.6,(D,.4,0.)),sad=(0.,(D,.4,1.)),head=(-.02,(D+.2,.5,.26)),arm=((60,-80),(.6,.4,(88,-110)),(1.6,.4,(70,-80)),(2.8,.4,(88,-110)),(4.2,.4,(66,-80)),(D,.4,(40,-20))));desk_(c,230,680,850);label(c,'HE SAYS IT’S NOT TRUE',800,120,t-.1 if T<a else -1,76);label(c,'HE SAYS THEY’RE JEALOUS AND SET HIM UP',800,120,T-a if T<b else -1,56);label(c,'THE COURT DOESN’T BELIEVE HIM',800,120,T-b if T<d else -1,60);label(c,'25 YEARS',800,120,T-d,96,bg=YE)
@shot(v(116)-.2)
def irony(c,t,T):
    b=v(117)-.1;d=wd(117,'he was')-.1;B=b-T+t;dots(c,'2B3A66','33447A',t);pp(c,'fj',t,300,1050,1.5,FAHY,1,focus=(1.,(B,.4,0.)),fear=(0.,(B,.4,.8)),arm=((80,-70),(B,.4,(44,-30))),head=(0.,(B+.4,.5,.2)))
    for i in range(4):
        x=700+290*i;me=i==2;rr(c,x-110,430,220,300,10,pt('F0DDB0'));c.save();c.clipRect(skia.Rect.MakeXYWH(x-95,445,190,250));rect(c,x-95,445,190,250,YE if me and T>d else 'D9BE88');me and T>d and pp(c,'fi',t,x-10,1046,1.55,FAHY,1,sad=1.,head=.1);(me and T>d) or silh(c,x,700,.72,'5B4334',False,True,9.);c.restore()
    label(c,'SENT TO FIND THE GANG',800,120,t-.1 if T<b else -1,70);label(c,'THE COURT: HE’S ONE OF THEM',800,120,T-b,66,bg=YE)
# ================================================================ 2 something heavy
card(ve(117)+.95,2)
LSAFE=.98
def snowoff(c,t,door_=0.):
    sky(c,[(0,'A9C4DC'),(300,'C6D8E8'),(560,'E8EEF2')]);wavy(c,640,'C6D4E0',22,.003,.4);[fir(c,x,700+14*sin(x),1.5,'6E8A94',t,True) for x in range(1440,1960,150)];wavy(c,760,'F2F7FC',12,.004,1.);usps(c,640,900,2.,t,snow=1);door_>0 and (rect(c,520,508,240,392,'1E2233'),rr(c,520-36*door_,508,60,392,4,pt('3E4A66')));rect(c,-20,896,1960,300,'EAF1F8');[c.drawPath(ell(160+i*360,1060+(i%2)*20,240,16),pt('DCE7F2')) for i in range(6)]
def pobox(c,t):
    room(c,t,'C9D6DE','BFCDD6','7E8791',850,140);[[(rr(c,70+i*84,290+j*84,74,74,5,pt('8FA3B5')),c.drawCircle(124+i*84,330+j*84,5,pt('E8C27A'))) for i in range(5)] for j in range(5)];rr(c,620,210,480,84,10,pt('2F5EA8'));text(c,'POST OFFICE',860,272,56,'FFFFFF');door(c,1690,852,1.35,'5E6C84','A9C4DC')
@shot(v(118)-.2)
def melcroft(c,t,T):
    snowoff=__import__('fixes').snowoff
    b=v(119)-.1;d=wd(119,'and the')-.1;B,D=b-T+t,d-T+t
    if T<d:snowoff(c,t);pp(c,'pa',t,1700,960,.98,PM79,-1,w=(0,760,B-1.6,D),smile=.6);snowfall(c,t,70,a=.8);label(c,'MELCROFT, PENNSYLVANIA',800,120,t-.1 if T<wd(118,'just') else -1,66,bg=YE);label(c,'JANUARY 1979',800,120,T-wd(118,'just') if T<b else -1,80,bg=YE);label(c,'THE POSTMASTER COMES TO WORK',800,120,T-b,60,bg=YE)
    else:pobox(c,t);safe(c,1150,1000,1.36,ghost=.95);c.drawPath(ell(1150,1004,190,14),pt('6A737C'));pp(c,'pb',t,1500,1050,1.5,PM79,-1,fear=(.0,(D+.1,.3,1.)),arm=((40,-20),(D+.2,.3,(60,-150))),arm2=((40,-20),(D+.3,.3,(74,-140))),lean=(0.,(D+.1,.3,-.08)));label(c,'THE SAFE IS GONE',800,120,T-d,84,bg=YE)
@shot(v(120)-.2)
def heavy(c,t,T):
    b=v(121)-.1;B=b-T+t;pobox(c,t);k=back((t-.1)/.35);safe(c,1040,1020,1.36*max(.01,k));ex(c,('hv',1),t,620,g=1050,s=1.5,pose=P(focus=(0.,(.7,.4,1.),(B,.3,0.)),curious=(0.,(B,.3,.8)),lean=(.02,(.7,.5,.2),(1.7,.4,.24),(B,.4,-.02)),arm=((60,-40),(.7,.4,(88,-40)),(B,.4,(60,-150))),gaze=(1,.4),bl=(1.6,)));label(c,'1,200 POUNDS',800,120,t-.4 if T<b else -1,88,bg=YE);label(c,'ABOUT 544 KG',1420,560,t-.9,56);label(c,'YOU DON’T POCKET THAT',800,120,T-b,72)
def trail(c,P_,w0=8,gap=26,h='BCCDE2'):
    q=spline(np.array(P_,float),80);[c.drawPath(poly([(x,y+d*gap*(y-560)/480) for x,y in q],False),ln(h,w0)) for d in(-1,1)]
@shot(v(122)-.2)
def snowtrail(c,t,T):
    snowoff=__import__('fixes').snowoff
    a=wd(122,'and the')-.1;b=v(123)-.1;d=wd(123,'and they')-.1;A,B,D=a-T+t,b-T+t,d-T+t
    if T<d:
        snowoff(c,t);trail(c,[(640,905),(700,980),(1000,1010),(1400,990),(1960,960)],9,30);A_=b+.0;[pp(c,'pc%d'%i,t,700-i*190 if 0 else 760-i*200,1000+16*i,1.02,z,1,w=(0,1300,B+.2,B+3.6),focus=.8,head=(.0,(A,.4,.24),(B+.2,.3,.08)),lean=(.02,(A,.4,.1)),arm=((40,-20),(A+.1,.4,(84,-60)),(B+.4,.4,(40,-20)))) for i,z in enumerate((IN79,IN79b))];snowfall(c,t,50,a=.7);label(c,'SNOW OUTSIDE...',800,120,t-.1 if T<a else -1,70,bg=YE);label(c,'...FULL OF CLUES',800,120,T-a if T<b else -1,72,bg=YE);label(c,'THEY FOLLOW THE TRAIL',800,120,T-b,68,bg=YE)
    else:lakev(c,t);trail(c,[(-60,1050),(200,1010),(480,930)],8,30);[pp(c,'pk%d'%i,t,-120-i*180,1036+10*i,1.35,z,1,w=(0,400,D-.4,D+1.4),curious=(0.,(D+1.2,.4,.9))) for i,z in enumerate((IN79,IN79b))];snowfall(c,t,40,a=.7);label(c,'IT ENDS AT A LAKE',800,120,T-d,76,bg=YE)
def lakev(c,t):
    sky(c,[(0,'A9C4DC'),(240,'C6D8E8'),(520,'E8EEF2')]);wavy(c,540,'A9BDD0',20,.003,.4);[fir(c,x,600+8*sin(x),.8,'6E8A94',t,True) for x in range(20,1940,120)];rect(c,-20,592,1960,560,'F2F7FC');c.drawPath(ell(1180,790,900,180),pt('A9CFE2'));c.drawPath(ell(1180,785,884,170),pt('CFE8F3'));[c.drawPath(poly(spline([(700+i*200,720+(i%3)*50),(790+i*200,742+(i%2)*40),(840+i*200,726+(i%3)*46)],12),False),ln('A9CFE2',5)) for i in range(6)]
@shot(v(124)-.2)
def lake(c,t,T):
    b=wd(124,'and there')-.1;d=v(125)-.1;B,D=b-T+t,d-T+t;lakev(c,t);trail(c,[(-60,1050),(200,1010),(480,930)],8,30);[pp(c,'pd%d'%i,t,420-i*200,1036+10*i,1.35,z,1,curious=(.9,(B+.4,.4,.2),(D,.4,.9)),sad=(0.,(B+.4,.5,.6),(D,.4,0.)),head=(0.,(B,.4,-.04),(B+.6,.4,.12),(D,.4,.2)),arm=((40,-20),(B,.4,(62,-150)),(D,.4,(80,-60)) if i==0 else (D+.1,.4,(40,-20)))) for i,z in enumerate((IN79,IN79b))];T>d and question(c,1180,880,240,(T-d)/.35);snowfall(c,t,40,a=.7);label(c,'FROZEN OVER',800,120,t-.1 if T<b else -1,76);label(c,'AND NO SAFE',800,120,T-b if T<d else -1,76);label(c,'IS IT UNDER THE ICE?',800,120,T-d,76,bg=YE)
@shot(v(126)-.2)
def below(c,t,T):
    a=wd(126,'and that')-.1;b=v(127)-.1;d=v(128)-.1;A,B=a-T+t,b-T+t
    if T<b:pobox(c,t);table(c,740,1130,850,1056);G(c,930,842,1.5);c.scale(1,.42);rect(c,-60,-36,120,72,'FFFDF4');c.drawPath(ell(0,0,34,22),pt('9CD0EA'));c.restore();pp(c,'ar',t,1290,1050,1.5,cl('4A4A5E','2A2A3A','3A3A4A','E0B08E',hk='knit',hat='5A3A3E',band='2E2E3E'),-1,sad=(.6,(A,.4,0.)),arm=((40,-20),(A,.4,(78,-44))),lean=(.02,(A,.4,.1)));[pp(c,'as%d'%i,t,300+i*230,1050,1.5,z,1,curious=(0.,(A+.2,.4,1.)),lean=(.02,(A+.3,.4,.08))) for i,z in enumerate((IN79b,IN79))];k=back((T-a-.3)/.35);board(c,1610,470,400,320,k);k>.8 and (c.drawPath(ell(1610,470,140,86),pt('9CD0EA')),cross_(c,1640,486,26,(T-a-.7)/.25));label(c,'SOMEBODY IS ARRESTED',800,120,t-.1 if T<a else -1,68);label(c,'...AND HELPS THEM',800,120,T-a,72,bg=YE)
    else:
        u=sm((T-b)/1.1);cam_(c,1.,960,540,960,lerp(1080,540,u));under_ice(c,t);c.drawPath(ell(1100,1012,150,16),pt('1A2430'));safe(c,1100,1010,.94);c.resetMatrix();label(c,'YES.',800,120,T-b if T<d else -1,90);label(c,'IT’S DOWN THERE',800,120,T-d,80,bg=YE)
DIV=cl('23283A','23283A','23283A','E9B592',hk='knit',hat='23283A',band='FFCD40')
@shot(v(129)-.2)
def team(c,t,T):
    a=v(130)-.1;b=v(131)-.1;d=wd(131,'and it')-.1;A=a-T+t
    if T<b:
        T>a+1.5 and cam_(c,1.1,1060,640);lakev(c,t);x=lerp(2700,1700,1-(1-min(1,max(0,(T-a)/1.3)))**2);T>a and van(c,x,1030,2.5,-1);[pp(c,'pe%d'%i,t,420-i*200,1036+10*i,1.35,z,1,curious=.6,head=(.12,(A,.4,0.)),arm=((40,-20),(.5,.4,(80,-60)),(A,.4,(40,-20)))) for i,z in enumerate((IN79,IN79b))];T>a+1.5 and [pp(c,'pf%d'%i,t,1040-i*230,1040+8*i,1.35,dict(DIV,skin=s_),-1,focus=.7,arm=((40,-20),(A+1.8+.2*i,.4,(80,-60)))) for i,s_ in enumerate(('E9B592','8A5636'))];snowfall(c,t,30,a=.6);c.resetMatrix();label(c,'SOMEBODY HAS TO GET IT',800,120,t-.1 if T<a else -1,68);label(c,'A SPECIAL UNDERWATER TEAM',800,120,T-a,66,bg=YE)
    else:
        u=T-b;w=lerp(150,420,sm(u/2.4));under_ice(c,t,300,(860,w));c.drawPath(ell(1380,1012,150,16),pt('1A2430'));safe(c,1380,1010,.94);recon(c,u-.4);diver(c,lerp(820,1080,sm(u/4.4)),lerp(440,880,sm((u-.5)/3.6)),.78,t);diver(c,lerp(720,760,sm(u/4)),lerp(400,640,sm((u-1.6)/3.)),.78,t+1.3) if u>1.2 else None;label(c,'IN FREEZING WATER',800,110,u-.1 if T<d else -1,70);label(c,'IT TAKES WEEKS',800,110,T-d,80,bg=YE)
@shot(v(132)-.2)
def upit(c,t,T):
    b=v(133)-.1;a=wd(132,'there it is')-.1;A=a-T+t;lakev(c,t);c.drawPath(ell(1100,860,210,46),pt('2A6A8A'));u=sm((T-a+.6)/1.4);yy=lerp(1190,862,u);c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,1920,866));safe(c,1100,yy,1.12,3*sin(t*1.6)*u,wet=u,t=t);c.restore();[c.drawLine(q,1010 if q<1100 else 1010,1100,330,ln('7A5A3E',16)) for q in(860,1340)];c.drawLine(1100,330,1100,yy-400,ln('4A4258',9));c.drawCircle(1100,yy-400,13,ln('4A4258',8));[c.drawLine(1100,yy-392,1100+q*118,yy-312,ln('C9973E',10)) for q in(-1,1)];label(c,'OUR OWN RECONSTRUCTION',800,206,t-.4,40);c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(890,814,1310,906),0,180),ln('BFEFFF',9));[pp(c,'pg%d'%i,t,x,1040,1.35,z,f,joy=(0.,(A+.6,.4,1.)),arm=((50,-50),(A+.6+.1*i,.4,(62,-160)))) for i,(x,z,f) in enumerate(((330,IN79,1),(590,IN79b,1),(1640,PM79,-1)))];label(c,'AND THERE IT IS!',800,120,T-a if T<b else -1,80);label(c,'ONE POST OFFICE SAFE',800,120,T-b,74,bg=YE)
# ================================================================ 1 the coffin
card(ve(133)+.95,1)
def car1(c,t,x=1060,lid=0.,cut=0.,inner=None,dk_=.42,a=.10,r=600,extra=True):
    mailcar(c,t);extra and carstuff(c);extra and (sack(c,240,950,1.1),sack(c,440,985,1.,'C9B48A'));coffin(c,x,985,1.,lid,cut,inner=inner);px,py=lamp(c,t,a=a);dk_ and dim(c,dk_,px+60,740,r)
@shot(v(134)-.2)
def again(c,t,T):
    b=wd(135,'and the coffin')-.1;z=lerp(1.,1.2,sm((T-b+.2)/1.4));cam_(c,z,lerp(960,860,(z-1)/.2),lerp(540,640,(z-1)/.2));car1(c,t);c.resetMatrix();label(c,'BACK TO JULY 1950',800,120,t-.1 if T<v(135)-.1 else -1,76,bg=YE);recon(c,t-.4)
def cloth(c,x,y,s,h,k=0,r=0.):
    G(c,x,y,s,r)
    if k==0:fill(c,smooth([(-60,-70),(-20,-80),(0,-66),(20,-80),(60,-70),(110,-20),(80,6),(58,-16),(58,80),(-58,80),(-58,-16),(-80,6),(-110,-20)],90),h,8,.18)
    elif k==1:fill(c,poly([(-54,-80),(54,-80),(66,90),(14,90),(0,-20),(-14,90),(-66,90)]),h,8,.18)
    else:fill(c,smooth([(-70,10),(-60,-40),(0,-70),(60,-40),(70,10)],50),h,6,.18);rr(c,-78,0,156,34,12,pt(lt(h,.4)));c.drawCircle(0,-72,18,pt(lt(h,.4)))
    c.restore()
ALK=[cl('C2563E','3A4668','2B1D2E','C98F68',hk='knit',hat='3E8FC9',band='FFFFFF'),cl('3E7A5A','3A3648','4A3226','E9B592',hk='knit',hat='E8A23E',band='FFFFFF')]
def cabin(c,t):
    """a log cabin: the door is 2 m at the scale of the people in front (s = 1.05)"""
    sky(c,[(0,'6E8FC0'),(300,'BFD0E4'),(640,'F3E3D8')]);[peak(c,x,760,w,h,'6E86AE',.6,q,1.) for x,w,h,q in((300,900,430,3),(1050,1000,480,4),(1720,900,420,5))];wavy(c,760,'F2F7FC',12,.004,1.);G(c,1420,940,1.);rect(c,-430,-520,860,520,'8A5E3C');[c.drawLine(-430,-50-60*i,430,-50-60*i,ln('6E482E',7)) for i in range(8)];c.drawPath(poly([(-520,-500),(520,-500),(330,-690),(-330,-690)]),pt('F6FAFF'));rr(c,-120,-455,216,455,4,pt('5B3A2A'));c.drawCircle(70,-210,8,pt('E8C27A'));rr(c,180,-400,180,150,4,pt('FFE3A0'));c.drawLine(270,-400,270,-250,ln('6E482E',7));rr(c,-370,-400,180,150,4,pt('FFE3A0'));c.drawLine(-280,-400,-280,-250,ln('6E482E',7));c.restore();rect(c,-20,936,1960,200,'F2F7FC')
@shot(v(136)-.2)
def clothes(c,t,T):
    b=v(137)-.1;d=wd(137,'and they')-.1;D=d-T+t
    if T<b:
        dots(c,'2F7F8A','388A95',t);G(c,960,900);fill(c,poly([(-330,-330),(330,-330),(300,0),(-300,0)]),'C99A66',14,.18);c.drawPath(poly([(-330,-330),(-430,-420),(-60,-420),(0,-330)]),pt('B5855A'));c.drawPath(poly([(330,-330),(430,-420),(60,-420),(0,-330)]),pt('B5855A'));rr(c,-250,-200,250,130,6,pt('FFF6E6'));c.restore()
        [cloth(c,x,lerp(640,y,back((t-.1-.12*i)/.4)),1.15,h,k,r) for i,(x,y,h,k,r) in enumerate(((760,400,'E0703A',0,-8),(960,380,'3A5E9A',1,4),(1160,420,'C8344A',2,6)))];G(c,960,900);c.drawPath(poly([(-330,-330),(330,-330),(300,0),(-300,0)]),pt('C99A66'));rr(c,-250,-200,250,130,6,pt('FFF6E6'));rect(c,-318,-190,636,16,'E9DDBE');c.restore();label(c,'IT STARTED WITH CLOTHES',800,120,t-.1,70)
    elif T<wd(137,'to people')-.1:
        m,q=rmap(c);u=(T-b)/(wd(137,'to people')-b);city(c,m,-87.6,41.9,'CHICAGO',9.,-60,66,54,YE);city(c,m,-122.3,47.6,'SEATTLE',9.,60,-60,54);i=int(4+min(1,u)*120);p=q[i];G(c,p[0],p[1]-4,.17);c.scale(-1,1);rcar(c,-690,0,1.,-u*4000,name='');steamer(c,0,0,1.,-u*4000,t,smoke_=0);c.restore();label(c,'BY TRAIN FROM CHICAGO',800,120,T-b,66)
    else:cabin(c,t);[pp(c,'ak%d'%i,t,x,1010,1.12,q,1 if i==0 else -1,curious=(1.,(D,.4,0.)),sad=(0.,(D+.2,.5,1.)),head=(-.02,(D+.2,.5,.2)),arm=((60,-130),(D+.2,.5,(36,-20)))) for i,(x,q) in enumerate(((380,ALK[0]),(740,ALK[1])))];snowfall(c,t,40,a=.7);c.drawRect(skia.Rect.MakeXYWH(500,910,120,92),ln_('4A5E8A',8,(20,14),sm((T-d)/.3)));label(c,'TO PEOPLE IN ALASKA',800,120,T-wd(137,'to people') if T<d else -1,72);label(c,'THE PACKAGES NEVER ARRIVE',800,120,T-d,66,bg=YE)
LINE=[(-87.6,41.9),(-90.2,43.8),(-93.1,44.95),(-100.8,46.8),(-108.5,46.5),(-117.4,47.7),(-122.3,47.6)]
def rmap(c):
    m=Mp(-105.5,46.5,41,960,600);usmap(c,m);P_=[m(*q) for q in LINE];q=spline(np.array(P_,float),160);c.drawPath(poly(q,False),ln('7A5A48',14));[c.drawLine(q[i][0]-0,q[i][1]-13,q[i][0],q[i][1]+13,ln('7A5A48',6)) for i in range(0,160,4)];return m,q
@shot(v(138)-.2)
def complaints(c,t,T):
    b=v(139)-.1;d=v(140)-.1;e=v(141)-.1
    if b<T<d:
        u=T-b;room(c,t,'5E6E84','56667C','4A4038',850,160);reads(c,'st',u,540,1050,1.5,STR,1,focus=.6,head=.08,gaze=(1,.3));panel(c,1290,520,840,560,1.);[env(c,1010+i*280,440+(i%2)*60,.8,(-5,3,6)[i],1.) for i in range(3)];[label(c,s,1010+i*280,580+(i%2)*60,9.,44) for i,s in enumerate(('SEATTLE','SPOKANE','ST. PAUL'))];question(c,1290,742,110,(u-.8)/.3);label(c,'INSPECTOR JOHN STREICH',800,120,u-.05,68,bg=YE);return
    m,q=rmap(c)
    for i,(s,lo,la,x,dx,dy) in enumerate((('SEATTLE',-122.3,47.6,wd(138,'Seattle'),50,-60),('SPOKANE',-117.4,47.7,wd(138,'Spokane'),30,66),('ST. PAUL',-93.1,44.95,wd(138,'Saint'),40,-60),('CHICAGO',-87.6,41.9,-9,-60,66))):
        k=T-x+.15;X,Y=m(lo,la);city(c,m,lo,la,s,min(k,9.),dx,dy,54,'FFFFFF');i<3 and T<b and env(c,X+dx*.6,Y-175-6*sin(t*3+i),.34,6*sin(t*2+i),back((k-.25)/.3))
    if T<b:label(c,'COMPLAINTS COME IN',800,120,t-.1,70)
    else:k=sm((T-d-.2)/1.1);A,B=int(lerp(4,58,k)),int(lerp(155,104,k));c.drawPath(poly(q[A:B],False),ln(YE,34,.65));c.drawPath(poly(q[A:B],False),ln(RD,14));z=q[(A+B)//2];T>e and (pulse(c,*z,T-e,YE,110),silh(c,z[0],z[1]-40+6*sin(t*2),.6,long=False,t=T-e));label(c,'WHICH PART OF THE RAILROAD?',800,110,T-d if T<e else -1,62);label(c,'SOMEBODY HERE OPENS THE MAIL',800,110,T-e,62,bg=YE);label(c,'OUR OWN SKETCH, NOT THE EXACT STRETCH',600,1010,T-d-.3,40)
@shot(v(142)-.2)
def howto(c,t,T):
    a=v(143)-.1;b=v(144)-.1;d=wd(144,'and nobody')-.1;A=a-T+t;mailcar(c,t)
    if T<b:
        sack(c,560,985,1.1);sack(c,745,1000,1.,'C9B48A');lamp(c,t);[pp(c,'th%d'%i,t,x,1050,1.45,q,f,smile=(.2,(A+1.3,.3,.6)),fear=(0.,(A+.5,.3,.5),(A+1.3,.4,0.)),lean=(.12,(A+.5,.3,-.03)),arm=((66,-44),(A+.5,.3,(36,-20)),(A+1.5,.4,(60,-130) if i==0 else (36,-20))),head=(.18,(A+.5,.3,-.04))) for i,(x,q,f) in enumerate(((330,TH[0],1),(970,TH[1],-1)))];T>a and pp(c,'sv',t,2000,1050,1.45,dict(INS50),-1,w=(0,360,A-.2,A+1.),focus=.8);label(c,'CATCH THEM WHILE THEY DO IT',800,120,t-.1 if T<a else -1,62);label(c,'IF THEY SEE AN INSPECTOR: NOTHING',800,120,T-a,56)
    else:u=T-b;sack(c,300,985,1.1);sack(c,490,1000,1.,'C9B48A');lamp(c,t);dim(c,.35,1060,700,660);pp(c,'sx',u,960,1050,1.45,STR,1,curious=.8,focus=.4,arm=((40,-20),(.3,.4,(62,-130))),head=(.1,(1.2,.4,-.1),(2.,.4,.1)),gaze=((1,.3),(1.2,.3,(1,-.6)),(2.,.3,(1,.5))));label(c,'HE HAS TO BE IN THAT CAR',800,120,u-.05 if T<d else -1,68);label(c,'AND NOBODY CAN KNOW',800,120,T-d,74,bg=YE)
@shot(v(145)-.2)
def inside_(c,t,T):
    a=wd(145,'and he got')-.1;b=v(146)-.1;d=v(147)-.1;h=[v(148)-.1,v(149)-.1,v(150)-.1,v(151)-.1];z=lerp(1.,2.3,sm((T-a+.2)/1.5));cam_(c,z,lerp(960,1060,(z-1)/1.3),lerp(540,890,(z-1)/1.3),960,lerp(540,590,(z-1)/1.3));q=sm((T-a-.3)/.6);car1(c,t,cut=q,inner=lambda c:q>.02 and (c.saveLayerAlpha(None,int(255*q)),lying(c,t,heat=sm((T-d-.6)/1.)),c.restore()),a=.12);c.resetMatrix()
    label(c,'A COFFIN ON THE TRAIN...',800,120,t-.1 if T<a else -1,70);label(c,'...AND HE GETS IN',800,120,T-a if T<b else -1,76,bg=YE);label(c,'HE CAN HARDLY MOVE',800,120,T-b if T<d else -1,70);label(c,'SWEATING IN THE DARK',800,120,T-d if T<h[0] else -1,70);T>h[0]-.2 and clock(c,330,320,130,10+sum(sm((T-x)/.6) for x in h[:3])+.6*sm((T-h[3])/1.2),back((T-h[0]+.2)/.3));[label(c,s,800,120,T-x if T<y else -1,76,bg=YE) for s,x,y in(('ONE HOUR',h[0],h[1]),('TWO HOURS',h[1],h[2]),('THREE',h[2],h[3]),('MORE THAN FOUR HOURS',h[3],999))]
def boxes(c):sack(c,400,985,1.1);sack(c,230,1000,1.,'C9B48A')
@shot(v(152)-.2)
def comein(c,t,T):
    b=wd(152,'and one')-.1;o=wd(153,'the coffin')-.1;B=b-T+t;O=o-T+t;k=sm((T-v(153)-.05)/2.);mailcar(c,t);lamp(c,t);coffin(c,1540,930,.95,lid=k,inner=lambda c:c.drawPath(smooth([(-216,-150),(-206,-150-60*k),(-160,-164-66*k),(-120,-150)],30),pt('5B4334')) if k>.35 else None);dim(c,.3,960,700,860);boxes(c);T>b+.7 and [env(c,400-40+34*i,834-14*(i%2)-30*sm((T-b-.7)/.5),.2,-10+9*i) for i in range(3)]
    [pp(c,'m%d'%i,t,x0,1050,1.4,TH[i],-1,w=(0,d_,-.3+.2*i,-.3+.2*i+1.9),smile=(.4,(O+.5,.3,0.)),fear=(0.,(O+.5,.3,1.)),lean=(.03,(B+.2,.5,.16 if i==0 else .04),(O+.5,.3,-.08)),head=(.02,(B+.2,.5,.16 if i==0 else .08),(O+.5,.3,-.06)),arm=((40,-20),(B+.3,.5,(80,-30) if i==0 else (50,-40)),(O+.5,.25,(60,-130)))) for i,(x0,d_) in enumerate(((1500,650),(1760,650),(2020,650)))];label(c,'A FEW MEN COME IN',800,120,t-.1 if T<b else -1,70);label(c,'ONE OPENS THE MAILBAGS',800,120,T-b if T<v(153)-.1 else -1,68);label(c,'BEHIND THEM...',800,120,T-v(153),76,bg=YE)
def coffin_front(c,x,y,s,h='8E5B36',hd='C9973E'):
    G(c,x,y,s);fill(c,poly([(-300,-150),(300,-150),(276,0),(-276,0)]),h,12,.24);[c.drawLine(-290+j*6,-108+j*50,290-j*6,-108+j*50,ln(dk(h,.18),4)) for j in(0,1)];[(c.drawCircle(q,-76,11,pt(dk(hd,.2))),c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(q-34,-96,q+34,-40),0,180),ln(hd,9))) for q in(-190,0,190)];c.restore()
@shot(v(154)-.2)
def outhe(c,t,T):
    mailcar(c,t);lamp(c,t);coffin(c,1600,935,.98,lid=1.);pp(c,'so',t,1235,1050,1.45,{**STR,'wear':dict(dirt=.4,wet=.3)},-1,focus=.7,arm=((60,-60),(.5,.3,(98,-104))),smile=.3);sack(c,120,1000,1.);[pp(c,'mf%d'%i,t,330+i*225,1050,1.4,TH[i],1,fear=1.,lean=-.1,head=-.06,arm=(60,-130)) for i in range(3)];label(c,'OUT COMES INSPECTOR STREICH!',800,120,t-.1,66,bg=YE)
@shot(v(155)-.2)
def station(c,t,T):
    a=wd(155,'and at a')-.1;b=wd(155,'other')-.1;d=v(156)-.1;A,B,D=a-T+t,b-T+t,d-T+t
    if T<a:nightland(c,t,300);rails(c,900);x=lerp(500,900,t/2.);__import__('fixes').night(c,x+430,x*3,t);label(c,'THE TRAIN GOES ON',800,120,t-.1,70);return
    if T>=d:
        court(c,t);judge(c,t);gavel(c,1240,516,T-wd(156,'guilty')-.35,1.);[pp(c,'gu%d'%i,t,210+i*230,1050+4*i,1.4,q,1,sad=1.,head=.24,lean=.06,gaze=(1,.7)) for i,q in enumerate(TH)];desk_(c,90,820,860,'8A5432',1100);label(c,'GUILTY. AND TO PRISON.',800,120,T-d,72,bg=YE);return
    u=t-A;sky(c,[(0,'101A44'),(400,'2C3F78'),(700,'46558E')]);stars(c,t,60);rect(c,-20,150,1300,750,'7A5648');rect(c,-20,120,1330,34,'4A3228');[(rr(c,110+i*520,430,190,250,6,pt('FFE3A0')),c.drawLine(205+i*520,430,205+i*520,680,ln('4A3228',8))) for i in range(2)];door(c,470,898,1.46,'4A3228','FFE3A0');rr(c,860,330,340,78,8,pt('FFF3DA'));text(c,'STATION',1030,388,58,'4A3228');rect(c,-20,896,1960,300,'8A8494');rect(c,-20,896,1960,12,'6A6478')
    [c.drawCircle(1560,390,r,pt('FFD98A',z)) for r,z in((230,.06),(150,.1),(90,.16))];rect(c,1552,420,16,480,'2A2436');c.drawCircle(1560,390,34,pt('FFF3C8'))
    [pp(c,'mg%d'%i,u,1960+(0,330,520,710,1040)[i],1044+(i%2)*8,1.4,q,-1,w=(0,880,-.2,4.2),sad=1. if 0<i<4 else 0.,head=.22 if 0<i<4 else 0.,focus=0. if 0<i<4 else .7) for i,q in enumerate((INS50,*TH,C24b))];pp(c,'mgs',u,300,1044,1.4,{**STR,'wear':dict(dirt=.4,wet=.3)},1,focus=.5,arm=((50,-40),(.8,.4,(96,-110)),(2.6,.4,(60,-50))));label(c,'DOWN THE LINE: HELP',800,120,T-a if T<b else -1,70);label(c,'ALL THE MEN ARE TAKEN AWAY',800,120,T-b,64,bg=YE)
@shot(v(157)-.2)
def smart(c,t,T):
    b=v(158)-.1;B=b-T+t;room(c,t,'3E5A6A','465F70','4A3A36',850,160);[pp(c,'sm%d'%i,t,x,1050,1.5,q,f,joy=(0.,(B+.2,.4,1.)),smile=.6,arm=((50,-50),(.4+.3*i,.4,(84,-90)),(1.4+.3*i,.4,(56,-50)),(B,.4,(70,-110)))) for i,(x,q,f) in enumerate(((330,cl('3E5A7A','2E3A48','2B1D2E','8A5636'),1),(700,cl('7A5A5E','3A3648','6B4A34','F0BFA0'),-1)))];k=back((T-b)/.35);board(c,1360,570,760,560,k,None)
    if k>.4:c.save();c.translate(1360*(1-k),570*(1-k));c.scale(k,k);coffin(c,1360,700,.86,lid=.4*sm((T-b-.2)/.7)+.03*sin(t*3),inner=lambda c:T>b+.4 and [c.drawCircle(-40+80*i,-172,13,pt('FFFFFF')) or c.drawCircle(-44+80*i,-172,6,pt(NV)) for i in range(2)]);text(c,'“SMART CORPSE”',1360,800,86,YE);c.restore()
    label(c,'THEY STILL TELL THIS STORY',800,120,t-.1,66,bg=YE)
# ================================================================ close
IC=[lambda c:ball(c,0,70,.42,1.),lambda c:wst(c,0,0,.36),lambda c:letter(c,0,-4,.2,9.,0,1,4,sig=9.),lambda c:police30(c,0,40,.33,1.),lambda c:letter(c,0,-4,.2,9.,0,1,6,sig=9.,head=True),lambda c:(G(c,0,10,1.),eggp(c),c.restore()),lambda c:bunch(c,0,6,.8),lambda c:steamer(c,0,60,.3,0.,1.,smoke_=0),lambda c:safe(c,0,68,.46),lambda c:coffin(c,0,48,.28)]
def eggp(c):c.drawPath(ell(0,0,84,44),pt('FFFFFF'));[(c.drawPath(ell(q,-4,32,22),pt('F3E3C8')),c.drawPath(ell(q+2,-6,14,11),pt('FFB52E'))) for q in(-28,30)]
def grid(c,t,on=()):
    for i,f in enumerate(IC):
        k=back((t-.02-.04*i)/.3);x=230+365*(i%5);y=440+370*(i//5);o=i in on
        if k>0:G(c,x,y,k*(1.1 if o else 1));rr(c,-140,-140,290,290,26,pt(NV,.2));rr(c,-148,-148,290,290,26,pt(YE if o else 'FFFFFF'));c.save();f(c);c.restore();c.drawCircle(-120,-120,40,pt(NV));text(c,str(10-i),-120,-104,46,'FFFFFF');c.restore()
@shot(v(159)-.2)
def closing(c,t,T):
    a=v(160)-.1;b=v(161)-.1;d=v(162)-.1;dots(c,'2F7F8A','388A95',t);grid(c,t,(2,) if a<T<b else (5,) if b<T<d else (8,) if T>d else ());label(c,'ONE SMALL THING DIDN’T FIT',800,110,T-wd(159,'one small') if T<a else -1,70,bg=YE);label(c,'A NAME NOBODY KNEW',800,110,T-a if T<b else -1,72);label(c,'A MISSING FINGER',800,110,T-b if T<d else -1,72);label(c,'A TRAIL IN THE SNOW',800,110,T-d,72)
@shot(v(163)-.2)
def which(c,t,T):
    b=v(164)-.1;B=b-T+t
    if T<b:dots(c,'2F7F8A','388A95',t);grid(c,9.,(int(t*3.2)%10,));label(c,'WHICH ONE WOULD YOU HAVE SOLVED?',800,110,t-.05,60,bg=YE)
    else:mailcar(c,t);lamp(c,t);dim(c,.3,1160,680,760);u=sm((T-b-.8)/1.);coffin(c,1320,1000,1.1,lid=.75*u);ex(c,('wc',1),T-b,640,g=1050,s=1.5,pose=P(curious=(1.,(1.9,.4,0.)),fear=(0.,(1.9,.4,.7)),head=(.04,(1.9,.4,.06)),lean=(.02,(1.,.5,.14),(2.,.4,-.06)),arm=((50,-40),(.9,.5,(80,-80)),(2.,.4,(60,-140))),gaze=(1,.4)));label(c,'WOULD YOU CLIMB IN?',800,120,T-wd(164,'would'),80,bg=YE)
@shot(ending.start(ve(164)+.9+.2+ending.JOIN))
def outro(c,t,T):
    _=8;ending.draw(c,t)
