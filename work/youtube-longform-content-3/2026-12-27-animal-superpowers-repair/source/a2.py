from base import *
from a1 import forest,mini,question
import an
toad=alive_(an.toad,.022);godwit=alive_(an.godwit,.014)
# ================================================================ 8 bombardier beetle
card(ve(36)+1.,num=8,name='BOMBARDIER BEETLE',sp='Pheropsophus jessoensis',credit='Shinji Sugiura, PeerJ 2023 · CC BY 4.0',cy=.5)
def floor(c,cam,t,dusk=0.,gy=820):
    """forest floor at beetle height"""
    grad(c,mixc('8CC7A0','2F4A6B',dusk),mixc('DDF0C4','6F86A0',dusk));g=np.random.default_rng(9)
    for i in range(9):x=(i*330-cam*.25)%2900-350;y=gy-40;s=g.uniform(1.6,3.2);[c.drawPath(smooth([(x,y),(x+a*120*s,y-160*s),(x+a*190*s,y-90*s),(x+a*120*s,y-90*s)],30),pt(mixc(mixc('7DB37B','A8CF92',(i%3)/2),'34506B',dusk))) for a in(-1,-.3,.5,1)]
    for i in range(5):x=(i*620-cam*.5)%3100-400;c.drawPath(tube([[x,gy+50],[x+10,gy-190]],[15,11]),pt(mixc('F2E6CF','7E8AA0',dusk)));fill(c,smooth([(x-90,gy-170),(x-60,gy-250),(x+10,gy-280),(x+80,gy-250),(x+110,gy-170),(x+10,gy-186)],50),mixc(('D9604A','C98A4B')[i%2],'4E5A78',dusk),12,.2)
    x=np.arange(-40,W+81,30.);c.drawPath(poly(np.concatenate([np.stack([x,gy+8*np.sin((x+cam)*.006)],1),[[W+80,H+300],[-40,H+300]]])),pt(mixc('8A6B4C','3A4660',dusk)))
    for i in range(24):X=(g.uniform(0,2600)-cam)%2600-300;Y=gy+g.uniform(26,240);leaf(c,X,Y,g.uniform(.7,1.7),g.uniform(-.4,.4),mixc(('C98A4B','B0693A','D9B060')[i%3],'4E5A78',dusk*.7))
def antb(c,x,y,s,t,fx=1,w=0.,h='3A2A3E'):
    at(c,x,y,s,fx)
    for q,o in((dk(h,.3),6),(h,0)):
        for i,hx in enumerate((-16,0,16)):u=(w+i*.5+(o>0)*.5)%1;X=lerp(16,-16,u/.6) if u<.6 else lerp(-16,16,(u-.6)/.4);up=0 if u<.6 else 12*sin(pi*(u-.6)/.4);f=A_(hx*2.6+X+o,-up);c.drawPath(tube([(hx,-46),(hx*1.8+o,-66),f],[4,3.6,2.4]),pt(q))
    limb(c,[(-34,-50),(-82,-58)],[17,30],h,5);limb(c,[(-34,-48),(26,-50)],[11,14],h,4);fill(c,ell(56,-60,25,22),h,4,.2);c.drawCircle(64,-64,5,pt('FFFFFF'));c.drawCircle(65,-64,2.8,pt('17152E'));[c.drawPath(tube(spline([(66,-76),(86,-104+k*8),(112,-96+8*sin(t*9+k))],8),[3]*8),pt(h)) for k in(0,1)];c.restore()
@shot(v(39)-.2)
def bug1(c,t,T):
    cam=t*70;floor(c,cam,t);x=lerp(520,900,sm(t/4.4));beetle(c,x,850,1.9,t,w=(x+cam)/80);k=pv(T,wd(39,'chemistry')-.4,.5)
    if k>0:
        def f(c):
            c.drawPaint(pt('EAF5FB'));fill(c,smooth([(1330,300),(1330,380),(1230,560),(1250,600),(1470,600),(1490,560),(1390,380),(1390,300)],70),'FFFFFF',6,.1);c.save();c.clipPath(smooth([(1330,300),(1330,380),(1230,560),(1250,600),(1470,600),(1490,560),(1390,380),(1390,300)],70));rect(c,1200,480+6*sin(t*5),320,200,'8E6BD0');c.restore();[bubble(c,1300+30*i,590-((t*90+i*47)%150),9) for i in range(5)]
        lens(c,1360,460,210,f,back(k));c.drawPath(tube([[x-120,700],[1180,560]],[3,6]),pt('FFFFFF',.8*k))
