"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch). Every riddle ends with three ticks."""
from base import v,wd,ve
import runpy
L=[];w=wd
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
def steps(a,b,g=.12,p0=-.4,p1=.4,d=.5,k=5):
    n=int((b-a)/d)
    for i in range(n):q(a+i*d,'thud',g,p0+(p1-p0)*i/max(1,n-1),k)
for i in(10,22,33,45,54,65,78,92,103,120):[q(ve(i)+.35+j,'clock',.42,.3,j*2) for j in range(3)]
# opening: heavy steps of something big
steps(v(0)-.4,v(2)-.3,.5,-.6,.1,.75,-7);q(w(1,'a mouth')+.3,'down',.3);steps(v(2),v(4),.32,0,.2,.75,-7);q(v(4)+.1,'rustle',.4);q(w(4,'inside'),'swell',.35)
[q(v(6)+.1*i,'tock',.22,-.4+.2*(i%5),i%5) for i in range(9)]
# 10
q(v(11)-.1,'ding',.35);q(w(13,'onto')+.36,'crack',.55);q(w(13,'onto')+.36,'pop',.4);q(w(14,'and the drink'),'glug',.35);q(w(16,'left'),'ok',.25,-.5);q(w(16,'right'),'ok',.25,.5)
# 9
[q(v(i),'pop',.35,p) for i,p in((19,-.4),(20,0),(21,.4))];q(v(23)-.05,'flap',.5);q(v(23)+.5,'flap',.35);q(v(25)+.4,'ok',.2);q(w(26,'exactly')+.1,'swell',.25);q(w(28,'so you'),'thud',.35);q(w(28,'pull')+.4,'nope',.4);[q(w(29,'and close')+.22*i,'tock',.45,-.2+.2*i,2*i) for i in range(3)];q(v(30),'flap',.3)
# 8: bumps, then smooth
[q(v(31)+.2+.62*i,'thud',.42,-.3+.1*(i%6),(-4,-6)[i%2]) for i in range(17)];q(v(34)-.05,'whoosh',.5);q(v(35)+.1,'pop',.3);q(w(36,'one side'),'ok',.3);q(v(38),'swish',.35);q(v(38)+1.,'swish',.3,.3);[q(v(40)+.18*i,'chip',.16,-.3+.08*i) for i in range(8)];q(w(41,'upside'),'whoosh',.35);[q(v(42)+1.+.8*i,'swish',.14) for i in range(6)]
# 7: the cable
q(v(43)+.1,'glint',.3);q(v(44)+.1,'swipe',.35);q(v(46)-.05,'up',.35);q(v(46)+.8,'down',.3);q(v(48)+1.2,'swipe',.3);q(w(48,'and everybody'),'nope',.3);q(w(49,'one ear')-.1,'swipe',.35);q(w(49,'one ear')+.2,'down',.35);[q(v(50)+1.5+.8*i,'pop',.3,-.4+.4*i) for i in range(3)];q(w(51,'Monty'),'swell',.3)
# 6: hush
q(v(52),'shimmer',.18);q(v(55)-.05,'tock',.55,0,-6);q(w(55,'hidden'),'tock',.4,0,2);q(v(58)+1.,'flap',.18);[q(v(59)+.8+.12*i,'tick',.16,0,i%3) for i in range(22)];[q(v(61)+.2*i,'flap',.12,.1*(-1)**i,6) for i in range(14)];q(v(62)+.3,'shimmer',.25)
# 5: the ship
q(v(63)-.2,'thunder',.35);q(v(63)+1.5,'gust',.4);q(w(64,'and it has'),'tock',.3,0,-8);q(v(66)-.05,'ding',.4);[q(v(66)+.3+.42*i,'tock',.30,(-.15,.15)[i%2],-9) for i in range(17)];[q(v(68)+.4+.3*i,'chip',.25,.3) for i in range(6)];[q(v(69)+.2+.45*i,'tock',.28,0,-9) for i in range(8)];[q(w(70,'and the horse')+.34*i,'tock',.34,0,-9) for i in range(8)];q(v(71),'splash',.4);q(w(72,'support'),'swipe',.35);q(v(73)+.3,'rustle',.3);q(v(74)+1.5,'up',.25);q(w(75,'granted'),'stamp',.5);[q(w(76,'jogged')+.38*i,'tock',.24,-.2+.03*i,-9) for i in range(10)]
# 4: water
q(v(77),'pop',.3);q(v(79)-.1,'splash',.55);[q(v(80)+.7*i,'plop',.28,-.2+.08*i) for i in range(5)];q(w(83,'and it just'),'trickle',.35);q(w(83,'so you'),'nope',.25);q(v(85)+.1,'tock',.4);q(w(86,'and it digs'),'splash',.45,-.2);q(w(87,'and it floats'),'swish',.4,.2);[q(v(88)+.2+.7*i,'plop',.28,.2*(-1)**i) for i in range(4)];q(w(89,'kite'),'gust',.5);q(w(89,'kite')+.1,'flap',.5,.3)
# 3: wag
[q(v(91)+.1+.45*i,'swish',.32,.3*(-1)**i) for i in range(4)];q(v(93)-.05,'chime',.35);q(v(93)+.4,'shimmer',.25);[q(v(93)+1.+.45*i,'swish',.28,.3*(-1)**i) for i in range(4)];q(w(96,'thoughts'),'chime',.3);[q(w(97,'while')+.1+.31*i,'swish',.3,.3*(-1)**i) for i in range(8)];q(v(98),'rustle',.35);q(w(99,'the patent'),'nope',.25)
# 2: rope and branch
[q(v(102)+1.5*i,'mar' if 0 else 'crack',.10,-.2,-12) for i in range(2)];q(v(104)-.05,'whoosh',.45,-.3);[q(v(104)+1.35*(i+1),'swish',.26,.35*(-1)**i) for i in range(8)];q(w(105,'was granted'),'stamp',.45);q(v(107),'ok',.35);q(w(109,'"with'),'pop',.35);q(w(109,'shout'),'gust',.4);[q(w(109,'shout')+.7*i,'whoosh',.25,.4*(-1)**i) for i in range(3)];q(v(111)+.3,'rustle',.3);q(w(112,'in trouble'),'down',.4);q(v(113),'up',.35);q(w(115,'it cancelled')+1.05,'stamp',.8);[q(w(115,'it cancelled')-.1+.22*i,'scratch',.35) for i in range(4)];[q(w(116,'and there')+.12*i,'unpop',.25,.3,-i) for i in range(6)]
# 1: heavy steps, then the side opens
steps(v(117)-.4,v(117)+2.2,.55,-.6,.1,.75,-7);q(w(118,'a mouth')+.2,'down',.35);q(v(119)+.1,'swell',.3);q(v(121)-.12,'swipe',.6);q(v(121)+.1,'fanfare',.35);q(v(122)+.1,'pop',.4);q(w(123,'in the front'),'tock',.35,.3);q(w(123,'and one'),'tock',.35,-.3);q(v(124)+.3,'thud',.3);q(v(126)-.05,'nope',.45);steps(v(127)+.3,v(130)-.4,.2,-.1,.1,.62,-5);q(w(131,'to turn'),'swish',.35,.4);q(w(132,'you squeeze')+.3,'crack',.35,-.3);q(w(132,'you squeeze')+.35,'down',.3,.3);q(w(133,'for the'),'bell',.3,.3);q(w(134,'they watch'),'beep',.3);q(w(135,'from a small'),'beep',.25,.4)
q(v(136),'swell',.35);steps(v(137),w(137,'looks'),.5,-.5,.0,.62,-7);q(w(137,'and opens'),'thunder',.5);q(w(137,'and opens')+.4,'party',.35);q(v(138)+.1,'swipe',.45);steps(w(138,'somebody'),ve(138),.16,-.1,.1,.62,-5);q(w(138,'and squeezing')+.3,'crack',.35)
# close
[q(v(139)+.07*i,'pop',.22,-.4+.2*(i%5),i%5) for i in range(10)];q(v(140),'rustle',.35);q(w(141,'drew it'),'scratch',.35,-.5);q(w(141,'wrote it'),'scratch',.35,-.2);q(w(141,'sent it'),'whoosh',.35,.2);q(w(141,'and a patent')+.2,'stamp',.7,.4);[q(v(142)+.45*i,'tick',.25) for i in range(5)];q(v(143)+.3,'pop',.35)
# quiet nature under the scenes: (scene, how strong)
WIND=[('comb',.3),('parts',.3),('square',.4),('road_',.4),('swing_',.4),('side',.4),('playground',.4),('nothing',.4),('kite',.7)]
RAIN=[]
WATER=[('storm',1.),('rough',.8),('atlantic',.6),('lakew',.7),('slide',.7),('paddle',.6),('poles',.7),('kite',.6),('tread_',.3),('manger',.3)]
def cues(T0):return L+END
import ending
_e=ending.start(ve(143)+.9+.2+ending.JOIN)
END=[(_e+.05,'whoosh',.6,0.,0),(_e+.35,'stamp',.5,0.,0),(_e+ending.JOIN+.3,'pop',.7,0.,0),(_e+ending.JOIN+.8,'swish',.4,-.4,0),(_e+ending.JOIN+1.,'swish',.4,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
