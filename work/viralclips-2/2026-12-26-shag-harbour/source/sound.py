exec(open('src/sfx.py').read())
music(567,'odd',.45,0)
dr(open=.13,crash=.17,search=.06,boats=.11,nomiss=.04,under=.2,famous=.05,alien=.22,noev=.12,interest=.04,last=.18)
waves([span('open',.35),span('crash',.35),span('boats',.45),span('last',.4)]);wind([(0,.2),(C['search'],.02),(C['boats'],.25),(C['nomiss'],.01),(C['last'],.25),(C['end'],.01),(D,0)]);bubbles([span('under',.5),span('alien',.5),span('noev',.35)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('nomiss','interest')]
def fall(a,d,g):
    x=X(d);f=900-560*(x/d)**1.4+8*np.sin(2*np.pi*5*x);put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*fade(len(x),.4,.12),a,g)
fall(C['open']+1.8,C['crash']-C['open']-1.9,.016);boom(C['crash']+2.6,.5);swell(at('crash','Strange lights'),2,.07)
static(C['search']+.1,.4,.08);[beep(C['search']+.4+i*.5,820,.025) for i in range(3)];motor(C['boats']+.1,4.4,.09,52);motor(C['boats']+.5,4,.05,71);horn(C['boats']+1.2,1.6,.07,96);rev(at('boats','Only foam'),1.4,.14);bow(at('boats','Only foam')+.2,1.8,.014,277,262,4)
[tick(C['nomiss']+.4+i*.36,2.6,1500) for i in range(5)];thud(at('nomiss','Not one')+.05,1,120,15);[breath(C['under']+.5+i*1.8,.06,1.4) for i in range(3)];murmur(C['famous']+.3,2.2,.25);[shutter(C['famous']+.6+i*.7,.4) for i in range(3)]
swell(C['alien']+.4,2.6,.1);tone(C['alien']+.3,3,.02,220,165,4);thud(C['noev']+1.05,1.2,112,15);[thud(at('interest',w)+.05,.9,130,18) for w in('The calls','The boats','The divers')];tone(at('last','And nobody')+.4,2.2,.016,196,207,3)
done('odd')
