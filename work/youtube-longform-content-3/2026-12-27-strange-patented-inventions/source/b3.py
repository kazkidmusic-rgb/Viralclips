from pat import *
from b1 import check_ok,plain,ears,slip
import b1,b2
# ================================================================ 2 the swing
card(ve(99)+.95,2)
BX,BY=900,270
@shot(v(100)-.2)
def swing_(c,t,T):
    b=v(103)-.1;q=ve(103)+.35;ch,se,tr=[wd(101,w)-.1 for w in('Two','one seat','one tree')];park(c,t);bigtree(c,t=t);u=max(0,T-v(102)+.6);swing(c,BX+20,BY,470,.30*sin(u*2.1)*min(1,u/2.5),1.15);T<v(102) and T>ch and T<se+.6 and [halo(c,BX+20+d*85,500,26,190,T-ch,YE) for d in(-1,1)];T>se and T<tr+.5 and halo(c,BX+20,742,130,34,T-se,YE);T>tr and T<v(102)+.3 and halo(c,470,620,130,330,T-tr,YE);label(c,'A NORMAL SWING',1290,900,t-.2 if T<v(102)-.1 else -1,72);label(c,'NOTHING NEW HERE',1290,900,T-v(102) if T<b else -1,72);label(c,'SO WHAT IS THE PATENT FOR?',1010,960,T-b,72,bg=YE);guess(c,T-q,1650,820)
@shot(v(104)-.2)
def side(c,t,T):
    b=v(105)-.1;d=v(106)-.1;e=v(107)-.1;park(c,t);bigtree(c,t=t);w=2.3;a=.10+0;A=lerp(.12,.36,sm(t/6.));an=A*sin(t*w);pu=cos(t*w);swing(c,BX+20,BY,470,an,1.2,SP[0],t,pu*(1. if T>d else .6))
    if T>d and T<e:
        for x,k,s in((230,max(0,-pu),'LEFT'),(1480,max(0,pu),'RIGHT')):c.save();label(c,s,x,520,9,46+22*k,bg=YE if k>.4 else 'FFFFFF');c.restore()
    label(c,'SIDEWAYS',1350,900,T-wd(105,'sideways'),84,bg=YE) if T<d else None;label(c,'THE WAY YOU SWING ON IT',1440,930,t-.2 if T<b else -1,64);label(c,'PULL ONE CHAIN, THEN THE OTHER',1420,950,T-d if T<e else -1,58);label(c,'THAT’S THE INVENTION',1450,940,T-e,72,bg=YE);T>b and rec(c,'US PATENT 6,368,227 · STEVEN OLSON · 2002',T-b-.3,x=600,y=1010)
@shot(v(108)-.2)
def serious(c,t,T):
    b=v(109)-.1;sh_=wd(109,'you may')-.1;q=v(110)-.1;qq=wd(110,'Actual')-.1 if 'Actual' in J[110]['text'] else q+2
    if T<b:
        c.drawPaint(pt('4A3A5E'));[rect(c,i*160,-10,80,1100,'524268') for i in range(13)];rect(c,-20,880,1960,300,'33284A');panel(c,1290,560,760,640,back((t-.3)/.35));t>.55 and (c.save(),c.translate(1290,560),swing(c,0,-250,330,.28*sin(t*2.3),1.,SP[0],t,cos(t*2.3)),c.restore());reads(c,'sr',t,560,1130,1.95,cl('2F3E5E','2A2E44','C9C4BC','F0BFA0',gl=1),focus=1.,arm=((74,-74),),gaze=(1,.35));label(c,'VERY SERIOUS',560,140,t-.4,76,bg=YE)
    elif T<sh_:
        park(c,t);bigtree(c,t=t);swing(c,BX+20,BY,470,.03*sin(t),1.2,{**SP[1],'mood':'flat'},t);panel(c,1390,560,560,300,back((T-b-1.6)/.35),YE) if 0 else None;label(c,'NORMAL SWINGING CAN LOSE ITS APPEAL',760,120,T-b-.2,56);T>wd(109,'"with') and (panel(c,1430,600,620,240,back((T-wd(109,'"with'))/.35),YE),T>wd(109,'"with')+.25 and (text(c,'“with age',1430,590,72,NV),text(c,'and experience”',1430,668,72,NV)))
    elif T<q:
        u=T-sh_;jungle(c,t);yl=u>.7;an=.5*sin(t*2.3);swing(c,960,-40,640,an,1.5,{**SP[0],'mood':'yell' if yl else 'joy'},t,cos(t*2.3));x=960+sin(an)*640;y=cos(an)*640-40-300;yl and echo(c,x,y+40,(u*.7)%1.3,360,YE,10);label(c,'YOU MAY SHOUT LIKE TARZAN',760,960,u-.1,66,bg=YE)
    else:
        jungle(c,t,1.);panel(c,960,520,1240,420,back((T-q)/.4),'FFFDF4');T>q+.3 and text(c,'A REAL QUOTE',960,400,54,'8A93B8')
        T>q+.3 and T<qq and [c.drawCircle(890+70*j,560+9*sin(t*4-j*.9),15,pt(NV,.35+.4*max(0,sin(t*4-j*.9)))) for j in range(3)]
        if T>qq:text(c,'“Actual jungle forestry',960,520,104,NV,sm((T-qq)/.3));text(c,'is not required.”',960,634,104,NV,sm((T-qq-.7)/.3))
        rec(c,'US PATENT 6,368,227 · STEVEN OLSON · 2002',T-q-.3)
