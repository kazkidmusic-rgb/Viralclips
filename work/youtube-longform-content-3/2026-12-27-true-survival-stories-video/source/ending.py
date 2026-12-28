"""The fixed logo ending: the logo pops up, moves to the top, SUBSCRIBE and two empty video frames follow.
The logo moves up at JOIN seconds. In a video:  start(x) = when the ending begins, if the voice says "join ..." at x seconds."""
from land import *
import land
JOIN=81/24;LEN=280/24
start=lambda x:round((x-.2-JOIN)*24)/24
def draw(c,t):
    u=t-JOIN;c.drawPaint(pt(NV));[c.drawPath(ell(960,540,w*(1+.02*sin(t*2)),w*.62),pt('22306E',a)) for w,a in((1250,.35),(950,.4),(650,.45))]
    [(c.save(),c.translate((i*271+40*sin(t*.5+i))%2000-40,(i*197+t*(34+9*(i%4)))%1240-80),c.rotate(20*sin(t*.8+i)+i*30),fill_(c,i),c.restore()) for i in range(16)]
    k=back(t/.5);e=sm(u/.8);c.save();c.translate(960,lerp(500,300,e));c.scale(k*lerp(1.7,1.1,e),k*lerp(1.7,1.1,e));land.logo(c,-20,-10,1,t);c.restore();s=back((u-.3)/.35)
    if s>0:c.save();c.translate(960,590+(6*sin(t*5)));c.scale(s,s);box(c,-250,-62,500,124,62,pt('E0453A'));text(c,'SUBSCRIBE',0,29,84,'FFFFFF');c.restore()
    for i in(0,1):
        q=back((u-.8-.2*i)/.4)
        if q>0:x=480+960*i;c.save();c.translate(x,850);c.scale(q,q);box(c,-300,-169,600,338,22,pt('22306E'));box(c,-300,-169,600,338,22,ln((YE,CY)[i],9));c.drawPath(poly([(-34,-48),(56,0),(-34,48)]),pt('FFFFFF',.9));c.restore()
def box(c,x,y,w,h,r,p):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),p)
def fill_(c,i):box(c,-26,-34,52,68,7,pt((YE,CY,'FFFFFF')[i%3],.34))
