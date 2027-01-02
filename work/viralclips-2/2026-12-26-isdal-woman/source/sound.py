exec(open('src/sfx.py').read())
music(536,'sad',.56,-3)
drone([(0,.12),(C['trace'],.05),(C['hotels'],.03),(C['things'],.08),(C['spy'],.17),(C['police'],.08),(C['doubt'],.13),(C['later'],.03),(C['last'],.07),(C['end'],.01),(D,0)])
wind([(0,.25),(.6,.45),(C['trace'],.04),(C['spy'],.15),(C['police'],.03),(C['doubt'],.45),(C['later'],.02),(at('last','while'),.1),(C['end'],.05),(D,0)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('trace','things','later')]
[crunch(.8+i*.45,.35) for i in range(9)];scr(C['trace']+.2,1.8,.1);[tick(C['trace']+.3+i*.5,1.5,1000) for i in range(4)];tick(C['strange']+.3,3,1500);creak(C['strange']+.5,.7,60,90,.4)
[(bell(C['hotels']+.1+i*1.35,88,.09),scr(C['hotels']+.35+i*1.35,.5,.22)) for i in range(3)];page(C['things']+.7,.5);[scr(C['things']+.8+i*.35,.2,.14) for i in range(5)];clock(C['things']+2.6,C['spy']-.3,.6)
steps(C['spy']+.1,9,.42,.6,95);bow(at('spy','some people'),2.4,.014,349,330,4);swell(at('spy','some people'),2,.05);thud(C['police']+1,1.1,80,12);clock(C['police']+.2,C['doubt']-.2,.6)
[page(C['later']+.3+i*.9,.35) for i in range(3)];motor(C['last']+.2,at('last','while')-C['last']-.3,.05,70)
def train(a,b):
    while a<b:[thud(a+x,.28,150,30) for x in(0,.16)];a+=.62
train(C['last']+.3,at('last','while')-.3);tone(C['last']+.3,.9,.03,620,600,.02);bell(at('last','while')+.4,67);bell(at('last','while')+1.4,64)
done('sad')
