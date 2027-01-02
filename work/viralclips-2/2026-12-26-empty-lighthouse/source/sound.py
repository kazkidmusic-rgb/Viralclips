exec(open('src/sfx.py').read())
music(564,'dark',.4,0)
dr(open=.12,ship=.12,nobody=.15,inside=.14,outside=.14,inquiry=.18,never=.03,later=.06,haunt=.2,last=.14)
waves([span('open',.35),span('ship',.4),span('nobody',.3),span('inside',.08),span('outside',.6),span('inquiry',.45),span('never',.3),span('haunt',.45),span('last',.4)])
wind([(0,.35),(C['ship'],.35),(C['nobody'],.4),(C['inside'],.2),(C['outside'],.5),(C['inquiry'],.12),(at('inquiry','The men went'),.5),(C['never'],.2),(C['later'],.02),(C['haunt'],.55),(C['last'],.35),(C['end'],.0),(D,0)])
scr(0,1.1,.09);scr(C['later'],.35,.045);O=at('open','Then the');tick(O+.35,3.2,500);whoosh(O+.35,.5,.4);horn(at('ship','A ship')+.1,2,.1,92);[gull(t) for t in(C['ship']+.6,C['ship']+2.2,C['nobody']+2.6)]
steps(C['nobody']+.2,5,.4,.35);swell(at('nobody','No answer')-.2,1.6,.08);tone(at('inside','The clock')+.1,1.6,.014,196,185,3);thud(at('inside','The clock')+.05,.9,70,9);creak(C['inside']+.3,1.2,28,44,.5);breath(at('inside','But all')+.4,.06,1.2);creak(at('outside','a storm')+.1,1.2,80,130,.5);boom(C['outside']+1.2,.7)
page(C['inquiry']+.3,.5);steps(at('inquiry','The men went'),5,.36,.35);W=at('inquiry','Then a huge');swell(W-.6,2.4,.16);whoosh(W-.4,1.8,.5);boom(W+.9,.9);bell(C['never']+.4,55,.07);scr(at('later','But those')+.1,1.9,.26);[page(C['later']+.4+i*.4,.3) for i in range(4)]
bow(C['haunt']+.3,1.8,.014,262,247,4);NN=at('last','And then');tick(NN,3.2,500);whoosh(NN,.5,.4)
done('dark')