def jungle(c,t,dim_=0.):
    c.drawPaint(pt('2F6E50'));[c.drawPath(ell(i*260+40*(i%2),760,220,420),pt('27604A' if i%2 else '2B684D')) for i in range(9)]
    for i,x in enumerate((130,520,1500,1800)):rect(c,x,-20,70+20*(i%2),1120,'5B4334');c.drawPath(poly(spline([(x-20,-20),(x+80+20*sin(t+i),300),(x+30,620)],20),False),ln('3E8A5A',11))
    for i in range(14):
        x=i*150-20;c.save();c.translate(x,1090+20*(i%3));c.rotate(-20+10*(i%5)+3*sin(t*1.3+i));fill(c,smooth([(0,0),(-50,-110),(0,-260),(50,-110)],40),'4C9A66' if i%2 else '3E8A5A',10,.2);c.drawLine(0,-10,0,-230,ln('2F6E50',5));c.restore()
    dim_>0 and c.drawPaint(pt('14204A',.35))
@shot(v(111)-.2)
def license_(c,t,T):
    b=wd(111,'you can')-.1;dots(c,'E0703A','E77C48',t);c.save();z=1+.05*sm(t/5.);c.translate(800,700);c.scale(z,z);c.translate(-800,-700);rect(c,320,-100,1000,1000,NV,.2);rect(c,300,-120,1000,1000,'FFFDF4');[text(c,q,370,100+61*i,min(48,48*860/font(48).measureText(q)),'46507A',1.,'l') for i,q in enumerate(('…pulling alternately on one chain and then the','other resembles in some measure the movements','one would use to swing from vines in a dense','jungle forest, the swinging method of the present','invention may be referred to by the present','inventor and his sister as “Tarzan” swinging.','…','Actual jungle forestry is not required.'))];e=sm((T-b)/.6);rect(c,350,664,900*e,130,'FFE27A');T>b and (text(c,'“Licenses are available from',800,718,56,NV,sm((T-b)/.3)),text(c,'the inventor upon request.”',800,778,56,NV,sm((T-b-.4)/.3)));c.restore();label(c,'THE LAST LINE',1590,480,t-.3,60)
@shot(v(112)-.2)
def playground(c,t,T):
    b=v(113)-.1;tr=wd(112,'in trouble')-.1;park(c,t);k=sm((T-tr)/.5)*(1-sm((T-b-.2)/.5));[rect(c,150+q,250,24,650,'5A6478') for q in(0,1580)];rr(c,130,236,1660,30,14,pt('E0453A'))
    for i in range(3):A=.34*(1-.85*k);swing(c,480+480*i,262,440,A*sin(t*2.4+i*.8),1.2,{**SP[i+1],'mood':'worry' if k>.4 else 'joy'},t+i,cos(t*2.4+i*.8)*(1-k))
    label(c,'IN TROUBLE?',800,120,T-tr if T<b else -1,84,bg=YE);label(c,'NOT FOR LONG',800,120,T-b,84,bg=YE)
