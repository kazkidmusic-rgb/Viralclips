"""Thumbnail WHAT IS THIS?: a golden thing on a dark rock at the bottom of the sea, lit by a robot."""
import skia,land
from h17 import *
def main():
    sf=skia.Surface(1280,720);c=sf.getCanvas();c.save();c.scale(.6667,.6667)
    sky(c,[(i*180-20,h) for i,h in enumerate(('14407A','11386E','0E2F60','0B2550','091C40','071430'))]);hill(c,(0,0),.5,790,'12305C',26,1.3,.004);hill(c,(0,0),1.,930,'1A3A66',14,.4,.005);specks(c,(0,0),1.,80,6,.5,'BFD8EA')
    c.drawPath(poly([(1985,40),(1130,560),(1300,880)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(1985,40),1000,[col('FFF3C8',.5),col('FFF3C8',0)])))
    orbrock(c,1330,1000,1.3,1.,False);c.drawCircle(1300,672,430,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(1300,672),430,[col('FFE9B0',.5),col('FFE9B0',0)])));orb(c,1300,672,1.8,0,1.)
    def T(s,y,w,k):
        z=100*w/font(100).measureText(s);p=skia.Paint(AntiAlias=True,Color=col(NV),Style=skia.Paint.kStroke_Style,StrokeWidth=26,StrokeJoin=skia.Paint.kRound_Join);f=font(z);c.drawTextBlob(skia.TextBlob.MakeFromString(s,f),80,y,p);text(c,s,80,y,z,k,al='l');print(s,round(z*.667))
    T('WHAT IS',330,700,'FFFFFF');T('THIS?',590,520,'FFD45A')
    c.restore();land.logo(c,140,650,.30);sf.makeImageSnapshot().save('t.png',skia.kPNG)
def col(k,a=1.):return skia.Color(int(k[:2],16),int(k[2:4],16),int(k[4:],16),int(255*a))
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('tsee.jpg')
