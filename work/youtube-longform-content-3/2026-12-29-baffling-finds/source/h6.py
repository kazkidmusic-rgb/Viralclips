"""worlds, people and things for ten historical events. Sizes: a person of 1.75 m is 380 px at s = 1, so 217 px per metre."""
from z import *
from readable import rows_
del __file__
fl_=lambda c,x,y,w,h:None
LEL=cl('2E3040','2A2A36','8A8078','F0BFA0',hk='top',hat='23233A',band='4A3A34');W1=cl('8A4A5E','4A3A44','6B4A34','F0BFA0',hk='bonnet',hat='F4EBD6',band='C9B48A',skirt='6E3A4C');W2=cl('4E6E8A','33384A','3A2A22','E9B592',hk='bonnet',hat='EDE2C8',band='8AA0B4',skirt='3E5870');W3=cl('5E7A5A','33383A','8A5636','F2C9A8',hk='bonnet',hat='F4EBD6',band='A9B48A',skirt='4A6248')
PRES=cl('3E4A6E','C9B48A','B9A894','F0BFA0');WAR=cl('6E4A3A','3A3440','4A3226','E9B592',hk='top',hat='3A3034',band='6E4A3A');LON=[cl('8A3E4A','2E3048','3A2A22','F0BFA0',hk='top',hat='2A2A34'),cl('5A4A7A','3A3458','6B4A34','E9B592',hk='bonnet',hat='E0D2E8',band='5A4A7A',skirt='4A3C66'),cl('3E6A5A','33383E','2B1D2E','8A5636',hk='cap',hat='4A5450'),cl('B0703A','3A3440','8A5636','F0BFA0',hk='bonnet',hat='F4EBD6',band='B0703A',skirt='8A5430')]
FAR=[cl('B08A5A','5A4E3E','6B4A34','D9A583',hk='slouch',hat='8A6E4A',band='5B4A34',bd='6B4A34'),cl('6E8A9A','4A4438','3A2A22','E0B08E',hk='slouch',hat='A08A62',band='5B4A34',mo='3A2A22')];ARM=[cl('8A7E52','7A7048','4A3226','E0B08E',hk='slouch',hat='8A7E52',band='4A4430'),cl('8A7E52','7A7048','2B1D2E','D9A583',hk='slouch',hat='8A7E52',band='4A4430'),cl('8A7E52','7A7048','8A5636','F0BFA0',hk='slouch',hat='8A7E52',band='4A4430')];PEA=cl('3A3E50','2A2E3E','8A8078','F0BFA0',mo='8A8078')
INV=[cl('5A6A4A','33383A','4A3226','E9B592',mo='4A3226'),cl('7A4A5A','2E3048','2B1D2E','8A5636',bd='2B1D2E'),cl('4A5A8A','2E3344','C9A24B','F2C9A8')];FRM=cl('A8623E','4A4A5E','6B4A34','E9B592',bd='6B4A34',hk='slouch',hat='C9A860',band='7A5A34')
CTL=[cl('E8E8EE','3A4460','4A3226','E9B592',gl=1),cl('C9D8E8','33384A','2B1D2E','8A5636',mo='2B1D2E'),cl('F0DCC0','4A3A34','8A5636','F0BFA0')];ESP=cl('6A9A8A','3A4048','7A4A32','E0B08E');DJ=cl('C2563E','33405E','3A2A22','B87A52',bd='3A2A22')
PER=cl('EDE6D6','5A6A80','2B1D2E','E9B592',mo='2B1D2E');GER=cl('3A3448','2E2A38','4A4048','F0BFA0',mo='4A4048');POL=cl('2F4A7A','1F2A48','3A2A22','E9B592',hk='cap',hat='1F2A48',band='14204A')
CAD=cl('2A3A66','2A3A66','6B4A34','F0BFA0',hk='sailor',hat='F4F6F8',band='2A3A66');RCR=cl('F4F6F8','8A94A8','4A3226','E9B592',hk='bonnet',hat='FFFFFF',band='E0453A',skirt='E3E8EE');WRK=cl('8A6A4A','3A3A4A','3A2A22','D9A583',hk='cap',hat='4A4A5E')
CUT=cl('A85A3E','4A4A5E','8A5636','F0BFA0',hk='slouch',hat='7A5A3E',band='4A3226',bd='8A5636');GRI=cl('3A4A5E','4A4438','4A3226','E9B592',hk='top',hat='2A2A34',band='5A4A44',mo='4A3226');USA=cl('2F4F8E','6A8AB4','4A3226','E9B592',hk='cap',hat='2F4F8E',band='1F2A48');USB=cl('2F4F8E','6A8AB4','2B1D2E','D9A583',hk='cap',hat='2F4F8E',band='1F2A48',mo='2B1D2E');GBR=cl('B8332F','2A2A3A','6B4A34','F0BFA0',hk='cap',hat='23233A',band='E8C27A');GBB=cl('B8332F','2A2A3A','8A5636','F2C9A8',hk='cap',hat='23233A',band='E8C27A');ADM=cl('1F2A48','F4F1E8','B9B0A8','F0BFA0',hk='top',hat='1F2A48',band='E8C27A')
TEL=[cl('6A4A3A','33384A','4A3226','F0BFA0',mo='4A3226'),cl('4A6A6E','3A3440','2B1D2E','E9B592',bd='2B1D2E')];AST=cl('4A3E5E','2E2E3E','6B4A34','F0BFA0')
# ------------------------------------------------ animals and things at real size (metres * M * s)
def cheese(c,x,y,s,h='F0C24B'):
    """1.334 m across, .381 m thick, standing flat"""
    w,q=1.334*M*s/2,.381*M*s;e=w*.17;p=skia.Path();c.drawPath(ell(x,y,w*1.04,e*1.1),pt(NV,.22));c.drawPath(ell(x,y-e*.4,w,e),pt(dk(h,.22)));rect(c,x-w,y-q-e*.4,2*w,q,dk(h,.14));[rect(c,x-w,y-q*k-e*.4,2*w,q*.05,dk(h,.28)) for k in(.3,.72)];c.drawPath(ell(x,y-q-e*.4,w,e),pt(lt(h,.18)));c.drawPath(ell(x,y-q-e*.4,w*.93,e*.88),pt(h))
