from land import *
from sea import hill
import glob
def cam_(c,z,x,y,sx=W/2,sy=H/2):c.translate(sx,sy);c.scale(z,z);c.translate(float(-x),float(-y))
def bl(t,*T):return max([0]+[1-abs(t-q)/.09 for q in T])
def crossed(c,x,y,s,t,h='FF4B3E'):
    a,b=sm(t/.12),sm((t-.10)/.12)
    for k,(p,q) in((a,((-1,-1),(1,1))),(b,((1,-1),(-1,1)))):
        if k>0:c.drawPath(tube([[x+p[0]*s,y+p[1]*s],[x+lerp(p[0],q[0],k)*s,y+lerp(p[1],q[1],k)*s]],s*.13),pt(h))
def zz(c,p,w,h,n=9,step=0):pass
# ---------------------------------------------------------------- mirror world (Uyuni)
DAY=[(0,'3E9FE0'),(130,'62B6EA'),(260,'8ACBF0'),(380,'B4E0F5'),(480,'DDF2F7')]
SUN=[(0,'4B4FA8'),(130,'7F63B8'),(250,'C878B0'),(360,'F79C93'),(460,'FFCB8E')]
def halfsky(c,t,S,mt=1.,cl='FFFFFF',hor=540,mh='5E7FC0'):
    c.save();c.clipRect(skia.Rect.MakeLTRB(-2200,-1500,W+1500,hor));c.drawRect(skia.Rect.MakeLTRB(-2200,-1500,W+1500,hor),pt(S[0][1]))
    for y,h in S[1:]:c.drawRect(skia.Rect.MakeLTRB(-2200,y,W+1500,hor),pt(h))
    g=np.random.default_rng(12)
    for i,(x,y,s) in enumerate(((300,330,210),(760,190,150),(1240,270,250),(1700,400,190),(60,470,120),(1010,470,110),(1480,90,140),(-420,300,230),(-900,420,170),(-1300,250,200),(2200,300,210))):cloud(c,x+t*9,y,s,cl,1,i+3)
    if mt>0:
        x=np.arange(-2200,W+201,20.);c.drawPath(poly(np.concatenate([np.stack([x,hor-30-np.maximum(0,34*np.sin(x*.0042+1)+20*np.sin(x*.0111)+9*np.sin(x*.031))],1),[[W+1500,hor],[-2200,hor]]])),pt(mh,mt))
    c.restore()
def mirror(c,t,S,mt=1.,line=1.,cl='FFFFFF',tint=('1E5FB0',.16),mh='5E7FC0'):
    halfsky(c,t,S,mt,cl,mh=mh);c.save();c.translate(0,1080);c.scale(1,-1);halfsky(c,t,S,mt,cl,mh=mh);c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-2200,540,W+1500,2000),pt(tint[0],tint[1]*line))
    for i in range(9):y=575+i*i*7.;w=160+60*i;x=(i*517+t*20)%2300-200;c.drawPath(tube([[x-w,y],[x,y+2],[x+w,y]],[.5,1.6+.3*i,.5],10),pt('FFFFFF',.35*line))
    if line>0:c.drawRect(skia.Rect.MakeXYWH(-2200,537,W+4000,5),pt('FFFFFF',.75*line))
def rings(c,m,t,y,n=3):
    for k in(0,1):
        X=m.d(t);j=math.floor(X/LC+k/2)
        for q in range(j-2,j+1):
            Xs=(q-k/2)*LC
            if Xs<0:continue
            lo,hi=-2.,t
            for _ in range(18):
                e=(lo+hi)/2
                if m.d(e)<Xs:lo=e
                else:hi=e
            a=t-hi
            if 0<=a<1.5:
                for r in range(2):
                    R=(a-r*.22)*190*m.s
                    if R>4:c.drawPath(ell(m.wx(Xs+BE*LC/2),y,R,R*.16),ln('FFFFFF',3.4*m.s*(1-a/1.5)+.3,.75*(1-a/1.5)))
def ufo(c,x,y,s,t,k):
    c.save();c.translate(x,y);c.scale(s*k,s*k);c.rotate(5*sin(t*4))
    for w,a in((60,.10),(34,.2),(14,.5)):c.drawPath(ell(0,10,180,44),ln(CY,w,a))
    c.drawPath(poly([(-70,40),(70,40),(150,330),(-150,330)]),pt(CY,.22+.08*sin(t*22)));fill(c,ell(0,-26,82,70),'BDF3FA',14,.2);fill(c,ell(0,12,180,46),'8E7BEA',12,.28);fill(c,ell(0,22,120,22),'5B49B8',5,.3)
    for i in range(5):c.drawCircle(-120+i*60,18+(12 if i%4 else 4),10,pt(YE if int(t*8+i)%2 else 'FF5B9A'))
    c.restore()
def spark(c,x,y,t,h,n=14,R=230,seed=0):
    if not 0<t<.8:return
    g=np.random.default_rng(seed);e=1-(1-t/.8)**3
    for i in range(n):a=2*pi*i/n+g.uniform(-.1,.1);r=R*e*g.uniform(.75,1.1);p=np.array([x+cos(a)*r,y+sin(a)*r]);q=np.array([x+cos(a)*r*.72,y+sin(a)*r*.72]);[c.drawPath(poly([q,p],False),ln(h,w,al*(1-t/.8))) for w,al in((20,.25),(7,1))]
