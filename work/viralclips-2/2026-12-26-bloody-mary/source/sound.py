exec(open('src/sfx.py').read())
music(558,'dark',.35,0)
drone([(0,.18),(C['name'],.3),(C['story'],.24),(C['versions'],.07),(C['ghost'],.27),(C['women'],.07),(C['spread'],.12),(C['origin'],.06),(C['noev'],.02),(C['setup'],.14),(C['dark'],.26),(C['last'],.3),(C['end']-.7,0),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('versions','origin')]
for q0,q1 in((0,C['versions']),(C['noev'],C['setup']),(C['dark'],C['end']-.4)):
    tt=q0+.5
    while tt<q1:drip(tt,.12);tt+=1.43
creak(at('open','something')-.2,1.2,34,58,.45);swell(at('open','something')-.3,1.6,.09);swell(C['name']+.2,1.8,.12);thud(at('name','Bloody')+.05,1.3,45,6);breath(C['story']+.6,.08,1.3);breath(C['story']+2.2,.08,1.3)
def says(a,g=.3):whisper(a,.5,g);tone(a+.08,.32,g*.05,235,205)
[says(at('story','and repeat')+.1+i*.5,.45+i*.05) for i in range(3)];swell(at('story','a face')-.4,2.2,.14);bow(at('story','a face')+.2,2,.022,311,294,5)
[page(C['versions']+.15+i*.35,.4) for i in range(4)];whisper(C['ghost']+.3,1.8,.5);breath(C['ghost']+1.2,.07,1.3);[thud(C['women']+.25+i*.4,.8,130,16) for i in range(3)];whisper(C['spread']+.3,1.4,.4);murmur(C['spread']+1.2,1.2,.15);[tick(at('spread','and later')+i*.12,2.4,1700+i*90) for i in range(7)]
[scr(C['origin']+.25+i*.3,.24,.22) for i in range(5)];thud(at('noev','that the')+.25,1.1,112,15);[thud(C['setup']+.25+i*.6,.9,60-i*4,8) for i in range(3)]
[breath(C['dark']+.6+i*1.5,.07+.008*i,1.3) for i in range(4)];hb=C['dark']+.4
while hb<C['last']-.4:thud(hb,.7,48,9);thud(hb+.22,.45,44,9);hb+=1.05
bow(C['dark']+2.5,3.5,.014,294,277,5);creak(C['last']+.3,1.5,28,52,.6);swell(C['last']+1,1.6,.08)
done('dark')
