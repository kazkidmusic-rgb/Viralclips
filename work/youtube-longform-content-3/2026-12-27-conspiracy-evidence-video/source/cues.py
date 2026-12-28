"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch). """
from base import v,wd,ve
import runpy
L=[];w=wd
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
def fly(a,d=3.,g=.2):
    """a helicopter: soft slow blades"""
    i=0
    while i*.42<d:q(a+i*.42,'flap',g*min(1,.4+i*.12),-.4+.8*min(1,i*.42/d),-3);i+=2.6
q(v(0),'swish',.4,-.4);q(v(1),'swish',.4);q(v(1)+.5,'splash',.2);q(v(2),'swish',.4,.4);q(v(3)+1.8,'scratch',.3);q(v(4)+.5,'whoosh',.35);q(w(5,'what research'),'swish',.4);q(v(6)+.1,'tock',.35,-.3);q(v(7)+.1,'tock',.35,.3);q(v(8)+.2,'swell',.35)
# 10
q(v(9)+.3,'splash',.25);q(v(10)+.3,'pop',.4);q(v(12),'whoosh',.35);q(w(13,'slightly'),'swish',.35)
for i in range(8):q(v(15)+.3+.14*i,'mar',.2,-.4+.1*i,i%5)
q(w(16,"can't"),'tock',.4);q(v(18),'whoosh',.35);q(w(19,'and the meas'),'swish',.4)
# 9
q(v(20)+.4,'rustle',.35);q(w(21,'to the'),'swell',.3);q(v(22)+.1,'stamp',.55);q(v(23)+.2,'swish',.35)
for i in range(5):q(v(24)+.1+.55*i,'swish',.3,-.4+.2*i)
q(w(25,"doesn't"),'whoosh',.35);q(w(27,'First'),'tock',.35,-.4);q(v(28)+.1,'tock',.35);q(w(28,'describing')+1.6,'tock',.35,.4);[q(v(29)+.4+.5*i,'tick',.35,-.4+.4*i) for i in range(3)]
# 8
q(v(30)+.8,'swell',.4);q(v(31)+.3,'splash',.25);q(v(32)+.3,'splash',.3);q(w(32,'and compared'),'whoosh',.35);q(w(32,'and compared')+1.8,'ok',.3);q(w(33,'and no'),'tock',.35);q(v(34)+.1,'tock',.35,-.4);q(v(35),'tock',.35);q(v(36),'tock',.35,.4)
for i in range(5):q(v(38)+.4+.35*i,'plip' if 0 else 'pop',.3,-.4+.2*i,i)
q(v(39)+.1,'clock',.3);q(v(40)+.2,'swish',.35)
# 7
q(v(41)+.8,'scratch',.25);q(w(41,'ships and')+2.,'down',.25);q(v(42)+.2,'swish',.35,-.3);q(w(42,'than in other'),'swish',.35);q(w(42,'than in other')+.5,'swish',.35,.3);q(v(43)+.5,'splash',.2);q(w(44,'and over'),'clock',.3);q(v(45)+.3,'splash',.35);q(v(45)+2.2,'thunder',.3)
for i in range(5):q(v(46)+.35*i,'swish',.3,-.3)
q(w(46,"can't"),'tock',.4);q(v(48)+.1,'tock',.35,-.3);q(w(48,'a rate'),'tock',.35,.3)
# 6
q(v(49)+.8,'swish',.4);q(v(50)+.5,'crumble',.25);q(v(51)+1.,'beep',.2);q(v(52)+.1,'swish',.35,-.3);q(v(52)+.5,'swish',.35,.3);q(v(53)+2.2,'tick',.35);q(v(53)+2.9,'tick',.35);[q(v(54)+.4+.7*i,'tock',.3,-.3+.3*i) for i in range(3)];q(v(55)+.8,'swish',.3,-.3);q(v(55)+2.2,'swish',.3,.3);q(v(56)+.3,'stamp',.45,-.3);q(v(56)+1.3,'ok',.35,.3);q(v(57)+2.4,'swell',.3);q(v(58),'whoosh',.3);q(w(59,'look at'),'whoosh',.35)
# 5
q(v(60)+.5,'swell',.35);q(v(60)+1.8,'pop',.35);q(v(61)+.6,'gust',.45);q(v(62)+.2,'swish',.35);[q(v(63)+1.+.4*i,'tick',.3,-.4+.2*i) for i in range(5)];[q(v(64)+.7+.55*i,'pop',.3,-.3+.2*i,i) for i in range(4)];q(v(65)+.1,'tock',.4);[q(v(66)+.25*i,'swish',.3,-.3+.3*i) for i in range(3)]
# 4
q(v(67)+.5,'sand',.25);q(v(68)+.9,'swish',.3);q(w(69,'a human'),'whoosh',.35);q(w(69,'with altered')+.2,'scratch',.25);q(w(70,'nineteen forty'),'tock',.4,-.3);q(w(70,'nineteen fifty'),'tock',.4,.3);q(w(70,'helped')+.3,'stamp',.5);q(v(72)+.1,'down',.25);q(v(74),'tock',.35,-.4);q(w(74,'influence'),'swish',.35);q(v(75)+.2,'swish',.35,.4)
# 3
q(v(76)+1.,'sand',.3);q(v(77)+.3,'rustle',.25);[q(v(78)+.3+.75*i,'stamp',.16,-.3,5) for i in range(3)];q(w(78,'and secretly')+.2,'thud',.35);q(w(78,'and secretly')+1.6,'sand',.25);q(v(79)+.3,'sand',.3);q(v(80)+.2,'swish',.35);[q(v(81)+.4*i,'swish',.3,-.4+.4*i) for i in range(3)];q(w(81,'including')+.4,'scratch',.25);q(v(83)+.1,'swish',.35);q(w(84,'reported'),'tock',.4,.3);[q(w(85,'carving')+.6*i,'tock',.4,-.3+.3*i) for i in range(3)]
# 2
q(v(87)+1.2,'rustle',.3);q(w(88,'by examining'),'swish',.35);q(v(89)+.6,'swish',.3);q(w(89,'impossible'),'down',.3);q(v(90)+.3,'swish',.35);q(w(92,'while containing'),'scratch',.3);q(v(93)+.1,'tock',.35,-.3);q(w(93,'and dating'),'tock',.35,.3);q(v(94)+.7,'swish',.3);q(v(96)+1.2,'stamp',.4);q(v(97)+.4,'whoosh',.3)
# 1
q(v(98)+.2,'tock',.35);q(v(99)+1.2,'thud',.35);[q(v(100)+.2+.22*i,'mar',.25,-.4+.16*i,i) for i in range(6)];q(w(100,'the return')+.1,'swell',.35);q(w(100,'weighing'),'tock',.4,.3);q(v(101)+1.2,'beep',.2);q(w(101,'and listened'),'swell',.3);q(v(102)+.4,'swish',.3);q(v(103)+.3,'swish',.35,-.3);q(w(104,'samples'),'tock',.35);q(w(104,'instruments'),'tock',.35,.2);[q(v(105)+.3*i,'mar',.25,-.3+.3*i,i) for i in range(3)];q(v(106)+.8,'pop',.35);q(w(106,'but it'),'whoosh',.35);q(v(107)+.4,'swish',.35);q(w(107,'with a'),'swell',.35);q(v(108)+.2,'up',.2)
[q(v(109)+1.4+.75*i,'tick',.3,-.3 if i%2==0 else .3) for i in range(5)];[q(v(110)+.5+.9*i,'pop',.35,.2,i) for i in range(3)];q(w(110,'ask what'),'swell',.35)
q(v(111),'swell',.35);q(v(112)+.1,'swish',.35)
# quiet nature under the scenes: (scene, how strong)
WIND=[('testing',.5),('built',.6),('really',.4),('dug',.3),('storm',.8),('jodrell',.3),('visitors',.3),('which',.3)]
RAIN=[('storm',.6)]
WATER=[('beach',.7),('shape',.6),('team',.6),('traffic',.4),('storm',.6),('sample',.3)]
def cues(T0):return L+END
import ending
_e=ending.start(wd(113,'join'))
END=[(_e+.05,'whoosh',.6,0.,0),(_e+.35,'stamp',.5,0.,0),(_e+ending.JOIN+.3,'pop',.7,0.,0),(_e+ending.JOIN+.8,'swish',.4,-.4,0),(_e+ending.JOIN+1.,'swish',.4,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