def emu(c,x,y,s,t,f=1,sp=0.,eat=0.,h='6E5A48'):
    """1.75 m high; sp = steps per second"""
    G(c,x,y,s*M/217.);c.scale(f,1);a=t*sp*2*pi
    for o,k in((0,.3),(pi,0)):
        d=sin(a+o)*(46 if sp else 0);u=max(0,cos(a+o))*(26 if sp else 0);c.drawPath(tube([(-6,-190),(d*.35-22,-104),(d,-14-u)],[19,8,6]),pt(dk('8A7A66',k)));c.drawPath(poly([(d-12,-u),(d+34,-u),(d+30,-9-u),(d,-18-u)]),pt(dk('8A7A66',k)))
    b=6*sin(a*2) if sp else 2*sin(t*2);e=eat*.5*(1+sin(t*5))*.12+eat*.94
    hx,hy=lerp(118,150,e),lerp(-372,-66,e)
    c.drawPath(tube([(62,-230+b),(lerp(98,134,e),lerp(-300,-190,e)+b),(hx,hy+b)],[24,13,10],16),pt(dk('7A7A88',.05)));fill(c,smooth([(-130,-196+b),(-84,-268+b),(10,-286+b),(82,-246+b),(74,-186+b),(0,-150+b),(-90,-150+b)],60),h,12,.24);[c.drawPath(poly(spline([(q,-262+b+abs(q+20)*.18),(q-16,-206+b),(q-34,-150+b)],8),False),ln(dk(h,.2),6)) for q in range(-90,70,26)]
    fill(c,ell(hx+6,hy-4+b,19,15),dk('6A6A78',.1),3,.2);c.drawPath(poly([(hx+18,hy-9+b),(hx+48,hy+2+b),(hx+18,hy+7+b)]),pt('3A3440'));c.drawCircle(hx+11,hy-8+b,4,pt('FFB52E'));c.drawCircle(hx+12,hy-8+b,2,pt('17152E'));[c.drawLine(hx-6+4*i,hy-16+b,hx-14+6*i,hy-32+b,ln('3A3034',4)) for i in range(4)];c.restore()
def pig(c,x,y,s,t,f=1,sp=0.,h='3A3238',eat=0.):
    """a black boar: about .85 m high, 1.4 m long"""
    G(c,x,y,s);c.scale(f,1);a=t*sp*2*pi;[c.drawPath(tube([(q,-70),(q+(16*sin(a+o) if sp else 0),-4)],[16,10]),pt(dk(h,.25 if k else .05))) for q,o,k in((-84,0,1),(76,pi,1),(-104,pi,0),(56,0,0))];b=2*sin(t*3);fill(c,smooth([(-150,-110+b),(-120,-172+b),(-20,-186+b),(80,-172+b),(118,-120+b),(90,-62+b),(-20,-46+b),(-130,-62+b)],70),h,14,.2);y1=-112+b+eat*(44+6*sin(t*7));fill(c,smooth([(80,y1-44),(130,y1-40),(186,y1+6),(190,y1+32),(140,y1+42),(86,y1+30)],50),lt(h,.05),8,.2);c.drawPath(ell(189,y1+18,10,17),pt('C98A8A'));[c.drawCircle(190,y1+q,3,pt('5A2A34')) for q in(12,24)];c.drawPath(poly([(92,y1-36),(108,y1-78),(138,y1-34)]),pt(dk(h,.25)));c.drawCircle(144,y1-12,6,pt('FFFFFF'));c.drawCircle(146,y1-12,3.4,pt('17152E'));c.drawPath(poly(spline([(-148,-126+b),(-176,-140+b),(-166,-160+b),(-186,-150+b)],12),False),ln(dk(h,.1),8));c.restore()
