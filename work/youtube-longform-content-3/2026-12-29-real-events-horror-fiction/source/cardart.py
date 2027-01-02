"""own drawings for the number cards, 1440 x 960"""
import skia
from h14 import *
import b1,b2,b3
from b2 import *
from b3 import *
def art(n,fn):sf=skia.Surface(1440,960);c=sf.getCanvas();c.save();fn(c);c.restore();sf.makeImageSnapshot().save(f'own/{n}.png',skia.kPNG)
def z(c,s,x,y):c.translate(720,480);c.scale(s,s);c.translate(-x,-y)
def a10(c):z(c,1.05,960,640);wet54(c,1.);screen_(c,960,680,1080,520,0,4,12,9.,'B8433E')
def a9(c):z(c,.85,960,540);nightm(c,1.);[rlight(c,x,y,9) for x,y in((520,470),(800,440),(1180,452),(1420,476))];scope9(c,960,1040,1.9,-16)
def a8(c):z(c,.85,960,600);lasky(c,0,0);[beam8(c,x,820,a) for x,a in((350,-1.2),(760,-1.7),(1180,-1.42),(1560,-1.95))];skyline(c,840)
def a7(c):z(c,.85,960,600);green7(c,1.,1.)
def a6(c):z(c,.9,960,680);farm6(c,1.);kettle(c,1080,980,1.7,1.);[chunk(c,x,y,2.6,x,i) for i,(x,y) in enumerate(((420,300),(680,430),(900,240),(1320,360),(1560,260),(620,900),(1480,960)))]
def a5(c):z(c,.95,1000,700);yard5(c,2.,.8);[pot(c,x,g,s*1.5,lv=1.,wc='C2452E' if i in(1,3) else 'BFE0EC') for i,(x,g,s) in enumerate(((560,900,1.6),(850,1010,1.8),(1160,910,1.6),(1460,1010,1.8)))];rain(c,2.,.5,h='DCEBF0')
def a4(c):z(c,.85,960,600);st4(c,2.);lampd(c,860,930,.9,1.)
def a3(c):z(c,.95,940,520);icef(c,1.,470);bay(c,930,680,1240,0.,.6);pressr(c,320,1560,690,1.4)
def a2(c):z(c,1.1,860,700);house2(c,1.,.2);[chair2(c,x,1000,1.7,1) for x in(420,700,980)]
def a1(c):z(c,.86,960,560);funhouse(c,1.);tripod(c,960,1040,1.7,1)
if __name__=='__main__':[art(n,globals()['a%d'%n]) for n in range(1,11)]
