"""Thumbnail: WHO'S INSIDE? The closed coffin between the parcels in the dark mail car, one lamp above it."""
import skia,land
from y import *
W2,H2=1280,720
def main():
    sf=skia.Surface(W2,H2);c=sf.getCanvas();c.save();c.scale(.6667,.6667);c.save();cam_(c,1.62,1010,835,960,700);mailcar(c,2.);c.restore();c.drawPaint(pt('0B0F2C',.62));[c.drawPath(poly([(960,-160),(960-w,1100),(960+w,1100)]),pt('FFD98A',a)) for w,a in((900,.12),(700,.14),(500,.16))]
    c.save();cam_(c,1.62,1010,835,960,700);sack(c,560,950,1.1);parcel(c,1450,985,220,170,'D2A574');parcel(c,1455,815,150,110);[c.drawPath(ell(1000,900,rx,ry),pt('FFE9B8',.12)) for rx,ry in((420,190),(370,150))];coffin(c,1000,975,1.1,h='A8662E',hd='FFCD40');c.restore();question(c,980,640,240,1.) if 0 else None;c.restore()
    def T(s,x,y,wd_,k):
        z=100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.17));c.drawString(s,x,y,f,pt(k));print(s,round(z))
    T('WHO’S INSIDE?',44,196,900,YE);land.logo(c,1140,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
