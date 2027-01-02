from pat import *
import sys
def sheet_(f,F):
    S=skia.Surface(1920,1080*((len(F)+3)//4)//4*1);n=len(F);S=skia.Surface(1920,((n+3)//4)*270);o=S.getCanvas();sf=skia.Surface(1920,1080)
    for i,g in enumerate(F):
        c=sf.getCanvas();c.save();c.drawPaint(pt('E8D9B0'))
        try:g(c)
        except Exception:import traceback;traceback.print_exc()
        c.restoreToCount(1);o.drawImageRect(sf.makeImageSnapshot(),skia.Rect.MakeXYWH(i%4*480,i//4*270,478,268),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    S.makeImageSnapshot().save(f,skia.kJPEG,90)
if __name__=='__main__':
    X=300.
    sheet_('tp1.jpg',[lambda c:dino(c,960,980,1.4,1.,X,.0),lambda c:dino(c,960,980,1.4,1.,X+60,1.),lambda c:dino(c,960,980,1.4,2.,X,1.,1.),lambda c:dino(c,960,980,1.4,1.,X,.6,sil=NV),
     lambda c:dino(c,900,980,1.5,1.,X,0,cut=1,mid=crew(1.,X),legs=False),lambda c:(cup(c,600,540,1.6),cup(c,1300,540,1.6,ad=1.)),lambda c:stache(c,960,540,1.5),lambda c:(shelfp(c,500,400,1.6),vestp(c,900,500,1.3),beltp(c,1300,500,1.2),bagp(c,1650,500,1.2)),
     lambda c:(yard(c,1.),hen(c,500,980,1.7,1.),hen(c,1300,980,1.7,1.,vest=1.,belt=1.,bag=1.,walk_=40)),lambda c:(cam_(c,1.7,960,700),lanes(c,1.,300.)),lambda c:lanes(c,1.,250.,flat_=True),lambda c:(fing(c,500,300,1.,0.),fing(c,500,750,1.,.9)),
     lambda c:(ears(c,500,600,3.),ears(c,1200,600,3.,1.)),lambda c:(stand(c,700,950,1.3,1.),fay(c,730,560,1.6,1.,0,1.),fay(c,1400,600,2.,1.03,1)),lambda c:(deck(c,1.,6),horse(c,500,900,1.2,100,1.),horse(c,1400,900,1.2,200,1.,eat=1.,sweat=1.)),lambda c:(deck(c,1.),tread(c,960,900,1.1,12,100.,1.,lambda c:horse(c,0,0,.72,100.,1.),1.)),
     lambda c:(stormsea(c,1.),waves(c,1.,700,'2E4A66'),liner(c,960,760,1.1,1.,5),waves(c,1.,820,'35587A')),lambda c:(lake(c,1.),wader(c,'w',.4,600,930,1.3),wader(c,'w',1.6,1350,930,1.3)),lambda c:(ski(c,500,400,1.4),ski(c,1300,400,1.4,1.),tailp(c,900,650,1.,-1.),tailp(c,1500,650,1.,1.)),lambda c:(park(c,1.),bigtree(c),swing(c,900,280,430,.0),swing(c,1300,280,430,.35,1.,SP[1],1.,1.))])
