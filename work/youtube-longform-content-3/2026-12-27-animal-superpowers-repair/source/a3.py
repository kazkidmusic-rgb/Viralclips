from base import *
from a1 import forest,hopper,question,WIN,SPR
from a2 import labroom
import a2
# ================================================================ 5 pistol shrimp
card(ve(84)+1.,num=5,name='PISTOL SHRIMP',sp='Alpheus heterochaelis',credit='Robert Aguilar, Smithsonian (SERC) · CC BY 2.0',fit=True)
import shr
def sand5(c,cam,t,dark=0.,gy=880):
    sheets(c,cam,t,mixc('5CC4B8','1A3560',dark),mixc('17606E','0A1838',dark));rays(c,t,400,.13*(1-dark));hill(c,cam,.3,gy-60,mixc('2F8C88','122A52',dark),36,.9);[rock(c,x-cam[0]*.5,gy+20,mixc(h,'14284C',dark),s,q) for x,h,s,q in((140,'5E8F86',170,3),(1780,'4F827E',200,6))];hill(c,cam,.8,gy,mixc('E9D3A2','2B3F68',dark),14,2.);specks(c,cam,t,50);g=np.random.default_rng(3);[c.drawPath(ell(g.uniform(0,W),gy+g.uniform(30,190),g.uniform(6,18),g.uniform(3,7)),pt(mixc('CDB27E','1E3054',dark))) for _ in range(40)]
@shot(v(87)-.2)
def show5(c,t,T):
    """8 s: it feels its way out of its home, stops in the light, then the claw lifts"""
    d=330*(sm(t/3.6)*.92+.08*min(1,t/3.6));z=1+.10*sm((t-3.6)/3.6);cam_(c,z,lerp(960,1030,sm((t-3.6)/3.6)),lerp(540,600,sm((t-3.6)/3.6)));shr.world(c,t);shr.burrow(c);x=360+d*1.32;L=sm((t-5.05)/.8);op=6+8*max(0,sin(t*1.8))*(t<4.8)+46*L*(1-.15*sin(t*2.2))
    c.drawPath(ell(x-20,938,330,17),pt('6B5A3C',.35));shr.shrimp2(c,x,936,1.75,t,w=d*1.32/1.75,op=op,lift=L,look=1 if t<4.6 else -.3)
    # sand stirred up by the feet
    for i in range(12):
        q=(t*1.1+i*.31)%1
        if t<3.7:c.drawCircle(x-60-i%5*32-60*q,930-34*q*(1+i%3*.4),3+9*q,pt('F0DDB0',.45*(1-q)))
    shr.burrow(c,1);specks(c,(0,0),t,34,a=.3)
    c.restore();c.save()
    shr.front(c,t)
    # one measure, tied to the animal, then one name
    e=sm((t-1.7)/.5)*(1-sm((t-4.75)/.25))
    if e>0:
        x0,x1=x-430,x+690;y=1002;c.drawPath(poly([(lerp((x0+x1)/2,x0,e),y),(lerp((x0+x1)/2,x1,e),y)],False),ln('FFFFFF',6,e));[c.drawPath(poly([(q,y-16),(q,y+16)],False),ln('FFFFFF',6,e)) for q in(lerp((x0+x1)/2,x0,e),lerp((x0+x1)/2,x1,e))]
    label(c,'A FEW CENTIMETRES',x+130,1002,t-1.9 if t<4.9 else -1,58);label(c,'THE WEAPON',1190,250,t-5.5,78,bg=YE)
@shot(v(89)-.2)
def notouch(c,t,T):
    shr.world(c,t,300);c.drawPath(ell(450,942,270,15),pt('6B5A3C',.35));shr.shrimp2(c,470,940,1.35,t,op=lerp(8,50,sm((t-.3)/1.4)),lift=.25*sm((t-.3)/1.4),look=1);goby(c,1450,840,2.4,t);k=sm((T-wd(89,'touch')+.3)/.6);x0,x1=1010,1290;y=790
    if k>0:[c.drawPath(tube([[x,y],[x+22,y]],4),pt('FFFFFF')) for x in np.arange(x0,lerp(x0,x1,k),44)];arrow(c,(x0+20,y),(x0-10,y),'FFFFFF',k,10);label(c,'NO TOUCHING',1130,640,T-wd(89,'touch'),66)
def goby(c,x,y,s,t,ko=0.,h='F2A65A'):
    """small bottom fish; ko 0..1 tips over, dazed"""
    fish(c,x,y+18*s*ko,s,h,t*(.5*(1-ko))+.6,0,ang=ko*2.6,flip=-1,stripe=dk(h,.3))
    if ko>.6:[c.drawPath(poly([(x+cos(t*3+i*2.1)*46*s+10*k_*cos(q),y-34*s+sin(t*3+i*2.1)*12*s+10*k_*sin(q)) for j,q in enumerate(np.linspace(0,2*pi,11)[:-1]) for k_ in((1.4 if j%2 else .6)*s*.5,)]),pt(YE)) for i in range(3)]
