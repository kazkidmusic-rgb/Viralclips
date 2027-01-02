from kit import *
from pa import tier,LS,PS,SUNS,WS
import random
# ================================================================ 6 GRAND PRISMATIC
RG=(('B5492A',900),('DE7029',790),('F4A32F',690),('FFD23F',600),('A6D867',520),('4CC9B4',450),('2398DC',370),('1766BE',240))
def ring(R,r,t,x=960,y=540,sy=.62):
    a=np.linspace(0,2*pi,60,endpoint=False);w=1+.035*np.sin(a*5+R*.02)+.03*np.sin(a*9-R*.013)+.012*np.sin(a*3+t*.7+R);return np.stack([x+np.cos(a)*r*w,y+np.sin(a)*r*sy*w],1)
def spring(c,t,x=960,y=540,s=1.,sy=.62,ray=True,k=1.,bg='CDB394'):
    if bg:
        c.drawPaint(pt(bg));g=np.random.default_rng(3);[c.drawPath(ell(g.uniform(-300,2200),g.uniform(-200,1300),g.uniform(60,220),g.uniform(20,60),.3),pt(dk(bg,.06))) for i in range(26)]
    if ray:
        for i in range(34):
            a=i*2*pi/34+.1*sin(i*3);L=1050+260*sin(i*5.3);u=np.linspace(0,1,8);p=np.stack([x+np.cos(a+.12*np.sin(u*5+i))*(700+(L-500)*u)*s,y+np.sin(a+.12*np.sin(u*5+i))*(700+(L-500)*u)*s*sy],1);c.drawPath(tube(p,np.linspace(46,5,8)*s,24),pt('C8622E' if i%3 else 'DE8A3A'))
    for h,r in RG:c.drawPath(smooth(ring(r,r*s*.82*k,t,x,y,sy),180),pt(h))
    for i in range(6):c.drawPath(ell(x+(-140+60*i+20*sin(t+i))*s,y+(-70+34*i)*s*sy*1.4,(60+10*(i%3))*s,4*s),pt('7CC6F2',.7))
def walkway(c,p,q,w=26):
    p,q=np.array(p,float),np.array(q,float);v=nz(q-p);n=np.array([-v[1],v[0]]);c.drawPath(poly([p+n*w+[0,14],q+n*w+[0,14],q-n*w+[0,14],p-n*w+[0,14]]),pt('4A3B66',.25));c.drawPath(poly([p+n*w,q+n*w,q-n*w,p-n*w]),pt('A98B6B'));L=np.linalg.norm(q-p)
    for i in range(int(L/18)):m=p+v*i*18;c.drawPath(poly([m+n*w,m-n*w],False),ln('8B6F55',2.4))
def topman(c,x,y,s,t):
    """seen from above: hat, shoulders, backpack"""
    c.save();c.translate(x,y);c.scale(s,s);c.drawPath(ell(12,14,34,26),pt('2A1840',.25));c.drawPath(ell(-14,0,14,18),pt('22B8D0'));c.drawPath(ell(0,0,14,28),pt('FFC93B'));c.drawPath(ell(12+6*sin(t*7),-18,9,6),pt('2B3A73'));c.drawPath(ell(12-6*sin(t*7),18,9,6),pt('2B3A73'));c.drawPath(ell(2,0,22,21),pt('F2A92B'));c.drawPath(ell(2,0,13,12),pt('F7B733'));c.drawPath(ell(2,0,13,12),ln('23336B',3));c.restore()
def g_air(c,t,cam,s):
    c.save();c.translate(960,540);z=lerp(1.75,1.,sm(t/6.5));c.scale(z,z);c.rotate(-7+1.3*t);c.translate(-960,-540);spring(c,t,960,430,.86,.70);walkway(c,(-600,1000),(2500,900));topman(c,560+80*t,963-2.6*t,1.25,t);c.restore();[steam(c,700+q*500,600,t,5,300,500,.22,1.8,q) for q in range(2)]
def g_eye(c,t,cam,s):
    k=1.-max(0,1-abs(t-1.7)/.16)-max(0,1-abs(t-2.35)/.13);o=sm(t/.5)*max(0.03,k);c.drawPaint(pt('CDB394'));up=[(120,560),(500,560-330*o),(960,560-440*o),(1420,560-330*o),(1800,560)];lo=[(1800,560),(1420,560+270*o),(960,560+350*o),(500,560+270*o),(120,560)];E=poly(np.concatenate([spline(up,50),spline(lo,50)]));c.save();c.clipPath(E,skia.ClipOp.kIntersect,True);c.drawPaint(pt('F6E9CF'));spring(c,t,960+60*sin(t*1.5),540,.60,.92,False,1,None);c.drawCircle(960+60*sin(t*1.5),540,86,pt('0F2F66'));c.drawCircle(925+60*sin(t*1.5),500,26,pt('FFFFFF',.9));c.restore();c.drawPath(poly(spline(up,50),False),ln('7A4A32',30));c.drawPath(poly(spline(lo,50),False),ln('9A6A4A',14))
    for i in range(9):u=.1+i*.1;q=spline(up,50)[int(u*49)];a=-pi/2+(u-.5)*1.5;c.drawPath(tube([q,q+np.array([cos(a),sin(a)])*(60+50*o)],[13,2]),pt('7A4A32'))
def g_side(c,t,cam,m=0):
    sky(c,LS);clouds(c,t,cam=cam[0]);band_hill(c,cam,.10,600,'7FA08A',40,1.,.002);g=np.random.default_rng(3)
    for i in range(46):x=i*62-cam[0]*.2-100+g.uniform(-14,14);h=g.uniform(80,150);c.drawPath(poly([(x-24,680),(x,680-h),(x+24,680)]),pt('3F7A62' if i%2 else '4B8A6C'))
    c.drawPath(poly([(0,660),(W,660),(W,H),(0,H)]),pt('CDB394'));x=960-cam[0]*.3
    for h,r in RG:c.drawPath(ell(x,790,r*1.35,r*.135),pt(h))
