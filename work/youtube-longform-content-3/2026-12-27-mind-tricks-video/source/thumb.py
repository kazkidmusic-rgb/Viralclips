"""Thumbnail: 10 Mind Tricks (Ebbinghaus circles). Both middle circles are drawn by the same line with the same radius."""
import skia,numpy as np
from w import *
from branding import rays
W2,H2=1280,720;RR=66;YY=438;XA,XB=598,1000
def main():
    sf=skia.Surface(W2,H2);c=sf.getCanvas();c.drawPaint(pt(NV));rays(c,800,440,1200,30,.9)
    ex_=skia.Image.open('brand/explorer.png');h=930;w=h*ex_.width()/ex_.height();c.drawImageRect(ex_,skia.Rect.MakeXYWH(-30,284,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    def ring_(x,n,r,d,o):
        for i in range(n):a=2*pi*i/n+o;c.drawCircle(x+cos(a)*d,YY+sin(a)*d,r+9,pt('0A1130'))
        for i in range(n):a=2*pi*i/n+o;c.drawCircle(x+cos(a)*d,YY+sin(a)*d,r,pt(CY))
    ring_(XA,9,23,112,0);ring_(XB,6,84,184,pi/6)
    for x in(XA,XB):c.drawCircle(x,YY,RR+9,pt('0A1130'));c.drawCircle(x,YY,RR,pt('FF8A2B'))
    def T(s,x,y,wd,k):
        z=100*wd/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.2));c.drawString(s,x,y,f,pt(k))
    T('SAME',34,142,330,'FFFFFF');T('SIZE?',34,284,330,YE)
    land.logo(c,1146,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
import land
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
a=np.asarray(im).astype(int);k=(a[...,0]>200)&(abs(a[...,1]-138)<40)&(a[...,2]<110)
for x in(XA,XB):q=k[YY-120:YY+120,x-90:x+90];ys,xs=np.where(q[40:200]);print(x,'orange pixels',q.sum(),'width',xs.max()-xs.min()+1,'height',ys.max()-ys.min()+1)
