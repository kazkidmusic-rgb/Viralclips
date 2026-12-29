"""worlds, people and things for the ten post office cases. All our own drawings."""
from x import *
import s1
GR='3DBE74';RD='E0453A'
ln_=lambda h,w,d=(24,18),a=1.:(lambda p:(p.setPathEffect(skia.DashPathEffect.Make(list(d),0)),p)[1])(ln(h,w,a))
def G(c,x,y,s=1.,r=0.):c.save();c.translate(float(x),float(y));c.rotate(float(r));c.scale(float(s),float(s))
# ------------------------------------------------ people: invented looks, clothes of the time
def cl(jac,tro='2E3350',hair='4A3226',skin='E9B592',hk=None,hat='3A3446',band='1F1C2C',**k):
    d=dict(jac=jac,jac2=dk(jac,.16),tro=tro,hair=hair,skin=skin,nopack=1,short=1,hat=hat,band=band,**k)
    if hk:d['hk']=hk
    return d
def who(c,key,t,x,g,s,cols,f=1,w=None,D=16,**p):
    p={k:(q[0] if isinstance(q,tuple) and len(q)==1 else q) for k,q in p.items()};p.setdefault('bl',(1.3,3.9,6.6,9.4,12.));return man_(c,key,t,x,g,s,cols,f,w,D=D,hatless=not cols.get('hk'),pose=P(**p))
HERZ=cl('8A4A3E','3A3446','3A2A22','E9B592',mo='3A2A22');LAW=cl('2F3E5E','2A2E44','C9C4BC','F0BFA0',gl=1);CLRK=cl('5E7A6A','3A4460','7A4A32','E9B592',gl=1)
ENN=cl('6FA0D0','2E3A5E','6B5A4A','F0BFA0');OIG=cl('3A4A6E','2A3048','2B1D2E','8A5636');SHE=cl('9A7A4A','5B4A34','7A4A32','E9B592',hk='fedora',hat='C2A06A',band='5B4A34')
INS12=cl('4E5A54','33383E','4A3226','E9B592',hk='bowler',hat='3A3E44',mo='4A3226');CALL=cl('6E4A3A','2E2A34','8A4A2A','F0BFA0',hk='cap',hat='7A6248');PAL=cl('5A6A8A','33384A','D9A24B','F2C9A8',hk='bowler',hat='5B4334')
COP=cl('27365E','1F2A48','4A3226','E9B592',hk='police',hat='27365E',band='14204A');COP2=cl('27365E','1F2A48','8A5636','F0BFA0',hk='police',hat='27365E',band='14204A',mo='8A5636')
OLD_=cl('5A4A6A','33304A','8A8078','F0BFA0',mo='8A8078');FAHY=cl('6A5A48','3E3830','3A2A22','F0BFA0',hk='fedora',hat='6A5A48',band='2E2620');C24=cl('4A5A6E','2E3442','7A4A32','E9B592',hk='fedora',hat='4A5A6E');C24b=cl('7A6A54','3A342E','2B1D2E','B87A52',hk='fedora',hat='7A6A54')
PM79=cl('C2563E','3A4668','8A8078','F0BFA0',hk='knit',hat='3E8FC9',band='F4F6F8',bd='A9A097');IN79=cl('3E6A5A','2E3A48','4A3226','E9B592',hk='knit',hat='E8A23E',band='7A4A32');IN79b=cl('5A4A7A','2E3048','2B1D2E','8A5636',hk='knit',hat='E0F0F4',band='5A4A7A')
STR=cl('E8E0CE','3E4658','5B4334','F0BFA0');TH=[cl('5E6E8A','2E3448','3A2A22','E9B592',hk='cap',hat='4A5468'),cl('8A6A4A','3A3440','7A4A32','F0BFA0',hk='cap',hat='5B4A3E'),cl('6A7A5A','33383A','2B1D2E','B87A52')]
# ------------------------------------------------ paper
def env(c,x,y,s,r=0.,k=1.,h='FFF3DA',st=True,lines=True,back_=False,seal='C8344A'):
    if k<=0:return
    G(c,x,y,s*k,r);rr(c,-124,-76,260,168,10,pt(NV,.2));rr(c,-130,-84,260,168,10,pt(h))
    if back_:c.drawPath(poly([(-126,-80),(0,22),(126,-80)],False),ln(dk(h,.2),6));c.drawCircle(0,16,17,pt(seal))
    else:
        st and wst(c,94,-42,.17);lines and [rr(c,-60,-4+26*i,130-34*i,9,4,pt(dk(h,.35))) for i in range(3)]
    c.restore()
def scrib(c,x,y,w,t,seed=1,h='6B5C50',a=.8,wd_=5):
    """handwriting that cannot be read"""
    e=sm(t/.5)
    if e<=0:return
    g=np.random.default_rng(seed);u=np.linspace(0,1,int(w/9));Y=y+g.uniform(-9,9,len(u))*(1-.3*np.sin(u*9));p=np.stack([x+u*w,Y],1)[:max(2,int(len(u)*e))];c.drawPath(poly(spline(p,len(p)*4),False),ln(h,wd_,a))
def letter(c,x,y,s,t=9.,r=0.,k=1.,lines=7,sig=None,bg='FFF8E6',ink='4A4A6A',head=False):
    """a letter, never readable; sig = seconds since the big signature starts"""
    if k<=0:return
    G(c,x,y,s*k,r);rect(c,-210,-286,440,600,NV,.2);rect(c,-220,-300,440,600,bg);head and (rect(c,-150,-268,300,12,ink),rect(c,-90,-246,180,8,ink))
    for i in range(lines):scrib(c,-176,-196+46*i,(350,340,356,210)[i%4],t-.1*i,i+3,ink,.75)
    if sig is not None:
        q=spline([(-150,214),(-110,130),(-84,226),(-50,170),(-20,214),(10,176),(44,216),(80,160),(110,212),(170,190)],90);n=int(90*min(1,max(0,sig/1.2)));n>1 and c.drawPath(poly(q[:n],False),ln('22408A',13));sig>1.2 and c.drawPath(poly(spline([(-160,250),(0,236),(180,246)],20),False),ln('22408A',8))
    c.restore()