def skylab(c,x,y,s,r=0.,heat=0.):
    """the station with one large wing (the other was lost at launch) and the windmill of four panels"""
    G(c,x,y,s,r);heat>0 and [c.drawPath(ell(30*i,0,300-40*i,120-14*i),pt(('FF7A2E','FFB52E','FFF1B8')[i],.35*heat)) for i in range(3)]
    fill(c,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-190,-62,220,124),14,14)),'E9E2D2',12,.2);rect(c,-110,-62,60,124,'D9A24B');fill(c,poly([(30,-46),(90,-30),(90,30),(30,46)]),'C9CDD8',6,.2);rr(c,90,-26,110,52,10,pt('AEB7C8'));rect(c,-150,62,120,14,'6A7488');rect(c,-170,76,170,104,'2F5EA8');[c.drawLine(-170+i*34,76,-170+i*34,180,ln('8FB0E8',3)) for i in range(6)];c.drawLine(-170,128,0,128,ln('8FB0E8',3))
    for k in range(4):c.save();c.translate(124,-60);c.rotate(45+90*k);rect(c,14,-15,112,30,'2F5EA8');[c.drawLine(14+i*28,-15,14+i*28,15,ln('8FB0E8',3)) for i in range(5)];c.restore()
    c.drawCircle(124,-60,24,pt('F4F6F8'));c.restore()
def flag(c,x,y,s,t,k='us'):
    """simple flags, top left corner at x,y"""
    G(c,x,y,s);c.drawLine(0,-6,0,250,ln('7A5A3E',9));c.save();c.translate(4,0);w=lambda q:5*sin(t*4-q*.03)
    if k=='us':
        [c.drawPath(poly([(q,j*13+w(q)) for q in range(0,161,20)]+[(q,j*13+13.6+w(q)) for q in range(160,-1,-20)]),pt('D23A44' if j%2==0 else 'FFFFFF')) for j in range(7)];c.drawPath(poly([(q,w(q)) for q in(0,20,40,64)]+[(q,50+w(q)) for q in(64,40,20,0)]),pt('2F4F8E'));[c.drawCircle(12+i*14,12+j*13+w(12+i*14),3,pt('FFFFFF')) for i in range(4) for j in range(3)]
    else:
        c.drawPath(poly([(q,w(q)) for q in range(0,161,20)]+[(q,92+w(q)) for q in range(160,-1,-20)]),pt('27407E'));L=lambda a,b,h,z:c.drawLine(a[0],a[1]+w(a[0]),b[0],b[1]+w(b[0]),ln(h,z));c.save();c.clipRect(skia.Rect.MakeXYWH(0,-6,160,104));L((0,0),(160,92),'FFFFFF',15);L((0,92),(160,0),'FFFFFF',15);L((0,0),(160,92),'D23A44',5);L((0,92),(160,0),'D23A44',5);L((80,-5),(80,97),'FFFFFF',28);L((0,46),(160,46),'FFFFFF',28);L((80,-5),(80,97),'D23A44',15);L((0,46),(160,46),'D23A44',15);c.restore()
    c.restore();c.restore()
def pcard(c,x,y,s,t,R,k=1.,r=-1.5,w=520,h=640,bg='FFF8E6',tag=None,al='l',head=None,step=.12):
    """a paper with real words, large enough to read"""
    if k<=0:return
    G(c,x,y,s*k,r);rr(c,-w/2+10,-h/2+14,w,h,8,pt(NV,.22));rr(c,-w/2,-h/2,w,h,8,pt(bg));y0=-h/2+30
    if head:sz=min(64,64*(w-70)/max(1,font(64).measureText(head)));text(c,head,0,-h/2+86,sz,'3A3034');rect(c,-w/2+34,-h/2+108,w-68,5,'C9A24B');y0=-h/2+118
    rows_(c,R,-w/2+44,y0,w-88,t,step,al);c.restore();tag and k>.9 and label(c,tag,x,y+h/2*s+34,9.,40)
