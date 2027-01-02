"""Thumbnail: one person in a deep crack in the ice, on one rope."""
import skia,land
from b3 import *
W2,H2=1280,720
sf=skia.Surface(W2,H2);c=sf.getCanvas();c.save();c.scale(.6667,.6667)
c.drawPaint(pt('E9C9B0'));rect(c,0,0,1920,150,'B9A2C4');rect(c,0,190,1920,900,'DCE8F8');rect(c,0,190,1920,18,'FFFFFF');[c.drawPath(poly(spline([(-60,330+i*120),(500,318+i*120),(1000,340+i*120),(1980,324+i*120)],24),False),ln('C2D4EE',9)) for i in range(7)]
crev(c,1450,680,190);hsled(c,560,196,1.);c.drawLine(680,160,1090,190,ln('5E4634',9));x,y=1235,640;S=3.7
import harness;c.drawLine(1090,190,x,y-98*S,ln('5E4634',9))
c.save();c.translate(x,y);c.scale(S,S);harness.hang(c,0.,dict(jac='E0703A',tro='4A3C30',skin='D9A583',belt='2A2030',hood=1,eyes=1),climb=.08)
fill(c,ell(-22,-66,21,23),'E0703A',5,.2);c.drawPath(ell(-16,-66,14,17),pt('F3E6D2'));c.drawPath(ell(-15,-65,11,13),pt('D9A583'));[(c.drawPath(ell(-22+q,-68,3.6,4.4),pt('FFFFFF')),c.drawCircle(-21+q,-68.6,1.9,pt('17152E'))) for q in(3,12)];c.drawPath(ell(-14,-58,2.8,3.4),pt('6A2A2E'));c.drawCircle(0,-84,7,pt('D9A583'));c.restore();c.restore()
def T(s,x,y,wd_,k):
    z=100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.2));c.drawString(s,x,y,f,pt(k));print(s,round(z))
T('ONE',40,430,330,'FFFFFF');T('ROPE',40,640,440,'FFCD40');land.logo(c,1140,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v4.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