def wst(c,x,y,s,h='B83A50',r=0.,fake=0.,k=1.):
    """a two cent stamp, drawn by us: a head from the side, no real engraving"""
    if k<=0:return
    G(c,x,y,s*k,r);q=skia.Path();q.addRect(skia.Rect.MakeXYWH(-150,-180,300,360));c.save();c.translate(8,12);c.drawPath(q,pt(NV,.2));c.restore();rect(c,-150,-180,300,360,'FFF6E6')
    for i in range(10):[c.drawCircle(-150+i*33.3,yy,9,pt('D8CBB4',.9)) for yy in(-180,180)]
    for i in range(12):[c.drawCircle(xx,-180+i*32.7,9,pt('D8CBB4',.9)) for xx in(-150,150)]
    rect(c,-124,-152,248,304,h);c.drawPath(ell(0,-24,96,112),pt(lt(h,.75)));c.save();c.clipPath(ell(0,-24,96,112),skia.ClipOp.kIntersect,True);f=dk(h,.25)
    c.drawPath(smooth([(-46,100),(-60,56),(-20,40),(-22,14),(-44,-10),(-46,-60),(-14,-92),(30,-84),(48,-50),(48+10*fake,-26),(62+14*fake,-8),(48,0),(50,22),(30,34),(16,40),(40,60),(60,100)],100),pt(f));c.drawPath(smooth([(-30,-6),(-58,-20),(-66,-60),(-34,-104),(16,-104),(40,-76),(8,-66),(-14,-34)],60),pt(lt(h,.9)));c.drawPath(smooth([(-44,-8),(-76,10),(-84,44),(-54,34)],30),pt(lt(h,.9)));c.restore()
    rect(c,-124,104,248,48,dk(h,.15));text(c,'2 CENTS' if fake<.5 else '2 CENTZ' if 0 else '2 CENTS',0,142,44,'FFF6E6');[c.drawLine(-118+i*(22+3*fake),-148,-118+i*(22+3*fake),-138,ln('FFF6E6',4)) for i in range(11)];c.restore()
def sheetst(c,x,y,s,n=3,m=2,r=0.):
    G(c,x,y,s,r);[wst(c,(i-(n-1)/2)*292,(j-(m-1)/2)*352,1.) for i in range(n) for j in range(m)];c.restore()
def bill(c,x,y,s,r=0.,k=1.,h='8FBF8A'):
    if k<=0:return
    G(c,x,y,s*k,r);rr(c,-104,-46,220,104,8,pt(NV,.2));rr(c,-110,-52,220,104,8,pt(h));rr(c,-100,-42,200,84,6,ln(dk(h,.3),5));c.drawCircle(0,0,28,pt(dk(h,.25)));text(c,'$',0,17,48,'FFFFFF');c.restore()
def check_(c,x,y,s,r=0.,k=1.,bad=0.):
    if k<=0:return
    G(c,x,y,s*k,r);rr(c,-182,-82,380,180,10,pt(NV,.2));rr(c,-190,-90,380,180,10,pt('D6E6EE'));rr(c,-170,-70,120,14,6,pt('7A94AC'));rr(c,-170,-20,220,8,4,pt('7A94AC'));rr(c,90,-36,80,36,4,pt('FFFFFF'));text(c,'$',108,-6,30,'46507A');scrib(c,20,46,140,9.,int(x)%7+1,'22408A',.9);c.restore()
def cal(c,x,y,s,big,small='',k=1.,h=RD,bg='FFFFFF'):
    if k<=0:return
    G(c,x,y,s*k);rr(c,-132,-122,280,270,22,pt(NV,.2));rr(c,-140,-130,280,270,22,pt(bg));rr(c,-140,-130,280,76,22,pt(h));rect(c,-140,-80,280,26,h);[rr(c,d*70-9,-150,18,46,8,pt(NV)) for d in(-1,1)];small and text(c,small,0,-74,44,'FFFFFF');text(c,big,0,78,118 if len(big)<5 else 92,NV);c.restore()
def plate(c,s,x,y,t,sz=54,h='FFF3DA',bg='7A4A2E',r=0.):
    k=back(t/.3)
    if k<=0:return
    w=font(sz).measureText(s);G(c,x,y,k,r);rr(c,-w/2-30,-sz*.72,w+60,sz*1.44,10,pt(bg));rr(c,-w/2-20,-sz*.72+10,w+40,sz*1.44-20,6,ln('E8C27A',4));text(c,s,0,sz*.35,sz,h);c.restore()
def cross_(c,x,y,s,k,h=RD):
    if k>0:u=back(k);[c.drawPath(tube([(x-d*s*u,y-s*u),(x+d*s*u,y+s*u)],s*.2),pt(h)) for d in(-1,1)]
