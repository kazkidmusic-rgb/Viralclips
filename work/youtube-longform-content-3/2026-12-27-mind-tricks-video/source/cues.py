"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch). Nothing sounds during a test in a way that gives the answer away."""
from base import v,wd,ve
import runpy
L=[];w=wd
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
def tick(a,b,g=.28):
    """soft clock in the time the viewer has"""
    t=a+.4
    while t<b-.3:q(t,'tock',g,0.,-2);t+=1.
q(v(0)+.3,'chime',.4);q(v(2)+.9,'whoosh',.5);tick(11.,13.2);q(13.5,'swish',.5);q(14.5,'chime',.45);q(v(6)+.5,'ok',.45);tick(v(6)+.9,v(7)+1.4,.35)
# 10
q(v(8)+.2,'swell',.35);q(v(10)+.3,'click' if 0 else 'tock',.5);q(w(10,'Colin'),'swish',.4);q(v(11)+.2,'whoosh',.4);q(w(12,'to help separate'),'swish',.5);q(v(14)+.2,'swell',.4);q(v(16)+.6,'tock',.4);q(v(17)+.2,'swish',.4);q(v(18)+.3,'tock',.4);q(w(18,'provide')-.2,'swish',.4);q(w(19,'not a')-.2,'nope',.4)
# 9
for i in(21,22):q(v(i)-.2,'plop',.45,-.4 if i==21 else .4,0 if i==21 else -4)
tick(ve(23),ve(23)+4.6);q(w(24,'Ebbinghaus')-.1,'chime',.4);q(v(25)+.1,'swish',.5);q(w(26,'same')-.1,'ok',.55);q(w(27,'put a ruler')-.2,'tock',.5)
q(v(29),'swish',.35);q(w(31,'gap'),'neon',.35);q(w(32,'spreading'),'whoosh',.4);q(w(34,'show'),'swish',.4);q(w(34,'after'),'swish',.4)
# 8
tick(ve(35),v(36)-.4);q(w(37,'organization'),'swish',.35);q(w(37,'the same patch'),'whoosh',.3);q(w(38,'cover')-.1,'whoosh',.5);q(w(39,'identical'),'ok',.55);q(w(40,'you can compare'),'swish',.45);q(w(40,'directly'),'chime',.4);q(v(41)+.1,'whoosh',.4);q(v(43)+.3,'gust',.35)
for i in range(4):q(v(45)+.5+.55*i,'scratch',.35,.1,i%2)
# 7: the flash has no sound, a sound could change what you see
q(w(49,'even when')-.1,'swish',.45);q(w(49,'even when')+.5,'ok',.45);q(w(50,'stopped'),'tock',.4);q(w(50,'changed'),'swish',.4);q(w(51,'after'),'whoosh',.4)
for i in range(5):q(v(52)+.6+.9*i,'mar',.25,.5-.1*i,i)
q(v(53),'chime',.35)
# 6: brushes, both at once and then apart
import math
def brush(a,b,ph):
    k=0
    while 1:
        t=a+(2*math.pi*k)/3.2+.2;k+=1
        if t>b:break
        q(t,'brush',.3,.35,0);q(t+ph,'brush',.26,-.45,-2)
q(w(55,'while your'),'thud',.35);brush(w(56,'were brushed')-.4,v(57)-.3,0.);brush(v(57),v(58)-.5,0.);brush(v(58),v(60)-.5,.8);q(w(57,'feeling'),'chime',.4);q(v(62)+.3,'nope',.35);q(w(63,'one hand'),'swish',.35);brush(v(65)+.1,ve(65),0.)
# 5
tick(ve(68),ve(68)+4.6);q(v(69)+.1,'chime',.35);q(w(69,'can change'),'swish',.4)
# 4: both rows get exactly the same sound
for a in(ve(76),ve(77)):q(a+.05,'swish',.45);tick(a,a+6.9);q(a+6.75,'chime',.4)
q(w(80,'slowed'),'down',.4);q(v(85),'tock',.35);q(w(87,'get in'),'thud',.4)
# 3
q(v(89)+1.75,'thud',.5);q(v(91)+1.75,'thud',.45);q(v(92)+.6,'up',.4);q(w(94,'yet')-.1,'ice',.4);q(v(96),'ok',.4);q(w(97,'neutral'),'chime',.35)
# 2 and 1: the same quiet steps in the first watch and in the replay
q(v(99)+.6,'whoosh_long',.35)
for a in(ve(100)+.1,v(103)+.1):q(a+2.6,'whoosh_long',.3)
q(ve(100)+8.7,'swish',.4);tick(ve(101),ve(101)+4.5);q(v(106)+.3,'swish',.4);q(v(107)+.4,'chime',.4)
from w import PY,PB
for a0 in(ve(110)+.1,ve(114)+.2):
    for t,i,j in PY:q(a0+t+.02,'tock',.34,0.,3);q(a0+t+.62,'thud',.22,0.,5)
    for t,i,j in PB:q(a0+t+.02,'tock',.2,0.,-3);q(a0+t+.62,'thud',.14,0.,0)
tick(ve(110)+15.2,v(111)-.4);q(w(111,'nine')-.1,'chime',.45);q(v(114),'swish',.4);q(v(116)-.05,'tock',.3)
q(v(118)+.1,'chime',.4);q(v(119)+.4,'swish',.4);q(v(120)+.5,'swish',.35)
def cues(T0):return L+END
import ending
_e=ending.start(wd(121,'Join'))
END=[(_e+.05,'whoosh',.6,0.,0),(_e+.35,'stamp',.5,0.,0),(_e+ending.JOIN+.3,'pop',.7,0.,0),(_e+ending.JOIN+.8,'swish',.4,-.4,0),(_e+ending.JOIN+1.,'swish',.4,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
