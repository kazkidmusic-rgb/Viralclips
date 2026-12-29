from z import *
from b1 import mailbox,house,street
from b2 import counterroom,OFFI
# ================================================================ 5 the diner
card(ve(72)+.95,5)
@shot(v(73)-.2)
def stlouis(c,t,T):
    b=v(74)-.1;d=v(75)-.1;B=b-T+t
    if T<b:
        __import__('fixes').street(c,t);c.drawPaint(pt('14204A',.5));w=[(430,470),(430,560)];X=t-.6;pp(c,'ro',t,760,975,.98,CALL,1,w=(0,1500,1.2,4.6),focus=.8,arm=(52,-24),hold=lambda c,h1,h2:(sack(c,float(h1[0]),float(h1[1])+66,.42),c.drawCircle(float(h1[0]),float(h1[1])-10,11,pt('23233A'))));label(c,'ST. LOUIS, 1911',800,110,t-.1,76,bg=YE);stamp(c,'ROBBED',700,640,T-wd(73,'robbed'),110)
    else:
        counterroom(c,t);k=back((T-b)/.3);G(c,1180,560,max(.01,k),-2);rr(c,-290,-380,580,780,8,pt(NV,.2));rr(c,-300,-390,580,780,8,pt('F0DDB0'));text(c,'WANTED',-10,-270,136,'5B3A2A');rect(c,-210,-230,400,420,'D9BE88');c.save();c.clipRect(skia.Rect.MakeXYWH(-210,-230,400,420));silh(c,-10,200,1.2,'5B4334',False,T<d,9.);c.drawPath(smooth([(-98,-150),(-84,-204),(-10,-222),(70,-204),(88,-150),(-10,-138)],40),pt('4A3428'));c.restore();T>d-.05 and text(c,'DANIEL CALLAHAN',-10,290,68*min(1,(T-d+.05)*5),'5B3A2A');c.restore();T>b+.5 and label(c,'ENLARGED',1180,964,9.,40);pp(c,'wi',t,470,1050,1.5,INS12,1,focus=1.,arm=((40,-20),(B+.4,.4,(98,-104))),lean=.05);label(c,'THE MAN THEY WANT',800,110,T-b,72,bg=YE)
@shot(v(76)-.2)
def london(c,t,T):
    b=wd(76,'and he')-.1;d=v(77)-.1;m=Mp(-44,43,17.);atlantic(c,m);A,B=m(-90.2,38.6),m(-.1,51.5);P_=[A,m(-74,40.6),(960,380),m(-8,49.8),B];u=sm((t-.1)/2.);q=dashp(c,P_,u);q is not None and u<1 and q[0]>m(-74,40.6)[0]+60 and steamship(c,*q,.32,t);city(c,m,-90.2,38.6,'ST. LOUIS',9.,70);city(c,m,-.1,51.5,'LONDON',t-1.2,-40)
    label(c,'CHASED TO LONDON',800,110,t-.1 if T<b else -1,76);stamp(c,'CAUGHT',800,800,T-b if T<d else -1,130);stamp(c,'...AND GONE AGAIN',800,800,T-d,110,'2F5EA8')
WALLD='E6C9A0'
def diner(c,t,sign=True):
    room(c,t,WALLD,'DEBE92','7A4E3A',850,140);window_(c,90,250,420,330,lambda c:(rect(c,70,230,480,480,'C9DCE0'),rect(c,70,470,480,200,'A89A8A'),[rect(c,90+i*150,300-(i%2)*30,120,240,('B5785A','A8685A')[i%2]) for i in range(3)]),'7A4A2E');sign and (rr(c,1080,240,300,88,8,pt('C8344A')),text(c,'DINER',1230,306,68,'FFF3DA'));shelf(c,1060,470,340,lambda c,x,y,i:(rr(c,x-15,y-26,30,26,5,pt(('F4F6F8','E77C8A','9CD0EA')[i%3]))),6)