def portrait(c,x,y,s,k=1.,r=0.):
    """a simple own portrait of a sitting person in a gold frame: only a sign for the painting, not a copy of it. Real size .77 x .53 m"""
    G(c,x,y,s,r);w,h=.53*M,.77*M;rr(c,-w/2-20,-h/2-20,w+40,h+40,5,pt('A8782E'));rr(c,-w/2-13,-h/2-13,w+26,h+26,4,pt('E0B24B'));rect(c,-w/2,-h/2,w,h,'6E7A4E');rect(c,-w/2,-h/2,w,h*.42,'A9B48A');c.save();c.clipRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h));c.drawPath(smooth([(-60,90),(-50,10),(-20,-8),(20,-8),(50,10),(60,90)],50),pt('4A3A34'));c.drawPath(ell(0,-34,27,36),pt('3A2A22'));c.drawPath(ell(2,-34,18,25),pt('E0B08E'));c.drawPath(tube([(-34,56),(0,46),(34,56)],[10,9,10]),pt('E0B08E'));c.restore();c.restore()
def ghost(c,x,y,s,k=1.):w,h=.53*M*s+40*s,.77*M*s+40*s;c.drawRect(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),ln_('FFFFFF',7,(20,15),k))
def press_(c,x,g,s,u=0.):
    """a hand press about 1.9 m high; u = lever pulled 0..1"""
    G(c,x,g,s);h='6B4632';[rect(c,q,-412,34,412,h) for q in(-120,86)];rect(c,-140,-430,280,44,dk(h,.15));rect(c,-16,-386,32,90+34*u,'8E99A8');rect(c,-84,-300+34*u,168,30,'4A4452');c.drawLine(0,-340,150,-330+60*u,ln('8E99A8',13));c.drawCircle(154,-329+61*u,13,pt('C9793E'));rect(c,-170,-226,340,26,'8A5E3C');rect(c,-86,-236,172,12,'FFF8E6');[rect(c,q,-200,24,200,dk(h,.1)) for q in(-150,126)];c.restore()
def bridge(c,x0,x1,y,h=150,k='A89C94',n=4):
    w=(x1-x0)/n;rect(c,x0,y-h,x1-x0,h,k);rect(c,x0-6,y-h-16,x1-x0+12,24,dk(k,.15))
    return [c.drawPath(ell(x0+(i+.5)*w,y+6,w*.38,h*.72),pt('DCE9F2')) for i in range(n)]
def frozen(c,t,ice='E3EEF6'):
    """the river in winter, seen from the bank; old London behind it, two bridges at the sides"""
    sky(c,[(0,'9FB4CC'),(300,'C3D0DE'),(520,'E3E6EA')])
    for i in range(17):w=92+(i*37)%50;x=-40+i*118;h=90+(i*53)%90;rect(c,x,560-h,w,h,('8A8A9C','9A94A0','7E8496')[i%3]);c.drawPath(poly([(x-6,560-h),(x+w/2,522-h),(x+w+6,560-h)]),pt('EAF1F8'));[rect(c,x+16+j*32,560-h+26,14,22,'F6E3B0') for j in range(2)]
    c.drawPath(ell(820,392,56,60),pt('8E96A8'));rect(c,762,392,116,120,'9AA2B2');rect(c,816,300,8,36,'8E96A8')
    rect(c,-20,556,1960,600,ice);[c.drawPath(poly(spline([(i*233%1900,600+(i*71)%440),(i*233%1900+80,592+(i*71)%440),(i*233%1900+170,604+(i*71)%440)],10),False),ln('C3D8E6',5)) for i in range(18)]
def stallt(c,x,g,s,sign,h,t):
    """a market tent on the ice: counter .95 m, opening 2.3 m"""
    G(c,x,g,s);rect(c,-250,-520,500,520,dk(h,.35));[rect(c,q,-540,14,540,'7A5A3E') for q in(-256,242)];c.drawPath(poly([(-290,-520),(290,-520),(210,-650),(-210,-650)]),pt(h));[c.drawPath(poly([(-290+i*145,-520),(-218+i*145,-520),(-218+i*145+(i-1.5)*-14,-476),(-290+i*145,-476)]),pt('FFF3DA')) for i in range(4)];rr(c,-190,-618,380,78,8,pt('FFF3DA'));text(c,sign,0,-560,62,'5B3A2A');c.restore()