def recon(c,t,x=1590,y=1010):label(c,'OUR OWN RECONSTRUCTION',x,y,t,40)
# ------------------------------------------------ the mail car and the coffin
def coffin(c,x,y,s,lid=0.,cut=0.,h='8E5B36',hd='C9973E',inner=None):
    """long box, seen from the side; lid 0 = closed, 1 = up. cut = how far the side is made see-through"""
    G(c,x,y,s);c.drawPath(ell(0,6,330,18),pt(NV,.3));B=[(-300,-150),(300,-150),(276,0),(-276,0)]
    if lid>0:
        z=170*sin(min(1,lid)*pi/2);o=10*lid;c.drawPath(poly([(-306,-156),(306,-156),(290,-156-z-o),(-290,-156-z-o)]),pt(dk(h,.35)));c.drawPath(poly([(-284,-158),(284,-158),(270,-146-z),(-270,-146-z)]),pt('D9C2B0'));[c.drawLine(-240+i*80,-158,-230+i*77,-150-z,ln('BFA592',5)) for i in range(7)]
        inner and inner(c)
    fill(c,poly(B),h,12,.24);[c.drawLine(-290+j*6,-108+j*50,290-j*6,-108+j*50,ln(dk(h,.18),4)) for j in(0,1)]
    if cut>0:
        c.save();c.clipPath(poly([(-272,-134),(272,-134),(256,-14),(-256,-14)]),skia.ClipOp.kIntersect,True);rect(c,-300,-160,600,170,'3A2432',cut);inner and lid<=0 and inner(c);c.restore();c.drawPath(poly([(-272,-134),(272,-134),(256,-14),(-256,-14)]),ln_('FFE9B8',6,(22,14),cut))
    [ (c.drawCircle(q,-76,11,pt(dk(hd,.2))),c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(q-34,-96,q+34,-40),0,180),ln(hd,9))) for q in(-190,0,190) if cut<=0]
    if lid<=0:fill(c,poly([(-316,-150),(316,-150),(296,-186),(-296,-186)]),dk(h,.06),8,.2);c.drawLine(-290,-179,290,-179,ln(lt(h,.25),4))
    c.restore()
def sack(c,x,y,s,h='B9A67E',tag_=True,flat_=0.):
    G(c,x,y,s);c.scale(1+.25*flat_,1-.6*flat_);fill(c,smooth([(-84,0),(-96,-70),(-66,-140),(-26,-168),(26,-168),(66,-140),(96,-70),(84,0),(0,8)],70),h,10,.2);fill(c,smooth([(-30,-164),(-52,-206),(0,-196),(52,-206),(30,-164)],30),dk(h,.08),4,.2);c.drawLine(-30,-166,30,-166,ln('6B4E36',9));rect(c,-40,-104,80,8,dk(h,.3));text(c,'MAIL',0,-48,44,dk(h,.45));c.restore()
def parcel(c,x,y,w,h,k='C99A66',tape='E9DDBE'):
    x,y=float(x),float(y);fill(c,poly([(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y),(x-w/2,y)]),k,9,.18);rect(c,x-6,y-h,12,h,tape);rect(c,x-w/2,y-h*.55,w,9,tape);rr(c,x-w*.4,y-h*.42,w*.3,h*.22,3,pt('FFF6E6'))
def lamp(c,t,x=960,L=150,a=.10,on=1.):
    q=a*sin(t*2.1);px,py=x+sin(q)*L,-10+cos(q)*L;c.drawLine(x,-20,px,py,ln('2A2436',7))
    if on>0:
        [c.drawCircle(px,py+30,r,pt('FFD98A',z*on)) for r,z in((420,.05),(300,.07),(190,.10),(110,.18))]
    c.drawPath(poly([(px-58,py+22),(px+58,py+22),(px+22,py-14),(px-22,py-14)]),pt('4A4258'));c.drawCircle(px,py+30,24,pt('FFF3C8' if on>0 else '6A6078'));return px,py
def nightland(c,t,v=260,dark=1.):
    sky(c,[(0,'101A44'),(300,'1B2A5E'),(560,'2C3F78')]);stars(c,t*.3,90);[c.drawPath(ell((i*430-t*v*.12)%2400-240,650,330,90),pt('16224E')) for i in range(6)]
    for i in range(9):x=(i*270-t*v)%2430-240;c.drawPath(tube([(x,820),(x+4,660)],[12,8]),pt('0C1433'));c.drawCircle(x,640,60,pt('0F1A40'));
    rect(c,-20,800,1960,400,'0D1536');[c.drawCircle((i*760-t*v*.4)%2300-160,770,8,pt('FFE7A8')) for i in range(3)]
def mailcar(c,t,on=1.,door=1,h='6E4B3C',x0=0):
    """the inside of the car, always rocking a little"""
    c.translate(2.2*sin(t*9.3),2.6*sin(t*13.1)+1.5*sin(t*7.7));c.drawPaint(pt(h));[rect(c,i*120-20-x0%120,-20,6,900,dk(h,.25)) for i in range(18)];rect(c,-20,-20,1980,60,dk(h,.4));rect(c,-20,250,1980,14,dk(h,.3))
    if door:
        c.save();c.clipRect(skia.Rect.MakeXYWH(1420,150,330,620));nightland(c,t);c.restore();c.drawRect(skia.Rect.MakeXYWH(1420,150,330,620),ln(dk(h,.45),20));[c.drawLine(1420,y,1750,y,ln(dk(h,.45),10)) for y in(520,600)]
    # pigeon holes
    rect(c,90,170,560,470,dk(h,.42))
    for i in range(7):
        for j in range(5):
            x,y=104+i*78,184+j*90;rect(c,x,y,68,80,dk(h,.6));n=(i*5+j*3)%4;[rect(c,x+8+q*12,y+22+(q*7+i)%12,9,58-(q*7+i)%12,('F3E7CF','D9C9A8','BFD0DC')[(q+i)%3]) for q in range(n+1)]
    rect(c,-20,800,1980,300,'4E3630');[rect(c,-20,800+i*62,1980,5,'3E2A28') for i in range(5)]
