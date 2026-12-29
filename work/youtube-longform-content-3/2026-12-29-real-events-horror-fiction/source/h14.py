"""worlds, people and things for ten stories that sound like horror fiction. All new. An adult of 1.70-1.75 m is 380 px at s = 1, so 217 px per metre (M)."""
from h6 import *
import h6
from s1 import rain
_cl=cl
def cl(jac,tro='2E3350',hair='4A3226',skin='E9B592',hk=None,hat='3A3446',band=None,**k):return _cl(jac,tro,hair,skin,hk,hat,band or dk(jac,.28),**{'cuff':dk(jac,.28),**k})          # cuffs in the colour of the clothes
REC='OUR RECONSTRUCTION'
def rl(c,x=1690,y=1010,s=REC):label(c,s,x,y,9.,38)
def T_(c,s,t,sz=66,y=110,bg='FFFFFF',x=800):label(c,s,x,y,t,min(sz,sz*1220/max(1,font(sz).measureText(s))),bg=bg)
def hp(x,g,s,f,ax,ay):return x+f*s*(ax+8),g+s*(-182+ay)
def hk(fn,f):
    """something held that must not be mirrored when the person looks left"""
    def h(c,h1,h2):c.save();c.translate(float(h1[0]),float(h1[1]));c.scale(f,1);fn(c);c.restore()
    return h
def shade_(c,x,y,w,h=None,a=.2):c.drawPath(ell(x,y,w,h or w*.12),pt('0E1330',a))
def grad_(c,x,y,w,h,a,b,ka=1.,kb=1.):c.drawRect(skia.Rect.MakeXYWH(float(x),float(y),float(w),float(h)),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,float(y)),skia.Point(0,float(y+h))],[col(a,ka),col(b,kb)])))
CLK=0.
def clk(t):
    global CLK;CLK=float(t)
def tpaper(c,x,y,w,h,R,t,k=1.,r=-1.,bg='FFF8E6',head=None,al='l',step=.14,own=True):
    """a paper with words; own = said on the paper itself that these are our words"""
    pcard(c,x+3*sin(CLK*1.3+x),y+5*sin(CLK*1.7+x),1.,t,R,k,r+.55*sin(CLK*1.5+x*.01),w=w,h=h,bg=bg,al=al,head=head,step=step)
    if own and k>.9:label(c,'OUR SUMMARY',x,y+h/2+38,9.,38)
