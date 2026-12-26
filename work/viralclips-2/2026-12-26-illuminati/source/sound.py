exec(open('src/sfx.py').read())
music(553,'dark',.52,2)
drone([(0,.16),(C['found'],.05),(C['ideas'],.05),(C['ban'],.12),(C['name'],.17),(C['control'],.14),(C['symbols'],.05),(C['real'],.03),(C['none'],.09),(C['twist'],.1),(C['last'],.12),(C['end'],.01),(D,0)])
fire([span('open',.45),span('found',.1),(C['last'],C['last']+2,.1)]);crickets([span('open',.08)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('found','symbols','real')]
murmur(.8,2,.22);scr(C['found']+.1,3.4,.14);clock(C['found']+.2,C['ideas']-.2,.4,1);murmur(C['ideas']+.1,2,.2);O=at('ideas','and operated');whisper(O+.2,1.5,.32);page(O+.5,.4)
page(C['ban']+.35,.6);thud(C['ban']+.8,1.1,110,15);door(C['ban']-.1,.4,.8);[tick(C['ban']+1.3+i*.09,3,1600) for i in range(5)];thud(C['ban']+1.35,1.1,70,10)
whoosh(C['name']+.3,1.8,.22);[bell(C['name']+.4+i*.13,60+[0,3,7,10,12,15,12,10,7,3][i],.03) for i in range(10)];swell(C['name']+.6,2,.05);[creak(at('control',w)-.4,.5,80,140,.4) for w in('governments','financial','and the entertainment')]
[tick(C['symbols']+.2+i*.35,2.2,1700) for i in range(4)];[scr(at('symbols','for hidden')-.4+i*.22,.2,.25) for i in range(4)];scr(C['real']+.2,1.3,.18);thud(C['real']+1.25,1.1,120,16);thud(at('none','credible')-.15,1.2,112,15);[crack(at('none','controlling')-.5+i*.08,.25) for i in range(5)]
[tick(at('twist','became')+i*.09,1.8,1500+i*50) for i in range(20)];clock(C['last']+.1,C['end']-.2,.8,1);creak(C['last']+.8,.9,40,60,.35)
done('dark')