def dim(c,k,x=960,y=560,r=520):
    """dark room, with a soft hole where the lamp shines"""
    if k<=0:return
    c.saveLayer(None,None);c.drawPaint(pt('0B0F2C',k))
    for i,q in enumerate((1.,.82,.66,.5)):p=skia.Paint(AntiAlias=True,Color=col('000000',.34),BlendMode=skia.BlendMode.kDstOut);c.drawPath(ell(x,y,r*q*1.25,r*q),p)
    c.restore()
def wheel(c,x,y,r,a,h='2A2A3A'):
    c.drawCircle(x,y,r,pt(h));c.drawCircle(x,y,r*.8,pt(lt(h,.18)));[c.drawLine(x,y,x+cos(a+i*pi/3)*r*.78,y+sin(a+i*pi/3)*r*.78,ln(h,r*.13)) for i in range(6)];c.drawCircle(x,y,r*.2,pt('C9D2DA'))
def rcar(c,x,y,s,d,h='5E3A3E',lit=1.,name='U.S. MAIL',n=5):
    """one railway car; d = distance travelled in drawing units, so the wheels roll exactly along"""
    G(c,x,y,s);rr(c,-330,-250,660,206,18,pt(h));rr(c,-330,-262,660,40,18,pt(dk(h,.35)));rect(c,-330,-92,660,14,'E8C27A');rect(c,-300,-46,600,20,'23233A');text(c,name,0,-104,44,'F3E3C8')
    for i in range(n):q=-270+i*540/(n-1);(rr(c,q-34,-208,68,58,6,pt('FFE3A0' if lit else '2A2E4A')))
    [wheel(c,q,-26,28,d/28) for q in(-250,-180,180,250)];c.drawLine(330,-40,372,-40,ln('23233A',14));c.restore()
def diesel(c,x,y,s,d,t,h='C9472E'):
    """a 1950 style engine, no real railway"""
    G(c,x,y,s);[c.drawPath(poly([(330,-150),(1200,-330),(1200,40)]),pt('FFE9B0',a)) for a in(.10,)];fill(c,smooth([(-330,-250),(180,-250),(270,-190),(330,-150),(356,-90),(350,-46),(-330,-46)],90),h,12,.2);rect(c,-330,-128,676,34,'F3E3C8');rr(c,150,-226,70,54,8,pt('9CD0EA'));[rr(c,-280+i*92,-214,58,40,10,pt(dk(h,.35))) for i in range(4)];c.drawCircle(322,-150,17,pt('FFF3C8'));rect(c,-310,-48,620,22,'23233A');[wheel(c,q,-26,28,d/28) for q in(-250,-180,150,220)];c.restore()
def steamer(c,x,y,s,d,t,h='2E3444',smoke_=1.):
    G(c,x,y,s);smoke_ and steam(c,236,-330,t,9,10,260,.6*smoke_,.9,3,dr=-190 if smoke_>.7 else -30,h='B9C0CC');rr(c,-320,-276,170,226,10,pt(dk(h,.1)));rr(c,-340,-296,214,30,10,pt(h));rr(c,-290,-240,96,80,8,pt('FFD98A'));fill(c,tube([(-150,-160),(250,-160)],[76,76]),h,14,.24);[rect(c,q,-236,12,152,dk(h,.3)) for q in(-60,60,180)];fill(c,poly([(206,-226),(266,-226),(280,-320),(192,-320)]),h,6,.2);c.drawCircle(326,-160,44,pt(lt(h,.18)));c.drawCircle(346,-160,20,pt('FFF3C8'));c.drawPath(poly([(270,-56),(380,0),(270,0)]),pt('8A3A30'));rect(c,-320,-76,600,24,'8A3A30')
    a=d/62;[wheel(c,q,-62,62,a,'3A2A34') for q in(-190,-50,90)];wheel(c,230,-28,28,d/28,'3A2A34');p=[(q+cos(a)*36,-62+sin(a)*36) for q in(-190,-50,90)];c.drawLine(*p[0],*p[2],ln('C9D2DA',13));c.drawLine(*p[2],250,-62,ln('AEB7C8',11));c.restore()
def rails(c,y,h='6A6078',tie='4A3A40'):
    [rect(c,i*92-10,y+4,52,14,tie) for i in range(22)];rect(c,-20,y-4,1960,10,h)
# ------------------------------------------------ rooms
def room(c,t,wall='D9B98A',st='CFAE7E',floor='8A5E3C',y=820,w=120):
    c.drawPaint(pt(wall));[rect(c,i*w,-10,w/2,y+10,st) for i in range(int(1920/w)+1)];rect(c,-20,y-26,1960,28,lt(wall,.4));rect(c,-20,y,1960,400,floor);[c.drawLine(-20,y+44+54*i,1940,y+44+54*i,ln(dk(floor,.18),5)) for i in range(5)]
def window_(c,x,y,w,h,fn,fr='7A4A2E'):
    c.save();c.clipRect(skia.Rect.MakeXYWH(x,y,w,h));fn(c);c.restore();c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),ln(fr,18));c.drawLine(x+w/2,y,x+w/2,y+h,ln(fr,9));c.drawLine(x,y+h*.5,x+w,y+h*.5,ln(fr,9))
