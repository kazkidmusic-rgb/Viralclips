from land import *
sf=skia.Surface(W,H);c=sf.getCanvas();t=2.
bisti(c,(300,0),t);g=lambda x:900.
hoodoo(c,1300,930,520,300,3);hoodoo(c,1650,930,330,190,5,.5);hoodoo(c,900,930,430,240,8,1,glow=1);ground(c,(0,0),g)
m=Man(300,walk(0,500,0,3),g,1.).run(2);draw(c,m.F[30],m);dust(c,m,30/24,2,g);label(c,'SANDSTONE',500,300,1,84,tail=(120,150));bug(c);logo(c,500,620,1.0)
sf.makeImageSnapshot().save('t.jpg',skia.kJPEG,92);im=sf.makeImageSnapshot();c.drawPaint(pt(YE));pageturn(c,im,.35);sf.makeImageSnapshot().save('t2.jpg',skia.kJPEG,92)