class A:
    def __init__(s,D):
        s.m=Man(-360,walk(0,1330,-1.2,5.0),lambda x:640.,1.0,pose=lambda t:dict(head=-.20*sm((t-6.0)/.4)*(1-sm((t-8.2)/.3))-.02,gaze=(1,-.9*sm((t-6.0)/.3)*(1-sm((t-8.2)/.3))),blink=bl(t,1.2,3.8,7.35),arm=None if t<7.5 else (45,-95-20*sm((t-7.5)/.3)),arm2=None),wind=(-60,50),warm=1.2).run(D)
    def draw(s,c,t,i):
        r=sm((t-3.0)/1.5);x=s.m.wx(s.m.d(t));xx=lerp(x,960,r);c.save();c.translate(W/2,H/2);z=lerp(1.9,1.0,r)+.03*sm((t-5)/4);c.rotate(180*(1-r));c.scale(z*(1 if r>=.5 else 1),z);c.translate(-xx,-lerp(850,540,r));
        c.save();c.translate(0,0);mirror(c,t,DAY)
        c.restore();f=s.m.F[i]
        u=t-5.75;k=sm(u/.5)*(1-back((t-7.2)/.25) if t>7.2 else 1);ux,uy=1420+(1-sm(u/.7))*900,250+12*sin(t*3)
        def world(c):
            man.draw(c,f,s.m)
            if u>0 and k>0:ufo(c,ux,uy,1.0,t,k)
            for q,(sx,sy,h) in enumerate(((560,260,YE),(1350,330,'FF5B9A'),(980,150,CY))):spark(c,sx,sy,t-7.42-.17*q,h,seed=q)
        c.save();c.translate(0,1280);c.scale(1,-1);c.saveLayerAlpha(None,190);world(c);c.restore();c.restore();rings(c,s.m,t,640);world(c)
        if u>0 and t<7.5:crossed(c,1420,260,150,t-6.85)
        c.restore()
# ---------------------------------------------------------------- Earth
LAND=[[(-17,15),(-16,28),(-6,35),(10,37),(20,32),(32,31),(37,20),(43,12),(51,11),(41,-2),(40,-15),(34,-25),(27,-34),(18,-34),(12,-18),(9,-2),(8,5),(-8,5)],[(-81,-4),(-77,8),(-62,11),(-50,2),(-35,-7),(-39,-18),(-48,-27),(-57,-37),(-66,-46),(-69,-54),(-75,-48),(-71,-30),(-71,-18)],[(-165,62),(-156,71),(-125,70),(-95,70),(-80,63),(-94,58),(-82,52),(-78,60),(-64,58),(-56,50),(-70,43),(-76,36),(-81,30),(-81,25),(-84,30),(-97,27),(-96,19),(-88,21),(-88,16),(-78,8),(-84,10),(-95,15),(-106,22),(-114,31),(-124,42),(-127,51),(-140,60),(-155,58)],[(-9,38),(-9,43),(-1,44),(-2,49),(8,54),(12,56),(18,55),(22,60),(18,62),(12,57),(6,60),(14,68),(28,71),(45,67),(70,73),(105,77),(140,73),(178,68),(162,60),(158,53),(142,58),(136,46),(122,38),(122,30),(110,20),(106,10),(100,8),(98,17),(88,22),(80,14),(77,8),(72,20),(60,25),(56,27),(58,22),(45,13),(36,28),(35,36),(27,37),(22,38),(18,41),(12,44),(16,39),(3,43),(-1,37)],[(114,-22),(122,-17),(131,-12),(137,-13),(142,-11),(146,-19),(153,-27),(149,-37),(139,-36),(130,-32),(116,-34)],[(-55,60),(-45,60),(-22,70),(-20,81),(-50,82),(-68,77),(-54,70)]]
def globe(c,x,y,R,lon0,lat0=14,oc='2B9BE0'):
    for w,a in((R*.30,.08),(R*.18,.14),(R*.07,.3)):c.drawCircle(x,y,R,ln(CY,w,a))
    def ex(c):
        for L in LAND:
            p=spline(L,160,True);lo,la=np.radians(p[:,0]-lon0),np.radians(p[:,1]);b=math.radians(lat0);X=np.cos(la)*np.sin(lo);Y=np.sin(la)*cos(b)-np.cos(la)*np.cos(lo)*sin(b);Z=np.sin(la)*sin(b)+np.cos(la)*np.cos(lo)*cos(b)
            if (Z>0).sum()<3:continue
            q=np.hypot(X,Y)+1e-6;k=np.where(Z<0,1.04/q,1.);P=np.stack([x+X*k*R,y-Y*k*R],1);c.drawPath(poly(P),pt('6CCB6B'))
        for i in range(7):a=i*1.9+lon0*-.02;cx=x+R*1.2*sin(a);cy=y+R*(-.7+.23*i);c.drawPath(tube([[cx-R*.25,cy],[cx,cy-6],[cx+R*.22,cy+3]],[R*.02,R*.05,R*.02],12),pt('FFFFFF',.85))
    fill(c,ell(x,y,R),oc,0,0,extra=ex);c.save();c.clipPath(ell(x,y,R),skia.ClipOp.kIntersect,True);q=skia.Path();q.setFillType(skia.PathFillType.kInverseWinding);q.addCircle(x-R*.16,y-R*.14,R*1.02);c.drawPath(q,pt('14204A',.33));c.restore()
def stars(c,t,n=150,seed=3):
    g=np.random.default_rng(seed)
    for i in range(n):x,y,r=g.uniform(0,W),g.uniform(0,H),g.uniform(1,3.6);c.drawCircle(x,y,r*(.8+.3*sin(t*4+i)),pt('FFFFFF',.5+.4*sin(t*3+i*1.7)))
class C:
    def __init__(s,D):s.D=D
    def draw(s,c,t,i):
        c.drawPaint(pt('10173A'));c.drawPath(ell(500,300,900,420,.4),pt('1B2352'));c.drawPath(ell(1500,860,800,340,-.3),pt('1B2352'));stars(c,t);k=back(t/.5);z=1+1.6*sm((t-1.9)/.9)**2;globe(c,960,560,(340+14*t)*k*z,-40+34*t)
# ---------------------------------------------------------------- flipbook with small views of the places
def v_arch(c):
    sky(c,[(0,'F2A65E'),(250,'F7BE7C'),(480,'FCD9A2')]);fill(c,smooth([(300,1100),(330,620),(520,330),(900,240),(1300,300),(1560,560),(1620,1100),(1240,1100),(1180,740),(960,560),(760,720),(700,1100)],160),'C8502E',40,.25);c.drawRect(skia.Rect.MakeXYWH(-10,930,W+20,300),pt('E08A4E'))
def v_terr(c):
    sky(c,[(0,'7CC4EA'),(260,'A9DBF2')])
    for i in range(6):
        y=360+i*130;x0=900-i*190;P=smooth([(x0,y),(x0+300,y-26),(W+300,y-40),(W+300,y+260),(x0+60,y+240)],80);fill(c,P,'FFFFFF',12,.12);c.drawPath(smooth([(x0+60,y+16),(x0+360,y-6),(W+260,y-14),(W+260,y+40),(x0+240,y+52)],70),pt('57C7DB'))