@shot(v(114)-.2)
def second(c,t,T):
    b=v(115)-.1;d=wd(115,'it cancelled')-.1;c.drawPaint(pt('C9D6E8'));[rect(c,i*160,-10,80,1100,'D2DEEE') for i in range(13)];rect(c,-20,900,1960,200,'7A6A8A');panel(c,1200,580,860,760,back(t/.35));G(c,1200,560,1.2);[(text(c,'CLAIM %d'%(i+1),-300,-190+128*i,70,NV,al='l'),[text(c,q,-60,-222+128*i+36*j,31,'46507A',1.,'l') for j,q in enumerate((('“A method of swinging','on a swing…”'),('“…practiced independently','by the user…”'),('“…a component of forward','and back motion…”'),('“…less than the component','of side-to-side motion.”'))[i])]) for i in range(4)];c.restore()
    if T<b:u=T-v(114);x=lerp(1500,980,.5+.5*sin(u*1.6));halo(c,1200,307+154*min(3,int(max(0,t-.5)/.62)),400,58,t-.4,YE)
    reads(c,'se',t,420,1130,1.95,cl('5A6A8A','33384A','7A4A32','E9B592',gl=1),curious=(0.,(.3,.4,1.)),focus=(0.,(b-T+t,.4,1.)),arm=((74,-70),),gaze=(1,.35),lean=(.05,(.4,.5,.10)))
    if T>d:[c.drawPath(tube([(830,313+154*i),(830+740*sm((T-d-.22*i)/.2),303+154*i)],7),pt(RD)) for i in range(4) if T>d+.22*i];stamp(c,'CANCELLED',1200,640,T-d-1.1,130)
    label(c,'A SECOND LOOK',440,130,t-.3 if T<b else -1,72);label(c,'JULY 2003',440,130,T-b,84,bg=YE)
    if T>b:G(c,430,1010) if 0 else None;label(c,'2002: GRANTED  >  2003: CANCELLED',1200,1010,T-d-1.6,44,CR,bg=NV)
@shot(v(116)-.2)
def nothing(c,t,T):
    b=wd(116,'and there')-.1;park(c,t);bigtree(c,t=t);swing(c,BX+20,BY,470,.34*sin(t*2.3),1.2,SP[0],t,cos(t*2.3));u=T-b;panel(c,1560,560,480,640,back(t/.35),'FFFDF4');text(c,'PATENT',1560,330,70,NV,sm(t/.4))
    for i in range(7):
        f=max(0,u-.12*i);y=420+60*i+520*f*f;y<1150 and text(c,('1. A method of swinging on a','swing, the method comprising','the steps of: a) suspending a','seat for supporting a user','between only two chains that','are hung from a tree branch;','b) positioning a user…')[i],1354+30*f,y,33,'46507A',1.,'l')
    label(c,'NOTHING LEFT OF IT',760,960,u-.4,80,bg=YE)
# ================================================================ 1 the thing with four legs
card(ve(116)+.95,1)
def spot(c,t,x=960):
    c.drawPaint(pt('1B2450'));rect(c,-20,900,1960,300,'141B3E');c.drawPath(poly([(x-120,-20),(x+120,-20),(x+820,960),(x-820,960)]),pt('FFE9B0',.12));c.drawPath(ell(x,960,840,80),pt('FFE9B0',.18))
@shot(v(117)-.2)
def again(c,t,T):
    m=wd(118,'a mouth')-.1;b=v(120)-.1;q=ve(120)+.35;spot(c,t);xm=2.6;X=60+88*min(t,xm);s=1.3;x=820+88*s*(min(t,xm)-xm);dino(c,x,975,s,t,X,op=sm((T-m-.2)/.5)*(1-.7*sm((T-m-1.6)/.5)),turn=sm((T-v(119)+.3)/.7)*(1-sm((T-q-3.2)/.4)))
    label(c,'LAST CHANCE',500,130,T-v(119) if T<b else -1,80);label(c,'WHAT’S INSIDE?',500,130,T-b,90,bg=YE);guess(c,T-q,1690,900)
