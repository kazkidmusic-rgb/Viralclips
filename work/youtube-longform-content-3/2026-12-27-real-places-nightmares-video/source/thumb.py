"""Thumbnail: 10 Real Places in America That Feel Like a Nightmare (steam vent under a magnifying glass)"""
import skia,numpy as np
from w import *
from branding import rays
W2,H2=1280,720
def main():
    sf=skia.Surface(W2,H2);c=sf.getCanvas();c.drawPaint(pt(NV));rays(c,860,380,1200,30,.9)
    ex_=skia.Image.open('brand/explorer.png');h=930;w=h*ex_.width()/ex_.height();c.drawImageRect(ex_,skia.Rect.MakeXYWH(-30,284,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    X,Y,R=880,412,290
    c.save();c.translate(X,Y);c.rotate(47);c.drawPath(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(R-6,-30,330,60),26,26)),pt('8A4B2A'));c.drawPath(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(R-6,-30,330,20),10,10)),pt('B0683C'));c.restore()
    c.drawCircle(X,Y,R+20,pt('0A1130'));c.drawCircle(X,Y,R+13,pt('FFFFFF'));c.save();cp=skia.Path();cp.addCircle(X,Y,R);c.clipPath(cp,True)
    for i,k in enumerate(('3A3F78','6A4E8C','B0648A','F09A6E')):c.drawRect(skia.Rect.MakeXYWH(X-R,Y-R+i*88,2*R,90),pt(k))
    M=lambda q,h,h2,s:(c.drawPath(poly(q),pt(h)),c.drawPath(poly([q[1],q[2],((q[0][0]+q[2][0])/2+20,q[2][1])]),pt(h2)))
    M([(X-330,Y+70),(X-190,Y-120),(X-20,Y+70)],'6E7492','5A5F80',0);M([(X+40,Y+70),(X+210,Y-140),(X+360,Y+70)],'6E7492','5A5F80',0)
    for px,py,a in((X-190,Y-120,1),(X+210,Y-140,1)):c.drawPath(poly([(px,py),(px-34,py+46),(px-10,py+36),(px+8,py+52),(px+34,py+42)]),pt('FFFFFF'))
    fill(c,smooth([(X-R-20,Y+66),(X-120,Y+40),(X+60,Y+56),(X+R+20,Y+36),(X+R+20,Y+R+30),(X-R-20,Y+R+30)],60),'E9C48A',12,.14)
    for x_,y_,a_,h_ in((X-190,Y+170,90,'D98F5E'),(X+190,Y+196,90,'F4E3BE'),(X+200,Y+100,70,'D98F5E')):c.drawPath(ell(x_,y_,a_,a_*.24),pt(h_))
    vx,vy=X+6,Y+140
    c.drawPath(ell(vx,vy,172,58),pt('B87A48'));c.drawPath(ell(vx,vy,146,45),pt('2A1A28'))
    B=[(0,-14,56),(-34,-66,62),(36,-78,66),(-8,-140,82),(-78,-176,74),(70,-188,80),(0,-238,96),(-76,-292,78),(84,-296,78),(20,-350,104)]
    for x_,y_,r in B[::-1]:c.drawCircle(vx+x_+7,vy+y_+9,r,pt('9FB6CF',.9))
    for x_,y_,r in B[::-1]:c.drawCircle(vx+x_,vy+y_,r,pt('FFFFFF'))
    for x_,y_,r in B[1:]:c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(vx+x_-r*.66,vy+y_-r*.66,vx+x_+r*.66,vy+y_+r*.66),20,95),ln('C4D3E4',9))
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,vy+4,W2,H2));o=skia.Path();o.setFillType(skia.PathFillType.kEvenOdd);o.addOval(skia.Rect.MakeLTRB(vx-300,vy-150,vx+300,vy+100));o.addOval(skia.Rect.MakeLTRB(vx-146,vy-45,vx+146,vy+45));c.clipPath(o,skia.ClipOp.kIntersect,True);c.drawPath(ell(vx,vy+8,178,60),pt('E9C48A'));c.drawPath(ell(vx,vy,172,58),pt('B87A48'));c.restore()
    c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(X-R+26,Y-R+26,X+R-26,Y+R-26),200,40),ln('FFFFFF',12,.6));c.restore()
    def T(s,x,y,wd,k):
        z=100*wd/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.2));c.drawString(s,x,y,f,pt(k))
    T('TOO CREEPY',34,136,500,'FFFFFF');T('TO VISIT?',34,276,420,YE)
    land.logo(c,1146,92,.36);sf.makeImageSnapshot().save('t.png',skia.kPNG)
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=93);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
