"""three original drawings for the number cards 10, 2 and 1"""
import sys;from b3 import *;import b1
from b1 import wall
def save(n,f):
    sf=skia.Surface(1824,1160);c=sf.getCanvas();f(c);sf.makeImageSnapshot().save(f'../ph595/draw{n}.png',skia.kPNG)
def c10(c):
    sky(c,[(0,'8FC4E4'),(300,'BFE0EE'),(620,'E9F1EE')]);clouds(c,2.,9,130,h='FFFFFF',n=4,s0=150)
    peak(c,1330,760,620,520,'8E9AAE',.12,71,1.4,sk='F2F6FA');peak(c,940,760,900,300,'A3ADBE',0.,72)
    rect(c,-20,750,1900,460,'8FAE9A')
    c.drawPath(poly([(-20,1200),(-20,150),(240,170),(420,300),(520,520),(640,700),(760,860),(820,1200)]),pt('B9B5AA'));c.drawPath(poly([(240,170),(420,300),(520,520),(640,700),(760,860),(820,1200),(560,1200),(470,820),(330,520)]),pt('9E9A92'))
    c.drawPath(poly([(1840,1200),(1840,240),(1640,270),(1500,420),(1400,640),(1240,800),(1120,900),(1060,1200)]),pt('CFCBC0'));c.drawPath(poly([(1640,270),(1500,420),(1400,640),(1240,800),(1120,900),(1060,1200),(1330,1200),(1480,760),(1600,520)]),pt('AFAAA0'))
    [c.drawLine(60+i*70,240+i*20,40+i*84,1100,ln('A8A398',6)) for i in range(5)];[c.drawLine(1780-i*62,340+i*30,1800-i*60,1100,ln('BDB8AC',6)) for i in range(5)]
    c.drawPath(poly([(640,1200),(780,930),(1080,930),(1240,1200)]),pt('6F9A72'));c.drawPath(poly(spline([(930,930),(900,990),(960,1060),(900,1200)],20),False),ln('9FD0E0',22));[fir(c,x,y,s,'3E6B52') for x,y,s in((700,1090,.8),(800,1010,.55),(1060,1010,.55),(1160,1090,.8),(560,1170,1.2),(1300,1170,1.2),(1010,960,.35),(850,960,.35))]
def c2(c):
    c.translate(-48,0);antar(c,1.,0,.4);rect(c,-60,1002,2040,300,'DCE8F8');hooded(c,'cd2',1.,1130,1010,1.75,pose=P(lean=.22));hsled(c,560,1014,1.7);c.drawLine(750,962,1090,770,ln('5E4634',7));blow(c,1.,40,'FFFFFF',.7,900)
def c1(c):
    c.translate(-48,0);ele(c,1.);c.save();c.clipRect(skia.Rect.MakeLTRB(-60,-60,1980,846));boat(c,560,806,.85,1.,6,1.,-1,.4);c.restore();[c.drawPath(ell(560+q,846,w_,6),pt('9CC0BC',.85)) for q,w_ in((-150,90),(30,120),(180,70))];crowd(c,1.,22,1.35,740,1000,92,1.,11)
for n,f in((10,c10),(2,c2),(1,c1)):save(n,f)
from PIL import Image
S=Image.new('RGB',(1824,390))
for i,n in enumerate((10,2,1)):S.paste(Image.open(f'../ph595/draw{n}.png').convert('RGB').resize((608,387)),(608*i,0))
S.save('k.jpg')