@shot(v(40)-.2)
def lab(c,t,T):
    grad(c,'F6D9A0','FCEBC8');B=smooth([(120,560),(260,250),(860,130),(1420,230),(1640,560),(1420,850),(860,950),(260,860)],120);fill(c,B,'26304F',30,.2);I=smooth([(190,560),(310,310),(860,200),(1370,290),(1560,560),(1370,790),(860,880),(310,800)],120);fill(c,I,'F2C68C',0,0)
    sq=pv(T,wd(41,'squeezes')-.1,.7);op_=pv(T,wd(41,'squeezes'),.5);en=T-wd(42,'enzymes');bo=pv(T,wd(42,'violent')-.6,1.)
    fill(c,smooth([(1080,410+30*sq),(1180,350+44*sq),(1390,360+44*sq),(1480,540),(1390,720-44*sq),(1180,730-44*sq),(1080,670-30*sq),(1010,540)],80),'FFF3DC',12,.12)
    c.save();c.clipPath(smooth([(1090,420+30*sq),(1185,364+44*sq),(1385,374+44*sq),(1466,540),(1385,706-44*sq),(1185,716-44*sq),(1090,660-30*sq),(1026,540)],80));rect(c,980,300,540,240,'7E6BD0');rect(c,980,540,540,240,'3FB6A8');[c.drawCircle(1040+37*i+8*sin(t*2+i),(430 if i%2 else 640)+18*cos(t*1.5+i),11,pt('B9ADF0' if i%2 else 'A8EBE0')) for i in range(12)];c.restore()
    c.drawPath(tube([[800,540],[1030,540]],[34,34]),pt('FFF3DC'));hot=mixc('FFE9C0','FF8A3D',bo);ch=smooth([(330,540),(400,400),(620,360),(790,430),(820,540),(790,650),(620,720),(400,680)],80);fill(c,ch,hot,14,.14)
    if op_>0:
        g=np.random.default_rng(4)
        for i in range(34):u=((T-wd(41,'squeezes'))*.75+i/34)%1;inn=u>.45;x=lerp(1030,790,u/.45) if not inn else 600+190*cos(i*2.4+t*2.*(1+bo))*min(1,(u-.45)*4);y=540+g.uniform(-14,14) if not inn else 540+130*sin(i*1.7+t*2.6*(1+bo))*min(1,(u-.45)*4);(T-wd(41,'squeezes'))*.75+i/34>1 and c.drawCircle(x,y,12,pt('7E6BD0' if i%2 else '3FB6A8'))
    if en>-.2:
        for i in range(9):a=i*.7;x,y=600+170*cos(a+.4*sin(t)),540+130*sin(a*1.3);k=back((en+.2-.05*i)/.3);k>0 and c.drawPath(poly([(x+22*k*cos(q)*(1 if j%2 else .5),y+22*k*sin(q)*(1 if j%2 else .5)) for j,q in enumerate(np.linspace(0,2*pi,11)[:-1])]),pt('FFFFFF'))
    if bo>0:[bubble(c,450+38*i,680-((t*300+i*83)%300),14+5*(i%3),bo) for i in range(9)];[spark(c,600+90*sin(j*3),540+70*cos(j*2),(t*1.3+j*.33)%1*.8,'FFF6C0',R=170,seed=j) for j in range(3)]
    c.drawPath(tube([[330,540],[150,540]],[30,20]),pt(hot))
    label(c,'STORAGE',1250,830,T-wd(40,'storage'),72);label(c,'SECOND CHAMBER',600,810,T-wd(41,'second')+.1,72);label(c,'ENZYMES',600,290,T-wd(42,'enzymes'),64,bg=YE);tag(c,'ILLUSTRATION')
def spray(c,x,y,a,T,n=11,s=1.,sp=1.,L=620):
    """separate little clouds, one after another"""
    for i in range(n):
        u=(T*sp+i/n)%1;r=(16+70*u)*s;p=A_(x+cos(a)*L*u*s,y+sin(a)*L*u*s+60*u*u*s);k=(1-u)**.8;[c.drawCircle(float(p[0]+r*.7*cos(j*2.1+i)),float(p[1]+r*.6*sin(j*2.1+i)),float(r*.62),pt(('FFFFFF','FFE3B0','FFC27A')[(i+j)%3],.75*k)) for j in range(5)]
@shot(v(43)-.2)
def spray1(c,t,T):
    floor(c,300,t);a=wd(43,'burning')-.5;on=T>a;x=1150-max(0,.0);ax=lerp(-60,560,sm(t/1.1))-900*sm((T-a-.25)/.9);antb(c,ax if ax<560 else 560,850,2.3,t,1 if T<a+.2 else -1,w=t*3);beetle(c,1200+6*sin(t*50)*on*(T<a+3.4),850,1.9,t,tail=1 if on else .2,r=.10*on)
    if on:spray(c,900,770,pi+.06,t,s=1.15,sp=2.2)
    therm(c,1660,640,330,.12+.80*pv(T,wd(43,'one hundred'),1.));label(c,'BOILING WATER',1500,985,T-wd(44,'boiling'),64,bg=CY)
    if T>v(44)-.1:steam(c,1660,300,t,6,60,200,.5,.5)
    label(c,'ABOUT 100 °C',1440,225,T-wd(43,'one hundred')-.2,84)
