"""Thumbnail: one person in a deep crack in the ice, on one rope."""
import skia,land
from b3 import *
W2,H2=1280,720
sf=skia.Surface(W2,H2);c=sf.getCanvas();c.save();c.scale(.6667,.6667)
c.drawPaint(pt('E9C9B0'));rect(c,0,0,1920,150,'B9A2C4');rect(c,0,190,1920,900,'DCE8F8');rect(c,0,190,1920,18,'FFFFFF');[c.drawPath(poly(spline([(-60,330+i*120),(500,318+i*120),(1000,340+i*120),(1980,324+i*120)],24),False),ln('C2D4EE',9)) for i in range(7)]
crev(c,1450,680,190);hsled(c,560,196,1.);c.drawLine(680,160,1090,190,ln('5E4634',9));c.drawLine(1090,190,1235,300,ln('5E4634',9));x,y=1235,300
c.save();c.translate(x,y);S=3.9;c.scale(S,S);c.drawPath(tube([(-2,-2),(-9,26),(-7,50)],[7,8,9]),pt('6E573E'));c.drawPath(tube([(4,-10),(9,24),(6,50)],[7,8,9]),pt('6E573E'));fill(c,tube([(0,48),(0,100)],[23,20],14),'E0703A',6,.2);c.drawPath(tube([(-6,98),(-14,132),(-24,160)],[12,10,9]),pt('4A3C30'));c.drawPath(tube([(6,98),(16,126),(8,160)],[12,10,9]),pt('5B4A3E'));c.drawPath(ell(-25,166,15,8),pt('2A2030'));c.drawPath(ell(9,166,15,8),pt('2A2030'));fill(c,ell(0,26,22,25),'E0703A',5,.2);c.drawPath(ell(6,26,15,18),pt('F3E6D2'));c.drawPath(ell(7,27,12,14),pt('D9A583'));[(c.drawPath(ell(q,25,3.2,3.8),pt('FFFFFF')),c.drawCircle(q+.6,25.6,1.7,pt('17152E'))) for q in(3,12)];c.drawPath(ell(8,35,2.6,3.4),pt('6A2A2E'));c.restore();c.restore()
def T(s,x,y,wd_,k):
    z=100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.2));c.drawString(s,x,y,f,pt(k));print(s,round(z))
T('ONE',40,430,330,'FFFFFF');T('ROPE',40,640,440,'FFCD40');land.logo(c,1140,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v3.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