def bigclaw(c,op,x=250,y=640,s=3.6,t=0):at(c,x,y+9*sin(t*1.9),s,1,.012*sin(t*1.5));shr.claw2(c,op);c.restore()
def drift(c,t):[c.drawCircle((i*173-t*(26+7*(i%4)))%1960-20,(i*127+14*sin(t+i))%1080,3+i%4*1.6,pt('BFE9FF',.30)) for i in range(46)]
TIPX,TIPY=1140,560
@shot(v(90)-.2)
def slow1(c,t,T):
    a=v(91)+.15;grad(c,mixc('2D7F96','173B62',.6),'0E2748');specks(c,(0,0),t,70);op=lerp(44,54,sm(t/1.2)) if T<a else 54*(1-sm((T-a)/.16));sh_=9*max(0,1-abs(T-a-.18)/.2)*sin(t*90);c.save();c.translate(sh_,sh_*.6);drift(c,t);bigclaw(c,op,t=t);c.restore()
    j=T-wd(92,'pushes')+.55;b=T-wd(93,'bubble')+.1;p=T-wd(93,'pressure')+.3
    if j>0:
        k=sm(j/.5);u=np.linspace(0,1,24)
        for i in range(9):
            y0=(i-4)*17;q=(t*2.6+i*.37)%1;X=TIPX+30+u*650*k;Y=TIPY+y0*(1+u*1.1)+7*np.sin(u*9-t*12+i);c.drawPath(tube(np.stack([X,Y],1),np.linspace(8,2.,24)),pt('CFF6FF',.55*k*(1-.55*pv(T,wd(93,'bubble'),.6))));c.drawCircle(TIPX+30+650*q*k,TIPY+y0*(1+q*1.1),5,pt('FFFFFF',(1-q)*k))
    if p>0:c.drawPath(ell(TIPX+230,TIPY,200*sm(p/.6),115*sm(p/.6)),ln(CY,8,.5+.3*sin(t*8)))
    if b>0:r=125*sm(b/1.4);bubble(c,TIPX+230+4*sin(t*3),TIPY,r)
    label(c,'SNAP!',760,170,T-a if T<v(92) else -1,120,bg=YE);label(c,'FAST JET OF WATER',1330,850,T-wd(92,'jet')+1.2 if T<v(93)-.1 else -1,76);label(c,'PRESSURE DROPS',1360,850,p if b<0 else -1,76);label(c,'A BUBBLE',1360,850,b-.1,84,bg=CY);tag(c,'SLOW MOTION')
@shot(v(94)-.2)
def crush(c,t,T):
    a=wd(94,'crushes')+.35;grad(c,'173B62','0A1C38');specks(c,(0,0),t,70);drift(c,t);bigclaw(c,0,t=t);x,y=TIPX+230,TIPY;k=sm((T-a)/.35);r=lerp(150,5,k**1.6)+8*sin(t*30)*(k<.9)*(T>a-.4)
    if k<1:bubble(c,x,y,r*1.1);[arrow(c,(x+cos(q)*330,y+sin(q)*330),(x+cos(q)*(r+30),y+sin(q)*(r+30)),'FF6A5E',sm((t-.05*i)/.3),15) for i,q in enumerate(np.arange(8)*pi/4+.2)]
    z=T-a-.33
    for i in range(4):
        u=(z-.13*i)/1.5
        if 0<u<1:c.drawCircle(x,y,1500*u,ln('FFFFFF' if i%2==0 else CY,30*(1-u)+2,.9*(1-u)))
    if 0<z<.1:c.drawPaint(pt('FFFFFF',.8*(1-z/.1)))
    label(c,'SNAP!',760,170,T-wd(95,'loud snap')+.1 if T<wd(95,'shock') else -1,130,bg=YE);label(c,'SHOCK WAVE',760,170,T-wd(95,'shock')+.1,104);tag(c,'SLOW MOTION')
    for i in range(3):
        u=(T-wd(95,'and it sends')-.45*i)/1.4
        if 0<u<1:c.drawCircle(x,y,1300*u,ln(CY,22*(1-u)+2,.8*(1-u)))
@shot(wd(95,'that can stun'))
def stun(c,t,T):
    shr.world(c,t,300);c.drawPath(ell(310,942,240,14),pt('6B5A3C',.35));shr.shrimp2(c,330,940,1.2,t,op=0,lift=.25,look=1);u=t/.55;[c.drawCircle(820,800,900*(u-.15*i),ln('FFFFFF',20*(1-min(1,u*.5)),max(0,.9-.5*u))) for i in range(3) if 0<u-.15*i<1.7];ko=back((t-.42)/.45);goby(c,1420+60*sm((t-.4)/.4),820,3.,t,ko=max(0,min(1.05,ko)));label(c,'SHOCK WAVE',760,170,t+1,104);label(c,'STUNNED',1430,470,t-.8,96,bg=YE)
def thermo(c,x,y,h,k,txt,col_='FF4B3E'):therm(c,x,y,h,k,col_);txt and text(c,txt,x,y+130,70,'FFFFFF')
@shot(v(96)-.2)
def flash(c,t,T):
    a=wd(96,'flash')+.1;grad(c,'0B1A3A','050C20');specks(c,(0,0),t,60,a=.2);z=T-a;x,y=720,540;k=max(0,1-abs(z)/.45) if z<0 else max(0,1-z/5.5);br=max(.0,1-abs(z-.03)/.12)
    if z<0:bubble(c,x,y,lerp(150,26,sm((t)/(a-v(96)+.2))))
    else:
        for r,al in((420,.07),(260,.12),(140,.25),(70,.5)):c.drawCircle(x,y,r*(.9+.1*sin(t*13))*(.35+.65*k),pt('BFE4FF',al))
        for i in range(12):q=i*pi/6+t*.2;l=(330 if i%2 else 210)*(.35+.65*k);c.drawPath(tube([[x+cos(q)*50,y+sin(q)*50],[x+cos(q)*l,y+sin(q)*l]],[9,.6]),pt('FFFFFF',.8))
        c.drawCircle(x,y,46,pt('FFFFFF'))
    br>0 and c.drawPaint(pt('FFFFFF',.85*br));label(c,'A FLASH OF LIGHT',720,170,T-wd(96,'flash')-.2 if T<v(97)-.1 else -1,84)
    q=T-wd(97,'inside')+.2
    if T>v(97)-.1:label(c,'SCIENTISTS ESTIMATED',720,170,T-wd(97,'scientists'),76)
    if q>0:
        m=sm((T-wd(97,'reaches'))/1.9);therm(c,1450,760,520,.05+.8*m);text(c,f'{int(4700*m):,} °C',1450,930,120,'FFFFFF',min(1,q*3));text(c,'AT LEAST',1450,1000,56,YE,min(1,q*3))
    tag(c,'SLOW MOTION')