@shot(v(45)-.2)
def pulses(c,t,T):
    grad(c,'3A2F5C','6B4E77');k=T-wd(46,'hundreds');fill(c,smooth([(1300,300),(1500,240),(2100,200),(2100,900),(1500,820),(1290,640),(1230,470)],90),'26304F',26,.2);limb(c,[(1500,540),(1330,520),(1210,500)],[150,105,60],'C98132',18);c.drawPath(ell(1160,496,16,38),pt('3A2320'))
    for i in range(7):
        u=(t*.55+i/7)%1;x=1130-1250*u;r=44+110*u;q=(1-u)**.6
        for j in range(8):c.drawCircle(x+r*.62*cos(j*.8+i),500+30*u+r*.55*sin(j*.8+i)+20*sin(i*3)*u,r*.52,pt(('FFFFFF','FFE3B0','FFC27A','FFF0D2')[(i+j)%4],.92*q))
    label(c,'NOT ONE LONG JET',960,170,T-v(45)-.1 if k<0 else -1,84);label(c,'HUNDREDS OF PULSES A SECOND',960,170,k,84,bg=YE);tag(c,'SLOW MOTION')
def labroom(c,t,wall='DCEBF2'):
    grad(c,wall,'F4F9FB');[rect(c,120+i*620,120,520,18,'B9CEDA') for i in range(3)]
    for i in range(8):x=170+i*225;h=70+20*(i%3);fill(c,smooth([(x,118),(x,118-h),(x+60,118-h),(x+60,118)],30),('8E9BD6','6CC2B2','E9A05C','D97E9A')[i%4],6,.15)
    rect(c,-20,850,W+40,400,'C9A77C');rect(c,-20,850,W+40,16,'E2C79F')
@shot(v(47)-.2)
def gulp(c,t,T):
    labroom(c,t);a=wd(47,'swallowed');m=sm((T-a+.15)/.12)*(1-sm((T-a-.32)/.12));u=min(1,max(0,(T-a)/.16));w=min(1,max(0,(T-a-.18)/.16));bx=lerp(-120,560,sm((t-.1)/2.4));toad(c,1230,860,1.55,t,mouth=m*.8,look=(-.7 if T<a+.4 else 0,.35 if T<a+.4 else 0),gulp=hump((T-a-.45)/.5),op=1-bl(T,a+.6,a+1.6,v(48)+.9))
    if T<a+.34:
        P,Q=A_(1160,620),A_(bx+30,790);tip=lerp(P,Q,u) if w<=0 else lerp(Q,P,w)
        if u>0:c.drawPath(tube(spline([tuple(P),tuple((P+tip)/2+A_(0,-60)),tuple(tip)],14),np.linspace(22,30,14)),pt('F0798A'))
        if w<=0:beetle(c,bx,860,1.15,t,w=bx/50)
        else:beetle(c,tip[0]-30,tip[1]+60,1.15*(1-.6*w),t)
    label(c,'LABORATORY TEST, JAPAN',960,215,T-wd(47,'laboratory'),66);label(c,'THE END?',430,480,T-wd(48,'the end')+.1,92,bg=YE)
@shot(v(49)-.2)
def inside(c,t,T):
    labroom(c,t,'E6DDF0');a=wd(49,'fired')-.5;B=[a,a+.55,a+1.05,a+2.2,a+2.9];q=max([0]+[hump((T-b)/.42) for b in B]);j=sum(T>b for b in B);toad(c,760+10*sin(t*46)*q,860,1.7,t,worry=1 if T>a+.2 else 0,bump=(q,(0,50,-44,20,-20,0)[j],-86),look=(0,.6) if T<a+1.2 else (.6*sin(t*2),-.2),op=1-bl(T,a+1.6,a+3.1))
    for b in B:
        z=(T-b)/.8
        if 0<z<1:c.drawPath(ell(760,712,330*z,210*z),ln('FF8A3D',12*(1-z)+1,.8*(1-z)))
    k=back((T-v(50)+.1)/.4)
    if k>0:
        x,y=1430,500;m=lerp(0,107,sm((T-v(50)-.1)/2.4));c.save();c.translate(x,y);c.scale(k,k);c.drawCircle(0,0,250,pt(NV));c.drawCircle(0,0,226,pt('FFFFFF'));[c.drawPath(tube([[cos(i*pi/6)*196,sin(i*pi/6)*196],[cos(i*pi/6)*170,sin(i*pi/6)*170]],6),pt(NV)) for i in range(12)];am=m/60*2*pi-pi/2;ah=m/720*2*pi-pi/2;c.drawPath(tube([[0,0],[cos(am)*160,sin(am)*160]],[9,5]),pt(NV));c.drawPath(tube([[0,0],[cos(ah)*105,sin(ah)*105]],[12,8]),pt('E0453A'));c.drawCircle(0,0,16,pt(NV));c.restore();label(c,f'{int(m)//60} H {int(m)%60:02d} MIN',x,830,T-v(50),84)