def cutd(c,t,T,X,cu=1.,s=1.45,x=860,y=985,op=0.,turn=0.,nod=0.,lid=0.,legs=False,**k):
    dino(c,x,y,s,t,X,op=op,turn=turn,cut=cu,mid=crew(t,X,**k),legs=legs,nod=nod,lid=lid)
@shot(v(121)-.2)
def two(c,t,T):
    o=v(121)-.1;a=v(122)-.1;f=wd(123,'in the front')-.1;b=wd(123,'and one')-.1;p=v(124)-.1;w=wd(124,'and the packs')-.1;spot(c,t);k=sm((T-o)/.6);z=lerp(1.,1.12,sm(t/2.));cam_(c,z,900,640,960,640)
    pop=dict(joy=.9*(1-sm((T-a)/1.)),smile=1.,awe=0.);dino(c,840,985,1.4,t,199.5,cut=k,mid=crew(t,199.5,a=dict(**pop,gaze=(1,0)),b=dict(**pop,gaze=(1,0)),look=0),legs=k<1)
    c.resetMatrix();label(c,'TWO PEOPLE!',560,130,t-.2 if T<a else -1,100,bg=YE);label(c,'A DINOSAUR COSTUME',560,130,T-a if T<f else -1,78);label(c,'FRONT LEGS',1480,900,T-f if T<p else -1,60,bg=YE);label(c,'BACK LEGS',320,900,T-b if T<p else -1,60,bg=YE)
    if T>p:
        label(c,'EACH WEARS A PACK',520,130,T-p if T<w else -1,72);label(c,'TOGETHER THEY CARRY IT ALL',560,130,T-w,64,bg=YE)
        for q in(545,1175):T<w and halo(c,q,600,60,110,T-p-.3,YE);T>w and arrow(c,(q,470+0*t),(q,570+10*sin(t*4)),OG,sm((T-w)/.4),18)
@shot(v(125)-.2)
def front(c,t,T):
    b=v(126)-.1;spot(c,t);z=sm(t/1.4);cam_(c,lerp(1.12,1.9,z),lerp(900,1190,z),lerp(640,668,z),960,600);cutd(c,t,T,199.5,1.,1.4,840,985,a=dict(joy=.5*(1-sm((T-b)/.4)),smile=.8,focus=0.),b=dict(smile=.9,joy=sm((T-b-.6)/.4)));c.resetMatrix();label(c,'LOOK AT THE FRONT ONE',620,130,t-.3 if T<b else -1,70);label(c,'FACING THE WRONG WAY',620,130,T-b,76,bg=YE)
    if T>b:arrow(c,(500,330),(240,330),RD,sm((T-b-.1)/.4),22)
@shot(v(127)-.2)
def back_(c,t,T):
    b=v(128)-.1;w=wd(128,'the person')-.1;d=v(129)-.1;g=max(0,t-.6);X=60+88*g;spot(c,t);[c.drawPath(ell((i*320-88*1.4*g)%2240-160,958,60,10),pt('0E1430')) for i in range(7)];cutd(c,t,T,X,1.,1.4,860,932,a=dict(focus=1.,smile=.3),b=dict(smile=.7))
    rec(c,'US PATENT 8,727,898 · KANEMARU, KOZUKA · 2014',t-.5,y=1012) if T<b else None;label(c,'ON PURPOSE!',560,130,T-wd(127,'on purpose') if T<b else -1,80,bg=YE);T>b and T<d and arrow(c,(500,250),(800,250),GR,sm((T-b)/.4),20);label(c,'THE DINOSAUR WALKS FORWARD',560,130,T-b if T<w else -1,64);label(c,'THIS PERSON WALKS BACKWARD',560,130,T-w if T<d else -1,64,bg=YE);label(c,'KNEES LIKE A REAL ANIMAL',560,130,T-d,68,bg=YE)
    if T>d:halo(c,1060,817,80,80,T-d-.2,YE)
