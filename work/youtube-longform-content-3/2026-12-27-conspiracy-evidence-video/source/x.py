"""worlds and props for the ten claims. A claim always wears the pink tag, evidence always the green one."""
from w import *
CLM='E0517A';EVD='3DBE74'
def badge(c,kind,t,x0=70,y=998):
    """the same two tags in the whole video: THE CLAIM (pink, speech bubble) and THE EVIDENCE (green, tick)"""
    k=back(t/.3)
    if k<=0:return
    h,s=(CLM,'THE CLAIM') if kind=='claim' else (EVD,'THE EVIDENCE') if kind=='ev' else ('5B6B9A',kind);f=font(50);w=f.measureText(s)+118;x=x0+w/2;c.save();c.translate(x,y);c.scale(k,k);rr(c,-w/2,-42,w,84,24,pt(NV));rr(c,-w/2+7,-35,w-14,70,18,pt(h));c.drawCircle(-w/2+48,0,25,pt('FFFFFF'))
    if kind=='ev':c.drawPath(poly([(-w/2+36,0),(-w/2+45,10),(-w/2+61,-11)],False),ln(NV,7))
    else:text(c,'?' if kind=='claim' else 'i',-w/2+48,14,42,NV)
    text(c,s,30,18,50,NV if kind=='ev' else 'FFFFFF');c.restore()
def stamp(c,s,x,y,t,sz=110,h='D93A54',r=-9):
    if t>0:
        k=1+1.2*(1-sm(t/.18));w=font(sz).measureText(s);c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);rr(c,-w/2-40,-sz*.72,w+80,sz*1.4,18,pt('FFFFFF',.93));q=ln(h,12);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-40,-sz*.72,w+80,sz*1.4),18,18),q);text(c,s,0,sz*.34,sz,h);c.restore()
def paper(c,x,y,s,title='THE SUN',head='',t=9.,k=1.,r=-2,pic=None,date='1835',bg='F3E7CC'):
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(s*k,s*k);c.rotate(r);rect(c,-268,-348,560,740,NV,.2);rect(c,-280,-360,560,740,bg);text(c,title,0,-278,74,'3A3030');rect(c,-250,-256,500,5,'3A3030');text(c,date,0,-216,34,'6B5C50');rect(c,-250,-202,500,3,'3A3030');y0=-150
    if head:text(c,head,0,-146,46,'3A3030');y0=-110
    if pic:c.save();c.translate(0,y0+120);clip_(c,-240,-120,480,240,6,lambda:pic(c));c.restore();y0+=270
    for j in range(3):
        for i in range(int((350-y0)/26)):e=sm((t-.2-.03*i-.12*j)/.3);rr(c,-240+j*168,y0+i*26,max(1,(144 if (i*7+j)%5 else 96)*e),10,5,pt('A89A84'))
    c.restore()
def sheet(c,x,y,s,k=1.,r=0,bg='F2DFB4',lines=8,t=9.,seal=False,hot=()):
    """an old parchment; hot = lines that get a colour"""
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(s*k,s*k);c.rotate(r);p=smooth([(-230,-300),(0,-312),(232,-296),(224,0),(238,290),(0,306),(-236,296),(-222,0)],70);c.save();c.translate(12,16);c.drawPath(p,pt(NV,.2));c.restore();fill(c,p,bg,12,.16)
    for i in range(lines):e=sm((t-.2-.12*i)/.4);h=[q[1] for q in hot if q[0]==i];rr(c,-176,-232+56*i,max(1,(352 if i%3!=2 else 250)*e),20,10,pt(h[0] if h else '8A6E4C',1. if h else .75))
    if seal:c.drawCircle(130,236,42,pt('B8332F'));c.drawCircle(130,236,27,pt('D9564F'))
    c.restore()
def ped(jac,hair='4A3226',skin='E9B592',tro='3A3A4E',**k):return dict(jac=jac,jac2=dk(jac,.15),tro=tro,hair=hair,skin=skin,nopack=1,short=1,**k)
OLD=[ped('4A5A7A'),ped('7A5C4A','8A5636','F0BFA0'),ped('5E6E4E','2B1D2E','B87A52'),ped('6E4A6A','C9B9A4')]
def beard(c,*a):pass
# ---- 10
def coast(c,t,x=0.):
    sky(c,[(0,'6FB6E0'),(250,'9CD0EA'),(500,'D3ECEE')]);clouds(c,t,10,110,n=5,s0=140);rect(c,-20,640,1960,500,'2F86B8')
    for i in range(22):q=(i*263+t*26*(1+i%3*.3))%2100-90;y=668+(i*47)%250;c.drawLine(q,y,q+70+(y-640)*.3,y,ln('8CCBE6',4+(y-640)*.02,.7))
def curve_(c,cx,y,R,h,b=1300):c.drawCircle(float(cx),float(y+R),float(R),pt(h))
def sat(c,x,y,s,r=0.):
    c.save();c.translate(float(x),float(y));c.rotate(r);c.scale(s,s);[(rect(c,q,-22,110,44,'3E66B8'),[c.drawLine(q+22*i,-22,q+22*i,22,ln('8FB0E8',3)) for i in range(1,5)]) for q in(-150,40)];rr(c,-38,-34,76,68,10,pt('E9E2D2'));rr(c,-38,-34,76,22,10,pt('FFCD40'));c.drawLine(0,34,0,58,ln('C9D2DA',8));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-30,46,30,96),180,180),pt('FFFFFF'));c.restore()
