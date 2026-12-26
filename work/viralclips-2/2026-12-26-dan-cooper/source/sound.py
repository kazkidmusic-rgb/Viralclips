exec(open('src/sfx.py').read())
J=at('jump','he jumped')
music(527,'odd',.46,-1)
drone([(0,.05),(C['note'],.13),(C['met'],.08),(C['released'],.02),(C['remain'],.14),(C['jump'],.22),(C['fbi'],.09),(C['child'],0),(C['nowhere'],.08),(C['survive'],.17),(C['how'],.08),(C['never'],.13),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('note','met','child','real','how')]
rainb([span('open',.22),span('met',.2),span('remain',.18),(C['jump'],C['jump']+2.5,.2),span('fbi',.25),span('survive',.2)])
noisebed(lp(nz(D+.1)[:N],420)*1.6,[span('open',.25),span('note',.16),span('met',.14),(C['remain'],C['jump'],.55),(C['jump'],J+1.1,.42),(J+1.1,J+2.6,.08)]);tone(C['remain'],C['jump']-C['remain'],.02,420,900)
steps(.4,9,.42,.45,95);[bell(C['note']+.1+i*.45,79-i*4,.07) for i in range(2)];page(C['note']+1,.6);swell(C['note']+1.4,2.4,.06)
[thud(C['met']+1.5+i*.15,.9,90,14) for i in range(4)];steps(C['released']+.1,9,.24,.3);bell(C['released']+.7,76)
wind([(C['jump']-.1,.05),(C['jump']+.3,.7),(J+1,.85),(J+1.5,.12),(C['fbi'],.08),(C['survive'],.35),(C['how'],.02),(D,0)]);creak(C['jump']+.2,1,50,30,.4);whoosh(J,1.1,1);bow(J+1.6,2,.012,349,330,4)
steps(C['fbi']+.2,8,.36,.35);[beep(C['fbi']+.5+i*.9,1040,.03,.12) for i in range(3)]
waves([span('child',.18)]);birds([span('child',.5)]);[crunch(C['child']+.4+i*.38,.35) for i in range(6)];page(C['child']+2.7,.6);bell(C['child']+3,81);bell(C['child']+3.2,84)
page(C['real']+.1,.5);thud(C['real']+.5,1,75,11);wind([(C['nowhere'],.2),(C['survive'],.35),(C['how'],0),(D,0)]);steps(C['how']+.8,8,.2,.3,85);clock(C['never']+.2,C['end']-.2,.8);creak(C['never']+1,1,60,45,.2)
noisebed(lp(nz(D+.1)[:N],300)*(.5+.5*np.sin(2*np.pi*11*T0)),[span('fbi',.6)])
for k in(.7,1.0,2.2):
    x=X(.16);put(fx,bp(nz(.16),350,1500)[:len(x)]*np.exp(-x*22)+.7*np.sin(2*np.pi*(420-900*x)*x)*np.exp(-x*20),C['fbi']+k,.16)
done('odd')