@shot(v(98)-.2)
def suncmp(c,t,T):
    grad(c,'120A2A','2A1244');stars(c,t,90)
    for r,a in((760,.10),(690,.16),(630,.3)):c.drawCircle(1560,620,r+10*sin(t*3+r),pt('FFB23E',a))
    fill(c,ell(1560,620,580),'FFC93B',0,0,extra=lambda c:[c.drawPath(ell(1560+430*cos(i*2.1+t*.1),620+430*sin(i*1.7),90+20*sin(t*2+i),46,.4*i),pt(('FFDD73','FFAE2B')[i%2],.8)) for i in range(16)])
    x,y=430,560;[c.drawCircle(x,y,r*(1+.05*sin(t*11)),pt('BFE4FF',a)) for r,a in((150,.12),(90,.25),(50,.5))];c.drawCircle(x,y,26,pt('FFFFFF'));text(c,'4,700 °C',x,800,96,'FFFFFF',sm(t/.3));text(c,'BUBBLE, AT LEAST',x,866,50,CY,sm(t/.3));k=sm((T-wd(98,'surface')+.2)/.4);text(c,'ABOUT 5,500 °C',1500,640,104,NV,k);text(c,"SUN'S SURFACE",1500,706,54,'8A3F12',k)
@shot(v(99)-.2)
def tiny(c,t,T):
    z=sm(t/2.2);sheets(c,(0,0),t,'2C8FB0','0E3560');rays(c,t,400,.12);specks(c,(0,0),t,60);x,y=960,560;r=lerp(150,5,z);[c.drawCircle(x,y,r*q,pt('BFE4FF',a)) for q,a in((2.2,.15),(1.5,.3))];c.drawCircle(x,y,r,pt('FFFFFF',1-.9*sm((t-2.4)/.3)))
    if t>1.9:c.drawCircle(x,y,60+10*sin(t*5),ln('FF5B4D',7))
    k=back((T-wd(99,'to heat')+.1)/.35)
    if k>0:c.save();c.translate(1500,760);c.scale(k,k);therm(c,0,0,360,.22,'3DB3E8');c.restore();label(c,'THE SEA STAYS COOL',1450,930,T-wd(99,'the water')+.1,66)
    label(c,'TOO SMALL, TOO SHORT',960,190,T-wd(99,'too small'),84)
@shot(v(100)-.2)
def cowboy(c,t,T):
    shr.world(c,t,0);shr.burrow(c);b=sm((T-wd(100,'made'))/.6);X=800;c.drawPath(ell(X-20,938,330,17),pt('6B5A3C',.35));shr.shrimp2(c,X,936,1.75,t,op=4,lift=.8*b,aim=34*b,look=.4);shr.burrow(c,1);c.save();c.translate(X+62*1.75,936-128*1.75);c.scale(1.3,1.3);c.rotate(4+2*sin(t*3));k=back((t-.35)/.4);c.translate(0,-300*(1-min(1,k)));fill(c,smooth([(-52,-10),(-46,-62),(-20,-56),(0,-66),(22,-56),(48,-62),(54,-10)],50),'8A5A34',7,.2);fill(c,smooth([(-120,-22),(-70,-8),(0,-4),(70,-8),(120,-22),(70,12),(0,16),(-70,12)],60),'8A5A34',5,.2);c.drawPath(tube([[-50,-14],[0,-9],[52,-14]],6),pt('D9453E'));c.restore()
    if b>.8:steam(c,X+350*1.75,936-300*1.75,t,5,14,240,.7,.42,dr=70)
# ================================================================ 4 axolotl
card(ve(100)+1.,num=4,name='AXOLOTL',sp='Ambystoma mexicanum',credit="Nasreddine Nas'h · CC BY-SA 4.0",cy=.5)
PK=dict(h='F6B7C0',gl='E8587A',gold=False)
def canal(c,cam,t,dark=0.):
    sheets(c,cam,t,mixc('5E9C86','2A4650',dark),mixc('1F4A4A','0E2230',dark));rays(c,t,300,.12*(1-dark),'E9FFC8')
    for i in range(9):x=(i*330-cam[0]*.4)%2970-300;[c.drawPath(tube(spline([(x+j*40,-60),(x+j*60+16*sin(t*.5+i+j),200),(x+j*74,330+70*(i%3)+40*j)],14),np.linspace(12,3,14)),pt(mixc('3C6B4C','1C3538',dark+.0))) for j in(-1,0,1,2)]
    hill(c,cam,.5,900,mixc('3E5E48','1A2F38',dark),30,.4);hill(c,cam,.9,975,mixc('7A6A4A','2C3640',dark),14,1.1);[weed(c,(i*240-cam[0]*.9)%2400-150,1010,mixc(('4E8A55','6CA35B')[i%2],'24453F',dark),150+80*(i%3),t,i*1.9,17) for i in range(10)];specks(c,cam,t,50,h='E9FFD0')