# ---- 9
def york(c,t,n=0.):
    sky(c,[(0,'E8B98A'),(260,'F2D0A0'),(520,'F8E6C4')])
    for i in range(7):
        x=-60+i*290;h=(430,520,390,560,450,500,410)[i];k=('B5583E','8F4A3C','C97A52','7A5A56','A8503E','9A6A4E','BA6446')[i];rect(c,x,850-h,282,h,k);rect(c,x-8,850-h-20,298,24,dk(k,.25))
        for a in range(3):
            for b_ in range(int((h-190)//130)):rr(c,x+34+a*80,850-h+44+b_*130,50,80,6,pt('F6E7B8' if (i+a+b_)%3 else '4A4A66'));c.drawLine(x+59+a*80,850-h+44+b_*130,x+59+a*80,850-h+124+b_*130,ln(k,5))
        rect(c,x+104,740,70,112,dk(k,.4));rect(c,x+12,720,258,16,'F3E3C8')
    rect(c,-20,850,1960,300,'B9A58C');[rr(c,(i*131)%1980-40+(i//15)*37,880+(i//15)*46,90,24,12,pt('A8937A')) for i in range(75)]
def moonscape(c,t,mute=0.):
    """the invented moon from the newspaper: clearly a fairy tale"""
    f=lambda h:mixc(h,'E4D8BE',mute);sky(c,[(0,f('4A4A86')),(280,f('7A6EAE')),(560,f('B59CC8'))]);stars(c,t,60);globe(c,1500,230,110,t*4);[peak(c,x,760,w,h,f('8E86B8'),0,q,1.) for x,w,h,q in((300,520,330,91),(980,640,250,92),(1720,560,360,93))];wavy(c,760,f('A9A0CC'),14,.004,1.);wavy(c,880,f('8F86BC'),12,.005,2.)
    for x,y,s in((330,860,1.),(1220,840,.8),(1660,900,1.1)):
        c.drawPath(tube([(x,y),(x+14*s,y-120*s),(x-6*s,y-230*s)],[20*s,14*s,10*s]),pt(f('6A5A8A')));[c.drawPath(ell(x+cos(a)*70*s,y-240*s+sin(a)*40*s,56*s,40*s),pt(f('E58AB0' if i%2 else 'F2B26A'))) for i,a in enumerate(np.linspace(0,2*pi,6,endpoint=False))]
def batman_(c,x,y,s,t,h='D98A4A'):
    """winged moon person, as the paper invented"""
    q=26*sin(t*5+x);c.save();c.translate(float(x),float(y+10*sin(t*2.3+x)));c.scale(s,s);[c.drawPath(poly(spline([(0,-60),(d*70,-120-q),(d*150,-70-q*1.4),(d*110,-40),(d*80,-10),(d*44,-26),(0,-10)],50)),pt('7A4A6A')) for d in(-1,1)];c.drawPath(tube([(-7,-10),(-12,44)],[9,6]),pt(dk(h,.15)));c.drawPath(tube([(7,-10),(12,44)],[9,6]),pt(dk(h,.15)));fill(c,tube([(0,-62),(0,-8)],[19,16]),h,4,.2);c.drawCircle(0,-92,19,pt(h));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-21,-114,21,-72),180,180),pt('6B3A2A'));c.restore()
def scope(c,x,y,s,r=-32):
    c.save();c.translate(float(x),float(y));c.scale(s,s);[c.drawPath(tube([(0,-190),(q,0)],[11,8]),pt('6B4E36')) for q in(-110,110,10)];c.translate(0,-200);c.rotate(r);rr(c,-190,-38,400,76,14,pt('C9973E'));rr(c,-190,8,400,30,14,pt('A87A2E'));rr(c,196,-50,40,100,10,pt('8A6224'));rr(c,-236,-20,56,40,8,pt('8A6224'));c.restore()
# ---- 8
def loch(c,t,n=0.,cam=0.,castle=True):
    f=lambda a:mixc(a,'1A2440',n*.7);sky(c,[(0,f('8D9DB0')),(230,f('B0BCC6')),(460,f('D2D6D2'))]);clouds(c,t,9,100,h=f('E6E8E8'),n=6,s0=190)
    for i,(y,a,h) in enumerate(((560,60,'7C8E9A'),(600,46,'5E7A74'),(636,30,'4A6A54'))):wavy(c,y,f(h),a,.0032+.0011*i,1.7*i+.4+cam*.0004*(i+1))
    if castle:
        c.save();c.translate(330-cam*.3,640);k=f('8A8078');c.drawPath(poly([(-150,30),(-140,-40),(-90,-36),(-84,-170),(-70,-170),(-70,-150),(-50,-150),(-50,-176),(-30,-176),(-30,-150),(-8,-156),(0,-60),(60,-50),(70,-90),(110,-84),(118,30)]),pt(k));c.drawPath(poly([(-40,30),(-30,-176),(-30,-150),(-8,-156),(0,-60),(10,30)]),pt(dk(k,.2)));rr(c,-68,-110,16,34,8,pt(f('3E3A40')));c.restore()
    rect(c,-20,668,1960,500,f('33505E'));[c.drawLine((i*271+t*20*(1+i%3*.3))%2100-120,690+(i*53)%370,(i*271+t*20*(1+i%3*.3))%2100-20+(i%4)*24,690+(i*53)%370,ln(f('7F9EA6'),4+(i*53)%370*.01,.55)) for i in range(26)]
    for i in range(3):x=(i*760+t*18)%2500-300;c.drawPath(ell(x,672+8*i,330,26),pt(f('E9EEEE'),.28))
def humps(c,x,y,s,t,h='1E2E38',a=1.):
    """only a dark shape in the water: could be anything"""
    c.save();c.clipRect(skia.Rect.MakeLTRB(-20,-20,1940,float(y)));[c.drawPath(ell(x+i*150*s,y+20*s+8*sin(t*1.4+i),70*s,(74-12*i)*s),pt(h,a)) for i in range(3)];c.drawPath(tube([(x-120*s,y+30*s),(x-150*s,y-90*s),(x-128*s,y-168*s),(x-180*s,y-176*s)],[30*s,24*s,22*s,14*s]),pt(h,a));c.restore();[c.drawPath(ell(x-150*s+i*150*s,y+3,90*s,7),ln('8FB0B8',4,.7*a)) for i in range(4)]
def rboat(c,x,y,s,t,crew=2,h='E0703A'):
    c.save();c.translate(float(x),float(y+5*sin(t*1.7)));c.rotate(1.2*sin(t*1.3));c.scale(s,s);[dot_man(c,-90+130*i,-20,1.7,('E8B23A','3E8FC9')[i%2],t+i) for i in range(crew)];rr(c,60,-120,120,100,12,pt('F4F6F8'));rr(c,78,-104,84,44,8,pt('8FC4DA'));fill(c,poly([(-240,-34),(250,-44),(196,40),(-196,40)]),h,8,.22);rect(c,-232,-38,474,12,'FFFFFF');c.restore();c.drawPath(ell(x,y+38*s,250*s,12),ln('BFD6DC',5,.6))
def bottle(c,x,y,s,k=1.,h='6FA8A8',dots_=0,t=0.):
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(s*k,s*k);rr(c,-46,-110,92,190,20,pt('E8F4F6',.75));c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-40,-104,80,178),16,16),skia.ClipOp.kIntersect,True);rect(c,-60,-50+3*sin(t*2),120,150,h);c.restore();rr(c,-30,-146,60,40,8,pt('2E5E8A'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-46,-110,92,190),20,20),ln(NV,6));[c.drawCircle(-24+(i*31)%52,-30+(i*47)%90+4*sin(t*2+i),5,pt(('FFCD40','F28AB0','9BE08A')[i%3])) for i in range(dots_)];c.restore()
def dna(c,x,y,w,t,h1='F0702A',h2='35B4C8',n=16,a=1.,amp=52,rows=None):
    P=[(x-w/2+w*i/(n*4),y+amp*sin(i*.5+t)) for i in range(n*4+1)];Q=[(p[0],y-amp*sin(i*.5+t)) for i,p in enumerate(P)]
    for i in range(0,len(P),2):c.drawLine(*map(float,(*P[i],*Q[i])),ln(rows[i//2%len(rows)] if rows else ('FFCD40','9BE08A','F28AB0','8E9BF0')[i//2*7%4],9,a))
    c.drawPath(poly(P,False),ln(h1,12,a));c.drawPath(poly(Q,False),ln(h2,12,a))
def under(c,t):
    tones_=[(0,'5E7A6A'),(260,'48645A'),(520,'35504C'),(800,'263C3E')];sky(c,tones_);g=np.random.default_rng(4);[c.drawCircle(float((g.uniform(0,1960)+t*12*g.uniform(.4,1.4))%1960),float(g.uniform(0,1080)),float(g.uniform(2,5)),pt('C9D6B0',.35)) for _ in range(70)];wavy(c,960,'2A3432',26,.004,.5);[boulder(c,x,1010,w,90,'3E4A46',s) for x,w,s in((220,300,3),(980,220,8),(1640,380,5))]
# ---- 7
def smap(c,t,tri=1.,glow='FFCD40'):
    """sketch of the western Atlantic, north is up"""
    c.drawPaint(pt('4FA3C7'));[c.drawPath(poly(spline([(x+(t*14)%200-100,y),(x+50+(t*14)%200-100,y-12),(x+100+(t*14)%200-100,y)],8),False),ln('7FC3DE',5,.6)) for x in range(-100,2100,200) for y in range(80+(x//200%2)*60,1100,120)]
    fill(c,smooth([(-60,-60),(640,-60),(560,120),(470,250),(420,380),(440,480),(520,640),(560,800),(520,840),(450,740),(400,600),(260,560),(120,590),(-60,560)],120),'E9D6A4',12,.16);fill(c,smooth([(360,1010),(560,930),(760,960),(960,1040),(900,1064),(660,1010),(460,1030)],60),'E9D6A4',8,.16);fill(c,smooth([(1180,1000),(1300,976),(1390,1006),(1380,1050),(1200,1050)],40),'E9D6A4',8,.16);fill(c,smooth([(1050,1010),(1140,990),(1160,1050),(1050,1060)],30),'E9D6A4',6,.16);c.drawCircle(1390,330,15,pt('E9D6A4'))
    if tri>0:P=np.array([(560,810),(1390,330),(1290,985),(560,810)],float);q=min(3,tri*3);L=[tuple(P[0])]+[tuple(P[i+1]) for i in range(int(q))];i=int(q);L+=[tuple(P[i]+(P[i+1]-P[i])*(q-i))] if i<3 else [];q>=3 and c.drawPath(poly(P[:3]),pt(glow,.22+.05*sin(t*2)));p=ln(glow,10);p.setPathEffect(skia.DashPathEffect.Make([30,18],0));c.drawPath(poly(L,False),p)
def tship(c,x,y,s,a=0.,h='F4F6F8'):
    c.save();c.translate(float(x),float(y));c.rotate(float(a));c.scale(s,s);c.drawPath(tube([(-90,0),(-34,0)],[3,12]),pt('FFFFFF',.4));fill(c,smooth([(-40,-15),(20,-16),(52,0),(20,16),(-40,15)],30),h,3,.2);rect(c,-26,-8,30,16,'E0703A');c.restore()
def tplane(c,x,y,s,a=0.,h='FFFFFF'):
    c.save();c.translate(float(x),float(y));c.rotate(float(a));c.scale(s,s);[c.drawPath(poly([(12,0),(-14,d*62),(-28,d*62),(-14,0)]),pt(dk(h,.1))) for d in(-1,1)];[c.drawPath(poly([(-44,0),(-58,d*24),(-66,d*24),(-60,0)]),pt(dk(h,.1))) for d in(-1,1)];c.drawPath(tube([(-62,0),(52,0)],[7,9]),pt(h));c.restore()
def swell(c,t,st=0.,y0=560):
    f=lambda a:mixc(a,'2A3350',st*.75);sky(c,[(0,f('7FC0E0')),(240,f('A8D6E8')),(470,f('DDF0EA'))]);clouds(c,t,14+30*st,110,h=f('FFFFFF'),n=6,s0=170+60*st);A=18+44*st
    for j in range(6):p=[(x,y0+30+88*j+A*sin(x*.0052+t*(1.1+.12*j)+j*1.3)) for x in range(-20,1960,46)];c.drawPath(poly([(-20,1200)]+p+[(1960,1200)]),pt(f(mixc('2F8FB8','1D5E86',j/5))));c.drawPath(poly(p,False),ln(f('BFE6F2'),6,.6))
def freighter(c,x,y,s,t,r=0.,fx=1,h='B5483E',a=1.):
    c.save();c.translate(float(x),float(y));c.rotate(float(r));c.scale(s*fx,s);a<1 and c.saveLayerAlpha(None,int(255*a));[rect(c,-190+i*74,-104-(i%2)*36,68,50+(i%2)*36,('E8B23A','3E8FC9','5FAE6A','E0703A')[i%4]) for i in range(5)];rect(c,196,-190,74,140,'F4F6F8');rect(c,204,-176,58,22,'4A5A7A');rect(c,216,-226,30,38,'E0703A');fill(c,poly([(-280,-56),(300,-56),(280,26),(-236,26)]),h,8,.24);rect(c,-262,6,544,20,dk(h,.35));a<1 and c.restore();c.restore()
# ---- 6
_IM={}
def pic(f):
    if f not in _IM:_IM[f]=skia.Image.open(f)
    return _IM[f]
def photo(c,f,x,y,w,h,k=1.,crop=(.5,.5,1.),r=0.,cap='',sz=36,border=16):
    """a real photo, only cropped: crop = centre (0-1) and zoom"""
    if k<=0:return
    im=pic(f);iw,ih=im.width(),im.height();q=min(iw/w,ih/h)/crop[2];sw,sh_=w*q,h*q;sx=min(max(0,crop[0]*iw-sw/2),iw-sw);sy=min(max(0,crop[1]*ih-sh_/2),ih-sh_);b=54 if cap else border;c.save();c.translate(float(x),float(y));c.rotate(r);c.scale(float(k),float(k));rect(c,-w/2-border+10,-h/2-border+14,w+2*border,h+border+b,NV,.25);rect(c,-w/2-border,-h/2-border,w+2*border,h+border+b,'FFFFFF');c.drawImageRect(im,skia.Rect.MakeXYWH(sx,sy,sw,sh_),skia.Rect.MakeXYWH(-w/2,-h/2,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()));cap and text(c,cap,-w/2+4,h/2+40,sz,'46507A',al='l',w=600);c.restore()
VK='photos/viking.png';MG='photos/mgs.png'
def mars(c,t,cam=0.):
    sky(c,[(0,'E9A878'),(260,'F0BE92'),(520,'F6D8B4')]);c.drawCircle(1380,250,34,pt('FFF6E4'));[peak(c,x-cam*.2,760,w,h,'C9774E',0,q,.9) for x,w,h,q in((260,700,170,81),(1040,900,130,82),(1760,640,210,83))];wavy(c,756,'C2683F',10,.003,1.);wavy(c,900,'AE5934',12,.004,2.);g=np.random.default_rng(6);[boulder(c,g.uniform(0,1940)-cam*.6,g.uniform(800,1050),g.uniform(30,110),g.uniform(16,50),'964A2C',i) for i in range(16)]
def marsball(c,x,y,R,t):
    def ex_(c):
        for i in range(9):a=(i*.8+t*.06)%(2*pi);c.drawPath(ell(x+R*1.1*cos(a),y+R*(-.75+.19*i),R*(.18+.05*(i%3)),R*.07),pt('A84F2C',.55))
        c.drawPath(ell(x,y-R*.97,R*.34,R*.09),pt('FFF3E6'))
    fill(c,ell(x,y,R),'D9774A',R*.07,.3,extra=ex_)
_yy,_xx=np.mgrid[0:150,0:200].astype(float)
def _hill():
    """our own hill: a mesa with a few dents. Height only; the light does the rest"""
    x,y=(_xx-100)/62,(_yy-75)/56;r=np.sqrt(x*x+y*y);z=30/(1+np.exp((r-.92)*9));G=lambda a,b,s,h:h*np.exp(-(((x-a)**2+(y-b)**2)/s**2));z+=G(0,.05,.17,9)+G(0,-.25,.14,6)-G(-.33,-.24,.17,11)-G(.33,-.24,.17,11)-G(-.12,.5,.17,7)-G(.12,.5,.17,7)-G(.3,.47,.12,4)-G(-.3,.47,.12,4);g=np.random.default_rng(3);n=g.normal(0,1,(150,200))
    for _ in range(3):n=(n+np.roll(n,1,0)+np.roll(n,-1,0)+np.roll(n,1,1)+np.roll(n,-1,1))/5
    return z+n*1.1
_HL=_hill()
@lru_cache(64)
def _lit(az,el,tilt):
    z=_HL;gy,gx=np.gradient(z);a,e=math.radians(az),math.radians(el);n=np.stack([-gx,-gy,np.ones_like(z)*1.1],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);l=np.array([cos(a)*cos(e),sin(a)*cos(e),sin(e)]);s=np.clip(n@l,0,1)
    if el<45:
        d=1/math.tan(e);m=np.zeros_like(z)
        for q in range(2,34,2):yi=np.clip((_yy+sin(a)*q).astype(int),0,149);xi=np.clip((_xx+cos(a)*q).astype(int),0,199);m=np.maximum(m,np.clip((z[yi,xi]-z-q/d)/2.,0,1))
        s=s*(1-.8*m)
    v=.12+.95*s;A=np.array([70,30,34]);B=np.array([246,176,124]);o=np.zeros((150,200,4),np.uint8);o[...,:3]=np.clip(A+(B-A)*v[...,None],0,255);o[...,3]=255;return skia.Image.fromarray(o.copy(),colorType=skia.kRGBA_8888_ColorType)
def hillshade(c,x,y,w,az,el,squash=1.,r=26):
    h=w*.75;c.save();c.translate(float(x),float(y));rr(c,-w/2-10,-h/2-10,w+20,h+20,r+8,pt('FFFFFF'));c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),r,r),skia.ClipOp.kIntersect,True);rect(c,-w/2,-h/2,w,h,'B5694A');c.scale(1.,float(squash));c.drawImageRect(_lit(round(az/2)*2,round(el/2)*2,0),skia.Rect.MakeXYWH(-w/2,-h/2,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()));c.restore()
# ---- 5
def nev(c,t,n=1.,cam=0.,base_=True):
    f=lambda a:mixc(a,'141A3C',n*.72);sky(c,[(0,f('6FA0C8')),(240,f('A9C4D0')),(480,f('F0DCB8'))]);n>.4 and stars(c,t,90);[peak(c,x-cam*.15,740,w,h,f('9A7A72'),0,q,.9) for x,w,h,q in((200,900,260,51),(900,1000,200,52),(1650,900,300,53))];wavy(c,738,f('D9C09A'),6,.003,1.);rect(c,-20,780,1960,20,f('F6EEDC'),.7)
    if base_:
        for i,x in enumerate((620,860,1100)):x-=cam*.4;rect(c,x,650,200,110,f('8E9AA8'));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x,590,x+200,710),180,180),pt(f('A9B4C0')));rect(c,x+30,672,140,88,f('5E6A7A'));n>.4 and c.drawCircle(x+100,640,8,pt('FFE7A8'))
    wavy(c,850,f('C9A97E'),10,.004,2.);[bare(c,x-cam*.8,y,s,f('7A6A4E'),i+3,3,.7,f('7F8A5E')) for i,(x,y,s) in enumerate(((120,960,70),(520,1040,90),(1330,980,80),(1800,1030,100)))]