def v_spring(c):
    c.drawPaint(pt('B98A5E'))
    for r,h in((640,'C4552B'),(560,'EE8A2E'),(480,'FFC83D'),(410,'8FD06A'),(350,'3FC1C0'),(270,'1F86D6'),(150,'1457A8')):a=np.linspace(0,2*pi,40,endpoint=False);c.drawPath(smooth(np.stack([960+np.cos(a)*r*1.35*(1+.05*np.sin(a*5+r)),560+np.sin(a)*r*.8*(1+.05*np.sin(a*7+r))],1),160),pt(h))
def v_lag(c):
    c.drawPaint(pt('F5EBD8'))
    for i in range(7):y=90+i*170;x=(i*430)%1500;c.drawPath(smooth([(x,y),(x+300,y-60),(x+700,y-20),(x+820,y+50),(x+420,y+70),(x+120,y+50)],70),pt('37B7D8' if i%2 else '1F93C8'));c.drawPath(poly(spline([(-50,y+100),(500,y+60),(1200,y+130),(2000,y+80)],40),False),ln('DCCBAA',16))
def v_pill(c):
    sky(c,[(0,'BFE0DC'),(300,'D6ECE2'),(520,'EAF6EC')])
    for i,(x,h,w,k) in enumerate(((250,640,150,.5),(620,820,170,.3),(1500,760,190,.35),(960,900,200,0),(1780,600,160,.1),(1240,560,140,.1))):
        fill(c,smooth([(x-w/2,1150),(x-w*.42,1080-h),(x,1050-h),(x+w*.45,1090-h),(x+w/2,1150)],60),mixc('A98B6B','D6ECE2',k),18,.25)
        for j in range(6):c.drawCircle(x-w*.45+j*w*.18,1068-h-10*(j%2),w*.17,pt(mixc('3E8F5A','D6ECE2',k)))
    for y in(760,930):c.drawPath(tube([[-50,y],[600,y-20],[1300,y+20],[2000,y]],[40,60,50,60],40),pt('FFFFFF',.75))
def tree(c,x,y,s,h,seed=1,n=4):
    g=np.random.default_rng(seed)
    def br(p,a,L,r,k):
        q=p+np.array([cos(a),sin(a)])*L;c.drawPath(tube([p,(p+q)/2+g.normal(0,L*.07,2),q],[r,r*.8,r*.6],10),pt(h))
        if k:
            for d in(-1,1)[:2]:br(q,a+d*g.uniform(.3,.7),L*g.uniform(.6,.8),r*.6,k-1)
    br(np.array([x,y],float),-pi/2+g.normal(0,.1),s*.4,s*.07,n)
def v_dead(c):
    sky(c,[(0,'2F7FD0'),(300,'4C97DC')]);fill(c,poly(spline([(-50,700),(500,380),(1100,560),(1700,330),(2000,480),(2000,1200),(-50,1200)],90)),'E8743B',60,.28,light=np.array([-.8,-.6]));c.drawRect(skia.Rect.MakeXYWH(-10,800,W+20,300),pt('F3EBDD'));[tree(c,x,y,s,'33262B',k) for x,y,s,k in((520,960,430,2),(1280,900,330,5),(1640,1000,480,9))]
def v_drag(c):
    sky(c,[(0,'8FD3EC'),(300,'BCE6F0'),(560,'E7F3E6')]);c.drawPath(poly(spline([(-50,860),(500,760),(1200,840),(2000,740),(2000,1200),(-50,1200)],60)),pt('C7A878'))
    for x,y,s in((900,900,1.),(1560,860,.6),(330,850,.5)):
        c.drawPath(tube([[x,y+30],[x+6*s,y-200*s]],[46*s,34*s]),pt('9A7A62'))
        for a in np.linspace(-1.05,1.05,7):c.drawPath(tube([[x,y-190*s],[x+sin(a)*260*s,y-200*s-cos(a)*200*s]],[22*s,12*s],8),pt('9A7A62'))
        fill(c,smooth([(x-390*s,y-300*s),(x-280*s,y-420*s),(x,y-480*s),(x+280*s,y-420*s),(x+390*s,y-300*s),(x+200*s,y-330*s),(x,y-345*s),(x-200*s,y-330*s)],80),'3F9A5F',24*s,.25)
def v_hood(c):bisti(c,(200,0),1);[hoodoo(c,x,960,h,w,k) for x,h,w,k in((960,640,380,3),(1500,420,260,5),(420,460,250,8))];ground(c,(0,0),lambda x:930.)
def v_logo(c):
    c.drawPaint(pt('FFF8E8'));
