from base import *
from a1 import forest,mini,doors,capsule,dish,earth,hopper,question
from a3 import sand5,labroom
from kit import P,person
import man,an
tardi=alive_(an.tardi,.018,3.)
# ================================================================ 2 immortal jellyfish
card(ve(133)+1.,num=2,name='IMMORTAL JELLYFISH',sp='Turritopsis dohrnii',credit='Karen J. Osborn, Smithsonian · CC0',cy=.5)
DEEP=('2C7FC4','0C2A66')
def deep(c,t,cam=(0,0),k=0.):sheets(c,cam,t,mixc(DEEP[0],'1A3A78',k),mixc(DEEP[1],'06143A',k));rays(c,t,400,.12*(1-k));specks(c,cam,t,60)
@shot(v(135)-.2)
def small2(c,t,T):
    deep(c,t,(40*t,0));k=sm((t-.2)/.9);y=lerp(1250,560,k);limb(c,[(1980,y+520),(1650,y+260),(1290,y+66),(1130,y+22)],[190,150,98,78],'E9A57C',20,40);fill(c,smooth([(1090,y-24),(1130,y-58),(1230,y-26),(1252,y+20),(1190,y+22),(1100,y+10)],50),'F9D3BC',7,.12);jelly(c,850+16*sin(t*1.4),lerp(300,470,k)+14*sin(t*2),.50,t);[c.drawPath(tube([[790,y0+0],[910,y0]],3),pt('FFFFFF',.0)) for y0 in(0,)];label(c,'SMALLER THAN YOUR FINGERNAIL',720,190,T-wd(135,'smaller')-.3 if T<wd(135,'called') else -1,68);label(c,'TURRITOPSIS DOHRNII',720,190,T-wd(135,'called')-.05,82)
@shot(v(136)-.2)
def glory(c,t,T):
    deep(c,t,(200,30*t),.35)
    for i in range(12):a=i*pi/6+t*.12;c.drawPath(poly([(960,480),(960+cos(a)*1500,480+sin(a)*1500),(960+cos(a+.2)*1500,480+sin(a+.2)*1500)]),pt('BFE9FF',.07))
    jelly(c,960,400+16*sin(t*1.6),1.75,t,L=230);ntext(c,'"IMMORTAL"',960,985,150,CY,back((T-wd(136,'immortal'))/.4))
RD=[(150,820),(520,760),(900,560),(1280,640),(1560,820),(1790,860)]
@shot(v(137)-.2)
def road(c,t,T):
    deep(c,t,(600+30*t,0));[fish(c,-200+190*t-120*i,300+60*(i%3)+12*sin(t*2+i),1.5,('F2A65A','5FC2B8','F06AA0')[i%3],t+i,i) for i in range(4)];hill(c,(0,0),1,985,'16407E',18,1.);S=spline(RD,120);k=sm((T-v(137))/(v(138)+1.9-v(137)));m=max(2,int(119*k));c.drawPath(poly(S,False),ln('FFFFFF',10,.25));c.drawPath(poly(S[:m],False),ln(YE,14))
    a=T-wd(137,'small')+.4;polyp(c,330,820,1.0,t,min(1.,a/1.) if a>0 else 0);b=T-v(138)
    if b>0:e=sm(b/.8);jelly(c,930,lerp(560,360,e),lerp(.3,1.15,e),t)
    y_=T-wd(138,'has young')
    if y_>0:[jelly(c,1190+90*i+10*sin(t+i),420+60*(i%2)-20*y_,.34*back((y_-.1*i)/.4),t+i) for i in range(4)]
    d=T-wd(138,'dies')
    if d>-.3:c.saveLayerAlpha(None,int(255*max(.0,1-.75*sm((d-.3)/1.))));jelly(c,1640,660+90*sm((d+.3)/1.),.85*back((d+.3)/.3),t*.4,old=1,r=.5*sm((d+.3)/.9));c.restore()
    label(c,'POLYP',330,930,a,66);label(c,'ADULT',930,790,b-.3,66);label(c,'THE END',1640,930,d,66)
@shot(v(139)-.2)
def exit_(c,t,T):
    deep(c,t,(900,0),.4);k=sm((T-wd(139,'emergency')+.3)/.5);x=1330;rect(c,x-190,262,380,678,'2FBF71');c.drawPath(skia.Path().addRect(skia.Rect.MakeXYWH(x-150,300,300,640)),pt('E9FFF0'));w=lerp(300,40,k);c.save();c.clipPath(skia.Path().addRect(skia.Rect.MakeXYWH(x-150,300,300,640)));rect(c,x-150,280,w,700,'1E8F54');c.drawCircle(x-150+w-26,640,13,pt(YE));c.restore()
    r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-210,120,420,120),20,20);c.drawRRect(r,pt('1E8F54',.6+.4*abs(sin(t*5))));text(c,'EXIT',x,216,104,'FFFFFF');u=sm((T-wd(139,'emergency'))/1.2);jelly(c,lerp(480,1130,u),560+18*sin(t*2),1.35*(1-.2*u),t,r=.35*u);label(c,'EMERGENCY EXIT',560,980,T-wd(139,'emergency'),80,bg=YE)
