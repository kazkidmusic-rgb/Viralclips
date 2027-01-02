"""exports the Top 10 Flipbook logo and the explorer with a transparent background"""
import skia,numpy as np
from s1 import *
import land
from PIL import Image
def png(f,fn,w,h):
    sf=skia.Surface(w,h);c=sf.getCanvas();c.clear(skia.ColorTRANSPARENT);fn(c);sf.makeImageSnapshot().save(f,skia.kPNG);im=Image.open(f);b=im.getbbox();im=im.crop((max(0,b[0]-40),max(0,b[1]-40),min(w,b[2]+40),min(h,b[3]+40)));im.save(f,optimize=True);print(f,im.size,b)
png('brand/logo.png',lambda c:land.logo(c,1500,1100,4.),3000,2200)
png('brand/logo-mark.png',lambda c:land.logo(c,1300,1500,5.,words=False),3000,2600)
def svg(f,words):
    st=skia.FILEWStream(f);c=skia.SVGCanvas.Make(skia.Rect.MakeWH(760,560),st,skia.SVGCanvas.kConvertTextToPaths_Flag);land.logo(c,370,280,1.,words=words);del c;st.flush()
try:svg('brand/logo.svg',True)
except Exception as e:print('svg',e)
m=Man(700,lambda t:snap(0),lambda x:2300.,3.,1,pose=lambda t:dict(arm=(50,-168),smile=1.),wind=(-60,40)).run(1.)
png('brand/explorer.png',lambda c:man.draw(c,m.F[12],m),2000,2500)
W_=Image.new('RGB',(1800,700),(90,120,90));x=20
for f in('logo','logo-mark','explorer'):
    i=Image.open(f'brand/{f}.png');i.thumbnail((560,660));W_.paste(i,(x,20),i);x+=590
W_.save('t.jpg')
