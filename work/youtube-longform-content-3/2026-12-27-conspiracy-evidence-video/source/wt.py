from w import *
A=[lambda c,t:yos(c,t),lambda c,t:slot(c,t),lambda c,t:slot(c,t,1.),lambda c,t:(bend(c,t),ocot(c,300,950,1,t)),lambda c,t:(bend(c,t,1.),stormc(c,t,1.),rainf(c,t)),lambda c,t:josh(c,t),lambda c,t:rain_(c,t,0.),lambda c,t:rain_(c,t,.8,.5),lambda c,t:(olym(c,t),river(c,t)),lambda c,t:seven(c,t),lambda c,t:seven(c,t,1.),lambda c,t:(dena(c,t),ridge(c)),lambda c,t:(antar(c,t,0,1),hooded(c,'h',t,700,930,1.4),sled(c,400,950,1)),lambda c,t:(antar(c,t,1),hut(c,900,860,1,t,1.)),lambda c,t:(ele(c,t),upboat(c,700,960,1.),boat(c,1500,840,.6,t)),
lambda c,t:(yos(c,t),heli(c,900,300,1.2,t,rope=260,load=rider),dot_man(c,300,950,1.5,t=t,wave=1),dot_man(c,500,950,1.5)),lambda c,t:(dots(c,'DDE8F0','CFDDE8',t),topo(c,560,540,900,700),clock(c,1250,340,150,4.6),report(c,1600,560,.9,3,gap=(3,5)),days(c,[('FRI',1,'9BE08A','x'),('SAT',-1,YE,'')],900,3,x0=1100)),lambda c,t:(ele(c,t),ship(c,500,840,1,t),bundled(c,1100,950,1.2,t))]
sf=skia.Surface(1920,1080);S=skia.Surface(5*380,4*214);o=S.getCanvas()
for i,f in enumerate(A):
    c=sf.getCanvas();c.resetMatrix();c.save();f(c,1.7);c.restore();o.drawImageRect(sf.makeImageSnapshot(),skia.Rect.MakeXYWH(i%5*380,i//5*214,378,212),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
S.makeImageSnapshot().save('wt.jpg',skia.kJPEG,92)