@shot(v(140)-.2)
def reverse(c,t,T):
    cam=(0,150*sm((t-1.)/3));deep(c,t,(25*t,cam[1]),.25);[bubble(c,300+430*i+14*sin(t*2+i),1000-((t*110+i*260)%1050),8+4*i,.7) for i in range(4)];y0=985;hill(c,(0,0),1,y0,'16407E',18,.6);a,b,g=wd(140,'it sinks'),wd(140,'shrinks'),wd(142,'grows');y=lerp(330,850,sm((T-a+.2)/2.2));k=sm((T-b+.2)/1.);old=1-.0*k;x=720;p=(T-g+.6)/1.5
    for s_,n,q in(('HURT',0,'hurt'),('STARVING',1,'starving'),('OLD',2,'or old')):label(c,s_,310+0*n,200+110*n,T-wd(140,q)-.02 if T<b-.1 else -1,66)
    if p<1:jelly(c,x,y+10*sin(t*2)*(1-k),1.35*(1-sm(p*1.3)),t,old=1-k*.6,ball=k,r=.12*sin(t*1.5)*(1-k)+.05*sin(t*3)*k)
    if p>0:polyp(c,x,y0-20,1.75,t,p,n=3)
    z=back((T-v(141)+.1)/.4)*(1-sm((T-g+.2)/.3)*0)
    if z>0:
        c.drawPath(tube([[x+60,850],[1120,560]],[3,6]),pt('FFFFFF',.8))
        def L(c):
            c.drawPaint(pt('3A2F5C'))
            for i in range(9):
                q=sm((T-wd(141,'change')-.12*i+.1)/.5);X=1330+(i%3-1)*165+(80 if i//3==1 else 0)*0;Y=400+(i//3)*150;h=mixc('6FC6E8','FFB08A',q);sq=.0;cellb(c,X+(82 if i//3==1 and i<6 else 0)*0,Y,74*(1-.25*sin(pi*q)),h,t,i,'2A3A80' if q<.5 else 'B0503A')
        lens(c,1330,520,290,L,z);label(c,'NEW JOBS',1330,890,T-wd(141,'change'),74,bg=YE)
@shot(v(143)-.2)
def cater(c,t,T):
    grad(c,'BFE6F2','F1F9E2');c.drawPath(tube(spline([(-40,760),(600,700),(1300,730),(1980,660)],40),[30]*40),pt('8A6B4C'));[leaf(c,x,y,3.2,a,'7DB86A') for x,y,a in((260,640,-.5),(1650,600,.4),(1500,770,.7))];k=sm((T-wd(143,'turning'))/1.5);x,y=940,600
    if k<1:
        f=(1-k);w=abs(cos(t*7))*.8+.2 if k<.05 else (1-k)
        for sd in(-1,1):
            c.save();c.translate(x,y-20);c.scale(sd*w,f**.7);fill(c,smooth([(10,-10),(120,-250),(290,-270),(330,-120),(200,-10)],60),'F28A3C',12,.2);fill(c,smooth([(10,0),(190,10),(240,140),(130,200),(30,90)],60),'FFB84D',9,.2);[c.drawCircle(q[0],q[1],q[2],pt('FFF3CF')) for q in((270,-210,20),(290,-140,15),(180,130,17))];c.drawPath(smooth([(10,-10),(120,-250),(290,-270),(330,-120),(200,-10)],60),ln('3A2A3E',9));c.restore()
    L=lerp(.25,1,k);Q=[(x-240*L+80*L*i,y+70-(44*k*max(0,sin(t*4-i*.9)))-(1-k)*(i*22-50)) for i in range(7)]
    for i,q in enumerate(Q):
        rr=lerp(20,46,k);k>.3 and [c.drawPath(tube([(q[0]+d,q[1]+rr*.7),(q[0]+d,q[1]+rr*1.3)],[7,5]),pt('3A2A3E')) for d in(-13,13)];fill(c,ell(q[0],q[1],rr),mixc('3A2A3E','9BCB4E' if i%2 else '86B93E',k),rr*.16,.2)
    q=Q[-1];eye(c,q[0]+16,q[1]-10,12);[c.drawPath(tube(spline([(q[0]+6,q[1]-34),(q[0]+14+18*d,q[1]-84),(q[0]+30+30*d,q[1]-100)],8),[4]*8),pt('3A2A3E')) for d in(0,1)];label(c,'BUTTERFLY',430,230,t-.15 if k<.3 else -1,84);label(c,'CATERPILLAR',430,230,T-wd(143,'back into')-.3,84,bg=YE)
@shot(v(144)-.2)
def loop(c,t,T):
    labroom(c,t);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(420,240,1080,610),26,26),pt('BFE9F5'));c.save();c.clipRect(skia.Rect.MakeXYWH(420,300,1080,550));sheets(c,(0,0),t,'5FB4DC','2A6FA8');c.restore();u=t*.42;cx,cy=960,590
    for i in range(3):
        a0=i*2*pi/3-pi/2+.42;a=np.linspace(a0,a0+1.2,20);c.drawPath(poly(np.stack([cx+np.cos(a)*330,cy+np.sin(a)*195],1),False),ln(YE,14));e=A_(cx+cos(a[-1])*330,cy+sin(a[-1])*195);d=nz(A_(-sin(a[-1])*330,cos(a[-1])*195));n=A_(-d[1],d[0]);c.drawPath(poly([e+d*34,e+n*26,e-n*26]),pt(YE))
    hi=int(u*3)%3;S=[1+.18*(hi==i)*abs(sin(t*6)) for i in range(3)];jelly(c,cx,cy-190,.58*S[0],t,L=170);jelly(c,cx+330,cy+110,.8*S[1],t,ball=1);polyp(c,cx-320,cy+185,.75*S[2],t,1);text(c,'?' if T>wd(144,'how often')-.1 else f'{1+int(t*1.6)}×',cx,cy+60,190,'FFFFFF');c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(420,240,1080,610),26,26),ln('6E93A8',11));label(c,'NO LIMIT SEEN SO FAR',900,955,T-wd(144,'no limit')-.1,80)
