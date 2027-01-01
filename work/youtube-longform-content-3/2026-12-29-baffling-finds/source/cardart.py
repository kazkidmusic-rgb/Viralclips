"""own drawings for the number cards, 1440 x 960"""
import skia
from h17 import *
import b1,b2,b3,h17
from b1 import *
from b2 import *
from b3 import *
import os;os.makedirs('own',exist_ok=True)
def art(n,fn):sf=skia.Surface(1440,960);c=sf.getCanvas();c.save();fn(c);c.restore();sf.makeImageSnapshot().save(f'own/{n}.png',skia.kPNG)
def z(c,s,x,y):c.translate(720,480);c.scale(s,s);c.translate(-x,-y)
def a10(c):z(c,1.05,960,635);coastbr(c,1.);bits(c,1.,8,6);phone(c,960,960,2.6,-7,1.)
def a9(c):c.drawPaint(pt('4A586E'));c.drawCircle(720,480,420,pt('5A6A82'));tooth(c,720,480,1.75,-5)
def a8(c):z(c,1.5,1110,775);driveway(c,1.);blackdust(c,1110,960,1.9)
def a7(c):c.drawPaint(pt('8A6A48'));[c.drawLine(-20,80+i*170,1460,70+i*170,ln('785A3C',6)) for i in range(6)];capsule(c,690,500,2.5,-14)
def a6(c):z(c,1.05,960,635);tasbeach(c,1.);mass(c,960,940,200)
def a5(c):z(c,1.25,960,560);museum(c,1.);paintw(c,960,870,2.35)
def a4(c):z(c,1.05,960,640);hillcal(c,1.);can(c,960,970,3.0,0,open_=True);[coin(c,x,y,46,0,'',0,.5) for x,y in((700,960),(1210,975),(1290,930),(640,1010))]
def a3(c):c.drawPaint(pt('D9DEE2'));c.drawCircle(720,480,430,pt('E6EAEC'));piece(c,720,480,6.2,9)
def a2(c):z(c,1.15,960,675);wood2(c,1.);hole2(c,960,930,1.9)
def a1(c):z(c,1.5,960,720);deep(c,1.);orbrock(c,960,905,1.,1.);c.drawCircle(940,690,330,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(940,690),330,[h17.col('FFF3C8',.26),h17.col('FFF3C8',0)])))
if __name__=='__main__':[art(n,globals()['a%d'%n]) for n in range(1,11)]