def bw(c,cam,y=930):
    rect(c,-20,y,W+40,26,'A98B6B');rect(c,-20,y+26,W+40,12,'7A5F4A');[(rect(c,i*170-(cam[0]%170)-20,y+38,20,200,'7A5F4A'),rect(c,i*56-(cam[0]%56),y,3,26,'8B6F55')) for i in range(-1,36)]
def g_mic(c,t,cam,s):
    c.drawPaint(pt('E98A33'));spring(c,t,1500,1500,2.2,.6,False,1,None)
    def f(c):
        c.drawPaint(pt('FFB347'));g=np.random.default_rng(6);H_=('E8622C','F6D743','D94A3A','8FBF4A','FFE08A')
        for i in range(60):
            x=g.uniform(640,1640)+24*sin(t*1.3+i);y=g.uniform(60,1010)+20*cos(t*1.1+i*2);a=g.uniform(0,2*pi)+t*g.uniform(-.7,.7);L=g.uniform(40,100);u=np.linspace(-.5,.5,9)
            if i%3==0:c.drawPath(ell(x,y,34,34),pt(H_[i%5]));c.drawPath(ell(x-8,y-9,9,9),pt('FFFFFF',.7));c.drawPath(ell(x+30*cos(a),y+30*sin(a),24,24),pt(H_[i%5]))
            else:S_=np.stack([u*L,9*np.sin(u*9+t*7+i)],1)@rot(-a)+[x,y];c.drawPath(tube(S_,15,16),pt(H_[i%5]));c.drawPath(tube(S_[2:7]-[3,5],3),pt('FFFFFF',.55))
    lens(c,1140,540,440,f,back(t/.5),handle=True);label(c,'HEAT-LOVING MICROBES',1130,935,t-1.9,84)
def g_temp(c,t,cam,s):
    sky(c,LS);band_hill(c,(0,0),.1,330,'7FA08A',26,1.,.002);n=len(RG);cx=560;Y=430;c.drawPath(poly([(0,Y),(W,Y),(W,H),(0,H)]),pt('B9A084'));xs=[cx+a for a in(330,520,690,860,1020,1180)];C_=('2398DC','4CC9B4','A6D867','FFD23F','F4A32F','DE7029')
    c.drawPath(smooth([(-60,Y-2),(-60,H+60),(cx-80,H+60),(cx+60,H+40),(cx+190,820),(cx+330,560),(cx+520,Y+66),(1500,Y+50),(1990,Y+30),(1990,Y-2)],140),pt('2398DC'));c.save();c.clipRect(skia.Rect.MakeLTRB(0,Y,W,H));c.drawPath(ell(cx-160,H,430,520),pt('1766BE'))
    u=min(1,t/2.);[c.drawCircle(cx-160+130*sin(i*2.3+t),H-((t*.24+i/14)%1)*640,10+i%6,pt('9BD8FF',.8)) for i in range(14)];c.restore()
    for i,h in enumerate(C_):
        x0=xs[i]-20;x1=xs[i+1]-20 if i<5 else W+30;k=sm((t-.7-i*.35)/.4)
        if k>0:
            c.drawPath(tube([[x0,Y+ (110-10*i)],[x1,Y+(100-10*i)]],[34*k,34*k]),pt(h));g=np.random.default_rng(i)
            for j in range(4):X=lerp(x0+20,x1-10,j/3.) if i<5 else x0+30+j*90;c.drawPath(ell(X+5*sin(t*4+j+i),Y+72-9*i+5*cos(t*3+j),15,9,t*.8+j),pt(lt(h,.35)));c.drawPath(ell(X+5*sin(t*4+j+i),Y+72-9*i+5*cos(t*3+j),15,9,t*.8+j),ln(dk(h,.35),2.5))
    k=sm((t-3.)/3.8);x=lerp(420,1530,k);therm(c,x,Y-70,240,lerp(.95,.28,k),mixc('FF4B3E','3E8FD6',k));c.save();label(c,'HOTTEST',330,900,t-1.,84);label(c,'COOLER',1600,720,t-3.4,84);c.restore()
def g_deep(c,t,cam,s):
    sky(c,LS);c.drawPath(poly([(0,250),(W,250),(W,H),(0,H)]),pt('9A7F6B'));[c.drawPath(poly(np.concatenate([spline([(-20,520+i*170),(600,500+i*170),(1300,540+i*170),(1960,520+i*170)],40),[[W+20,H],[-20,H]]])),pt(h)) for i,h in enumerate(('86695C','6B4C4C','573842'))]
    for w,a in((1500,.12),(1150,.25),(850,.6)):c.drawPath(ell(960,1150,w*.7,170*w/1000*(1+.03*sin(t*3))),pt('FF6A2B',a))
    q=smooth([(360,250),(520,330),(700,470),(860,700),(900,1000),(1020,1000),(1060,700),(1220,470),(1400,330),(1560,250)],120);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawPaint(pt('1766BE'));c.drawPath(ell(960,300,520,190),pt('2398DC'));[c.drawCircle(960+(60+30*(i%3))*sin(i*2.3+t*.8),1050-((t*.2+i/18)%1)*820,8+i%7,pt('BFE6FF',.85)) for i in range(18)]
    k=sm((t-.8)/1.)
    for i in range(5):
        x=660+i*150
        for j,h in enumerate(('FF5B4D','FFD23F','35A0FF')):D_=(120,190,430)[j]*k;c.drawPath(poly([(x+j*16-10,240),(x+j*16-10+D_*.12,250+D_)],False),ln(h,9,.9))
        if t>2:u=(t*.7+i*.2)%1;p=np.array([x+22+50,680.]);c.drawPath(tube([p-[0,u*430],p-[0,u*430+46]],5),pt('9BD8FF',(1-u)))
    c.restore()
    for sd in(-1,1):c.drawPath(tube([[960+sd*600,250],[960+sd*470,262],[960+sd*390,320]],[14,20,8],20),pt('F4A32F'));c.drawPath(tube([[960+sd*820,248],[960+sd*690,252],[960+sd*590,252]],[8,16,14],20),pt('DE7029'))
    label(c,'DEEP CLEAR WATER',430,640,(t-1.8),72,tail=(400,-60));label(c,'LIVING COLOR',1610,420,t-3.6,72,tail=(-120,-160));label(c,'HEAT',960,1010,t-5.6,72);steam(c,960,240,t,12,520,260,.4,.9)
