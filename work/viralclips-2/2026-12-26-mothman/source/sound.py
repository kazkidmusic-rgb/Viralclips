exec(open('src/sfx.py').read())
music(556,'dark',.4,0)
drone([(0,.18),(C['eyes'],.3),(C['more'],.18),(C['news'],.07),(C['follow'],.27),(C['bridge'],.14),(at('bridge','the nearby')+1.4,.0),(C['dozens'],.0),(C['link'],.1),(C['warning'],.2),(C['noev'],.03),(C['changed'],.09),(C['last'],.17),(C['end'],.01),(D,0)])
crickets([span('open',.14),span('more',.1),span('last',.07)]);wind([(0,.12),(C['eyes'],.3),(C['news'],.02),(C['follow'],.3),(C['bridge'],.4),(at('bridge','the nearby')+1.6,.18),(C['dozens'],.2),(C['link'],.02),(C['warning'],.25),(C['noev'],.02),(C['last'],.25),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('news','link','noev')];motor(.2,4.2,.09,58);swell(at('open','a strange')-.5,1.8,.1)
flap(C['eyes']+.2,8,.55,.75);[thud(C['eyes']+.3+i*.55,.5,48,8) for i in range(8)]
def screech(a,g):
    d=1.3;x=X(d);f=1250+500*np.exp(-x*3)-350*x+60*np.sin(2*np.pi*27*x);p=2*np.pi*np.cumsum(f)/sr;put(fx,lp(np.sin(p)+.5*np.sin(2.01*p)+.3*nz(d)[:len(x)],3800)*np.sin(np.linspace(0,np.pi,len(x)))**.6,a,g)
screech(C['eyes']+2.3,.02);screech(C['follow']+1.6,.022);[thud(C['more']+.15+i*.3,.6,80,16) for i in range(4)];page(C['news']+.05,.7);[whoosh(C['news']+i*.13,.15,.2) for i in range(4)];thud(at('news','the creature')+.1,1.2,110,15)
motor(C['follow'],C['bridge']-C['follow']-.2,.12,66);flap(C['follow']+.2,8,.42,.6);creak(at('bridge','the nearby')+.2,1.3,38,55,.3)
[bell(C['dozens']+.3+i*1.5,55,.07) for i in range(2)];scr(at('link','stories connected'),1.6,.2);flap(C['warning']+.3,5,.6,.4);swell(at('warning','as a')-.4,1.4,.06);[scr(at('noev','that the')+.3+i*.2,.16,.25) for i in range(8)];thud(at('noev','that the')+2.05,1.1,112,15)
bow(C['changed']+.8,1.8,.014,330,311,4);flap(C['last']+.3,9,.62,.4);screech(at('last','failed')+.3,.012)
done('dark')