def bigfish(c,x,y,s,t,m,h='4F6FA8',fx=-1):
    """hungry fish; m opens the mouth"""
    at(c,x,y,s,fx);w=.12*sin(t*5);c.save();c.translate(-300,0);c.rotate(math.degrees(w));fill(c,smooth([(20,0),(-110,-70),(-190,-170),(-160,0),(-190,170),(-110,70)],50),dk(h,.12),10,.2);c.restore();c.drawPath(smooth([(60,-150),(-60,-270),(-180,-200),(-170,-90)],40),pt(dk(h,.14)));J=110*m
    B=smooth([(-320,0),(-200,-120),(20,-180),(210,-130-J*.25),(300,-26-J*.7),(150,0),(290,40+J*.75),(190,130+J*.35),(20,170),(-200,110)],110);c.drawPath(smooth([(140,-10),(290,-20-J*.6),(290,36+J*.6)],30),pt('7C2F45'));fill(c,B,h,18,.2,extra=lambda c:c.drawPath(smooth([(-330,40),(0,70),(300,60),(200,260),(-200,240)],40),pt(lt(h,.4))));c.drawPath(smooth([(-20,40),(-120,90+20*sin(t*4)),(-130,140+20*sin(t*4)),(10,96)],30),pt(dk(h,.2)));eye(c,150,-84,32,1,(.7,.2),'2A1840');c.restore()
@shot(v(145)-.2)
def proud(c,t,T):
    deep(c,t,(1300+40*t,0));k=sm((T-v(146)+.3)/2.6);bigfish(c,lerp(2500,1500,k),560+20*sin(t),1.25,t,.12);x,y=720,500+16*sin(t*2);jelly(c,x,y,1.4,t);c.save();c.translate(x,y-196);c.rotate(3*sin(t*2));fill(c,smooth([(-62,14),(-72,-44),(-34,-14),(0,-62),(34,-14),(72,-44),(62,14)],0 or 60),YE,6,.2);c.restore();label(c,'NOT INVINCIBLE',760,170,T-wd(145,'invincible'),84);j=T-v(146)-.6
    for i in range(3):j>0 and fish(c,-80+240*j-90*i,850+50*i,1.8,('F2A65A','5FC2B8','F06AA0')[i],t,i)
@shot(v(147)-.2)
def lunch(c,t,T):
    deep(c,t,(1700,0));a=wd(148,'lunch');k=sm((T-v(148)+.4)/(a-v(148)+.2));jelly(c,760,520+12*sin(t*2),1.3,t);bigfish(c,lerp(1700,1240,k),560,1.6,t,.1+.95*sm((T-v(148)-.3)/.8));label(c,'OLD AGE',430,200,T-wd(147,'old age') if T<v(148)-.1 else -1,84);T<v(148)-.1 and check(c,740,196,40,(T-wd(147,'old age')-.25)/.35);label(c,'LUNCH',430,200,T-a+.15,100,bg=YE)
    b=(T-a-.12)/.16;b>0 and c.drawPaint(pt('060E24',min(1,b)));b>1 and label(c,'LUNCH',960,540,T-a-.3,150,bg=YE)
# ================================================================ 1 tardigrade
SH.append((ve(148)+1.,lambda D:Card2(D,1,'NUMBER ONE','WHO COULD IT BE?','',photo=False),'card_teaser'))
@shot(v(150)-.2)
def past(c,t,T):
    s=getattr(past,'m',None)
    if s is None:past.m=s=person(260,{},1.75,w=(0,1250,-.6,3.6),D=4,g=lambda x:1010.)
    grad(c,'A9D3E8','E6F2EE');rect(c,-20,240,W+40,640,'B9A58C')
    for r in range(8):
        for q in range(-1,9):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(q*250+(125 if r%2 else 0),250+r*80,240,70),9,9),pt(('C4B198','B39E84','BDA98F')[(q*5+r*3)%3]))
    rect(c,-40,205,W+80,46,'9C8870');g=np.random.default_rng(3)
    for i in range(60):x=g.uniform(-20,1940);y=205-g.uniform(0,20);c.drawPath(ell(x,y+8,g.uniform(26,60),g.uniform(16,34)),pt(('6FA64E','86BC5C','5C9142')[i%3]))
    for i in range(26):x=1250+g.normal(0,130);y=430+g.normal(0,60);c.drawPath(ell(x,y,g.uniform(26,56),g.uniform(18,34)),pt(('6FA64E','86BC5C','5C9142')[i%3]))
    rect(c,-20,880,W+40,300,'8E8FA0');rect(c,-20,880,W+40,14,'B4B5C4');f=s.F[min(int(t*24),len(s.F)-1)];sh(c,s.wx(f['X']),1018,120);man.draw(c,f,s)
    k=T-wd(150,'today')+.2
    if k>0:c.drawCircle(1250,430,170+10*sin(t*6),ln('FF5B4D',11,min(1,k*4)));question(c,1500,440,220,k/.35)
