"""Thumbnail: FACE OR SHADOW? Two real NASA pictures of the same hill, only cropped, with their years; the explorer looks through a magnifier."""
import skia,land
from x import *
W2,H2=1280,720
def main():
    sf=skia.Surface(W2,H2);c=sf.getCanvas();c.save();c.scale(.6667,.6667);dots(c,'8E2F1E','9C3A26',1.);c.restore()
    photo(c,VK,560,440,400,400,1,(.533,.3,2.3),-3,'',36,12);photo(c,MG,1010,440,400,400,1,(.47,.5,1.12),3,'',36,12)
    e=skia.Image.open('brand/explorer.png');h=600;w=h*e.width()/e.height();c.drawImageRect(e,skia.Rect.MakeXYWH(-34,250,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    def T(s,x,y,wd_,k,z=None):
        z=z or 100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.17));c.drawString(s,x,y,f,pt(k));print(s,round(z),round(f.measureText(s)))
    T('FACE OR SHADOW?',40,164,940,YE)
    for s,x,r in(('1976',560,-3),('2001',1010,3)):
        f=font(76);q=f.measureText(s);c.save();c.translate(x,650);c.rotate(r);rr(c,-q/2-24,-52,q+48,86,16,pt(NV));c.drawString(s,-q/2,18,f,pt('FFFFFF'));c.restore()
    text(c,'PHOTOS: NASA / JPL / MSSS',1262,702,20,'FFFFFF',al='r')
    q=472/2.3;cx,cy=560+(.536*640-.533*640)/q*400,440+(.292*472-.3*472)/q*400;Rr=132;hw=.5*q*Rr/200/1.45
    c.drawPath(tube([[cx-90,cy+90],[cx-222,cy+214]],17),pt('7A4A32'));c.drawCircle(cx,cy,Rr+15,pt(NV));c.drawCircle(cx,cy,Rr+7,pt('FFFFFF'));c.save();c.clipPath(ell(cx,cy,Rr),skia.ClipOp.kIntersect,True);im=pic(VK);c.drawImageRect(im,skia.Rect.MakeXYWH(.536*640-hw,.292*472-hw,2*hw,2*hw),skia.Rect.MakeXYWH(cx-Rr,cy-Rr,2*Rr,2*Rr),skia.SamplingOptions(skia.CubicResampler.Mitchell()));c.restore()
    land.logo(c,1140,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
