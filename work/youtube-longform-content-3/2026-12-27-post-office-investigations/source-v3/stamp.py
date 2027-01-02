"""our own drawing of an old-fashioned stamp, made up from scratch: no real design is copied"""
from land import *
import numpy as np
W_,H_=1600,1040;sf=skia.Surface(W_,H_);c=sf.getCanvas();c.drawPaint(pt('E9DDC4'))
def stamp(x,y,a,s,h):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);w,g=440,540
    for q,al in((12,.22),(0,1)):
        P=skia.Path();P.addRect(skia.Rect.MakeXYWH(-w/2,-g/2,w,g));H=skia.Path()
        for i in range(12):
            for yy in(-g/2,g/2):H.addCircle(-w/2+i*w/11,yy,13)
        for i in range(14):
            for xx in(-w/2,w/2):H.addCircle(xx,-g/2+i*g/13,13)
        P=skia.Op(P,H,skia.PathOp.kDifference_PathOp);c.save();c.translate(q,q);c.drawPath(P,pt(NV if q else 'FFFDF4',al));c.restore()
    c.drawRect(skia.Rect.MakeXYWH(-180,-228,360,456),pt(h));c.drawRect(skia.Rect.MakeXYWH(-166,-214,332,428),ln('FFFDF4',5));c.drawPath(ell(0,-34,122,150),pt('FFFDF4'));c.drawPath(ell(0,-34,108,136),ln(h,5))
    c.save();c.translate(0,-34);c.drawRect(skia.Rect.MakeXYWH(-66,-36,132,84),pt(h));c.drawPath(poly([(-66,-36),(66,-36),(0,18)]),ln('FFFDF4',7));c.restore()
    text(c,'TWO CENTS',0,186,66,'FFFDF4');c.restore()
stamp(455,560,-9,1.12,'3E6E9E');stamp(1090,500,7,1.38,'B8433A')
sf.makeImageSnapshot().save('stampcard.png',skia.kPNG)
