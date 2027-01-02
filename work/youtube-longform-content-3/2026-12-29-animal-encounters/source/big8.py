"""enlarged stills: name:fraction,..."""
import run,skia,sys
L=sys.argv[2].split(',');sf=skia.Surface(1920,1080);S=skia.Surface(1920,(len(L)+1)//2*540);o=S.getCanvas()
for i,q in enumerate(L):
    n,u=q.split(':');k=run.NAME.index(n);D=run.T0[k+1]-run.T0[k];run.frame(int((run.T0[k]+D*float(u))*24),sf.getCanvas());o.drawImageRect(sf.makeImageSnapshot(),skia.Rect.MakeXYWH(i%2*960,i//2*540,958,538),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
S.makeImageSnapshot().save(sys.argv[1],skia.kJPEG,88)