def desk_(c,x0,x1,y,h='8A5432',b=1100,panel_=True):
    rect(c,x0,y,x1-x0,b-y,h);rect(c,x0-16,y-10,x1-x0+32,34,lt(h,.18));rect(c,x0,y+24,x1-x0,12,dk(h,.25));panel_ and [rr(c,x0+30+i*230,y+64,200,b-y-110,10,ln(dk(h,.25),6)) for i in range(int((x1-x0-40)//230))]
def shelf(c,x,y,w,fn,n,h='6E4630'):rect(c,x,y,w,16,h);[fn(c,x+(i+.5)*w/n,y,i) for i in range(n)]
def court(c,t):
    c.drawPaint(pt('6E4A38'));[rect(c,i*200-10,60,170,640,'7E5640') for i in range(11)];[rr(c,i*200+6,90,138,580,10,ln('5A3A2C',7)) for i in range(11)];wallclock(c,1075,330,t);rect(c,-20,800,1960,300,'4A3228');desk_(c,1180,1800,520,'5B3626',820);c.drawCircle(1490,250,96,pt('C9973E'));c.drawCircle(1490,250,78,pt('5B3626'));c.drawPath(poly([(1490,196),(1504,236),(1546,236),(1512,260),(1526,302),(1490,276),(1454,302),(1468,260),(1434,236),(1476,236)]),pt('E8C27A'))
def wallclock(c,x,y,t):
    a=.22*sin(t*3.1);rr(c,x-46,y-50,92,210,14,pt('4A2E22'));c.drawLine(x,y+30,x+sin(a)*90,y+30+cos(a)*90,ln('C9973E',6));c.drawCircle(x+sin(a)*90,y+30+cos(a)*90,15,pt('E8C27A'));c.drawCircle(x,y,38,pt('FFF3DA'));[c.drawLine(x,y,x+cos(q)*l,y+sin(q)*l,ln('2A2436',5)) for q,l in((-1.1,20),(.6+t*.02,28))]
def pulse(c,x,y,t,h=RD,R=70):[c.drawCircle(x,y,14+R*u,ln(h,7,(1-u)*.8)) for u in((t*.6)%1,(t*.6+.5)%1)]
def judge(c,t,x=1490,y=520,k='2A2436'):
    G(c,x,y);c.save();c.clipRect(skia.Rect.MakeLTRB(-300,-400,300,-8));fill(c,smooth([(-120,40),(-110,-90),(-50,-140),(50,-140),(110,-90),(120,40)],50),k,10,.2);c.drawPath(poly([(-22,-140),(22,-140),(0,-70)]),pt('FFFFFF'));c.drawCircle(0,-190,50,pt('E9B592'));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-56,-250,56,-140),180,180),pt('D8D2CC'));b=max([0]+[1-abs((t%4.1)-q)/.09 for q in(1.3,3.2)]);[(c.drawPath(ell(d*17,-186,5,max(.8,6.5*(1-b))),pt('17152E'))) for d in(-1,1)];c.drawLine(-12,-164,12,-164,ln('8A5A48',4));c.restore();c.restore()
def gavel(c,x,y,t,s=1.):
    """t = seconds since the blow. The judge at (1490,520) holds it: hand on the handle, arm to the shoulder"""
    s*=.62;x+=62;a=-46 if t<-.35 else lerp(-46,0,sm((t+.35)/.35)**2) if t<0 else -10*abs(sin(t*9))*math.exp(-t*7);up=min(1.,-a/46)
    G(c,x,y,s);rr(c,-70,-16,140,18,6,pt('5B3626'));c.restore()
    px=x+150*s;py=y-34*s-34*up;q=math.radians(-a);hx=px-10*s*cos(q);hy=py-10*s*sin(q);sx=x+112;sy=y-92
    c.drawPath(tube([(sx,sy),((sx+hx)/2-16,(sy+hy)/2+16),(hx+8,hy+2)],[25,21,15]),pt('3D3550'))
    c.save();c.translate(px,py);c.scale(s,s);c.rotate(-a);c.drawLine(14,0,-150,0,ln('A8703E',16));rr(c,-188,-52,66,86,10,pt('8A4E2C'));rr(c,-194,-52,78,16,6,pt('C9973E'));rr(c,-194,18,78,16,6,pt('C9973E'))
    rr(c,-32,-21,44,42,17,pt('E9B592'));[c.drawLine(-20+13*i,-8,-20+13*i,17,ln('C98F6E',3)) for i in range(3)];c.restore()
def bars(c,x,y,w,h,k=1.):
    [rect(c,x+i*w/6-8,y,16,h*k,'3A4258') for i in range(7)];k>.9 and rect(c,x-10,y+h*.5,w+20,16,'3A4258')
# ------------------------------------------------ maps
US=[(-124.6,48.4),(-123,49),(-95,49),(-94.6,48.7),(-90,48),(-88,48.2),(-84.8,46.7),(-84,46),(-86.2,45.8),(-87.8,44.5),(-87.6,41.8),(-86.6,41.9),(-86.4,43.8),(-85,45.6),(-83.4,45.2),(-83.6,43.8),(-82.5,43),(-83.2,41.8),(-81,41.8),(-79,42.8),(-79,43.3),(-76.4,43.6),(-75,45),(-71.4,45.1),(-70,46.6),(-68.3,47.3),(-67.2,45),(-70.2,43.6),(-70.7,42),(-74,40.6),(-75.6,38),(-76,35.4),(-78.6,33.8),(-81.2,31.6),(-80.2,26.4),(-81,25.2),(-82.7,28),(-84.4,30),(-89.4,30.2),(-91.4,29.4),(-94.2,29.6),(-97.2,27.6),(-97.4,25.9),(-99.4,27.2),(-101.4,29.7),(-103,29),(-104.8,30.2),(-106.5,31.8),(-111,31.4),(-114.8,32.6),(-117.1,32.6),(-120.6,34.6),(-122.4,37.4),(-124.3,40.4),(-124,44)]
class Mp:
    """plain map: longitude and latitude to the screen; k = pixels per degree"""
    def __init__(s,lon,lat,k,x=960,y=560):s.a=(lon,lat,k,x,y);s.q=k/cos(math.radians(lat))
    def __call__(s,lo,la):lon,lat,k,x,y=s.a;return(x+(lo-lon)*k,y-(la-lat)*s.q)
    def land(s,c,P,h,shade=8):fill(c,poly([s(*p) for p in P]),h,shade,.16)