@shot(wd(50,'almost'))
def outrow(c,t,T):
    labroom(c,t);a=wd(50,'opened')-.1;S={1,3,6,8,11,12};rect(c,-20,596,W+40,26,'B9CEDA');rect(c,-20,622,W+40,10,'9DB6C4')
    for i in range(14):
        b=i<7;x=(180+i*262) if b else 150+(i-7)*270;yy=598 if b else 968;sc=.50 if b else .64;o=i in S;dl=.09*(i*5%7);m=sm((T-a-dl)/.4)*o*(1-.6*sm((T-a-2.6)/.4));toad(c,x,yy,sc,t+i,mouth=m,worry=0 if not o or T>a+2.7 else 1,op=1-bl(T,a+.3*(i%7),a+2+.2*(i%5)),h=('9A7B4B','8C7A52','A5814A')[i%3])
        if o:
            u=(T-a-.5-dl)/1.5
            if u>0:y=lerp(yy-180*sc,yy+(12 if b else 40),sm(min(1,u*1.2)));beetle(c,x+20+110*sm(u-.4 if u>.4 else 0),y,.40,t,w=t*3*(u<1.4))
    label(c,'ALMOST HALF OF THE TOADS',900,250,T-wd(50,'almost')-.1,76)
@shot(v(51)-.2)
def alive(c,t,T):
    floor(c,900,t);x=960;s=T<v(51)+.9;beetle(c,x+(7*sin(t*60) if s else 0),860-26*hump((T-v(51)-1.1)/.4),2.9,t,shake=1 if s else 0,w=max(0,t-2.4)*1.4)
    if s:[drop(c,x+240*cos(i*1.1)*(.4+(t*2.2+i*.2)%1),640+200*((t*2.2+i*.2)%1)-160,9,'C9E8C0',1-((t*2.2+i*.2)%1)) for i in range(9)]
    label(c,'STILL ALIVE',960,270,T-wd(51,'still'),104,bg=YE)
# ================================================================ 7 octopus
card(ve(51)+1.,num=7,name='OCTOPUS',sp='Octopus vulgaris',credit='AgainErick · CC BY-SA 4.0',cy=.5)
SEA=('49C1D9','12558F')
def reef(c,t,cam=(0,0),gray=0.,dens=1):
    f=lambda h:mixc(h,'%02X%02X%02X'%((int(.3*int(h[:2],16)+.59*int(h[2:4],16)+.11*int(h[4:],16)),)*3),gray)
    sheets(c,cam,t,f(SEA[0]),f(SEA[1]));rays(c,t,500,.13);hill(c,cam,.3,900,f('1E78A6'),40,.4)
    for i,(x,y,h,s) in enumerate(((120,930,'FF8A6B',330),(1790,940,'F06AA0',360),(1500,900,'FFB84D',220),(420,900,'9C7BE0',230))):coral(c,x-cam[0]*.6,y,f(h),s,i+3,t)
    fan(c,1640-cam[0]*.6,960,f('B25FC9'),230,2);hill(c,cam,.8,985,f('E6CFA0'),16,1.2);[weed(c,x-cam[0]*.8,1030,f(('5FB56A','3F9A6E')[i%2]),210+40*(i%3),t,i*1.3,17) for i,x in enumerate((40,230,1340,1420,1880,300))];specks(c,cam,t,50)
RK='8A7F6A'
def rockocto(c,x,y,s,t,k,op,look=(0,0),h1='D9583E'):
    """k 0 = passes for a rock .. 1 = octopus"""
    h=mixc(RK,h1,k);octo(c,x,y,s,t,h=h,bump=.55*(1-k),op=op,look=look,spread=lerp(.72,1,k),wob=lerp(.1,1,k))
@shot(v(54)-.2)
def rock7(c,t,T):
    cam_(c,1.04+.05*t,960,660);reef(c,t);[rock(c,x,1010,h,s,q) for x,h,s,q in((640,'7B725F',150,3),(1290,'918670',170,8),(1130,'857B66',90,5))];a=v(55)+.35;rockocto(c,960,900,1.35,t,0 if T<a+.55 else pv(T,a+.55,.35),0 if T<a else min(1,(T-a)/.16),(0,0))
@shot(v(56)-.2)
def colours(c,t,T):
    reef(c,t,(60*t,0));H7=['D9583E','E9A23B','4FA58C','8E6BD0','F2E3C4'];n=t/.72;i=int(n);u=sm((n-i)/.35);octo(c,960,820,1.5,t,h=mixc(H7[(i-1)%5],H7[i%5],u),spots=dk(H7[i%5],.35),look=(.4*sin(t*1.3),0));fish(c,300+150*t,300+20*sin(t*2),2.2,'FFCD40',t,0);label(c,'LESS THAN 1 SECOND',960,130,T-wd(56,'less')+.1,78)
