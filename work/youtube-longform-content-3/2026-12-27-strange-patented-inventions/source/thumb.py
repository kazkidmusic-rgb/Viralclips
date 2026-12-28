"""Thumbnail: WHAT IS IT? Only the four legs, the belly and the tail of something big, in a spotlight."""
import skia,land
from pat import *
W2,H2=1280,720
sf=skia.Surface(W2,H2);c=sf.getCanvas();c.save();c.scale(.6667,.6667);c.drawPaint(pt('F2B441'));[c.drawPath(poly([(1180,560),(1180+2600*cos(a),560+2600*sin(a)),(1180+2600*cos(a+.13),560+2600*sin(a+.13))]),pt('F7C45E')) for a in np.linspace(0,2*pi,24,endpoint=False)];c.drawPath(ell(1130,1010,900,90),pt('B97A1E',.55))
dino(c,1140,1010,2.55,1.2,60+88*2.02,head=False);c.save();c.restore();c.restore()
def T(s,x,y,wd_,k):
    z=100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.2));c.drawString(s,x,y,f,pt(k));print(s,round(z))
T('WHAT IS IT?',40,186,760,'FFFFFF');land.logo(c,1140,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