# ================================================================ people
CREW=[cl('8A5A3E','33405E','4A3226','E9B592',bd='4A3226'),cl('3E6A6E','4A4038','2B1D2E','8A5636',mo='2B1D2E'),cl('B5803E','2E3A5E','8A5636','F0BFA0')]
W54=cl('B8506A','4A3A44','7A4A32','F0BFA0',man=False,skirt='7E3A52');DEP=[cl('A08A5E','6A5A40','4A3226','E9B592',hk='slouch',hat='7A6844',band='4A3E2A'),cl('A08A5E','6A5A40','2B1D2E','B87A52',hk='slouch',hat='7A6844',band='4A3E2A',mo='2B1D2E')]
POL54=cl('2F3F6A','232E4E','4A3226','F0BFA0',hk='cap',hat='2F3F6A',band='14204A');UW=[cl('E9E6DC','4A4A5E','8A8078','F0BFA0',gl=1),cl('D9E0E6','3A3A4A','3A2A22','E9B592')]
ST=[cl('6A7A9A','3A3A4A','4A3226','E9B592',hk='fedora',hat='4A4A5E',band='2A2A36'),cl('C27A4A','4A3A34','8A5636','F0BFA0',man=False,skirt='7A4A3A'),cl('5E7A5A','3E3A34','2B1D2E','8A5636'),cl('8A6A9A','4A3A54','C9A24B','F2C9A8',man=False,skirt='5A4468'),cl('9A8A6A','3A3A4A','6B4A34','E9B592',mo='6B4A34')]
NCF=[cl('7A5E46','3E3A3E','4A3226','D9A583',bd='4A3226',hk='slouch',hat='5E4C3A',band='3A2E24'),cl('6E7A8E','4A4450','7A4A32','F0BFA0',man=False,skirt='4E566A'),cl('9A7A4E','4A4038','6B4A34','E9B592')]
SCI=cl('8E7A5A','5E5240','6A5A4A','F0BFA0',mo='6A5A4A',hk='slouch',hat='7A6A4C',band='4A3E2A');LA=[cl('8AA0C4','5A6A8A','3A2A22','E9B592'),cl('D9A0A8','A87A84','6B3A2A','F0BFA0',man=False,skirt='B88690')];WARD=cl('4A4E5A','33363E','4A3226','E9B592',hk='bowler',hat='E8E4DA',band='8A8A90');OFC=cl('2E3A5A','232C46','6A5A4A','F0BFA0',hk='police',hat='2E3A5A',band='14204A')
COL=[cl('6E5238','4A3E34','8A7A6A','F0BFA0',hk='slouch',hat='3A3028',band='2A241E'),cl('8A6A4A','5E4A38','6B4A34','E9B592',man=False,hk='bonnet',hat='F0E4CC',band='B8A07A',skirt='6A4E36'),cl('4E5A48','3E382E','4A3226','D9A583',hk='slouch',hat='4A4034',band='2A241E'),cl('5E4A5A','3A3038','B9B0A8','F0BFA0',hk='slouch',hat='2E2830',band='4A3E44')]
KEN=[cl('9A5E4A','5A4A48','6B4A34','F0BFA0',man=False,hk='bonnet',hat='F4EBD6',band='C9A88A',skirt='6E8A9A'),cl('5E7AA0','6A5A44','8A5636','E9B592',hk='slouch',hat='C9A860',band='7A5A34',bd='8A5636'),cl('A08A5A','4A4A5E','B9B0A8','F0BFA0',hk='bowler',hat='4A4038',band='2A241E',mo='B9B0A8')]
IND=[cl('F0E8D8','C9BFA4','2B1D2E','8A5636',mo='2B1D2E'),cl('D9803E','A85A2E','1E1620','9A6440',man=False,skirt='C2562E'),cl('E9EEF2','4A5A7A','1E1620','8A5636',gl=1),cl('3E9A8A','2E6A5E','1E1620','9A6440',man=False,skirt='2F7A6E')]
MAT=[cl('D0B0C8','A88AA0','6B3A2A','F0BFA0',man=False,skirt='B090A8'),cl('8A9AB8','5E6A8A','4A3226','E9B592'),cl('5A6A4E','3A3E34','8A5636','E9B592',hk='fedora',hat='4A4A3E',band='2E2E26'),cl('7A4A3E','3A3440','3A2A22','D9A583',hk='cap',hat='5A4038')];COLE=cl('3A4668','2A3450','8A8078','F0BFA0',mo='8A8078')
ARC=[cl('3E5A7A','33404E','4A3226','E9B592',hk='knit',hat='2E4458',band='C9D2DA'),cl('8A4A3E','3A3A44','2B1D2E','E0B08E',hk='knit',hat='6E3A30',band='D9C9A0',bd='4A3226'),cl('5E6A4A','3A3E38','8A5636','F0BFA0',hk='knit',hat='4A543A',band='C9D2DA')];HUN=[cl('C9B08A','8A7456','1E1620','C98A5E',hk='knit',hat='A08860',band='F4EBD6'),cl('A8906A','75634A','1E1620','C98A5E',hk='knit',hat='8A744E',band='F4EBD6')];MUS=cl('4E7A86','3A4452','6B4A34','F0BFA0',man=False)
BRW=[cl('5A5046','3E3832','8A8078','E9B592',bd='8A8078'),cl('6A7484','4A4E5A','4A3226','E3B79A'),cl('8A7A8E','5E5466','5E3A2A','F0BFA0',man=False,skirt='6A5E72')];NEI=[cl('6A5A44','3A3630','4A3226','E9B592',hk='bowler',hat='3A3430',band='2A2622',mo='4A3226'),cl('4E5E5A','33383A','8A8078','F0BFA0',hk='slouch',hat='3E3A34',band='2A2622',bd='8A8078'),cl('7A5E66','4A3E46','6B4A34','F0BFA0',man=False,hk='bonnet',hat='D9CDBE',band='8A7A7A',skirt='54464E'),cl('5A5468','3A3646','3A2A22','D9A583',hk='bowler',hat='33303C',band='23202A')]
INVS=[cl('5E6E8A','3A4050','4A3226','E9B592',mo='4A3226'),cl('E9E6DC','4A5A6A','2B1D2E','8A5636',gl=1)];OK=[cl('7A4A3A','3A3438','4A3226','E9B592',hk='bowler',hat='3A3030',band='23202A',mo='4A3226'),cl('4A6A5E','33383A','8A5636','F0BFA0',hk='fedora',hat='4A4A44',band='2A2A26')]
# ================================================================ 1 / opening: the funhouse
FN=dict(wall='1E2450',wall2='262E62',floor='141838',floor2='2A3064')
def funhouse(c,t,lit=1.,side=0,cur=1.):
    """a corridor with a boarded wall, own clown-free decoration and a deep dark end where the figure hangs"""
    c.drawPaint(pt('10142E'));V=(960,470)                                                    # the vanishing point: every line of floor and walls runs to it
    far=(760,300,400,430)                                                                  # the far opening
    c.drawPath(poly([(-20,-20),(far[0],far[1]),(far[0],far[1]+far[3]),(-20,1140)]),pt(FN['wall']));c.drawPath(poly([(1940,-20),(far[0]+far[2],far[1]),(far[0]+far[2],far[1]+far[3]),(1940,1140)]),pt(FN['wall2']))
    c.drawPath(poly([(-20,1140),(far[0],730),(far[0]+far[2],730),(1940,1140)]),pt(FN['floor']))
    for sd in(-1,1):
        P_=[lerp(0,1,q)**1.7 for q in np.linspace(0,1,9)]
        for i in range(0,8,2):
            a,b=P_[i],P_[i+1];X=lambda q:(960+sd*lerp(200,980,q));Y0=lambda q:lerp(300,-20,q);Y1=lambda q:lerp(730,1140,q);c.drawPath(poly([(X(a),Y0(a)),(X(b),Y0(b)),(X(b),Y1(b)),(X(a),Y1(a))]),pt('2C5A78' if i%4==0 else '6A3560',.75))
        for q in(.30,.62):                                                                # round mirrors with a wavy rim
            x=960+sd*lerp(200,980,q);y=lerp(300,-20,q)*.0+lerp(470,440,q);r=lerp(34,120,q);c.save();c.translate(x,y);c.scale(.55,1);c.drawPath(smooth([(cos(a)*r*(1.14 if k%2 else .98),sin(a)*r*(1.14 if k%2 else .98)) for k,a in enumerate(np.linspace(0,2*pi,17)[:-1])],90),pt('C9973E'));c.drawPath(ell(0,0,r*.86,r*.86),pt('5E7FA0'));c.drawPath(poly(spline([(-r*.5,-r*.3),(-r*.2,-r*.6),(r*.1,-r*.68)],8),False),ln('CFE3F2',r*.07,.7));c.restore()
    for i in range(1,8):                                                                   # floor boards
        u=(i/8)**1.8;y=lerp(730,1140,u);c.drawLine(lerp(760,-20,u),y,lerp(1160,1940,u),y,ln(FN['floor2'],2+5*u))
    rect(c,*far,'080A1C');grad_(c,far[0],far[1],far[2],far[3],'060818','10142E')
    for i in range(12):                                                                    # a row of small lamps over the opening
        a=pi+pi*(i+.5)/12;x,y=960+cos(a)*225,316+sin(a)*96;on=.55+.45*sin(t*1.4+i);c.drawCircle(x,y,9,pt('FFCD6A',(.35+.6*on)*lit));glow(c,x,y,34,'FFB84E',.22*lit*on)
    # half a curtain in front of the figure
    [c.drawPath(poly([(760+i*34,300),(794+i*34,300),(792+i*34+5*sin(t*.8+i),728),(760+i*34+5*sin(t*.8+i-1),728)]),pt('4A2348' if i%2 else '5A2C56')) for i in range(int(4*cur))]