def counter(c,x,g,s):G(c,x,g,s);rect(c,-250,-206,500,206,'8A5E3C');rect(c,-264,-220,528,24,'A8703E');[c.drawLine(-250,-150+i*50,250,-150+i*50,ln('74502F',5)) for i in range(3)];c.restore()
def wheatf(c,t,n=1.,h='E0B24B',sk=None):
    sky(c,sk or [(0,'6FB0DC'),(300,'B9DCE8'),(560,'F6E6C0')]);clouds(c,t,6,110,n=2);wavy(c,560,'C98A4E',10,.004,.6);rect(c,-20,590,1960,60,'D9A45A');rect(c,-20,630,1960,520,'C98A54')
    for j in range(7):
        y=660+j*34
        for i in range(66):x=(i*31+j*17)%1980-30;q=5*sin(t*1.6+i*.5+j);c.drawLine(x,y+26,x+q,y-16-j*3,ln(dk(h,.10*(j%2)),5));c.drawPath(ell(x+q,y-24-j*3,5,12),pt(lt(h,.1*(i%2))))
def fence_(c,x0,x1,y,s=1.,gap=None):
    """a wire fence 1.2 m high"""
    H_=1.2*M*s;P_=[x for x in np.arange(x0,x1+1,190*s)]
    for a,b in zip(P_[:-1],P_[1:]):
        if gap and gap[0]<(a+b)/2<gap[1]:c.drawPath(poly(spline([(a,y-H_*.8),(a+40*s,y-30*s),(a+90*s,y-12*s)],10),False),ln('8E99A8',4));continue
        [c.drawLine(a,y-H_*q,b,y-H_*q,ln('8E99A8',4)) for q in(.25,.55,.85)]
    [rect(c,x-8*s,y-H_,16*s,H_+6,'7A5A3E') for x in P_]
def truck(c,x,g,s,fx=1):
    """an army truck of the 1930s, 5.5 m long, 2.5 m high"""
    G(c,x,g,s);c.scale(fx,1);fill(c,poly([(-560,-500),(120,-500),(140,-150),(-580,-150)]),'8A8456',14,.18);[c.drawLine(-560+i*170,-500,-566+i*174,-150,ln('74703F',6)) for i in range(1,4)];fill(c,poly([(140,-430),(330,-430),(350,-290),(560,-270),(580,-120),(140,-120)]),'6E6A42',12,.2);rr(c,190,-400,120,110,8,pt('BFE0EE'));rect(c,-590,-150,1180,36,'3A3A34');c.drawCircle(566,-210,24,pt('FFF3C8'));[(c.drawCircle(q,-88,88,pt('2A2A30')),c.drawCircle(q,-88,38,pt('8E8A66'))) for q in(-400,400)];c.restore()
def patent(c,t,burn=0.):
    """the building in Washington in 1836, seen at night; its own simple form, the door is 2.4 m next to people of s = .5"""
    night_=[(0,'101A44'),(400,'26356E'),(760,'46558E')];sky(c,night_);stars(c,t,50);rect(c,-20,860,1960,300,'33405E')
    fill(c,rectp(420,360,1080,500),'C9B79A',12,.16);c.drawPath(poly([(380,364),(960,220),(1540,364)]),pt('A8957A'));rect(c,400,356,1120,22,'8A7A62');[(rr(c,480+i*170,430,84,130,4,pt('2A3050')),rr(c,480+i*170,640,84,130,4,pt('2A3050'))) for i in range(6) if i not in(2,3)];[rr(c,820+i*170,430,84,130,4,pt('2A3050')) for i in range(2)];door(c,960,860,.66,'5B3A2A');rect(c,840,850,240,16,'8A7A62')
def rectp(x,y,w,h):return poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def fire(c,x,y,s,t,k=1.):
    for i,(h,z) in enumerate((('E0502E',1.),('FF8A2E',.72),('FFD24B',.42))):q=z*s*k;c.drawPath(smooth([(x-60*q,y),(x-52*q,y-70*q),(x-24*q+8*sin(t*7+i),y-(150+18*sin(t*9+i))*q),(x+6*q,y-86*q),(x+30*q+8*sin(t*8+i),y-(124+16*sin(t*8+2*i))*q),(x+58*q,y-56*q),(x+56*q,y)],50),pt(h))
def guitar(c,x,y,s,h='4A5A7A'):
    """own schematic outline of a guitar, no copy of the patent drawing"""
    G(c,x,y,s);L=ln(h,7);c.drawPath(smooth([(-90,250),(-104,170),(-60,96),(-72,30),(-40,-14),(40,-14),(72,30),(60,96),(104,170),(90,250),(0,284)],90),L);c.drawCircle(0,100,32,ln(h,6));rect(c,-15,-250,30,240,h,.18);c.drawRect(skia.Rect.MakeXYWH(-15,-250,30,240),L);c.drawPath(poly([(-22,-250),(22,-250),(30,-330),(-30,-330)]),L);rect(c,-44,196,88,12,h);[c.drawLine(q,-250,q,196,ln(h,2.4)) for q in(-9,-3,3,9)];[c.drawLine(-15,-220+i*30,15,-220+i*30,ln(h,3)) for i in range(7)];[c.drawCircle(d*40,-318+i*26,6,pt(h)) for d in(-1,1) for i in range(3)];c.restore()