def ddoor(c,op=0.):door(c,1690,852,1.4,'7A4A2E','BFE0EE',op)
def plate_(c,x,y,s,eggs=True):G(c,x,y,s);c.drawPath(ell(0,0,100,24),pt('FFFFFF'));c.drawPath(ell(0,-3,76,16),pt('E3E8EE'));eggs and [(c.drawPath(ell(q,-8,34,13),pt('FFFFFF')),c.drawPath(ell(q+2,-13,13,9),pt('FFB52E'))) for q in(-30,30)];c.restore()
def cup(c,x,y,t,s=.62):steam(c,x,y-50*s,t,4,8,60,.3,.5,int(x));rr(c,x-26*s,y-52*s,52*s,52*s,5,pt('F4F6F8'));c.drawCircle(x+32*s,y-28*s,13*s,ln('F4F6F8',7*s))
def dtable(c,x0,x1,y=850,g=1062):table(c,x0,x1,y,g,'B5463E')
SG=1125      # people who sit: their feet are below the picture edge of the table, only the upper body shows above it
def seated(c,key,t,x,cols,f=1,**p):
    """somebody on a chair: the chair back, then the body, legs hidden by the table in front"""
    rr(c,x-f*96-14,720,28,330,8,pt('5B3A2A'));rr(c,x-86,930,172,22,6,pt('5B3A2A'));[rect(c,q,940,16,116,'4A2E22') for q in(x-80,x+64)]
    c.save();c.clipRect(skia.Rect.MakeLTRB(-20,-20,1940,936));pp(c,key,t,x,SG+30,1.5,cols,f,**p);c.restore();c.drawPath(tube([(x-f*10,918),(x+f*96,922)],[34,28]),pt(cols['tro']));c.drawPath(tube([(x+f*96,922),(x+f*104,1036)],[25,20]),pt(cols['tro']));c.drawPath(smooth([(x+f*78,1026),(x+f*126,1026),(x+f*158,1052),(x+f*78,1054)],20),pt('4A2E22'))
@shot(v(78)-.2)
def stop(c,t,T):
    b=v(79)-.1;d=wd(79,'and they')-.1;B,D=b-T+t,d-T+t
    if T<d:
        sky(c,[(0,'F2C48E'),(400,'F7DDB4'),(700,'FBEBD2')]);clouds(c,t,8,110,n=3);rect(c,-20,160,1240,740,'9A6A52');[rect(c,-20,190+i*60,1240,5,'8A5C46') for i in range(12)];rect(c,-20,120,1260,40,'5B4334');[(rr(c,120+i*380,430,170,240,6,pt('FFE3A0')),c.drawLine(205+i*380,430,205+i*380,670,ln('5B4334',8))) for i in(0,2)];door(c,590,898,1.4,'5B3A2A','FFE3A0');rr(c,390,176,400,62,8,pt('FFF3DA'));text(c,'ST. LOUIS',590,226,54,'5B3A2A');rect(c,-20,896,1960,300,'B9A98E');rect(c,-20,896,1960,14,'8A7A62');pp(c,'s1',t,560,1040,1.4,CALL,1,w=(-560,120,-.4,2.4),smile=.5,arm=((40,-20),(B+.4,.4,(70,-130)),(B+1.6,.4,(40,-20))));pp(c,'s2',t,840,1044,1.4,PAL,1,w=(-560,120,-.4,2.4),joy=.5);wallclock(c,1010,480,t) if 0 else None
        clock(c,1520,430,120,5+t*.04,1.);rect(c,1508,550,24,350,'4A4258');label(c,'ONE YEAR LATER: BACK IN TOWN',800,120,t-.1 if T<b else -1,62,bg=YE);label(c,'WAITING FOR A TRAIN',800,120,T-b,70)
    else:
        diner(c,t);ddoor(c);pp(c,'s3',t,1900,1050,1.5,CALL,-1,w=(0,520,-.3,2.),smile=.6);pp(c,'s4',t,2130,1056,1.5,PAL,-1,w=(0,520,-.3,2.),joy=.7);label(c,'SOMETHING TO EAT FIRST',800,120,T-d-.2,70);recon(c,t-.5,420)
def tables(c,t,insp=True,food=True,CX=1000,left=True,**k):
    pass
def scene(c,t,key,ins=None,cal_=None,pal=None,eggs=True,walkin=None):
    """the inspector on the left at his own table, the two friends on the right; every table stands in front of its people"""
    if ins is not None:seated(c,key+'i',t,300,INS12,1,**ins)
    if cal_ is not None:seated(c,key+'c',t,900,CALL,1,**cal_)
    if pal is not None:seated(c,key+'p',t,1420,PAL,-1,**pal)