def figure(c,x=1010,y=318,s=.52,a=1.,sw=0.):
    """the figure at the far end: only a dark standing shape under a cloth, no face, no body"""
    G(c,x,y,s,sw);c.drawLine(0,-10,0,30,ln('0A0C1E',7));fill(c,smooth([(-6,24),(30,26),(44,70),(70,110),(74,250),(62,420),(66,560),(-60,560),(-54,420),(-66,250),(-62,110),(-38,70),(-28,30)],90),'1C2244',14,.35,a=a);[c.drawPath(poly(spline([(q,130),(q+8,300),(q-4,540)],12),False),ln('141936',5)) for q in(-30,6,40)];c.restore()
def tripod(c,x,g,s,f=1,rec=1.):
    """film camera on a tripod, lens at 1.5 m"""
    G(c,x,g,s);c.scale(f,1);[c.drawPath(tube([(0,-270),(q,0)],[7,5],4),pt('8A6A4A')) for q in(-92,96,14)];rr(c,-26,-286,52,22,5,pt('3A3E52'));fill(c,rectp(-86,-372,150,88),'3E4460',8,.25);rect(c,64,-352,44,44,'23283E');c.drawCircle(108,-330,26,pt('23283E'));c.drawPath(ell(113,-330,10,20),pt('7FB4D0'));[(c.drawCircle(q,-404,40,pt('2E3450')),c.drawCircle(q,-404,13,pt('8E99B8'))) for q in(-52,24)];c.drawCircle(-70,-356,8,pt('FF5B4D' if rec>.5 else '5A3A44'));rec>.5 and glow(c,-70,-356,26,'FF5B4D',.5);c.restore()
def flip(c,fn):
    """the same place seen from the other side"""
    c.save();c.translate(1920,0);c.scale(-1,1);fn();c.restore()
def boom(c,h1,h2):
    a,b=np.array(h1,float),np.array(h2,float);u=nz(a-b) if np.linalg.norm(a-b)>4 else np.array([.9,-.4]);p,q=b-u*50,a+u*190;c.drawPath(tube([p,q],[4,3],4),pt('AEB4C6'));c.save();c.translate(*map(float,q));c.rotate(math.degrees(math.atan2(u[1],u[0]))+28);rr(c,-8,-13,74,26,13,pt('5A6078'));c.restore()
def torch(c,h1,h2):a=np.array(h1,float);rr(c,a[0]-4,a[1]-9,50,17,6,pt('8E99A8'));rr(c,a[0]+42,a[1]-12,13,23,4,pt('C9D2DA'))
def lampst(c,x,g,s,k=1.,f=1):
    """a film light on a stand"""
    G(c,x,g,s);c.scale(f,1);[c.drawLine(0,-60,q,0,ln('6A7088',8)) for q in(-60,60,8)];c.drawLine(0,-50,0,-420,ln('6A7088',8));c.save();c.translate(0,-430);c.rotate(14);fill(c,poly([(-30,-34),(34,-46),(34,46),(-30,34)]),'3E4460',6,.2);rect(c,34,-46,9,92,mixc('6A7088','FFF1C8',k));c.restore();c.restore()
    if k>0:c.save();c.translate(x+f*44*s,g-420*s);c.scale(f*s,s);c.drawPath(poly([(0,-44),(620,-20),(620,360),(0,44)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(620,0)],[col('FFF1C8',.34*k),col('FFF1C8',0)])));c.restore()