def g_zoom(c,t):z=1+22*sm((t-4.2)/3.8)**3;px=lerp(1180,1412,sm((t-3.4)/2));c.translate(px,470);c.scale(z,z);c.translate(-px,-470)
def g_paint(c,t,cam,s):
    z=1+22*sm((t-4.2)/3.8)**3;c.drawPaint(pt('E9E2F2'));rect(c,0,900,W,200,'BFAFD6')
    c.save();c.translate(700,810);c.scale(.92,.92);c.translate(-700,-810);px=lerp(1180,1412,sm((t-3.4)/2));c.translate(px,470);c.scale(z,z);c.translate(-px,-470);rect(c,700,130,960,680,'8A5A32');rect(c,730,160,900,620,'FFF8E8');c.save();c.clipRect(skia.Rect.MakeXYWH(745,175,870,590));spring(c,t,1180,470,.44,.62)
    if z>2:
        a=sm((z-2)/6);g=np.random.default_rng(9);H_=('FFD23F','F4A32F','DE7029','A6D867','4CC9B4')
        for i in range(160):x=1412+g.uniform(-60,60);y=470+g.uniform(-34,34);an=g.uniform(0,6)+t*.8;L=g.uniform(1.6,3.4);v=np.array([cos(an),sin(an)])*L;p=np.array([x+.6*sin(t*2+i),y+.6*cos(t*2+i)]);c.drawPath(tube([p-v,p+v],1.1),pt(H_[i%5],a));c.drawPath(tube([p-v*.6-[.2,.3],p+v*.3-[.2,.3]],.25),pt('FFFFFF',a*.7))
    c.restore();c.restore()
def g_dune(c,t,cam,s):
    # the spring shrinks to one drop, the drop falls, and the pools fill one by one
    k=sm((t-.5)/1.6);sky(c,LEN);clouds(c,t*2.2);dunes(c,[(-300,760,1100,150),(500,780,1300,190),(1300,770,1100,140)],'F3E3C2','D9BE93',off=10*t);dunes(c,[(-500,960,1500,200),(700,980,1700,240)],'F7EACF','DCC49C')
    for i,(x,y,w,a) in enumerate(((1000,1010,520,2.65),(520,905,330,3.55),(1500,925,390,4.35))):
        q=sm((t-a)/1.3)
        if q>0:
            pool(c,x,y,w*q,32*q,t)
            for d in(0,.35,.7):
                u=(t-a-d)/1.1
                if 0<u<1:c.drawPath(ell(x,y,w*.62*u,40*u),ln('FFFFFF',5*(1-u)+.5,.8*(1-u)))
    for i in range(9):
        u=(t*.42+i*.37)%1;x=-300+2500*u;y=742+(i*83)%300;c.drawPath(tube([[x+j*60,y+9*sin(t*3+i+j*.8)] for j in range(5)],[1,4,5,4,1]),pt('FFFFFF',.55*sin(pi*u)))
    for h,r in RG:
        q=max(r*(1-k)*1.7,(r/RG[0][1])*26 if t<2.15 else 0)
        if q>3 and t<2.15:c.drawPath(smooth(ring(r,q,t),160),pt(h,1-.25*k))
    f=(t-2.15)/.5
    if 0<=f<1:
        y=540+470*f*f;c.drawPath(smooth([(960+40*f,y-38),(980+40*f,y+2),(976+40*f,y+22),(960+40*f,y+30),(944+40*f,y+22),(940+40*f,y+2)],40),pt('2FB6C9'));c.drawCircle(953+40*f,y+10,5,pt('FFFFFF'))
    f=(t-2.65)/.6
    if 0<f<1:[c.drawCircle(1000+(i-3)*46*f,1005-(150-18*abs(i-3))*4*f*(1-f),8*(1-f)+2,pt('5CC4D2')) for i in range(7)]