@shot(wd(102,'a salamander')-.1)
def smile(c,t,T):
    z=sm((T-wd(102,'with a face')+.2)/1.2);canal(c,(t*60,0),t);x=760+70*t;cam_(c,1+.9*z,lerp(960,x+230,z),lerp(560,800,z),960,560);axo(c,x,985,2.,t,w=t*.62,op=1-bl(t,1.2,3.6));
@shot(v(103)-.2)
def scar(c,t,T):
    grad(c,'F7DDC4','FFF3E4');k=sm((T-wd(103,'closes'))/1.);s=sm((T-wd(103,'leaves'))/.7);x=960
    fill(c,smooth([(620,140),(980,120),(1010,420),(1000,690),(900,760),(740,760),(650,690),(600,420)],90),'D99A6C',22,.18,extra=lambda c:rect(c,500,60,700,260,'3D6FB0'));rect(c,612,300,404,26,'2F5A94')
    c.saveLayerAlpha(None,int(255*(1-sm((t-.5)/.6))));fill(c,smooth([(700,740),(940,740),(920,980),(1010,1040),(1040,1090),(720,1090),(730,940)],70),'D99A6C',18,.18);c.restore()
    if t>.5:
        P=smooth([(722,1090),(722,860),(740,800),(900,800),(918,860),(918,1090)],50);c.drawPath(P,skia.Paint(AntiAlias=True,Color=col('8A5A3C',.8*sm((t-.6)/.5)),Style=skia.Paint.kStroke_Style,StrokeWidth=6,PathEffect=skia.DashPathEffect.Make([18,16],t*20)))
    if s>0:c.drawPath(tube(spline([(720,716),(820,736),(925,714)],16)[:max(2,int(16*s))],6),pt('A8603F'));[c.drawPath(tube([[745+i*32,700],[751+i*32,752]],3.5),pt('A8603F',s)) for i in range(6)]
    label(c,'WOUND CLOSES',1390,480,T-wd(103,'closes'),76,tail=(-420,220));label(c,'SCAR',1390,700,T-wd(103,'leaves')-.1,84,tail=(-450,24));text(c,'HUMAN',1390,250,120,dk('D99A6C',.5));tag(c,'ILLUSTRATION')
@shot(v(104)-.2)
def bump4(c,t,T):
    z=sm((T-v(105)+.2)/1.);cam_(c,1+.8*z,lerp(960,1020,z),lerp(560,800,z),960,560);labw(c,t);k=sm((T-wd(105,'a small bump')+.2)/2.2);axo(c,960,970,2.1,t,grow=.0 if k<=0 else .05+.33*k,glow=.6*(T>v(105))*(.6+.4*sin(t*4)),op=1-bl(t,1.4,4.6),**PK);c.resetMatrix();label(c,'SKIN COVERS IT',470,300,T-v(105)-.1 if T<wd(105,'and under') else -1,76);label(c,'A BUMP OF CELLS',470,300,T-wd(105,'a small bump'),76,bg=YE,tail=(560,420))
def labw(c,t):
    grad(c,'8FD3E0','4FA3BE');rays(c,t,400,.14);rect(c,-20,960,W+40,300,'E9DDC0');rect(c,-20,960,W+40,12,'FFF6E0');g=np.random.default_rng(4);[c.drawPath(ell(g.uniform(0,W),g.uniform(985,1080),g.uniform(12,30),g.uniform(7,14)),pt(('D2C09A','BFD0D0','F7EFD9')[_%3])) for _ in range(46)];[weed(c,x,985,'5FB56A',l,t,x,18) for x,l in((130,420),(210,300),(1720,460),(1810,330))];specks(c,(0,0),t,40);[bubble(c,300+14*sin(t*2+i),900-((t*130+i*160)%900),8+i%4*3) for i in range(6)]
def worker(c,x,y,s,t,h,n,ph,carry=None):
    y+=-abs(sin(t*5+ph))*9*s;cellb(c,x,y,64*s,h,t,ph,face=True)
    fill(c,smooth([(x-58*s,y-34*s),(x-46*s,y-84*s),(x,y-102*s),(x+46*s,y-84*s),(x+58*s,y-34*s)],40),YE,7*s,.2);c.drawPath(tube([[x-72*s,y-36*s],[x+72*s,y-36*s]],7*s),pt(YE))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-56*s,y+26*s,112*s,40*s),7,7),pt('FFFFFF'));text(c,n,x,y+57*s,32*s,NV)
    if carry:carry(c,x,y-126*s)