def spy(c,x,y,s,t,r=0.,h='3A4258',glow=0.):
    """long-winged high-flying plane, no real markings"""
    c.save();c.translate(float(x),float(y));c.rotate(float(r));c.scale(s,s);glow>0 and [c.drawCircle(0,0,q,pt('FFF3C4',a*glow)) for q,a in((150,.10),(90,.18),(46,.4))];c.drawPath(poly([(-30,0),(-110,-92),(-128,-92),(-70,4)]),pt(dk(h,.15)));fill(c,tube([(-190,-8),(-60,0),(90,2),(196,8)],[10,20,20,6]),h,5,.2);c.drawPath(poly([(-176,-10),(-214,-78),(-186,-78),(-138,-8)]),pt(h));c.drawPath(ell(112,-12,34,12),pt('BFE6F5'));c.drawPath(poly([(40,4),(-150,66),(-176,66),(-46,6)]),pt(lt(h,.15)));c.restore()
def fence(c,t,n=1.):
    f=lambda a:mixc(a,'141A3C',n*.5);[rect(c,i*240-20,640,14,440,f('8E96A2')) for i in range(9)];[c.drawLine(-20,y,1940,y,ln(f('A9B2BC'),4)) for y in(680,760,840,920,1000)];rr(c,1190,700,380,230,14,pt('F4F6F8'));rr(c,1202,712,356,60,8,pt('D93A54'));text(c,'WARNING',1380,758,48,'FFFFFF');text(c,'RESTRICTED',1380,836,54,NV);text(c,'AREA',1380,896,54,NV)