@shot(v(80)-.2)
def other(c,t,T):
    b=v(81)-.1;B=b-T+t;z=lerp(1.,1.07,sm((T-b)/1.4));cam_(c,z,960,540);diner(c,t);ddoor(c);scene(c,t,'ot',dict(curious=(0.,(B,.4,1.)),head=(.12,(B,.4,.0)),arm=((74,-60),(.6,.4,(76,-130)),(1.3,.4,(74,-60))),gaze=(1,.3)),dict(smile=.6,arm=((78,-54),)),dict(joy=.7,arm=((76,-54),(1.,.4,(76,-90)),(2.,.4,(76,-54)))));dtable(c,400,660);dtable(c,1010,1310);plate_(c,520,836,.42,False);cup(c,612,838,t);cup(c,1050,838,t);plate_(c,1240,836,.42)
    if T>b+.3:u=sm((T-b-.3)/.8);dashp(c,[(385,690),(700,690),(990,800)],u,YE,8)
    c.resetMatrix();label(c,'SOMEBODY ELSE IS EATING HERE',800,120,t-.3 if T<b else -1,62);label(c,'HE SEES CALLAHAN’S HAND',800,120,T-b,68,bg=YE)
@shot(v(82)-.2)
def finger(c,t,T):
    b=v(83)-.1;d=wd(83,"because")-.1
    if T<b:
        c.drawPaint(pt('B5463E'));[c.drawLine(-20,180+210*i,1940,180+210*i,ln('A83E38',7)) for i in range(5)];z=lerp(1.,1.18,sm(t/3.));cam_(c,z,960,600);c.drawCircle(1500,520,150,pt('FFFFFF'));c.drawCircle(1500,520,112,pt('6B4226'));c.drawCircle(1500,520,112,ln('E3E8EE',12));hand(c,860,620,2.1,1,missing=True);q=sm((T-wd(82,'the index')+.1)/.4);q>0 and c.drawPath(ell(1000,474,92,76),ln_('FFFFFF',13,(30,22),q));c.resetMatrix();label(c,'ONE FINGER IS MISSING',800,120,t-.1,74,bg=YE);label(c,'SEEN FROM ABOVE',1560,980,t-.4,42)
    else:
        B=b-T+t;D=d-T+t;cam_(c,1.6,430,720,700,600);diner(c,t,False);seated(c,'fi',t,300,INS12,1,awe=(0.,(B,.3,1.),(D,.4,0.)),focus=(0.,(D,.4,1.)),head=.02,arm=((74,-60),),gaze=(1,.2));dtable(c,400,660);plate_(c,520,836,.42,False);cup(c,612,838,t);c.resetMatrix();[spk(c,1130+110*i,330+60*(i%2),44*back((T-b-.1-.1*i)/.3),YE) for i in range(3)] if T<d else None;k=back((T-d)/.35);panel(c,1440,560,480,560,k);k>.8 and (G(c,1440,540,1.),c.drawPath(smooth([(-130,-150),(0,-190),(130,-150),(120,40),(0,170),(-120,40)],60),pt('C9973E')),c.drawPath(smooth([(-104,-124),(0,-158),(104,-124),(96,30),(0,138),(-96,30)],60),pt('2F5EA8')),env(c,0,-10,.52,0,1.,'FFF3DA',False,False),c.restore());label(c,'POSTAL INSPECTOR',1440,790,T-d-.2,50,bg=YE);label(c,'HE KNOWS THAT HAND',800,120,T-b,72)
