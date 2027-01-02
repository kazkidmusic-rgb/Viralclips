"""worlds and helpers for the ten mind tricks. Everything that is measured (circles, gray squares, rows, flash) is drawn by one function."""
from base import *
from kit import P,crack,flat,frost
_MN={}
def ex(c,key,t,x,w=None,g=930,s=1.,f=1,D=14,cam=0.,shade=True,hold=None,pose=None,ref=False,**k):
    """the explorer (or somebody else): simulated once per scene, then drawn at time t"""
    if key not in _MN:
        while len(_MN)>=16:del _MN[next(iter(_MN))]          # keep the last 16 people, so a scene with several people is worked out only once
        _MN[key]=Man(x,walk(*w) if w else (lambda t:snap(90)),g if callable(g) else flat(g),s,f,pose=pose or P(bl=(1.3,4.1,7.7)),**k).run(D)
    m=_MN[key];F=m.F[min(max(0,int(round(t*24))),len(m.F)-1)];X=m.wx(F['X']);c.save();c.translate((0 if w else x-m.wx(m.F[0]['X']))-cam,0)
    if shade:sh(c,X,m.g(X)+5,78*s)
    man.draw(c,F,m,hold=hold);c.restore();return X
MEN=[dict(jac='FFFFFF',jac2='DDE3EA',tro='3A4A7A',hair='6B4A34',skin='F0BFA0',nopack=1,short=1),dict(jac='FFFFFF',jac2='DDE3EA',tro='4A3B34',hair='8A8F98',skin='E9B592',nopack=1,short=1),dict(jac='EAF1F7',jac2='CBD6E0',tro='2E3A5E',hair='3A2A22',skin='F2C9A8',nopack=1,short=1)]
VIS=[dict(jac='4C9A66',jac2='3F8456',tro='5B4A6E',hair='2B1D2E',skin='B87A52',nopack=1),dict(jac='E77C8A',jac2='D9583E',tro='3A4A7A',hair='7A4A32',skin='F0BFA0',nopack=1),dict(jac='8E9BC4',jac2='6E7BA8',tro='4A3B34',hair='D9A24B',skin='F2C9A8',nopack=1),dict(jac='E8A23E',jac2='C98430',tro='2E5E6E',hair='2B1D2E',skin='8A5636',nopack=1,short=1)]
rr=lambda c,x,y,w,h,r,p:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(float(x),float(y),float(w),float(h)),r,r),p)
def echo(c,x,y,q,R=260,h='FFFFFF',w=9,n=3,a0=None,a1=None):
    """sound rings; q runs 0..1; a0,a1 = only an arc (degrees)"""
    for j in range(n):
        u=q-.16*j
        if 0<u<1:
            p=ln(h,w*(1-u)+1.5,.8*(1-u))
            if a0 is None:c.drawPath(ell(x,y,R*u,R*u),p)
            else:c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-R*u,y-R*u,x+R*u,y+R*u),a0,a1-a0),p)
def dots(c,a,b,t,s=120,r=9):
    """calm dotted paper"""
    c.drawPaint(pt(a));o=(t*9)%s
    for j in range(-1,int(1080/s)+2):
        for i in range(-1,int(1920/s)+2):c.drawCircle(i*s+(j%2)*s/2+o,j*s+o*.5,r,pt(b))
def page_(c,x,y,w,h,bg='FFFDF6'):rr(c,x+10,y+14,w,h,22,pt(NV,.18));rr(c,x,y,w,h,22,pt(bg))
def ring(c,x,y,r,k,h=NV,w=14):
    """time left: the ring runs empty, k 1..0"""
    c.drawCircle(x,y,r,ln('FFFFFF',w+8,.9));c.drawCircle(x,y,r,ln(h,w,.18))
    if k>0:c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*min(1,k)),ln(h,w))
def ask(c,s,x,y,T,a,b,sz=76):
    """question with the time the viewer has: a..b"""
    if T<a:return
    label(c,s,x,y,T-a,sz,bg=YE);w=font(sz).measureText(s)/2+26
    if T<b+.2:ring(c,x+w+66,y,34,1-(T-a)/(b-a))
def vis(T,a,b,d=.35):return sm((T-a)/d)*(1-sm((T-b)/d))
def room(c,wall='F6D9B8',floor='B9805A',y=800,stripe='F0CBA2',base_='FFF4E2'):
    c.drawPaint(pt(wall));[rect(c,i*160,0,70,y,stripe,.55) for i in range(13)];rect(c,-20,y,1960,300,floor);[rect(c,-20,y+60+i*70,1960,5,dk(floor,.14)) for i in range(4)];rect(c,-20,y-26,1960,30,base_)
