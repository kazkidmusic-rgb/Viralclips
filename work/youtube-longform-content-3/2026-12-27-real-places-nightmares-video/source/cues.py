"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch)"""
from base import v,wd,ve
import runpy
L=[];w=wd
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
# opening
q(v(0)+1.,'gust',.5);q(v(1)-.1,'whoosh',.5);q(w(1,'or a lake'),'swish',.5);q(v(2)+.3,'chime',.4);q(w(3,'when you know'),'chime',.5);q(w(4,'to a mountainside'),'puff',.6);q(v(5)+.2,'swish',.5)
# Alcatraz
q(v(7)+.6,'splash',.35);q(v(8)+.4,'whoosh_long',.45);q(v(9)+.1,'knock',.4)
for i in range(4):q(w(10,'and the walls')+.55*i,'knock',.5*(1-.2*i),-.3+.2*i)
q(v(12)+1.2,'stamp',.45);q(v(13)+.4,'swish',.5);q(v(14)+.4,'tock',.4);q(w(15,'someone else'),'rumble',.35);q(w(15,'when yours'),'thud',.7)
# Kennecott
q(v(16)+.2,'gust',.5);q(v(17)+.5,'swish',.4);q(w(18,'for decades'),'gust',.4)
for i in range(7):q(v(19)+.6+.28*i,'mar',.32,.0,i*2)
q(w(20,'shut down'),'down',.6);q(v(21)+.3,'rumble',.45);q(v(22)+.4,'crumble',.35);q(v(23)+.4,'knock',.5);q(w(24,'unstable'),'crumble',.6);q(v(25)+.2,'ok',.5)
# Carlsbad
q(v(26)+.4,'whoosh_long',.6);q(w(27,'descends'),'down',.5);q(w(28,'Big Room'),'swell',.6)
for i in range(5):q(v(30)+.6+1.5*i,'drip',.45,-.4+.2*i,(0,3,-2)[i%3])
q(w(31,'Whale'),'whoosh',.5);q(v(32)+.3,'neon',.5);q(w(33,'without'),'down',.6);q(w(34,'judge'),'drip',.5,.5)
# Nahuku
q(v(36)+.4,'chirp',.35,-.4);q(v(36)+2.4,'chirp',.3,.5,2);q(v(37)+.1,'whoosh_long',.45);q(v(38)+.2,'flame',.6);q(v(39)+.4,'ice',.35);q(v(40)+.4,'flame',.6);q(v(41)+.6,'crackle' if 0 else 'ice',.35);q(w(42,'lava can'),'down',.5);q(w(42,'walk through'),'ok',.4)
q(v(43)+.3,'whoosh',.4);q(v(44)+.2,'chirp',.35,-.5);q(v(45)+.2,'drip',.5,.4);q(w(46,'touching'),'nope',.5)
# Bodie
q(v(47)+.3,'gust',.6);q(w(48,'was home'),'count',.45);q(v(49)+.3,'gust',.5);q(v(50)+.4,'tock',.5);q(w(51,'arrested'),'clock',.7);q(v(52)+.4,'clock',.4);q(w(53,'long after'),'gust',.5);q(v(54)+.4,'tock',.3);q(w(55,'missing'),'gust',.45);q(v(56)+.3,'swish',.4);q(v(57)+.5,'down',.5)
# Racetrack
q(v(58)+.4,'sand',.35);q(w(58,'at the ends')-.2,'up',.4);q(w(59,'how'),'chime',.4)
q(w(60,'shallow'),'plop',.7,-.5);q(w(60,'thin floating'),'ice',.6);q(w(60,'light wind'),'gust',.6,.4)
q(w(61,'more than'),'pop',.6);q(w(62,'broke'),'crack',.7);q(w(62,'broke')+.3,'ice',.6);q(w(62,'that pushed'),'scratch',.4);q(w(62,'that pushed')+.2,'sand',.4)
q(v(63)+.2,'ok',.5);q(v(64)+.5,'sand',.35);q(w(65,'fixed')-.8,'tock',.6);q(v(66)+.35,'crumble',.5);q(v(67)+.5,'nope',.5);q(w(67,'or drive')+.7,'nope',.5,.3,2);q(v(68)+.4,'shimmer',.4)
# Fort
q(v(69)+.3,'splash',.35)
for i in range(4):q(v(70)+.5+.8*i,'tock',.4,-.3+.2*i,(0,2,-2)[i%3])
q(w(71,'never'),'down',.45);q(w(71,'and during')+.3,'thud',.6);q(w(72,'geometric'),'neon',.45);q(v(73)+.2,'whoosh_long',.45);q(w(74,'shipping'),'swish',.45);q(w(75,'even as'),'splash',.45);q(w(75,'even as')+2.,'gust',.4);q(v(76)+.8,'splash',.3)
# Mammoth
q(v(78)+.6,'whoosh_long',.4)
for i in range(5):q(w(79,'five')+.18*i,'mar',.4,-.6,8-2*i)
q(w(79,'river'),'trickle',.55)
for i in range(6):q(v(80)+.5+.9*i,'drip',.45,-.2+.1*i,(0,2,-2)[i%3])
q(v(81)+.4,'trickle',.6);q(v(82)+.5,'whoosh_long',.45);q(w(83,'hides'),'whoosh',.4)
for i in range(3):q(w(83,'the sound')+1.3*i,'drip',.8*(1-.2*i),.4)
q(w(84,'much larger')-.3,'swell',.6);q(v(85)+.2,'clock',.5);q(v(85)+1.3,'clock',.4);q(v(85)+2.5,'trickle',.4);q(w(86,'beneath')-.2,'neon',.5)
# Norris
q(v(87)+1.2,'bubbles',.7,.3);q(v(87)+3.,'glug',.5,.3);q(v(88)+.8,'bubbles',.45);q(w(89,'break'),'crumble',.6);q(w(89,'break')+1.6,'glug',.6);q(w(90,'whose'),'whoosh_long',.8);q(w(90,'whose')+.6,'splash',.8);q(w(90,'unpredictable'),'puff',.5)
q(v(91)+.3,'clock',.5);q(v(91)+1.5,'clock',.5);q(v(92)+.4,'glug',.55,-.5);q(v(93)+1.6,'whoosh',.7,.4);q(v(93)+1.8,'splash',.6,.4);q(v(93)+5.8,'splash',.45,.4)
for i in range(5):q(v(94)+.35+.28*i,'plip',.5,-.4+.2*i,0)
for i,b in enumerate((.9,1.2,2.9,4.9)):q(v(95)+.35+.28*b,'plip',.5,-.4+.2*b,(3,-2,5,0)[i])
q(v(97)+.4,'ok',.4);q(w(98,'how much'),'whoosh_long',.5);q(w(98,'how much')+1.6,'bubbles',.5)
# Bumpass
q(v(99)+.5,'puff',.45);q(w(100,'steam vents'),'puff',.6,-.6);q(w(100,'boiling'),'bubbles',.55);q(w(100,'mudpots'),'glug',.55,.6)
q(v(101)+.3,'trickle',.5);q(v(102)+.1,'flame',.5);q(w(103,'rises'),'puff',.6);q(v(104)+.5,'gust',.9,.2);q(v(104)+.6,'rumble',.5,.2);q(v(104)+2.6,'gust',.8,.2)
q(w(105,'measured'),'up',.6);q(w(105,'one hundred'),'stamp',.45);q(w(106,'not the')+.4,'nope',.4);q(w(107,'can be unstable'),'crumble',.5,-.4);q(w(107,'and that')+.5,'puff',.5,.2);q(v(108)+.2,'tock',.5)
q(v(109)+.1,'fanfare',.45);q(w(110,'can conceal'),'crack',.7);q(w(110,'can conceal')+.6,'bubbles',.7);q(v(111)+.4,'puff',.5);q(v(111)+4.,'puff',.45)
# ending
for i in range(10):q(v(112)+.0+.12*i,'mar',.35,-.6+.3*(i%5),(0,2,4,7,9,12,14,16,19,21)[i])
q(v(113)+.05,'chime',.4);q(v(114)+.05,'drip',.6);q(v(115)+.2,'chime',.45);q(v(116)+.1,'pop',.7);q(v(117)+.2,'shimmer',.5);q(w(117,'join'),'swish',.5);q(w(117,'join')+.3,'ding',.45)
def cues(T0):return L
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
