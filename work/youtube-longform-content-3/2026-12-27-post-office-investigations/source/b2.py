from z import *
from b1 import mailbox,house
# ================================================================ 8 a very important letter
card(ve(32)+.95,8)
OFFI=cl('4E5A54','33383E','4A3226','E9B592',hk='bowler',hat='3A3E44',mo='4A3226');JCP=cl('5A4A5E','2E2A3A','2A1E1A','F0BFA0',mo='2A1E1A')
def office(c,t,wall='6E8A7A',st='668272',fl='6B4632'):
    room(c,t,wall,st,fl,850,170);rect(c,60,250,330,600,'5B3A2A');[[rr(c,76+i*30,268+j*142+(i*7%3)*6,25,112-(i*7%3)*6,3,pt(('8A3A3E','3E5E8A','C9973E','4C6E5A')[(i+j)%4])) for i in range(10)] for j in range(4)];[rect(c,60,382+j*142,330,14,'4A2E22') for j in range(4)]
def owin(c):window_(c,1440,230,280,360,lambda c:(sky(c,[(0,'A9CDE0'),(400,'EFE6CE')]),peak(c,1590,600,420,190,'8E93B0',.4,5)),'4A2E22')
@shot(v(33)-.2)
def lawyer(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    a=wd(33,'from a man')-.1;b=v(34)-.1;office(c,t);reads(c,'lw',t,640,1050,1.5,LAW,curious=(0.,(a-T+t,.5,.6)),smile=.2,gaze=(1,.3));__import__('fixes').real(c,1330,560,t-.3,'DENVER, 1897',[('Dear Sir,',44),None,('I am in charge of the',44),('Denver post office.',44,None,'FFE27A','Denver post office.',a-T+t+.6)],T-b-.5,w=600,h=760,s=1.06,fn=lambda c:text(c,'A. B. Potter',10,296,44*min(1,max(0,(T-b-.6)*4)),'22408A') if T>b+.6 else None);label(c,'THE SAME YEAR: 1897',800,120,t-.2 if T<a else -1,68);label(c,'HE CLAIMS HE RUNS THE POST OFFICE',800,120,T-a if T<b else -1,60);label(c,'SIGNED: A. B. POTTER',800,120,T-b,72,bg=YE)
@shot(v(35)-.2)
def bothers(c,t,T):
    b=wd(35,'so he')-.1;B=b-T+t;give=B+1.35;office(c,t);owin(c);h=inhand('letter')
    pp(c,'bw',t,660,1050,1.5,LAW,hold=h if t<give else None,curious=(.4,(.3,.4,1.)),focus=(0.,(B,.4,.7)),head=(.06,(.4,.5,.14),(B,.4,0.)),lean=(.03,),arm=((74,-74),(.5,.4,(76,-84)),(B+.7,.5,(88,-40)),(give+.3,.4,(40,-30))),arm2=((40,-20),(.6,.4,(66,-140)),(B,.4,(40,-20))),gaze=(1,.3))
    pp(c,'bc',t,1960,1050,1.5,OFFI,-1,w=(0,600,B-1.2,B+.5),hold=h if t>=give else None,arm=((40,-20),(B+.7,.5,(84,-50)),(give+.4,.4,(74,-74))),focus=.6)
    t<B and question(c,860,360,190,(t-.6)/.35);label(c,'SOMETHING ISN’T RIGHT',800,120,t-.3 if T<b else -1,68);label(c,'HE HANDS IT TO THE AUTHORITIES',800,120,T-b-.1,62,bg=YE)
def counterroom(c,t):
    """a post office around 1900, seen from the side of the customer"""
    room(c,t,'C9B48A','C1AB7E','6B4632',850,150);[[rr(c,70+i*78,250+j*78,68,68,4,pt('8A6A44')) for i in range(6)] for j in range(5)];[(rect(c,80+((i*5+j*3)%6)*78+q*14,262+j*78+22,10,40,('F3E7CF','D9C9A8')[q%2])) for i in range(6) for j in range(5) for q in range((i+j)%4)]
@shot(v(36)-.2)
def stafflist(c,t,T):
    a=wd(36,'about')-.1;b=v(37)-.1;d=v(38)-.1;B=b-T+t;D=d-T+t;counterroom(c,t)
    if T<d:
        pp(c,'sc',t,330,1050,1.5,CLRK,1,focus=(.8,(B+.3,.4,0.)),head=(.12,(B+.2,.3,-.04),(B+.55,.3,.08),(B+.9,.3,-.04)),arm=((70,-60),(B+.3,.4,(80,-100))),smile=.0);desk_(c,470,900,870,'7A4A2E',1100);rr(c,560,852,130,12,3,pt('FFF8E6'));pp(c,'so',t,1050,1050,1.5,OFFI,-1,arm=((60,-50),(1.2,.4,(74,-74))),lean=.06,hold=inhand('letter'))
        k=back((t-.3)/.35);board(c,1540,560,620,760,k,'OUR OWN EXAMPLE LIST')
        if k>.8:
            rect(c,1270,212,540,690,'FFF8E6');text(c,'IS POTTER ONE OF THEM?',1540,280,46,'6B5C50');w=sm((T-a)/(b-a+.9))
            for i in range(8):y=350+66*i;text(c,('Postmaster','Assistant','Clerk','Clerk','Stamp seller','Mail carrier','Mail carrier','Messenger')[i],1340,y+16,46,'4A4A6A',1.,'l');c.drawCircle(1306,y,8,pt('C9B48A'));w>(i+.6)/8 and cross_(c,1756,y-2,14,(w-(i+.6)/8)*8,'C9A09A')
            0<w<1 and rect(c,1278,322+66*7*w,524,56,YE,.45)
        label(c,'DO YOU KNOW A MR. POTTER?',760,120,T-a if T<b else -1,62);label(c,'NEVER WORKED HERE',760,120,T-b,76,bg=YE)
    else:
        u=T-d;c.drawPaint(pt('22305E',.8*sm(u/.25)));silh(c,960,960,1.9,'8E97C4',True,True,u+.2);label(c,'SO WHO IS HE?',800,120,u-.05,84,bg=YE)
NOI=cl('7A6A4A','3A3A44','2B1D2E','E0B08E',hk='bowler',hat='5B4A34',mo='2B1D2E')
@shot(v(39)-.2)
def neworleans(c,t,T):
    b=v(40)-.1;d=wd(40,'John')-.1;B=b-T+t;office(c,t,'8A7A9A','827292');owin(c) if 0 else None;reads(c,'no',t,600,1050,1.5,NOI,curious=(1.,(B,.4,.2)),smile=(.0,(B,.4,.7)),head=(.12,(B,.4,-.02)),gaze=(1,.3));board(c,1330,560,620,760,back((t-.2)/.35),None)
    if t>.5:silh(c,1330,800,1.35,'8E97C4',False,T<d,9.);f=abs(cos(min(1,max(0,(T-d)/.4))*pi));nm='A. B. POTTER' if T<d+.2 else 'JOHN CURTAIN';c.save();c.translate(1330,850);c.scale(1,max(.05,f));plate(c,nm,0,0,9,66,bg='7A4A2E' if T<d+.2 else 'C8344A');c.restore()
    label(c,'AN INSPECTOR IN NEW ORLEANS',800,120,t-.2 if T<b else -1,64);label(c,'HE THINKS IT’S JOHN CURTAIN',800,120,T-d,66,bg=YE)
@shot(v(41)-.2)
def witness(c,t,T):
    a=wd(41,'and they')-.1;b=v(42)-.1;d=v(43)-.1;A,B,D=a-T+t,b-T+t,d-T+t;room(c,t,'B9A8C9','AF9DC0','6B4632',850,160)
    pp(c,'wa',t,330,1050,1.5,cl('4C9A66','3A3648','7A4A32','F0BFA0',hk='bowler'),1,head=(0.,(A,.25,.12),(A+.3,.25,-.04),(A+.6,.25,.1)),arm=((40,-20),(B,.35,(96,-104))),focus=.6);pp(c,'wb',t,600,1056,1.5,cl('C9793E','33384A','2B1D2E','8A5636'),1,head=(0.,(A+.2,.25,.12),(A+.5,.25,-.04),(A+.8,.25,.1)),arm=((40,-20),(B+.1,.35,(96,-104))),focus=.6);pp(c,'jc',t,1330,1050,1.5,JCP,-1,smile=(.8,(B,.3,.1)),fear=(0.,(B,.3,.7),(D,.4,0.)),sad=(0.,(D,.4,1.)),head=(-.04,(D,.5,.26)),lean=(-.03,(B,.3,-.08),(D,.5,.08)),arm=((40,-20),(B,.3,(60,-110)),(D,.5,(36,-20))));T>b and T<d and spk(c,1330,330,60*back((T-b)/.3),YE);label(c,'TWO WITNESSES',800,120,t-.1 if T<b else -1,70);label(c,'BOTH SAY IT’S HIM',800,120,T-b if T<d else -1,84,bg=YE);label(c,'HE CONFESSES',800,120,T-d,76)
@shot(v(44)-.2)
def fakeinsp(c,t,T):
    a=v(45)-.1;b=wd(45,'to scare')-.1;d=wd(45,'and get')-.1;e=v(46)-.1;A,B,D=a-T+t,b-T+t,d-T+t;counterroom(c,t)
    pp(c,'fc',t,420,1050,1.5,CLRK,1,fear=(0.,(B,.35,1.)),lean=(0.,(B,.35,-.1),(D,.4,0.)),arm=((50,-50),(B,.35,(60,-150)),(D+.3,.5,(88,-50)),(D+1.6,.4,(50,-40))),arm2=((40,-20),(B,.35,(74,-140)),(D,.4,(40,-20))));pp(c,'fj',t,1960,1050,1.5,dict(JCP,hk='bowler',hat='3A3E44',band='1F1C2C'),-1,w=(0,560,A-.2,A+1.6),smile=(.6,(B,.3,-.6)),focus=(0.,(B,.3,1.)),lean=(.03,(B,.3,.14)),arm=((40,-20),(B-.1,.35,(100,-100)),(D+.4,.5,(86,-46)),(D+1.7,.4,(60,-90))));desk_(c,560,960,870,'7A4A2E',1100);u=sm((T-d-.7)/.9);T>d+.5 and T<d+2.6 and [note(c,lerp(640,890,u)+6*i,856-3*i,1.5,-4+4*i,True) for i in range(5)]
    label(c,'AND THERE WAS MORE',800,120,t-.1 if T<a else -1,70);label(c,'HE PLAYED A POSTAL INSPECTOR',800,120,T-wd(45,'played')+.1 if T<b else -1,64,bg=YE);label(c,'TO SCARE POSTAL WORKERS',800,120,T-b if T<d else -1,66);label(c,'...AND GET THEIR MONEY',800,120,T-d if T<e else -1,68);label(c,'PRETENDING TO BE “THE GOVERNMENT”',800,120,T-e,58,bg=YE)
@shot(v(47)-.2)
def oneyear(c,t,T):
    b=wd(47,'a year')-.1;room(c,t,'7A8090','727888','4A4E5C',850,160);rr(c,1180,770,460,40,6,pt('5B4A3E'));[rect(c,q,810,24,120,'3E3430') for q in(1210,1590)];pp(c,'jp',t,900,1050,1.5,cl('8E9AA8','8E9AA8','2A1E1A','F0BFA0',mo='2A1E1A'),1,sad=1.,head=.26,lean=.1,gaze=(1,.8));k=sm((t-.2)/.5);[rect(c,i*150-10,0,22,1090*k,'2E3446') for i in range(14)];k>.9 and [rect(c,-20,y,1960,20,'2E3446') for y in(300,880)];label(c,'NOW IN A REAL GOVERNMENT BUILDING',800,120,T-wd(47,'in one'),56) if 0 else None;label(c,'ONE YEAR IN A GOVERNMENT PRISON',800,120,T-b,62,bg=YE)
# ================================================================ 7 Marbury
card(ve(47)+.95,7)
def marb(c,t):
    sky(c,[(0,'8FCFE6'),(420,'DCEFEF')]);clouds(c,t,12,110,n=4);wavy(c,640,'7FA868',16,.004,.6);[(c.drawPath(tube([(x,780),(x+4,470)],[20,14]),pt('6B4A34')),c.drawCircle(x,360,150,pt('5E9450')),c.drawCircle(x-80,430,110,pt('6BA35A'))) for x in(1660,)];rect(c,-20,760,1960,400,'9AC07A');postoffice(c,700,900,t);rect(c,-20,898,1960,60,'C9C4B8');rect(c,-20,952,1960,240,'8A8F98');[rect(c,i*230,1046,120,10,'F3E3A8') for i in range(9)]
def car09(c,x,g,s,t,v):
    """a car of 4.8 m beside people of size s"""
    police30(c,x,g+8*s*2.05,s*2.05,t,v,fx=-1)
@shot(v(48)-.2)
def marbury(c,t,T):
    marb=__import__('fixes').marb
    a=v(49)-.1;b=wd(49,"says")-.1;d=v(50)-.1;A,B=a-T+t,b-T+t;marb(c,t);t>A-.2 and pp(c,'en',t,980,962,.98,ENN,1,w=(-240,0,A-.2,A+1.),fear=(0.,(B,.3,1.)),arm=((40,-20),(B,.4,(84,-120)),(B+1.,.4,(60,-60)),(B+1.7,.4,(90,-110)),(B+2.8,.4,(50,-40))),arm2=((30,-20),(B+.4,.4,(70,-110))));label(c,'MARBURY, MARYLAND · 2009',800,110,t-.2 if T<a else -1,66,bg=YE);label(c,'HE RUNS THE SMALL POST OFFICE',800,110,T-a if T<b else -1,62);label(c,'HE REPORTS A ROBBERY',800,110,T-b if T<d else -1,66,bg=YE);label(c,'GILBERT ENNIS',800,110,T-d,72)
@shot(v(51)-.2)
def helpers(c,t,T):
    b=wd(51,"and the sheriff")-.1;d=wd(51,'come')-.1;O=1.75;t>O and (cam_(c,1.12,980,640,960,690));__import__('fixes').marb(c,t);pp(c,'eh',t,600,962,.98,ENN,1,curious=.4,relief=(0.,(1.9,.4,.6)),arm=((40,-20),(1.2,.4,(60,-140)),(2.6,.4,(44,-30))));u=1-(1-min(1,t/1.5))**2;x=lerp(2500,1690,u);__import__('fixes').car(c,x,968,.98,t,-x);t>O and [pp(c,'he%d'%i,t,870+i*200,970+6*i,.98,q,-1,focus=.5,arm=((40,-20),(O+.3+.2*i,.4,(80,-60)),(O+1.3+.2*i,.4,(44,-30)))) for i,q in enumerate((OIG,SHE))];c.resetMatrix();label(c,'THE POSTAL SERVICE’S INVESTIGATORS',800,110,t-.4 if T<b else -1,54);label(c,'AND THE SHERIFF’S OFFICE',800,110,T-b if T<d else -1,60);label(c,'THEY COME TO HELP HIM',800,110,T-d,66,bg=YE)
def inside(c,t):
    room(c,t,'C9D6DE','BFCDD6','7E8791',850,140);[[(rr(c,70+i*84,290+j*84,74,74,5,pt('8FA3B5')),c.drawCircle(124+i*84,330+j*84,5,pt('E8C27A'))) for i in range(5)] for j in range(5)];rr(c,620,210,480,84,10,pt('2F5EA8'));text(c,'POST OFFICE',860,272,56,'FFFFFF');door(c,1690,852,1.35,'5E6C84','BFE0EE')
@shot(v(52)-.2)
def listen(c,t,T):
    b=wd(52,'and they')-.1;B=b-T+t;inside(c,t);desk_(c,1020,1330,870,'8A9AA8',1100);rr(c,1090,800,150,60,6,pt('5E6C84'));rr(c,1100,790,130,14,4,pt('3A4456'));pp(c,'o1',t,420,1050,1.5,OIG,1,hold=inhand('letter'),arm=((74,-74),),focus=.7,head=(.1,(B,.4,.0)));pp(c,'o2',t,740,1056,1.5,SHE,1,w=(0,60,B,B+.8),focus=.6,lean=(.02,(B+.8,.4,.16)),head=(0.,(B+.8,.4,.12)),arm=((40,-20),(B+.9,.4,(80,-50))));pp(c,'e2',t,1500,1050,1.5,ENN,-1,fear=.5,arm=((70,-80),(.7,.4,(90,-120)),(1.6,.4,(60,-60)),(2.4,.4,(88,-110)),(B,.4,(44,-30))),arm2=((40,-30),(1.1,.4,(80,-90)),(B,.4,(36,-24))));label(c,'THEY LISTEN TO HIS STORY',800,120,t-.1 if T<b else -1,66);label(c,'THEY LOOK AT THE EVIDENCE',800,120,T-b,66)
def piece(c,x,y,s,h,knob,r=0.):
    G(c,x,y,s,r);p=skia.Path();p.moveTo(-150,-120);p.lineTo(150,-120);p.lineTo(150,-34)
    if knob=='o':p.cubicTo(230,-84,230,84,150,34)
    p.lineTo(150,120);p.lineTo(-150,120);p.lineTo(-150,-120);p.close();fill(c,p,h,10,.16);c.restore()
@shot(v(53)-.2)
def nofit(c,t,T):
    dots(c,'2F7F8A','388A95',t);b=wd(53,"don't")-.1;n=T-b;u=sm((t+.2)/.6);hit=abs(sin(max(0,n)*7))*math.exp(-max(0,n)*1.6)*46 if n>0 else 0;x1=lerp(260,650,u)-hit;x2=lerp(1660,1200,u)+hit*.8;piece(c,x1,570,1.2,'FFCD40','o');piece(c,x2,570,1.2,'E77C8A','o',180);text(c,'WHAT HE',x1-20,555,60,NV);text(c,'SAYS',x1-20,625,60,NV);text(c,'WHAT THEY',x2+20,555,60,NV);text(c,'FIND',x2+20,625,60,NV);n>.2 and cross_(c,928,840,70,(n-.2)/.3);label(c,'THEY DON’T MATCH',800,120,n,80,bg=YE)
@shot(v(54)-.2)
def himself(c,t,T):
    b=v(55)-.1;d=wd(55,'and the')-.1;B,D=b-T+t,d-T+t;inside(c,t);desk_(c,1020,1330,870,'8A9AA8',1100);o=sm((T-b)/.35);rr(c,1090,800,150,60,6,pt('5E6C84'));rr(c,1100,800-50*o,130,14+48*o,4,pt('3A4456'));pp(c,'o3',t,400,1050,1.5,OIG,1,focus=.8,head=(.1,(.6,.4,0.)),arm=((60,-60),(D+.3,.4,(98,-102))));pp(c,'o4',t,800,1056,1.5,SHE,1,focus=.8,lean=(.02,(B-.2,.4,.12),(D,.4,.02)),arm=((40,-20),(B,.4,(80,-50)),(D+.5,.4,(98,-102))));pp(c,'e3',t,1500,1050,1.5,ENN,-1,curious=(.6,(D,.3,0.)),fear=(0.,(D,.3,1.)),lean=(0.,(D,.3,-.1)),arm=((40,-20),(D+.1,.35,(60,-120))))
    k=back((T-b-.2)/.35) if T<d+.6 else 1-sm((T-d-.6)/.25);board(c,1170,470,420,300,k,None);k>.8 and [wst(c,1050+80*i,470,.18) if i in(0,) else c.drawRect(skia.Rect.MakeXYWH(1050+80*i-27,470-32,54,64),ln_('FFFFFF',5,(12,9))) for i in range(4)];label(c,'NOW THEY LOOK AT HIM',800,120,t-.1 if T<b else -1,68);label(c,'STAMPS ARE MISSING',800,120,T-b if T<d else -1,70);label(c,'IT ALL POINTS TO ENNIS',800,120,T-d,70,bg=YE)
@shot(v(56)-.2)
def nine(c,t,T):
    b=v(57)-.1;d=wd(57,'and he had')-.1;court(c,t);judge(c,t);gavel(c,1240,516,T-wd(56,'guilty')-.1,1.);pp(c,'e4',t,330,1050,1.45,ENN,1,sad=1.,head=.24,lean=.08,gaze=(1,.7));desk_(c,130,560,850,'8A5432',1100);stamp(c,'GUILTY',760,330,T-wd(56,'guilty') if T<b else -1,96)
    if T>b:
        panel(c,1160,800,980,430,back((T-b)/.3));[cal(c,780+(i%5)*190-0+(95 if i>4 else 0),700+(i//5)*190,.52,str(i+1),'MONTH',back((T-b-.08-.07*i)/.25)) for i in range(9)] if T<d+.1 else tagp(c,1175,800,'PAY BACK: ALMOST $60,000',back((T-d-.1)/.35),YE,72)
    label(c,'STEALING THE STAMPS HIMSELF',800,120,T-wd(56,'to stealing') if T<b else -1,64,bg=YE);label(c,'NINE MONTHS IN PRISON',800,120,T-b if T<d else -1,70);label(c,'AND THE MONEY BACK',800,120,T-d,70)
@shot(v(58)-.2)
def caller(c,t,T):
    marb=__import__('fixes').marb
    b=wd(58,'and the thief')-.1;B=b-T+t;marb(c,t);[pp(c,'ca%d'%i,t,330+i*190,966+8*i,.98,q,1,focus=.7,head=(0.,(.5+.2*i,.35,-.12),(1.2+.2*i,.35,.12),(B,.3,0.)),arm=((40,-20),(.3+.2*i,.4,(60,-150)),(B+.3,.4,(98,-102)))) for i,q in enumerate((OIG,SHE))];pp(c,'cb',t,1120,962,.98,ENN,-1,smile=(-.2,),curious=(.5,(B+.6,.3,0.)),fear=(0.,(B+.6,.3,1.)),head=(0.,(B+1.2,.4,.2)),arm=((40,-20),(B+.6,.3,(60,-130))));u=sm((T-b)/.6);u>0 and c.drawPath(ell(1115,770,150,230),ln_(RD,12,(30,20),u));label(c,'LOOKING FOR A THIEF...',800,110,t-.1 if T<b else -1,68);label(c,'...AND HE’D CALLED THEM HIMSELF',800,110,T-b-.2,60,bg=YE)
# ================================================================ 6 the will
card(ve(58)+.95,6)
def farm(c,t,dusk=0.):
    """the horizon is at eye height of the people in front, so the house stands far away and is the right size there"""
    sky(c,[(0,'8FBFD6'),(300,'C9DDE0'),(520,'F3E3C0')]);clouds(c,t,8,120,n=3);wavy(c,520,'8EA6A0',26,.003,.4);wavy(c,566,'A3B870',10,.004,1.2);rect(c,-20,590,1960,600,'8FAE5E');[c.drawPath(poly([(960+(i-8)*46,592),(960+(i-8)*330,1100)],False),ln('7E9A50',7)) for i in range(17)]
    G(c,560,668,.95);c.drawPath(ell(0,2,330,16),pt('7E9A50'));rect(c,-250,-300,500,300,'F3EBDC');[c.drawLine(-250,-30-34*i,250,-30-34*i,ln('DDD2BE',4)) for i in range(8)];fill(c,poly([(-300,-290),(300,-290),(220,-440),(-220,-440)]),'5A4650',10,.2);rect(c,120,-520,56,110,'9A5A48');[(rr(c,q,-250,70,92,4,pt('8FB4C4')),c.drawLine(q+35,-250,q+35,-158,ln('F3EBDC',5))) for q in(-210,-90,20,140)];rr(c,-44,-140,88,140,4,pt('6B4A3A'));rect(c,-280,-150,560,16,'DDD2BE');[rect(c,q,-140,14,140,'E8DECB') for q in(-270,-150,140,258)];c.restore()
NIE=[cl('3A3A48','2A2A34','C9C4BC','F0BFA0',hk='bowler',hat='23233A'),cl('4A3E4A','2E2A34','5B4334','E9B592'),cl('3E4656','2A2E3A','8A5636','F0BFA0')]
@shot(v(59)-.2)
def farmer(c,t,T):
    a=v(60)-.1;b=v(61)-.1;d=wd(61,'and nobody')-.1;D=d-T+t;farm(c,t);[pp(c,'nf%d'%i,t,1060+i*250,1040,1.35,q,(1,-1,-1)[i],sad=(1.,(D,.5,.3)),curious=(0.,(D+.3*i,.4,.9)),head=(.24,(D+.2*i,.4,.02)),arm=((36,-20),(D+.4*i,.4,(60,-140)),(D+1.4+.2*i,.4,(70,-40)))) for i,q in enumerate(NIE)];label(c,'VIRGINIA, 1912',800,120,t-.1 if T<a else -1,76,bg=YE);label(c,'GEORGE NICHOLAS HAS DIED',800,120,T-a if T<b else -1,64);label(c,'NO CHILDREN...',800,120,T-b if T<d else -1,72);label(c,'...AND NO WILL',800,120,T-d,76,bg=YE)
def study_(c,t,L=0.):
    room(c,t,'7A5A50','735349','4A342E',850,150);window_(c,1480,240,260,360,lambda c:(rect(c,1460,220,400,460,'2C3A66'),stars(c,t,60)),'3E2A24');rect(c,60,400,360,16,'4A342E');[rr(c,76+i*48,316+(i%3)*8,38,84-(i%3)*8,3,pt(('8A3A3E','3E5E8A','C9973E','4C6E5A')[i%4])) for i in range(7)]
@shot(v(62)-.2)
def whatis(c,t,T):
    b=wd(62,'who gets')-.1;dots(c,'E8D3A4','E0C894',t);k=back(t/.3);G(c,480,570,k*1.);rect(c,-210,-290,440,600,NV,.2);rect(c,-220,-300,440,600,'FFF8E6');text(c,'WILL',0,-190,110,'4A3A34');__import__('fixes').rows_(c,[('My house goes to…',46),None,None,None,None,('My money goes to…',46)],-180,-160,370,t);c.restore()
    for i,(q,s) in enumerate(((lambda c:(G(c,0,60,1.2),house(c,0,0,1.,'F3EBDC'),c.restore()),'THE HOUSE'),(lambda c:[bill(c,-10+8*j,34-22*j,.72) for j in range(4)],'THE MONEY'))):
        y=400+350*i;n=back((T-b-.35*i)/.3);arrow(c,(740,570),(960,y),NV,sm((T-b-.35*i+.2)/.3),12)
        if n>0:G(c,1140,y,n);rr(c,-140,-120,280,240,20,pt('FFFFFF'));q(c);c.restore();person_icon(c,1500,y,2.2*n,('3E8FC9','C8344A')[i]);arrow(c,(1310,y),(1410,y),NV,sm((T-b-.35*i-.25)/.3),12)
    label(c,'A WILL SAYS WHO GETS WHAT',800,110,t-.2,68,bg=YE)
@shot(v(63)-.2)
def paper_(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    b=v(64)-.1;d=wd(64,'and it')-.1;e=v(65)-.1;B,E=b-T+t,e-T+t;study_(c,t);reads(c,'pn',t,600 if t>1.2 or 1 else 0,1050,1.5,NIE[2],curious=(0.,(.8,.4,1.),(E,.3,.2)),focus=(0.,(E,.3,.8)),head=(.1,(E,.4,.02)),gaze=(1,.3),lean=(.03,(E,.4,-.04)));__import__('fixes').real(c,1200,560,t-1.,'WILL',[('This is the will of',46),('George Nicholas.',46),None,('I leave something to',46),('Ella McClendon.',46,None,'FFE27A','Ella McClendon.',d-T+t-1.)],T-b-.4,w=600,h=760,s=1.06);T>e and question(c,1640,560,300,(T-e)/.3);label(c,'WEEKS LATER, A PAPER TURNS UP',800,120,t-.2 if T<b else -1,62);label(c,'IT SAYS IT’S HIS WILL',800,120,T-b if T<d else -1,72);label(c,'SOMETHING FOR ELLA McCLENDON',800,120,T-d if T<e else -1,62);label(c,'SUSPICIOUS',800,120,T-e,84,bg=YE)
@shot(v(66)-.2)
def suspected(c,t,T):
    b=v(67)-.1;d=wd(67,'and she')-.1;study_(c,t)
    if T<b:
        pp(c,'si',t,470,1050,1.5,INS12,1,focus=1.,lean=(.03,(1.,.5,.14)),head=(0.,(1.,.5,.12)),arm=((40,-20),(1.,.5,(80,-60))));table(c,720,1180,830,1050);G(c,900,818,1.);rr(c,-16,-66,32,66,6,pt('5E8A6A'));rr(c,-9,-84,18,22,4,pt('3A5A46'));c.restore();G(c,1040,818,1.);rr(c,-18,-34,36,34,5,pt('E8EEF2'));c.restore();k=back((T-wd(66,'poisoned')+.7)/.35);board(c,1500,520,460,560,k)
        if k>.8:G(c,1500,540,1.);rr(c,-90,-110,180,270,26,pt('5E8A6A'));rr(c,-46,-190,92,96,14,pt('3A5A46'));rr(c,-74,-30,148,130,8,pt('FFF8E6'));question(c,0,78,120,1.);c.restore()
        label(c,'POISONED?',800,120,T-wd(66,'poisoned')+.3,84,bg=YE);label(c,'WHAT THE INVESTIGATORS THOUGHT',1440,900,t-.3,50)
    else:
        dots(c,'2F5A6E','38667A',t);silh(c,480,960,1.7,'22384A',True,False)
        for i,(s,x) in enumerate((('MURDER',b),('FAKING THE WILL',d))):
            n=back((T-x)/.3);n>0 and (G(c,1290,430+290*i,n),rr(c,-450,-115,900,230,26,pt('FFFFFF')),text(c,s,0,-14,84,NV),rr(c,-230,18,460,72,36,pt('BDF0C8')),text(c,'NEVER CONVICTED',0,74,56,NV),c.restore())
        label(c,'ELLA McCLENDON',800,110,T-b,66)
@shot(v(68)-.2)
def checks(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    b=v(69)-.1;d=wd(69,'and for')-.1;B=b-T+t;D=d-T+t;ELL=cl('6E4A7A','4A3454','4A3226','E9B592')
    if T<b:farm(c,t);pp(c,'el',t,1300,1040,1.35,ELL,-1,fear=(0.,(.7,.4,.5)),arm=((40,-20),(.7,.4,(60,-110))));pp(c,'e5',t,-100,1040,1.35,INS12,1,w=(0,560,-.4,1.2),focus=1.,arm=((40,-20),(1.2,.4,(98,-100))));pp(c,'e6',t,-340,1046,1.35,COP,1,w=(0,540,-.4,1.3),focus=1.);label(c,'ARRESTED, FOR SOMETHING ELSE',800,120,t-.2,64,bg=YE)
    else:
        room(c,t,'A8B49A','A0AC92','5E4A3A',850,160);pp(c,'ec',t,470,1050,1.5,ELL,1,smile=.4,arm=((50,-40),(B+.3,.4,(88,-54)),(B+1.4,.4,(50,-40))));pp(c,'ek',t,1010,1050,1.5,CLRK,-1,arm=((50,-40),(B+1.3,.4,(88,-54)),(B+2.2,.4,(50,-40))));desk_(c,600,880,870,'7A4A2E',1100);u=sm((T-b-1.)/.4);G(c,lerp(660,760,u),858,1.5);c.scale(1,.45);rr(c,-20,-9,40,18,2,pt('D6E6EE'));c.restore();T>b+1.8 and [note(c,700+7*i,858-3*i,1.5,3*i,True) for i in range(4)];k=back((T-b-.3)/.35);board(c,1520,500,640,380,k);k>.8 and (__import__('fixes').cheque(c,1520,500,1.36),stamp(c,'FAKE',1640,570,T-wd(69,'fake')-.2,96))
        T>d and (c.drawPaint(pt('22305E',sm((T-d)/.3))),[cal(c,330+315*i,560,1.05,str(i+1),'YEAR',back((T-d-.12*i)/.3)) for i in range(5)]);label(c,'MONEY FOR FAKE CHECKS',800,120,T-b if T<d else -1,70);label(c,'FIVE YEARS IN PRISON',800,120,T-d,76,bg=YE)
@shot(v(70)-.2)
def holds(c,t,T):
    a=v(71)-.1;b=wd(71,'but it')-.1;d=wd(71,'and not')-.1;court(c,t);judge(c,t);gavel(c,1240,516,T-b-.6,1.);[pp(c,'ho%d'%i,t,x,1050,1.4,q,f,curious=.5,arm=((40,-20),(b-T+t+.2,.4,(86,-60)))) for i,(x,q,f) in enumerate(((250,NIE[1],1),(830,cl('6E4A7A','4A3454','4A3226','E9B592'),-1)))];table(c,430,650,860,1050);G(c,540,846,1.4,0);c.scale(1,.4);rect(c,-24,-32,48,64,'FFF8E6');c.restore();T>d and [question(c,540,420,200,(T-d-.2)/.3),[note(c,520+8*i,560-6*i,2.2,-6+6*i) for i in range(4)]];label(c,'AND THE WILL?',800,120,t-.1 if T<a else -1,76);label(c,'A COURT LOOKED AT IT',800,120,T-a if T<b else -1,66);label(c,'DECIDED: WHO HOLDS THE PAPER',800,120,T-b if T<d else -1,62,bg='BDF0C8');label(c,'NOT DECIDED: WHO GETS THE MONEY',800,120,T-d,58,bg=YE)
@shot(v(72)-.2)
def unknown(c,t,T):
    b=wd(72,'our sources')-.1;study_(c,t);__import__('fixes').real(c,1270,560,t-.05,'WILL',[('This is the will of',46),('George Nicholas.',46),None,('I leave something to',46),('Ella McClendon.',46)],9.,w=600,h=760,s=1.06);question(c,1730,620,330,(t-.4)/.4);ex(c,('uk',1),t,560,g=1050,s=1.5,pose=P(curious=(1.,(b-T+t+.4,.4,.3)),head=.06,arm=((70,-140),(b-T+t,.4,(86,-80))),arm2=((40,-20),(b-T+t,.4,(70,-84))),gaze=(1,.1)));label(c,'WHERE DID IT COME FROM?',800,120,t-.1 if T<b else -1,66);label(c,'OUR SOURCES DON’T SAY',800,120,T-b,70,bg=YE)
