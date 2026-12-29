"""Thumbnail: A WAR OVER THIS? A large pig stands in front of the map with the two possible borders and both flags. No weapon."""
import skia,land
from b3 import *
def PIG(c,x,y,s):
    import h6;o=h6.spline;h6.spline=lambda p,*a,**k:[(-148,-126),(-148.5,-126)] if p[0][0]==-148 else o(p,*a,**k);pig(c,x,y,s,0.);h6.spline=o
    G(c,x,y,s);q=skia.Path();q.moveTo(-144,-126);q.cubicTo(-168,-124,-196,-140,-184,-160);q.cubicTo(-174,-174,-156,-160,-166,-148);q.cubicTo(-176,-138,-196,-146,-204,-154);c.drawPath(q,ln('342F35',8));c.restore()
def main():
    sf=skia.Surface(1280,720);c=sf.getCanvas();c.save();c.scale(.6667,.6667)
    c.drawPaint(pt('2F7FAE'));c.drawPath(smooth([(-40,250),(330,300),(420,560),(300,860),(380,1120),(-40,1120)],40),pt('EBD9A4'));c.drawPath(smooth([(1960,330),(1640,380),(1560,640),(1690,900),(1600,1120),(1960,1120)],40),pt('EBD9A4'))
    for i,(x,h) in enumerate(((560,'E0453A'),(1430,'1B2150'))):p=skia.Path();p.moveTo(x,300);p.cubicTo(x-60 if i==0 else x+60,520,x+10,800,x,1100);c.drawPath(p,ln('FFFFFF',20,cap=0) if 0 else ln_('FFFFFF',22,(44,30)));c.drawPath(p,ln_(h,13,(44,30)))
    c.drawPath(ell(900,985,470,120),pt('6E9E58'));c.drawPath(ell(900,972,470,116),pt('9CC27A'))
    flag(c,150,640,1.6,1.,'uk');flag(c,1640,640,1.6,1.,'us')
    PIG(c,880,985,3.0);c.restore()
    def T(s,x,y,wd_,k):
        z=100*wd_/font(100).measureText(s);f=font(z);c.drawString(s,x,y,f,ln('0A1130',z*.17));c.drawString(s,x,y,f,pt(k));print(s,round(z))
    T('A WAR OVER THIS?',44,168,960,YE);land.logo(c,1150,92,.34);sf.makeImageSnapshot().save('t.png',skia.kPNG)
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('t.png')
