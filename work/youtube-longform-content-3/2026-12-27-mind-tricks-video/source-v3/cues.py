"""moments in this video that get their own sound: (second in the VOICE's time, sound, gain, pan, pitch). No sound with the marks in #7, and nothing that hints at the visitor in #1."""
from base import v,wd,ve
import runpy,gym,b1,b2,b3
L=[];w=wd
def q(T,n,g=.6,p=0.,k=0):L.append((T,n,g,p,k))
def pop(T,n,d,g=.2):[q(T+d*i,'pop',g,-.4+.8*i/max(1,n-1),i%6) for i in range(n)]
# opening
q(v(3),'nope',.3);q(v(4),'pop',.4,.3);q(v(5)-.1,'swell',.35);pop(w(5,'fool you')-.05,10,.09);[q(v(6)+.7+.25*i,'shimmer',.16,-.4+.27*i) for i in range(4)];q(v(7)+1.2,'unpop',.4,.3);q(v(8)-.1,'stamp',.6,-.2);q(w(11,'the point'),'ok',.4,-.3);q(w(12,'is yours'),'ok',.4,.3,4)
# 10
pop(v(14),12,.09);q(v(16),'bell',.2);pop(v(19)-.1,12,.09);q(v(21),'bell',.2);q(v(22)+.1,'down',.3);q(v(23)+.2,'swish',.3,-.3);q(w(23,'pushes'),'whoosh',.45);q(w(23,'pushes')+.4,'thud',.5,.3);q(v(25)+.4,'up',.25);q(v(26)+.3,'up',.3,0,3)
# scores
for n,i in((10,27),(8,48),(7,57),(6,71),(4,100),(3,110),(2,121),(1,145)):q(v(i)+.6,'coin' if 0 else 'chime',.28)
for i in(37,87):q(ve(i)+1.1,'chime',.28)
# 9 and 8
q(b1.MV[0],'swish',.35);q(b1.MV[1],'whoosh',.35);q(b1.MV[2],'tock',.5);q(v(34),'ok',.35);q(v(35)+.2,'swish',.3);q(v(38),'tock',.35,-.3);q(v(39),'tock',.35);q(b1.BR,'whoosh_long',.4);q(b1.BR+1.6,'ok',.35);q(v(45)+.4,'swish',.3);q(w(46,'corrects'),'shimmer',.25)
# 7
q(v(53)+1.35,'stamp',.45);q(v(54),'ok',.35);q(v(56),'swish',.3);q(w(56,'and scientists'),'tock',.3,-.3);q(w(56,'and scientists')+.8,'tock',.3,.3,3)
# 6
q(v(61),'puff',.35);q(v(63)-.1,'tock',.35);q(b2.OUT6,'whoosh',.25);q(v(70)+.4,'shimmer',.3,.3)
# 5
q(v(73),'swish',.35);q(v(76)+.4,'whoosh',.3,.3);q(w(76,'and hold'),'swish',.3);q(v(77)+.3,'thud',.3,.2);q(v(80)+.9,'unpop',.4,.3);q(v(81)+.1,'swell',.3);q(w(83,'there'),'tock',.4,.1);q(w(83,'the nerve'),'whoosh',.3,.4);q(v(85),'nope',.25);q(w(85,'fills the gap'),'shimmer',.3,-.3);q(v(87),'whoosh',.35,.3)
# 4 and 3
q(v(88)-.1,'whoosh_long',.25);q(v(92)-.15,'gust',.25);q(w(99,'the other way'),'whoosh',.4,-.3);q(v(105),'stamp',.45,.1);q(v(106),'ok',.35);q(v(109),'whoosh',.3);[q(w(109,'so you')+.72*i,'tick',.35,(-.6,-.2,.4,-.1,.4,.6)[i]) for i in range(6)]
# 2
q(v(113),'shimmer',.2);q(v(117),'ok',.35);q(w(119,'can fade'),'down',.22);[q(v(120)+.25+.55*i,'tick',.25) for i in range(9)]
# 1: throws and catches of both teams sound alike
q(v(127),'tock',.4);q(ve(128)+.05,'bell',.25)
def court(T0,a,b,g):
    for k in 'yb':
        for s,i,j in gym.PASS[k]:
            for t,n,h in((s,'swish',.5),(s+gym.PD,'thud',1.)):
                if a<=t<b:q(T0+t-a,n,g*h,(gym.wx(k+str(j if n=='thud' else i),t)-960)/1400,2 if k=='y' else -2)
court(b3.C1,0,20,.24);court(b3.R1,b3.RS,20,.16)
q(v(129),'bell',.25);q(w(131,'fourteen'),'stamp',.55);pop(w(131,'fourteen'),14,.05,.16);q(v(133),'chime',.3);q(w(135,'penguin')-.05,'pop',.7);q(w(135,'penguin')+.5,'swish',.35,-.2);q(w(140,'a gorilla suit'),'thud',.6,.3);[q(w(141,'about half')+.06*i,'tock',.25,-.4+.2*(i%5),i%4) for i in(1,3,4,6,8)];q(w(142,'nothing wrong'),'ok',.4,.3);q(w(143,'left it out')-.5,'whoosh',.35,-.3);q(v(144),'down',.25)
q(v(146),'swish',.35);[q(v(146)+.17*i,'tick',.2) for i in range(16)];q(w(148,'and be honest'),'pop',.5);q(v(149)+.3,'swish',.3);q(w(149,"and don't"),'nope',.25)
WIND=[('friend',.2)]
RAIN=[]
WATER=[]
def cues(T0):return L+END
import ending
_e=b3.SH[-1][0]
END=[(_e+.05,'whoosh',.6,0.,0),(_e+.35,'stamp',.5,0.,0),(_e+ending.JOIN+.3,'pop',.7,0.,0),(_e+ending.JOIN+.8,'swish',.4,-.4,0),(_e+ending.JOIN+1.,'swish',.4,.4,0)]
INTRO=runpy.run_path('../f5/cues.py')['INTRO']
