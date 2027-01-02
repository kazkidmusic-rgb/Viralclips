"""Thumbnail HOW DID IT GET UP HERE?: a tiny raccoon on a narrow ledge, the pale wall of a tower, the street far below."""
import skia,land
from h16 import *
def main():
    sf=skia.Surface(1280,720);c=sf.getCanvas();c.save();c.scale(.6667,.6667)
    # the street far below, seen from above: small roofs, a road, lamps
    c.drawPaint(pt('4A5680'));g=np.random.default_rng(4)
    for i in range(8):
        for j in range(14):
            x=1240+i*96+(j%2)*18;y=-40+j*84;w,h=74,60
            if abs(x+w/2-1700)<72:continue
            k=('6A74A0','7A80A8','5E6892','8A86A6')[(i*3+j)%4];rect(c,x+9,y+9,w,h,NV,.30);rect(c,x,y,w,h,k);rect(c,x+12,y+12,20,14,lt(k,.2))
    c.drawPath(poly([(1662,-20),(1738,-20),(1738,1100),(1662,1100)]),pt('363E60'));[c.drawLine(1700,-10+i*70,1700,22+i*70,ln('D8DCEE',5)) for i in range(16)]
    for x,y,k in((1680,330,'F4F0E4'),(1720,620,'C9564A'),(1680,860,'8FC4DA')):rr(c,x-13,y,26,46,8,pt(k));rect(c,x-9,y+12,18,14,'2A3150')
    [c.drawCircle(x,y,30,skia.Paint(AntiAlias=True,Color=col('FFD98A',.35))) or c.drawCircle(x,y,8,pt('FFE9B0')) for x,y in((1640,240),(1762,440),(1640,660),(1762,900))]
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,900)],[skia.Color(30,40,90,150),skia.Color(30,40,90,0)])))
    # the wall: it fills the picture, its edge leads down to the street
    wall=poly([(-20,-20),(1560,-20),(1400,1100),(-20,1100)]);c.save();c.clipPath(wall,skia.ClipOp.kIntersect,True);c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(1920,1080)],[col('F0DFC2'),col('D9B994')])))
    [c.drawLine(-20,y,1940,y,ln('C9AD8A',5)) for y in(120,300,480,660,840,1020)];[c.drawLine(x+(90 if i%2 else 0),y,x+(90 if i%2 else 0),y+180,ln('C9AD8A',5)) for i,y in enumerate((-60,120,300,480,660,840,1020)) for x in range(60,1940,360)];c.restore()
    c.drawPath(poly([(1560,-20),(1610,-20),(1432,1100),(1400,1100)]),pt('A88A6C'))
    # the ledge
    rect(c,820,850,618,22,'FFF3DC');rect(c,820,872,612,46,'E3C9A2');rect(c,820,918,606,20,'9A7C60');c.drawPath(poly([(820,938),(1424,938),(1414,985),(840,985)]),pt('9A7C60',.30));c.drawPath(ell(1120,856,150,11),pt('6A5140',.35))
    racfront(c,1110,860,4.4,1.,look=-.5)
    def T(s,y,w,k):
        z=100*w/font(100).measureText(s);p=skia.Paint(AntiAlias=True,Color=col(NV),Style=skia.Paint.kStroke_Style,StrokeWidth=26,StrokeJoin=skia.Paint.kRound_Join);f=font(z);c.drawTextBlob(skia.TextBlob.MakeFromString(s,f),80,y,p);text(c,s,80,y,z,k,al='l');print(s,round(z*.667))
    T('HOW DID IT',330,760,'FFFFFF');T('GET UP',570,560,'FFFFFF');T('HERE?',830,560,'A9E0F2')
    c.restore();land.logo(c,140,650,.30);sf.makeImageSnapshot().save('t.png',skia.kPNG)
def col(k,a=1.):return skia.Color(int(k[:2],16),int(k[2:4],16),int(k[4:],16),int(255*a))
main();from PIL import Image
im=Image.open('t.png').convert('RGB');im.save('thumbnail-v1.jpg',quality=95,subsampling=0);Z=Image.new('RGB',(1280,920),'white');Z.paste(im,(0,0));Z.paste(im.resize((320,180),1),(0,730));Z.paste(im.resize((168,94),1),(340,730));Z.save('tsee.jpg')