@shot(v(130)-.2)
def head_(c,t,T):
    b=v(131)-.1;w=wd(131,'with a')-.1;tu=wd(131,'to turn')-.1;spot(c,t);nn=14*sin((T-w)*2.4) if T>w else 0;z=sm(t/1.4);cam_(c,lerp(1.,1.2,z),lerp(960,1040,z),lerp(540,560,z),960,560);tr=max(0,min(1,(.5-.5*cos((T-tu)*2.6)))) if T>tu else 0;x,y,s=780,1000,1.35;dino(c,x,y,s,t,199.5,cut=1.,mid=crew(t,199.5,ctl=1.+0*nn,a=dict(focus=1.,smile=.4,arm=(60,-98+nn*.8),arm2=(64,-70-nn*.8)),b=dict(smile=.7)),legs=False,turn=tr*.95,nod=0)
    if T>w-.2:
        e=sm((T-w)/.8);bb=3*sin(4*pi*199.5/LC)
        for dy,hh in((0,-98+nn*.8),(16,-70-nn*.8)):q=spline([(x+s*(150-66),y+s*(-190+hh*.94+10)),(x+s*(74+dy),y+s*-300),(x+s*(112+dy*.4),y+s*(-372+dy*.6)),(x+s*210,y+s*(-396+dy*.8)),(x+s*280,y+s*(-445+dy)),(x+s*326,y+s*(-508+dy*.6))],60);c.drawPath(poly(q[:max(2,int(60*e))],False),ln(CY,7))
    c.resetMatrix();label(c,'ONE PERSON WORKS THE HEAD',560,130,t-.3 if T<b else -1,66);label(c,'TWO HANDLES, WIRES UP THE NECK',600,130,T-b if T<tu else -1,60);label(c,'THE HEAD TURNS',560,130,T-tu,76,bg=YE)
@shot(v(132)-.2)
def lever(c,t,T):
    a=wd(132,'you squeeze')-.1;b=v(133)-.1;u=T-a;sq=max(0,sin(u*2.6)) if T>a and T<b else (max(0,sin((T-b)*2.6)) if T>b else 0);sq=sq**.7
    dots(c,'23356E','2C4080',t);panel(c,500,580,760,660,1.);panel(c,1330,600,860,620,1.,'DCEBE6');c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(900,290,860,620),34,34),skia.ClipOp.kIntersect,True)
    if T<b:G(c,1090,680,2.4);fill(c,smooth([(-300,300),(-200,60),(-90,-40),(20,-20),(40,50),(-40,170),(-100,320)],60),GN,14,.2);dhead(c,0,0,sq);c.restore()
    else:
        k=back((T-b)/.35);G(c,1330,640,1.25*k);[ (c.drawCircle(q,70,110,ln(NV,14)),c.drawCircle(q,70,12,pt(NV)),[c.drawLine(q,70,q+104*cos(j*pi/4+t*2),70+104*sin(j*pi/4+t*2),ln('8E95A8',4)) for j in range(8)]) for q in(-180,180)];[c.drawLine(*q,ln('E0453A',15)) for q in((-180,70,-90,-70),(-90,-70,120,-70),(-90,-70,-20,70),(-20,70,-180,70),(-20,70,120,-70),(180,70,110,-120))];rr(c,-134,-104,90,18,9,pt(NV));c.drawLine(-90,-70,-90,-96,ln(NV,10));c.drawPath(tube([(110,-120),(140,-140),(180,-136)],[9,9,9],8),pt(NV));c.restore()
    c.restore();bar(c,470,560,1.25,sq);wd1=wd(132,'To open');label(c,'SQUEEZE A LEVER',500,180,T-a if T<b else -1,64,bg=YE);label(c,'THE MOUTH OPENS',1240,180,T-a-.3 if T<b else -1,64,bg=YE);label(c,'THE SAME KIND OF LEVER',500,180,T-b,60);label(c,'AS A BICYCLE BRAKE',1240,180,T-wd(133,'for the'),62,bg=YE)