# ------------------------------------------------ trick 9: the two middle circles always come from mid()
RM=92.;GRAY='8C8C8C';MIDH='F28A4B'
def mid(c,x,y):c.drawCircle(float(x),float(y),RM,pt(MIDH))
def flowers(c,x,y,big,t=0.,spread=0.,a=1.,h='4C6FB8'):
    n,r,d=(6,128,258) if big else (9,36,150);d+=spread
    for i in range(n):q=2*pi*i/n+(.52 if big else 0);c.drawCircle(x+cos(q)*d,y+sin(q)*d,r,pt(h,a))
def ruler(c,x,y,L,k=1.,h='F7D36B'):
    if k<=0:return
    c.save();c.translate(x,y+(1-k)*700);rr(c,-L/2+8,10,L,104,10,pt(NV,.25));rr(c,-L/2,0,L,104,10,pt(h));u=RM/4
    for i in range(int(-L/2/u)+1,int(L/2/u)):c.drawRect(skia.Rect.MakeXYWH(i*u-2,0,4,46 if i%4==0 else 26),pt(NV))
    c.restore()
# ------------------------------------------------ trick 8
def patch(c,x,y,s=170):c.drawRect(skia.Rect.MakeXYWH(float(x-s/2),float(y-s/2),float(s),float(s)),skia.Paint(Color=skia.Color(140,140,140)))
# ------------------------------------------------ trick 7: marker and flash share one x on the flash frame
FLN=66;FLK=30;FLX=960
def flash(c,n,y,sp=30.,x0=FLX,mode='go',lab=False,ghost=False,hue='FFCD40'):
    """n = frame number; the marker is at x0 exactly on frame FLK of every round, and the flash is drawn in that one frame"""
    u=n%FLN-FLK;x=x0+sp*u
    if mode=='stop' and u>0:x=x0
    if mode=='turn' and u>0:x=x0-sp*u
    c.save();c.clipRect(skia.Rect.MakeXYWH(200,y-190,1520,400));rr(c,x-20,y+6,40,150,12,pt(CY));c.restore()
    if u==0:rr(c,x0-20,y-156,40,150,12,pt('FFFFFF'))
    return x,u
# ------------------------------------------------ hands from above
def hand(c,x,y,s,ang,h='E9A57C',cuff='4C9A66',fx=1,seam=False,L=260):
    """a left hand from above, fingers to the top; (x,y) = middle of the palm"""
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s*fx,s);l=nz(np.array([-.6,-.8]))
    fill(c,tube([(4,64),(6,150),(8,L)],[40,46,54],20),h,8,.18)
    for a,b,r in(((-44,-20),(-62,-138),17),((-16,-34),(-20,-172),18),((14,-34),(22,-166),17.5),((42,-20),(58,-132),15.5)):fill(c,tube([a,lerp(np.array(a,float),np.array(b,float),.55),b],[r+3,r+1,r-3],16),h,5,.16);c.drawPath(ell(b[0],b[1]+7,r*.55,r*.7,0),pt(lt(h,.45)))
    fill(c,tube([(44,40),(86,-4),(104,-54)],[24,20,15],16),h,5,.16);c.drawPath(ell(104,-48,8,10),pt(lt(h,.45)))
    fill(c,smooth([(-60,-20),(-44,-46),(0,-54),(46,-44),(62,-14),(56,50),(36,84),(-30,84),(-54,46)],70),h,9,.14);[c.drawPath(poly(spline([(q,-34),(q+4,-22),(q+12,-34)],8),False),ln(dk(h,.25),4)) for q in(-46,-16,14)]
    if seam:c.drawPath(poly([(-50,96),(58,96)],False),ln(dk(h,.35),5));[c.drawCircle(-40+i*22,108,3.5,pt(dk(h,.35))) for i in range(5)]
    fill(c,tube([(8,L-70),(9,L+90)],[62,70],10),cuff,8,.2);c.restore()