KN=(('F2EBD8','BONE'),('F28A7C','MUSCLE'),('F6B7C0','SKIN'))
@shot(v(106)-.2)
def site(c,t,T):
    grad(c,'8C3F63','C96B7F');b0,b1=wd(107,'bone'),wd(107,'toes');k=sm((T-v(107)+.2)/(b1-v(107)));zx=lerp(420,1180,sm((T-v(106)-.4)/6.));OUT=smooth([(-60,300),(760,330),(1180,390),(1460,350),(1790,300),(1810,350),(1580,430),(1840,440),(1840,500),(1590,510),(1800,610),(1770,660),(1470,600),(1180,640),(760,760),(-60,800)],160)
    fill(c,OUT,'F9CBD0',22,.14);c.save();c.clipPath(OUT);m=sm((T-wd(107,'muscle')+.2)/.8);bn=sm((T-b0+.2)/.9);sk=sm((T-wd(107,'skin')+.2)/.7);to=sm((T-b1+.4)/.7)
    L=lambda q:lerp(330,1420,q)
    if m>0:[c.drawPath(tube(spline([(300,yy),(lerp(300,760,m),yy+dy),(lerp(300,1330,m),yy+dy*.4)],16),[26*w for w in np.concatenate([np.linspace(.5,1,8),np.linspace(1,.4,8)])]),pt('E8695E')) for yy,dy in((440,-26),(640,26))]
    c.drawPath(tube([[-40,540],[300,540]],[46,46]),pt('FFF6E2'))
    if bn>0:c.drawPath(tube([[300,540],[lerp(300,860,min(1,bn*2)),535]],[44,34]),pt('FFF6E2'));bn>.5 and c.drawPath(tube([[930,530],[lerp(930,1360,bn*2-1),500]],[34,28]),pt('FFF6E2'))
    if to>0:[c.drawPath(tube([[1440,490+dy*.4],[lerp(1440,1720,to),470+dy]],[19,13]),pt('FFF6E2')) for dy in(-130,0,130)]
    c.restore();sk>0 and c.drawPath(OUT,ln('F29CAA',26*sk))
    for i in range(9):
        h,n=KN[i%3];x=220+i*175+30*sin(t*.9+i);y=(845 if i%2 else 940);cr=(lambda c,x,y:c.drawPath(tube([[x-46,y],[x+46,y]],13),pt('FFF6E2'))) if i%3==0 else (lambda c,x,y:c.drawPath(tube([[x-40,y],[x,y-6],[x+40,y]],[8,17,8]),pt('E8695E'))) if i%3==1 else (lambda c,x,y:fill(c,smooth([(x-42,y-16),(x+42,y-16),(x+42,y+16),(x-42,y+16)],30),'F6B7C0',4,.2));worker(c,x,y,1.3,t,h,n,i*1.3,cr if (int(t*.8)+i)%2 else None)
    label(c,'CELLS THAT REMEMBER',860,170,T-wd(106,'memory')+.1 if T<v(107)-.1 else -1,80);[label(c,s,x,y,T-q+.1,70,bg=YE) for s,x,y,q in(('BONE',420,250,b0),('MUSCLE',760,250,wd(107,'muscle')),('SKIN',1110,270,wd(107,'skin')),('TOES',1450,240,b1))];tag(c,'ILLUSTRATION')
@shot(v(108)-.2)
def newleg(c,t,T):
    cam_(c,1.25+.04*t,1000,760,960,600);labw(c,t);w=.0 if t<1.1 else (t-1.1)*.5;axo(c,930+60*max(0,t-1.1),970,2.1,t,grow=1 if t>.5 else lerp(.5,1,sm(t/.5)),w=w,glow=max(0,1-t/1.2),op=1-bl(t,1.),**PK);spark(c,1010,900,t-.45,'FFF3C0',R=240);c.resetMatrix();label(c,'A NEW LEG',620,260,T-wd(108,'new leg')-.1,96,bg=YE)
@shot(v(109)-.2)
def organs(c,t,T):
    cam_(c,1.35,1040,760,960,600);labw(c,t);c.drawPaint(pt('10294A',.35*sm(t/.6)));axo(c,900,970,2.2,t,see=sm((T-v(109)-.3)/.8),op=1-bl(t,2.,4.4),**PK);c.resetMatrix();label(c,'PARTS OF THE HEART',560,980,T-wd(109,'heart')+.4,70,tail=(318,-326));label(c,'PARTS OF THE BRAIN',1240,250,T-wd(109,'brain')+.4,70,tail=(-94,270));label(c,'DEPENDS ON THE INJURY',620,190,T-wd(109,'injury')+.3 if T<wd(109,'heart')-.3 else -1,66);tag(c,'ILLUSTRATION')
@shot(v(110)-.2)
def labs(c,t,T):
    labroom(c,t)
    for i in range(3):
        x=150+i*590;c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,420,520,430),18,18),pt('BFE9F5'));c.save();c.clipRect(skia.Rect.MakeXYWH(x,470,520,380));sheets(c,(i*300,0),t,'8FD3E0','4FA3BE');rect(c,x,810,520,60,'E9DDC0');weed(c,x+60,820,'5FB56A',200,t,i,14);axo(c,x+(300 if i!=1 else 240),822,.88,t+i,fx=1 if i!=1 else -1,w=t*.3,**(PK if i!=1 else {}));c.restore();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,420,520,430),18,18),ln('6E93A8',9));c.drawPath(tube([[x+40,440],[x+40,560]],5),pt('FFFFFF',.7))
    label(c,'STUDIED ALL OVER THE WORLD',900,290,T-wd(110,'laboratories'),74)