def bar(c,x,y,s,sq):
    """a hand on a handle, squeezing a lever; the cable is pulled"""
    G(c,x,y,s);c.drawPath(tube([(-250,-20),(210,-20)],24),pt('3A4258'));rr(c,-250,-52,300,64,26,pt('2A2436'));rr(c,110,-54,54,68,12,pt('8E95A8'));a=lerp(24,5,sq);c.save();c.translate(140,20);c.rotate(-a);c.drawPath(tube([(0,0),(-120,18),(-300,8)],[13,12,10],20),pt('AEB7C8'));c.restore();c.drawPath(poly(spline([(164,-10),(230+14*sq,-60),(250,-170),(246,-260)],24),False),ln(CY,9))
    fill(c,smooth([(-210,-70),(-150,-96),(-20,-92),(10,-40),(-20,-6),(-190,-6),(-226,-36)],60),'F0BFA0',12,.16);h=lerp(1,.62,sq)
    for i in range(4):q=-182+48*i;fill(c,tube([(q,-30),(q+4,40*h),(q+8,(106-6*i)*h+12)],[25,24,21],16),dk('F0BFA0',.03*(i%2)),6,.16)
    fill(c,tube([(-190,-60),(-300,-90),(-420,-100)],[52,60,66],16),A1['jac'],12,.18) if 0 else None;c.restore()
def scr(c,sx,sy,k,z=1.):
    if k<=0:return
    G(c,sx,sy,k*z);rr(c,-62,-44,124,88,10,pt('17152E'));rr(c,-54,-36,108,72,6,pt('9CD0EA'));c.save();c.clipRect(skia.Rect.MakeXYWH(-54,-36,108,72));rect(c,-54,12,108,40,'8A93B8');[(c.drawCircle(-36+24*i,6,8,pt(KD[i%4]['skin'])),rr(c,-45+24*i,14,18,26,5,pt(KD[i%4]['jac']))) for i in range(4)];c.restore();c.restore()
@shot(v(134)-.2)
def screen_(c,t,T):
    b=v(135)-.1;w=wd(134,'they watch')-.1;cm=wd(135,'from a small')-.1;spot(c,t);z=sm(t/1.6);cam_(c,lerp(1.,1.22,z),lerp(960,1010,z),lerp(540,575,z),960,560);x,y,s=780,1000,1.35;dino(c,x,y,s,t,199.5,cut=1.,mid=crew(t,199.5,look=1.,a=dict(focus=1.,smile=.4,gaze=(1,.5)),b=dict(smile=.7,gaze=(1,.2))),legs=False)
    k=back((T-w)/.35);sx,sy=x+s*24,y-s*212
    if k>0:G(c,sx,sy,k);rr(c,-62,-44,124,88,10,pt('17152E'));rr(c,-54,-36,108,72,6,pt('9CD0EA'));c.save();c.clipRect(skia.Rect.MakeXYWH(-54,-36,108,72));rect(c,-54,12,108,40,'8A93B8');[(c.drawCircle(-36+24*i,6,8,pt(KD[i%4]['skin'])),rr(c,-45+24*i,14,18,26,5,pt(KD[i%4]['jac']))) for i in range(4)];c.restore();c.restore()
    if T>cm:q=(x+s*284,y-s*352);G(c,*q,back((T-cm)/.35));c.drawCircle(0,0,19,pt('17152E'));c.drawCircle(0,0,11,pt('9CD0EA'));c.drawCircle(-3,-4,4,pt('FFFFFF'));c.restore();P_=spline([q,(x+s*262,y-s*230),(x+s*150,y-s*172),(sx+62,sy+20)],30);p_=ln(CY,6);p_.setPathEffect(skia.DashPathEffect.Make([12,12],-t*60));c.drawPath(poly(P_[:max(2,int(30*sm((T-cm-.3)/.6)))],False),p_)
    c.resetMatrix();label(c,'HOW DO THEY SEE?',560,130,t-.3 if T<w else -1,72);label(c,'A SCREEN IN THE BELLY',560,130,T-w if T<b else -1,72,bg=YE);label(c,'FROM A CAMERA ON THE OUTSIDE',620,130,T-b,62,bg=YE)
def crowd(c,t,joy=0.):
    for i in range(8):
        x=130+240*i;y=1110+16*(i%2)-26*joy*abs(sin(t*5+i));c.drawCircle(x,y-120,62,pt('0E1430'));fill(c,smooth([(x-120,y+60),(x-90,y-50),(x,y-76),(x+90,y-50),(x+120,y+60)],40),'0E1430',0,0);joy>.2 and [c.drawPath(tube([(x+d*80,y-30),(x+d*120,y-190)],[20,15]),pt('0E1430')) for d in(-1,1) if (i+d)%3]