def brush(c,x,y,ang,s=1.,h='D9583E'):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);fill(c,tube([(0,-40),(0,-330)],[13,17],14),h,4,.25);rr(c,-19,-70,38,46,6,pt('C9D2DA'));fill(c,smooth([(-19,-28),(19,-28),(15,2),(0,26),(-15,2)],40),'6B4A34',4,.2);c.restore()
# ------------------------------------------------ mouth
def lips(c,x,y,s,op=0.,rd=0.,tongue=0.,skin='F0BFA0',lip='D9606A'):
    """op 0 closed..1 open; tongue 1 = the back of the tongue is up (GA)"""
    c.save();c.translate(x,y);c.scale(s,s);w=170*(1-.28*rd);o=112*op
    O=smooth([(-w,0),(-w*.55,-44-o*.30),(-w*.16,-56-o*.34),(0,-46-o*.34),(w*.16,-56-o*.34),(w*.55,-44-o*.30),(w,0),(w*.6,46+o*.80),(0,64+o*.95),(-w*.6,46+o*.80)],110);fill(c,O,lip,9,.18)
    if op<.04:c.drawPath(poly(spline([(-w*.92,0),(-w*.4,-6),(0,4),(w*.4,-6),(w*.92,0)],30),False),ln(dk(lip,.4),8))
    else:
        I=smooth([(-w*.78,0),(-w*.4,-12-o*.26),(0,-8-o*.30),(w*.4,-12-o*.26),(w*.78,0),(w*.45,10+o*.66),(0,14+o*.80),(-w*.45,10+o*.66)],100);c.drawPath(I,pt('4A1628'));c.save();c.clipPath(I,skia.ClipOp.kIntersect,True);rr(c,-w*.55,-70-o*.05,w*1.1,56,12,pt('FFFFFF'));ty=34+o*.62-34*tongue*op;fill(c,ell(0,ty+30,w*.62,58+26*tongue),'E88A96',8,.2);c.restore()
    c.restore()
def face_(c,x,y,s,op,tongue,t,cover=0.):
    """a face from the front, original drawing"""
    c.save();c.translate(x,y);c.scale(s,s);fill(c,smooth([(-250,520),(-300,330),(-110,250),(110,250),(300,330),(250,520)],60),'4C6FB8',14,.2);fill(c,tube([(0,150),(0,300)],[84,92],10),dk('F0BFA0',.12),6,.15)
    fill(c,smooth([(-236,-60),(-222,-250),(-110,-360),(60,-372),(200,-280),(242,-80),(250,120),(-250,120)],90),'5B3A2E',16,.2)
    jaw=26*op;fill(c,smooth([(-190,-120),(-150,-260),(0,-292),(150,-260),(190,-120),(180,60),(110,196+jaw),(0,238+jaw),(-110,196+jaw),(-180,60)],110),'F0BFA0',14,.12);b=bl(t,1.4,4.2,7.1,9.6)
    for q in(-1,1):
        c.save();c.translate(q*82,-86);c.drawPath(ell(0,0,38,25*(1-.9*b)),pt('FFFFFF'));
        if b<.6:c.drawCircle(0,0,17,pt('3B7A57'));c.drawCircle(0,0,9,pt('17152E'));c.drawCircle(5,-6,5,pt('FFFFFF'))
        c.restore();c.drawPath(poly(spline([(q*50,-140),(q*86,-154),(q*124,-138)],12),False),ln('5B3A2E',13));c.drawPath(ell(q*112,10,34,20),pt('F29A8E',.35))
    c.drawPath(poly(spline([(10,-60),(24,0),(0,18),(-14,12)],14),False),ln(dk('F0BFA0',.3),8));fill(c,smooth([(-196,-130),(-160,-270),(0,-318),(160,-270),(196,-130),(120,-232),(-40,-226),(-120,-206)],80),'5B3A2E',8,.2)
    lips(c,0,116+jaw*.4,.52,op,0.,tongue);c.restore()
SY=.46                                                          # one syllable in the picture
def ga(T,starts):
    """how far the mouth is open (never closes: a GA has no closed lips) and the back of the tongue"""
    o=.24;g=0.
    for a in starts:
        q=(T-a)/SY
        if -.45<q<1.5:g=max(g,sm((q+.4)/.3)*(1-sm((q-.0)/.22)));o=max(o,.24+.62*sm((q+.02)/.26)*(1-sm((q-.62)/.6)))
    return o,g
