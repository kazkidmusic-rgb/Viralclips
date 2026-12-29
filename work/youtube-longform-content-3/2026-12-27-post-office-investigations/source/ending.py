"""The fixed logo ending: the logo pops up, moves to the top, a round place for the subscribe button and two empty video frames follow.
The logo moves up at JOIN seconds. In a video:  start(x) = when the ending begins, if the voice says "join ..." at x seconds."""
from land import *
import land
JOIN=81/24;LEN=280/24
start=lambda x:round((x-.2-JOIN)*24)/24
def draw_(c,t):
    u=t-JOIN;c.drawPaint(pt(NV));[c.drawPath(ell(960,540,w*(1+.02*sin(t*2)),w*.62),pt('22306E',a)) for w,a in((1250,.35),(950,.4),(650,.45))]
    [(c.save(),c.translate((i*271+40*sin(t*.5+i))%2000-40,(i*197+t*(34+9*(i%4)))%1240-80),c.rotate(20*sin(t*.8+i)+i*30),fill_(c,i),c.restore()) for i in range(16)]
    k=back(t/.5);e=sm(u/.8);c.save();c.translate(lerp(960,BX[0],e),lerp(500,LY,e));c.scale(k*lerp(1.7,.98,e),k*lerp(1.7,.98,e));land.logo(c,-20,-10,1,t);c.restore();s=back((u-.75)/.35)
    if s>0:
        c.save();c.translate(1000,CIY);c.scale(s,s);text(c,'SUBSCRIBE',-20,27,78,YE);g=7*sin(t*3);c.drawPath(poly([(148+g,0),(222+g,0)],False),ln('FFFFFF',10));c.drawPath(poly([(200+g,-24),(228+g,0),(200+g,24)],False),ln('FFFFFF',10));c.restore()
        c.save();c.translate(CIX,CIY);c.scale(s,s);c.drawCircle(0,0,CR,pt('22306E'));c.drawCircle(0,0,CR+3,ln('8FA3E0',6));c.restore()
    for i in(0,1):
        q=back((u-1.-.2*i)/.4)
        if q>0:c.save();c.translate(BX[i],BY);c.scale(q,q);box(c,-VW/2,-VH/2,VW,VH,14,pt('22306E'));box(c,-VW/2-3,-VH/2-3,VW+6,VH+6,16,ln('8FA3E0',6));c.restore()
# the big logo fades into the finished layout instead of moving there: fewer flashes. All three places are complete FADE seconds after JOIN
FADE=.8
def draw(c,t):
    global JOIN
    J=JOIN;u=t-J
    try:
        JOIN=1e6;draw_(c,t)
        if u>0:JOIN=t-10;c.saveLayerAlpha(None,int(round(255*sm(u/FADE))));draw_(c,t);c.restore()
    finally:JOIN=J
# places for YouTube's own buttons at 1920x1080 (S-608). AREA = the tightest measured limits. VW x VH = the smallest video element; the outlines lie outside the openings
AREA=(48,141,1876,916);VW,VH=620,349;BX=(480,1440);BY=714.5;CIX,CIY,CR=1440,352,150;LY=335
def box(c,x,y,w,h,r,p):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),p)
def fill_(c,i):box(c,-26,-34,52,68,7,pt((YE,CY,'FFFFFF')[i%3],.34))
