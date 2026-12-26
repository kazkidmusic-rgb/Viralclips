exec(open('src/sfx.py').read())
music(567,'odd',.45,0)
drone([(0,.12),(C['crash'],.17),(C['search'],.06),(C['boats'],.1),(C['nomiss'],.04),(C['under'],.2),(C['famous'],.05),(C['alien'],.22),(C['noev'],.12),(C['interest'],.04),(C['last'],.17),(C['end'],.01),(D,0)])
waves([span('open',.35),span('crash',.35),span('boats',.45),span('last',.4)]);wind([(0,.2),(C['search'],.02),(C['boats'],.25),(C['nomiss'],.01),(C['last'],.25),(C['end'],.01),(D,0)]);bubbles([span('under',.5),span('alien',.5),span('noev',.35)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('nomiss','interest')]
def fall(a,d,g):
    x=X(d);f=900-560*(x/d)**1.4+8*np.sin(2*np.pi*5*x);put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*fade(len(x),.4,.12),a,g)
fall(C['open']+1.8,C['crash']-C['open']-1.9,.016);fall(C['crash']+.1,2.5,.018);boom(C['crash']+2.6,.6);whoosh(C['crash']+2.6,.9,.5);swell(at('open','reported'),2,.07)
static(C['search']+.1,.4,.08);static(C['search']+1.2,.3,.07);[beep(C['search']+.5+i*.5,820,.025) for i in range(4)];motor(C['boats']+.1,4.4,.09,52);motor(C['boats']+.5,4,.05,71);horn(C['boats']+2.2,1.6,.07,96)
[tick(C['nomiss']+.4+i*.36,2.6,1500) for i in range(5)];thud(at('nomiss','was ident')+.05,1,120,15);[breath(C['under']+.5+i*1.8,.06,1.4) for i in range(3)];murmur(C['famous']+.3,2.2,.25);[shutter(C['famous']+.6+i*.7,.4) for i in range(3)]
swell(C['alien']+.4,2.6,.1);tone(C['alien']+.3,3,.02,220,165,4);thud(C['noev']+1.05,1.2,112,15);[thud(C['interest']+.35+i*.6,.8,130,18) for i in range(3)];thud(at('interest','really')+.25,1.1,120,16);tone(at('last','and the exact')+.6,2.2,.016,196,207,3)
done('odd')