# ------------------------------------------------ trick 4: both rows come from ROW
INK=[('RED','E0363C'),('GREEN','2E9E4F'),('BLUE','2F6FE0'),('ORANGE','F08A1C'),('PURPLE','8B45C4')]
ROW=[0,2,1,4,3,1,0,3];WORD=[2,1,3,0,4,0,4,2]                     # ink of each item; the word that is written (never the same)
RX=lambda i:330+420*(i%4);RY=lambda i:400+300*(i//4)
def shapes(c,k=99.,y=0):
    for i,q in enumerate(ROW):
        e=back(k*9-i) if k<99 else 1
        if e>0:c.save();c.translate(RX(i),RY(i)+y);c.scale(e,e);rr(c,-140,-62,280,124,26,pt(INK[q][1]));c.restore()
def words(c,k=99.,y=0):
    for i,q in enumerate(ROW):
        e=back(k*9-i) if k<99 else 1
        if e>0:c.save();c.translate(RX(i),RY(i)+y);c.scale(e,e);text(c,INK[WORD[i]][0],0,46,132,INK[q][1]);c.restore()
# ------------------------------------------------ street and people from the side
def street(c,t,cam=0.,S=(('8CC7E8',0),('A9D8EE',180),('CDE8F0',360))):
    sky(c,[(b,a) for a,b in S]);clouds(c,t,8,120,n=4,s0=120)
    for i,(w,h,k,r) in enumerate(((300,430,'E8A27A','C97B5A'),(250,520,'7FB7A6','5E9A8A'),(340,390,'F0CF87','D3AC5E'),(270,560,'C58FA8','A76F8B'),(320,450,'8FA9D6','6F8ABA'),(300,500,'E8A27A','C97B5A'),(330,420,'9BC48A','7BA76B'))):
        x=-60+i*300-cam*.6;rect(c,x,780-h,w-8,h,k);rect(c,x-6,780-h-22,w+4,24,r)
        for a in range(3):
            for b in range(int(h/150)):rr(c,x+34+a*(w-90)/2.6,780-h+40+b*130,46,72,6,pt('FFF6DC' if (a+b+i)%3 else '6E88A8'))
    rect(c,-20,776,1960,60,'D9CDBB');rect(c,-20,830,1960,14,'B7A994');rect(c,-20,844,1960,300,'8A8FA0');[rect(c,-60+i*260-cam%260,985,150,14,'F4EEDC') for i in range(9)]
A_=dict(jac='E77C8A',jac2='D9583E',tro='3A4A7A',hair='7A4A32',skin='F0BFA0',nopack=1)
B1=dict(jac='4C9A66',jac2='3F8456',tro='5B4A6E',hair='2B1D2E',skin='B87A52',nopack=1,short=1)
B2=dict(jac='3E78B8',jac2='2F6098',tro='4A3B34',hair='C98A3B',skin='D99A72',nopack=1,short=1)
CHD=8.4                                                         # length of the street scene
def change(c,t,mark=False,who=None):
    """one and the same scene, first watch and replay; the second person is somebody else as soon as the board covers the spot"""
    street(c,t);tk=lambda a,b:.35*max(0,sin(t*5+a))*(1 if int(t/1.6)%2==b else .2)
    X=-560+520*max(0,t-1.7);bx=1130;sw=X>bx-330                  # board: 700 wide, X = its left side
    talk=lambda k:P(bl=(1.1,3.3,6.2),arm=((40,-20),(.5+k*1.6,.4,(74,-70)),(1.5+k*1.6,.5,(40,-20)),(5.2+k,.4,(74,-76)),(6.3+k,.5,(40,-20))),smile=.8)
    ex(c,('cA',1),t,770,g=930,s=1.18,f=1,D=10,cols=A_,hatless=True,pose=talk(0));w=B2 if sw else B1;ex(c,('cB',2 if sw else 1),t,bx,g=930,s=1.18,f=-1,D=10,cols=w,hatless=True,pose=talk(1))
    if mark and sw and X>bx+80:c.drawPath(ell(bx,700,190,300),ln(YE,14))
    if X<2100:
        for i,x in enumerate((X+60,X+640)):ex(c,('cC',i),t,x-(520*max(0,t-1.7)),w=(0,520*10,1.7,11.7),g=990,s=1.15,D=10,cols=VIS[2+i],pose=P(arm=(58,-60),arm2=(50,-60)))
        rr(c,X+6,470,700,440,12,pt(NV,.2));rr(c,X,456,700,440,12,pt('B9805A'));rr(c,X+26,482,648,388,8,pt('F3E3C3'));c.drawPath(smooth([(X+90,800),(X+240,600),(X+370,740),(X+500,560),(X+620,800)],40),pt('7FB7A6'));c.drawCircle(X+540,560,42,pt(YE))
# ------------------------------------------------ trick 1: court from above
CT=15.;TEAM=dict(y=('FFCD40','D99A1C'),b=('3F63C9','2C4798'))
def pos(k,i,t):
    """player i of team k; smooth paths that stay apart"""
    a=2*pi*(i/3+(0 if k=='y' else 1/6));r=1+.26*sin(t*.55+i*2.1+(k=='b')*1.3);return np.array([960+(480+70*sin(t*.4+i))*cos(a+t*.24)*r,560+(290)*sin(a+t*.24)*r])
PY=[(.9,0,1),(2.3,1,2),(3.6,2,0),(5.2,0,2),(6.6,2,1),(8.1,1,0),(9.4,0,1),(11.0,1,2),(12.6,2,0)]      # yellow: start, from, to  -> 9 passes
PB=[(1.5,0,2),(3.0,2,1),(4.6,1,0),(6.0,0,1),(7.4,1,2),(8.8,2,0),(10.3,0,2),(12.0,2,1)]
PD=.62;N_PASS=len(PY)
def ball(k,L,t):
    h=L[0][1]
    for a,i,j in L:
        if t>=a+PD:h=j
        elif t>=a:q=(t-a)/PD;return lerp(pos(k,i,t),pos(k,j,t),q*q*(3-2*q)),1+.35*sin(pi*q),(i,j)
    p=pos(k,h,t);v=np.array([960,560.])-p;return p+v/np.linalg.norm(v)*52,1.,(h,h)
def court(c,t,odd=True,hl=0.):
    c.drawPaint(pt('D9A066'));[rect(c,-20,j*90,1960,4,'C98E55') for j in range(13)];c.drawRect(skia.Rect.MakeXYWH(120,70,1680,940),ln('FFF4E2',10));c.drawLine(960,70,960,1010,ln('FFF4E2',10));c.drawCircle(960,540,170,ln('FFF4E2',10))
    for q in(-1,1):c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(960+q*840-230,310,960+q*840+230,770),90 if q>0 else -90,180),ln('FFF4E2',10))
    for k,L in(('b',PB),('y',PY)):
        bp,z,ij=ball(k,L,t)
        for i in range(3):
            p=pos(k,i,t);v=bp-p;a=math.atan2(v[1],v[0]);h,h2=TEAM[k];hv=i in ij;c.save();c.translate(*map(float,p));c.drawPath(ell(8,12,66,60),pt(NV,.2));c.rotate(math.degrees(a));f=14*sin(t*6+i*2);[c.drawPath(ell(6+q*f,q*22,24,12),pt('2A2A3E')) for q in(-1,1)]
            for q in(-1,1):fill(c,tube([(0,q*46),(30,q*(48 if not hv else 40)),(56 if hv else 40,q*(20 if hv else 40))],[15,13,11],12),h,4,.2);c.drawCircle(56 if hv else 40,q*(20 if hv else 40),11,pt(('B87A52','F0BFA0','8A5636')[i]))
            fill(c,ell(0,0,34,62),h,8,.2);c.drawCircle(4,0,31,pt(('2B1D2E','7A4A32','3A2A22')[i]));c.drawCircle(10,0,20,pt(lt(('2B1D2E','7A4A32','3A2A22')[i],.12)));c.restore()
        c.drawPath(ell(bp[0]+14*z,bp[1]+18*z,24*z,22*z),pt(NV,.25));c.drawCircle(float(bp[0]),float(bp[1]),25*z,pt('FFFFFF' if k=='y' else 'E8682A'));c.drawCircle(float(bp[0]),float(bp[1]),25*z,ln(NV,4))
    if odd:
        u=(t-4.2)/7.4
        if 0<u<1:x,y=lerp(2140,-220,u),600+60*sin(u*7);c.save();an.octo(c,x,y+60,.62,t*1.6,h='4F7FC9',look=(-.6,0));c.restore();hl>0 and c.drawPath(ell(x,y-20,210,220),ln('FF5B4D',14,hl))

def guide(c,key,t,x,g=1050,s=1.,f=1,at=(1.,),gaze=(1,-1),up=-110):
    """the explorer beside an explanation: looks at it, blinks, and points at the given moments"""
    A=[(40,-20)]
    for a in at:A+=[(a,.45,(84,up)),(a+1.7,.5,(40,-20))]
    ex(c,(key,1),t,x,g=g,s=s,f=f,D=14,pose=P(arm=tuple(A),gaze=gaze,bl=(1.4,3.6,5.9,8.3,10.8)))
def pulse(c,x,y,rx,ry,t,h='FFCD40',w=9):
    """a line that breathes around the thing the voice talks about"""
    if t>0:k=.5+.5*sin(t*4);c.drawPath(ell(x,y,rx+12*k,ry+12*k),ln(h,w,sm(t/.4)*(.65+.35*k)))