def mossw(c,t,wet=1.,cam=0.):
    grad(c,mixc('E6D3A8','A8DCC8',wet),mixc('CDB07C','4F9A78',wet))
    for L,(h,n,w) in enumerate((('8CC58C',9,46),('5FA763',8,70),('3F8850',6,110))):
        for i in range(n):x=(i*W/(n-1.)*1.15-140-cam*(.2+.25*L));hh=mixc('B8995E',h,wet*.8+.2);P=spline([(x,1140),(x+30*sin(i*2+t*.4),700),(x+90*sin(i*3+L)+20*sin(t*.7+i),180+160*L+60*(i%3))],22);limb(c,P,np.linspace(w,w*.35,22),hh,w*.2,30);[c.drawPath(ell(float(P[j][0]+sd*w*1.0),float(P[j][1]),w*.95,w*.34,-sd*.6),pt(dk(hh,.06) if sd>0 else lt(hh,.07))) for j in range(4,22,4) for sd in(-1,1)]
    if wet>0:[bubble(c,(i*397-cam*.6)%2100-80,140+(i*211)%800+14*sin(t+i),16+9*(i%4),wet*.8) for i in range(12)]
@shot(v(151)-.2)
def stroll(c,t,T):
    cam=60*t;mossw(c,t,1,cam);x=lerp(420,1010,sm(t/5.5));c.drawPath(tube(spline([(-60,930),(700,900),(1300,935),(2000,890)],30),[56]*30),pt('4C9358'));c.drawPath(tube(spline([(-60,915),(700,885),(1300,920),(2000,875)],30),[26]*30),pt('6CB673'));tardi(c,x,884,2.15,t,w=(x-420+cam)/480);a=wd(151,'eight')
    T<wd(151,'smaller')-.25 and label(c,'8 LEGS',400,250,T-a+.15,110,bg=YE);label(c,'SMALLER THAN 1 MM',470,250,T-wd(151,'smaller')+.2,84)
card(v(152)-.2,num=1,name='TARDIGRADE',sp='Milnesium tardigradum',credit='Schokraie et al. 2012 · CC BY',cy=.5)
@shot(v(153)-.2)
def dryup(c,t,T):
    w=1-sm((T-wd(153,'dries')+.4)/1.8);mossw(c,t,w,300);c.drawPath(tube([[-60,960],[2000,950]],[84,84]),pt(mixc('C9A86A','4C9358',w)))
    if w<.6:
        g=np.random.default_rng(5)
        for i in range(9):s1_=g.uniform(0,W);k=min(1,(1-w)*1.2);c.drawPath(poly([(s1_,890),(s1_+20,925),(s1_-6,965),(s1_+24,1010)],False),ln('8F7238',6*k))
    w>.02 and c.drawPath(smooth([(960-620*w,890),(960-460*w,890-560*w),(960,890-700*w),(960+460*w,890-560*w),(960+620*w,890)],70),pt('BFEFFF',.35*w));k=sm((T-wd(153,'pulls')+.1)/3.6);tardi(c,960,885,2.3,t if k<1 else 0,curl=k,wake=0);[steam(c,960,820,t,6,360,520,.35*hump((T-wd(153,'loses')+.6)/2.4),.7)];p=back((T-wd(154,'pause')+.15)/.35)
    if p>0:c.save();c.translate(960,420);c.scale(p,p);c.drawCircle(0,0,140,pt(NV,.85));[c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(q,-66,36,132),9,9),pt(YE)) for q in(-52,16)];c.restore()
    label(c,'ALMOST NO WATER LEFT',960,170,T-wd(153,'almost')+.1 if T<v(154)-.2 else -1,76);label(c,'A TINY BARREL',960,170,T-wd(153,'tiny') if False else -1,76)
def mosspiece(c,x,y,s,ice,t):
    at(c,x,y,s);g=np.random.default_rng(8);fill(c,smooth([(-300,30),(-200,-50),(0,-80),(210,-46),(300,30),(180,80),(-180,80)],70),mixc('8A6B4C','8FA4BE',ice*.6),12,.2)
    for i in range(70):u=g.uniform(-1,1);X=u*270;Y=-50*(1-u*u)-8+g.uniform(-8,40);h_=mixc(('6FA64E','86BC5C','5C9142')[i%3],'CFE4F0',ice*.65);c.drawPath(tube([[X,Y],[X+g.uniform(-14,14),Y-g.uniform(24,60)]],[9,5]),pt(h_))
    c.restore()