# ================================================================ 10 Puget Sound
def car54(c,x,g,s,h='5E7A9A',f=1,old=False,shadow=True):
    """a sedan of the early fifties: 4.9 m long and 1.6 m high. The windscreen stands at local x 95..175"""
    G(c,x,g,s);c.scale(f,1);shadow and shade_(c,0,0,560,34,.25)
    fill(c,smooth([(-528,-96),(-520,-176),(-430,-214),(-300,-226),(-230,-300),(-150,-340),(20,-346),(100,-330),(176,-232),(330,-218),(470,-196),(524,-150),(530,-84),(480,-60),(-480,-60)],150),h,16,.24)
    c.drawPath(smooth([(-214,-232),(-160,-296),(-100,-316),(-56,-318),(-56,-228)],40),pt('BFD6E2'));c.drawPath(poly([(-36,-228),(-36,-320),(30,-322),(78,-308),(112,-228)]),pt('BFD6E2'))
    c.drawPath(poly([(100,-326),(116,-318),(190,-232),(172,-228)]),pt('DCEBF2'));c.drawPath(poly([(100,-326),(116,-318),(190,-232),(172,-228)]),ln(dk(h,.35),5))
    c.drawLine(-46,-226,-46,-84,ln(dk(h,.3),4));c.drawLine(112,-226,104,-84,ln(dk(h,.3),4));rr(c,60,-196,34,9,4,pt('E3E8EE'));rect(c,-520,-140,1040,9,lt(h,.35));rr(c,498,-112,46,34,10,pt('C9D2DA'));rr(c,-546,-112,46,34,10,pt('C9D2DA'));c.drawCircle(506,-168,22,pt('FFF3C8'));c.drawCircle(506,-168,22,ln('C9D2DA',6))
    if old:[c.drawPath(smooth([(a,-92),(a+30,-110),(a+64,-90),(a+30,-76)],20),pt('8A5A3E')) for a in(-300,220)];c.drawLine(-420,-180,-360,-168,ln(lt(h,.4),4))
    for q in(-330,330):c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(q-92,-168,q+92,16),180,180),pt(dk(h,.45)));c.drawCircle(q,-74,74,pt('23233A'));c.drawCircle(q,-74,42,pt('D9DEE4'));c.drawCircle(q,-74,20,pt('8E99A8'))
    c.restore()
PITS=[(-.42,-.28),(.18,-.42),(.44,.12),(-.12,.26),(-.60,.34),(.66,-.30)]
def pit(c,x,y,r,k=1.):
    if k<=0:return
    c.drawCircle(x,y,r*1.9*k,pt('FFFFFF',.55));c.drawCircle(x,y,r*k,pt('5A6E84'));c.drawCircle(x-r*.3,y-r*.3,r*.45*k,pt('FFFFFF'))
def screen_(c,x,y,w,h,t,n=4,r=7,k=1.,car='5E7A9A',wiper=True):
    """a windscreen from close by; w px = 1.3 m"""
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2-34,y-h/2-34,w+68,h+68),90,90),pt(car));p=skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),70,70));fill(c,p,'B9D2DE',0);c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);grad_(c,x-w/2,y-h/2,w,h,'D6E6EC','93B3C4');[c.drawPath(poly([(x+q,y-h/2),(x+q+90,y-h/2),(x+q-160,y+h/2),(x+q-250,y+h/2)]),pt('FFFFFF',.22)) for q in(-300,40,430)];[pit(c,x+a*w/2,y+b*h/2,r,back((k*n-i)/.6)) for i,(a,b) in enumerate(PITS[:n])];c.restore();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),70,70),ln('33404E',12))
    if wiper:c.drawLine(x-w*.1,y+h/2+10,x+w*.22,y+h*.18,ln('23283A',10)) if 0 else [(c.drawLine(x+q*w,y+h/2+12,x+(q+.20)*w,y+h*.34,ln('23283A',9)),c.drawLine(x+(q+.02)*w,y+h*.40,x+(q+.36)*w,y+h*.27,ln('23283A',7))) for q in(-.40,.03)]