def grand():
    A=dict(g=flat(930))
    return[(card(6),Cd(6,'GRAND PRISMATIC SPRING','WYOMING, USA')),(287.3,Q(g_air)),(296.8,Q(g_eye)),
    (300.4,Q(lambda c,t,cam,s:(g_side(c,t,cam),bw(c,cam)),dict(x=430,w=(0,300,-.6,1.6),s=1.15,pose=P(arm=(None,(1.8,.1,(40,-80)),(1.9,.4,(84,-150)),(2.4,.4,(30,-150)),(2.8,.4,(88,-150)),(3.2,.4,(34,-140))),head=-.04,bl=(1.,2.7),smile=.9),**A),lambda c,t,cam,s:[steam(c,x,980,t+2,9,420,700,.42,2.,x,160) for x in(300,1300)],cam=lambda t:(30*t,0),sh=False)),
    (305.45,Q(g_mic,dict(x=260,g=flat(1150),s=1.75,pose=P(arm=(66,-112),head=-.03,bl=(1.,3.5,5.),gaze=(1,-.2))),sh=False)),
    (311.8,Q(g_temp)),(320.35,Q(g_deep)),
    (329.5,Q(g_paint,dict(x=420,g=flat(960),s=1.15,pose=P(head=(0.,(.4,.8,-.12)),arm=(None,(1.2,.1,(20,-60)),(1.3,.5,(30,-118))),bl=(1.,3.))),xfm=g_zoom)),
    (339.25,Q(lambda c,t,cam,s:(spring(c,t,960,540,.8+.02*t,.66),[neon(c,smooth(ring(r,r*(.8+.02*t)*.82,t,960,540,.66),160),h,sm((t-.2*i)/.3)*(.75+.25*sin(t*6-i)),.8) for i,(h,r) in enumerate((('FF9A3A',790),('FFE14A',600),('35E0F2',450)))],c.save(),c.translate(960,570),text(c,'#6',6,40,220,'0F2F66',sm((t-.8)/.3)),text(c,'#6',0,32,220,'FFFFFF',sm((t-.8)/.3)),c.restore()))),
    (342.85,Q(g_dune,z=zin(1.,1.05,5)))]
# ================================================================ 5 LENCOIS
LEN=[(0,'4FA9E0'),(170,'7DC1E8'),(330,'A9D8EE'),(470,'D2EBF0'),(590,'F2F3E4')]
DL,DS='F7EACF','DCC49C'
def pool(c,x,y,w,h,t,col='2FB6C9'):
    if w<4:return
    q=smooth([(x-w*.5,y),(x-w*.3,y-h*.8),(x+w*.1,y-h),(x+w*.42,y-h*.6),(x+w*.5,y+h*.1),(x+w*.25,y+h*.9),(x-w*.15,y+h),(x-w*.42,y+h*.6)],60);fill(c,q,col,h*.3,.18,light=np.array([0,1.]),extra=lambda c:[c.drawPath(ell(x+w*(-.25+.17*i)+12*sin(t+i),y-h*.3+h*.32*(i%3),w*.09,3.4),pt('C9F3F2',.9)) for i in range(4)])
def lenc(c,cam,t,k=1.,S=None,sea=False):
    sky(c,S or LEN);clouds(c,t,cam=cam[0])
    if sea:rect(c,0,650,W,140,'2E93C4');[c.drawPath(ell((i*260+t*26)%2300-150,670+i%4*20,90,4),pt('CFEFF8',.8)) for i in range(12)]
    o=cam[0];F=[(-400+i*900,780,1150,120+34*(i%3)) for i in range(5)];dunes(c,F,'EBDCBD','CDB48C',off=o*.18)
    for i in range(5):pool(c,180+i*900-o*.18+100,800,300*k,16*k,t,'5CC4D2')
    dunes(c,[(-700+i*1250,900,1500,190+40*(i%2)) for i in range(5)],'F2E3C4','D4BB92',off=o*.42)
    for i in range(5):pool(c,560+i*1250-o*.42,925,520*k,30*k,t,'35B4C6' if i%2 else '4CC39F')
def l_air(c,t,cam,s):
    c.drawPaint(pt('F5E8CC'));g=np.random.default_rng(5);c.save();c.translate(960,540);c.scale(1.12-.02*t,1.12-.02*t);c.rotate(-8+1.6*t);c.translate(-960-40*t,-540)
    for j in range(-2,8):
        for i in range(-2,9):
            x=i*330+(j%2)*165+g.uniform(-30,30);y=j*190+g.uniform(-16,16);w=g.uniform(110,150);cr=spline([(x-w,y+46),(x-w*.5,y-20),(x,y-44),(x+w*.5,y-20),(x+w,y+46)],26);lo=spline([(x+w,y+46),(x+w*.45,y+26),(x,y+16),(x-w*.45,y+26),(x-w,y+46)],26);c.drawPath(poly(np.concatenate([cr,lo])),pt('E0CAA0'));c.drawPath(poly(cr,False),ln('FFF8E6',7));w2=g.uniform(.55,1.);pc=('2FA9D8','3FBFC0','57C39A','2B8FD0')[int(g.integers(4))]
            q=smooth([(x-w*1.0*w2,y+64),(x-w*.55*w2,y+30),(x+w*.1,y+20),(x+w*.7*w2,y+34),(x+w*1.1*w2,y+78),(x+w*.55*w2,y+(92+20*sin(i*2))),(x+w*.05,y+88),(x-w*.6*w2,y+(108+16*sin(i*5+j)))],60);fill(c,q,pc,8,.16,extra=lambda c:c.drawPath(tube([[x-w*.6+20*sin(t*.5+i),y+50],[x-w*.1+20*sin(t*.5+i),y+44]],[2,3.5]),pt('FFFFFF',.6)))
    c.restore();[c.drawPath(ell((300+i*760+t*70)%2700-300,300+i*260,300,120),pt('4A5A8A',.10)) for i in range(3)]