def usmap(c,m,h='E9D6A4',sea='4FA3C7',oth='D8D3BE'):
    c.drawPaint(pt(sea));m.land(c,[(-141,70),(-141,60),(-130,55),(-124,49),(-95,49),(-90,48),(-84,46.5),(-82,43),(-79,43.2),(-75,45),(-67,45),(-64,46),(-56,52),(-64,60),(-80,70)],oth,0);m.land(c,[(-117,32.5),(-106.5,31.8),(-97.4,25.9),(-96,18),(-106,22)],oth,0);m.land(c,[(-141,70),(-141,60.2),(-131,55),(-133,57),(-140,59.4),(-152,59),(-160,55.6),(-164,54.6),(-158,58.6),(-166,61),(-165,64.6),(-166,68),(-156,71)],h,0);m.land(c,US,h);[c.drawPath(poly([m(*q) for q in P_]),pt(sea)) for P_ in([(-92,46.8),(-88,48.6),(-84.6,46.8),(-87.6,46.6)],[(-83.2,41.8),(-79,42.9),(-81.4,42.8)],[(-79.6,43.3),(-76.3,43.5),(-76.6,44.2),(-79.2,43.8)],[(-82.4,43.1),(-81.6,44.6),(-80.4,44.6),(-81.4,45.8),(-84,45.9),(-83.4,44.4)])]
UK=[(-5.6,50.1),(1.3,51.2),(1.6,52.8),(-.2,53.8),(-1.6,55.4),(-2.2,57.5),(-5,58.5),(-5.6,56),(-3.2,54.6),(-4.6,53),(-5.1,51.8),(-3,51.4)];IRL=[(-10,52),(-6.4,52.2),(-6,54.4),(-8.4,55.2),(-10,54)]
def atlantic(c,m,sea='3E8FB8',h='E9D6A4'):
    c.drawPaint(pt(sea));[c.drawPath(poly(spline([(x,y),(x+50,y-12),(x+100,y)],8),False),ln('7FC3DE',5,.5)) for x in range(-60,2000,220) for y in range(60+(x//220%2)*60,1100,130)];[m.land(c,spline(L,150,True),h,10) for L in(s1.LAND[0],s1.LAND[1],s1.LAND[2],s1.LAND[3],s1.LAND[5])];m.land(c,UK,h,6);m.land(c,IRL,h,5)
def steamship(c,x,y,s,t,fx=1):
    G(c,x,y+4*sin(t*2),s);c.scale(fx,1);[steam(c,q,-150,t,5,6,130,.6,.5,int(q)+60,dr=-90,h='F4F6F8') for q in(-40,40)];[rr(c,q-15,-150,30,80,4,pt('E0703A')) for q in(-40,40)];rect(c,-130,-86,260,34,'F4F6F8');fill(c,poly([(-210,-54),(220,-54),(180,20),(-180,20)]),'2E3A52',7,.2);c.restore()
def dashp(c,P_,k,h=RD,w=11):
    if k>0:q=spline(np.array(P_,float),60);n=max(2,int(60*min(1,k)));c.drawPath(poly(q[:n],False),ln_(h,w,(24,20)));return q[n-1]
def city(c,m,lo,la,s,k,dx=0,dy=-46,sz=50,bg='FFFFFF'):
    if k>0:x,y=m(lo,la);c.drawCircle(x,y,15*min(1,back(k/.3)),pt(NV));c.drawCircle(x,y,8,pt('FFFFFF'));label(c,s,x+dx,y+dy,k,sz,bg=bg)
# ------------------------------------------------ things
def safe(c,x,y,s,r=0.,wet=0.,t=0.,h='4A5568',ghost=0.):
    G(c,x,y,s,r)
    if ghost>0:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-120,-280,240,280),14,14),ln_('FFFFFF',8,(22,16),ghost));c.restore();return
    [rr(c,d*82-22,-14,44,22,6,pt('23283A')) for d in(-1,1)];fill(c,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-120,-280,240,276),14,14)),h,12,.26);rr(c,-98,-258,196,232,10,ln(lt(h,.22),7));c.drawCircle(-30,-150,34,pt('C9D2DA'));c.drawCircle(-30,-150,22,pt('23283A'));[c.drawLine(-30+cos(a)*24,-150+sin(a)*24,-30+cos(a)*32,-150+sin(a)*32,ln(NV,4)) for a in np.linspace(0,2*pi,9)[:-1]];c.drawLine(44,-176,44,-120,ln('E8C27A',15));c.drawLine(26,-148,62,-148,ln('E8C27A',11));[rect(c,112,q,14,40,'23283A') for q in(-236,-90)]
    if wet>0:[drop(c,-96+i*39,-4+((t*1.5+i*.37)%1)**2*190,8,'BFEFFF',wet*(1-((t*1.5+i*.37)%1))) for i in range(6)];[c.drawPath(ell(q,-266+a,14,40),pt('5E8A5A')) for q,a in((-90,16),(70,6))]
    c.restore()
def ball(c,x,y,s,t,k=1.,fn=None):
    """a glass ball on a stand"""
    G(c,x,y,s*k);c.drawPath(poly([(-90,0),(90,0),(60,-50),(-60,-50)]),pt('7A4A2E'));[c.drawCircle(0,-170,r,pt('C9A8FF',a)) for r,a in((210,.10),(176,.16))];c.save();c.clipPath(ell(0,-170,140),skia.ClipOp.kIntersect,True);rect(c,-150,-320,300,310,'5A3E9A');[c.drawPath(ell(-70+60*i+20*sin(t+i),-150+30*cos(t*.8+i*2),70,34),pt('B79AF0',.35)) for i in range(4)];fn and fn(c);c.restore();c.drawPath(poly(spline([(-100,-220),(-70,-268),(-20,-290)],12),False),ln('FFFFFF',12,.7));c.drawCircle(0,-170,140,ln('E3D4FF',5,.8));c.restore()
