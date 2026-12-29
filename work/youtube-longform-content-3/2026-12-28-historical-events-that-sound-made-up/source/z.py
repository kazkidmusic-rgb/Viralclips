"""sizes for this video: a person of 1.75 m is 380 px at s=1, so 217 px per metre. Everything near a person is drawn from that."""
from y import *
M=217.
def pp(c,key,t,x,g,s,cols,f=1,w=None,D=18,hold=None,shade=True,**p):
    p={k:(q[0] if isinstance(q,tuple) and len(q)==1 else q) for k,q in p.items()};p.setdefault('bl',(1.3,3.9,6.6,9.4,12.));return ex(c,(key,1),t,x,w=w,g=g,s=s,f=f,D=D,cols=cols,hatless=not cols.get('hk'),pose=P(**p),hold=hold,shade=shade)
def inhand(kind='letter',bg='FFFDF4',k=1.,r=8):
    """a real sheet (about 21 by 29 cm) or an envelope (24 by 12 cm) in the hand"""
    def hold(c,h1,h2):
        if kind=='env':
            G(c,float(h1[0])+18,float(h1[1])-8,k,r);rr(c,-24,-13,52,28,3,pt(NV,.22));rr(c,-26,-15,52,28,3,pt(bg));c.drawPath(poly([(-25,-14),(0,3),(25,-14)],False),ln(dk(bg,.25),2.2));c.drawCircle(0,2,4,pt('8A1E34'));c.restore();return
        G(c,float(h1[0])+16,float(h1[1])-20,k,r);rr(c,-21,-30,46,62,3,pt(NV,.22));rr(c,-23,-32,46,62,3,pt(bg));[c.drawLine(-16,-20+9*i,(14,10,14,6,12)[i],-20+9*i,ln('8E99B4',2.6)) for i in range(5)];c.restore()
    return hold
def reads(c,key,t,x,g,s,cols,f=1,kind='letter',**p):p.setdefault('arm',((74,-74),));return pp(c,key,t,x,g,s,cols,f,hold=inhand(kind),**p)
def board(c,x,y,w,h,k=1.,tag='ENLARGED',bg='22305E'):
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(float(k),float(k));rr(c,-w/2+10,-h/2+14,w,h,30,pt(NV,.25));rr(c,-w/2,-h/2,w,h,30,pt('F4EBD6'));rr(c,-w/2+14,-h/2+14,w-28,h-28,22,pt(bg));c.restore();tag and k>.9 and label(c,tag,x,y+h/2+4,9,40)
def bletter(c,x,y,t,head='',lines=6,sig=None,w=560,h=700,s=.98,ink='4A4A6A',fn=None):
    """the letter from somebody's hand, shown large on a board"""
    k=back(t/.35);board(c,x,y,w,h,k)
    if k>.8:
        G(c,x,y-4,s*min(1,k));rect(c,-220,-316,440,632,'FFF8E6')
        if head:sz=min(66,66*380/max(1,font(66).measureText(head)));text(c,head,0,-232,sz,'4A3A34');rect(c,-176,-206,352,5,'C9B48A')
        for i in range(lines):scrib(c,-176,-150+50*i,(350,340,356,300,350,210)[i%6],t-.2-.1*i,i+3,ink,.8)
        if sig is not None and sig>0:
            q=spline([(-150,244),(-110,166),(-84,256),(-50,200),(-20,244),(10,206),(44,246),(80,190),(110,242),(170,220)],90);n=int(90*min(1,sig/1.1));n>1 and c.drawPath(poly(q[:n],False),ln('22408A',12))
        fn and fn(c);c.restore()
def stsheet(c,x,y,s,h='B83A50',r=0.,flat=False):
    """a full sheet of stamps as it really is beside a person: about 25 cm"""
    G(c,x,y,s,r);flat and c.scale(1,.34);rect(c,-26,-26,56,56,NV,.18);rect(c,-28,-28,56,56,'FFF6E6');[rect(c,-25+i*9.,-25+j*9.,7,7,h) for i in range(6) for j in range(6)];c.restore()
def note(c,x,y,s,r=0.,flat=False,h='8FBF8A'):
    """a bank note at real size (about 19 cm for an old one)"""
    G(c,x,y,s,r);flat and c.scale(1,.45);rr(c,-20,-9,42,19,2,pt(NV,.2));rr(c,-21,-10,42,19,2,pt(h));c.drawCircle(0,0,5.5,pt(dk(h,.3)));c.drawRect(skia.Rect.MakeXYWH(-18,-7,36,13),ln(dk(h,.25),1.6));c.restore()
def crossfade(c,a,h=NV):a>0 and c.drawPaint(pt(h,a))
def spk(c,x,y,r,h):
    if r>1:c.drawPath(poly([(x+cos(i*pi/4)*(r if i%2==0 else r*.34),y+sin(i*pi/4)*(r if i%2==0 else r*.34)) for i in range(8)]),pt(h))
def tagp(c,x,y,s,k,bg,sz=66):
    if k<=0:return
    w=font(sz).measureText(s);G(c,x,y,k,-4);c.drawPath(poly([(-w/2-60,0),(-w/2-24,-52),(w/2+30,-52),(w/2+30,52),(-w/2-24,52)]),pt(bg));c.drawCircle(-w/2-28,0,10,pt(NV));text(c,s,6,24,sz,NV);c.restore()
def stamp_ok(c,x,y,u,s=46):
    if u>0:k=1+1.2*(1-sm(u/.18));c.save();c.translate(x,y);c.scale(k,k);c.drawCircle(0,0,s,pt('FFFFFF'));c.drawCircle(0,0,s-7,pt(GR));check(c,0,0,s*.45,1,'FFFFFF');c.restore()
def table(c,x0,x1,y,g,h='8A5432'):
    """a table with legs: people stand behind it or beside it"""
    [rect(c,q,y,26,g-y,dk(h,.2)) for q in(x0+24,x1-50)];rect(c,x0,y-12,x1-x0,30,lt(h,.14));rect(c,x0,y+14,x1-x0,10,dk(h,.25))
def door(c,x,g,s,h='7A4A2E',glass=None,op=0.):
    """a door of 2.1 m by .95 m at the scale of a person of size s"""
    w,H_=.95*M*s,2.1*M*s;rect(c,x-w/2-14,g-H_-14,w+28,H_+14,dk(h,.3))
    if op>0:rect(c,x-w/2,g-H_,w,H_,'BFD8E0');rr(c,x-w/2-w*.12*op,g-H_,w*(1-.86*op),H_,4,pt(h));return
    rr(c,x-w/2,g-H_,w,H_,4,pt(h));glass and rr(c,x-w*.32,g-H_*.92,w*.64,H_*.42,5,pt(glass));c.drawCircle(x+w*.36,g-H_*.46,.035*M*s,pt('E8C27A'))
def postoffice(c,x,g,t,snow=0.,k=2.):usps(c,x,g,k,t,snow=snow)
KP=.86          # a person right in front of postoffice(k=2)
INS50=cl('6A6258','3E4658','4A3226','E9B592',hk='fedora',hat='5A5248',band='2E2620')