def field16(c,t,frost_=0.,snow=0.):
    g=mixc('8DAA6A','E8F0F6',max(frost_*.75,snow));sky(c,[(0,'9FB4CC'),(320,'CBD6DE'),(560,'E9E8E2')]);clouds(c,t,8,120,n=5,h='E6EBF0');wavy(c,560,mixc('7F9E5C','DCE7F0',max(.5*frost_,snow)),16,.003,.6);G(c,1500,660,.9);rect(c,-190,-190,380,190,'9A5A42');c.drawPath(poly([(-220,-186),(220,-186),(130,-300),(-130,-300)]),pt(mixc('6A5A54','F4F8FC',snow)));rr(c,-34,-112,68,112,3,pt('5B3A2A'));[rr(c,q,-140,56,56,3,pt('FFE3A0')) for q in(-150,94)];c.restore();rect(c,-20,650,1960,500,g)
    for j in range(5):y=720+j*62;c.drawPath(poly(spline([(-20,y),(600,y+10),(1300,y-6),(1960,y+8)],20),False),ln(dk(g,.14),16+3*j))
def corn(c,x,y,s,wilt=0.,h='5E9A4E'):
    G(c,x,y,s);k=mixc(h,'9A8A5E',wilt);b=80*wilt;c.drawPath(poly(spline([(0,0),(b*.2,-70),(b,-150+b*.9)],10),False),ln(k,9));[c.drawPath(poly(spline([(b*.1,-30-26*i),(d*44,-62-26*i+b*.5),(d*72,-30-24*i+b*.8)],10),False),ln(k,8)) for i,d in((0,-1),(1,1),(2,-1))];c.restore()
def tank(c,x,g,s,wet=0.):
    """15.2 m high, 27 m across, at scale s (M*s px per metre)"""
    w,h=27.4*M*s/2,15.2*M*s;G(c,x,g);fill(c,rectp(-w,-h,2*w,h),'6E7686',18,.22);c.drawPath(ell(0,-h,w,w*.13),pt('8A93A4'));[rect(c,-w,-h*q,2*w,4,'575F70') for q in(.14,.28,.43,.57,.71,.86)];[[rect(c,-w+i*w/6+(j%2)*w/12,-h*(j+1)*.143,3,h*.143,'575F70') for i in range(12)] for j in range(7)];c.restore()
def houses(c,x0,g,s,n,seed=0):
    """brick houses of three floors, 10 m high"""
    x=x0
    for i in range(n):
        w=8.4*M*s;h=(10.+(i+seed)%3*.9)*M*s;k=('A8583E','8F4A3C','B5704A','7A4A44')[(i+seed)%4];rect(c,x,g-h,w-3,h,k);rect(c,x-4,g-h-8,w+5,12,dk(k,.3));[[rr(c,x+w*(.12+.3*a),g-h+h*(.10+.29*b),w*.17,h*.16,2,pt('F6E3B0' if (a+b+i)%3 else '4A4A66')) for a in range(3)] for b in range(3) if not(b==2 and True)];rect(c,x+w*.42,g-2.3*M*s,1.1*M*s,2.3*M*s,dk(k,.45));x+=w
    return x
def sjmap(c,m,T_=0.):
    """San Juan Island with its neighbours, simplified"""
    c.drawPaint(pt('3E8FB8'));wv(c,T_)
    V=[(-124.6,49.4),(-123.75,49.05),(-123.45,48.78),(-123.36,48.62),(-123.30,48.42),(-123.50,48.33),(-123.75,48.36),(-124.2,48.5),(-125.5,48.9),(-125.5,49.6)];U=[(-122.76,49.35),(-122.75,49.0),(-122.72,48.86),(-122.49,48.74),(-122.51,48.50),(-122.62,48.41),(-122.60,48.2),(-122.3,47.9),(-120,47.9),(-120,49.4)];SJ=[(-123.17,48.60),(-123.10,48.62),(-123.01,48.56),(-122.97,48.47),(-123.05,48.455),(-123.13,48.50),(-123.18,48.56)];OR_=[(-122.96,48.66),(-122.90,48.71),(-122.80,48.64),(-122.86,48.59),(-122.90,48.63)];LO=[(-122.93,48.53),(-122.86,48.57),(-122.82,48.45),(-122.90,48.43)];OL=[(-125.5,48.17),(-124.7,48.20),(-123.6,48.14),(-123.1,48.16),(-122.8,48.12),(-122.9,47.6),(-125.5,47.6)]
    [m.land(c,p,'E9D6A4',8) for p in(V,U,OL)];[m.land(c,spline(p,50,True),'F2C878',6) for p in(OR_,LO)];m.land(c,spline(SJ,60,True),'FFB84B',7)
