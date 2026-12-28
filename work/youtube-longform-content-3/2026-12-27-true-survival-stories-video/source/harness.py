"""a person who hangs in a harness: the rope holds the waist, the hands hold the rope. Loaded by the scenes that need it."""
from w import *
del __file__          # not part of the shared code: pieces.py must not see it, wherever it was loaded
RES=dict(jac=OR,jac2='C9551E',tro='2E3A5E',skin='E9B592',head='FFE08A',belt='17152E',face=None)
def hang(c,t,k=RES,pull=0.,kick=0.,climb=0.):
    """origin = where the rope meets the belt; height about 160. climb 0..1 = hands move up one after the other"""
    sw=4*sin(t*1.6)+kick*7*sin(t*5);J_,D=k['jac'],dk(k['jac'],.2);a=sin(climb*2*pi*3)
    hi,lo=(0,-74-10*a),(0,-52+10*a);sh=(-20,-40);hip=(-15,12);head=(-20,-66)
    c.drawPath(tube([(-14,-38),(2,-28 if a<0 else -34),lo],[8,7,6]),pt(D));c.drawCircle(lo[0],lo[1],6.5,pt(dk(k['skin'],.1)))
    for q,(x,h_) in enumerate(((0,dk(k['tro'],.22)),(5,k['tro']))):
        kn=(20+x+sw*.3,30-6*kick*(1 if q else -1)*sin(t*5));f=(12+x+sw,68);c.drawPath(tube([hip,kn,f],[12,10,8]),pt(h_));c.drawPath(ell(f[0]+6,f[1]+4,13,7),pt('2A2030'))
    fill(c,tube([sh,(-20,-14),hip],[17,18,15],16),J_,5,.2)
    if k.get('dirt'):
        for x_,y_,a_ in((-22,-8,6),(-14,-26,4),(-26,2,5)):c.drawPath(ell(x_,y_,a_,a_*.8),pt('6E5236',.8))
        c.drawPath(ell(5+20,30,6,5),pt('6E5236',.85));c.drawPath(ell(17,54,5,6),pt('6E5236',.85))
    if k.get('tear'):c.drawPath(poly([(18,20),(27,24),(30,33),(22,35),(17,28)]),pt(k['skin']));c.drawPath(poly([(-30,-22),(-22,-26),(-19,-18),(-27,-15)]),pt(dk(k['jac'],.5)))
    c.drawPath(tube([(-31,4),(-14,9),(2,2)],[5,5,5]),pt(k['belt']));c.drawPath(tube([(-20,20),(-4,24),(3,4)],[3.6,3.6,3.6]),pt(k['belt']));c.drawPath(tube([(-26,-36),(-12,-14),(0,0)],[3.4,3.4,3.4]),pt(k['belt']))
    x,y=head;S=k['skin']
    if k.get('hood'):fill(c,ell(x,y,21,23),J_,5,.2);c.drawPath(ell(x+6,y,14,17),pt('F3E6D2'));c.drawPath(ell(x+7,y+1,11,13),pt(S))
    else:c.drawCircle(x,y,17,pt(S));c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-19,y-21,x+19,y+17),172,196),pt(k['head']))
    if k.get('goggles'):rr(c,x-1,y-6,20,8,3,pt('3A3448'))
    elif k.get('eyes'):[(c.drawPath(ell(x+q,y-2,3.6,4.4),pt('FFFFFF')),c.drawCircle(x+q+.8,y-2.6,1.9,pt('17152E'))) for q in(3,13)];c.drawPath(ell(x+9,y+8,2.8,3.4),pt('6A2A2E'))
    c.drawLine(0,0,0,min(hi[1],lo[1])-14,ln('5E4634' if k.get('hood') else 'FFE08A',3.4));c.drawCircle(0,1,4.5,pt('C9D2DC'))
    c.drawPath(tube([(-24,-38),(-4,-44 if a>0 else -36),hi],[8.5,7.5,6]),pt(J_));c.drawCircle(hi[0],hi[1],7,pt(S))
def lifted(c,x,y,S,t,rope,n=1,cols=(RES,),**q):
    """helicopter in the scale of dot_man S, with n people in a harness"""
    k=.95*S
    def L(c):
        c.scale(1/.95*.62,1/.95*.62)
        for i in range(n):c.save();c.translate(-22*(n-1)+44*i,78);c.drawLine(0,0,22*(n-1)-44*i,-78,ln('FFE08A',4));hang(c,t+i,cols[i%len(cols)]);c.restore()
    heli(c,x,y,k,t,rope=rope/k if rope>0 else 0,load=L if n else None,**q)
def close(c,x,y,r,t,k,n=1,cols=(RES,),bg='CFE3EA'):
    """round picture with the same people, closer"""
    def f(c):
        rect(c,x-r-20,y-r-20,2*r+40,2*r+40,bg);s=r/110
        for i in range(n):q=x+(i-(n-1)/2)*r*.8;c.drawLine(x,y-r-40,q,y-r*.55,ln('B07A2E',3.4*s));c.save();c.translate(q,y+.12*r);c.scale(s,s);c.drawLine(0,-60,0,-.67*r/s,ln('B07A2E',3.4));hang(c,t+i,cols[i%len(cols)]);c.restore()
    k>0 and lens(c,x,y,r,f,k)