# ---- 4
def pit(c,t):
    sky(c,[(0,'9CC4DA'),(240,'C2DCE2'),(480,'EDF0DE')]);clouds(c,t,9,110,n=5,s0=150);wavy(c,610,'9DBB86',20,.003,.8);[(rect(c,x-8,560,16,60,'6B5644'),[c.drawCircle(x+q,530-abs(q)*.2-r*.3,r,pt(h)) for q,r,h in((-46,50,'6E9A5E'),(40,56,'5E8A52'),(0,64,'7AA868'))]) for x in(180,420,1500,1760)];wavy(c,650,'86A86B',8,.004,2.);c.drawPath(poly([(200,1200),(330,760),(520,720),(1420,720),(1600,770),(1740,1200)]),pt('C9975E'));c.drawPath(poly([(360,1200),(480,860),(1440,850),(1580,1200)]),pt('B5834C'));g=np.random.default_rng(5);[c.drawPath(ell(float(g.uniform(400,1560)),float(g.uniform(760,1060)),float(g.uniform(7,20)),float(g.uniform(5,12))),pt(('8A6238','DDB27E')[i%2])) for i in range(60)]
def skull(c,x,y,s,jaw=0.,cran='E9D8B4',jw='E08A4A',stain=0.,a=1.):
    """a museum drawing: skull part in one colour, jaw in another; jaw = how far apart"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);f=lambda h:mixc(h,'7A4A2C',stain);p=smooth([(-170,40),(-190,-60),(-150,-170),(-30,-226),(110,-200),(196,-100),(180,10),(110,60),(40,40),(-20,70),(-60,110),(-140,110),(-150,70)],110);fill(c,p,f(cran),14,.2);c.drawPath(ell(-100,-20,44,40),pt('4A3A3A'));c.drawPath(poly([(-168,40),(-140,40),(-152,74)]),pt('4A3A3A'));c.drawPath(poly(spline([(20,-216),(40,-130),(14,-60),(60,0)],20),False),ln(dk(f(cran),.3),5));c.translate(20*jaw,150*jaw);fill(c,smooth([(-176,130),(-70,142),(20,120),(60,50),(110,40),(100,130),(40,210),(-80,226),(-176,200)],90),f(jw),12,.22);[rr(c,-160+i*28,116-(3 if i%2 else 0),24,26,7,pt('FBF4E2')) for i in range(6)];c.restore()
def lab(c,t,bg='CFE3E6',b2='B7D2D8'):
    c.drawPaint(pt(bg));[rect(c,i*320-40,0,150,760,b2,.5) for i in range(7)];rect(c,-20,300,620,18,'8FA9B0');[(rr(c,40+i*110,214-(i%3)*16,60,86+(i%3)*16,12,pt(('9BE08A','F2B26A','8E9BF0','F28AB0','6FC0CF')[i%5],.85)),rect(c,52+i*110,196-(i%3)*16,36,22,'4A5A6A')) for i in range(5)];rect(c,-20,800,1960,40,'E9EEF0');rect(c,-20,840,1960,300,'7A94A0')
def micro(c,x,y,s,t=0.):
    c.save();c.translate(float(x),float(y));c.scale(s,s);rr(c,-110,-22,220,24,10,pt(NV));c.drawPath(poly(spline([(70,-20),(110,-120),(80,-230),(0,-270)],20),False),ln('3A4A78',34));rr(c,-90,-96,150,18,6,pt('3A4A78'));c.save();c.translate(-10,-240);c.rotate(18);rr(c,-26,-100,52,190,12,pt('E9EEF4'));rr(c,-18,-140,36,46,8,pt(NV));rr(c,-14,88,28,40,6,pt(NV));c.restore();c.drawCircle(84,-130,18,pt('FFCD40'));c.restore()
# ---- 3
def farm(c,t,n=0.):
    f=lambda a:mixc(a,'141A3C',n*.7);sky(c,[(0,f('A9C8DC')),(240,f('CFDFE0')),(480,f('F6E8C8'))]);n>.5 and stars(c,t,80);clouds(c,t,9,110,h=f('FFFFFF'),n=4,s0=150);wavy(c,600,f('C99A5E'),26,.0028,1.4);wavy(c,660,f('B8924E'),14,.004,.3)
    for i,x in enumerate((90,240,1560,1740,1880)):rect(c,x-9,560,18,110,f('6B4E36'));[c.drawCircle(x+q,540-r*.4,r,pt(f(h))) for q,r,h in((-44,48,'D9773A'),(42,52,'C9562E'),(0,66,'E89A3E'))]
    c.save();c.translate(1210,676);rect(c,-150,-170,300,170,f('B5432E'));c.drawPath(poly([(-176,-160),(-110,-262),(110,-262),(176,-160)]),pt(f('6E3A34')));rect(c,-50,-110,100,110,f('F3E3C8'));c.drawLine(-50,-110,50,0,ln(f('B5432E'),9));c.drawLine(50,-110,-50,0,ln(f('B5432E'),9));c.restore();wavy(c,700,f('9FAE62'),8,.005,2.)
def giant(c,x,y,s,k='CFCabc'.upper(),a=1.):
    """the carved figure, lying on its back, seen from the side: a simple stone shape"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);[fill(c,p,k,9,.2,a) for p in(tube([(-20,-40),(150,-44),(330,-30),(420,-26)],[56,46,34,24]),tube([(-230,-56),(-120,-62),(0,-46)],[60,74,62]),ell(-352,-62,62,52),tube([(-190,-96),(-90,-112),(20,-98)],[24,24,20]))];c.drawPath(tube([(420,-30),(436,-86)],[24,16]),pt(k));c.drawPath(poly(spline([(-392,-96),(-372,-122),(-358,-100)],8),False),ln(dk(k,.3),6));c.drawCircle(-352,-88,6,pt(dk(k,.45)));c.restore()
