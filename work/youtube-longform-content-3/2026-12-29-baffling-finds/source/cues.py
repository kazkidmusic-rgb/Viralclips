"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch)"""
from base import v,wd as w,ve
import runpy
L=[]
def q(T,n,g=.5,p=0.,k=0):L.append((T,n,g,p,k))
def steps(a,b,g=.11,p0=-.4,p1=.2,d=.5):
    n=max(1,int((b-a)/d))
    for i in range(n):q(a+i*d,'thud',g,p0+(p1-p0)*i/max(1,n-1),5)
A=lambda n:_T[n]
import run as _r
_T=dict(zip(_r.NAME,_r.T0))
q(v(0)+.4,'bubbles',.2,-.2);q(v(1)+.3,'glint',.2);q(w(1,'and nobody'),'swish',.16);[q(v(2)+.4+.75*i,'tick',.2,-.3+.2*i) for i in range(4)];q(v(4)+.4,'splash',.28,.1);q(v(4)+2.4,'splash',.2)
q(v(5)+4.4,'rustle',.14);q(v(6)+.3,'sand',.2);[q(v(7)+.3+1.75*i,'rustle',.2,-.2) for i in range(4)];q(v(8)+.5,'splash',.32,.1);q(w(8,'but nobody'),'swell',.16);q(v(10)+.4,'gust',.4);q(v(10)+1.4,'rumble',.35);q(w(10,'and a cave'),'drip',.25,.2);q(w(10,'and a cave')+1.2,'drip',.2,-.2,2);q(w(11,'and there')+.3,'drip',.2);q(w(11,'and there')+1.,'knock',.14,.2,-3);q(v(12)+.5,'down',.14);q(w(14,'for more'),'glint',.15)
q(v(16)+.4,'brush',.3);q(v(17)+.9,'tick',.18);q(v(18)+1.,'plop',.16);q(v(19)+.3,'rustle',.18);q(w(19,'and an old'),'rustle',.2,.3);q(w(20,'where a')+1.9,'chip',.25,.1);q(w(20,'where a')+2.7,'chip',.25,.1);q(v(21)+.9,'tick',.16);q(v(22)+.8,'swish',.14);q(w(23,'waiting')+.6,'brush',.25)
q(w(24,'a fireball')+.1,'swell',.25);q(w(24,'a fireball')+.5,'whoosh',.16,.2);q(w(25,'a family')+1.,'chirp',.1,.5);[q(v(26)+1.8+2.3*i,'tock',.18,.3) for i in range(3)];q(v(27)+.3,'glint',.15);q(w(28,'to be sure'),'tick',.14);[q(v(29)+.35+.18*i,'drip',.16,-.3+.12*i,i%3) for i in range(6)];q(v(30)+.4,'brush',.14);q(v(31)+.5,'plip',.25);q(w(31,'but it'),'tick',.14)
q(w(32,'when he')+.6,'rustle',.2,.2);q(w(33,'and inside')+.1,'pop',.2);q(w(33,'and inside')+.6,'rustle',.25,.2);[q(v(34)+.4+.7*i,'flap',.16) for i in range(6)];[q(v(35)+.6+.33*i,'tick',.10,-.3+.07*i) for i in range(9)];q(v(37)+.1,'down',.15);q(v(38)+2.2,'brush',.14,.2);q(v(39)+.5,'swell',.14)
[q(v(41)+.3+.42*i,'tock',.11,-.5+.07*i,-3+i%2) for i in range(11)];q(v(42)+.6,'swish',.14);q(v(44)+.2,'rustle',.24,-.2);q(v(44)+.7,'rustle',.24,.2);q(v(46)+.6,'splash',.2);[q(w(47,'with samples')+.1+.3*i,'plip',.18,.1+.1*i,i) for i in range(3)];q(w(48,'pointed'),'swish',.16);q(v(49)+.5,'swell',.14)
q(v(51)+.3,'glint',.12);[q(v(52)+1.1+.9*i,'brush',.14,-.1) for i in range(4)];q(w(53,'she could'),'scratch',.16);q(v(54)+.5,'swell',.12);[q(w(54,'and with')+.3+.5*i,'tick',.10,-.3+.1*i) for i in range(6)];q(v(55)+.5,'glint',.2);q(v(57)+.8,'swish',.16);q(w(58,'had only'),'glint',.14);q(w(59,'and the second'),'swish',.2,.3);q(w(60,'and nobody'),'down',.12)
q(w(61,'when they')+.6,'chirp',.1,.4);[q(w(62,'and it was')+.9+.22*i,'ding',.13,-.3+.1*i,i%4) for i in range(6)];[q(w(63,'there were')-.05+.15*i,'tock',.16,-.2+.08*i,-2) for i in range(2,8)];[q(v(64)+.5+.17*i,'tick',.10,-.3+.05*i) for i in range(12)];q(w(65,'at more than'),'ding',.18);q(v(66)+.3,'swell',.14);q(v(67)+1.,'sand',.2);q(v(67)+2.2,'sand',.18)
q(w(68,'something')+.1,'whoosh',.3);q(w(68,'and went')+.27,'thud',.55,0,-3);q(w(68,'and went')+.5,'chip',.3,.1);q(w(69,'about ten'),'tick',.18);q(w(69,'and it weighed'),'thud',.25);q(w(70,'let go')+.2,'plop',.14);q(v(71)+.4,'rumble',.2);[q(w(72,'its '+a),'ok',.16,0,2*i) for i,a in enumerate(('size','shape','metal'))];q(v(73)+.6,'tick',.18);q(v(74)+.5,'swish',.14);q(w(74,'and then')+1.3,'thud',.3)
q(w(75,'found an')+.4,'rustle',.18,.2);q(v(76)+.6,'drip',.22,.2);q(v(77)+.6,'swish',.12);[q(v(79)+.2+.35*i,'tock',.18,.1+.1*i,i) for i in range(3)];q(w(79,'a tip')-.2,'knock',.14,-.2);[q(w(80,a),'ok',.16,.1,2*i) for i,a in enumerate(('checked','found no danger','no criminal','closed the'))];q(v(81)+.3,'swell',.12);q(w(82,"they'd just"),'down',.14)
q(v(83)+.4,'bubbles',.2);q(w(84,'had a robot'),'splash',.24);q(w(84,'had a robot')+.6,'bubbles',.28);q(v(85)+.4,'glint',.15);[q(w(86,a),'plip',.2,-.3+.3*i,i*2) for i,a in enumerate(('egg case','a sponge','a coral'))];q(v(87)+1.2,'bubbles',.24);q(w(87,'it only'),'swell',.16);q(w(88,'it was made'),'rustle',.14,.2);q(w(89,'tiny cells'),'tick',.16);q(v(90)+1.,'down',.14);q(v(91)+.4,'swell',.16);q(w(91,'Relicanthus'),'chime',.2);q(v(92)+.5,'tick',.18);q(v(93)+.7,'bubbles',.16);q(v(94)+.3,'bubbles',.2);q(v(95),'glint',.16)
[q(v(97)-.05+.09*i,'tock',.15,-.4+.2*(i%5),i%5) for i in range(10)]
WIND=[('farmer10',.35),('storm10',.9),('memory10',.35),('fire8',.25),('fly7',.55),('horse6',.45),('six6',.4),('team6',.4),('hill4',.3),('night4',.35),('woods2',.5),('police2',.45)]
RAIN=[('storm10',.5)]
WATER=[('rov0',.3),('cat0',.7),('beach10',.6),('years10',.6),('suspect10',.8),('farmer10',.35),('storm10',.8),('way10',.5),('empty10',.4),('hippo9',.35),('ocean8',.6),('fly7',.4),('horse6',.6),('six6',.5),('team6',.6),('dull6',.5),('blub6',.35),('whal6',.3),('which6',.5),('back1',.3),('ship1',.5),('guess1',.25),('pick1',.35),('base1',.3),('behind1',.35)]
def cues(T0):return L+END
import ending
_e=ending.start(ve(98)+.9+.2+ending.JOIN)
END=[(_e+.05,'whoosh',.5,0.,0),(_e+.35,'stamp',.4,0.,0),(_e+ending.JOIN+.3,'pop',.5,0.,0),(_e+ending.JOIN+.8,'swish',.3,-.4,0),(_e+ending.JOIN+1.,'swish',.3,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
