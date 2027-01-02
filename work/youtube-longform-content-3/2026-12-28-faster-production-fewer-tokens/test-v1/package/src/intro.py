"""TOP10FLIPBOOK opening for every YouTube video: pages flick by, the logo builds, the camera dives through the play button into the first scene.
use:  python intro.py <folder with the video's own frames 00000.jpg ...> <out folder>
4.0 s long; the video itself starts at OFF frames, underneath the dive, so nothing needs to be cut."""
import sys,os
from land import *
from s1 import spark
N_=96;OFF=78;DIVE=3.12
def stripes(c,a,b,t):
    c.drawPaint(pt(a));[c.drawPath(poly([(j*190+t*60,-20),(j*190+80+t*60,-20),(j*190-420+t*60,1100),(j*190-500+t*60,1100)]),pt(b)) for j in range(-3,16)]
SHEETS=[('FFCD40','F9BE28'),('35E0F2','22CDE2'),('FFFFFF','EAF3FA')];FL=(.18,.42,.66);FD=.32
def base(c,t):
    c.drawPaint(pt(NV))
    for w,a in((1150,.35),(860,.4),(560,.45)):c.drawPath(ell(960,540,w*(1+.015*sin(t*3)),w*.62),pt('22306E',a))
def build(c,t):
    """the logo in parts; origin = the logo's own origin"""
    for i,(an,h) in enumerate(((62,'35E0F2'),(40,'FFFFFF'),(20,'FFCD40'),(0,'FFFFFF'))):
        e=back((t-1.36-.10*i)/.42)
        if e<=0:continue
        q=smooth([(0,0),(30,-60),(150,-150),(170,-140),(168,-20),(120,24),(40,30)],60);c.save();c.translate(60,-10);c.rotate(8-an*e+(1-e)*70);c.scale(e,e);c.drawPath(q,ln(NV,16));fill(c,q,h,6,.15);c.restore()
    k=back((t-1.0)/.36)
    if k>0:
        c.save();c.translate(-10,-30);z=k*(1+.9*(1-sm((t-1.0)/.22)));c.scale(z,z);c.translate(10,30);f=font(260);pp=f.getPath(f.textToGlyphs('1')[0]);pp.offset(-118,60);ov=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-36,-128,150,190),75,75)
        c.drawPath(pp,ln(NV,34));c.drawRRect(ov,ln(NV,34));c.drawPath(pp,pt(YE));c.drawRRect(ov,pt(YE));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0,-92,78,118),39,39),pt(NV));c.restore()
    p=back((t-1.55)/.35)*(1+.22*sm((t-2.72)/.12)*(1-sm((t-2.86)/.2)))
    if p>0:c.save();c.translate(40,-33);c.scale(p,p);c.translate(-40,33);c.drawPath(TRI,pt('FFFFFF'));c.restore()
    f=font(120);x=-265.;
    for s_,yy,h,t0,x in(('TOP',36,'FFFFFF',1.62,-265.),('FLIPBOOK',150,CY,1.80,-265.)):
        L=[];
        for i,ch in enumerate(s_):L.append((ch,x+f.measureText(s_[:i]),back((t-t0-.045*i)/.26)))
        for q in(0,1):
            for ch,xx,e in L:
                if e>0:w=f.measureText(ch);c.save();c.translate(xx+w/2,yy-40+50*(1-min(1,e)));c.scale(e,e);c.drawString(ch,-w/2,40,f,ln(NV,30) if q==0 else pt(h));c.restore()
TRI=skia.Path();TRI.moveTo(24,-33)
for a_,b_ in(((24,-66),(68,-33)),((68,-33),(24,0)),((24,0),(24,-33))):TRI.arcTo(*map(float,a_),*map(float,b_),3.)
TRI.close()
def frame(c,t,scene):
    """scene(n) gives the video's own frame n as an image"""
    base(c,t);u=max(0,min(1,(t-DIVE)/(N_/24-DIVE-.02)));e=u*u*(3-2*u);S0=1.95*(1+.02*sm((t-2)/1.));S=S0*(78/S0)**(e**1.15);ax,ay=lerp(2,38.5,sm(u/.55)),lerp(5,-33,sm(u/.55));cx=960
    c.save();c.translate(cx,540);c.rotate(-7*sin(pi*e));c.scale(S,S);c.translate(-ax,-ay);build(c,t);M=c.getTotalMatrix();c.restore()
    if t<2.6:[spark(c,960+a*560,500+b*250,t-2.12-.09*i,h,seed=i,R=150) for i,(a,b,h) in enumerate(((-1,-1,YE),(1,-.9,'FF5B9A'),(1.05,.9,CY),(-1.1,.8,'FFFFFF')))]
    n=int(round(t*24))-OFF
    if n>=0:
        q=skia.Path(TRI);q.transform(M);a=sm((n+1)/6.);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);z=1+.22*(1-sm(u))
        c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-540);c.drawImage(scene(n),0,0,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(Alphaf=a));c.restore();c.restore()
    for i in range(len(SHEETS)-1,-1,-1):
        v=(t-FL[i])/FD
        if v<1:
            sf=skia.Surface(W,H);stripes(sf.getCanvas(),*SHEETS[i],t);im=sf.makeImageSnapshot()
            if v<=0:c.drawImage(im,0,0)
            else:pageturn(c,im,v)
if __name__=='__main__':
    src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True);sf=skia.Surface(W,H);sc=lambda n:skia.Image.open(f'{src}/{n:05d}.jpg')
    for n in range(N_):frame(sf.getCanvas(),n/24,sc);sf.makeImageSnapshot().save(f'{out}/{n:05d}.jpg',skia.kJPEG,95)
