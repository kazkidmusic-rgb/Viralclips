from h16 import *
def A(c):
    c.drawPaint(pt('BFD9C8'));raccoon(c,200,300,2.4,1.,1);racwall(c,520,190,2.4,1.,.8);racfront(c,730,300,2.6,1.);beaver(c,1050,300,1.7,1.,1,hold=lambda c:(c.save(),c.translate(12,5),branch(c),c.restore()));penguin(c,1350,300,1.,1.);penguin(c,1480,300,1.,1.,back_=True);penguin(c,1600,300,1.,1.,kind='king');swimpeng(c,1780,200,1.4,1.)
    octopus(c,250,620,2.4,1.);orang(c,650,680,1.35,1.,hand=(40,-70),wound=1.);orang(c,1000,680,1.35,1.,hand=(24,-86),cover=1.,chew=1);crow(c,1250,680,2.2,1.,caw=1.,bandk='E0453A');crowfly(c,1450,580,2.,.1);crowfly(c,1700,580,2.,.3)
    c.drawRect(skia.Rect.MakeXYWH(0,720,1920,400),pt('3E7A98'));beluga(c,320,850,.62,1.);humptop(c,850,860,460,-12,1.,sk=1.);humptop(c,870,1000,230,-12,1.4);lseal(c,1370,820,.8,1.,mouth=.6);sealface(c,1760,900,.32,1.,.8);whaleback(c,1250,1050,40,1.)
sf=skia.Surface(1920,1080);A(sf.getCanvas());sf.makeImageSnapshot().save('zoo.jpg',skia.kJPEG,92)