@shot(v(136)-.2)
def row(c,t,T):
    a=v(137)-.1;lk=wd(137,'looks')-.1;o=wd(137,'and opens')-.1;b=v(138)-.1;p=wd(138,'somebody')-.1;w1,w2,w3=[wd(138,q)-.1 for q in('is walking','watching','and squeezing')]
    c.drawPaint(pt('5A2436'));[c.drawPath(poly([(i*120-20,-10),(i*120+50,-10),(i*120+40,900),(i*120-10,900)]),pt('682C40')) for i in range(17)];rect(c,-20,880,1960,300,'4A3028');[rect(c,-20,880+46*i,1960,5,'3C2620') for i in range(5)];c.drawPath(poly([(840,-20),(1080,-20),(1640,980),(280,980)]),pt('FFE9B0',.14))
    g=min(max(0,T-a),lk-a+.2);end=lk-a+.2;X=199.5-88*(end-g) if T<b else 199.5+0;s=1.25
    if T<b:x=850-88*s*(end-g);T>a-.1 and dino(c,x,960,s,t,X+LC*4,op=sm((T-o)/.35),turn=sm((T-lk)/.6));crowd(c,t,sm((T-o-.2)/.4))
    else:
        u=T-b;z=sm(u/2.);cam_(c,lerp(1.,1.2,z),lerp(960,1000,z),lerp(540,600,z),960,590);X=199.5+LC*4+88*u;x=850;k=sm((T-b-.2)/.6);dino(c,x,960,s,t,X,op=max(0,sin((T-w3)*3.))**.7 if T>w3 else 0.,cut=k,mid=crew(t,X,look=1. if T>w2 else 0.,a=dict(focus=1.,smile=.2),b=dict(smile=.9,joy=.4)),legs=k<1);scr(c,x+s*24,960-s*212,back((T-w2)/.35),s/1.35);c.resetMatrix()
        kb=back((T-w3)/.35)
        if kb>0:panel(c,1560,680,480,360,kb);c.save();c.clipRect(skia.Rect.MakeXYWH(1330,510,460,340));bar(c,1570,700,.72*kb,max(0,sin((T-w3)*3.))**.7);c.restore();label(c,'THE LEVER',1560,900,T-w3-.2,48)
    label(c,'FROM THE FRONT ROW',620,120,t-.2 if T<a else -1,72);[label(c,q,330,h,T-w if T>b else -1,52,bg=YE) for q,h,w in(('WALKING BACKWARD',190,w1),('WATCHING A SCREEN',270,w2),('SQUEEZING A BRAKE',350,w3))]
# ================================================================ close
def ic1(c):c.save();c.scale(.17,.17);dino(c,40,330,1.,1.,199.5);c.restore()
IC=[lambda c:shelfp(c,0,20,.55),lambda c:hen(c,-4,96,.55,1.,vest=1.,belt=1.,bag=1.),lambda c:sqw(c,0,0,62,.35),lambda c:ears(c,0,64,.85,1.),lambda c:fay(c,0,36,.8,1.),lambda c:horse(c,-6,96,.42,0.,1.),lambda c:ski(c,14,0,.36),lambda c:tailp(c,56,-70,.44,0.),lambda c:swing(c,0,-110,170,.18,.55),ic1]
def tile(c,i,x,y,s=1.,hot=False):
    G(c,x,y,s);rr(c,-140,-140,290,290,26,pt(NV,.2));rr(c,-148,-148,290,290,26,pt(YE if hot else 'CFE8F2'));c.save();c.clipRect(skia.Rect.MakeXYWH(-146,-146,286,286));c.translate(-3,8);IC[i](c);c.restore();c.drawCircle(-120,-120,40,pt(NV));text(c,str(10-i),-120,-104,46,'FFFFFF');c.restore()
