exec(open('src/sfx.py').read())
music(521,'dark',.54,-2)
drone([(0,.1),(C['aboard'],.1),(C['vanished'],.17),(C['monsters'],.2),(C['feared'],.07),(C['nobody'],.2),(C['survived'],.02),(C['ten'],.13),(C['end'],.01),(D,0)])
waves([span('open',.5),span('name',.5),span('aboard',.2),span('nofight',.14),span('vanished',.35),span('lifeboat',.4),span('monsters',.55),span('feared',.45),span('never',.55),span('nobody',.25),span('survived',.45),span('ten',.35)])
wind(gate([span('open',.16),span('vanished',.2),span('lifeboat',.18),span('never',.2),span('nobody',.22),span('ten',.12)]))
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('name','nofight','lifeboat','feared','survived')]
[creak(x,1.1,16,24,.32) for x in(1.8,4.2,C['name']+.5,C['aboard']+.4,C['nofight']+.6,C['vanished']+.4,C['vanished']+2,C['lifeboat']+.9,C['never']+1,C['survived']+.8)]
gong(2.6,64,.07);gong(C['name']+1.3,64,.08)
steps(C['aboard']+.1,5,.45,.6,80);creak(C['aboard']+2.2,1.2,28,18,.35);[drip(C['aboard']+3+i*1.1,.12) for i in range(3)]
[creak(C['vanished']+.3+i*.8,.5,40,60,.18) for i in range(4)];whisper(C['vanished']+.8,2.2,.1)
creak(C['lifeboat']+.2,.9,34,24,.35);thud(C['lifeboat']+.8,.8,75,12)
growl(C['monsters']+.3,2.6,.4,38);bow(C['monsters']+.5,2.3,.02,370,392,5);whisper(C['monsters']+3,2,.16);tone(C['monsters']+3.1,1.8,.03,620,560,.05)
fire([(C['feared']+.2,C['feared']+2.2,.05)]);thud(C['feared']+.8,.8,60,9);[whoosh(C['feared']+2+i*.7,.5,.4) for i in range(4)]
gong(C['nobody']+.2,57,.09);[gull(C['survived']+x) for x in(.3,1.7)];[bell(C['ten']+.3+i*.22,81-(i*2)%9,.028) for i in range(10)]
done('dark')
