"""Thumbnail: 138 DAYS, the overturned boat as shelter. An illustration, several people, on land."""
import skia,land
from w import *
W2,H2=1280,720
def main():
    sf=skia.Surface(W2,H2);c=sf.getCanvas();c.save();c.scale(.6667,.6667);ele(c,1.2);c.drawRect(skia.Rect.MakeWH(1920,1080),pt('0A1638',.16))
    upboat(c,1370,1010,1.5,'F6E3BE');[dot_man(c,x,g,3.1,h,.4) for x,g,h in((900,1030,'8A6F52'),(1010,1052,'A5523A'),(1125,1040,'5E7F72'))];snowfall(c,3.,26,a=.8);c.restore()
    e=skia.Image.open('brand/explorer.png');h=700;w=h*e.width()/e.height();c.drawImageRect(e,skia.Rect.MakeXYWH(-6,330,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    def T(s,x,y,wd_,k):
        z=100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.17));c.drawString(s,x,y,f,pt(k));print(s,round(z))
    T('138',44,270,400,YE);T('DAYS',480,270,430,'FFFFFF');land.logo(c,1146,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