@shot(v(84)-.2)
def calm(c,t,T):
    b=wd(84,'gets up')-.1;d=wd(84,'and walks')-.1;B,D=b-T+t,d-T+t;T>=d and (c.save(),cam_(c,1.36,1230,650));diner(c,t,T<d);ddoor(c) if T<d else __import__('fixes').doorway(c,lambda c:pp(c,'cw',t,1590,862,1.24,INS12,1,w=(0,420,D-.2,D+1.9),focus=.7,shade=False));T>=b and T<d and pp(c,'cu',t,300,1050,1.5,INS12,1,focus=.7,arm=((40,-20),));scene(c,t,'cm',dict(focus=.5,head=(.1,),arm=((74,-60),(.4,.35,(76,-130)),(.9,.35,(74,-60)),(1.3,.35,(76,-130)),(1.8,.3,(74,-60))),gaze=(1,.4)) if T<b else None,dict(smile=.6,arm=((78,-54),(1.6,.4,(76,-120)),(2.4,.4,(78,-54)))),dict(joy=.8,arm=((76,-54),(.8,.4,(76,-90)),(1.8,.4,(76,-54)))));dtable(c,1010,1310);cup(c,1050,838,t);plate_(c,1240,836,.42);T>=b and (rr(c,300-110,720,28,330,8,pt('5B3A2A')),rr(c,214,930,172,22,6,pt('5B3A2A')),[rect(c,q,940,16,116,'4A2E22') for q in(220,364)]);dtable(c,400,660);plate_(c,520,836,.42,False);cup(c,612,838,t,.62);T>=d and c.restore()
    label(c,'HE CALMLY FINISHES HIS MEAL',800,120,t-.2 if T<b else -1,64);label(c,'...AND WALKS OUT',800,120,T-d,74,bg=YE)
@shot(v(85)-.2)
def police(c,t,T):
    b=wd(85,'and he')-.1;B=b-T+t;O=.35;diner(c,t);__import__('fixes').doorway(c,lambda c:[pp(c,'qd%d'%i,t,1960+i*120,862,1.24,q,-1,w=(0,270,B-1.1,B+.1),focus=.9,shade=False) for i,q in reversed(list(enumerate((INS12,COP,COP2))))]) if T<b else ddoor(c,1.);scene(c,t,'po',None,dict(smile=(.8,(B+.1,.25,0.)),fear=(0.,(B+.1,.25,1.)),arm=((78,-54),(B+.2,.3,(60,-130))),head=(0.,(B+.1,.25,-.06))),None);rr(c,300-110,720,28,330,8,pt('5B3A2A'));rr(c,214,930,172,22,6,pt('5B3A2A'));[rect(c,q,940,16,116,'4A2E22') for q in(220,364)];dtable(c,400,660);plate_(c,520,836,.42,False)
    seated(c,'pf',t,1300,PAL,-1,joy=(.8,(B+.3,.3,0.)),fear=(0.,(B+.3,.3,.9)),arm=((76,-54),(B+.4,.3,(60,-130))));dtable(c,1000,1190);cup(c,1030,838,t);plate_(c,1130,836,.42)
    T>=b and [pp(c,'q%d'%i,t,590-i*175,1056+4*i,1.5,q,1,focus=.9,arm=((40,-20),(B+.3,.35,(74,-70) if i==0 else (44,-30)))) for i,q in reversed(list(enumerate((INS12,COP,COP2))))];label(c,'WITH TWO POLICEMEN',800,120,T-b,74,bg=YE)
@shot(v(86)-.2)
def convicted(c,t,T):
    b=wd(86,'and later')-.1;diner(c,t);ddoor(c,1.);dtable(c,820,1120);X=(0,900,-.3,4.4);[pp(c,'oc%d'%i,t,760-i*270,1066,1.5,q,1,w=X,sad=1. if i==1 else 0.,head=.26 if i==1 else 0.,focus=0. if i==1 else .6) for i,q in enumerate((COP,CALL,COP2))];label(c,'ARRESTED...',800,120,t-.1 if T<b else -1,74);label(c,'...AND LATER CONVICTED',800,120,T-b,72,bg=YE)
@shot(v(87)-.2)
def eggs(c,t,T):
    b=wd(87,'he blamed')-.1;d=wd(87,"and the friend's")-.1;B=b-T+t;room(c,t,'7A8090','727888','4A4E5C',850,160)
    pp(c,'ea',t,560,1050,1.5,CALL,1,curious=.5,arm=((44,-30),(B,.35,(98,-104))),lean=(0.,(B,.35,.08)));pp(c,'eb',t,1080,1050,1.5,PAL,-1,joy=(.3,(B+.1,.3,0.)),awe=(0.,(B+.1,.3,.9)),lean=(0.,(B+.1,.3,-.08)),arm=((40,-20),(B+.2,.35,(60,-130))));k=back((T-d)/.35);board(c,1550,560,560,420,k);k>.8 and (plate_(c,1550,590,2.3),steam(c,1550,540,t,5,120,150,.35,.8,9));label(c,'ACCORDING TO THE INSPECTORS',800,120,t-.1 if T<b else -1,60);label(c,'WHOSE FAULT? HIS FRIEND’S',800,120,T-b if T<d else -1,66);label(c,'...AND THE FRIED EGGS',800,120,T-d,76,bg=YE)