@shot(v(139)-.2)
def closing(c,t,T):
    b=v(140)-.1;w=wd(140,'or that')-.1;d=v(141)-.1;dots(c,'23356E','2C4080',t)
    if T<b:
        for i in range(10):x=230+365*(i%5);y=440+370*(i//5);k=back((t-.1-.07*i)/.3);k>0 and tile(c,i,x,y,k);T>wd(139,'every one') and (c.save(),c.translate(x+100,y+100),check_ok(c,T-wd(139,'every one')-.07*i,36),c.restore())
        label(c,'EVERY ONE IS REAL',800,110,T-wd(139,'and every'),76,bg=YE)
    elif T<d:__import__('readable').paperp(c,520,600,1.2,9.,back((T-b)/.35),-2,fn=lambda c:gearq(c,t),R=('A patent describes a','claimed invention.','It is not proof of','sales or quality.'));label(c,'PAPER: OUR OWN EXPLANATION',1240,820,9.,40);no(c,'EVER SOLD?',1240,430,T-wd(140,'it was ever'),76) if 0 else None;label(c,'A PATENT DOESN’T MEAN…',1240,330,T-b-.2,64);label(c,'…IT WAS SOLD',1240,500,T-wd(140,'it was ever'),76,bg=YE);label(c,'…IT WORKED WELL',1240,650,T-w,76,bg=YE)
    else:
        label(c,'IT MEANS SOMEBODY…',760,130,T-d-.05,76,bg=YE)
        for i in range(4):k=back((T-d-.05-.07*i)/.35);k>0 and (c.save(),c.translate(290+450*i,560),c.scale(k,k),rr(c,-195,-215,390,430,30,pt('FFFFFF',.14)),c.restore())
        for i,(s,q) in enumerate((('DREW IT','drew it'),('WROTE IT DOWN','wrote it'),('SENT IT IN','sent it'),('AN OFFICE SAID YES','and a patent'))):
            u=T-wd(141,q)+.1;x=290+450*i;y=560;k=back(u/.35)
            if k<=0:continue
            panel(c,x,y,390,430,k,YE if i==3 else 'FFFFFF')
            if u>.25:
                if i==0:sqw(c,x,y,80,.2);c.drawPath(tube([(x+150,y-150),(x+62,y-62)],[14,14]),pt('E0703A'));c.drawPath(poly([(x+74,y-70),(x+66,y-78),(x+44,y-44)]),pt(NV))
                elif i==1:[text(c,s_[:max(0,int((u-.25-.16*j)*70))],x-160,y-130+58*j,44,'46507A',1.,'l') for j,s_ in enumerate(('A square wheel can','roll smoothly on a','track of small','round humps. Each','corner drops','into a dip.'))]
                elif i==2:env(c,x+14*sin(t*2),y,1.05,4*sin(t*3))
                else:stamp(c,'YES',x,y,u-.25,150,GR)
            label(c,s,x,860,u-.2,50 if i<3 else 48,bg='FFFFFF')
def gearq(c,t):b2.gear(c,-60,20,66,t*.8,'E0703A');b2.gear(c,40,50,44,-t*1.2,'8E7BEA')
@shot(v(142)-.2)
def which(c,t,T):
    b=v(143)-.1;B=b-T+t;dots(c,'2F7F8A','388A95',t);ex(c,('wh',1),t,360,g=1120,s=1.85,pose=P(curious=(1.,(B,.4,0.)),joy=(0.,(B+.2,.4,.9)),smile=1.,arm=((46,-60),(.5,.5,(60,-140)),(B,.4,(94,-100))),gaze=(1,-.1),bl=(1.1,3.4,5.2)));j=int(t*2.2)%10
    for i in range(10):x=780+235*(i%5);y=440+300*(i//5);tile(c,i,x,y,(.72 if i!=j else .80) if T<b else .72,i==j and T<b)
    label(c,'WHICH ONE FOOLED YOU?',940,120,t-.1 if T<b else -1,76,bg=YE);label(c,'TELL ME YOUR WORST GUESS',900,120,T-b if 1 else -1,72,bg=YE);T>b+.4 and (rr(c,900,930,740,100,50,pt('FFFFFF')),text(c,'Comments: I thought it was a…',1270,992,46,'46507A'))
import ending
@shot(ending.start(ve(143)+.9+.2+ending.JOIN))
def outro(c,t,T):
    _=8;ending.draw(c,t)
