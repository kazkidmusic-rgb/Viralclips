exec(open('src/sfx.py').read())
music(558,'dark',.35,0)
dr(open=.15,dare=.08,story=.25,women=.08,spread=.1,test=.05,dark=.26,brain=.05,last=.28)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('women','test')]
for q0,q1 in((at('open','She lights'),C['dare']),(C['story'],C['women']),(C['dark'],C['brain']),(C['last'],C['end']-.4)):
    tt=q0+.5
    while tt<q1:drip(tt,.12);tt+=1.43
steps(C['open']+.3,4,.38,.4,85);creak(C['open']+.8,1,34,58,.4);tick(at('open','She lights')+.45,3,900);murmur(C['dare']+.1,2.8,.28);breath(C['story']+.2,.08,1.1)
def says(a,g=.3):whisper(a,.7,g);tone(a+.08,.32,g*.05,235,205)
Q=at('story','Bloody Mary');[says(Q+.1+i*1.0,.45+i*.05) for i in range(3)];swell(at('story','a face appears')-.4,2.2,.14);bow(at('story','a face appears')+.2,2,.022,311,294,5)
[thud(C['women']+.25+i*.4,.8,130,16) for i in range(3)];murmur(C['spread']+.3,1.8,.2);whisper(C['spread']+.5,1.2,.3);[tick(at('spread','and on the')+i*.12,2.4,1700+i*90) for i in range(7)];scr(at('test','Not the')+.15,.4,.3)
[breath(C['dark']+.6+i*1.5,.07+.008*i,1.3) for i in range(4)];hb=C['dark']+.4
while hb<C['brain']-.4:thud(hb,.7,48,9);thud(hb+.22,.45,44,9);hb+=1.05
bow(at('dark','becomes a')-.6,2.4,.014,294,277,5);bell(at('brain','and fills')+.6,74,.05);creak(C['last']+.3,1.5,28,52,.6);swell(C['last']+1.6,1.6,.08)
done('dark')