def cut_(c,t,n=0.,top=560,box=(560,1400,760,980)):
    """the farm cut open: field above, soil layers below"""
    farm(c,t,n);f=lambda a:mixc(a,'141A3C',n*.35);rect(c,-20,top,1960,700,f('8FA05A'));rect(c,-20,top+26,1960,700,f('8A5E3C'));wavy(c,top+190,f('7A5032'),12,.004,1.);wavy(c,top+400,f('6A432A'),12,.005,2.);g=np.random.default_rng(9);[c.drawPath(ell(float(g.uniform(0,1920)),float(g.uniform(top+60,1070)),float(g.uniform(8,26)),float(g.uniform(6,16))),pt(f('A87A52'),.7)) for _ in range(46)]
def tent(c,x,y,s,t):
    c.save();c.translate(float(x),float(y));c.scale(s,s)
    for i in range(6):c.drawPath(poly([(0,-420),(-330+i*110,-150),(-220+i*110,-150)]),pt('F6EEDC' if i%2 else 'D9583E'))
    for i in range(6):rect(c,-330+i*110,-152,111,152,'E8DEC8' if i%2 else 'BF4A34')
    c.drawPath(poly([(-70,0),(-30,-170),(30,-170),(70,0)]),pt('3A2A34'));c.drawLine(0,-420,0,-500,ln('6B4E36',8));c.drawPath(poly([(0,-498),(45,-490+8*sin(t*4)),(90,-494),(90,-452),(45,-448+8*sin(t*4)),(0,-452)]),pt('FFCD40'));c.restore()
