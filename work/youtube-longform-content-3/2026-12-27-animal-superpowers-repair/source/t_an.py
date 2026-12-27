from an import *
sf=skia.Surface(W,H*2);c=sf.getCanvas();c.drawPaint(pt('9FCFE0'));T=.6
frog(c,230,300,1.,T);frog(c,650,300,1.,T,hop=1,rot_=.4);frog(c,1050,300,1,T,ice=1,op=0,dn=.6);jelly(c,1420,200,.9,T);jelly(c,1640,200,.9,T,ball=1);polyp(c,1800,360,1.,T)
tardi(c,240,620,1.,T,w=.2);tardi(c,640,620,1.,T,curl=1);tardi(c,900,620,1.,T,curl=.5);gecko(c,1500,620,1.,0,.3)
eel(c,swim(900,820,820,T),1.,T);eel(c,swim(1850,820,820,T),1.,T,see=1,cells=lambda i,n:max(0,1-abs(i/n-.5)*5))
beetle(c,200,1180,1.,T,w=.3);toad(c,620,1200,1.,T);toad(c,1080,1200,1.,T,mouth=1,worry=1);octo(c,1550,1240,.8,T)
godwit(c,260,1640,1.,T);godwit(c,700,1640,1,T,peck=1,w=.3,fat=1);flyer(c,1200,1520,1,T);flyer(c,1650,1520,1,T+.4)
shrimp(c,330,2050,1.1,T,op=.9);axo(c,1050,2050,1.,T,w=.3);axo(c,1600,2050,1.,T,h='F6B7C0',gl='E8587A',gold=False,grow=.4,see=1);octo(c,1850,2080,.5,T,h='7A7A52',bump=1)
sf.makeImageSnapshot().save('t_an.png')
