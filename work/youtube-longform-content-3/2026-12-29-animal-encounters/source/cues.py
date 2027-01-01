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
q(v(1)+.3,'knock',.18,.2,3);q(v(2)+.4,'scratch',.16,.1);q(v(4)+.6,'swish',.25,.2)
q(v(5)+.4,'rumble',.16);q(v(6)+.5,'brush',.2,-.2);q(v(7)+.6,'rustle',.2,.1);q(w(8,'left over'),'thud',.2,.3);[q(w(9,'because a')+.2+.32*i,'chip',.22,-.1,i%3) for i in range(6)]
q(v(10)+.4,'gust',.2);q(w(10,'that opened')-.1,'thud',.45,0,-3);q(w(10,'that opened')+.35,'knock',.3,.1);[q(w(11,'and then, again')+1.1+1.5*i,'thud',.28,.2) for i in range(3)];q(v(12),'rumble',.45);q(v(12)+2.,'rumble',.35,.2);q(w(13,'with only one'),'tick',.3);q(v(14)+.5,'trickle',.3);q(v(14)+1.8,'plip',.3,.2)
q(v(15)+.5,'bubbles',.28,-.1);q(w(15,'after somebody'),'plop',.22,-.5);q(w(16,"he wasn't"),'down',.2);q(v(17)+.8,'tick',.3,.3);[q(v(18)+.3+.4*i,'drip',.25,-.3+.12*i,i%3) for i in range(5)];q(v(19)+.3,'tick',.25);q(v(20)+1.5,'bubbles',.2,.2);q(v(20)+3.,'trickle',.2,.3);q(v(22)+.6,'bubbles',.25,-.1)
q(v(24)+.3,'brush',.2);q(v(26)+.6,'gust',.25);[q(w(26,"and he'd")+.4+.6*i,'sand',.2) for i in range(3)];q(v(27)+.3,'glint',.15);q(v(28)+1.3,'tick',.18,-.2);q(w(29,'and a ride'),'rumble',.3);q(v(30)+.7,'plip',.2);q(w(30,'and kept'),'ice',.3);q(w(31,'but the sea'),'splash',.32);q(v(32)+.5,'knock',.3,.1,-4);q(w(33,'went down'),'swipe',.3,.1);q(w(33,'and dived')+.25,'splash',.55,.4);[q(v(34)+.5+1.2*i,'beep',.14,.1) for i in range(3)];q(w(34,'and then')+.2,'down',.22)
q(v(36)+.4,'rustle',.25,-.3);q(v(36)+3.,'chirp',.12,.5);q(v(37)+.5,'tick',.18);q(v(38)+.8,'rustle',.35,.1);q(v(39)+1.,'brush',.14,.1);q(v(40)+.8,'rustle',.25);q(v(41)+.4,'tick',.25);[q(w(43,a),'ok',.18,0,i*2) for i,a in enumerate(('a wild','a wound','a plant'))]
q(v(44)+.6,'puff',.35,.1);q(v(44)+3.6,'puff',.3,.2);q(v(46)+1.,'brush',.18);q(v(47)+.8,'puff',.26);q(v(48)+.4,'rumble',.22);[q(v(48)+.6+1.*i,'ding',.10,-.3+.2*i,-8) for i in range(3)];q(v(49)+.4,'splash',.3,.3);q(v(50)+2.,'trickle',.3);q(v(52)+.4,'puff',.3);q(v(53)+.5,'puff',.26,.2)
[q(v(54)+.4+.5*i,'thud',.13,-.4+.1*i,5) for i in range(8)];[q(v(55)+1.2+.5*i,'tock',.12,.2,4) for i in range(5)];q(v(56)+1.2,'stamp',.25);q(w(57,'and that was'),'chime',.2);[q(v(58)+.7+.8*i,'ding',.16,0,2*i) for i in range(3)];q(v(59)+.8,'swish',.2);q(w(60,'became a'),'fanfare',.16);q(w(61,"so there's"),'nope',.16)
q(v(62)+.6,'swish',.18);q(v(62)+2.,'flap',.3,.2);q(v(63)+3.,'tick',.25);q(w(63,'and let them'),'flap',.35,.3);[q(v(64)+.4+.55*i,'thud',.10,-.4+.1*i,4) for i in range(6)];q(v(65)+.2,'flap',.25,.2);q(v(66)+.4,'flap',.25,.4);q(w(68,'the scolding'),'tick',.2)
q(v(70)+.6,'knock',.2,-.2,-4);q(v(71)+.4,'splash',.28,.2);q(v(72)+.5,'swell',.16);q(v(73)+.4,'tick',.18);q(v(74)+.3,'glint',.16);q(v(76)+.3,'rustle',.2);q(v(77)+.5,'brush',.14);q(v(78)+.8,'splash',.22,.2);q(v(80)+.3,'rustle',.14)
q(v(81)+.6,'ice',.18);q(v(82)+.5,'splash',.3);q(v(82)+1.,'bubbles',.3);q(v(83)+.4,'swell',.2);q(v(84)+.4,'bubbles',.24);q(v(85)+.3,'plip',.18);q(v(87)+.4,'shutter',.2);q(v(88)+.3,'bubbles',.2,.2)
q(v(91)+.4,'tick',.18);q(v(93)+.2,'swish',.18);q(v(94)+1.,'knock',.35,-.2,-2);q(v(94)+2.,'knock',.35,.1,-2);[q(w(95,'it started')+.2+.6*i,'scratch',.2,.1) for i in range(4)];[q(v(96)+.5+.7*i,'scratch',.18,.05*i) for i in range(5)];q(v(96)+1.,'gust',.25);[q(v(97)+1.4+.8*i,'scratch',.15) for i in range(3)];q(v(98)+.4,'scratch',.18);q(v(99)+1.,'gust',.25);q(w(99,'where a trap'),'glint',.18);q(v(100)+.25,'knock',.35,.1);q(v(101)+.9,'rustle',.3,.2);q(v(102)+1.,'gust',.2)
[q(v(103)-.05+.09*i,'tock',.15,-.4+.2*(i%5),i%5) for i in range(10)]
WIND=[('up0',.35),('higher0',.45),('noroad10',.3),('box10',.4),('flight10',.7),('sick8',.6),('idea8',.4),('rough8',.9),('unk8',.5),('visit3',.5),('coast3',.35),('ant2',.6),('roof1',.4),('up23',.6),('down17',.6),('again1',.7),('roof99',.6),('top1',.45)]
RAIN=[]
WATER=[('move10',.4),('colony10',.45),('inky9',.25),('second9',.25),('beach8',.7),('well8',.7),('sick8',.7),('crew8',.5),('rough8',.9),('slide8a',.7),('down8',.7),('unk8',.8),('bay6a',.4),('fresh6',.6),('spray6',.8),('better6',.6),('ocean6',.6),('visit3',.7),('beluga3',.7),('wear3',.7),('coast3',.5),('enter2',.5),('back2',.35),('alive2',.35),('guess2',.35)]
def cues(T0):return L+END
import ending
_e=ending.start(ve(105)+.9+.2+ending.JOIN)
END=[(_e+.05,'whoosh',.5,0.,0),(_e+.35,'stamp',.4,0.,0),(_e+ending.JOIN+.3,'pop',.5,0.,0),(_e+ending.JOIN+.8,'swish',.3,-.4,0),(_e+ending.JOIN+1.,'swish',.3,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