# ================================================================ 4 fruit
card(ve(87)+.95,4)
FR=[cl('C9584E','3A3440','2B1D2E','E0B08E',hk='cap',hat='5B4A3E',mo='2B1D2E'),cl('4C8A66','2E3448','3A2A22','D9A583',hk='cap',hat='4A5468'),cl('C9973E','33384A','4A3226','E9B592',hk='bowler',hat='3A3440')]
def fruit(c,t,shut=0.):
    """a fruit stall; oranges are 8 cm, bananas 18 cm, the counter is 90 cm high, next to people of s = 1.35"""
    sky(c,[(0,'8FCFE6'),(300,'DCEFEF')]);[(rect(c,x,120,w,760,h),[[rr(c,x+50+a*200,190+j*330,120,210,5,pt('5E6E84')) for a in range(int(w//190))] for j in range(2)]) for x,w,h in((-20,420,'B5785A'),(1520,440,'C99A72'))];rect(c,-20,878,1960,300,'B9A98E');[c.drawLine(i*220-40,1090,i*220+60,878,ln('A8987E',5)) for i in range(10)]
    rect(c,400,150,1120,730,'9A6A52');rect(c,450,400,1020,480,'3A2A34');rr(c,560,176,800,96,10,pt('FFF3DA'));text(c,'FRUIT',960,250,82,'3E7A4E');[c.drawPath(poly([(420+i*108,290),(528+i*108,290),(528+i*108+(i-4)*4,400),(420+i*108+(i-5)*4,400)]),pt('E0453A' if i%2 else 'FFF6E6')) for i in range(10)]
    c.drawLine(470,440,1450,440,ln('6B4E36',9));[(c.drawLine(486+i*319,440,486+i*319,466,ln('C9B48A',4)),bunch(c,486+i*319,490,.42)) for i in range(4)]
def stall(c):
    """the counter with crates; drawn after the sellers, who stand behind it"""
    rect(c,480,700,960,250,'8A5E3C');[c.drawLine(480,740+i*50,1440,740+i*50,ln('74502F',5)) for i in range(4)];rect(c,464,684,992,22,'A8703E')
    for k,x in enumerate((500,820,1140)):
        for j in range(3):
            for i in range(13-j):
                a=x+18+i*21+j*10;y=664-17*j;(c.drawCircle(a,y,11.5,pt(('F28C28','D23A44','8CBF4A')[k] if (i+j)%4 else ('FFA64A','E0525A','A2D060')[k])))
        rect(c,x,652,284,34,'C99A66');rect(c,x,668,284,4,'A87A4A')
@shot(v(88)-.2)
def letters_(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    a=v(89)-.1;b=v(90)-.1;d=wd(90,'or something')-.1;A,B=a-T+t,b-T+t;room(c,t,'B7A6A0','AD9C96','5E4636',850,150);window_(c,120,250,330,340,lambda c:(rect(c,100,230,400,400,'8FCFE6'),wavy(c,480,'86A86B',12,.01,1.)),'5B3A2A');reads(c,'le',t,660,1050,1.5,cl('6E7A5A','3A3A44','5B4334','F0BFA0',mo='5B4334'),kind='letter',curious=(.8,(B,.35,0.)),fear=(0.,(B,.35,1.)),arm2=((40,-20),(B+.4,.4,(66,-150))),gaze=(1,.3),head=(.1,(B+.2,.4,-.02)));__import__('fixes').real(c,1330,560,T-a,'',[('We know who you are.',46),('We know you have',46),('money.',46)],None,y0=-280,w=600,h=760,s=1.06,fn=lambda c:(T>b and text(c,'PAY US...',0,90,96*min(1,(T-b)*5),RD),T>d and text(c,'...OR ELSE',0,214,96*min(1,(T-d)*5),RD)));label(c,'OHIO, 1909',800,120,t-.1 if T<a else -1,80,bg=YE);label(c,'PEOPLE ARE GETTING LETTERS',800,120,T-a if T<b else -1,66);label(c,'PAY, OR SOMETHING BAD HAPPENS',800,120,T-b,60,bg=YE)
@shot(v(91)-.2)
def sellers(c,t,T):
    z_=1+.0055*min(t,9);c.translate(960*(1-z_),560*(1-z_));c.scale(z_,z_)          # a slow camera, so the picture never stands still
    a=v(92)-.1;b=v(93)-.1;B=b-T+t
    if T<b:dots(c,'3E7A6A','488674',t);[silh(c,430+530*i,1010+30*(i%2),1.45,'22483E',False,T<a,9.) for i in(0,2)];silh(c,960,1040,1.7,'1C3C34',False,T<a,9.);label(c,'A VERY FRIENDLY NAME',800,120,t-.1 if T<a else -1,70);k=back((T-a)/.35);k>0 and (panel(c,960,620,1060,560,k),k>.3 and (bunch(c,960,520,1.9),text(c,'THE SOCIETY OF',960,740,80,NV),text(c,'THE BANANA',960,850,112,'C8344A')))
    else:fruit(c,t);[pp(c,'fr%d'%i,t,x,925,1.35,q,f,shade=False,joy=.7,arm=((44,-40),(.5+.4*i,.4,(70,-110)),(1.6+.4*i,.4,(44,-40)))) for i,(x,q,f) in enumerate(((640,FR[0],1),(960,FR[1],1),(1290,FR[2],-1)))];stall(c);label(c,'THEY LOOK LIKE FRUIT SELLERS',800,104,T-b,64,bg=YE)
@shot(v(94)-.2)
def sixteen(c,t,T):
    b=v(95)-.1;d=wd(95,'arrest')-.1
    if T<b:
        room(c,t,'5B4A54','55444E','3A2A2E',850,160);panel(c,1290,520,860,600,back((t+.1)/.3),'C99A66');P_=[(980,340),(1310,320),(1590,360),(1010,560),(1320,540),(1580,650),(1130,720)];[(c.drawLine(*P_[i],*P_[4],ln(RD,6)) if t>.5+.14*n else 0) for n,i in enumerate((0,1,2,3,5,6))];[env(c,x,y,.42,-6+4*i,back((t-.1-.06*i)/.3)) for i,(x,y) in enumerate(P_) if i!=4];q=back((t-1.4)/.3);q>0 and (G(c,1320,540,q),rr(c,-90,-80,180,160,8,pt('FFF8E6')),bunch(c,0,10,1.),c.restore());pp(c,'ol',t,480,1050,1.5,OLD_,1,focus=1.,arm=((60,-140),(1.2,.4,(98,-106))),lean=(.02,(1.2,.4,.08)));label(c,'INSPECTOR FRANK OLDFIELD',760,120,t-.1,62,bg=YE)
    else:
        dots(c,'2B3A66','33447A',t)
        for i in range(16):
            k=back((T-b-.05-.05*i)/.28);x=230+208*(i%8);y=560+310*(i//8);k>0 and (G(c,x,y,k),rr(c,-88,-130,176,250,10,pt('F0DDB0')),c.save(),c.clipRect(skia.Rect.MakeXYWH(-78,-120,156,200)),rect(c,-78,-120,156,200,'D9BE88'),T>b and silh(c,0,84,.55,('5B4334','4A5468','6E4A3A')[i%3],False,False),c.restore(),bars(c,-78,-120,156,200,sm((T-d-.05*i-.1)/.25)),text(c,str(i+1),0,113,36,'5B3A2A'),c.restore())
        label(c,'DECEMBER',800,120,T-b if T<d else -1,70);label(c,'SIXTEEN ARRESTS',800,120,T-d,80,bg=YE)
def oldoffice(c,t):
    room(c,t,'3E4A6A','3A4664','3A2A2E',850,160);window_(c,1480,240,260,360,lambda c:(rect(c,1460,220,400,430,'14204A'),[c.drawCircle(1480+(i*83)%260+8*sin(t+i),240+((t*50+i*47)%360),4,pt('FFFFFF',.8)) for i in range(16)]),'2A2028')
@shot(v(96)-.2)
def ondesk(c,t,T):
    a=v(97)-.1;b=wd(97,"there's a")-.1;d=v(98)-.1;B,D=b-T+t,d-T+t;oldoffice(c,t);got=B+1.
    pp(c,'o5',t,480,1050,1.5,OLD_,1,hold=inhand('env') if D>t>got else inhand('letter') if t>=D else None,relief=(1.,(B,.4,0.)),curious=(0.,(B,.4,.8),(D,.3,0.)),fear=(0.,(D,.3,.9)),lean=(.02,(B+.2,.5,.12),(got+.2,.4,.02)),head=(0.,(B,.4,.1)),arm=((40,-20),(B+.3,.5,(84,-46)),(got+.1,.4,(74,-74))),arm2=((40,-20),(D+.2,.4,(66,-140))),gaze=(1,.4));desk_(c,620,1240,870,'5B3A2A',1100);rr(c,1120,836,90,18,4,pt('8A929C'));rr(c,1158,740,14,100,4,pt('8A929C'));c.drawPath(poly([(1118,752),(1212,752),(1190,700),(1140,700)]),pt('3E7A4E'));c.drawCircle(1165,770,150,pt('FFD98A',.12))
    if t<=got:G(c,700,856,1.5);c.scale(1,.45);rr(c,-26,-15,52,28,3,pt('FFFDF4'));c.drawCircle(0,0,5,pt('8A1E34'));c.restore()
    __import__('fixes').real(c,1560,560,T-d,'',[('To Inspector Oldfield:',46),None,('Stop looking for us.',46)],None,y0=-280,w=480,h=600,s=.84,fn=lambda c:text(c,'YOU’RE NEXT' if 0 else 'A THREAT',0,150,92,RD));label(c,'THE END OF IT?',800,120,t-.1 if T<a else -1,72);label(c,'A FEW WEEKS LATER...',800,120,T-a if T<b else -1,66);label(c,'A LETTER FOR OLDFIELD',800,120,T-b if T<d else -1,70,bg=YE);label(c,'NOW SOMEBODY THREATENS HIM',800,120,T-d,64,bg=YE)
@shot(v(99)-.2)
def nowhim(c,t,T):
    b=wd(99,'and now')-.1;d=v(100)-.1;D=d-T+t;oldoffice(c,t);k=back((t-.1)/.35);panel(c,1330,560,860,640,k)
    if k>.8:
        for i in range(10):x=1010+(i%5)*160;y=430+(i//5)*220;(env(c,x,y,.48,-6+3*i,back((t-.15-.06*i)/.3)*(1-sm((T-b)/.2))))
        T>b and (env(c,1330,560,1.5,-4+2*sin(t*2),back((T-b)/.3),back_=True,seal='8A1E34'),label(c,'ENLARGED',1330,882,T-b-.2,40))
    reads(c,'o6',t,500,1050,1.5,OLD_,fear=(.7,(D,.4,0.)),focus=(0.,(D,.4,1.)),head=(.1,(D,.4,-.02)),arm=((74,-74),(D,.4,(50,-40))),gaze=(1,.3));label(c,'HE HUNTED THE LETTER WRITERS',800,120,t-.1 if T<b else -1,62);label(c,'NOW HE’S GOT ONE HIMSELF',800,120,T-b if T<d else -1,68,bg=YE);label(c,'IT DIDN’T STOP HIM',800,120,T-d,74)
@shot(v(101)-.2)
def broken(c,t,T):
    b=wd(101,'the main')-.1;fruit(c,t);stall(c);u=sm((T-b)/.7);u>0 and (rect(c,450,400,1020,480*u,'7E858E'),[c.drawLine(450,400+i*30,1470,400+i*30,ln('6A7280',5)) for i in range(int(16*u))]);u>=1 and label(c,'CLOSED',960,640,T-b-.75,90);pp(c,'o7',t,250,1050,1.45,OLD_,1,relief=1.,smile=.6,arm=((40,-20),(b-T+t+.4,.4,(70,-60))));label(c,'THE MAIN GROUP: BROKEN UP',800,90,T-b,68,bg=YE)
