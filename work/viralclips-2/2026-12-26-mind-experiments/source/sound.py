exec(open('src/sfx.py').read())
music(519,'dark',.55,-2)
drone([(0,.12),(C['glass'],.15),(C['closed'],.16),(C['dark'],.2),(C['found'],.05),(C['hearing'],.02),(C['detail'],.2),(C['strings'],.09),(C['end'],.01),(D,0)])
hum([span('open',.22),span('door',.12),span('glass',.16),span('shred',.1)],100)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('door','glass','watched','closed','found','hearing','strings')]
breath(.7,.35);breath(2.2,.3);[tick(x,.7,3400) for x in(.5,.62,1.9,2.02,3.6)]
steps(C['door']+.2,5,.52,.4,75);thud(C['door']+2.4,.7,90,12)
[drip(C['glass']+x,.2) for x in(.5,1.6,2.7)];whisper(C['glass']+.4,2.4,.08);[drip(C['glass']+3+.83+i*1.1,.3) for i in range(4)]
murmur(C['watched'],3.6,.14);birds([span('watched',0)[:2]],.02);whisper(C['watched']+1.4,2,.07);bow(C['watched']+1.6,1.8,.014,392,370,3)
door(C['closed']+.4,.5,1.4);thud(C['closed']+2,1,60,9);tick(C['closed']+2.05,2,900)
noisebed(bp(nz(D+.1)[:N],180,1500)*(.6+.4*np.sin(2*np.pi*27*T0)),[(C['shred']+.2,C['dark']-.1,.32)]);motor(C['shred']+.1,C['dark']-C['shred']-.2,.09,88)
wind(gate([span('dark',.2)]));swell(C['dark']+.3,2.2,.05)
page(C['found']+1.3,.5);page(C['found']+1.7,.4);thud(C['found']+.4,.7,85,13);bell(C['found']+3,79)
murmur(C['hearing'],3,.2);[shutter(C['hearing']+x,.5) for x in(.2,.8,1.4,2,2.6)]
beat(C['detail']+.2,.9);beat(C['detail']+1.1,.9);thud(C['real']+.7,1.4,60,8)
creak(C['strings']+.6,1.6,18,26,.25);[tick(C['strings']+3.4+i*.12,2.2,1800) for i in range(3)];bell(C['strings']+3.9,81)
done('dark')