def sac(c,x,y,k,h,t,ph=0,R=86):
    r=lerp(16,R,k);n=12
    for j in range(n):a=j*2*pi/n+.2;p,q=A_(x+cos(a)*r*.92,y+sin(a)*r*.92),A_(x+cos(a)*R*1.72,y+sin(a)*R*1.72);c.drawPath(tube([p,(p+q)/2,q],[4+5*k,6+9*k,4]),pt('F2A7A0'));
    a=np.linspace(0,2*pi,n*2,endpoint=False)+.2;rr=r*(1+.10*k*np.cos(a*n-.2*n));fill(c,smooth(np.stack([x+np.cos(a)*rr,y+np.sin(a)*rr],1),90),h,r*.13,.16);c.drawPath(ell(x-r*.3,y-r*.34,r*.22,r*.13,-.6),pt('FFFFFF',.55))
@shot(v(57)-.2)
def skin(c,t,T):
    c.drawPaint(pt('F6D8CC'));z=sm((T-v(58)+.3)/1.2);g=np.random.default_rng(5);k0=.42+.10*sin(t*1.6);k=k0
    for a,b in((wd(59,'grows'),1.),(wd(60,'shrinks'),0.)):k=lerp(k,b,pv(T,a-.35,.5))
    if T>ve(60)+.05:k=.5+.5*sin((T-ve(60))*5)
    cam_(c,lerp(.8,1.75,z),960,560);H7=['D9583E','B5432F','E9A23B','8A3F2E']
    for r in range(-1,5):
        for q in range(-1,8):x=(q+.5*(r%2))*322-60;y=r*290-30;sac(c,x,y,min(1,max(0,k+.12*sin(q*2+r+t*2)*(1-abs(2*k-1)))),H7[(q*3+r)%4],t)
    c.resetMatrix();label(c,'ELASTIC BAG OF COLOUR',960,140,T-wd(57,'elastic') if T<v(58)-.2 else -1,76);label(c,'MUSCLES',1480,300,T-wd(58,'muscles')+.1,84);label(c,'PULL',420,300,T-v(59) if T<v(60)-.15 else -1,110,bg=YE);label(c,'RELAX',420,300,T-v(60),110,bg=CY);tag(c,'ILLUSTRATION')
@shot(v(61)-.2)
def pixels(c,t,T):
    c.drawPaint(pt('1B2A6B'));octo(c,470,860,1.25,t,h='D9583E',look=(.9,-.1));bx,by=470,480;c.drawCircle(bx,by,92,pt('FFD66B',.35+.15*sin(t*8)));fill(c,ell(bx,by,72,54),'FFD66B',8,.2);c.drawPath(poly(spline([(bx-50,by),(bx-24,by-20),(bx,by+6),(bx+24,by-20),(bx+50,by)],20),False),ln('C98B2E',7))
    for j in range(7):
        y=250+j*100;P=spline([(bx+60,by),(700,lerp(by,y,.6)),(900,y)],40);c.drawPath(poly(P,False),ln('FFD66B',6,.55));u=(t*1.5+j*.23)%1;p=P[int(u*39)];c.drawCircle(float(p[0]),float(p[1]),11,pt('FFFFFF'))
    rr=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(890,190,900,700),30,30);c.drawRRect(rr,pt('0E1740'));k=sm((T-wd(61,'pixels')+.7)/.8)
    for r in range(13):
        for q in range(17):
            x=930+q*51.5;y=232+r*51.5;a=(q-8)/8;b=(r-6)/5.;f=1 if a*a*1.5+b*b*2.2<.62 or (a<-.62 and abs(b)<abs(a+.52)*2.2) else 0;w=.5+.5*sin(q*.7-t*5+r*.4);s=lerp(.35+.65*w,(.95 if f else .32),k);c.drawCircle(x+16,y+16,23*s,pt(mixc('D9583E','FFCD40' if f else '3E63B8',k)))
    k>.6 and c.drawCircle(930+12*51.5+16,232+5*51.5+16,14,pt(NV));label(c,'LIKE PIXELS',1340,970,T-wd(61,'pixels'),80);tag(c,'ILLUSTRATION')
@shot(v(62)-.2)
def bumps(c,t,T):
    reef(c,t,(400,0));k=sm((T-wd(63,'push')+.1)/1.6);hh=mixc('D9583E','4C9A66',sm((T-wd(63,'suddenly'))/1.));octo(c,960,900,1.55,t,h=hh,bump=k,look=(.3*sin(t),0),wob=.6);[weed(c,x,1060,('4C9A66','5FB56A')[i%2],330+60*(i%3),t,i*1.4,24) for i,x in enumerate((520,610,1330,1420,1500,430))];label(c,'SMOOTH',430,240,T-v(62)-.3 if k<.2 else -1,90);label(c,'BUMPY',430,240,T-wd(63,'push')-.6,90,bg=YE)
