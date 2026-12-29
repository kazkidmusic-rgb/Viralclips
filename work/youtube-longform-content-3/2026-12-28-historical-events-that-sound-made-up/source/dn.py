import run,skia,sys,os
from PIL import Image,ImageDraw
import numpy as np
a,b=int(sys.argv[1]),int(sys.argv[2]);sf=skia.Surface(1920,1080);L=[a+2*i for i in range((b-a)//2)]
W=7;w,h=360,202
S=Image.new('RGB',(W*w,((len(L)-1)//W+1)*h))
for i,t in enumerate(L):
    run.frame(int((t-3.25)*24),sf.getCanvas());im=Image.fromarray(sf.toarray(colorType=skia.kRGBA_8888_ColorType)[:,:,:3]).resize((w-4,h-4),1);ImageDraw.Draw(im).text((4,h-20),'%d:%02d'%(t//60,t%60),fill=(255,0,0));S.paste(im,(i%W*w,i//W*h))
S.save(sys.argv[3],quality=88)
