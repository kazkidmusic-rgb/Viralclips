exec(open('src/sfx.py').read())
music(548,'dark',.5,-1)
drone([(0,.13),(C['outline'],.08),(C['name'],.12),(C['ideas'],.05),(C['decades'],.16),(C['release'],.02),(C['next'],.15),(C['not'],.04),(C['exist'],.1),(C['doesnt'],.03),(C['last'],.09),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('outline','release','exist','last')];murmur(1.2,3.4,.2);clock(.5,C['outline']-.2,.55);typew(C['outline']-.3,0) if False else None
[page(C['outline']+.6+i*.5,.5) for i in range(3)];typew(at('name','Operation'),9,.1,.45);bell(at('name','Operation')+1,72,.03)
[creak(C['ideas']+.2+i*.8,.5,70,110,.3) for i in range(3)];thud(C['ideas']+1.2,.6,90,10);F=at('ideas','and false');static(F-.1,.25,.1);murmur(F+.1,2,.25);[tick(F+i*.055,.5,1800) for i in range(int((C['decades']-F)/.055))]
door(C['decades']-.15,.55,.9);thud(C['decades']+.5,1.3,60,9);clock(C['decades']+.7,C['release']-.3,.9,.25);creak(C['release'],.8,45,80,.5);[page(C['release']+.9+i*.4,.45) for i in range(3)];swell(C['next']+.2,2,.07);beat(C['next']+.6,.8);beat(C['next']+1.5,.8)
N0=at('not','was not');whoosh(N0+.1,.4,.4);thud(N0+.44,1.6,85,10);thud(N0+.47,.9,170,20);clock(C['exist']+.1,C['doesnt']-.1,.6);bell(C['doesnt']+.85,76,.04);bell(C['doesnt']+1.1,79,.04);whisper(C['doesnt']+1.4,1.1,.12);thud(at('last','anything')+.2,1.2,110,16)
done('dark')
