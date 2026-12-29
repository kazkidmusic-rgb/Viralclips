"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch)"""
from base import v,wd as w,ve
import runpy
L=[]
def q(T,n,g=.5,p=0.,k=0):L.append((T,n,g,p,k))
def steps(a,b,g=.11,p0=-.4,p1=.2,d=.5):
    n=max(1,int((b-a)/d))
    for i in range(n):q(a+i*d,'thud',g,p0+(p1-p0)*i/max(1,n-1),5)
q(v(0)+.3,'shutter',.25,.2);q(w(1,'and the filming'),'down',.2);q(v(3)-.1,'tock',.25);q(w(3,'tiny marks'),'glint',.2)
q(v(4)+.6,'brush',.25,.1);q(w(4,'noticed small'),'tick',.4,.3);[q(v(5)+.6+.45*i,'tock',.25,-.2+.1*i,i) for i in range(3)];steps(v(1)+.2,v(1)+2.2,.10,.6,.1);steps(v(33) if 0 else v(32)-.1,v(32)+2.,.10,.8,.3);steps(v(6),v(6)+1.7);q(v(7)+.6,'scratch',.3,-.3);q(w(9,'and new'),'swish',.25,.4);q(w(10,'and found'),'glint',.2)
q(v(12)+.3,'chirp',.10,-.5,-8);q(w(14,'the lights') if 0 else v(14),'gust',.25);q(v(17)+.4,'tick',.35,.2)
q(v(22)+1.2,'swell',.2);q(v(22)+1.6,'gust',.25,.4);q(v(24)+.3,'tick',.3);q(v(25),'rumble',.3);q(v(26)+.3,'rumble',.4);q(v(26)+1.2,'rustle',.2);q(v(28)-.1,'rustle',.3)
q(v(29)+1.5,'down',.18);q(v(30)+1.4,'flame',.18,-.3);[q(v(30)+2.+.7*i,'brush',.18,.4) for i in range(3)];q(v(31)+.4,'chirp',.12,.3,-10);q(v(34),'knock',.2,0,-6)
q(v(40)+.4,'rustle',.3,.3);[q(v(41)+.5+1.*i,'bubbles',.12,.1,-8) for i in range(3)];[q(v(42)+.2+.3*i,'thud',.16,-.4+.13*i,4) for i in range(8)];q(w(45,'and a joke'),'nope',.2);q(v(46)+.5,'tick',.25);q(v(47),'glint',.2)
q(v(48)+.7,'knock',.25,.2,4);[q(v(49)+.6+.5*i,'plip',.22,-.4+.2*i,-3+i) for i in range(6)];q(w(50,'was red'),'swell',.2);q(v(51)+.6,'swish',.2);q(v(52)+.6,'tick',.3);[q(v(54)+.1+.55*i,'pop',.25,.2,i) for i in range(3)]
q(v(58)+.4,'gust',.2,.4);q(w(61,'a figure'),'swell',.22,.4);steps(v(62)+.3,v(62)+1.4,.10,-.6,-.4);q(v(62)+1.6,'whoosh_long',.2);q(v(65)+.6,'gust',.22,.2);q(w(67,'or that'),'gust',.4,.3);q(w(67,'or that')+.6,'rustle',.35,.3)
q(v(68)+.3,'gust',.3);q(w(68,'got stuck'),'ice',.4);steps(v(69)+.1,v(69)+2.0,.09);[q(v(69)+.7+.5*i,'knock',.25,.1,-3) for i in range(5)];q(v(70),'gust',.5);q(v(70)+1.5,'gust',.45,.3);q(v(71),'gust',.25);q(w(71,'was gone'),'down',.25);q(w(72,'but then'),'swish',.2);q(v(74)+.3,'knock',.2,.3,-5);q(w(74,'and took'),'brush',.25,.2);q(w(74,'and took')+2.6,'thud',.35,.1);steps(w(74,'and took')+2.9,w(74,'and took')+4.2,.09);q(v(75),'gust',.3);[q(v(75)+.4+.32*i,'tick',.2,-.4) for i in range(10)];q(w(76,'opened'),'brush',.35,-.1,-5);q(w(76,'and saw'),'rustle',.25,.3);q(v(78),'gust',.3)
q(v(80)+.3,'puff',.2,-.4);steps(w(80,'and he went')-.6,w(80,'and he went')+1.4,.10,-.2,.1);steps(v(82)-.1,v(82)+1.5,.10,-.5,-.1);steps(w(98,'and people'),w(98,'and people')+1.8,.09,-.8,-.4);steps(v(99)-.1,v(99)+1.8,.09,-.6,-.1);steps(v(100)+.1,v(100)+4.4,.07,.8,.5);q(w(80,'and he went')+1.7,'puff',.35,-.3,-3);q(w(81,'his sister')-.2,'rustle',.3,.3);q(v(82),'knock',.18,-.5,-6);q(v(86),'gust',.3)
q(v(90),'swell',.18);q(w(92,'a piece'),'tock',.18,-.4,-4);q(v(95)+.05,'rustle',.35,-.3);q(v(96)-.9,'rustle',.35,.3);q(v(96),'ok',.25);[q(w(97,'Elmer')-.1+.18*i,'scratch',.18,-.2+.06*i) for i in range(6)];[q(w(98,'and people')-.1+a,'tick',.4,.1,5) for a in(1.15,3.45)];q(w(99,'but they'),'swish',.25,.3);[q(v(100)+.3+.85*i,'flap' if 0 else 'rustle',.28,-.3+.15*i) for i in range(5)];q(v(101)+.3,'chirp',.12,.5);q(v(101)+3.,'chirp',.10,-.4,1)
[q(v(103)-.05+.09*i,'tock',.15,-.4+.2*(i%5),i%5) for i in range(10)]
WIND=[('ridge9',.4),('flood9',.5),('moves9',.4),('made9',.4),('nobody4',.5),('stuck3',.8),('hut3a',.7),('storm3',1.3),('gone3',.7),('hunt3',.7),('aboard3',.6),('years3',.8),('gate2',.6),('bury1',.35),('hens7',.3)]
RAIN=[('pits',.5),('rain5',.9),('alga5',.35)]
WATER=[('flood9',.6)]
def cues(T0):return L+END
import ending
_e=ending.start(ve(105)+.9+.2+ending.JOIN)
END=[(_e+.05,'whoosh',.5,0.,0),(_e+.35,'stamp',.4,0.,0),(_e+ending.JOIN+.3,'pop',.5,0.,0),(_e+ending.JOIN+.8,'swish',.3,-.4,0),(_e+ending.JOIN+1.,'swish',.3,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
