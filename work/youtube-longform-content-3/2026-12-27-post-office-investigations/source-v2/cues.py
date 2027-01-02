"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch). The coffin is silent until its lid moves."""
from base import v,wd,ve
import runpy
L=[];w=wd
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
def train(a,b,g=.16):
    """wheels over the rail joints: two soft knocks, again and again"""
    while a<b:q(a,'tock',g,-.2,-12);q(a+.17,'tock',g*.8,.2,-13);a+=1.25
def steps(a,b,g=.12,p0=-.4,p1=.4,d=.5):
    n=int((b-a)/d)
    for i in range(n):q(a+i*d,'thud',g,p0+(p1-p0)*i/max(1,n-1),5)
def hammer(t):q(t,'knock',.55,.3,-5)
# opening
q(v(0)-.3,'rumble',.45);train(v(0),v(3)-.6);q(v(2),'whoosh',.3);q(v(4)+.2,'clock',.3);q(v(4)+1.4,'clock',.3);train(v(4),v(6)-.4,.10)
[q(v(6)+.02+.13*i,'thud',.22,-.4+.2*(i%5),2) for i in range(10)];[q(v(8)-.1+.12*i,'tock',.25,-.4+.2*(i%5),i%5) for i in range(10)]
# 10
q(v(9)+.7,'rustle',.4);q(v(9)+2.1,'scratch',.3);q(v(11),'shimmer',.25);[q(v(13)+.4*i,'swish',.25,-.4+.2*i) for i in range(4)];[q(w(15,'they brought')+.25*i,'rustle',.18,-.3+.2*i) for i in range(4)];q(w(15,'more than'),'swell',.35)
q(w(16,'charged'),'stamp',.55);q(v(17)+.4,'down',.25);[q(w(17,'and for')+.55*i,'tock',.35,-.4+.2*i,-i) for i in range(4)];steps(v(18),v(18)+4.);q(w(19,'extradited') if 0 else v(19)+.2,'whoosh',.4);hammer(w(19,'and in')+.1);q(v(20)+.3,'shimmer',.2);q(w(20,"he didn't"),'stamp',.4,.3,-3)
# 9
[q(v(21)+1.1+.33*i,'rustle',.2,.1*i) for i in range(4)];q(v(23),'tock',.4,-.2);q(w(23,'for only'),'ok',.35,.2);q(v(24)+.1,'swish',.35);q(v(25),'up',.3);q(ve(25)+1.1,'swell',.3);[q(ve(25)+1.4+.8*i,'swish',.16,-.3+.6*(i%2)) for i in range(2)];q(w(26,'the stamps')+.3,'stamp',.6,.3);q(v(27)+.1,'nope',.35)
q(v(28)+.2,'whoosh',.35,-.3);q(w(28,'to a company'),'pop',.4,.3);steps(v(29),v(29)+4.,.12,.3,-.5);q(w(29,'and the company')+.25,'crack',.35,.3);q(w(30,'the size'),'pop',.4)
# 8
q(v(31)+.3,'rustle',.35);q(v(32)+.3,'scratch',.35);q(v(34)+.6,'tock',.35);q(w(34,'and he hands')+.3,'rustle',.35,.3);[q(v(35)+.9*i,'swish',.14,.2) for i in range(12)];q(v(36),'tock',.35,.3);q(v(37),'tock',.35,.3,-2);q(w(38,'anybody'),'nope',.35,.3);[q(v(39)+.3+.4*i,'scratch',.25) for i in range(3)];q(v(40)+.4,'swish',.3,-.4);q(v(41)+.35,'whoosh',.4,.3);q(w(43,'in one'),'thud',.5);q(w(43,'in one')+.4,'crack',.25,0,-6);q(w(43,'a year'),'tock',.35)
# 7
q(v(44),'chirp',.14,-.5);q(v(44)+1.9,'chirp',.12,.5);q(v(45)+1.,'gust',.25,.5);steps(v(47),v(47)+2.,.12);[q(x,'swish',.25,p) for x,p in((v(48),-.4),(v(48)+.7,-.4),(v(49),-.3))];q(w(50,"don't")+.0,'thud',.5);q(w(50,"don't")+.42,'thud',.4);q(w(50,"don't")+.9,'thud',.25);q(w(51,'and the thief')+.1,'whoosh',.4);q(w(51,'and the thief')+1.1,'pop',.4,.3);q(w(52,'pleaded'),'stamp',.5,.2);[q(v(53)+.1+.12*i,'tock',.2,.1+.05*i,i%4) for i in range(9)];q(w(53,'and he had'),'tock',.4,.2)
# 6
q(v(54),'gust',.3);q(v(54)+1.5,'bell',.10,-.5,-7);q(w(56,'and nobody'),'tock',.35,.3);q(v(57)+.3,'rustle',.4,.3);q(v(58),'stamp',.35);q(w(59,'Ella'),'swell',.35,.3);q(v(60),'tock',.4,.3,-3);q(v(61)+.2,'rustle',.3,-.3);q(w(61,'poison'),'down',.2,.3);q(w(62,'never'),'stamp',.55,.3);hammer(v(64)+.2);q(v(64)+.5,'swish',.3,-.4);q(v(64)+.7,'swish',.3,.4);q(v(65)+.4,'tock',.35)
q(v(66)+.8,'thud',.4);[q(v(67)-.1+.2*i,'rustle',.18,-.3+.3*i) for i in range(3)];q(w(67,'forged'),'stamp',.6);[q(v(68)-.1+.16*i,'tock',.3,-.4+.2*i,i) for i in range(5)];q(v(69)+.2,'swell',.3,.3)
# 5
steps(v(71)+.4,v(72)+3.6,.12,.5,-.1);[q(x,'chip',.12,p) for x,p in((v(77)+.6,-.2),(v(77)+2.1,.2),(v(78)+.4,-.4),(v(78)+1.5,-.4),(v(82)+.5,0.),(v(83)+.2,-.4),(v(83)+.8,-.4))];q(v(73),'thud',.45,-.3);q(w(74,'was robbed'),'stamp',.5,.3);q(v(75)+.1,'whoosh',.35);q(w(75,'there he'),'stamp',.5);q(v(76),'whoosh',.45,.3);q(v(79),'whoosh',.3);q(v(80)+.7,'swell',.35);q(v(81)+.1,'up',.25);q(w(81,'because'),'tock',.4)
steps(w(84,'and he walks'),ve(84)+.8,.14,-.4,.5);q(ve(84)+.6,'thud',.2,.5);q(v(85),'crack',.35,.5);q(v(85)+.15,'bell',.2,.5);steps(v(85)+.3,v(85)+2.4,.16,.6,.1,.42);q(w(86,'and later'),'stamp',.55,-.2);q(v(87)+.2,'splash',.2);q(w(87,'and he'),'whoosh',.35,.3);q(v(89),'swish',.35);q(w(89,'and the friend'),'plop',.5);q(w(89,'and the friend')+.2,'flame',.25)
# 4
q(v(90),'bell',.14,-.5);q(v(93),'pop',.5);q(v(94),'down',.2);q(v(94)+.2,'swish',.4);q(v(95)+.05,'stamp',.65);[q(v(96)+.3+.1*i,'tock',.18,.1+.05*i,i) for i in range(7)];q(v(96)+1.9,'pop',.4,.3);[q(w(97,'arrested')-.1+.09*i,'tock',.22,-.4+.1*(i%8),i%6) for i in range(16)];q(w(97,'arrested')+1.5,'thud',.4)
steps(v(98),v(98)+2.5,.12,-.6,-.1);q(v(99),'rustle',.4);q(v(100),'stamp',.55,.3);[q(v(101)+.14*i,'swish',.16,.3) for i in range(5)];q(v(103)-.1,'rumble',.45);q(v(103)+.6,'thud',.5)
# 3
q(v(104)-.1,'puff',.35);train(v(104),w(105,'a mail train')-.6,.14);q(w(105,'a mail train')-.2,'puff',.45);q(w(105,'a mail train')+.6,'crack',.35);q(v(106),'thud',.35);[q(w(108,'because')+.25*i,'ok',.16,.3) for i in range(3)];steps(v(109),v(109)+1.6,.12,-.4,0);q(w(109,'and he')+.5,'swish',.35);q(v(110)+.4,'tock',.3,-.4);[q(w(111,"he'd started")+.22*i,'rustle',.16,.3) for i in range(5)]
[q(v(112)+.15*i,'rustle',.18,-.4) for i in range(3)];q(v(112)+.6,'whoosh',.3);q(w(112,'and it was'),'stamp',.5,.3);hammer(v(114)+.3);q(v(115),'thud',.45);[q(v(116)+.4*i,'swish',.2,-.3+.2*i) for i in range(3)];q(v(117)+.3,'shutter',.45)
# 2
steps(v(118),v(120)+.4,.10,-.5,0.);q(v(120)+1.3,'crack',.3);q(v(121)-.2,'swell',.35);q(v(122),'thud',.8);q(v(122)+.05,'rumble',.4);q(v(123)+.6,'swish',.3);steps(v(124),v(125)-.2,.10,-.4,.4);q(v(126)+.1,'ice',.25);q(v(127)+.1,'crack',.25);q(v(128),'tock',.35);q(v(129)+1.2,'tock',.35);q(v(130)-.05,'splash',.35);q(v(131),'bubbles',.3)
q(v(133),'gust',.3,-.4);q(v(134),'ice',.4);q(v(134)+.4,'splash',.35);q(v(134)+1.4,'bubbles',.35);q(v(134)+2.9,'bubbles',.3,.2);q(v(135)-.7,'splash',.55,.1);q(v(135)+.1,'trickle',.4,.1);q(v(136),'ok',.35)
# 1
train(v(137),v(138)+1.5,.12);[q(v(139)+.1+.12*i,'pop',.3,-.4+.4*i,i) for i in range(3)];q(v(140),'gust',.3);q(w(140,'and the'),'tock',.35,-.4);[q(w(141,n),'pop',.4,p) for n,p in(('Seattle',-.5),('Spokane',-.3),('Saint',.4))];q(w(142,'Chicago'),'pop',.4,.5);train(v(142)+.6,ve(142),.12);q(w(142,'they'),'unpop',.4);steps(v(143),v(143)+1.,.12);q(w(143,'almost'),'count',.3,.2);q(v(144)+.4,'whoosh',.3);q(v(145),'tock',.4,0,-4)
q(v(147)+1.1,'tock',.4);steps(v(147),v(147)+1.5,.12,.6,.3);q(v(148),'clock',.35);q(v(148)+1.5,'clock',.3);q(v(149)+.1,'whoosh_long',.25);train(v(149),v(149)+1.2,.08)
train(v(150)+.6,v(153)-.6,.08);[q(v(i),'clock',.45,-.4) for i in(153,154,155)];[q(v(i)-.1,'swish',.25,-.4) for i in(153,154,155)];q(v(155)+1.6,'clock',.3,-.4)
steps(v(157),v(157)+2.8,.18,.6,-.2,.44);q(v(158)+.3,'rustle',.4,-.5);q(v(158)+1.2,'rustle',.35,-.5)
[q(v(159)+.25+.55*i,'scratch',.10+.05*i,.4,-14) for i in range(5)];q(v(160)-.3,'crack',.5,.2,-5);q(v(160)-.2,'whoosh',.6,.2);q(v(160)-.05,'stamp',.6)
steps(v(162)-.3,v(162)+2.6,.14,.2,-.5);q(v(163)+.1,'rustle',.35);q(v(164),'pop',.45,.2);q(v(164)+.6,'scratch',.18,.2,-12)
[q(v(165)-.3+.07*i,'tock',.18,-.4+.2*(i%5),i%5) for i in range(10)];[q(w(166,n),'pop',.4,p) for n,p in(('stamp',-.3),('diner',-.4),('lake',.2),('coffin',.4))];q(v(167),'whoosh',.35);q(v(167)+2.,'pop',.35,.4);[q(v(168)+.14*i,'tick',.22) for i in range(10)];q(v(169)+.3,'scratch',.2,.3,-14);q(v(169)+.9,'scratch',.2,.3,-14)
# quiet nature under the scenes: (scene, how strong)
WIND=[('nighttrain',.8),('mailroom',.6),('alive',.4),('hours',.4),('italytown',.3),('marbury',.3),('farmer',.5),('ondesk',.3),('nowhim',.4),('rondout',.4),('studies',.5),('melcroft',.8),('snowtrail',.8),('lake',.9),('team',.6),('upit',.6),('again',.6),('clothes',.7),('howto',.3),('twice',.4),('inside_',.3),('time_',.25),('comein',.25)]
RAIN=[]
WATER=[('below',.4),('team',.3),('upit',.4),('ocean',.3)]
def cues(T0):return L+END
import ending
_e=ending.start(ve(169)+.9+.2+ending.JOIN)
END=[(_e+.05,'whoosh',.6,0.,0),(_e+.35,'stamp',.5,0.,0),(_e+ending.JOIN+.3,'pop',.7,0.,0),(_e+ending.JOIN+.8,'swish',.4,-.4,0),(_e+ending.JOIN+1.,'swish',.4,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
