"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch). No cheers and no drama: these are real people."""
from base import v,wd,ve
import runpy
L=[];w=wd
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
def fly(a,d=3.,g=.2):
    """a helicopter: soft slow blades"""
    i=0
    while i*.42<d:q(a+i*.42,'flap',g*min(1,.4+i*.12),-.4+.8*min(1,i*.42/d),-3);i+=2.6
q(v(0)+.3,'swell',.35);q(v(1)+.4,'splash',.25);q(v(1)+3.4,'thud',.3);q(v(2)+.4,'swish',.4);q(w(4,'unknown'),'tock',.4)
# 10
q(w(7,'while')-.1,'whoosh',.35);q(v(9)+.4,'swish',.4);q(v(10)+.8,'swish',.35);fly(v(11));q(v(12)+.6,'tock',.45);q(v(14),'whoosh',.4)
# 9
q(w(15,'more than'),'down',.35);q(v(16)+.6,'swell',.3);q(v(17)+1.,'tock',.35);q(v(19),'whoosh',.35);q(v(20)+.5,'swish',.4)
# 8
q(v(22)+.4,'sand',.25);q(w(23,'thunderstorm'),'thunder',.32);q(v(24)+.4,'tock',.4);q(w(25,'no food'),'down',.25);q(v(26)+.4,'chime',.35);q(w(27,'emergency'),'swish',.35);q(w(27,'flashlight'),'swish',.35);q(v(30),'scratch',.3);q(v(31),'whoosh',.35)
# 7
q(v(33)+.5,'sand',.22);q(v(34)+.5,'scratch',.25);q(v(34)+1.4,'swish',.3);fly(w(35,'a county'));q(w(35,'alive'),'chime',.35);q(w(36,'and was'),'whoosh',.35)
for i in range(4):q(w(38,'many')+.3*i,'mar',.22,-.4+.25*i,i)
fly(v(39),2.6)
# 6
q(v(40)+.2,'gust',.4);q(v(41)+.2,'gust',.32);q(v(42)+.4,'gust',.28);q(w(42,'eventually')+.2,'chime',.35);q(v(44)+.3,'beep',.2);q(w(44,'relay'),'tick',.3);q(w(45,'a person')+.2,'whoosh',.35);q(v(46)+.3,'gust',.2);q(v(48),'gust',.3);q(v(49)+.5,'swell',.35)
# 5
q(v(50)+.3,'chirp',.18);q(v(51)+.4,'rustle',.2);q(v(52)+.6,'scratch',.3);q(w(53,'he fell'),'crumble',.28);q(w(54,'he stayed'),'swish',.3);q(v(55)+.3,'tock',.4);q(w(56,'search'),'tock',.4);fly(w(56,'helicopter'),4.);q(v(59),'swish',.35);q(w(59,'while'),'whoosh',.4)
# 4
q(v(60)+1.,'swish',.35);q(w(61,'finally'),'chime',.35);q(v(62)+.3,'tock',.4);q(v(63)+.5,'gust',.3);q(v(64)+.5,'up',.2);q(v(64)+1.8,'down',.12,.5);q(v(65)+.2,'clock',.35);q(w(66,'and a storm'),'thunder',.25);q(v(67)+.8,'whoosh',.35);fly(v(68),4.5)
for i in(72,73,74):q(v(i),'swish',.35)
q(v(75),'ok',.3)
# 3
q(v(76)+.2,'gust',.3);q(w(76,'noticed'),'tock',.4);q(v(78)+.5,'swish',.3);q(w(79,'severe'),'down',.25);q(v(80)+.1,'gust',.42);fly(v(81),4.5,.22);q(w(82,"doesn't"),'tock',.35)
for i in range(6):q(v(83)+.5+.3*i,'mar',.2,-.4+.16*i,i%4)
for k in(w(84,'other'),w(85,'the weather')):q(k,'tock',.4)
q(w(86,'without'),'swell',.35)
# 2
q(v(87)+.2,'gust',.35);q(v(88)+.3,'scratch',.3);q(v(88)+1.2,'scratch',.25);q(v(90)+.2,'gust',.35);q(w(91,'within'),'swish',.35);q(w(94,'the return'),'tock',.45);q(w(94,'and the dep'),'tock',.45,-.2,-3);q(w(95,'an entire'),'gust',.35)
# 1
q(v(96)+.5,'ice',.3);q(v(96)+1.6,'crumble',.25);q(w(96,'the expedition'),'whoosh',.4);q(v(97)+.4,'splash',.25);q(w(98,'twenty'),'tock',.4);q(v(99)+.3,'gust',.25);q(w(99,'one hundred')+.4,'stamp',.35);q(v(101),'splash',.2,-.4);q(v(102),'gust',.2,.4);q(w(103,'made'),'chime',.4);q(w(104,'and the people'),'swish',.3);q(w(105,'The island'),'swish',.35,-.4);q(w(105,'the boat'),'swish',.35,.4);q(v(107)+.3,'gust',.25)
q(v(108),'swell',.35);q(v(109)+.2,'swish',.35)
# quiet nature under the scenes: (scene, how strong)
WIND=[('apart',.5),('fromabove',.4),('jday',.35),('ravines',.5),('white',1.),('hole',.6),('went',.8),('phone_',.8),('hidden6',.6),('volun',.7),('clears',.4),('changing',.7),('dnotice',.7),('dhelp',.6),('djoin',.6),('dwind',1.),('dheli',.6),('malone',1.),('mthirty',.7),('mship',.5),('mwinter',.9),('mground',.7),('e138',.7),('ewait',.6)]
RAIN=[('wrong',.6),('changing',.4)]
WATER=[('ashore',.6),('visible',.5),('fell',.35),('mship',.35),('elost',.4),('esix',.7),('etwo',.4),('e138',.4),('esplit',.8),('esafe',.6),('ewait',.6)]
def cues(T0):return L+END
import ending
_e=ending.start(wd(110,'join'))
END=[(_e+.05,'whoosh',.6,0.,0),(_e+.35,'stamp',.5,0.,0),(_e+ending.JOIN+.3,'pop',.7,0.,0),(_e+ending.JOIN+.8,'swish',.4,-.4,0),(_e+ending.JOIN+1.,'swish',.4,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