def l_wind(c,t,cam,s):
    sky(c,LEN);clouds(c,t,60);rect(c,0,640,W,150,'2E93C4');[c.drawPath(ell((i*260+t*60)%2300-150,665+i%4*22,90,4),pt('CFEFF8',.8)) for i in range(12)];o=-t*46;dunes(c,[(-900+i*900,860,1150,150+30*(i%2)) for i in range(4)],'EBDCBD','CDB48C',off=o*.6);dunes(c,[(-1300+i*1300,1000,1600,250) for i in range(3)],DL,DS,off=o)
    for i in range(70):
        g=random.Random(i);u=(t*g.uniform(.5,.9)+g.random())%1;q=i%3;x=-1300+q*1300-o;p=spline([(x,1000),(x+320,945),(x+670,820),(x+960,750),(x+1160,770),(x+1330,860)],40)[int(u*39)];c.drawPath(tube([p+[-26,6-14],p+[0,-14-g.random()*22]],[1,4]),pt('FFF6DC',.9))
    for i in range(5):a=(t*.6+i*.2)%1;x=-300+a*2600;y=330+i*110;c.drawPath(poly(spline([(x-300,y),(x-90,y-16),(x+80,y+12),(x+260,y-8)],24),False),ln('FFFFFF',7,.7*sin(pi*a)))
    label(c,'WIND',300,200,t-.5,84);label(c,'SAND FROM THE COAST',1330,200,t-1.8,84)
def l_fill(c,t,cam,s):
    k=sm((t-.6)/3.6);S_=lerpsky(LEN,STORM,.7*sm(t/.6)*(1-sm((t-4.4)/.6)));sky(c,S_);clouds(c,t,50,90,mixc('FFFFFF','7E92A2',.8*(1-sm((t-4.4)/.6))),1,7,4,s0=190);x=np.arange(-40,W+41,12.);y=760-250*np.abs(np.sin(x*.0035+.3))**1.6+130;L=905-150*k
    c.save();c.clipRect(skia.Rect.MakeLTRB(-10,L,W+10,H));rect(c,0,L,W,300,'2FB6C9');rect(c,0,L,W,7,'D6F6FA');c.restore();c.drawPath(poly(np.concatenate([np.stack([x,y],1),[[W+40,H],[-40,H]]])),pt(DL));c.drawPath(poly(np.concatenate([np.stack([x,y],1),[[W+40,H],[-40,H]]])),pt(DL))
    c.save();c.clipPath(poly(np.concatenate([np.stack([x,y],1),[[W+40,H],[-40,H]]])),skia.ClipOp.kIntersect,True);[c.drawPath(poly(np.stack([x,y+40+i*46],1),False),ln('E6D3A8',9)) for i in range(3)];rect(c,0,L+60,W,500,'8FBFC0',.55);c.restore();rain(c,t,sm(t/.6)*(1-sm((t-4.2)/.5)),gy=800);label(c,'RAIN FILLS THE GAPS',960,190,t-.9,90)
def l_comp(c,t,cam,s):
    x=960+(1500*(1-sm(t/.8)) if t<.8 else 520*sin((t-1.6)*1.05)*sm((t-1.6)/.8))
    lenc(c,(300,0),t,0.);dunes(c,[(-300,1010,1700,190),(1100,1020,1500,170)],DL,DS);c.save();c.clipRect(skia.Rect.MakeLTRB(x,0,W,H));lenc(c,(300,0),t,1.);dunes(c,[(-300,1010,1700,190),(1100,1020,1500,170)],DL,DS);pool(c,960,1010,900,54,t);pool(c,1700,1015,520,40,t,'4CC39F');c.restore();rect(c,x-6,0,12,H,'FFFFFF');c.drawCircle(x,560,40,pt('FFFFFF'));[c.drawPath(poly([(x+d*12,540),(x+d*12,580),(x+d*28,560)]),pt(NV)) for d in(-1,1)]
    label(c,'DRY SEASON',330,215,t-.6,90);label(c,'RAINY SEASON',1370,215,t-1.2,90)
def l_run(c,t,cam,s):
    lenc(c,cam,t);ground(c,cam,flat(900),DL,peb=False);x0=-cam[0];rect(c,x0+900,905,4000,300,'2FB6C9');c.drawPath(ell(x0+900,1000,150,96),pt('2FB6C9'));[c.drawPath(ell(x0+1000+i*230+20*sin(t+i),960+i%3*38,90,4),pt('C9F3F2',.9)) for i in range(16)]
def l_runf(c,t,cam,s):
    m=s.m;f=m.F[min(int(round(t*FPS)),len(m.F)-1)];x=m.wx(f['X'])
    if x>880:
        xx=x-cam[0];c.save();c.clipRect(skia.Rect.MakeLTRB(xx-170,925,xx+170,1000));rect(c,xx-170,925,340,70,'2FB6C9',.7);c.restore();g=np.random.default_rng(int(t*6))
        for i in range(16):a=-pi/2+g.uniform(-1.1,1.1);u=(t*6)%1;r=g.uniform(50,190);c.drawCircle(xx+30+cos(a)*r*u,930+sin(a)*r*u+110*u*u,g.uniform(4,11),pt('E8FBFF',1-.6*u))
        for i in range(3):u=(t*1.1+i/3)%1;c.drawPath(ell(xx,945,50+190*u,8+24*u),ln('FFFFFF',5*(1-u)+.5,.9*(1-u)))
def l_sky(c,t,cam,s):
    sky(c,lerpsky(LEN,WU,sm((t-2)/2.5)));clouds(c,t,a=.9);g=np.random.default_rng(4)
    for i in range(9):
        g=np.random.default_rng(i*7+11);k=back((t-1.6-g.uniform(0,2.6))/.7);x=120+i*215;h=g.uniform(380,680)
        if k>0:pillar(c,x,960+ (1-k)*h,h,g.uniform(120,170),i+3,tr=sm((t-3.6)/1.))
        if k>.9 and t<5.2:[rect(c,x-46+q*34,960-h*.85+j*56,18,28,'FFE27A',.9*(1-sm((t-4.2)/.8))) for q in range(3) for j in range(int(h/75))]
    dunes(c,[(-500,960,1500,130),(700,980,1700,150)],DL,DS)