VIEWS=[v_hood,v_drag,v_arch,v_spring,v_dead,v_pill,v_terr,v_lag]
class Dd:
    def __init__(s,D):
        sf=skia.Surface(W,H);s.im=[]
        for v in VIEWS:q=sf.getCanvas();q.save();v(q);q.restore();s.im.append(sf.makeImageSnapshot())
    def draw(s,c,t,i):
        c.drawPaint(pt(NV));stars(c,t,60,8);n=len(s.im);st,dt=.62,.37;z=.64;w,h=W*z,H*z
        c.save();c.translate(W/2-w*.5+190*(1-0),H/2-h/2+10+(1-back(t/.4))*900);k=min(n,max(0,int((t-st)/dt)+1));u=(t-st-(k-1)*dt)/.36
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-16,-22,w+44,h+44),18,18),pt('0B1230'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-10,-16,w+30,h+32),14,14),pt('E9DFC8'))
        for j in range(5):c.drawRect(skia.Rect.MakeXYWH(0,0,w+16-j*3,h+12-j*2),pt('FFF8E8' if j%2 else 'D9CDB2'))
        def pg(c,j):
            if j<n:c.drawImageRect(s.im[j],skia.Rect.MakeWH(w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
            else:c.drawRect(skia.Rect.MakeWH(w,h),pt('FFF8E8'))
        pg(c,k)
        if k>0 and 0<u<1:
            sf=skia.Surface(int(w),int(h));pg(sf.getCanvas(),k-1);th=pi*u;x=w*cos(th);p=.16*sin(th)*h;M=skia.Matrix();M.setPolyToPoly([skia.Point(0,0),skia.Point(w,0),skia.Point(w,h),skia.Point(0,h)],[skia.Point(0,0),skia.Point(x if abs(x)>4 else 4,-p),skia.Point(x if abs(x)>4 else 4,h+p),skia.Point(0,h)]);c.save();c.concat(M)
            if x>0:c.drawImage(sf.makeImageSnapshot(),0,0);c.drawRect(skia.Rect.MakeWH(w,h),pt('0B1230',.22*sin(th)))
            else:c.drawRect(skia.Rect.MakeWH(w,h),pt('F1E7D0'))
            c.restore()
        for j in range(9):c.drawPath(ell(0,40+j*(h-80)/8,17,11),ln('C9D2E6',7))
        c.restore();q=t-3.45
        if q>0:e=back(q/.45);c.save();c.translate(1160,540);c.scale(e*(1+.035*q),e*(1+.035*q));c.rotate(1.6*sin(q*2.6));logo(c,-40,0,1.55,q);c.restore()
class Dm:
    def __init__(s,D):s.m=Man(1230,walk(0,1500,-.3,D+.8),lambda x:660.,.34,-1,pose=lambda t:dict(),wind=(-60,40)).run(D)
    def draw(s,c,t,i):
        k=1-sm((t-1.7)/2.0);c.save();cam_(c,1.12-.022*t,960,540);mirror(c,t+20,SUN,k,k,'FFD9C7',('5B3FA0',.14),'7A5FB0');c.drawCircle(1500,430,60,pt('FFF1C4'));c.drawCircle(1500,650,60,pt('FFF1C4',.85));f=s.m.F[i];c.save();c.translate(0,1320);c.scale(1,-1);c.saveLayerAlpha(None,185);man.draw(c,f,s.m);c.restore();c.restore();rings(c,s.m,t,660);man.draw(c,f,s.m);c.restore()
# ---------------------------------------------------------------- number card
class Card:
    def credit(s,c,cr,x,y):
        if not hasattr(Card,'tf'):Card.tf=skia.Typeface.MakeFromFile('../fnt/bcs.ttf')
        f=skia.Font(Card.tf,29);f.setSubpixel(True);c.drawString(cr,x-f.measureText(cr),y,f,pt('46507A'))
    def __init__(s,D,n='10',name='BISTI BADLANDS',place='NEW MEXICO, USA',num=10,credit=''):
        import json;C_=json.load(open('cred.json')) if glob.glob('cred.json') else {};credit=credit or C_.get(str(num),'')
        s.a=(n,name,place,credit);p=sorted(glob.glob(f'photos/{num:02d}-*.jpg'));s.im=skia.Image.open(p[0]) if p else None;s.real=bool(p)
        if not p and num==10:sf=skia.Surface(W,H);v_hood(sf.getCanvas());s.im=sf.makeImageSnapshot()
    def draw(s,c,t,i):
        n,name,place,cr=s.a;c.drawPaint(pt(YE))
        for j in range(-3,16):c.drawPath(poly([(j*190+t*26,-20),(j*190+80+t*26,-20),(j*190-420+t*26,1100),(j*190-500+t*26,1100)]),pt('F9BE28'))
        k=back((t-.35)/.4)
        if k>0:c.save();c.translate(445,470);c.scale(k,k);c.rotate(-4);text(c,n,20,300,860,dk(YE,.5),.45);text(c,n,0,280,860,NV);c.restore()
        e=sm((t-.55)/.4)
        if e>0 and s.im:
            c.save();c.translate(1330,470+(1-e)*900);c.rotate(3.2+(1-e)*14+.4*sin(t*1.2));w,h=960,620;c.drawRect(skia.Rect.MakeXYWH(-w/2+14,-h/2+18,w,h+60),pt(NV,.25));c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h+60),pt('FFFFFF'));iw,ih=s.im.width(),s.im.height();aw,ah=w-48,h-40;zz_=min(iw/aw,ih/ah)/(1.03+.02*t);sw,sh_=aw*zz_,ah*zz_;c.drawImageRect(s.im,skia.Rect.MakeXYWH((iw-sw)/2,(ih-sh_)/2,sw,sh_),skia.Rect.MakeXYWH(-aw/2,-h/2+24,aw,ah),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
            if s.real:text(c,'REAL PHOTO',-aw/2,h/2+38,38,NV,al='l');s.credit(c,cr,aw/2,h/2+37)
            c.restore()
        e=sm((t-.9)/.35)
        if e>0:x=-1500*(1-e);c.save();c.translate(x,0);c.drawPath(poly([(0,868),(1130,868),(1080,1032),(0,1032)]),pt(NV));text(c,name,90,948,104,'FFFFFF',al='l');text(c,place,92,1008,50,CY,al='l',w=600);c.restore()
# ---------------------------------------------------------------- 10 Bisti
NM=[(-109.05,37),(-103.,37),(-103.05,32),(-106.62,32),(-106.53,31.78),(-108.21,31.78),(-108.21,31.33),(-109.05,31.33)]
class F1:
    def __init__(s,D):s.m=Man(1690,lambda t:snap(90),lambda x:1130.,1.75,-1,pose=lambda t:dict(arm=(70*sm((t-1.0)/.5)+10,-20-95*sm((t-1.0)/.5)),head=-.08,gaze=(1,-.5),blink=bl(t,.8,2.5),lean=.02),wind=(-14,70)).run(D)
    def draw(s,c,t,i):
        c.save();cam_(c,1.0+.02*t,900,520);c.drawPaint(pt('F6E7C6'));K=128;cx=lambda lo:780+(lo+106.03)*K*.81;cy=lambda la:560-(la-34.17)*K
        for lo in range(-120,-90,2):c.drawPath(poly([(cx(lo),-10),(cx(lo),1100)],False),ln('EAD6AC',3))
        for la in range(28,42,2):c.drawPath(poly([(-10,cy(la)),(1930,cy(la))],False),ln('EAD6AC',3))
        P=np.array([(cx(a),cy(b)) for a,b in NM]);k=back(t/.45);c.save();c.translate(780,560);c.scale(k,k);c.translate(-780,-560);q=poly(P);q2=skia.Path(q);q2.offset(16,20);c.drawPath(q2,pt('C9AE79'));fill(c,q,'F2A65E',0,0,extra=lambda c:[c.drawPath(poly(spline([(300,y),(700,y-60),(1000,y+40),(1300,y-20)],30),False),ln('EB9447',46)) for y in(330,560,800,1000)]);c.drawPath(q,ln('FFFFFF',9));text(c,'NEW MEXICO',800,640,118,'FFFFFF');text(c,'USA',800,720,64,'FFF1D6');c.restore()
        px,py=cx(-108.25),cy(36.27);u=t-.9
        if u>0:
            y=py-(1-min(1,u/.28)**2)*500;[c.drawPath(ell(px,py,60*q_,22*q_),ln('FFFFFF',5,1-q_/2.2)) for q_ in(((u-.28)*2.2)%2.2,) if u>.28];c.drawPath(smooth([(px,y),(px-44,y-70),(px-30,y-122),(px,y-136),(px+30,y-122),(px+44,y-70)],60),pt('FF4B3E'));c.drawCircle(px,y-84,18,pt('FFFFFF'))
        label(c,'BISTI',px+170,py-84,t-1.45,70);man.draw(c,s.m.F[i],s.m);c.restore()
class F2:
    def __init__(s,D):s.g=lambda x:900+16*sin(x*.004);s.m=Man(250,walk(0,1500,-1,D+1),s.g,.62,pose=lambda t:dict(blink=bl(t,1.5))).run(D)
    def draw(s,c,t,i):
        cam=(60*t,0);bisti(c,(cam[0]*2.2,0),t);ground(c,cam,s.g);c.save();c.translate(-cam[0],0);f=s.m.F[i];sh(c,s.m.wx(f['X']),s.g(s.m.wx(f['X']))+4,52);dust(c,s.m,t,0,s.g);man.draw(c,f,s.m);c.restore()
HS=[(1500,430,250,3),(1880,600,320,8),(2260,330,240,5),(2560,520,280,12),(2950,680,330,15),(3330,420,260,21)]
class G:
    def __init__(s,D):s.g=lambda x:930-150*sm((x-300)/800)+130*sm((x-1150)/420);s.m=Man(330,walk(0,1700/1.0,-.8,D-.4),s.g,1.0,pose=lambda t:dict(head=-.16*sm((t-2.2)/.8),gaze=(1,-.6*sm((t-2)/.6)),blink=bl(t,1.7,3.9))).run(D)
    def draw(s,c,t,i):
        f=s.m.F[i];x=s.m.wx(f['X']);cam=(x-520+260*sm((t-1.5)/2.5),(s.g(x)-900)*.6);bisti(c,(cam[0],cam[1]*.5),t)
        c.save();c.translate(-cam[0]*.62+200,-cam[1]*.6)
        for q,(a,h,w,k) in enumerate(HS):hoodoo(c,a*.62+260*q-100,880,h*.55,w*.55,k+30,1,mixc('8A5A44','CDBBAA',.45),[mixc(z,'E0D0B2',.45) for z in('E8D9BC','CDB79C','E8D9BC','B7A29B','DCC9A8')])
        c.restore();c.save();c.translate(-cam[0],-cam[1])
        for a,h,w,k in HS:hoodoo(c,a,s.g(a)+14,h,w,k)
        c.restore();ground(c,cam,s.g);c.save();c.translate(-cam[0],-cam[1]);sh(c,x,s.g(x)+5,78);dust(c,s.m,t,0,s.g);man.draw(c,f,s.m);c.restore()
class Hh:
    def __init__(s,D):s.m=Man(470,walk(0,200,-.8,.9),lambda x:980.,.62,pose=lambda t:dict(head=-.42*sm((t-.3)/.7),gaze=(1,-.9),arm2=None),wind=(-50,60)).run(D)
    def draw(s,c,t,i):
        y=-900*sm((t-.35)/1.35);c.save();c.save();c.translate(0,-y*.25);bisti(c,(400,0),t,cl=False);c.restore();clouds(c,t,y0=60-y*.22,n=6,seed=9);c.translate(0,-y)
        hoodoo(c,1650,1010,1120,430,7);hoodoo(c,900,1010,1500,400,11);ground(c,(0,0),lambda x:980.);sh(c,s.m.wx(s.m.d(t)),984,56);man.draw(c,s.m.F[i],s.m);c.restore()
def handhat(k):
    def h(c,h1,h2):c.save();c.translate(float(h1[0])-20,float(h1[1]));c.rotate(-14*k);c.translate(0,62);man.hat(c,LIGHT,man.C);c.restore()
    return h
class I_:
    def __init__(s,D):
        def ps(t):
            a=sm((t-2.1)/.45);b=sm((t-2.6)/.4);e=sm((t-4.5)/.4);return dict(head=-.10+.10*b,gaze=(1,-.4),arm=(lerp(20,44,a)+6*b,lerp(-20,-172,a)-62*b*(1-e)) if t>1.95 else None,hat=1 if t>2.55 else 0,blink=bl(t,1.3,3.3),smile=.6+.6*b)
        s.m=Man(260,walk(0,430,-.6,1.5),lambda x:1000.,1.7,pose=ps,wind=(-60,70)).run(D)
    def draw(s,c,t,i):
        c.save();cam_(c,1+.02*t,960,560);bisti(c,(700,0),t);hoodoo(c,1390,1030,640,560,14);ground(c,(500,0),lambda x:1000.);c.save();sh(c,s.m.wx(s.m.d(t)),1006,130);dust(c,s.m,t,0,lambda x:1000.);f=s.m.F[i];b=sm((t-2.6)/.4);man.draw(c,f,s.m,hold=handhat(b) if f['P']['hat'] else None);c.restore();c.restore()
LAY=[('CDB79C',120,1),('A89AA6',84,0),('E8D9BC',130,1),('8E8296',74,0),('D8C3A0',120,1),('6F4A3E',92,1)]
class J:
    def __init__(s,D):s.m=Man(1690,walk(0,70,-.5,.6),lambda x:930.,1.0,-1,pose=lambda t:dict(head=-.05-.12*sm(t-1),gaze=(1,-.3),arm=(66,-95) if t>3.6 else None,blink=bl(t,2.2,4.5)),wind=(-20,70)).run(D)
    def draw(s,c,t,i):
        c.save();cam_(c,1.0+.022*t,900,620);bisti(c,(1200+14*t,0),t);ground(c,(900,0),lambda x:930.);y=940.;hit=0
        for j,(h,th,sand) in enumerate(LAY):
            u=(t-.25-j*.42)/.34
            if u<=0:break
            yy=y-th-(1-min(1,u)**2)*(700+y*.2);x0,x1=260+10*sin(j*3),1290+14*sin(j*5);g=np.random.default_rng(j)
            def ex(c,h=h,yy=yy,th=th,sand=sand,g=g):
                for q in range(46 if sand else 9):
                    if sand:c.drawCircle(g.uniform(x0,x1),yy+g.uniform(8,th),g.uniform(2,5),pt(dk(h,.16)))
                    else:a=g.uniform(x0,x1-200);b=yy+g.uniform(12,th-8);c.drawPath(tube([[a,b],[a+g.uniform(90,240),b+3]],3),pt(dk(h,.18)))
            fill(c,smooth([(x0,yy),(400,yy-7),(800,yy+5),(x1-60,yy-4),(x1,yy+6),(x1+6,yy+th),(800,yy+th+6),(x0-6,yy+th)],120),h,10,.16,extra=ex)
            if 1<u<1.8:
                for q in range(8):a=(u-1)*.34;c.drawCircle(x0+q*150+30*sin(q*5),y-a*60,10+60*a,pt('FFFFFF',.55*(1-(u-1)/.8)))
            y-=th
        sh(c,s.m.wx(s.m.d(t)),934,80);man.draw(c,s.m.F[i],s.m);label(c,'SANDSTONE',600,215,t-4.25,82,tail=(60,250));label(c,'MUDSTONE',1060,215,t-5.05,82,tail=(-40,355));c.restore()
def rain(c,t,k,xc=None,cw=0,yt=0,seed=5,h='EAF7FF',gy=950):
    g=np.random.default_rng(seed)
    for i in range(int(190*k)):
        x0,sp,L=g.uniform(-100,2200),g.uniform(1500,2100),g.uniform(34,70);y=(g.uniform(0,1300)+t*sp)%1300-100;x=x0-y*.16;lim=yt+20 if xc is not None and abs(x-xc)<cw else gy+g.uniform(0,80)
        if y<lim:c.drawPath(poly([(x,y-L),(x-L*.16,min(y,lim))],False),ln(h,3.2,.75))
        elif y<lim+130:u=(y-lim)/130;[c.drawCircle(x+q*18*u,lim-16*sin(pi*u),2.6,pt(h,.8*(1-u))) for q in(-1,1)]
STORM=[(0,'5F7F9C'),(170,'7593AA'),(330,'92AAB8'),(470,'B3C2C6'),(590,'D3D6CF')]
class K:
    def __init__(s,D):s.m=Man(-330,walk(0,925,6.2,9.0),lambda x:950.,1.0,pose=lambda t:dict(lean=.05+.16*(1-sm((t-8.6)/.4)),head=.12*(1-sm((t-8.8)/.4))-.22*sm((t-9.2)/.4),gaze=(1,-.7*sm((t-9.2)/.3)),arm=(40,-150) if t<8.7 else None,blink=bl(t,9.1,10.0),smile=.3+.7*sm(t-9)),wind=(-90,60)).run(D)
    def draw(s,c,t,i):
        r=sm((t-.4)/.6)*(1-.0*t);S=lerpsky(BIS['sky'],STORM,r);bisti(c,(1500,0),t,S=S,cl=False);clouds(c,t,60,110,mixc('FFFFFF','6E8296',r),1,8,4,s0=230);e=sm((t-1.2)/7.6);z=1+.05*t/10;c.save();cam_(c,z,960,640)
        w,h=880,640;X=1010
        hoodoo(c,170,970,360,330,22,e);hoodoo(c,1800,970,440,360,25,e)
        cw=w*.5*lerp(1,1.18,e);hoodoo(c,X,975,h,w,31,e,ck=1);ground(c,(1200,0),lambda x:950.)
        if 1.2<t<9:                                       # crumbs of the soft layers fall and wash away
            u,rr=stem(w*.5,h,31,e);g=np.random.default_rng(3)
            for q in range(26):
                a=(t*1.4+g.uniform(0,1))%1;b=g.integers(4,20);sd=g.choice([-1,1]);x=X+sd*(rr[b]+10+60*a);y0=975-h+u[b]*h;y=min(948,y0+520*a*a);c.drawCircle(x,y,g.uniform(4,10),pt('CDB79C',min(1,3*(1-a))))
        for q in range(5):                                # wind
            a=(t*.55+q*.21)%1;x=-300+a*2600;y=420+q*105+20*sin(q*7);c.drawPath(poly(spline([(x-260,y),(x-90,y-14),(x+60,y+10),(x+200,y-6)],24),False),ln('FFFFFF',6,.5*sin(pi*a)))
        f=s.m.F[i];x=s.m.wx(f['X']);sh(c,x,955,78);man.draw(c,f,s.m);rain(c,t,r,X,cw,975-h-100);c.restore()
        label(c,'HARD LAYER',330,170,(t-4.4) if t<8.6 else -1,76,tail=(330,18));label(c,'SOFT LAYERS',1590,560,(t-5.9) if t<8.6 else -1,76,tail=(-380,40))
class L_:
    def __init__(s,D):s.m=Man(100,walk(0,330/.6,-.6,1.6),lambda x:940.,.6,pose=lambda t:dict(head=-.25*sm((t-1)/.5),gaze=(1,-.6)),wind=(-40,60)).run(D)
    def draw(s,c,t,i):
        S=[(0,'171C4E'),(190,'232A68'),(360,'343A82'),(500,'4D4C98'),(600,'6A5DAA')];sky(c,S);stars(c,t,70,5);hill(c,(0,0),1,720,'3C3778',50,1.);hill(c,(0,0),1,820,'2E2B66',40,2.7);cs=[mixc(z,'2A2A6A',.62) for z in('E8D9BC','CDB79C','E8D9BC','B7A29B','DCC9A8')]
        for q,(x,h,w,k) in enumerate(((760,430,270,3),(1180,560,330,8),(1620,400,280,5))):hoodoo(c,x,960,h,w,k,1,'4B3560',cs,glow=sm((t-.3-.22*q)/.25)*(.86+.14*sin(t*9+q)))
        ground(c,(0,0),lambda x:940.,'3A3676',peb=False);man.draw(c,s.m.F[i],s.m);u=t-1.9
        if u>0:
            k=back(u/.35)*(1 if u>.45 or int(u*30)%3 else .92);f=font(210);w=f.measureText('HOODOOS');c.save();c.translate(1190,250);c.scale(k,k)
            for wd,a in((44,.12),(26,.2),(12,.6)):c.drawString('HOODOOS',-w/2,60,f,ln('FF4FA0',wd,a))
            c.drawString('HOODOOS',-w/2,60,f,pt('FFF0F7'));c.restore()
class M_:
    def __init__(s,D):
        def ps(t):
            a=sm((t-.15)/.6)*(1-sm((t-1.35)/.7));b=sm((t-1.35)/.7);return dict(crouch=1.42*a,lean=.05+.85*a,head=.12*a+.10*b,gaze=(1,.8),arm=(lerp(lerp(30,96,a),84,b),lerp(lerp(-30,30,a),-78,b)) if t>.1 else None,arm2=(40,-10+20*a),blink=bl(t,1.2,3.4),smile=.8)
        s.m=Man(640,lambda t:snap(90),lambda x:1010.,1.75,pose=ps,wind=(-60,70)).run(D);s.h=[]
        for f in s.m.F:h=f['hip']+f['R']@np.asarray(f['P']['arm'] or (30,-30),float);s.h.append(np.array([s.m.wx(f['X'])+h[0]*1.75,h[1]*1.75]))
    def draw(s,c,t,i):
        c.save();cam_(c,1.02+.012*t,960,560);bisti(c,(2300,0),t);hoodoo(c,1660,1050,560,340,41);ground(c,(2000,0),lambda x:1010.,seed=8);sh(c,s.m.wx(90),1016,150);man.draw(c,s.m.F[i],s.m);g=np.random.default_rng(2)
        for q in range(230):
            t0=2.0+q*.0095;a=t-t0
            if a>0:
                h=s.h[min(len(s.h)-1,int(t0*FPS))];x=h[0]+18+g.normal(0,7)+a*g.uniform(50,120);y=h[1]+8+900*a*a*.5+40*a;fl=1008+g.uniform(0,26);land=y>fl;x=x if not land else h[0]+18+(((fl-h[1])/450)**.5)*g.uniform(50,120)+g.normal(0,16);c.drawCircle(x,min(y,fl-abs(g.normal(0,7)) if land else y),g.uniform(2.4,5),pt(['D2B384','C09A6B','EAD7B0'][q%3]))
        c.restore()
class M2:
    def __init__(s,D):
        s.m=Man(200,lambda t:snap(90),lambda x:1120.,1.6,pose=lambda t:dict(head=-.12+.07*sin((t-3.1)*11)*(1 if 3.1<t<4.2 else 0),gaze=(1,-.7),blink=bl(t,.7,2.7),arm=(48,-118) if 1.0<t<3.0 else None),wind=(-20,70)).run(D);s.w=[]
        for q,(x,fl,cl) in enumerate(((690,1,dict(jac='C8693F',jac2='A34E2B',tro='7D4A8C',hair='2B1D2E',nopack=1,band='E8B04B')),(1130,-1,dict(jac='5E9E8E',jac2='3D7568',tro='9A5A3A',hair='3A241C',nopack=1,band='E8B04B')))):
            def ps(t,q=q):a=(t*1.7+q*.5)%1;k=sm(a/.6) if a<.6 else 1-sm((a-.6)/.12) if a<.72 else 0;return dict(arm=(70-30*k,-78-92*k),arm2=(76,-62),lean=.10-.10*k,head=-.05)
            s.w.append(Man(x,lambda t:snap(90),lambda x:800.,.95,fl,pose=ps,cols=cl,hatless=True,wind=(-12,80),seed=q+7).run(D))
    def draw(s,c,t,i):
        bisti(c,(2600,0),t);ground(c,(2600,0),lambda x:960.);man.draw(c,s.m.F[i],s.m);k=back((t-.35)/.45)*(1-sm((t-4.35)/.35))
        if k>0:
            c.save();c.translate(1220,470);c.scale(k,k);c.rotate(30*sm((t-4.35)/.35));q=skia.Path()
            for j in range(16):a=2*pi*j/16;q.addCircle(cos(a)*500,sin(a)*300,130)
            q.addOval(skia.Rect.MakeXYWH(-520,-320,1040,640));c.drawPath(q,pt('FFFFFF'));q3=skia.Path()
            for j in range(16):a=2*pi*j/16;q3.addCircle(cos(a)*500,sin(a)*300,108)
            q3.addOval(skia.Rect.MakeXYWH(-520,-320,1040,640));c.save();c.clipPath(q3,skia.ClipOp.kIntersect,True);c.translate(-960,-540);c.drawPaint(pt('E9DDF7'));[c.drawPath(poly([(200+j*300,800),(330+j*300,600-60*(j%2)),(460+j*300,800)]),pt('D3C1EC')) for j in range(6)];hoodoo(c,960,820,470,300,8,.9,'7B5AA6',('E6D6F5','CDB6E6','E6D6F5','B79BD6','D9C5EE'));c.drawRect(skia.Rect.MakeXYWH(0,800,W,400),pt('BFA7DF'))
            for q,m in enumerate(s.w):
                f=m.F[i];a=(t*1.7+q*.5)%1
                def tool(c,h1,h2,a=a):
                    v=nz(h2-np.array([0,0])*0-h1);d=np.array([.35,-.94]);e=h1+d*46;c.drawPath(tube([h1-d*14,e],5),pt('7A4A32'));n=np.array([-d[1],d[0]]);c.drawPath(tube([e-n*22,e+n*22],13),pt('6E7690'));c.drawPath(tube([h2-np.array([10,0]),h2+np.array([42,-4])],[6,4]),pt('6E7690'))
                man.draw(c,f,m,hold=tool)
                if .66<a<1:
                    u=(a-.66)/.34;g=np.random.default_rng(int(t*1.7+q*.5)*7+q);hx=m.wx(f['X'])+m.flip*110
                    for r in range(7):c.drawCircle(hx-m.flip*u*g.uniform(10,120),650-g.uniform(0,90)*u*2+260*u*u,g.uniform(4,9),pt('9C7FC4',1-u*.6))
            c.restore()
            if t>3.0:crossed(c,0,0,250,t-3.0)
            c.restore();[c.drawCircle(560+q*70,560-q*36+60,14+q*9,pt('FFFFFF',min(1,k))) for q in range(2)]
class N:
    def __init__(s,D):s.D=D
    def draw(s,c,t,i):
        P=1.62;u=(t/P)%1;j=int(t/P);day=u<.55;NG=[(0,'141A4A'),(170,'1C2458'),(330,'2A3270'),(470,'3D4488'),(590,'59589C')]
        k=sm((u-.40)/.22)*(1-sm((u-.80)/.20));S=lerpsky(BIS['sky'],NG,k);sky(c,S)
        if k>.3:c.saveLayerAlpha(None,int(255*k));stars(c,t,80,4);c.restore()
        a=u/.55 if day else (u-.55)/.45;x,y=-120+a*2160,640-470*sin(pi*a);c.drawCircle(x,y,78 if day else 58,pt('FFE27A' if day else 'F4F1FF'))
        if not day:c.drawCircle(x+24,y-14,46,pt(mixc(S[1][1],S[2][1],.5)))
        clouds(c,t*14,40,120,mixc(mixc('FFFFFF','8FA0B4',.7*max(0,sin(t*2.6-.6))),'7A7DB0',k),.95,6,4,s0=170);D_=lambda h:mixc(h,'23285F',.55*k);cam=(3100,0)
        band_hill(c,cam,.22,720,D_('CFC0B6'),62,2.4,.0021,[(q,16,D_('A79CA8')) for q in(-60,22)]);band_hill(c,cam,.42,810,D_('E0D0B2'),70,.4,.0026,[(-30,26,D_('F0E4CC')),(12,16,D_('9C8F9B'))])
        e=lerp(.12,1,min(1,t/(s.D-.6)));cs=[D_(z) for z in('E8D9BC','CDB79C','E8D9BC','B7A29B','DCC9A8')]
        for x,h,w,q in((330,430,330,51),(980,640,460,31),(1600,500,380,55)):hoodoo(c,x,980,h,w,q,e,D_('8A5A44'),cs)
        ground(c,(3000,0),lambda x:950.,D_('E3CFAC'));w=max(0,sin(t*2.6-.6))
        if w>.2:rain(c,t,w*.8)
class O:
    def __init__(s,D):s.g=lambda x:1010-250*sm((x+100)/900);s.m=Man(-60,walk(0,820/.95,-.6,3.2),s.g,.95,pose=lambda t:dict(head=-.06-.08*sm((t-3.4)/.6),gaze=(1,-.2),blink=bl(t,2.2,4.6),arm=(26,-96) if t>3.7 else None,smile=.9),wind=(-110,40)).run(D)
    def draw(s,c,t,i):
        z=lerp(1.32,1.0,sm(t/5.5));c.save();cam_(c,z,960,640);S=lerpsky(BIS['sky'],GOLD,sm(t/3));bisti(c,(60*t+600,0),t,S=S,tone=.10);c.drawCircle(1420,470+10*t,82,pt('FFF3C9'))
        band_hill(c,(60*t+600,0),.42,810,'E9C99A',70,.4,.0026,[(-74,18,'C9A08A'),(-30,26,'F6DDB0'),(12,16,'AE8A8C'),(56,20,'D9B388')],shade=10)
        g=np.random.default_rng(4)
        for q in range(11):p=.35+.06*q;x=900+q*150+g.uniform(-40,40)-60*t*p*.5+(q%3)*30;h=g.uniform(110,200)*(1+q*.14);hoodoo(c,x,870+q*13,h,h*.62,q+60,1,mixc('8A5A44','F0BFA6',.42-.04*q),[mixc(z_,'FFD9A0',.40-.02*q) for z_ in('E8D9BC','CDB79C','E8D9BC','B7A29B','DCC9A8')])
        c.drawPath(poly(spline([(700,1000),(1200,940),(1700,950),(2200,960),(2200,1300),(700,1300)],60)),pt('DDB98C'));ground(c,(0,0),s.g,'E2C093',seed=12);f=s.m.F[i];x=s.m.wx(f['X']);sh(c,x,s.g(x)+5,74);dust(c,s.m,t,0,s.g);man.draw(c,f,s.m);c.restore()
class P_:
    def __init__(s,D):s.g=lambda x:930+10*sin(x*.005);s.m=Man(120,walk(0,1500/1.25,-1,D+1.2),s.g,1.25,pose=lambda t:dict(blink=bl(t,1.),head=-.05,smile=.9)).run(D)
    def draw(s,c,t,i):
        k=sm((t-.7)/2.2);cam=(170*t,0);bisti(c,(cam[0]+500,0),t,S=lerpsky(GOLD,RED,k),tone=k);c.save();c.translate(-cam[0]*.7,0)
        for x,h,w,q in((700,430,260,3),(1500,560,330,9),(2250,470,300,5)):hoodoo(c,x,970,h,w,q,1,mixc('8A5A44','7A2C1C',k),[mixc(z,'C9552F',.75*k) for z in('E8D9BC','CDB79C','E8D9BC','B7A29B','DCC9A8')])
        c.restore();ground(c,cam,s.g,mixc('E2C093','D96F3E',k));c.save();c.translate(-cam[0],0);f=s.m.F[i];x=s.m.wx(f['X']);sh(c,x,s.g(x)+5,96);dust(c,s.m,t,0,s.g);man.draw(c,f,s.m);c.restore()
SHOTS=[(0,A),(8.72,C),(11.45,Dd),(16.05,Dm),(20.75,Card),(23.95,F1),(27.45,F2),(31.75,G),(36.72,Hh),(38.62,I_),(43.85,J),(49.62,K),(60.3,L_),(64.4,M_),(68.55,M2),(73.8,N),(78.4,O),(85.2,P_),(89.25,lambda D:Card(D,'9','WADI RUM','JORDAN',9))];END=91.0
TURN={4:.62,5:.55,18:.62}
