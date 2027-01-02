"""own drawings for the number cards, 1440 x 960"""
import skia
from h16 import *
import b1,b2,b3
from b1 import *
from b2 import *
from b3 import *
import os;os.makedirs('own',exist_ok=True)
def art(n,fn):sf=skia.Surface(1440,960);c=sf.getCanvas();c.save();fn(c);c.restore();sf.makeImageSnapshot().save(f'own/{n}.png',skia.kPNG)
def z(c,s,x,y):c.translate(720,480);c.scale(s,s);c.translate(-x,-y)
def a10(c):z(c,1.,960,760);lake10(c,1.);rect(c,-20,930,1960,300,'86A865');beaver(c,1290,1060,2.1,1.,-1,look=0) if 0 else beaver(c,960,1080,2.5,1.,1,hold=lambda c:(c.save(),c.translate(12,5),branch(c,74),c.restore()))
def a9(c):z(c,1.05,860,590);aqua(c,1.);tank9(c,860,1040,2.2,1.,inside=lambda c:octopus(c,4,-75,.86,1.))
def a8(c):z(c,.95,960,640);nzbeach(c,1.);penguin(c,960,1000,2.05,1.,-1)
def a7(c):z(c,1.15,1190,640);jungle(c,1.,2);seat7(c);orang_(c,1200,790,1.95,1.,1,hand=(48,-13))
def a6(c):z(c,1.,960,570);aerial6(c,1.);humptop(c,980,480,700,-3,1.);humptop(c,860,775,350,-3,2.)
def a5(c):z(c,.95,1000,640);castle5(c,1.);rect(c,-20,900,1960,300,'8E8478');penguin(c,1000,1050,2.0,1.,1,'king',band=1) if 0 else penguin(c,1000,1050,2.0,1.,1,'king')
def a4(c):z(c,1.1,1060,560);lawn(c,1.);bough(c,300,1980,760,34,'5E4A40');crow(c,1120,750,4.6,1.,-1,bandk='E0453A')
def a3(c):z(c,1.,960,560);sea3(c,1.);beluga(c,930,590,1.4,1.,1,harn=1.)
def a2(c):z(c,1.05,960,560);polar(c,1.);lseal(c,940,600,1.5,1.,1)
def a1(c):z(c,1.5,1180,400);niche(c,1.,1180,470,1.);racfront(c,1180,470,1.28,1.,look=.4)
if __name__=='__main__':[art(n,globals()['a%d'%n]) for n in range(1,11)]