def lencois():
    return[(card(5),Cd(5,'LENÇÓIS MARANHENSES','BRAZIL')),
    (351.6,Q(lambda c,t,cam,s:(lenc(c,cam,t,0,sea=True),ground(c,cam,lambda x:940+22*sin(x*.003),DL,peb=False)),dict(x=300,w=(0,1100,-1,8),g=lambda x:940+22*sin(x*.003),s=.9),cam=lambda t:(120*t,0),dst='FFF6E0')),
    (358.2,Q(lambda c,t,cam,s:(lenc(c,(500+20*t,0),t,sm((t-1.6)/3.),lerpsky(LEN,STORM,.6*sm(t/.8)*(1-sm((t-4.8)/1.)))),dunes(c,[(-200,1030,1500,160),(1000,1040,1500,200)],DL,DS),pool(c,1080,1030,1000*sm((t-1.2)/3.6),44*sm((t-1.2)/3.6),t),rain(c,t,sm(t/.8)*(1-sm((t-4.6)/.8)),gy=900)),dict(x=330,g=lambda x:985,s=.62,pose=P(arm=(None,(.8,.1,(20,-60)),(.9,.4,(50,-190)),(5.,.5,(24,-90))),head=(0.,(.8,.5,-.2)),bl=(2.,4.,6.))),sh=False)),
    (365.6,Q(l_air)),(371.85,Q(l_wind)),(376.5,Q(l_fill)),(381.9,Q(l_comp)),
    (390.1,Q(l_run,dict(x=200,w=(0,1900,-.4,6.6),g=lambda x:930+36*sm((x-860)/160),s=1.05,cols=dict(boot='E9A57C'),pose=P(bl=(1.,3.),smile=1.,arm2=(None,(2.4,.1,(20,-60)),(2.5,.5,(60,-160))),arm=(None,(2.4,.1,(20,-60)),(2.5,.5,(-50,-150))))),l_runf,cam=lambda t:(max(0,300*t-120),0),sh=False)),
    (396.05,Q(lambda c,t,cam,s:(lenc(c,(200+20*t,0),t,1,GOLD),dunes(c,[(-300,1050,1750,330)],DL,DS)),dict(x=690,g=lambda x:748,s=.8,pose=P(arm2=(60,-150),arm=(-50,-150),head=-.12,bl=(1.6,),smile=1.),wind=(-120,20)),z=zin(1.1,1.,4),sh=False)),
    (399.45,Q(l_sky))]
# ================================================================ 4 WULINGYUAN
WU=[(0,'8FBFC4'),(170,'AFD0CF'),(330,'CBE0D9'),(470,'E2ECDF'),(590,'F1F4E6')]
def pillar(c,x,y,h,w,seed=1,fog=0.,tr=1.,fc='DCE9E0',col='B08A68',glow=0.):
    g=np.random.default_rng(seed);n=8;L=[(x-w/2*g.uniform(.82,1.08),y-h+h*i/(n-1)) for i in range(n)];R=[(x+w/2*g.uniform(.82,1.08),y-h+h*i/(n-1)) for i in range(n)];L[-1]=(x-w*.62,y+20);R[-1]=(x+w*.62,y+20);q=poly(np.concatenate([[[x-w*.2,y-h-14]],spline(L,40),spline(R,40)[::-1],[[x+w*.2,y-h-10]]]));cc=mixc(col,fc,fog)
    if glow>0:neon(c,q,CY,glow)
    def ex(c):
        for i in range(int(h/44)+1):Y=y-h+i*44+g.uniform(-9,9);c.drawPath(tube([[x-w,Y],[x,Y+g.uniform(-5,7)],[x+w,Y+3]],[2.2,3.4,2.2],12),pt(dk(cc,.22*(1-fog*.7))))
        for i in range(3):X=x+w*(-.28+.26*i);c.drawPath(tube([[X,y-h],[X+7,y-h*.5],[X-5,y]],[2,5,4],12),pt(dk(cc,.2*(1-fog*.7))))
        rect(c,x+w*.14,y-h-30,w,h+80,'3B4A5E',.20*(1-fog*.6))
        if tr>0:
            for i in range(int(h/110)):X=x+g.uniform(-.5,.4)*w;Y=y-h+g.uniform(.1,.9)*h;[c.drawCircle(X+q*13,Y-5*(q%2),12*tr,pt(mixc('4E8F55',fc,fog))) for q in(-1,0,1)]
    fill(c,q,cc,0,0,extra=ex)
    if tr>0:
        for i in range(max(4,int(w/26))):X=x-w*.46+i*w*.92/max(3,int(w/26)-1);s=g.uniform(20,34)*tr*(w/140)**.4;Y=y-h-4;c.drawPath(tube([[X,Y+6],[X,Y-s]],3),pt(mixc('6B4A3A',fc,fog)));[c.drawPath(ell(X+(q-1)*s*.5,Y-s*(1.+.5*(q==1)),s*.75,s*.5),pt(mixc('3F7F4E' if q%2 else '57A05E',fc,fog))) for q in range(3)]
def mist(c,t,ys,a=.75,h='F4F8F2',cam=0):
    for j,y in enumerate(ys):
        g=np.random.default_rng(j+3);q=skia.Path()
        for i in range(17):q.addOval(skia.Rect.MakeXYWH((i*170+t*(18+9*j)*(1 if j%2 else -1)-cam*(.2+.1*j))%2700-400,y+g.uniform(-20,20),g.uniform(260,460),g.uniform(44,90)))
        c.drawPath(q,pt(h,a))