def wet54(c,t,hor=560):
    """a town street under a gray sky: wet road, wooden houses, firs"""
    sky(c,[(0,'8F9CAA'),(220,'A6B1BC'),(400,'BCC5CC')]);clouds(c,t,10,90,n=5,h='AEB8C2');wavy(c,hor-60,'6E8078',26,.003,.5);[fir(c,x,hor+6*sin(x),1.5+.4*sin(x*3),'43605A',t) for x in(40,150,700,820,1240,1340,1880)]
    for x,w,h,r in((250,330,'C9BFA8','7A4A44'),(520,240,'9FB0A8','4E5A66'),(1010,340,'B8A08A','5A5468'),(1530,360,'C2C9CE','6E4A44')):rect(c,x-w/2,hor-190,w,200,h);[c.drawLine(x-w/2,hor-170+24*i,x+w/2,hor-170+24*i,ln(dk(h,.12),3)) for i in range(8)];c.drawPath(poly([(x-w/2-24,hor-184),(x,hor-310),(x+w/2+24,hor-184)]),pt(r));rr(c,x-w*.32,hor-146,58,70,3,pt('F3E3B4'));rr(c,x+w*.12,hor-128,54,138,3,pt(dk(r,.2)))
    rect(c,-20,hor+4,1960,70,'A9ADAE');rect(c,-20,hor+66,1960,14,'7E858C');rect(c,-20,hor+80,1960,600,'666F7C');[c.drawPath(ell((i*337)%1900,hor+140+(i*89)%360,120+(i*31)%90,9),pt('8A96A4',.5)) for i in range(9)]
def drizzle(c,t,a=.28):rainf(c,t,60,a,'E3EAF0',-14,5,1100)
def clipb(txt):
    def fn(c):rr(c,-6,-62,86,106,5,pt('8A5E3C'));rect(c,0,-50,74,88,'FFFDF4');rr(c,20,-68,34,14,4,pt('8E99A8'));[(rect(c,10,-36+i*22,12,12,'2F9E6B'),rect(c,28,-33+i*22,38,6,'8E8478')) for i in range(3)]
    return fn
def psmap(c,m,t):
    """the coast from Bellingham to Seattle, simplified"""
    c.drawPaint(pt('6F9FB8'));wv(c,t,'9CC4D6');m.land(c,[(-122.76,49.4),(-122.78,49.0),(-122.72,48.86),(-122.50,48.76),(-122.52,48.62),(-122.62,48.48),(-122.40,48.32),(-122.36,48.14),(-122.22,48.0),(-122.32,47.86),(-122.40,47.68),(-122.35,47.60),(-122.40,47.45),(-122.36,47.2),(-120,47.0),(-120,49.4)],'C9CFA8',10);m.land(c,[(-125.2,48.16),(-124,48.16),(-123.1,48.15),(-122.76,48.12),(-122.7,47.92),(-122.54,47.86),(-122.52,47.62),(-122.56,47.35),(-122.8,47.0),(-125.2,47.0)],'C9CFA8',10);m.land(c,spline([(-122.74,48.36),(-122.64,48.40),(-122.56,48.22),(-122.40,48.0),(-122.46,47.94),(-122.62,48.10)],40,True),'B9C398',6);m.land(c,[(-125.2,48.9),(-123.9,48.95),(-123.36,48.42),(-123.8,48.34),(-125.2,48.7)],'C9CFA8',8)
PSM=lambda:Mp(-122.6,48.18,430.,1010,580)
def lab54(c,t):
    room(c,t,'C9D4C6','BDCABC','7A6A58',850,200);window_(c,210,200,300,330,lambda c:(rect(c,200,190,320,350,'B4C2CC'),fir(c,300,540,1.4,'5A7A6E',t),fir(c,430,545,1.7,'4E6E64',t)));rect(c,1330,330,420,14,'7A5E44');rect(c,1330,520,420,14,'7A5E44');[(rr(c,1350+i*66,344-(70+12*(i%3)),44,70+12*(i%3)-14,6,pt(('8FB0A0','C98A5E','8A9AB8')[i%3])),rr(c,1356+i*66,534-(64+14*(i%2)),40,64+14*(i%2)-14,4,pt(('D9C08A','9AA8B8')[i%2]))) for i in range(6)]
# ================================================================ 9 Brown Mountain
def nightm(c,t,hor=600,st=90):
    sky(c,[(0,'0B1436'),(260,'142250'),(460,'21346C')]);stars(c,t,st);c.drawPath(poly([(-20,hor+20)]+[(x,hor-70-28*sin(x*.0017+.6)-7*sin(x*.011)) for x in range(-20,1960,20)]+[(1960,hor+20)]),pt('0D1838'));wavy(c,hor,'122347',10,.004,.2);wavy(c,hor+90,'172B4E',16,.003,1.4)
def rlight(c,x,y,r=5,k=1.,h='FFC86A'):
    if k>0:glow(c,x,y,r*6,h,.45*k);c.drawCircle(float(x),float(y),r,pt('FFE9B8',k))
def porch(c,t):
    """a wooden porch, floor at 960; the valley lies behind the rail"""
    rect(c,-20,940,1960,200,'4A3A3E');[rect(c,-20,968+i*42,1960,5,'3A2C32') for i in range(4)]
    for x in range(-10,1960,62):rect(c,x,770,12,176,'5A4648')
    rect(c,-20,752,1960,26,'6E565A');rect(c,-20,900,1960,16,'5A4648');[rect(c,x,-20,40,970,'5A4648') for x in(70,1882)]