@shot(v(155)-.2)
def freezer(c,t,T):
    a=wd(156,'thirty');n=30.5*sm((T-wd(156,'had been')+.1)/2.6);grad(c,'6E8CB8','B9CDE6');x,y=720,560
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-430,y-450,860,1000),40,40),pt('E9F1F8'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-370,y-390,740,800),26,26),pt('9DBBDD'));[rect(c,x-370,yy,740,16,'DCE9F5') for yy in(y+30,y-190)];mosspiece(c,x,y-40+0,1.0,1,t);g=np.random.default_rng(4);[ice6s(c,g.uniform(x-350,x+350),g.uniform(y-370,y+390),g.uniform(12,28),i) for i in range(18)];snowm(c,x,y,t)
    text(c,'−20 °C',x,y+290,120,'FFFFFF')
    if T>wd(156,'had been')-.3:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1270,330,470,420),30,30),pt(NV));text(c,f'{n:.1f}' if T>wd(156,'thirty')+1.2 or n>=30.4 else f'{int(n)}',1505,590,240,YE);text(c,'YEARS',1505,700,90,'FFFFFF');
    label(c,'A PIECE OF MOSS',720,930+80,T-wd(156,'piece'),64);label(c,'ANTARCTIC SPECIES',1505,850,T-wd(156,'piece')-.5,54);label(c,'Acutuncus antarcticus',1505,935,T-wd(156,'piece')-.6,48)
def ice6s(c,x,y,r,i):[c.drawPath(tube([[x-cos(q)*r,y-sin(q)*r],[x+cos(q)*r,y+sin(q)*r]],2.6),pt('FFFFFF',.8)) for q in(i,i+pi/3,i+2*pi/3)]
def snowm(c,x,y,t):
    g=np.random.default_rng(6)
    for i in range(26):px=x-350+(g.uniform(0,700)+20*sin(t+i));py=y-380+(g.uniform(0,780)+t*40)%780;c.drawCircle(px,py,4,pt('FFFFFF',.8))
@shot(v(157)-.2)
def thaw(c,t,T):
    a,b=wd(157,'added'),wd(157,'and two');grad(c,'DDEBE4','F6F9EC');ic=1-sm((T-v(157))/1.);z=sm((T-a-.1)/.9);cam_(c,1+.0*z,960,560,960,560);c.drawPath(ell(960,890,900,170),pt('CFE3EA'));mosspiece(c,960,840,2.7,ic,t);k=1-sm((T-b+.5)/1.3)
    for i,(x,f,q) in enumerate(((690,1,0.),(1250,-1,.25))):kk=1-sm((T-b+.5-q)/1.2);tardi(c,x,740,1.15,t if kk<1 else 0,fx=f,curl=kk,wake=1 if 0<kk<1 else 0,w=max(0,T-ve(157)-.2+.4)*.25)
    for i in range(3):
        u=(T-a+.45-.16*i)/.45
        if 0<u<1:drop(c,(690,1250,960)[i],-60+720*u*u,30)
        spark(c,(690,1250,960)[i],660,T-a-.0-.16*i,'9FDCFF',R=170,seed=i)
    label(c,'THAWED',400,210,T-v(157)-.1,84);label(c,'+ WATER',400,340,T-a,84,bg=CY);label(c,'Acutuncus antarcticus',1560,1000,t,48);label(c,'TWO WOKE UP',960,210,T-wd(157,'woke')+.1,96,bg=YE)
@shot(v(158)-.2)
def rocket(c,t,T):
    k=sm((t-1.)/4.6)**1.2;h=k*2600;S=lambda a,b:mixc(a,b,min(1,k*1.5));grad(c,S('6FB4E6','0B1236'),S('E6F2F6','243274'));k>.4 and stars(c,t);clouds(c,t,14,200+h*.35,a=1-min(1,k*1.2)) if h*.35<900 else None
    rect(c,-20,900+h,W+40,300,'8A9A6B');rect(c,1120,420+h,60,500,'8A93AD');[rect(c,1080,470+h+i*90,140,14,'6E7894') for i in range(5)]
    x=960+(5*sin(t*60) if t>.7 else 0);y=640-40*k
    if t>.6:
        for i in range(16):u=(t*2.2+i/16)%1;c.drawCircle(x+(40+150*u)*sin(i*2.4)*u,y+270+u*430,34+80*u*(1.4 if k<.05 else 1),pt('FFFFFF' if i%3 else 'E3E8F2',.8*(1-u)))
        c.drawPath(smooth([(x-54,y+230),(x-34,y+330+30*sin(t*40)),(x,y+430+50*sin(t*31)),(x+34,y+330+30*sin(t*37)),(x+54,y+230)],40),pt('FF9A3D'));c.drawPath(smooth([(x-28,y+230),(x,y+340+30*sin(t*43)),(x+28,y+230)],30),pt('FFF0B0'))
    for sd in(-1,1):fill(c,smooth([(x+sd*70,y+90),(x+sd*150,y+220),(x+sd*146,y+260),(x+sd*60,y+220)],40),'E0453A',8,.2)
    fill(c,smooth([(x,y-330),(x+72,y-200),(x+88,y),(x+70,y+230),(x-70,y+230),(x-88,y),(x-72,y-200)],90),'F4F7FC',18,.16);fill(c,smooth([(x,y-335),(x+44,y-262),(x+66,y-190),(x-66,y-190),(x-44,y-262)],50),'E0453A',9,.2);c.drawCircle(x,y-60,52,pt(NV));c.drawCircle(x,y-60,42,pt('BFE9FF'));tardi(c,x,y-30,.20,0,curl=1);label(c,'2007',400,240,T-wd(158,'2007')+.1,130,bg=YE)