@shot(v(64)-.2)
def blind(c,t,T):
    a=wd(65,'colour');g=sm((T-a+.1)/.8);q=pv(T,wd(66,'how')+.2,.8);h=mixc('D9583E','8A7F6A',.0);gr='7F7F7F'
    def pat(c):
        if q>0:
            P=[(-46,-280),(-30,-316),(6,-326),(40,-306),(44,-268),(20,-238),(4,-214),(2,-184),(2,-140)]
            for j,(x,y) in enumerate(P):e=back((q*1.6-j*.09)/.3);e>0 and c.drawCircle(x,y,15*e,pt('FFF3CF'))
    if g>=1:reef(c,t,(800,0),1.)
    else:
        reef(c,t,(800,0),0.)
        if g>0:c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,W*g,H));reef(c,t,(800,0),1.);c.restore()
    back_=pv(T,v(67)-.1,.8);
    if back_>0:c.save();c.clipRect(skia.Rect.MakeXYWH(W*(1-back_),0,W,H));reef(c,t,(800,0),0.);c.restore()
    hh=mixc('D9583E','7C7C7C',g*(1-back_));octo(c,960,880,1.6,t,h=hh,pat=pat,look=(.5*sin(t*.9),-.2),op=1-bl(t,2.2,5.9,9.2));label(c,'COLOUR BLIND?',960,120,T-a-.2 if T<v(67)-.1 else -1,88);label(c,'STILL A MYSTERY',960,120,T-wd(67,'nobody')+.1,88,bg=YE)
# ================================================================ 6 bar-tailed godwit
card(ve(67)+1.,num=6,name='BAR-TAILED GODWIT',sp='Limosa lapponica: this is B6 as a young bird',credit='Dan Ruthrauff / USGS · public domain',cy=0.,cx=.4)
AL=[(0,'8FB6D9'),(170,'B4C9DE'),(330,'E0D3CE'),(470,'F6D9B0'),(590,'FCE6C2')]
def mud(c,t,cam=0.,S=AL,sea='7FB0C9',gy=760):
    sky(c,S);clouds(c,t,10,140,cam=cam)
    for h,y,a,p,f in(('A9B8D0',600,90,1.2,.0032),('8FA3BF',650,60,.3,.004)):
        x=np.arange(-40,W+81,14.);Y=y-np.abs(a*np.sin((x+cam*.1)*f+p))-22*np.abs(np.sin((x+cam*.1)*.013));c.drawPath(poly(np.concatenate([np.stack([x,Y],1),[[W+80,H],[-40,H]]])),pt(h))
    rect(c,-20,660,W+40,500,sea);[c.drawPath(tube([[(i*310+t*24)%2200-200,680+i*7],[(i*310+t*24)%2200-60,682+i*7]],[1,3]),pt('FFFFFF',.6)) for i in range(9)]
    x=np.arange(-40,W+81,24.);c.drawPath(poly(np.concatenate([np.stack([x,gy+16*np.sin((x+cam)*.004)],1),[[W+80,H+200],[-40,H+200]]])),pt('A78D70'));[c.drawPath(ell((i*410-cam)%2500-200,gy+70+(i*67)%210,150-10*(i%4),14+4*(i%3)),pt('C4DCE4',.85)) for i in range(8)];[c.drawPath(tube([[(i*233-cam)%2400-150,gy+30+(i*41)%230],[(i*233-cam)%2400-144,gy+8+(i*41)%230]],[4,2]),pt('6E8A58')) for i in range(18)]
@shot(v(70)-.2)
def plain(c,t,T):
    mud(c,t,t*24);[godwit(c,x-24*t*.9,900,.55,t+i,fx=(-1)**i,peck=.5+.5*sin(t*4+i*2),w=0) for i,x in enumerate((260,1720,1500))];p=.5+.5*sin(t*4.2-1.2);godwit(c,860+30*t,970,1.55,t,peck=p if t<4.6 else 0,w=t*.45,op=1-bl(t,2.1,5));k=T-wd(71,'known')+.1
    if k>0:x=860+30*t;label(c,'B6',x+190,330,k,110,bg=YE)
    label(c,'ALASKA, OCTOBER 2022',500,150,T-wd(71,'October'),70)
@shot(wd(71,'left')-.1)
def leave(c,t,T):
    cam=t*330;mud(c,t,cam,gy=lerp(800,1500,sm(t/3.6)));flyer(c,lerp(420,1000,sm(t/3)),lerp(640,470,sm(t/2.5)),1.5,t,r=lerp(-.22,-.04,sm(t/2.5)));label(c,'TRACKER',lerp(420,1000,sm(t/3))-40,760,T-wd(71,'tracker'),70,tail=(-10,-300+30*sin(t)))
def ocean(c,t,k,storm=0.,cam=0.):
    """k 0 day .. 1 night"""
    D=[(0,'5FB4E6'),(200,'8CCBEE'),(400,'BEE4F2')];N=[(0,'0D1440'),(200,'1A2560'),(400,'2E3F86')];S=[(0,'4A5A73'),(200,'64758C'),(400,'8494A6')];sky(c,[(p[0],mixc(mixc(p[1],q[1],k),r[1],storm)) for p,q,r in zip(D,N,S)])
    if k>.4:c.saveLayerAlpha(None,int(255*min(1,(k-.4)*2)*(1-storm)));stars(c,t,120);c.drawCircle(1500,240,80,pt('FFF1C4'));c.restore()
    if k<.5:c.drawCircle(1480,230,80,pt('FFE58A',(1-storm)*(1-2*k)))
    clouds(c,t,90,120,mixc(mixc('FFFFFF','6A79B0',k),'5A6A80',storm),.95,6,s0=170)
    for i in range(5):x=np.arange(-40,W+81,24.);y=800+i*62+(14+16*storm)*np.sin(x*.006+cam*.01*(1+i*.3)+i*2+t*1.4)+8*np.sin(x*.017+cam*.02+i);c.drawPath(poly(np.concatenate([np.stack([x,y],1),[[W+80,H+200],[-40,H+200]]])),pt(mixc(mixc('3F9FD0','1C5F9A',i/4),mixc('16285E','0C1740',i/4),max(k,.55*storm))))