def loco(c,x,g,s,t,f=1,mv=1.,beam=1.):
    """steam engine with tender and two cars; 3.9 m high"""
    G(c,x,g,s);c.scale(f,1)
    if beam>0:c.drawPath(poly([(330,-560),(1500,-760),(1500,-180),(330,-500)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(330,0),skia.Point(1500,0)],[col('FFF1C0',.6*beam),col('FFF1C0',0)])))
    for q in(-1880,-1120):rr(c,q,-640,700,520,16,pt('4A3A52'));[rr(c,q+50+i*108,-540,72,120,6,pt('FFD98A')) for i in range(6)];[c.drawCircle(q+z,-88,60,pt('1A1E38')) for z in(130,560)]
    rect(c,-400,-420,300,300,'262C4C');[c.drawCircle(q,-70,60,pt('1A1E38')) for q in(-330,-190)];rr(c,-90,-660,170,540,10,pt('2E355A'));rr(c,-50,-600,90,120,6,pt('FFB86A'));rr(c,60,-520,290,240,60,pt('343C64'));rect(c,60,-300,330,60,'23294A');rect(c,250,-690,60,190,'23294A');c.drawCircle(330,-530,34,pt('FFF3C8' if beam>0 else '8E8A78'));[(c.drawCircle(q,-100,96,pt('1A1E38')),c.drawCircle(q,-100,60,pt('4A5480'))) for q in(40,240)];c.drawPath(poly([(380,-240),(470,-20),(340,-20)]),pt('4A5480'));mv>0 and steam(c,280,-700,t,8,30,520,.42,1.3,4,dr=-260,h='A8B0CC');c.restore()
def station9(c,t,wet=0.):
    G(c,1480,850,1.);rect(c,-300,-330,560,330,'54404A');c.drawPath(poly([(-380,-320),(340,-320),(240,-450),(-260,-450)]),pt('33283A'));rr(c,-210,-230,110,130,5,pt('FFD98A'));rr(c,-60,-236,90,236,4,pt('2E2432'));c.restore()
def scope9(c,x,g,s,ang=-16,f=1):
    """a small telescope on a tripod, eyepiece at 1.5 m"""
    G(c,x,g,s);c.scale(f,1);[c.drawPath(tube([(0,-300),(q,0)],[8,5],4),pt('A8784A')) for q in(-84,88,10)];c.save();c.translate(0,-312);c.rotate(ang);rr(c,-104,-15,230,30,8,pt('C9973E'));rr(c,106,-22,56,44,8,pt('E0B45A'));rr(c,-140,-9,44,18,5,pt('6E4A34'));c.restore();c.restore()
SHARE=[('CARS',47,'FFC86A'),('TRAINS',33,'7FC8F0'),('STATIONARY',10,'F4F6F8'),('BRUSH FIRES',10,'FF7A4E')]
# ================================================================ 8 Los Angeles
def lasky(c,t,k=0.):sky(c,[(0,mixc('070A1C','5A6A92',k)),(260,mixc('0B1028','8A93AE',k)),(520,mixc('111736','C9B7AE',k)),(700,mixc('161D40','E9C9A8',k))])
def skyline(c,y=800,k='090C20',lights=0.,t=0.):
    """own low skyline with the tall white tower only as a shape"""
    x=-30
    for i in range(23):w=62+(i*41)%56;h=70+(i*67)%130;rect(c,x,y-h,w,h+6,k);[rect(c,x+12+j*20,y-h+18+22*r,9,11,'FFD98A',lights) for j in range(int((w-20)/20)) for r in range(int((h-24)/22)) if (i*7+j*3+r*5)%3==0 and lights>0];x+=w+6
    rect(c,1000,y-330,92,340,k);c.drawPath(poly([(1000,y-328),(1046,y-420),(1092,y-328)]),pt(k));[(rect(c,q,y-120,10,124,k),[c.drawPath(poly(spline([(q+5,y-120),(q+5+cos(a)*34,y-138+sin(a)*22),(q+5+cos(a)*54,y-110+sin(a)*30)],8),False),ln(k,7)) for a in np.linspace(pi*.95,pi*2.05,7)]) for q in(300,1420,1700)]
def beam8(c,x,y,ang,L=1300,w=.045,k=.5):
    a=ang;c.drawPath(poly([(x-6,y),(x+cos(a-w)*L,y+sin(a-w)*L),(x+cos(a+w)*L,y+sin(a+w)*L),(x+6,y)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(float(x),float(y)),skia.Point(float(x+cos(a)*L),float(y+sin(a)*L))],[col('DCE6F6',.62*k),col('B9C8E8',.10*k)])))
def bed8(c,x,g,s,h,hd='6E4A3E'):
    """a double bed from the side, 2 m long"""
    G(c,x,g,s);rect(c,-240,-236,26,236,hd);rect(c,214,-150,24,150,hd);rect(c,-220,-84,440,44,dk(hd,.2));rr(c,-216,-128,434,54,16,pt('E9E2D2'));rr(c,-120,-140,338,72,18,pt(h));c.restore()
