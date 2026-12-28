import sys
sys.argv=['x']
from w import *
sf=skia.Surface(1920,1080);c=sf.getCanvas();c.drawPaint(pt('88AACC'))
man_(c,'a',1.,300,1000,1.,HK);dot_man(c,600,1000,1.);heli(c,1000,300,.5,1.,rope=200,load=rider);boat(c,900,980,1.,1.);hooded(c,'b',1.,1300,1000,1.);sled(c,1600,1000,1.)
for y in range(0,1080,100):c.drawLine(0,y,1920,y,ln('FF0000',1));c.drawString(str(y),5,y+20,font(20),pt('FF0000'))
sf.makeImageSnapshot().save('sc.png')