SJM=lambda:Mp(-123.06,48.55,1080.,960,600)
HARO=[(-123.12,48.80),(-123.24,48.68),(-123.24,48.55),(-123.17,48.43),(-123.12,48.27)];ROS=[(-122.90,48.80),(-122.78,48.68),(-122.755,48.55),(-122.76,48.42),(-122.90,48.27)]
def tent_(c,x,g,s,h='F4EBD6'):
    """a soldier's tent about 2 m high"""
    G(c,x,g,s);w,q=230,2.0*M;c.drawPath(poly([(-w,0),(0,-q),(w,0)]),pt(h));c.drawPath(poly([(0,-q),(w,0),(w+90,-36),(96,-q-10)]),pt(dk(h,.16)));c.drawPath(poly([(-58,0),(0,-q*.86),(58,0)]),pt('5A4E48'));c.restore()
def garden(c,t,n=6):
    sky(c,[(0,'8FCFE6'),(420,'DCEFEF')]);clouds(c,t,8,110,n=3);rect(c,-20,520,1960,60,'4F96B8');wavy(c,540,'6E9E6A',14,.004,.4);[fir(c,x,600+8*sin(x),1.5,'3F7A56',t) for x in(60,190,330,1560,1700,1850)];rect(c,-20,640,1960,520,'9AC07A');G(c,1500,700,1.);rect(c,-230,-330,460,330,'8A5E3C');[c.drawLine(-230,-40-50*i,230,-40-50*i,ln('6E482E',6)) for i in range(6)];c.drawPath(poly([(-280,-320),(280,-320),(170,-450),(-170,-450)]),pt('5B4A40'));rr(c,-52,-262,112,262,4,pt('5B3A2A'));rr(c,110,-230,80,80,4,pt('FFE3A0'));c.restore()
    c.drawPath(poly([(240,770),(1200,770),(1330,960),(120,960)]),pt('7A5236'));[c.drawPath(poly([(260+j*0-26*j,800+44*j),(1210+26*j,800+44*j)],False),ln('8E6442',13)) for j in range(4)]
def plantp(c,x,y,s,gone=0.):gone<1 and [c.drawPath(ell(x+cos(a)*22*s,y-22*s+sin(a)*12*s,17*s,10*s),pt(('5E9A4E','4C8A44')[i%2],1-gone)) for i,a in enumerate(np.linspace(0,2*pi,7)[:-1])]
def tele(c,x,g,s,t,on=1.,wild=0.):
    """a telegraph key and sounder on a table top at g"""
    G(c,x,g,s);rr(c,-120,-20,240,20,5,pt('6E4630'));a=(4 if int(t*6)%2 and on else 0)+wild*7*sin(t*23);c.drawLine(-90,-46,60,-52+a,ln('C9973E',11));c.drawCircle(64,-56+a,15,pt('23283A'));rect(c,-20,-46,16,30,'8E99A8');[rr(c,74+i*22,-58,17,40,4,pt('B5583E')) for i in range(2)];c.restore()
def battery(c,x,g,s,n=4,on=True):
    G(c,x,g,s)
    for i in range(n):q=-n*36+i*72;rr(c,q+4,-104,62,104,8,pt('BFE0EE'));rr(c,q+4,-70,62,70,8,pt('5E9AB8'));rect(c,q+18,-120,10,60,'B5583E');rect(c,q+42,-120,10,60,'8E99A8')
    on and [c.drawPath(poly(spline([(-n*36+i*72+47,-118),(-n*36+i*72+70,-136),(-n*36+i*72+95,-118)],8),False),ln('4A3A34',6)) for i in range(n-1)];c.restore()
def toff(c,t,h='6E5A4A',st='665344'):
    """telegraph office of 1859"""
    room(c,t,h,st,'4E3828',850,150);window_(c,1480,220,300,340,lambda c:(rect(c,1460,200,340,380,'2A3A66'),stars_in(c,t)));shelf(c,120,430,420,lambda c,x,y,i:rr(c,x-26,y-60,52,60,5,pt(('8A6A4A','6E7A5A','8A4A3E')[i%3])),5)
