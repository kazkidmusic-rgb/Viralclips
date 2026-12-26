exec(open('src/sfx.py').read())
music(564,'dark',.4,0)
drone([(0,.12),(C['keepers'],.05),(C['nobody'],.13),(C['deserted'],.22),(C['inside'],.12),(C['outside'],.14),(C['inquiry'],.2),(C['never'],.03),(C['later'],.06),(C['haunt'],.2),(C['three'],.1),(C['last'],.14),(at('last','Then')+2.1,0),(D,0)])
waves([span('open',.45),span('nobody',.35),span('deserted',.4),span('inside',.1),span('outside',.6),span('inquiry',.6),span('never',.3),span('haunt',.45),span('three',.35),span('last',.18)])
wind([(0,.4),(C['keepers'],.05),(C['nobody'],.4),(C['deserted'],.5),(C['inside'],.2),(C['outside'],.5),(C['inquiry'],.5),(C['never'],.2),(C['later'],.02),(C['haunt'],.55),(C['three'],.35),(C['last']+1.5,.15),(C['end'],.0),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('keepers','later')];horn(1.3,2,.1,92);[gull(t) for t in(3.2,4.6,C['nobody']+2.6,C['outside']+2.4)];[thud(C['keepers']+.2+i*.35,.7,130,18) for i in range(3)]
steps(C['nobody']+.2,4,.4,.35);[(tone(C['deserted']+.3+i*.42,.35,.02,620-i*35),thud(C['deserted']+.3+i*.42,.6,180,24)) for i in range(4)];clock(C['inside']+.2,C['outside']-.2,1,1);creak(C['inside']+1,1.2,28,44,.4);creak(at('outside','investigators')+.1,1.2,80,130,.5)
[boom(t,.8) for t in(C['outside']+1.6,at('inquiry','by a large')+.2)];swell(at('inquiry','had probably'),3,.16);whoosh(at('inquiry','by a large')-.6,1.8,.5);bell(C['never']+.4,55,.07);scr(at('later','that were')+.1,2.2,.26);[page(C['later']+.4+i*.4,.3) for i in range(4)]
bow(C['haunt']+.5,1.8,.014,262,247,4);[(tick(C['last']+.93+i*.63,2.4,600),whoosh(C['last']+.93+i*.63,.4,.3)) for i in range(3)]
done('dark')
