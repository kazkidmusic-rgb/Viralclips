from x import *
import sys
sf=skia.Surface(1920,1080);c=sf.getCanvas();Z=[]
T=[lambda:(york(c,1.),paper(c,960,560,1.,'THE SUN','LIFE ON THE MOON',9)),lambda:(moonscape(c,1.),batman_(c,900,500,1.4,1.),batman_(c,600,640,1.,2.)),lambda:(loch(c,1.),humps(c,1200,800,1.,1.),rboat(c,700,900,1.,1.)),lambda:(under(c,1.),bottle(c,400,500,1.5,1.,dots_=6),dna(c,1200,500,900,1.)),lambda:(smap(c,1.),tship(c,900,700,1.4,20),tplane(c,1000,500,1.4,-30)),lambda:(swell(c,1.,.8),freighter(c,900,740,1.,1.,5)),
lambda:(mars(c,1.),hillshade(c,500,450,700,200,16),hillshade(c,1300,450,700,40,60)),lambda:(nev(c,1.,1.),spy(c,800,300,1.4,1.)),lambda:(nev(c,1.,0.),fence(c,1.,0.)),lambda:(pit(c,1.),skull(c,900,560,1.3,.5)),lambda:(lab(c,1.),micro(c,1000,800,1.5),scope(c,1500,800,1.)),lambda:(farm(c,1.),tent(c,700,960,1.,1.)),lambda:(cut_(c,1.),giant(c,960,900,1.)),lambda:(rome(c,1.),sheet(c,960,540,1.,seal=True)),lambda:study(c,1.),lambda:(luna(c,1.),astro(c,1000,960,1.4,1.,arm=1,rock_=True)),lambda:(coast(c,1.),dish(c,900,1000,1.3),sat(c,1500,300,1.)),lambda:(coast(c,1.),marsball(c,500,500,300,1.),badge(c,'claim',9),badge(c,'ev',9,y=890),stamp(c,'MADE UP',1300,500,9))]
import numpy as np
from PIL import Image
O=Image.new('RGB',(3*800,6*450))
for i,f in enumerate(T):c.resetMatrix();c.save();f();c.restore();O.paste(Image.fromarray(sf.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]).resize((800,450),1),(i%3*800,i//3*450))
O.save('bx.jpg',quality=90)