def stars_in(c,t):[c.drawCircle(1500+(i*67)%270,240+(i*43)%290,3,pt('FFFFFF',.7)) for i in range(12)]
def aurora(c,t,a=1.,y0=120,n=5):
    for i in range(n):
        x0=-160+i*430+50*sin(t*.25+i);h=('4BE0A0','E0607A','6BE0C0')[i%3];N=46
        for j in range(N):
            x=x0+j*14;q=j/N*7;y=y0+70*sin(q*.8+i+t*.35)+20*sin(q*2+t*.5);L=260+50*sin(j*.35+i+t*.3);A_=.5*a*sin(pi*(j+.5)/N)**1.2*(.8+.2*sin(j*.9+t));c.drawRect(skia.Rect.MakeXYWH(x,y,14.6,L),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y),skia.Point(0,y+L)],[col(h,0),col(h,A_),col('4BE0A0',0)],[0,.25,1])))
def sunb(c,x,y,r,t,k=0.):
    if k>0:
        for z,h in((1.,'E0602E'),(.72,'FF8A2E'),(.42,'FFD66B')):
            L=r*(.25+.95*k)*z+5*sin(t*3);w=r*.42*z;G(c,x+r*.62,y-r*.42,1.,-34);c.drawPath(smooth([(-r*.4,-w*.7),(L*.4,-w*.9),(r*.3+L,-w*.35),(r*.32+L*1.08,w*.1),(r*.3+L*.92,w*.4),(L*.4,w*.8),(-r*.4,w*.7)],60),pt(h));c.restore()
        for i in range(12):u=((t*.22+i*.29)%1);a=math.radians(-34+(i%5-2)*7);d=r*(1.1+1.7*u);c.drawCircle(x+d*cos(a),y+d*sin(a),(9-6*u),pt('FFB52E',(1-u)*k))
    glow(c,x,y,r*2.2,'FFB52E',.35);c.drawCircle(x,y,r,pt('FFC23E'));c.drawCircle(x-r*.1,y-r*.1,r*.86,pt('FFD66B'));[c.drawPath(ell(x+a*r,y+b*r,r*w,r*w*.6),pt('B5652E')) for a,b,w in((.2,-.2,.12),(.36,-.1,.07),(.28,-.34,.05))]
def glow(c,x,y,r,h,a):c.drawCircle(float(x),float(y),float(r),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(float(x),float(y)),float(r),[col(h,a),col(h,0)])))
def L_(c,s,t,sz=66,y=120,bg='FFFFFF',x=800):label(c,s,x,y,t,sz,bg=bg)
def seq(c,T,L,sz=66,y=120):
    """labels one after the other; L = (text, start time, yellow)"""
    for i,q in enumerate(L):e=L[i+1][1] if i+1<len(L) else 1e9;w=q[2] if len(q)>2 else 0;s=min(sz,sz*1180/max(1,font(sz).measureText(q[0])));q[0] and T<e and label(c,q[0],800,y,T-q[1],s,bg=YE if w else 'FFFFFF')
# ------------------------------------------------ small real movements, so that no picture stands still
def wv(c,t,h='7FC3DE',a=.55):
    """waves that roll slowly over the sea"""
    for x in range(-60,2000,220):
        for y in range(60+(x//220%2)*60,1100,130):q=t*1.5+x*.011+y*.017;dx=26*sin(q);dy=7*cos(q);c.drawPath(poly(spline([(x+dx,y+dy),(x+50+dx,y-12+dy-4*sin(q)),(x+100+dx,y+dy)],8),False),ln(h,6,a))
def atl2(c,m,t):
    from y import s1 as s_,UK as UK_,IRL as IRL_
    c.drawPaint(pt('3E8FB8'));wv(c,t);h='E9D6A4';[m.land(c,spline(s_.LAND[i],150,True),h,10) for i in(0,1,2,3,5)];m.land(c,UK_,h,6);m.land(c,IRL_,h,5)
def gulls(c,t,n=4,y=230,h='F6F8FA',x0=0):
    for i in range(n):x=(x0+i*430+t*(95+18*i))%2200-140;Y=y+(i*61)%150+22*sin(t*1.1+i);w=34+8*(i%2);f=15*sin(t*7+i*1.7);c.drawPath(poly(spline([(x-w,Y-f),(x-w*.4,Y-10-f*.3),(x,Y),(x+w*.4,Y-10-f*.3),(x+w,Y-f)],20),False),ln(h,8))
def floe(c,x,y,s,r):G(c,x,y,s,r);c.drawPath(poly([(-60,-20),(-6,-46),(58,-18),(44,34),(-34,42)]),pt('F2F8FC'));c.drawPath(poly([(-60,-20),(-6,-46),(58,-18),(44,34),(-34,42)]),ln('B9D2E4',5));c.restore()
