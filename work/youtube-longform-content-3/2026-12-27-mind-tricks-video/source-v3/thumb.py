"""Thumbnail: CAN YOU BEAT IT? The smug brain in front of the spiral. No visitor from number one."""
import skia,land
from y import *
W2,H2=1280,720
def main():
    sf=skia.Surface(W2,H2);c=sf.getCanvas();c.save();c.scale(.6667,.6667);c.save();c.translate(-40,-120);c.scale(1.36,1.36);spiral(c,0.);c.restore();c.drawPaint(pt('1B1A5E',.12));brain(c,1265,600,2.35,.6,'smug',(-.9,-.1));c.restore()
    def T(s,x,y,wd_,k):
        z=100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.2));c.drawString(s,x,y,f,pt(k));print(s,round(z))
    T('CAN YOU',44,236,470,'FFFFFF');T('BEAT IT?',44,470,500,YE);land.logo(c,1150,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