@shot(v(72)-.2)
def days(c,t,T):
    n=1+2*(T>v(73)-.1)+4*(T>v(74)-.1);k=.5-.5*cos(t*2*pi/1.33);ocean(c,t,k,0,t*400);flyer(c,900+20*sin(t),430,1.6,t);q=[v(72)-.2,v(73)-.1,v(74)-.1][(n>1)+(n>3)];label(c,f'DAY {n}',330,180,T-q+.02,120,bg=YE)
@shot(v(75)-.2)
def nostop(c,t,T):
    st=sm(t/.7);ocean(c,t,.35,st,t*500);flyer(c,900+30*sin(t*1.3),450+34*sin(t*2.1),1.6,t,r=.08*sin(t*2.1),f=8.5);s1.rain(c,t,.9*st);label(c,'NO LANDING RECORDED',960,170,T-wd(75,"didn't")+.1,84);T>v(75)+1.2 and T<v(75)+1.32 and c.drawPaint(pt('FFFFFF',.5))
PATH=np.array([[-162,58],[-168,40],[-172,20],[-176,0],[178,-20],[162,-36],[148,-41]],float);PATH[:,0]=np.where(PATH[:,0]<0,PATH[:,0]+360,PATH[:,0])
def proj(lo,la):lo=np.where(np.asarray(lo,float)<20,np.asarray(lo,float)+360,lo);return 960+(lo-186)*8.6,520-(np.asarray(la,float)-8)*7.8
@shot(v(76)-.2)
def atlas(c,t,T):
    c.drawPaint(pt('8FD0EA'));z=1;pass
    for i in range(-8,30):x=960+(i*15-120)*8.6;rect(c,x,-200,2,1500,'FFFFFF',.35)
    for i in range(-5,6):rect(c,-800,560-(i*15-8)*7.8,3600,2,'FFFFFF',.35)
    for L in LAND:
        p=spline(L,120,True)
        for o in(0,360):
            x=960+(p[:,0]+o-186)*8.6;y=520-(p[:,1]-8)*7.8;q=poly(np.stack([x,y],1));fill(c,q,'F2DFA8',7,.16)
    AU=[(114,-22),(122,-18),(130,-12),(136,-12),(141,-17),(142,-11),(146,-19),(153,-26),(150,-37),(143,-38),(136,-34),(129,-32),(116,-35)];TA=[(144.8,-40.8),(148.3,-40.9),(148,-43),(146.5,-43.6),(145.4,-42.5)];NZ=[(173,-35),(178,-38),(175,-41),(171,-44),(167,-46),(171,-42),(174,-39)]
    for A in(AU,TA,NZ):x,y=proj([a for a,_ in A],[b for _,b in A]);fill(c,smooth(np.stack([x,y],1),60),'F2DFA8' if A is not TA else 'FFCD40',6,.16)
    x,y=proj(PATH[:,0],PATH[:,1]);P=spline(np.stack([x,y],1),200);k=sm((t-.2)/(wd(76,'landed')-v(76)+.4));m=max(2,int(200*k));c.drawPath(poly(P[:m],False),ln('FFFFFF',16));c.drawPath(poly(P[:m],False),ln('E0453A',8));e=P[m-1];d=P[min(199,m)]-P[max(0,m-6)];c.drawCircle(*map(float,P[0]),15,pt(NV))
    if k<1:flyer(c,float(e[0]),float(e[1]-20),.62,t,fx=-1,r=-math.atan2(d[1],-d[0]),tag=False)
    else:c.drawCircle(*map(float,P[-1]),20,pt('E0453A'));c.drawCircle(*map(float,P[-1]),20+60*((t*.9)%1),ln('E0453A',5,1-((t*.9)%1)))
    c.resetMatrix();label(c,'ALASKA',1330,150,t-.1,64);label(c,'TASMANIA',300,960,T-wd(76,'Tasmania')+.1,70,bg=YE);label(c,f'DAY {max(1,round(11*k))}',330,170,t-.05,110,bg=YE);label(c,'ABOUT 13,560 KM',1450,820,T-wd(77,'thirteen')+.1,92)
