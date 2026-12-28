"""contact sheets: every scene at three moments"""
import run,skia,sys,traceback
from land import font,pt
q=int(sys.argv[1]);ks=[k for k in range(len(run.SHOTS)) if k not in run.CARDS or q<0];n=12;ks=ks[q*n:(q+1)*n] if len(sys.argv)<3 else [run.NAME.index(x) for x in sys.argv[2].split(',')]
sf=skia.Surface(1920,1080);S=skia.Surface(4*480*1+0,((len(ks)+0)*3+3)//4*270+0);o=S.getCanvas()
for i,k in enumerate(ks):
    D=run.T0[k+1]-run.T0[k]
    for j,u in enumerate((.3,.62,.95)):
        m=i*3+j;c=sf.getCanvas()
        try:run.frame(int((run.T0[k]+D*u)*24),c)
        except Exception:
            traceback.print_exc() if j==0 else 0;c.restoreToCount(1);c.clear(0xffff0000)
        o.drawImageRect(sf.makeImageSnapshot(),skia.Rect.MakeXYWH(m%4*480+2,m//4*270+2,476,266),skia.SamplingOptions(skia.CubicResampler.Mitchell()));o.drawString(f'{run.NAME[k]} {D:.1f}s',m%4*480+6,m//4*270+264,font(20),pt('FF0000'))
S.makeImageSnapshot().save(f'cs{q}.jpg',skia.kJPEG,88)
