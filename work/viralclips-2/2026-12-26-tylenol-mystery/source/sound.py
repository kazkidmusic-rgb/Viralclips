exec(open('src/sfx.py').read())
music(540,'sad',.55,-2)
drone([(0,.05),(C['seven'],.15),(C['product'],.04),(C['found'],.1),(C['recall'],.12),(C['trust'],.08),(C['seal'],.01),(C['never'],.14),(C['mark'],.02),(C['end'],0),(D,0)])
scr(0,1.1,.09);creak(.5,.5,90,140,.3)
def pills(a,g=.5,n=9):
    for i in range(n):tick(a+R.random()*.35,g*2,1500+R.random()*2600)
pills(at('open','bought')+.4);bell(at('open','bought')+.2,84,.05);[bell(at('seven','seven')+i*.13,60+[0,3,7,12,7,3,0][i],.045) for i in range(7)];thud(C['seven']-.05,1,48,7);fire([span('seven',.1)])
[bell(C['product']-.2+i*.13,[67,72,76,79][i],.06) for i in range(4)];static(C['product']-.35,.2,.1);pills(C['found']+.3,.4);thud(at('found','had been')+.1,1.1,70,10);bow(at('found','had been'),2,.013,349,330,4)
siren(C['recall']+.1,at('recall','a nationwide')-C['recall']+.6,.055);[thud(at('recall','a nationwide')+.5+i*.4,.6,120,20) for i in range(5)];[pills(at('recall','a nationwide')+.55+i*.4,.3,5) for i in range(4)]
clock(C['trust']+.2,C['seal']-.2,.7);pills(at('trust','whether')+.2,.25,4);scr(at('seal','accelerating')+.1,2,.22);thud(at('seal','accelerating')+2.25,.9,120,18);bell(at('seal','accelerating')+2.3,79)
[scr(at('never','was never')+i*.25,.2,.2) for i in range(4)];[tick(C['mark']+.6+i*.12,1.8,1200+i*90) for i in range(10)]
crack(at('last','with a')+.15,.5);scr(at('last','with a')+.1,.9,.2);pills(at('last','with a')+1.3,.35,6);tick(at('last','shaped by')+.1,2,900)
[scr(C[k],.35,.045) for k in('product','found','trust','seal','mark','last')]
done('sad')
