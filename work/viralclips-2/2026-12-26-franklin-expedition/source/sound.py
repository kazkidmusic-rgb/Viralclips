exec(open('src/sfx.py').read())
music(545,'sad',.5,-3)
drone([(0,.08),(C['men'],.05),(C['none'],.17),(C['search'],.12),(C['inuit'],.08),(C['science'],.19),(C['missing'],.1),(C['found'],.17),(C['wow'],.12),(C['but'],.17),(C['last'],.13),(C['end'],.01),(D,0)])
wind([(0,.35),(C['mission'],.05),(C['men'],.25),(C['none'],1),(C['search'],.7),(C['inuit'],.6),(C['science'],.4),(C['missing'],.65),(C['found']-.05,.5),(C['found']+.1,.01),(C['last']-.05,.01),(C['last']+.2,.75),(C['end'],.05),(D,0)])
waves([span('open',.35),span('men',.3)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('mission','search','inuit')];gong(1.1,67,.05);gong(3,67,.04);[creak(.8+i*1.7,1.1,60,90,.35) for i in range(3)]
scr(C['mission']+.8,2,.16);bell(C['mission']+2.9,74,.04);murmur(C['men']+.1,2,.3);gong(C['men']+.2,72,.05);gong(C['men']+.55,72,.05)
[creak(C['none']+.1+i*.7,1,30+i*4,46,.6) for i in range(3)];crack(C['none']+1,.8);crack(C['none']+1.8,.6);gong(C['none']+.4,50,.09)
[crunch(C['search']+.2+i*.42,.5) for i in range(10)];[crunch(C['inuit']+.2+i*.36,.4) for i in range(12)];scr(C['inuit']+.3,2.5,.05);[bell(C['science']+.6+i*.9,[60,58,55][i],.045) for i in range(3)]
[tick(C['missing']+.1+i*.1,1.4,1000) for i in range(33)];bubbles([(C['found'],C['last'],.09)]);[breath(C['found']+.5+i*1.7,.07,1.2) for i in range(5)];creak(C['found']+1.5,1.4,34,48,.4);creak(C['but']+.4,1.2,32,44,.4);bell(C['found']+.3,79,.05);bell(C['wow']+.2,76,.05);bell(C['wow']+.5,81,.05)
[crunch(C['last']+.2+i*.5,max(.08,.45-i*.05)) for i in range(10)];gong(C['last']+2.5,67,.03)
done('sad')