@shot(wd(159,'into orbit')-.1)
def openbox(c,t,T):
    grad(c,'0B1236','1B2766');stars(c,t);earth(c,t,960,1950,1250,60);k=sm((T-wd(159,'opened')+.1)/1.);capsule(c,960+14*sin(t*.6),540+10*sin(t),1.5,k,5,t,r=.05*sin(t*.5));label(c,'IN ORBIT',420,190,t-.2,84)
@shot(v(160)-.2)
def space(c,t,T):
    grad(c,'060B24','141E55');stars(c,t*.7);earth(c,t,2050,1250,900,60);cam_(c,1+.03*t,960,540)
    for i,(x,y,s) in enumerate(((620,430,1.5),(1230,330,1.0),(1010,800,1.2),(260,860,.8),(1640,640,.75))):tardi(c,x+10*t*(1 if i%2 else -1),y+6*t,s,0,curl=1,r=.3*i+t*.10*(1 if i%2 else -1))
    c.resetMatrix();n=1+(T>v(161)-.1)+(T>v(162)-.1);S=('NO AIR','NO PRESSURE','JUST SPACE');q=(v(160)-.1,v(161)-.1,v(162)-.1)[n-1];ntext(c,S[n-1],960,1000,130,CY,back((T-q)/.3))
@shot(v(163)-.2)
def walkback(c,t,T):
    a=wd(163,'added');dish(c,t,sm((T-a-.1)/.6));k=1-sm((T-a-.35)/1.5);g=v(164)+.6;m=max(0,T-g);z=1+.55*sm((T-g)/2.2);cam_(c,z,960,860,960,820);[tardi(c,x,y,s,t if k<1 else 0,fx=f,curl=min(1,k+d),wake=1 if 0<k<1 else 0,w=max(0,m-d)*.5) for x,y,s,f,d in((520-22*m,790,.7,-1,.0),(1480+22*m,790,.7,1,0.),(930+40*m,850,1.3,1,0.))]
    for i in range(3):
        u=(T-a+.35-.1*i)/.42;0<u<1 and drop(c,(960,470,1480)[i],-60+(700 if i==0 else 640)*u*u,28)
    c.resetMatrix();label(c,'BACK ON EARTH',430,190,T-v(163)-.1 if T<v(164)-.1 else -1,84);label(c,'ALIVE!',430,190,T-wd(164,'walk')+.1,120,bg=YE)