def tline(c,y,a,b,x0,x1,k=1.,h='FFFFFF',step=1,w=12):
    c.drawLine(x0,y,lerp(x0,x1,sm(k)),y,ln(h,w))
# ---- 2
def rome(c,t):
    sky(c,[(0,'F2C98E'),(300,'F6DAA8'),(600,'FBEBCB')]);rect(c,-20,150,1960,70,'E4D2B0');rect(c,-20,214,1960,16,'C9B48E')
    for i in range(6):x=60+i*350;rect(c,x-60,230,150,34,'E9DABC');rect(c,x-40,264,110,520,'F3E7CF');[rect(c,x-26+q*28,264,10,520,'DCCBA8') for q in range(4)];rect(c,x-60,784,150,40,'E9DABC')
    rect(c,-20,820,1960,300,'C9A878');[c.drawPath(poly([(i*200-60,1090),(i*200+100,820),(i*200+200,820),(i*200+40,1090)]),pt('BB9864')) for i in range(0,11,2)]
def study(c,t):
    c.drawPaint(pt('5E3E34'));[rect(c,i*240-20,0,120,1080,'684639') for i in range(9)];rr(c,1180,130,330,430,160,pt('F6D9A0'));rr(c,1200,150,290,410,146,pt('8FC0DA'));c.drawLine(1345,150,1345,560,ln('5B3A2A',12));c.drawLine(1200,360,1490,360,ln('5B3A2A',12))
    for j in range(2):
        rect(c,60,250+j*220,560,22,'3E2820');x=80
        for i in range(13):w=26+(i*7+j*5)%18;h=120+(i*37+j*11)%60;rr(c,x,250+j*220-h,w,h,4,pt(('B5483E','4C7A5E','C9973E','4A5A8A','8A5A7A')[(i+j)%5]));x+=w+3
    rect(c,-20,860,1960,30,'A8703E');rect(c,-20,888,1960,300,'7A4A2E');q=8*sin(t*9)+4*sin(t*23);c.drawCircle(1640,640,190+q,pt('FFD98A',.13));c.drawCircle(1640,640,110+q,pt('FFD98A',.2));rr(c,1615,700,50,160,8,pt('F6EEDC'));c.drawPath(smooth([(1640,590-q),(1662,650),(1640,694),(1618,650)],30),pt('FFB43E'))