def gauge(c,x,y,k,t):
    fill(c,smooth([(x-190,y+60),(x-190,y-80),(x-90,y-180),(x+90,y-180),(x+190,y-80),(x+190,y+60)],70),NV,8,.2);c.drawPath(poly(np.stack([x+np.cos(np.linspace(pi,2*pi,40))*140,y+30+np.sin(np.linspace(pi,2*pi,40))*140],1),False),ln('4E5E9A',22));c.drawPath(poly(np.stack([x+np.cos(np.linspace(pi,pi+pi*max(.02,k),40))*140,y+30+np.sin(np.linspace(pi,pi+pi*max(.02,k),40))*140],1),False),ln(YE,22));a=pi+pi*k+.01*sin(t*20);c.drawPath(tube([[x,y+30],[x+cos(a)*110,y+30+sin(a)*110]],[9,4]),pt('FFFFFF'));text(c,'FAT',x,y+10-0,0.1,YE)
@shot(v(78)-.2)
def eat(c,t,T):
    mud(c,t,200);f=sm((T-v(79))/3.8);p=.5+.5*sin(t*6.5) if T>v(79)-.1 and T<v(80)+1.6 else 0;godwit(c,660,980,1.75,t,peck=p,w=0,fat=f*1.25,op=1-bl(t,.6,4.6));question(c,1190,330,260,(T-v(78))/.3 if T<v(79) else -1)
    if T>v(79)-.1:gauge(c,1560,520,.5*f,t);text(c,'FUEL',1560,650,70,NV);label(c,'ABOUT HALF: FAT',1500,800,T-wd(80,'about half')+.1,76,bg=YE)
@shot(v(81)-.2)
def rebuild(c,t,T):
    grad(c,'E8E2F2','FBF7FF');k=sm((T-wd(82,'shrink'))/1.8);f=(lambda c:None)
    def see(c):
        c.drawPath(smooth([(110,-190),(40,-240),(-60,-226),(-150,-196),(-60,-90),(60,-100)],60),pt('FFD98A'));s=lerp(1,.45,k);c.save();c.translate(30,-170);c.scale(s,s);fill(c,smooth([(-34,-30),(14,-36),(40,-4),(20,34),(-24,30),(-44,0)],50),'E77C8A',7,.2);c.restore();c.save();c.translate(-60,-168);c.scale(s,s);u=np.linspace(0,1,40);c.drawPath(tube(np.stack([-54+108*u,24*np.sin(u*16)],1),11),pt('C95F78'));c.restore()
    cam_(c,1.0,960,560);godwit(c,900,1345,3.3,t,fat=1.1,see=see,op=1-bl(t,2,4.4));label(c,'FAT = FUEL',430,300,T-wd(81,'fuel')+.1,84,bg=YE,tail=(330,315));label(c,'STOMACH AND GUT SHRINK',1330,930,T-wd(82,'shrink')+.05,70,tail=(-390,-165));tag(c,'ILLUSTRATION')
@shot(v(83)-.2)
def plane(c,t,T):
    c.drawPaint(pt('1E4FA3'));[rect(c,i*80,0,2,H,'FFFFFF',.13) for i in range(25)];[rect(c,0,i*80,W,2,'FFFFFF',.13) for i in range(14)];k=pv(T,wd(83,'long-distance')-.5,.9);x,y=930,560
    c.save();c.translate(x,y);c.scale(2.5,2.5);dr=sm(t/1.3)
    for P in([(-250,10),(-190,-26),(80,-34),(170,-22),(212,0),(170,22),(80,34),(-190,24)],[(60,-20),(-40,-190),(-92,-190),(-50,-20)],[(-190,-20),(-236,-96),(-262,-96),(-240,-6)]):p=smooth(P,60);c.drawPath(p,ln('FFFFFF',3,.35+.65*k))
    [c.drawCircle(-150+34*i,-6,5,ln('FFFFFF',2,.8*k)) for i in range(8)];c.restore();c.saveLayerAlpha(None,int(255*(1-.55*k)));flyer(c,x-20,y,2.7,t,f=5.5);c.restore()
    c.drawPath(tube([[330,900],[330+1200*dr,900]],3),pt('FFFFFF'));[c.drawPath(tube([[q,880],[q,920]],3),pt('FFFFFF')) for q in(330,330+1200*dr)];text(c,'ALASKA  TO  TASMANIA',930,965,54,'FFFFFF',dr)
@shot(v(84)-.2)
def asleep(c,t,T):
    ocean(c,t,1,0,t*300);b=1-pv(T,wd(84,'sleeps')-.2,.5)*(1-pv(T,ve(84)-.2,.3));flyer(c,900,520+20*sin(t),2.0,t,f=6)
    if b<.5:c.drawRect(skia.Rect.MakeXYWH(0,0,1,1),pt('FFFFFF'))
    for i in range(3):
        u=(t*.45+i/3)%1;T>wd(84,'sleeps') and text(c,'Z',1290+90*u+20*sin(u*9),420-230*u,60+60*u,'BFD0FF',(1-u))
    question(c,1700,600,280,(T-wd(84,'if it')+.1)/.35);label(c,'STILL A MYSTERY',960,960,T-wd(84,'mystery')+.35,84)