def banana(c,x,y,s,r=0.,h='FFD23F'):
    G(c,x,y,s,r);fill(c,smooth([(-70,-30),(-50,14),(0,36),(52,14),(76,-34),(66,-36),(40,-8),(0,2),(-40,-10),(-60,-36)],60),h,5,.2);c.drawLine(72,-34,80,-50,ln('7A5A2E',9));c.drawCircle(-66,-32,5,pt('7A5A2E'));c.restore()
def bunch(c,x,y,s):[banana(c,x+q*14*s,y+abs(q)*4*s,s,q*13) for q in(-2,-1,0,1,2)];c.drawCircle(float(x+4*s),float(y-44*s),11*s,pt('7A5A2E'))
def orange(c,x,y,r):fill(c,ell(x,y,r),'F28C28',r*.2,.2);c.drawPath(ell(x+r*.2,y-r*.95,r*.3,r*.14,-.4),pt('4C9A4E'))
def crate(c,x,y,w,fn,h='A8703E'):fn(c);rect(c,x-w/2,y-70,w,70,h);[c.drawLine(x-w/2,y-24*i,x+w/2,y-24*i,ln(dk(h,.25),5)) for i in range(3)]
def police30(c,x,y,s,t,v=0.,modern=True,fx=1):
    """police car, no real badge"""
    G(c,x,y,s);c.scale(fx,1);fill(c,smooth([(-250,-60),(-240,-110),(-150,-124),(-90,-190),(80,-190),(150,-120),(240,-106),(258,-56),(240,-30),(-240,-30)],90),'F4F6F8',10,.18);c.drawPath(poly([(-130,-122),(-80,-176),(-6,-176),(-6,-122)]),pt('7FB4D0'));c.drawPath(poly([(10,-122),(10,-176),(72,-176),(126,-122)]),pt('7FB4D0'));rect(c,-246,-92,498,24,'2F5EA8');text(c,'POLICE',0,-70,30,'FFFFFF') if fx>0 else 0;f=int(t*4)%2;rr(c,-50,-212,46,22,6,pt('E0453A' if f else '8A2E34'));rr(c,4,-212,46,22,6,pt('3E8FF0' if not f else '27457E'));[c.drawCircle(q,-206,60,pt(h,.16)) for q,h,o in((-28,'E0453A',f),(28,'3E8FF0',1-f)) if o];[(c.drawCircle(q,-28,38,pt('23233A')),c.drawCircle(q,-28,18,pt('C9D2DA')),c.drawLine(q,-28,q+18*cos(v/38),-28+18*sin(v/38),ln('6A7488',5))) for q in(-150,150)];c.restore()
def usps(c,x,y,s,t,sign_='POST OFFICE',h='C9694A',snow=0.):
    """tiny post office"""
    G(c,x,y,s);rect(c,-330,-300,660,300,h);[c.drawLine(-330,-24-34*i,330,-24-34*i,ln(dk(h,.14),4)) for i in range(8)];fill(c,poly([(-380,-290),(380,-290),(300,-430),(-300,-430)]),'5A5E70',12,.2);snow>0 and c.drawPath(smooth([(-384,-284),(-300,-440),(0,-452),(300,-440),(384,-284),(200,-318),(0,-300),(-200,-322)],70),pt('F6FAFF'));rr(c,-200,-280,400,62,8,pt('2F5EA8'));text(c,sign_,0,-233,50,'FFFFFF');rr(c,-60,-196,120,196,6,pt('3E4A66'));rr(c,-44,-180,88,90,4,pt('BFE0EE'));c.drawCircle(40,-70,7,pt('E8C27A'));[(rr(c,q,-190,130,100,6,pt('F4F6F8')),rr(c,q+10,-180,110,80,4,pt('9CD0EA')),c.drawLine(q+65,-180,q+65,-100,ln('F4F6F8',6))) for q in(-250,120)];c.drawLine(300,0,300,-560,ln('C9D2DA',8));w=[(300+i*14,-552+8*sin(t*4-i*.6)*(i/8)) for i in range(10)];[c.drawPath(poly([(a,b+j*12) for a,b in w]+[(a,b+j*12+12) for a,b in w[::-1]]),pt('E0453A' if j%2==0 else 'FFFFFF')) for j in range(6)];c.drawPath(poly([(a,b) for a,b in w[:5]]+[(a,b+36) for a,b in w[:5][::-1]]),pt('2F5EA8'));c.restore()
def flash(c,x,y,a,L=520,w=.17,h='FFF3C8',k=.32):c.drawPath(poly([(x,y),(x+cos(a-w)*L,y+sin(a-w)*L),(x+cos(a+w)*L,y+sin(a+w)*L)]),pt(h,k));G(c,x,y,1,math.degrees(a));rr(c,-46,-13,52,26,8,pt(NV));c.restore()
def silh(c,x,y,s,h='2A2440',long=True,q=True,t=9.):
    """somebody we do not draw: only an outline and a question mark"""
    G(c,x,y,s);c.drawPath(smooth([(-150,0),(-138,-110),(-56,-158),(56,-158),(138,-110),(150,0)],50),pt(h));c.drawPath(tube([(0,-190),(0,-140)],[30,34]),pt(h));c.drawPath(ell(0,-258,68,82),pt(h));long and (c.drawPath(ell(0,-290,84,64),pt(h)),c.drawPath(ell(0,-356,36,30),pt(h)));q and question(c,0,-246,130,t/.4);c.restore()