# ================================================================ 7 the Dark Day
def green7(c,t,k=0.,sm_=0.):
    """a village green in New England; k = how dark it has become"""
    m=lambda a,b:mixc(a,b,k);sky(c,[(0,m('9CCBE0','5A4218')),(220,m('BFDDE2','7A5A20')),(420,m('E3E6CE','94702C'))]);k<.6 and glow(c,1540,250,260,'FFF3C0',.7*(1-k/.6));wavy(c,560,m('8FAE74','5A4A22'),20,.003,.7);
    for x,w,h in((300,300,'B9A488'),(1560,330,'C9B490')):hh=m(h,'5E4824');rect(c,x-w/2,430,w,190,hh);[c.drawLine(x-w/2,446+20*i,x+w/2,446+20*i,ln(dk(hh,.12),3)) for i in range(9)];c.drawPath(poly([(x-w/2-20,436),(x-w/2+30,330),(x+w/2-30,330),(x+w/2+20,436)]),pt(m('6A5648','38290F')));rect(c,x-22,276,44,80,m('8A5A48','452F16'));[rr(c,x+q,480,50,62,2,pt(mixc('9CB8C0','FFC24E',sm((k-.55)/.3)))) for q in(-110,60)];rr(c,x-26,500,52,122,2,pt(m('5A4238','30220E')))
    G(c,930,622,1.);hh=m('E9E2D0','7A622E');rect(c,-120,-210,240,210,hh);c.drawPath(poly([(-140,-206),(0,-300),(140,-206)]),pt(m('6A5648','38290F')));rect(c,-30,-380,60,100,hh);c.drawPath(poly([(-40,-376),(0,-520),(40,-376)]),pt(m('6A5648','38290F')));rr(c,-26,-112,52,112,2,pt(m('5A4238','30220E')));[rr(c,q,-160,30,80,2,pt(m('9CB8C0','4A3A1A'))) for q in(-90,60)];c.restore()
    rect(c,-20,616,1960,560,m('A3BC78','6A5A28'));[c.drawPath(poly(spline([(i*271%1900,680+(i*97)%360),(i*271%1900+12,664+(i*97)%360),(i*271%1900+26,680+(i*97)%360)],6),False),ln(m('88A462','544620'),6)) for i in range(26)]
def ringslab(c,x,y,r,k=1.,scar=0.,fing=None):
    """a slice of a trunk: rings, a scar on ONE side where fire reached the living wood"""
    if k<=0:return
    G(c,x,y,k);c.drawPath(smooth([(cos(a)*r*(1.05+.02*sin(5*a)),sin(a)*r*(1.05+.02*sin(5*a))) for a in np.linspace(0,2*pi,24)[:-1]],120),pt('6A4A32'));c.drawCircle(0,0,r*.98,pt('E3BE8A'))
    for i in range(1,17):R=r*.96*(i/17);c.drawPath(smooth([(cos(a)*R*(1+.018*sin(3*a+i)),sin(a)*R*(1+.018*sin(3*a+i))) for a in np.linspace(0,2*pi,20)[:-1]],90),ln('B98A54' if i%4 else '9A6C3E',3.4))
    if scar>0:R=r*.96*(11/17);q=np.linspace(-.62,.10,18);n=max(2,int(18*scar));c.drawPath(poly([(cos(a)*R,sin(a)*R) for a in q[:n]],False),ln('3A2418',17))
    c.drawPath(poly([(r*.10,2),(r*.99,r*.30),(r*.99,r*.36)]),pt('9A6C3E',.55));c.drawCircle(0,0,8,pt('7A5230'));c.restore()
def hen(c,x,y,s,t,f=1,h='B8643E',st=0.):
    """a hen, 40 cm"""
    G(c,x,y,s);c.scale(f,1);a=t*st*6;[c.drawLine(q,-26,q+8*sin(a+o),0,ln('D9A04E',4)) for q,o in((-6,0),(8,pi))];b=2*abs(sin(a));fill(c,smooth([(-46,-62-b),(-30,-46-b),(-24,-26-b),(12,-22-b),(34,-44-b),(34,-74-b),(22,-70-b),(4,-54-b),(-24,-54-b)],50),h,6,.2);c.drawCircle(32,-76-b,12,pt(h));c.drawPath(poly([(24,-86-b),(28,-98-b),(33,-88-b),(38,-97-b),(42,-84-b)]),pt('D23A34'));c.drawPath(poly([(42,-78-b),(54,-74-b),(42,-70-b)]),pt('F0B03E'));c.drawCircle(35,-78-b,2.6,pt('17152E'));c.restore()
def owl(c,x,y,s,t,op=0.):
    G(c,x,y,s);fill(c,smooth([(-34,0),(-40,-60),(-26,-104),(26,-104),(40,-60),(34,0)],50),'7A5E42',8,.2);c.drawPath(poly([(-28,-98),(-24,-122),(-8,-104)]),pt('7A5E42'));c.drawPath(poly([(28,-98),(24,-122),(8,-104)]),pt('7A5E42'));b=1 if (t%3.7)<.12 else 0;[(c.drawCircle(q,-80,14,pt('F4E3B8')),c.drawPath(ell(q,-80,7,1.5 if b else 8),pt('23202A'))) for q in(-14,14)];c.drawPath(poly([(-5,-70),(5,-70),(0,-58+6*op)]),pt('E0A03E'));c.drawPath(ell(0,-30,20,26),pt('B8966A'));c.restore()