@shot(v(165)-.2)
def sunburn(c,t,T):
    """what was left after full sunlight, counted back on Earth: a picture of the test in space on the wall, the dish on the table"""
    r=T>v(166)-.2;labroom(c,t,'E3EBF5');b=skia.Rect.MakeXYWH(110,175,640,420);c.drawRect(b.makeOutset(16,16),pt(NV));c.save();c.clipRect(b);c.translate(110,175);c.scale(1/3,.389);grad(c,'0B1236','2A2E6E');stars(c,t,60);R=300+14*sin(t*3);[c.drawCircle(1450,230,R*q,pt('FFC93B',al)) for q,al in((1.8,.10),(1.4,.2),(1.,1.))]
    for i in range(7):x=1200-i*175+20*sin(t*2+i);c.drawPath(poly([(1390+i*8,400),(1470+i*4,420),(x+60,1200),(x-110,1200)]),pt('FFE58A',.12+.05*sin(t*4+i)))
    c.drawPath(ell(900,860,840,150),pt('C6CDDD'));[tardi(c,250+(i%5)*300+(130 if i//5 else 0),845+(i//5)*95,.8,0,curl=1,h='A89A86') for i in range(9)];c.restore()
    label(c,'IN SPACE: FULL SUNLIGHT',430,650,t-.1,50,bg=YE)
    fill(c,ell(960,890,860,150),'BFD6E4',16,.12);c.drawPath(ell(960,868,840,132),pt('EAF5FB'));c.drawPath(ell(960,874,740,104),pt('8FD8F2',.75))
    for i in range(12):x=360+(i%6)*220+(90 if i//6 else 0);y=858+(i//6)*88;w=i in(4,7);k=1-sm((T-wd(165,'survived')+.2-.2*(i==7))/1.2) if w else 1;tardi(c,x,y,.50,t if w and k<1 else 0,curl=k,h='E9B872' if w else 'A89A86',w=0)
    label(c,'AFTER REHYDRATION ON EARTH',1235,300,t-.25,62);label(c,'ONLY A FEW SURVIVED',1235,440,T-wd(165,'survived')+.1 if not r else -1,80,bg=YE);label(c,'NOT INDESTRUCTIBLE',1235,440,T-wd(166,"aren't"),84,bg=YE)
@shot(v(167)-.2)
def astro(c,t,T):
    k=sm((T-wd(167,'trip'))/1.2);grad(c,'141B4D','3A4A92');stars(c,t);c.drawCircle(330,250,110,pt('F2EBD8'));[c.drawCircle(x,y,r,pt('D8CFB8')) for x,y,r in((300,220,24),(370,280,18),(340,310,12))];rect(c,-20,890,W+40,300,'C9CCDA');rect(c,-20,890,W+40,16,'E6E8F0');[c.drawPath(ell(x,960+20*(i%2),90,16),pt('AEB2C6')) for i,x in enumerate((240,700,1250,1700))]
    x=lerp(380,830,sm(t/3.4));tardi(c,x,905-30*hump((T-wd(167,'space')+.2)/.6),2.0,t,w=x/480 if t<3.4 else 830/480);hx,hy=x+166*2.0,905-30*hump((T-wd(167,'space')+.2)/.6)-94*2.0;e=back((T-wd(167,'this is'))/.4)
    if e>0:c.drawCircle(hx,hy,150*e,pt('BFE9FF',.30));c.drawCircle(hx,hy,150*e,ln('FFFFFF',11));c.drawPath(poly(spline([(hx-105*e,hy-40*e),(hx-76*e,hy-86*e),(hx-30*e,hy-112*e)],12),False),ln('FFFFFF',13,.85));fill(c,ell(hx-20,hy+146*e,96*e,24*e),'E0453A',5,.2)
    rx=1560;fill(c,smooth([(rx,250),(rx+90,400),(rx+110,640),(rx+90,890),(rx-90,890),(rx-110,640),(rx-90,400)],90),'F4F7FC',20,.16);fill(c,smooth([(rx,246),(rx+52,320),(rx+84,410),(rx-84,410),(rx-52,320)],50),'E0453A',9,.2);[fill(c,smooth([(rx+sd*88,690),(rx+sd*190,850),(rx+sd*184,892),(rx+sd*78,880)],40),'E0453A',9,.2) for sd in(-1,1)];c.drawCircle(rx,540,58,pt(NV));c.drawCircle(rx,540,47,pt('BFE9FF'));label(c,'OUR PICK FOR SPACE',900,190,T-wd(167,'this is')-.1,84,bg=YE)
# ================================================================ ending
@shot(ve(167)+1.)
def allten(c,t,T):
    c.drawPaint(pt('FFF3CF'));[c.drawPath(poly([(j*190+t*26,-20),(j*190+80+t*26,-20),(j*190-420+t*26,1100),(j*190-500+t*26,1100)]),pt('FDEBB8')) for j in range(-3,16)];H10=('BFE3F2','D9C9F0','CDE8C2','F7C9B8','BFD9F5','BDE9DF','F9D3DE','E3D5BC','B4CDF0','F9DFA6')
    for i in range(10):
        n=10-i;x=260+350*(i%5);y=300+490*(i//5);k=back((t-.12*i)/.4)
        if k>0:c.save();c.translate(x,y);c.scale(k,k);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-160,-205,320,430),30,30),pt('FFFFFF'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-148,-193,296,330),24,24),pt(H10[i]));c.save();c.clipRect(skia.Rect.MakeXYWH(-148,-193,296,330));mini(c,n,0,-30,t+i*.4,.92);c.restore();text(c,str(n),0,206,66,NV);c.restore()
    w=T-wd(168,'cape')+.2
    if w>0:label(c,'NO CAPES NEEDED',960,555,w,66,bg=YE)
def tinypose(t):
    """looks at their hands while shrinking, then waves and hops inside the magnifying glass"""
    a=sm((t-.25)/.35)*(1-sm((t-1.7)/.3));w=sm((t-2.1)/.35);h=max(0,sin((t-2.3)*6.5))*(t>2.3)
    return dict(arm=(lerp(lerp(14,62,a),82+22*sin(t*9),w),lerp(lerp(10,-62,a),-158,w)),arm2=(lerp(20,70,a),lerp(12,-52,a)),head=.22*a-.10*w,gaze=(1,.7*a),crouch=.10*a+.10*w*(h<=0),jump=16*h*w,blink=bl(t,1.2,2.9,4.3),lean=.03)
def tinylens(c,u,m,n):
    """a magnifying glass comes in and shows that the dot is still the same person"""
    if u>1.8:c.drawCircle(1150,955,46+6*sin(u*6),ln('FF5B4D',7))
    k=back((u-2.)/.45)
    if k<=0:return
    c.drawPath(poly([(1185,925),(1345,700),(1400,745)]),pt('FFFFFF',.45*min(1,k)))
    c.save();c.translate(1520,540);c.scale(k,k);p=skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(255,122,78,48),Style=skia.Paint.kStroke_Style,StrokeWidth=44,StrokeCap=skia.Paint.kRound_Cap);c.drawLine(178,178,330,330,p)
    c.save();q=skia.Path();q.addCircle(0,0,245);c.clipPath(q,True);c.drawPaint(pt('D8F0F7'));rect(c,-300,170,600,200,'86BC5C');[c.drawPath(poly([(x-16,190),(x+10*sin(u*2+x),40+(x*37%70)),(x+16,190)]),pt('6FA84A')) for x in(-215,-165,165,215)]
    c.translate(0,175);c.scale(.47,.47);c.translate(-1150,-980);man.draw(c,m.F[n],m);c.restore();c.drawCircle(0,0,245,ln('2A2350',26));c.drawArc(skia.Rect.MakeXYWH(-205,-205,410,410),200,50,False,ln('FFFFFF',14,.8));c.restore()