def hand(c,x,y,s,f=1,skin='F0BFA0',missing=False,r=0.,cuff='6E4A3A'):
    """a hand with fingers around a cup or on the counter, seen from above"""
    G(c,x,y,s,r);c.scale(f,1);fill(c,tube([(-300,40),(-120,20)],[70,62]),cuff,10,.2);fill(c,tube([(-130,20),(-60,10)],[46,50]),skin,6,.18);L=[(-70,-44,*((-18,-128) if missing else (66,-92))),(-10,-58,150,-84),(0,-22,176,-26),(0,16,160,34),(-14,52,118,84)]
    for i,(a,b,d,e) in enumerate(L):
        if i==1 and missing:fill(c,tube([(a,b),(a+36,b-5),(a+76,b-10)],[26,25,23],14),skin,5,.18);c.drawPath(poly(spline([(a+62,b-24),(a+72,b-10),(a+64,b+6)],8),False),ln(dk(skin,.2),4));continue
        fill(c,tube([(a,b),((a+d)/2,(b+e)/2-5),(d,e)],[26,23,20],14),skin,5,.18);c.drawPath(ell(d+4,e-1,11,12),pt(lt(skin,.45)))
    fill(c,smooth([(-90,-50),(0,-76),(34,-20),(26,50),(-20,84),(-90,66)],60),skin,8,.18);c.restore()
def foots(c,P_,n,h='A9BCD6',s=1.):
    """footprints along a line, n = how many are there"""
    q=spline(np.array(P_,float),200);L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(q,axis=0).T))]);m=int(L[-1]/46)
    for i in range(min(m,int(n))):
        a=np.interp((i+.5)*46,L,np.arange(200));p=q[int(a)];v=nz(q[min(199,int(a)+2)]-q[max(0,int(a)-2)]);o=np.array([-v[1],v[0]])*(13 if i%2 else -13);k=s*(.45+.55*min(1,max(0,(p[1]-520)/420)));G(c,p[0]+o[0]*k,p[1]+o[1]*k,k,math.degrees(math.atan2(v[1],v[0])));c.drawPath(ell(4,0,15,8),pt(h));c.drawPath(ell(-17,0,7,6),pt(h));c.restore()
    return m
def snowwood(c,t,lake=0.,n=0.):
    f=lambda a:mixc(a,'2A3560',n);sky(c,[(0,f('A9C4DC')),(240,f('C6D8E8')),(470,f('E8EEF2'))]);wavy(c,560,f('A9BDD0'),26,.003,.4);[fir(c,x,600+14*sin(x),.8,f('6E8A94'),t,True) for x in range(20,1940,120)];wavy(c,640,f('F2F7FC'),14,.004,1.)
def under_ice(c,t,y=300,hole=None):
    """the lake cut open: ice on top, dark water below"""
    sky(c,[(0,'A9C4DC'),(120,'D6E4EE')]);rect(c,-20,y,1960,1000,'1E4A66');[rect(c,-20,y+170*i,1960,900,mixc('1E4A66','0C1E3A',i/5)) for i in range(1,6)];rect(c,-20,y,1960,74,'DDF0F8');rect(c,-20,y+58,1960,20,'A9D2E6');[c.drawLine(80+i*240,y+8,130+i*240,y+56,ln('BFE0EE',5)) for i in range(8)];rect(c,-20,y-20,1960,24,'FFFFFF')
    if hole:x,w=hole;rect(c,x-w/2,y-22,w,102,'2A6A8A');c.drawLine(x-w/2,y+6+4*sin(t*3),x+w/2,y+6+4*sin(t*3+1),ln('BFEFFF',7))
    [c.drawCircle((i*197+20*sin(t+i))%1920,y+120+(i*131)%640,4,pt('BFEFFF',.3)) for i in range(26)];wavy(c,1000,'24303E',18,.004,1.)
def diver(c,x,y,s,t,f=1):
    G(c,x,y+8*sin(t*1.4),s);c.scale(f,1);k=14*sin(t*3.2);[c.drawPath(tube([(-60,6+d*8),(-140,10+d*(12+k*d)),(-200,8+d*(20+k*1.4*d))],[17,14,10]),pt('23283A' if d>0 else '181C2E')) for d in(-1,1)];[c.drawPath(poly([(-200,8+d*(20+k*1.4*d)-8),(-262,d*(26+k*1.8*d)+2),(-250,d*(26+k*1.8*d)+34),(-200,16+d*(20+k*1.4*d))]),pt('FFCD40')) for d in(-1,1)];rr(c,-70,-58,110,34,16,pt('E0A83A'));fill(c,tube([(-64,0),(40,0)],[30,34]),'2E3650',7,.2);c.drawPath(tube([(30,10),(80,34),(130,24)],[15,13,11]),pt('2E3650'));c.drawCircle(78,-14,32,pt('2E3650'));rr(c,78,-34,36,34,10,pt('9CE0F0'));c.drawPath(poly([(140,20),(600,-60),(600,150)]),pt('FFF3C8',.16));rr(c,126,12,34,20,6,pt('FFCD40'));c.restore();[c.drawCircle(x+60*s*f+10*sin(i*2+t),y-40*s-((t*70+i*46)%260),4+i%3*2,ln('BFEFFF',3,.7)) for i in range(6)]
def van(c,x,y,s,fx=1):G(c,x,y,s);c.scale(fx,1);rr(c,-200,-200,300,170,14,pt('4A5A78'));c.drawPath(poly([(100,-190),(170,-120),(210,-110),(210,-30),(100,-30)]),pt('4A5A78'));c.drawPath(poly([(112,-176),(158,-122),(112,-122)]),pt('BFE0EE'));[(c.drawCircle(q,-26,34,pt('23233A')),c.drawCircle(q,-26,15,pt('C9D2DA'))) for q in(-120,140)];c.restore()
def roomlight(c,k,h='0F1434'):k>0 and c.drawPaint(pt(h,k))