# ---- 1
def luna(c,t,cam=0.,lm_=True,ev=True):
    c.drawPaint(pt('0E1230'));stars(c,t*.4,120);ev and globe(c,1330,240,92,t*2+60);wavy(c,740,'8E93A4',18,.003,.8+cam*.001);wavy(c,840,'A9AEBC',12,.004,2.)
    g=np.random.default_rng(7)
    for i in range(18):x,y,r=g.uniform(0,1920),g.uniform(870,1060),g.uniform(20,70);c.drawPath(ell(x,y,r,r*.28),pt('8E93A4'));c.drawPath(ell(x,y+3,r*.8,r*.2),pt('7A7F92'))
    lm_ and lander(c,520-cam,890,1.)
def lander(c,x,y,s,fl=0.,t=0.):
    c.save();c.translate(float(x),float(y));c.scale(s,s)
    if fl>0:c.drawPath(poly([(-40,-90),(40,-90),(16,-90+fl*(130+20*sin(t*40))),(-16,-90+fl*(130+20*sin(t*40)))]),pt('FFCD40',.8))
    [(c.drawLine(d*80,-150,d*170,-6,ln('C9973E',11)),c.drawLine(d*96,-96,d*160,-20,ln('A87A2E',7)),rr(c,d*170-34,-10,68,12,6,pt('E9EEF4'))) for d in(-1,1)];c.drawPath(poly([(-126,-196),(126,-196),(126,-104),(100,-86),(-100,-86),(-126,-104)]),pt('E0AE48'));[c.drawPath(poly([(-126+i*63,-196),(-80+i*63,-196),(-110+i*63,-90)]),pt('C08A2E',.55)) for i in range(4)];fill(c,poly([(-90,-200),(-104,-270),(-64,-336),(58,-336),(104,-280),(92,-200)]),'D5DAE4',10,.24);c.drawPath(poly([(-66,-300),(-20,-300),(-34,-256)]),pt('2B3A5E'));c.drawPath(poly([(20,-300),(62,-300),(34,-256)]),pt('2B3A5E'));rr(c,-26,-240,52,44,8,pt('3A4468'));c.drawLine(20,-336,46,-376,ln('E9EEF4',5));c.drawPath(ell(52,-384,24,12,-30),pt('FFFFFF'));c.restore()