@shot(v(170)-.2)
def powers(c,t,T):
    S=powers.__dict__
    if 'a' not in S:
        S['a']=person(1080,{},2.0,D=5,w=(0,330,-.8,3.6),g=lambda x:980.);S['b']=[person(720,q,2.0,D=5,w=(0,330,-.8,3.6),g=lambda x:980.) for q in({},dict(jac='4C9A66',jac2='3F8456',tro='3F8456',hat='5FB56A',pack='4C9A66',hair='2F6B45',skin='86BC7A',boot='3F6B34',band='2F6B45',red='5FB56A'),dict(jac='E77C8A',jac2='D9583E',tro='8E6BD0',hat='F06AA0',pack='FFB84D',hair='4FA58C',skin='F2A7C0',boot='8E6BD0',band='D9583E',red='FFCD40'))];S['c']=Man(1150,lambda t:snap(90)*0,lambda x:980.,2.0,pose=tinypose,cols=dict(nopack=1),wind=(-25,80),seed=3,hatless=True).run(6)
    a=[v(170)-.2,v(170)+3.0,v(170)+6.1,v(171)-.1];i=sum(T>=q for q in a[1:]);u=T-a[i];n=min(int(u*24),120)
    if i==0:
        grad(c,'F9D9A8','FFF0D2');rect(c,1200,-20,800,1200,'8FC6DE');rect(c,1200,-20,16,1200,'DDF4FB');m=S['a'];c.save();c.translate(1190,980);c.translate(8,0);c.rotate(-90);c.translate(-1190,-980);man.draw(c,m.F[n],m);c.restore();label(c,'STICK TO WALLS',560,170,u-.1,84,bg=YE)
    elif i==1:
        import a2;a2.reef(c,t,(300,0)) if False else forest(c,t,1);j=int(u/.78)%3;m=S['b'][(1,2,0)[j]];man.draw(c,m.F[n],m);label(c,'CHANGE COLOUR',470,300,u-.1,84,bg=YE)
    elif i==2:
        grad(c,'BFE6F2','E9F5DA');rect(c,-20,975,W+40,200,'86BC5C');k=lerp(1,.05,sm((u-.6)/1.3));m=S['c'];c.save();c.translate(1150,980);c.scale(k,k);c.translate(-1150,-980);man.draw(c,m.F[n],m);c.restore();tinylens(c,u,m,n);label(c,'SHRINK TO A DOT',470,300,u-.1,84,bg=YE)
    else:
        c.drawPaint(pt('1E9E8C'));[c.drawPath(poly([(j*190+t*30,-20),(j*190+80+t*30,-20),(j*190-420+t*30,1100),(j*190-500+t*30,1100)]),pt('2BB09D')) for j in range(-3,16)];k=back(u/.35)*(1+.018*sin(u*4.2));c.save();c.translate(960,500+12*sin(u*2.6));c.rotate(1.1*sin(u*2.1));c.scale(k,k);fill(c,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-520,-190,1040,330),90,90)) if False else smooth([(-520,-20),(-440,-190),(0,-215),(440,-190),(520,-20),(440,140),(-150,160),(-300,270),(-290,160),(-440,140)],120),'FFFFFF',10,.1);text(c,'WHICH POWER?',0,30,170,NV);c.restore();label(c,'TELL US IN THE COMMENTS',960,900,u-.2,72,bg=YE)
@shot(v(172)-.2)
def outro(c,t,T):
    c.drawPaint(pt(NV));[c.drawPath(ell(960,540,w*(1+.02*sin(t*2)),w*.62),pt('22306E',a)) for w,a in((1250,.35),(950,.4),(650,.45))]
    [(c.save(),c.translate((i*271+40*sin(t*.5+i))%2000-40,(i*197+t*(34+9*(i%4)))%1240-80),c.rotate(20*sin(t*.8+i)+i*30),c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-26,-34,52,68),7,7),pt((YE,CY,'FFFFFF')[i%3],.34)),c.restore()) for i in range(16)]
    k=back(t/.5);e=sm((T-wd(172,'subscribe')+.4)/.8);c.save();c.translate(960,lerp(500,300,e));c.scale(k*lerp(1.7,1.1,e),k*lerp(1.7,1.1,e));land.logo(c,-20,-10,1,t);c.restore()
    s=back((T-wd(172,'subscribe')+.1)/.35)
    if s>0:c.save();c.translate(960,590+(6*sin(t*5)));c.scale(s,s);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-250,-62,500,124),62,62),pt('E0453A'));text(c,'SUBSCRIBE',0,29,84,'FFFFFF');c.restore()
    for i in(0,1):
        q=back((T-wd(172,'and turn')+.1-.2*i)/.4)
        if q>0:
            x=480+960*i;c.save();c.translate(x,850);c.scale(q,q);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300,-169,600,338),22,22),pt('22306E'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300,-169,600,338),22,22),ln((YE,CY)[i],9));c.drawPath(poly([(-34,-48),(56,0),(-34,48)]),pt('FFFFFF',.9));c.restore()
