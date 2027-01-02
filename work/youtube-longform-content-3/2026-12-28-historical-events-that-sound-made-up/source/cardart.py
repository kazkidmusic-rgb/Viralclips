"""own drawings for the number cards, 1440 x 960"""
import skia
from b1 import *
import b2,b3
def art(n,fn):
    sf=skia.Surface(1440,960);c=sf.getCanvas();c.save();fn(c);c.restore();sf.makeImageSnapshot().save(f'own/{n}.png',skia.kPNG)
def z(c,s,x,y):c.translate(720,480);c.scale(s,s);c.translate(-x,-y)
def a10(c):z(c,1.15,860,740);dairy(c,0);cheese(c,900,1000,1.6);pp(c,'c10',3.,560,1000,1.6,W1,1,joy=1.,arm=((110,-90),))
def a9(c):z(c,.80,960,640);fairset(c,1.);[counter(c,x,g,s) for x,g,s in((330,880,.92),(1000,870,.9),(1640,880,.92))]
def a8(c):z(c,1.05,960,650);wheatf(c,1.);[emu(c,x,g,s,1.+x,1,1.1) for x,g,s in((560,960,1.25),(960,930,1.2),(1330,980,1.3))]
def a7(c):z(c,1.2,960,560);dots(c,'2F5E6E','386878',0);[b2.drawingp(c,x,y,2.1,r,b2.ic_(i)) for x,y,r,i in((560,560,-8,0),(1360,560,8,1),(960,560,0,3))]
def a6(c):z(c,1.,1180,560);field16(c,1.,1.,1.);snowfall(c,1.,120);[corn(c,700+i*150,900,1.2,.9) for i in range(8)]
def a5(c):c.drawPaint(pt('101A44'));stars(c,1.,130);globe(c,720,1420,900,115,-24);skylab(c,700,380,1.5,-14)
def a4(c):z(c,1.15,920,560);mus(c,0);ghost(c,920,500,2.1,1.)
def a3(c):z(c,.95,1000,560);b3.city19(c,1.,.2);rect(c,-20,900,1960,300,'8A8580')
def a2(c):z(c,1.3,800,820);garden(c,1.);[plantp(c,300+i*150,812+j*44,1.) for j in range(3) for i in range(6)];pig(c,800,960,1.5,1.)
def a1(c):z(c,.86,960,560);sky(c,[(0,'101A44'),(420,'1E2E66'),(820,'2E3E7A')]);stars(c,1.,60);aurora(c,4.,1.5,100,6);wavy(c,820,'1A2A40',18,.004,.4);[(rect(c,x-9,480,18,420,'5B4030'),rect(c,x-60,510,120,12,'5B4030')) for x in(240,720,1200,1680)];c.drawPath(poly([(x,502+46*abs(sin((x-240)/480*pi))) for x in range(-300,2200,20)],False),ln('C9D2DA',5))
for n in range(1,11):art(n,globals()['a%d'%n])