def room7(c,t):
    """a colonial room, light only from outside and from the candles"""
    room(c,t,'6A5230','614A2A','4A3620',850,220)
def candle(c,x,y,s,t,k=1.):
    G(c,x,y,s);rr(c,-26,-10,52,10,4,pt('A8A49A'));rect(c,-9,-74,18,66,'F4EBD6');c.drawLine(0,-74,0,-84,ln('3A3034',3));c.restore();k>0 and (glow(c,x,y-92*s,150*s*k,'FFC24E',.5),c.drawPath(smooth([(x-8*s*k,y-86*s),(x-4*s,y-(106+3*sin(t*7))*s*1.),(x+1.5*s*sin(t*5),y-(118+5*sin(t*8))*s),(x+6*s,y-102*s),(x+7*s*k,y-86*s)],30),pt('FFE08A')))

def longclock(c,x,g,s,t):
    """a tall case clock of 2.2 m; both hands at twelve"""
    G(c,x,g,s*M/217.);rect(c,-62,-40,124,40,'4A2E1C');rect(c,-44,-330,88,292,'5E3C26');rr(c,-28,-300,56,220,6,pt('3A2416'));a=.10*sin(t*3.);c.drawLine(0,-300,sin(a)*170,-300+cos(a)*170,ln('C9973E',5));c.drawCircle(sin(a)*170,-300+cos(a)*170,17,pt('E0B45A'));rect(c,-62,-478,124,150,'5E3C26');c.drawPath(poly([(-70,-476),(0,-520),(70,-476)]),pt('4A2E1C'));c.drawCircle(0,-404,54,pt('F4E9CE'));[c.drawLine(sin(q)*44,-404-cos(q)*44,sin(q)*50,-404-cos(q)*50,ln('3A2A22',4)) for q in np.linspace(0,2*pi,13)[:-1]];c.drawLine(-1,-404,-1,-436,ln('3A2A22',8));c.drawLine(1,-404,1,-448,ln('3A2A22',4));c.restore()
def o10(c):G(c,0,-62,.72);screen_(c,0,0,190,104,0,4,6,9.,'B8433E',False);c.restore()
def o9(c):scope9(c,0,0,.40,-16)
def o8(c):rr(c,-44,-96,88,70,12,pt('3E4668'));c.drawCircle(0,-60,27,pt('FFF1C8'));rect(c,-58,-28,116,28,'2E3450');c.drawPath(poly(spline([(-30,-94),(0,-124),(30,-94)],10),False),ln('5A648E',7))
def o7(c):candle(c,0,0,1.35,1.)
def o6(c,k=1.):rr(c,-40,-112,80,112,14,pt('CFE3EA',.75));rr(c,-46,-128,92,24,7,pt('A8743E'));c.drawPath(smooth([(-18,-20),(-24,-44),(4,-56),(24,-38),(16,-18)],30),pt('8A6458'));c.drawLine(-28,-98,-28,-24,ln('FFFFFF',5,.6))
def o5(c):
    """a pot with red rain water, seen a little from above"""
    fill(c,smooth([(-52,-128),(-48,-110),(-82,-66),(-66,-16),(-28,0),(28,0),(66,-16),(82,-66),(48,-110),(52,-128)],60),'AEB9C4',10,.24);c.drawPath(ell(0,-128,56,17),pt('6E7886'));c.drawPath(ell(0,-125,47,12),pt('C2452E'));c.drawPath(ell(-14,-128,16,4),pt('E0705A'))
def o4(c):rect(c,-34,-18,68,18,'4A4438');rect(c,-26,-112,52,10,'4A4438');rect(c,-24,-102,48,84,'FFD98A');[rect(c,q,-102,5,84,'4A4438') for q in(-26,21)];c.drawPath(poly(spline([(-26,-112),(0,-154),(26,-112)],12),False),ln('4A4438',6))
def o3(c):G(c,0,-54,1.,-4);rr(c,-88,-42,176,84,8,pt('EFE0BE'));c.drawCircle(-70,0,7,pt('8A6A4A'));text(c,'Beychimo',12,13,36,'4A3A34');c.restore()
def o2(c):[rect(c,q,-68,11,68,'6E4A34') for q in(-46,36)];rect(c,-52,-76,104,14,'8A5E40');[rect(c,q,-176,11,104,'6E4A34') for q in(-46,36)];[rect(c,-46,-166+34*i,92,14,'8A5E40') for i in range(3)]
def o1(c,nm=''):rr(c,-86,-104,172,104,8,pt('FFF8E6'));rect(c,-86,-104,172,24,'2F6B57');text(c,'NAME',0,-85,20,'FFFFFF');text(c,nm,0,-36,34,'3A3034') if nm else c.drawLine(-62,-34,62,-34,ln('8E99B4',4))
