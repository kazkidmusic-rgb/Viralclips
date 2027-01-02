"""Thumbnail JUST A PROP?: a film camera and its operator in front, a clapperboard with the question, and far away only a dark gap with a vague shape."""
import skia,land
from h14 import *
def main():
    sf=skia.Surface(1280,720);c=sf.getCanvas();c.save();c.scale(.6667,.6667)
    c.save();c.translate(1230,560);c.scale(1.55,1.55);c.translate(-960,-500);funhouse(c,2.,.9);figure(c,1040,330,.56);c.restore()
    c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(1330,480),1250,[skia.Color(10,14,40,0),skia.Color(10,14,40,60),skia.Color(8,11,32,225)],[0,.35,1.])))
    c.drawPath(poly([(1500,300),(1180,310),(1180,820),(1500,980)]),skia.Paint(AntiAlias=True,Color=col('FFF1C0',.0)))
    pp(c,'th',2.,1770,1500,2.75,CREW[0],-1,shade=False,awe=.9,curious=.5,arm=((40,-30),),lean=-.02)
    G(c,1405,1690,2.6);c.scale(-1,1);[c.drawPath(tube([(0,-270),(q,0)],[7,5],4),pt('8A6A4A')) for q in(-92,96,14)];rr(c,-26,-286,52,22,5,pt('3A3E52'));fill(c,rectp(-86,-372,150,88),'4A5178',8,.25);rect(c,64,-352,44,44,'23283E');c.drawCircle(108,-330,26,pt('23283E'));c.drawPath(ell(113,-330,10,20),pt('7FB4D0'));[(c.drawCircle(q,-404,40,pt('343B5C')),c.drawCircle(q,-404,13,pt('A9B4D0'))) for q in(-52,24)];c.drawCircle(-70,-356,8,pt('FF5B4D'));c.restore()
    # the clapperboard carries the question
    G(c,470,610,1.,-5);rr(c,-392,-232,800,620,26,pt('060818',.6));rr(c,-410,-250,800,620,26,pt('1B2350'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-410,-250,800,620),26,26),ln('F4F6FF',12))
    c.save();c.translate(-404,-262);c.rotate(-9);rr(c,0,-120,806,118,16,pt('F4F6FF'));c.save();c.clipRect(skia.Rect.MakeXYWH(4,-116,798,110));[c.drawPath(poly([(q,-122),(q+80,-122),(q+20,4),(q-60,4)]),pt('1B2350')) for q in range(20,860,160)];c.restore();c.drawCircle(26,-20,16,pt('FFCD40'));c.restore()
    def T(s,y,w,k):z=100*w/font(100).measureText(s);text(c,s,-10,y,z,k);print(s,round(z*.667))
    T('JUST A',60,610,'FFFFFF');T('PROP?',330,640,YE);c.restore();c.restore()
    land.logo(c,1150,92,.34);sf.makeImageSnapshot().save('t.png',skia.kPNG)
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('tsee.jpg')