@shot(v(111)-.2)
def lonely(c,t,T):
    a=v(112)+.3;k=sm((T-a)/3.2);S=[(0,'7E93B5'),(170,'A3AFC4'),(330,'CDBDBD'),(470,'EBCFAE')];z=lerp(2.1,1.,k);cam_(c,z,960,lerp(800,560,k),960,560);sky(c,S)
    for i in range(16):x=i*135-60;h=170+130*abs(sin(i*2.7));rect(c,x,620-h,122,h+60,mixc('6E7894','8A90A6',(i%3)/2));[rect(c,x+18+34*(j%3),640-h+34*(j//3),18,18,'F6DDA0' if (i*3+j)%4 else '59627E') for j in range(int(h/34)*3-3)]
    rect(c,-900,640,3800,60,'8A7B62');[bare(c,x,660,120,'5B5046',i+2,3) for i,x in enumerate((180,620,1310,1760))]
    c.save();c.clipPath(poly([(360,700),(1560,700),(1560,1040),(360,1040)]));sheets(c,(0,0),t,'5E9C86','24504E',y0=120);hill(c,(0,0),1,960,'6B5E44',10,1.);[weed(c,x,990,'4E8A55',110+30*(i%2),t,i,12) for i,x in enumerate((420,500,1420,1500))];axo(c,980,965,.95,t,w=0,op=1-bl(t,1.,3.3,6.4,8.8));bubble(c,1170,860-(t*60)%160,7,.8);c.restore()
    for q in((-900,360),(1560,2800)):rect(c,q[0],690,q[1]-q[0],700,'8A7B62');rect(c,q[0],690,q[1]-q[0],16,'A6966F')
    rect(c,-900,1040,3800,600,'6E614B');c.resetMatrix();label(c,'CRITICALLY ENDANGERED IN THE WILD',930,190,T-wd(112,'critically')+.1,72);label(c,'XOCHIMILCO, MEXICO CITY',960,985,T-v(113),52)
# ================================================================ 3 wood frog
card(ve(113)+1.,num=3,name='WOOD FROG',sp='Rana sylvatica',credit='Ontley · CC BY-SA 3.0',cy=.5)
def burrow(c,t,k,snow=1.,cam=0.):
    """cut through the forest floor: k 0 winter .. 1 spring"""
    sky(c,land.lerpsky(WIN,SPR,k));g=np.random.default_rng(12)
    for i in range(10):x=i*220+g.uniform(-50,50);w=g.uniform(26,50);c.drawPath(tube([[x,330],[x+10,100],[x-8,-60]],[w,w*.85,w*.7]),pt(mixc('7F8DB2','6B5A4B',k)))
    rect(c,-20,320,W+40,900,mixc('6A5F66','6E5138',.5+.5*k));x=np.arange(-40,W+81,30.);s=snow
    for i in range(46):leaf(c,g.uniform(-40,1960),330+g.uniform(0,170),g.uniform(1.,2.),g.uniform(-.5,.5),mixc(('8C6A4A','A07A4E','7A5B45')[i%3],('B9773F','C98A4B','A5623A')[i%3],k))
    if s>0:c.drawPath(poly(np.concatenate([np.stack([x,330-90*s+16*np.sin(x*.006)],1),np.stack([x,345+10*np.sin(x*.01)],1)[::-1]])),pt('F4F8FF'))
    if k<.5:
        [c.drawCircle((i*223+30*sin(t+i))%1980-30,(i*91+t*(70+14*(i%4)))%(330-60*s),4+i%3*1.6,pt('FFFFFF',.9)) for i in range(34)]
    fill(c,smooth([(430,930),(480,640),(760,520),(1200,510),(1480,620),(1540,900),(1300,985),(700,990)],90),mixc('4A4350','54402F',k),0,0);[leaf(c,520+i*75,960+8*(i%3),1.3,.2*sin(i*2),mixc('7A6A62','A5733F',k)) for i in range(14)]
@shot(v(116)-.2)
def under(c,t,T):
    z=sm((T-v(117)+.2)/1.4)
    if z<1:c.save();c.translate(0,-570*z);forest(c,t,0,dens=1);snowfall(c,t,80);label(c,"ALASKA, WINTER",960,220,T-wd(116,'winter'),84);c.restore()
    if z>0:
        def B(c):cam_(c,1+.02*t,960,700,960,700);burrow(c,t,0);frog(c,960,945,1.6,t,1,ice=1,op=0,br=0,dn=.35)
        c.save();c.translate(0,570*(1-z))
        if z<1:c.save();c.clipRect(skia.Rect.MakeXYWH(0,262,W,3000));B(c);c.restore();a=sm((z-.55)/.45)
        else:a=1
        if a>0:c.saveLayerAlpha(None,int(255*a));c.clipRect(skia.Rect.MakeXYWH(0,-600,W,3000));B(c);c.restore()
        c.restore()
        if T>wd(117,'as hard'):q=T-wd(117,'stone')+.1;label(c,'HARD AS A STONE',960,190,q,84,bg=YE)
@shot(v(118)-.2)
def flat3(c,t,T):
    burrow(c,t,0);c.drawPaint(pt('101A3C',.45));cam_(c,1.12+.022*t,960,700,960,600);frog(c,820,945,1.6,t,1,ice=1,op=0,br=0,dn=.35);c.resetMatrix();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(240,130,1300,250),26,26),pt('0E1740'));ekg(c,290,1490,280,T,[]);label(c,'NO BREATH',560,460,T-wd(118,'breathing') ,70);label(c,'NO HEARTBEAT',960,460,T-wd(119,'beating'),70);k=back((T-v(120)+.1)/.4)
    if k>0:
        c.save();c.translate(1600,690);c.scale(k,k);q=smooth([(0,-210),(92,-40),(112,60),(70,150),(0,176),(-70,150),(-112,60),(-92,-40)],80);c.drawPath(q,pt('3E9BE0'));c.save();c.clipPath(q);f=.66*sm((T-v(120)-.2)/1.8);rect(c,-140,176-386*f*.86,280,500,'E9F7FF');[c.drawPath(poly([(x-26,176-386*f*.86+4),(x,176-386*f*.86-22),(x+26,176-386*f*.86+4)]),pt('E9F7FF')) for x in range(-120,130,48)];c.restore();c.drawPath(q,ln('FFFFFF',9));text(c,'2/3 ICE',0,268,84,'FFFFFF');c.restore()
def ice6(c,x,y,r,a,h='E9F7FF',al=1.):
    for i in range(6):q=a+i*pi/3;p=A_(x,y);e=p+A_(cos(q),sin(q))*r;c.drawPath(tube([p,e],[r*.10,r*.035]),pt(h,al));[c.drawPath(tube([p+(e-p)*f,p+(e-p)*f+A_(cos(q+d*.9),sin(q+d*.9))*r*.28*(1.2-f)],[r*.05,r*.02]),pt(h,al)) for f in(.45,.7) for d in(-1,1)]
@shot(v(121)-.2)
def crushc(c,t,T):
    grad(c,'5B2F55','8A4A6A');k=sm((T-wd(122,'cuts'))/1.4)
    for i in range(8):x=230+(i%4)*490;y=330+(i//4)*430;sh_=5*sin(t*40+i)*(0<k<1);cellb(c,x+sh_,y,170*(1-.22*k),mixc('F2937F','8FA4BE',k),t*(1-k),i,sq=.30*k)
    for i in range(9):x=-10+(i%5)*490-(i//5)*0;y=(110,545,980)[i%3];r=lerp(20,235,sm((T-v(121)-.2-.1*i)/2.6))*(1+.12*k);ice6(c,x+(i%2)*40,y,r,i*.4+t*.05)
    label(c,'ICE CRUSHES CELLS',960,190,T-wd(122,'crushes')+.3,84);T>v(121)-.1 and T<v(122)-.1 and label(c,'THE END FOR MOST ANIMALS',960,190,T-wd(121,'the end'),70);tag(c,'ILLUSTRATION')
@shot(v(123)-.2)
def sugar(c,t,T):
    burrow(c,t,.15);a=wd(124,'pumps');ic=.55*sm((T-v(124))/2.);cam_(c,1.25,960,760,960,600);frog(c,860,945,1.95,t,1,ice=ic,op=.6,br=.5);k=pv(T,wd(124,'liver')-.5,.5);x,y=850,770
    if k>0:
        c.saveLayerAlpha(None,int(255*k));c.drawPath(ell(x,y,215,120),pt('101A3C',.45));fill(c,smooth([(x-84,y-12),(x-30,y-62),(x+70,y-50),(x+96,y),(x+30,y+48),(x-52,y+44)],60),'A8453F',11,.2)
        for i in range(34):
            u=(t*.6+i*.618)%1;q=i*2.4;r=u*330*pv(T,a-.2,.8);px,py=x+cos(q)*r*1.05,y+sin(q)*r*.48;s=9+5*(i%3)/2;T>a-.2 and c.drawRect(skia.Rect.MakeXYWH(px-s,py-s,2*s,2*s),pt('FFFFFF' if i%3 else 'FFE8A8',1-.7*u))
        c.restore()
    c.resetMatrix()
    b=T-wd(123,'plan')+.2
    if b>0 and T<v(124)-.1:e=back(b/.35);c.save();c.translate(1360,330);c.scale(e,e);[c.drawCircle(0,0,r,pt('FFE58A',a_)) for r,a_ in((170,.15),(130,.25))];fill(c,ell(0,0,84),YE,10,.12);fill(c,smooth([(-34,74),(34,74),(28,130),(-28,130)],30),'8A93AD',5,.2);c.restore()
    label(c,'LIVER',420,330,T-wd(124,'liver'),80,tail=(400,275));label(c,'SUGAR',1450,420,T-wd(124,'sugar')+.6,96,bg=YE);T>v(124) and tag(c,'ILLUSTRATION')
@shot(v(125)-.2)
def inoutc(c,t,T):
    grad(c,'32527E','4A78A6');k=sm((T-wd(125,'ice forms')+.3)/1.6);s=sm((t-.1)/1.2);C=[(300,330),(850,290),(1420,350),(560,780),(1120,790),(1690,770),(40,790)]
    for i,(x,y) in enumerate([(580,120),(1130,80),(590,540),(1130,540),(1680,540),(290,930),(850,1000),(1400,1010),(60,550),(1850,220),(850,560),(300,590)]):ice6(c,x,y,115*sm((T-wd(125,'ice forms')+.3-.06*i)/1.),i*.5+t*.04)
    for i,(x,y) in enumerate(C):
        cellb(c,x,y,215-8*k,'F2937F',t,i,face=False);[c.drawRect(skia.Rect.MakeXYWH(x+cos(j*2.4+t*.5)*(36+13*j)*s-9,y+sin(j*2.4+t*.5)*(36+13*j)*s-9,19,19),pt('FFFFFF' if j%3 else 'FFE8A8')) for j in range(11)]
    label(c,'SUGAR INSIDE',850,300,T-wd(125,'protects'),76,bg=YE);label(c,'ICE OUTSIDE THE CELLS',1130,545,T-wd(125,'around')+.1,76);tag(c,'ILLUSTRATION')
@shot(v(126)-.2)
def months(c,t,T):
    grad(c,'BFD0EA','EEF4FD');snowfall(c,t,60);u=min(.999,max(0,(T-wd(126,'wild'))/(wd(126,'six')-wd(126,'wild')+.3)));M=('OCT','NOV','DEC','JAN','FEB','MAR','APR');n=int(u*7);f=(u*7)%1;x,y=560,540
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-250,y-290,500,560),26,26),pt(NV,.2));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-262,y-300,500,560),26,26),pt('FFFFFF'));rect(c,x-262,y-300,500,120,'E0453A');[c.drawCircle(x-150+i*92,y-300,15,pt(NV)) for i in range(4)];text(c,M[min(6,n)],x-12,y+110,220,NV)
    if u<.99 and f>.45 and u>0:q=(f-.45)/.55;c.save();c.translate(x-12,y-180);c.scale(1,max(.02,cos(q*pi/2)));c.drawRect(skia.Rect.MakeXYWH(-250,0,500,440),pt('F2F5FB'));text(c,M[min(6,n)],0,290,220,NV);c.restore()
    fill(c,ell(1340,930,470,80),'FFFFFF',0,0);frog(c,1310,900,1.6,t,1,ice=1,op=0,br=0,dn=.35);e=T-v(127)+.1
    label(c,'ABOUT 6 MONTHS',1330,260,T-wd(126,'six')+.1 if e<0 else -1,92,bg=YE);label(c,'ALL 18 SURVIVED',1330,260,e,92,bg=YE)
    if e>0:[check(c,900+i*52,420+0*i,17,(e-.05*i)/.25) for i in range(18)]
