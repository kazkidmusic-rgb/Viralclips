exec(open('src/sfx.py').read())
music(529,'odd',.44,5)
drone([(0,.06),(C['wow'],.02),(C['strong'],.11),(C['civ'],.13),(C['again'],.06),(C['nothing']-.1,.05),(C['nothing'],0),(C['never'],.03),(C['expl'],.11),(C['minute'],.12),(C['quiet'],.03),(C['quiet']+1.6,0),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('last','fasc','never','brev')]
static(.2,3,.05);tone(1.2,2,.035,300,620);tone(3.2,.3,.02,620,300)
[noisebed(bp(nz(D+.1)[:N],900,4200)*(np.sin(2*np.pi*17*T0)>.2),[(C['open']+3.5,C['wow']-.2,.12)])]
scr(C['wow']+.02,.4,.3);[scr(C['wow']+.36+i*.1,.09,.3) for i in range(4)];bell(C['wow']+.7,84,.07);bell(C['wow']+.85,88,.07)
clock(C['last']+.1,C['strong']-.3,1.2);bell(C['strong']-.7,79)
tone(C['strong']+.1,2.8,.05,520,520,.01);static(C['strong'],3.6,.05);murmur(C['fasc'],3,.18);keys(C['fasc']+.2,10,.2,.2)
[tone(C['civ']+.4+i*.5,.35,.035,[520,620,700,620][i],[540,640,720,620][i]) for i in range(4)];static(C['again']+.2,2.4,.07);creak(C['again']+.2,1.4,30,46,.25)
tone(C['nothing']+.3,.9,.012,440,440);[page(C['never']+i*.22,.4) for i in range(6)]
bubbles([(C['expl']+.3,C['expl']+1.5)],.05);[beep(C['expl']+1.8+i*.5,1180,.05,.1) for i in range(3)];scr(C['brev']+.6,.5,.2);clock(C['brev']+1.3,C['minute']-.2,.6)
tone(C['minute']+.1,C['quiet']-C['minute']-1,.05,430,640,.012);static(C['minute']+.1,2.6,.05);wind([(C['quiet']-.8,0),(C['quiet'],.1),(C['end']-1,.03),(D,0)])
done('odd')