def astro(c,x,y,s,t,f=1,arm=0.,step=0.,rock_=False):
    """astronaut; drawn, no name and no face"""
    q=10*sin(step);c.save();c.translate(float(x),float(y-abs(q)*.8));c.scale(s*f,s);rr(c,-64,-206,46,104,14,pt('C3CAD8'));[(c.drawPath(tube([(d*15,-96),(d*17+d*q,-50),(d*18+d*q*1.6,-8)],[23,20,19]),pt('FFFFFF' if d>0 else 'DDE2EC')),rr(c,d*18+d*q*1.6-20,-16,50,18,8,pt('8E96A8'))) for d in(-1,1)];fill(c,tube([(0,-190),(0,-96)],[42,38]),'FFFFFF',8,.16);rr(c,-6,-172,42,34,6,pt('AEB7C8'));c.drawCircle(4,-172+17,5,pt('E0453A'));c.drawPath(tube([(-14,-184),(-34,-140),(-20,-104)],[17,15,13]),pt('DDE2EC'));a=-20-80*arm;E=(20+46*cos(math.radians(a)),-180+46-90*arm);c.drawPath(tube([(16,-184),(54,-160-20*arm),(84,-140-70*arm)],[17,15,13]),pt('FFFFFF'));c.drawCircle(88,-142-72*arm,14,pt('8E96A8'));rock_ and boulder(c,104,-140-72*arm,52,36,'7A7F92',4);c.drawCircle(4,-238,45,pt('FFFFFF'));c.drawPath(ell(16,-236,33,30),pt('E8A93A'));c.drawPath(ell(24,-246,11,7),pt('FFF3C4'));c.restore()
def dish(c,x,y,s,r=-30,t=0.):
    """big steerable radio telescope"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);[c.drawPath(poly([(d*230,0),(d*150,-270),(d*110,0)],False),ln('D5DAE4',18)) for d in(-1,1)];c.drawLine(-230,-6,230,-6,ln('AEB7C8',16));[c.drawLine(d*200,-100,d*122,-100,ln('AEB7C8',10)) for d in(-1,1)];c.translate(0,-280);c.rotate(float(r));p=poly(spline([(-270,-120),(-190,-10),(0,46),(190,-10),(270,-120)],50));fill(c,p,'F4F6F8',14,.2);c.drawPath(ell(0,-120,270,40),pt('C3CAD8'));c.drawPath(ell(0,-114,230,28),pt('AEB7C8'));c.drawLine(0,-100,0,-262,ln('8E96A8',11));c.drawCircle(0,-268,18,pt('E0703A'));c.restore()
def rocks(c,x,y,s,seed=1,k='8A8F9E'):
    boulder(c,x,y,120*s,84*s,k,seed);g=np.random.default_rng(seed);[c.drawPath(ell(x+g.uniform(-40,40)*s,y-g.uniform(14,56)*s,g.uniform(4,9)*s,g.uniform(3,7)*s),pt(dk(k,.25))) for _ in range(6)]
# ---- enlarged things always sit in a frame, so nobody mistakes them for the real size
def board(c,x,y,w,h,k=1.,tag='ENLARGED',bg='22305E'):
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(float(k),float(k));rr(c,-w/2+10,-h/2+14,w,h,30,pt(NV,.25));rr(c,-w/2,-h/2,w,h,30,pt('F4EBD6'));rr(c,-w/2+14,-h/2+14,w-28,h-28,22,pt(bg));c.restore();tag and k>.9 and label(c,tag,x,y+h/2+4,9,40)
def scope2(c,ex_,ey,L,deg,g,h=30.):
    """telescope with the small end at the eye (ex_, ey); it rests on a tripod that stands on the ground g"""
    a=math.radians(deg);px,py=ex_+L*cos(a),ey-L*sin(a);[c.drawPath(tube([(px,py),(px+q,g)],[h*.3,h*.22]),pt('6B4E36')) for q in(-h*2.6,h*2.6,0)];c.save();c.translate(px,py);c.rotate(-deg);rr(c,-L*.8,-h,L*1.75,2*h,10,pt('C9973E'));rr(c,-L*.8,h*.2,L*1.75,h*.8,10,pt('A87A2E'));rr(c,L*.93,-h*1.3,h,h*2.6,8,pt('8A6224'));rr(c,-L,-h*.5,L*.22,h,6,pt('8A6224'));c.restore()