def wuling(c,cam,t,m=1.,S=WU,tr=1.):
    sky(c,S);g=np.random.default_rng(7);dy=cam[1]
    for L_,(par,fog,hh,ww,yb,st) in enumerate(((.10,.72,430,80,850,118),(.22,.45,560,120,930,190),(.40,.15,700,165,1010,330))):
        for i in range(-1,26):
            x=i*st+g.uniform(-30,30)-cam[0]*par;h=hh*g.uniform(.62,1.15);s_=int(g.integers(999))
            if -140<x<W+140:pillar(c,x,yb+140-dy*par,h+140,ww*g.uniform(.75,1.2),s_,fog,tr)
        if m>0:mist(c,t+L_*3,(yb-70-dy*par,),.62*m,cam=cam[0])
def u_rise(c,t,cam,s):
    y=lerp(620,0,sm(t/4.4));wuling(c,(30*t,-y*1.2),t)
    for x,w,q in((90,300,2),(1830,330,5)):pillar(c,x+(x-960)*.05*t,1500+y*1.1,1250,w,q)
    mist(c,t,(880+y*.5,1000+y*.4),.8)
def u_num(c,t,cam,s):
    wuling(c,(400+12*t,0),t,.9);k=sm((t-.3)/2.2);n=int(3000*k);x=520;c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(150,170,740,270),40,40),pt(NV,.92));text(c,f'{n:,}'+('+' if k>=1 else ''),x,330,190,YE);text(c,'PILLARS AND PEAKS',x,405,66,'FFFFFF')
    pillar(c,1400,1040,840,210,9);q=sm((t-4.4)/1.2)
    if q>0:c.drawPath(poly([(1590,1040),(1590,1040-840*q)],False),ln('FFFFFF',9));[c.drawPath(poly([(1566,y),(1614,y)],False),ln('FFFFFF',9)) for y in(1040,1040-840*q)];label(c,'200 m+',1740,620,t-5.2,96)
def u_ledge(c,t,cam,s):
    wuling(c,(900,0),t,0);k=sm((t-1.8)/1.8);mist(c,t,(620,700,790),.85*k);pillar(c,480,1500,770,620,12)
def u_form(c,t,cam,s):
    e=sm((t-2.)/8.5);d=.5+.5*sin(t*2.6);sky(c,lerpsky(WU,STORM,.5*d));clouds(c,t,90,80,mixc('FFFFFF','8FA0AA',d),1,7,4,s0=170);g=np.random.default_rng(5);N_=9;top=300;xs=np.linspace(90,1830,N_)
    [pillar(c,40+i*150,980,g.uniform(380,560),90,i+70,.65) for i in range(13)];mist(c,t,(880,),.6);rect(c,-20,940,W+40,200,'7F9A6A')
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,W,1000))
    if e>0:q=skia.Path();[q.addRect(skia.Rect.MakeLTRB(float((xs[i]+xs[i+1])/2-56*e*(.8+.4*(i%2))),0,float((xs[i]+xs[i+1])/2+56*e*(.8+.4*(i%2))),float(top+40+640*sm(e*1.5-.1*(i%3))))) for i in range(N_-1)];c.clipPath(q,skia.ClipOp.kDifference,True)
    q2=smooth([(40,1000),(50,top+60),(110,top+10),(500,top-14),(960,top+10),(1420,top-10),(1800,top+16),(1870,top+70),(1880,1000)],140)
    def ex(c):
        for i in range(12):Y=top+20+i*58;c.drawPath(tube([[0,Y],[640,Y+8*sin(i)],[1280,Y-7],[1920,Y]],[5+8*(i%2)]*4,30),pt(dk('B08A68',.16) if i%2 else lt('B08A68',.15)))
        for i in range(N_-1):X=(xs[i]+xs[i+1])/2;k=sm((t-.4-i*.12)/1.2);c.drawPath(tube([[X,top-20],[X+12,top+200*k],[X-8,top+640*k]],[5,8,3],16),pt('5B4038'))
        for i in range(N_-1):X=(xs[i]+xs[i+1])/2;rect(c,X-56*e-46,0,46,1000,'3B4A5E',.22*min(1,e*3))
    fill(c,q2,'B08A68',0,0,extra=ex)
    for i in range(26):X=60+i*72+10*sin(i*3);[c.drawPath(ell(X+(q-1)*17,top-24+10*sin(X*.01)-14*(q==1),24,17),pt('3F7F4E' if q%2 else '57A05E')) for q in range(3)]
    c.restore()
    if 2<t<11:
        for i in range(24):
            a=(t*1.2+g.uniform())%1;j=int(g.integers(N_-1));X=(xs[j]+xs[j+1])/2+g.choice([-1,1])*56*e;Y=g.uniform(top+60,top+350)+520*a*a
            if Y<940:c.drawCircle(X,Y,g.uniform(5,12),pt('C9A27E'))
    rain(c,t,.8*d,gy=950);label(c,'CRACKS',420,170,(t-.8) if t<5.6 else -1,84);label(c,'WEATHER WIDENS THEM',760,170,t-6.,84)
def u_fall(c,t,cam,s):
    wuling(c,(1500,0),t,.8);pillar(c,1250,1000,860,420,21);pillar(c,1640,1000,760,330,22)
    for i,w in enumerate((62,40,18)):c.drawPath(tube([[1452,300],[1450,600],[1452,930]],[w*.6,w*.8,w]),pt(('BFE3EA','E2F4F7','FFFFFF')[i]))
    for i in range(16):y=300+((t*1.3+i/16)%1)*620;c.drawPath(tube([[1424+(i*17)%56,y],[1424+(i*17)%56,y+60]],3),pt('9FD3DF'))
    for i in range(10):c.drawCircle(1452+sin(i*2.)*110,930+16*sin(t*4+i),40+14*sin(t*5+i*2),pt('FFFFFF',.7))
    ground(c,(0,0),flat(900),'7FA468');c.drawPath(tube([[1452,935],[1250,975],[800,985],[300,1010],[-80,1040]],[60,44,40,52,70],50),pt('5CBFD0'));[c.drawPath(ell(1300-((t*160+i*210)%1400),985+8*sin(i),60,4),pt('E2F8FA')) for i in range(7)]