@shot(v(128)-.2)
def spring(c,t,T):
    k=sm((T-v(128)-.2)/2.2);cam_(c,1+.025*t,960,760,960,700);burrow(c,t,k,1-k);c.drawCircle(1500,lerp(300,120,k),90,pt('FFE58A',k*.95));ic=1-sm((T-v(129)+.2)/1.8);frog(c,960,945,1.6,t,1,ice=ic,op=0,br=0,dn=.35);[drop(c,700+i*170,lerp(400,900,((t*1.1+i*.37)%1)**2),12,a=k*(1-ic*.3)) for i in range(4) if T>v(129)-.3 and T<v(130)+.9];c.resetMatrix();label(c,'SPRING',960,190,T-wd(128,'spring') if T<v(130) else -1,100,bg=YE)
    if T>v(130)+.35:[text(c,'.',905+i*55,230,190,'FFFFFF',1. if T>v(130)+.35+.35*i else 0) for i in range(3)]
@shot(v(131)-.2)
def beat(c,t,T):
    B=[wd(131,'one heart')+.2,wd(132,'another')];burrow(c,t,1,0);cam_(c,1.33+.03*t,960,780,960,640);q=max([0]+[hump((T-b)/.4) for b in B]);frog(c,860,945,1.6*(1+.012*q),t,1,ice=0,op=0 if T<B[1]+.2 else .35,br=0,dn=.3);c.resetMatrix();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(240,110,1300,270),26,26),pt('0E1740'));ekg(c,290,1490,280,T,[b-.12 for b in B]);x,y=880,720;s=1+.35*q;p=skia.Path();p.moveTo(x,y+40*s);p.cubicTo(x-70*s,y-10*s,x-34*s,y-52*s,x,y-16*s);p.cubicTo(x+34*s,y-52*s,x+70*s,y-10*s,x,y+40*s);c.drawPath(p,ln('FF8A96',22*q+3,.35));c.drawPath(p,pt('FF5B6E',.55+.45*q))
