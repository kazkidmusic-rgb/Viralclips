"""moments in this video that get their own sound: scene name -> [(second in the VOICE's time, sound, gain, pan, pitch)]"""
from base import v,wd,ve
import runpy
L=[]
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
w=wd
# opening
q(w(0,'turn most')+.3,'ice',.8);q(ve(0)-.35,'swish',.6);q(w(1,'start its')+.2,'shimmer',.6);q(w(2,'open space')-.2,'whoosh_long',.6);q(w(2,'and it came')+.35,'plop',.8);q(w(2,'and it came')+1.5,'chime',.6)
q(v(3)+.1,'nope',.7);q(v(4)+.1,'nope',.7,0,2);q(v(5)+.1,'ok',.8)
for i in range(5):q(v(6)+.1+.12*i,'mar',.4,-.6+.3*i,(0,2,4,7,9)[i])
q(v(7)+.4,'plip',.8)
# gecko
for i in range(4):q(v(10)+.3+.38*i,'tick',.5,-.2+.1*i,i)
q(w(11,'no glue'),'nope',.5,-.5);q(w(11,'no suction'),'nope',.5,.5,2);q(v(12)+.9,'up',.6)
q(v(13)+.2,'whoosh',.6);q(v(15)+.1,'whoosh',.6,0,3);q(w(15,'splits'),'brush',.6);q(w(16,'very weak'),'shimmer',.5);q(w(17,'van der'),'chime',.45)
q(v(18)+.6,'down',.7);q(w(19,'they can hold')-.2,'thud',.6);q(w(19,'add up'),'rustle',.5)
for i in range(4):q(w(21,'peels')+.1+.28*i,'plip',.55,.1*i,i*2)
for i,t in enumerate((v(22),v(22)+.5,v(22)+1.0,v(22)+1.5,v(22)+2.1,v(22)+2.7)):q(t+.05,('tock','plip')[i%2],.5,-.3+.12*i,i%3)
# eel
q(v(25)+.2,'bubbles',.5);q(w(25,'at eight'),'up',.7);q(w(26,'measured')-.3,'neon',.7);q(w(28,'packed'),'shimmer',.4)
for i in range(6):q(w(28,'batteries')-.4+.1*i,'neon',.32,-.6+.2*i,i*2)
q(w(29,'fire')+.2,'neon',1.);q(w(29,'fire')+.25,'spark',.8);q(w(31,'stiff'),'ice',.6)
for j in range(3):q(w(33,'two')+.25*j,'neon',.75,-.3,j*2)
q(w(34,'twitches')+.05,'swish',.8,.4);q(w(34,'knows'),'chime',.5);q(v(36)+.3,'whoosh',.6)
# beetle
for i in range(4):q(v(39)+.2+.3*i,'tick',.3,-.3+.05*i,i%3)
q(w(41,'squeezes')+.1,'glug',.8);q(w(42,'violent'),'bubbles',1.);q(w(42,'violent')+.5,'rumble',.5)
for i in range(4):q(w(43,'burning')-.45+.35*i,'puff',.75,-.4,i%2*2)
q(v(44)+.2,'trickle',.4)
for i in range(6):q(v(45)+.1+.4*i,'puff',.4,-.3,(0,2,-1)[i%3])
q(w(47,'swallowed')-.1,'swipe',.9);q(w(47,'swallowed')+.25,'glug',.9)
for i,b in enumerate((-.5,.05,.55,1.7,2.4)):q(w(49,'fired')+b,'thud',.6,.0,-3+i)
for i in range(5):q(v(50)+.2+.45*i,'clock',.35)
for i in range(4):q(w(50,'opened')+.1+.15*i,'plop',.5,-.6+.4*i,i)
q(v(51)+.05,'rustle',.7);q(w(51,'still'),'ding',.7)
# octopus
q(v(55)+.4,'pop',.9);q(v(55)+.95,'chime',.6)
for i in range(6):q(v(56)+.0+.72*i,'plip',.5,-.3+.12*i,(0,3,5,7,10,12)[i])
q(w(59,'grows')-.3,'up',.5);q(w(60,'shrinks')-.3,'down',.5);q(w(61,'nerves'),'neon',.45)
for i in range(7):q(w(61,'pixels')-.4+.08*i,'mar',.3,-.5+.16*i,i*2)
q(w(63,'push')-.1,'swell',.6);q(w(63,'suddenly')+.2,'shimmer',.5);q(w(65,'colour')+.1,'down',.6);q(w(66,'how')+.3,'chime',.4);q(v(67)+.1,'shimmer',.5)
# godwit
for i in range(6):q(v(70)+.4+1.5*i*.5,'tock',.28,-.2,i%2*2)
for i in range(4):q(w(71,'left')+.1+.55*i,'flap',.5*(1-.08*i),-.2+.06*i)
q(w(71,'tracker'),'beep',.6)
for i,x in enumerate((72,73,74)):q(v(x)-.1,'count',.6,0,i*2)
pass
q(v(75)+1.2,'thunder',.6);q(w(76,'landed')+.1,'ding',.7);q(w(77,'thirteen'),'swell',.5)
for i in range(5):q(v(79)+.2+.95*i*.6,'tock',.35,-.3,i%3)
q(w(80,'about half'),'up',.5);q(w(82,'shrink')+.1,'down',.6);q(w(83,'long-distance')-.4,'whoosh_long',.8);q(w(84,'mystery'),'chime',.4)
# shrimp
q(w(87,'one claw'),'up',.5);q(v(88)+.3,'crack',.5);q(v(91)+.27,'crack',1.);q(v(91)+.27,'thud',.9);q(w(92,'pushes')-.4,'whoosh_long',.7);q(w(93,'bubble')-.1,'bubbles',.8);q(w(93,'bubble'),'up',.5)
q(w(94,'crushes')-.2,'swell',.6);q(w(94,'crushes')+.68,'crack',1.2);q(w(94,'crushes')+.68,'stamp',1.);q(w(95,'and it sends'),'whoosh',.7);q(w(95,'that can stun')+.45,'down',.6,.4);q(w(95,'that can stun')+.7,'spark',.5,.4)
q(w(96,'flash')+.1,'glint',1.);q(w(96,'flash')+.12,'shimmer',.7);q(w(97,'reaches'),'up',.6);q(w(98,'surface')-.1,'swell',.6);q(v(99)+.3,'down',.5);q(w(100,'made')+.5,'puff',.7,.3)
# axolotl
q(w(102,'with a face')+.8,'chime',.5);q(v(103)+.4,'swish',.4);q(w(103,'leaves'),'brush',.6);q(w(105,'a small bump'),'bubbles',.6)
for i,s in enumerate(('bone','muscle','skin','toes')):q(w(107,s)-.05,'mar',.6,-.45+.3*i,(0,4,7,12)[i]);q(w(107,s)-.35,'chip',.35,-.45+.3*i,i)
for i in range(3):q(v(106)+.3+1.1*i,'chip',.35,-.4+.16*i,(0,3,1)[i%3])
q(v(108)+.2,'spark',.8);q(v(108)+.3,'shimmer',.6)
for i in range(3):q(w(109,'heart')+.8*i-.2,'thud',.3,-.1,-4)
q(v(111)+.2,'gust',.5);q(v(113)+.1,'gust',.45)
# frog
q(v(116)+.1,'gust',.7);q(v(117)-.1,'whoosh',.5);q(w(117,'stone'),'tock',.9);q(w(117,'stone')+.03,'ice',.5);q(v(120)+.2,'ice',.7);q(w(122,'cuts'),'crack',.7);q(w(122,'crushes'),'crumble',.7);q(v(123)+.4,'ding',.7)
for i in range(6):q(w(124,'pumps')+.35*i,'glug',.4,-.1,i%3*2)
q(w(125,'ice forms')-.1,'ice',.6)
for i in range(7):q(w(126,'wild')+.15+.41*i,'swipe',.4,-.2)
for i in range(5):q(v(127)-.05+.14*i,'mar',.3,-.5+.12*i,i*2-4)
q(v(128)+.3,'chirp',.7,.4);q(v(128)+1.1,'chirp',.5,-.4,2)
for i in range(5):q(v(129)+.0+.45*i,'drip',.5,-.3+.15*i,i%3*2)
q(w(131,'one heart')+.2,'thud',.95,0,-5);q(w(131,'one heart')+.42,'thud',.6,0,-7);q(w(132,'another'),'thud',.95,0,-5);q(w(132,'another')+.22,'thud',.6,0,-7)
q(w(133,'takes'),'swell',.5)
for i in range(3):a=w(133,'hops')-.15+.95*i;q(a,'swish',.5,-.3+.2*i);q(a+.58,'rustle',.5,-.2+.2*i)
q(ve(133)-.5,'chime',.6)
# jellyfish
q(v(135)+.2,'bubbles',.4);q(w(136,'immortal'),'neon',.5);q(w(136,'immortal'),'shimmer',.6);q(w(137,'small'),'plip',.6);q(v(138)+.1,'up',.5);q(w(138,'dies'),'down',.6);q(w(139,'emergency')-.1,'knock',.5);q(w(139,'emergency')+.4,'whoosh',.7)
q(w(140,'it sinks'),'down',.4);q(w(140,'shrinks'),'unpop',.8);q(w(142,'grows'),'up',.6);q(w(142,'grows')+.6,'plop',.6)
for i in range(3):q(v(143)+.2+.45*i,'flap',.4)
q(w(143,'turning')+.7,'shimmer',.6)
for i in range(4):q(v(144)+.1+1.0*i,'count',.3,0,i)
q(w(145,'invincible'),'nope',.5);q(v(146)+.3,'bubbles',.5);q(w(147,'old age'),'ok',.6);q(v(148)-.2,'swell',.6);q(w(148,'lunch')+.05,'thud',1.);q(w(148,'lunch')+.05,'glug',.8)
# tardigrade
q(w(150,'today')-.1,'up',.5)
for i in range(8):q(w(151,'eight')-.05+.13*i,'mar',.35,-.5+.13*i,(0,2,4,5,7,9,11,12)[i])
q(w(153,'dries')-.2,'gust',.5);q(w(153,'pulls'),'crumble',.35);q(w(154,'pause')-.1,'stamp',.6);q(w(154,'pause')+.2,'down',.4);q(v(155)+.1,'ice',.6)
for i in range(5):q(w(156,'had been')+.1+.5*i,'tick',.4)
q(w(156,'half years')-.2,'ding',.6);q(w(157,'added'),'splash',.7);q(w(157,'two')+.2,'chime',.6)
q(v(158)+.5,'rumble',1.);q(v(158)+1.2,'whoosh_long',.9);q(v(158)+2.2,'rumble',.7);q(w(159,'opened'),'swell',.6);q(w(163,'added')+.1,'splash',.8);q(w(164,'walk'),'fanfare',.55)
q(v(165)+.1,'swell',.5);q(w(166,"aren't"),'nope',.5);q(w(167,'this is')+.1,'plop',.7);q(w(167,'space'),'chime',.6)
# ending
for i in range(10):q(ve(167)+1.05+.12*i,'mar',.4,-.7+.35*(i%5),(0,2,4,7,9,12,14,16,19,21)[i]-5)
for i in range(3):q(v(170)+(0,3.0,6.1)[i],'plop',.6,0,i*3)
q(v(170)+6.7,'swell',.35);q(v(170)+8.15,'pop',.5,.4,4)
q(w(170,'which'),'shimmer',.4);q(v(171),'up',.6);q(v(172)-.1,'swell',.6);q(w(172,'subscribe'),'bell',.6);q(w(172,'and turn'),'pop',.6,-.4);q(w(172,'and turn')+.2,'pop',.6,.4,4)
def cues(T0):return sorted(L)
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
