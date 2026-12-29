"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch)"""
from base import v,wd,ve
import runpy
L=[];w=wd
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
def train(a,b,g=.16):
    while a<b:q(a,'tock',g,-.2,-12);q(a+.17,'tock',g*.8,.2,-13);a+=1.25
def steps(a,b,g=.12,p0=-.4,p1=.4,d=.5):
    n=int((b-a)/d)
    for i in range(n):q(a+i*d,'thud',g,p0+(p1-p0)*i/max(1,n-1),5)
def hammer(t):q(t,'knock',.55,.3,-5)
# opening
q(v(0)-.2,'rumble',.35);q(w(0,'littering')-.1,'stamp',.35);q(v(1)+.7,'whoosh',.35);q(w(1,'turned up')-.1,'ok',.25);q(v(2)+.4,'rustle',.25,-.2);steps(w(2,'soldiers')-.1,w(2,'soldiers')+2.1,.12,.7,.3,.35);[q(v(3)-.1+.05*i,'tock',.18,-.4+.2*(i%5),i%5) for i in range(10)]
# 10
q(v(5),'chirp',.12,-.5);q(w(5,'to make a'),'up',.2);q(v(6)+.2,'pop',.35,.3);q(v(7)-.1,'thud',.45);q(w(7,'about')+.0,'stamp',.35);q(w(8,'four feet'),'swish',.3);q(w(8,'fifteen'),'swish',.3,.3);[q(v(9)+.5+.6*i,'rustle',.35,-.3+.6*i) for i in(0,1)];[q(v(10)+.4+.5*i,'thud',.12,.2-.1*i,5) for i in range(5)];q(w(10,'presented'),'flame',.12);q(w(11,'refusing'),'nope',.2);q(w(12,'two hundred'),'rustle',.4);q(w(12,'two hundred')+.1,'ok',.3)
# 9
steps(v(13)+.2,v(13)+3.,.12,.6,.1);q(w(13,'on the frozen')+.4,'knock',.3,0,-6);q(v(14)+.4,'ice',.4);q(v(14)+1.3,'ice',.3,.3);steps(v(15),v(15)+3.2,.09,-.5,.2,.4);q(v(16)+.5,'knock',.3,-.4,-6);q(v(16)+.7,'thud',.3,-.4);q(w(16,'keepsakes'),'rustle',.35,.3);q(w(17,'February'),'scratch',.25,.3);[q(v(18)+.3+.45*i,'tock',.3,-.2+.15*i,i) for i in range(4)];q(v(19)-.1,'crack',.5,-.3,-5);q(v(19)+.7,'ice',.45,.3);q(v(19)+1.3,'splash',.35);q(v(19)+2.4,'trickle',.3);q(v(20)+.9,'rustle',.3,.2)
# 8
q(w(21,'Western'),'pop',.35);[q(w(21,'faced')+.32*i,'thud',.16,-.5+.05*i,3) for i in range(12)];q(v(23)+.1,'gust',.3);q(w(23,'low wheat')+.1,'down',.25,.3);[q(v(24)+.5+.7*i,'rustle',.2,-.4+.3*i) for i in range(3)];q(w(24,'damaging'),'crack',.35,0,-4);steps(v(25)-.1,v(25)+2.5,.12,-.6,-.2);q(v(26)-.1,'rumble',.35,-.4);[q(w(26,'but they scattered')+.2*i,'thud',.17,(-1)**i*.05*i,4) for i in range(16)];[q(v(27)+.3+.35*i,'pop',.25,-.3+.2*i) for i in range(4)];q(v(28)+.1,'rustle',.35,-.3);steps(v(29)-.1,v(29)+2.2,.12,-.6,0);q(v(30)+.15,'stamp',.45)
# 7
q(w(31,'set fire')-.1,'flame',.45,.2);q(w(31,'in the building')+.1,'flame',.35,.3);q(w(31,'in the building')+1.2,'bell',.15,-.5);[q(v(32)+1.+.5*i,'flame',.22,-.4+.2*i) for i in range(5)];q(w(32,'ten thousand'),'stamp',.45);q(v(33)+.9,'rustle',.35);q(v(34)+.1,'rustle',.35);steps(w(34,'and inventors')-.9,w(34,'and inventors')+1.8,.11,-.6,-.1,.4);q(v(35),'ok',.3);q(w(36,'now numbered'),'stamp',.55,.3);q(v(38)+.4,'down',.2);q(w(39,'2,845'),'ok',.3)
# 6
q(w(40,'frost'),'ice',.4);q(w(40,'frost')+.9,'ice',.25,.4);q(v(42)-.1,'gust',.45);q(w(42,'and Dennysville'),'pop',.3,.3);[q(v(43)+.1+.4*i,'tock',.3,-.3+.3*i) for i in range(3)];q(w(44,'food prices')+.2,'up',.2);q(w(45,'Mount'),'thunder',.45);q(w(45,'Mount')+.3,'rumble',.5);q(v(46)+.2,'whoosh',.3);q(w(46,'reduced'),'down',.2);q(v(48),'gust',.3)
# 5
q(v(49)-.1,'whoosh_long',.3);q(w(51,'and the planned'),'swish',.3,-.3);q(w(51,'did not arrive'),'nope',.25);[q(v(52)+1.4+.3*i,'tick',.35,-.4+.4*i) for i in range(3)];q(v(52)+2.,'beep',.2);q(w(52,'sending it'),'whoosh_long',.3);q(v(55)-.1,'rumble',.45);q(v(55)+.2,'flame',.45);q(v(55)+1.,'whoosh_long',.4,.2);[q(v(56)+.3+.25*i,'plip',.18,-.5+.06*i,i%4) for i in range(12)];[q(w(56,'but some')+.05+.12*i,'thud',.25,.1+.05*i) for i in range(6)];q(v(57)+.3,'swish',.3);steps(v(58)-.1,v(58)+2.7,.1,-.6,-.2);q(v(58)+4.,'stamp',.45,.4);[q(v(59)+1.4+.35*i,'rustle',.25,.1*i) for i in range(4)];q(v(59)+4.6,'rustle',.35);q(w(59,'thirty years'),'chime',.25)
# 4
q(w(60,'was taken')-.1,'whoosh',.45);steps(w(60,'was taken')-.2,w(60,'was taken')+1.6,.13,.7,.3,.35);q(v(61)+.7,'glint',.2,.2);q(w(61,'took the')+.2,'thud',.3,.2);[q(v(62)+.3*i,'clock',.35,.1+.15*i) for i in range(3)];q(v(63)+.3,'swish',.3);steps(v(64)+.3,v(64)+1.9,.12,.7,.3);q(v(65)+.1,'ok',.35);q(v(66)+.2,'pop',.25);q(w(66,'it returned'),'shimmer',.3)
# 3
q(w(67,'ruptured')-.12,'crack',.6,0,-7);q(w(67,'ruptured')-.1,'rumble',.7);q(w(67,'ruptured')+.4,'splash',.4,0,-7);q(w(68,'fifty'),'swish',.3);q(v(69)+.1,'rumble',.45);q(v(69)+.6,'bubbles',.3,-.2,-7);q(v(70)+.1,'crack',.4,-.4,-4);steps(v(72)-.1,v(72)+2.6,.13,-.5,.5,.35);[q(v(73)+.6+1.1*i,'plop',.35,-.2+.3*i,-5) for i in range(3)];q(w(74,'used water')-.1,'splash',.35,.2);q(w(74,'used water')+.6,'trickle',.4,.2);[q(v(75)+.3+.5*i,'pop',.3,-.4+.8*i) for i in(0,1)];q(w(75,'too thin'),'crack',.25,-.3,-5);hammer(v(76)+.4);q(v(77)+.05,'rustle',.35);q(w(77,'negligence'),'scratch',.25)
# 2
q(v(78),'splash',.2);steps(w(78,'an American'),w(78,'an American')+2.1,.12,-.6,-.2,.42);q(w(78,'shot a')-.05,'knock',.6,0,-9);q(v(79)+.3,'swish',.3);[q(w(80,x),'flap',.4,p) for x,p in(('Britain',-.4),('and the United',.4))];q(v(81)+.1,'rustle',.35);q(w(81,'depending')+.1,'swish',.25,-.3);q(w(81,'depending')+1.2,'swish',.25,.3);steps(v(82)-.1,v(82)+2.5,.12,-.6,0);[q(w(82,'and offered')+.3+.13*i,'ding',.10,.0,i) for i in range(3)];q(v(83),'thud',.35,.3);steps(v(84),v(84)+3.3,.13,.7,0,.3);q(w(84,'threatened'),'stamp',.45);steps(v(86),v(86)+3.6,.13,-.7,0,.3);q(w(86,'and British'),'splash',.3,.5);q(w(86,'and British')+.4,'bell',.14,.5,-6);q(v(87),'splash',.18);q(w(87,'refused')+.1,'thud',.4);q(v(88)+.2,'flap',.3);q(v(90)+.3,'rustle',.3);q(w(90,'joint'),'ok',.3);[q(v(91)+.4+.2*i,'pop',.3,-.3+.6*i) for i in(0,1)];q(w(92,'settled the')+.1,'swish',.35);q(w(92,'United'),'flap',.4)
# 1
[q(v(93)+.17*i+.3*(i//5),'tick',.35,-.1,i%3) for i in range(16)];[q(w(93,'found the')+.23*i,'spark',.16,.1) for i in range(5)];q(w(94,'who observed')+.2,'flame',.4);q(w(94,'who observed')+.3,'whoosh_long',.35,.2);q(v(95)-.1,'swell',.25);q(w(95,'were inducing'),'neon',.2);q(w(96,'and some')+.65,'spark',.45,-.1);q(w(96,'and some')+1.75,'spark',.35,-.1);q(v(97)+.5,'swish',.3);[q(w(98,'disconnected')+.3+.2*i,'tock',.45,-.2+.4*i,-4) for i in(0,1)];[q(w(98,'and checked')+.4+.16*i,'tick',.3,-.4,1) for i in range(6)];[q(v(99)-.05+.14*i,'tick',.4,.4,3) for i in range(7)];q(v(99),'chime',.3);[q(v(100)+.5+.17*i+.25*(i//4),'tick',.2,.5-.05*i,i%3) for i in range(18)]
# close
[q(v(101)-.15+.05*i,'tock',.18,-.4+.2*(i%5),i%5) for i in range(10)]
# quiet nature under the scenes: (scene, how strong)
WIND=[('pigopen',.3),('leland',.3),('thames',.7),('fair',.5),('melt',.6),('settle',.5),('eats',.4),('scatter',.4),('frost16',.6),('june',.9),('varied',.6),('pig1',.3),('threat',.3),('hundreds',.4),('twoh',.4),('induced',.4),('wreck' if 0 else 'helpers',.3)]
RAIN=[]
WATER=[('fine',.5),('pickett',.5),('baynes',.5),('hundreds',.4),('melt',.4)]
def cues(T0):return L+END
import ending
_e=ending.start(ve(101)+.9+.2+ending.JOIN)
END=[(_e+.05,'whoosh',.6,0.,0),(_e+.35,'stamp',.5,0.,0),(_e+ending.JOIN+.3,'pop',.7,0.,0),(_e+ending.JOIN+.8,'swish',.4,-.4,0),(_e+ending.JOIN+1.,'swish',.4,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