@shot(v(133)-.2)
def hopoff(c,t,T):
    a=wd(133,'hops')-.15;st=hump((T-wd(133,'stretches'))/1.1);br=hump((T-wd(133,'takes'))/1.2);cam=0;cx=sm((T-a)/3.2)*620;forest(c,t+9,1,cx);X=lambda x:x-cx
    c.drawPath(ell(X(1880),985,470,80),pt('7FC4DC'));[c.drawPath(ell(X(1880),985,470*((t*.4+i/3)%1),80*((t*.4+i/3)%1)),ln('FFFFFF',4,.6*(1-(t*.4+i/3)%1))) for i in range(3)];frog(c,X(1830),955,1.15,t+2,-1,h='B98455',op=1-bl(t,3.,5.2));x,y,h,r,cr=520,920,0,0,0
    for i in range(3):
        t0=a+.95*i;x2,y2,h2,r2,c2=hopper(T,t0,520+240*i,920,240,200,.62)
        if T>=t0-.16:x,y,h,r,cr=x2,y2,h2,r2,c2
    c.save();c.translate(0,0);frog(c,X(x),y-6*br,1.5*(1+.03*br),t,1,hop=max(h,.55*st*(h==0)),rot_=r+.10*st,op=1-bl(T,v(133)+.1,a-.3),br=1);c.restore();[leaf(c,X(520+40*i),920+10*i-120*hump((T-a-.1*i)/1.1),1.2,.4*i+3*max(0,min(1,(T-a)/1.1)),'C98A4B') for i in range(3)]
    if T>ve(133)-.6:u=min(1,(T-ve(133)+.6)/.4);s=back(u);x_,y_=X(1560),560-20*sin(t*4);p=skia.Path();p.moveTo(x_,y_+50*s);p.cubicTo(x_-90*s,y_-14*s,x_-44*s,y_-66*s,x_,y_-20*s);p.cubicTo(x_+44*s,y_-66*s,x_+90*s,y_-14*s,x_,y_+50*s);c.drawPath(p,pt('FF5B6E'))