def u_city(c,t,cam,s):
    k=sm((t-.7)/.7)*(1-sm((t-3.4)/.6));NG=[(0,'121743'),(170,'1B2358'),(330,'2A2F6E'),(470,'433F87'),(590,'6A549A')];sky(c,lerpsky(WU,NG,k));g=np.random.default_rng(6)
    for i in range(13):
        x=60+i*152;h=g.uniform(420,820);w=g.uniform(96,130);pillar(c,x,1040,h,w,i+31,.0,1-k*.999,col=mixc('B08A68','3A3A78',k),glow=k*(.7+.3*sin(t*5+i)))
        if k>.05:[rect(c,x-w*.32+q*w*.25,1040-h+40+j*52,w*.13,26,('FFE27A','FF7AB8','7BE8F5')[(i+j+q)%3],k) for q in range(3) for j in range(int((h-60)/52)) if (i*7+j*5+q*3)%4]
    mist(c,t,(980,),.6*(1-k*.6))
def u_one(c,t,cam,s):
    z=lerp(1.5,1,sm(t/5.8));c.save();cam_(c,z,960,620);sky(c,WU);clouds(c,t,a=.8);g=np.random.default_rng(6);B_=[(0,'B08A68'),(90,'C9A27E'),(180,'9A7458'),(290,'C08F6E'),(400,'A9836A'),(500,'8E6B50')];top=260
    x=np.arange(-300,W+301,10.);Y=np.full(len(x),800.);xs=[(130,300,120),(380,400,140),(640,270,130),(900,340,150),(1170,290,130),(1440,420,150),(1720,310,140)]
    for X,h,w in xs:Y=np.minimum(Y,np.where(abs(x-X)<w/2,h,800-90*np.exp(-((abs(x-X)-w/2)/60)**2)))
    q=poly(np.concatenate([np.stack([x,Y],1),[[W+300,1500],[-300,1500]]]))
    def ex(c):
        for d,h in B_:rect(c,-300,top+d,W+600,900,h)
        k=sm((t-2.6)/2.2);gl=.5+.3*sin(t*4)
        if k>0:rect(c,-300,top+180,(W+600)*k,110,'FFCD40',.75*gl);rect(c,-300,top+400,(W+600)*k,100,'35E0F2',.6*gl)
        for X,h,w in xs:rect(c,X+w*.16,h,w*.34,800-h,'3B4A5E',.2)
    fill(c,q,'B08A68',0,0,extra=ex);[[c.drawPath(ell(X-w*.4+i*w*.2,h-16-8*(i%2),24,18),pt('3F7F4E' if i%2 else '57A05E')) for i in range(5)] for X,h,w in xs];c.restore();label(c,'ONE SHARED HISTORY',960,930,t-3.6,100)
def u_sink(c,t,cam,s):
    k=sm((t-.7)/4.2);sky(c,lerpsky(WU,DV,sm((t-1.6)/3.6)));g=np.random.default_rng(8)
    for i in range(11):h=g.uniform(420,780);pillar(c,60+i*182+6*sin(t*30+i)*(k*(1-k)*4),900+k*(h+90)*(1 if i%2 else 1.15),h,g.uniform(100,140),i+51,.1)
    dunes(c,[(-300,920,1500,300*sm((t-2.8)/3.4)),(900,930,1500,360*sm((t-3.1)/3.4))],'E8743B','A9442A');rect(c,0,890,W,300,mixc('7F9A6A','F1E8DA',sm((t-1.4)/2.)));[c.drawCircle(60+i*96,890+8*sin(i*3),40*sin(pi*k)*(1+.3*sin(i*7+t*5)),pt('E9DFCB',.9)) for i in range(20)];q=sm((t-4.4)/2.);q>.02 and bare(c,1130,1000,430*q,'33262B',9);drift(c,t,'F6EBD6',30,420,820,1060,a=.7*sm((t-3)/1.5))
DV=[(0,'1F6FC4'),(170,'2F7FD0'),(330,'4490D8'),(470,'5CA3DF'),(590,'78B5E5')]
def wulin():
    return[(card(4),Cd(4,'WULINGYUAN','HUNAN, CHINA')),(408.8,Q(u_rise)),(415.2,Q(u_num,dict(x=1110,g=flat(1040),s=.17,pose=P(head=-.3)),sh=False)),
    (423.25,Q(u_ledge,dict(x=400,w=(0,240,-.5,1.4),g=flat(726),s=1.05,pose=P(head=(0.,(1.6,.6,.12)),gaze=(1,.5),bl=(1.,3.3)),wind=(-90,30)),z=zin(1.08,1,5))),
    (428.4,Q(u_form)),(440.3,Q(u_fall,dict(x=160,w=(0,620,-.8,3.6),g=flat(925),s=.85,pose=P(head=-.14,gaze=(1,-.7),bl=(1.,3.))))),(444.5,Q(u_city)),(449.1,Q(u_one)),
    (455.65,Q(lambda c,t,cam,s:(wuling(c,(2200+20*t,0),t,1,GOLD),pillar(c,960,1500,740,460,14)),dict(x=860,g=flat(758),s=.95,pose=P(arm=(58,-165),arm2=(-60,-155),head=-.12,smile=1.,bl=(1.,)),wind=(-130,10)),z=zin(1.25,1.,3))),
    (458.6,Q(u_sink))]
SH=grand()+lencois()+wulin()
