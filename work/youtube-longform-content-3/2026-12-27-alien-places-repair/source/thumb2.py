"""Thumbnail: 10 Animals With Real-Life Superpowers (pistol shrimp under a magnifying glass)"""
import skia,numpy as np
from s1 import *
import land
from branding import rays
W2,H2=1280,720
F=lambda c,q,h,s=10,k=.18,**w:fill(c,q,h,s,k,**w)
def shrimp(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);A='F2784B';B='FF9A5C';D='C9502F'
    for d in(-1,1):c.drawPath(tube(spline([(-70,-46),(-170,-120+d*22),(-290,-60+d*60),(-330,40+d*70)],40),np.linspace(5,2,40)),pt(D))
    for i in range(5):x0=-10+i*42;c.drawPath(tube(spline([(x0,44),(x0-18,84),(x0-34,120)],12),[9,7,4]*4),pt(D))
    # tail fan
    for a in(-34,-8,18):c.save();c.translate(252,58);c.rotate(a);F(c,ell(46,0,48,17),B,6);c.restore()
    # body in rings
    for i in range(6):q=(6-i-1)/5;px=60+38*q*5;py=-6+ (q**2)*56;F(c,ell(px,py,46-q*12,54-q*20),A if i%2 else B,10)
    F(c,smooth([(-96,-30),(-120,-46),(-60,-62),(20,-58),(74,-30),(80,24),(30,56),(-50,46),(-92,14)],90),A,14)
    # small claw
    c.drawPath(tube(spline([(-40,40),(-90,86),(-140,84)],20),12),pt(D));F(c,ell(-160,82,30,14),B,6)
    # the giant claw
    c.drawPath(tube(spline([(-50,30),(-110,40),(-150,8)],20),24),pt(D))
    F(c,smooth([(-140,34),(-178,58),(-262,58),(-330,30),(-352,6),(-300,2),(-262,-14),(-190,-34),(-140,-20)],120),B,16)
    c.save();c.translate(-238,-18);c.rotate(-16);F(c,smooth([(22,14),(-30,14),(-96,20),(-120,4),(-84,-22),(-20,-30),(22,-14)],90),D,10);c.restore()
    for q in((-200,22,8),(-232,34,6),(-176,2,6)):c.drawCircle(*q,pt('FFD2A6',.9))
    # eye
    c.drawCircle(-74,-54,17,pt('FFFFFF'));c.drawCircle(-80,-54,9.5,pt(NV));c.drawCircle(-84,-58,3.4,pt('FFFFFF'));c.drawPath(poly([(-96,-78),(-54,-70)],False),ln(NV,8))
    c.restore()
def burst(c,x,y,R):
    g=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),R*1.9,[skia.Color(255,250,205,255),skia.Color(255,205,64,170),skia.Color(255,205,64,0)],[0,.4,1]));c.drawCircle(x,y,R*1.9,g)
    P=[];n=14
    for i in range(n*2):a=pi*i/n+.1;r=R*(1.32 if i%4==0 else 1.02) if i%2==0 else R*.62;P.append((x+r*cos(a),y+r*sin(a)))
    c.drawPath(poly(P),pt(YE));c.drawPath(poly([(x+(q[0]-x)*.68,y+(q[1]-y)*.68) for q in P]),pt('FFFFFF'))
    c.drawCircle(x,y,R*.40,pt(CY));c.drawCircle(x-R*.12,y-R*.12,R*.12,pt('FFFFFF'))
def main():
    sf=skia.Surface(W2,H2);c=sf.getCanvas();c.drawPaint(pt(NV));rays(c,860,380,1200,30,.9)
    # explorer behind, big
    ex=skia.Image.open('brand/explorer.png');h=930;w=h*ex.width()/ex.height();c.drawImageRect(ex,skia.Rect.MakeXYWH(-30,284,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    # magnifying glass
    X,Y,R=880,412,290
    c.save();c.translate(X,Y);c.rotate(47);c.drawPath(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(R-6,-30,330,60),26,26)),pt('8A4B2A'));c.drawPath(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(R-6,-30,330,20),10,10)),pt('B0683C'));c.restore()
    c.drawCircle(X,Y,R+20,pt('0A1130'));c.drawCircle(X,Y,R+13,pt('FFFFFF'));c.save();cp=skia.Path();cp.addCircle(X,Y,R);c.clipPath(cp,True)
    for i,k in enumerate(('0E5C8C','1273A6','178BBF','1C9FD0','2BB3DC')):c.drawRect(skia.Rect.MakeXYWH(X-R,Y-R+i*R*.42,2*R,R*.44),pt(k))
    F(c,poly([(X-R,Y+190),(X-90,Y+168),(X+80,Y+196),(X+R,Y+170),(X+R,Y+R+40),(X-R,Y+R+40)]),'F3CF8E',10)
    burst(c,X-206,Y-22,86);shrimp(c,X+92,Y+44,.86)
    for q in((X+60,Y-150,12),(X+110,Y-190,7),(X-40,Y-200,9),(X+190,Y-90,10)):c.drawCircle(*q,ln('D8F6FF',4,.8))
    c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(X-R+26,Y-R+26,X+R-26,Y+R-26),200,62),ln('FFFFFF',12,.5));c.restore()
    def T(s,x,y,wd,k):
        z=100*wd/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.2));c.drawString(s,x,y,f,pt(k))
    T('IMPOSSIBLE',34,136,520,'FFFFFF');T('POWER?',34,276,372,YE)
    land.logo(c,1146,92,.36)
    sf.makeImageSnapshot().save('t.png',skia.kPNG)
if __name__=='__main__':
    main();from PIL import Image
    im=Image.open('t.png').convert('RGB');im.save('../sp/out/thumbnail-v1.jpg',quality=93);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
