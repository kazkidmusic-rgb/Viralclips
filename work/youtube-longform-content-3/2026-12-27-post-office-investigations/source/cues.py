"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch). The coffin is silent until its lid moves."""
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
q(v(0)-.3,'rumble',.45);train(v(0),v(3)-.6);q(v(2),'whoosh',.3);q(v(4)+.2,'clock',.3);q(v(4)+1.4,'clock',.3);train(v(4),v(7)-.4,.10)
# 10
q(v(10)+.5,'rustle',.4);q(v(12)+.2,'shimmer',.25);[q(v(14)+.35*i,'swish',.2,-.4+.2*i) for i in range(4)];[q(v(15)+.25*i,'rustle',.18,-.3+.2*i) for i in range(4)];q(w(17,'more than'),'swell',.3);q(w(18,'charged'),'stamp',.5);q(v(19)+.3,'whoosh',.35);hammer(w(20,'pleaded')+.2);q(v(22),'shimmer',.2)
# 9
q(v(24)+.6,'rustle',.2);q(v(25),'tock',.35,-.2);q(v(26),'ok',.3,.2);q(v(27)+.1,'swell',.3);q(w(27,'fake'),'stamp',.55,.3);q(v(28)+.2,'down',.2);q(v(30)+.2,'whoosh',.35,-.3);steps(v(30)+1.,v(30)+4.,.1,-.3,.5);q(w(31,'and the company')+.25,'crack',.3,.3);q(v(32)+.2,'pop',.35)
# 8
q(v(33)+.4,'rustle',.35);q(v(34)+.3,'scratch',.35);q(w(35,'so he')+.8,'rustle',.35,.2);[q(v(37)+.3+.35*i,'tock',.18,.3) for i in range(4)];q(v(38),'whoosh',.35);q(w(40,'John'),'swish',.35,.3);q(v(42)+.05,'pop',.4);q(v(43),'down',.2);steps(v(45),v(45)+1.6,.12,.6,.2);[q(w(45,'and get')+.7+.2*i,'rustle',.2) for i in range(3)];q(w(47,'a year')-.1,'thud',.5)
# 7
q(v(48),'chirp',.14,-.5);q(v(48)+1.9,'chirp',.12,.5);steps(v(49)-.2,v(49)+1.,.12,-.2,0);q(v(51)+.1,'gust',.25,.5);steps(v(51)+1.8,v(51)+3.4,.1,.4,.1);[q(v(53)+.05+.45*i,'thud',.45-.12*i) for i in range(3)];q(v(55),'thud',.25);hammer(w(56,'guilty'));q(w(56,'guilty')+.1,'stamp',.45);[q(v(57)+.1+.1*i,'tock',.18,.1+.05*i,i%4) for i in range(9)];q(w(58,'and the thief')+.1,'whoosh',.35)
# 6
q(v(59),'gust',.3);q(v(59)+1.5,'bell',.10,-.5,-7);q(v(63)+.3,'rustle',.4,.2);q(v(64)+.3,'scratch',.25,.2);q(v(65),'tock',.35,.3,-3);q(v(66)+.6,'down',.2,.3);q(v(67)+.6,'ok',.25,.3);steps(v(68)-.3,v(68)+1.3,.12,-.5,0);q(w(69,'fake'),'stamp',.5,.3);[q(w(69,'five')-.1+.13*i,'tock',.25,-.4+.2*i,i) for i in range(5)];hammer(w(71,'but it')+.5);q(v(72)+.3,'rustle',.3,.2)
# 5
steps(v(73)+1.1,v(73)+3.9,.12,-.1,.7,.35);q(w(73,'robbed'),'stamp',.45);q(v(74),'swish',.35,.2);q(v(76)+.1,'splash',.25);q(w(76,'and he'),'stamp',.5);q(v(77),'whoosh',.45,.3);steps(v(78),v(78)+2.2,.12,-.5,0);q(w(79,'and they')+.1,'bell',.15,.5);[q(x,'chip',.12,p) for x,p in((v(80)+.8,-.4),(v(80)+2.1,.2),(v(81)+.7,-.4),(v(84)+.5,-.4),(v(84)+1.4,-.4))];q(v(82)-.1,'swell',.3);q(v(83)+.1,'up',.22);q(w(83,'because'),'tock',.4)
steps(w(84,'and walks')-.2,ve(84)+.6,.14,-.4,.5);q(v(85),'crack',.35,.5);q(v(85)+.15,'bell',.2,.5);steps(w(85,'and he')-.6,w(85,'and he')+1.,.16,.6,.3,.35);q(w(86,'and later'),'stamp',.45,-.2);q(w(87,'he blamed'),'whoosh',.3,.2);q(w(87,"and the friend's"),'plop',.45,.3);q(w(87,"and the friend's")+.3,'flame',.22,.3)
# 4
q(v(88),'bell',.14,-.5);q(v(89)+.2,'rustle',.35);q(v(90),'down',.2);q(v(92)-.05,'pop',.45);[q(v(94)+.4+.14*i,'tock',.18,.3,i) for i in range(6)];[q(v(95)+.05*i,'tock',.2,-.4+.1*(i%8),i%6) for i in range(16)];q(v(97)+.2,'gust',.2,.4);q(w(97,"there's a")+.9,'rustle',.35);q(v(98),'down',.2);q(w(99,'and now')+.1,'swish',.3,.2);q(w(101,'the main'),'rumble',.35);q(w(101,'the main')+.6,'thud',.5)
# 3
q(v(102)-.1,'puff',.35);train(v(102),w(103,'robbers')-.2,.14);q(w(103,'robbers')+.3,'puff',.45);steps(w(103,'robbers')+.2,w(103,'robbers')+2.,.12,.6,.1,.35);q(w(103,'robbers')+1.6,'crack',.35,-.3);[q(v(104)+.25*i,'thud',.3,-.3) for i in range(3)];[q(w(106,'because')+.25*i,'ok',.16,.3) for i in range(3)];steps(v(107),v(107)+2.,.1,-.5,-.1);steps(v(108)-.3,v(108)+1.3,.1,.6,.3);[q(w(109,'Fahy')+.2+.22*i,'rustle',.18) for i in range(4)];q(v(112)+.2,'whoosh',.3,.4);hammer(v(115)+.5);q(w(115,'and he got'),'stamp',.35);q(w(117,'he was')+.05,'shutter',.4,.2)
# 2
q(v(118),'gust',.35);steps(v(119),v(119)+1.4,.10,.4,0.);q(w(119,'and the'),'swell',.35);q(v(120)+.2,'thud',.7);q(v(120)+.25,'rumble',.3);steps(v(123)+.2,v(123)+2.6,.10,-.4,.5);q(w(124,'and there'),'ice',.25);q(v(125),'tock',.3);q(w(126,'and that')+.2,'rustle',.3);q(v(127)-.05,'splash',.35);q(v(127)+.8,'bubbles',.3);q(v(130)+.2,'gust',.25,.5);q(v(131)-.1,'splash',.35);q(v(131)+1.2,'bubbles',.35);q(v(131)+2.7,'bubbles',.3,.2);q(v(132)+.3,'splash',.5,.1);q(v(132)+.9,'trickle',.35,.1);q(v(133),'ok',.3)
# 1
train(v(134),v(135)+1.6,.12);[q(v(136)+.1+.12*i,'pop',.3,-.3+.3*i,i) for i in range(3)];train(v(137),v(137)+1.8,.12);q(w(137,'to people'),'gust',.3);q(w(137,'and they'),'tock',.35,-.3);[q(w(138,n),'pop',.4,p) for n,p in(('Seattle',-.5),('Spokane',-.3),('Saint',.4))];q(v(140)+.4,'swish',.3);q(v(141),'tock',.35);[q(v(142)+.3+.7*i,'rustle',.3,-.3) for i in range(3)];steps(v(143)-.2,v(143)+1.,.14,.6,.3);q(v(144),'whoosh',.25)
q(w(145,'and he got')+.3,'crack',.3,.1,-5);q(v(147)+.4,'clock',.25);[q(v(i),'clock',.45,-.4) for i in(148,149,150,151)];train(v(146),v(151),.07)
steps(v(152)-.2,v(152)+1.8,.16,.6,0,.42);q(w(152,'and one')+.5,'rustle',.4,-.4);q(w(152,'and one')+1.2,'rustle',.35,-.4);[q(v(153)+.15+.5*i,'scratch',.12+.05*i,.4,-14) for i in range(4)];q(v(154)-.25,'crack',.5,.3,-5);q(v(154)-.1,'whoosh',.5,.3);q(v(154)+.05,'stamp',.5)
train(v(155),w(155,'and at a')-.1,.12);steps(w(155,'and at a'),v(156)+1.6,.12,.5,-.3);q(v(156)+.3,'thud',.3);q(v(158),'pop',.4,.3);q(v(158)+.4,'scratch',.18,.3,-12)
# close
[q(v(159)-.15+.05*i,'tock',.18,-.4+.2*(i%5),i%5) for i in range(10)];[q(v(i),'pop',.35,p) for i,p in((160,.0),(161,-.4),(162,.2))];q(v(164)+.1,'whoosh',.3);q(v(164)+.8,'scratch',.2,.3,-14);q(v(164)+1.3,'scratch',.2,.3,-14)
# quiet nature under the scenes: (scene, how strong)
WIND=[('nighttrain',.8),('marbury',.3),('farmer',.5),('ondesk',.3),('rondout',.4),('studies',.4),('melcroft',.8),('snowtrail',.8),('lake',.9),('team',.6),('upit',.6),('again',.6),('clothes',.5),('howto',.3),('inside_',.3),('comein',.25)]
RAIN=[]
WATER=[('below',.4),('team',.3),('upit',.4)]
def cues(T0):return L+END
import ending
_e=ending.start(ve(164)+.9+.2+ending.JOIN)
END=[(_e+.05,'whoosh',.6,0.,0),(_e+.35,'stamp',.5,0.,0),(_e+ending.JOIN+.3,'pop',.7,0.,0),(_e+ending.JOIN+.8,'swish',.4,-.4,0),(_e+ending.JOIN+1.,'swish',.4,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
