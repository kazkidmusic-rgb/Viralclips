exec(open('src/sfx.py').read())
music(556,'dark',.4,0)
dr(open=.16,eyes=.3,follow=.27,police=.07,news=.07,more=.16,bridge=.14,dozens=.0,warning=.18,cause=.04,bird=.04,last=.16)
RR=at('open','Then they');BR=at('bridge','a big bridge')
crickets([(RR-.3,C['eyes'],.14),span('more',.1),span('last',.07)]);wind([(0,.12),(C['eyes'],.3),(C['police'],.02),(C['more'],.1),(C['bridge'],.4),(BR+1.6,.18),(C['warning'],.25),(C['cause'],.08),(C['last'],.25),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('police','news','cause')];motor(.2,RR+.2,.1,58);murmur(at('open','Two couples'),RR-at('open','Two couples')-.1,.2);swell(at('open','two red')-.5,1.8,.1)
flap(C['eyes']+.2,6,.55,.75);[thud(C['eyes']+.3+i*.55,.5,48,8) for i in range(6)]
def screech(a,g):
    d=1.3;x=X(d);f=1250+500*np.exp(-x*3)-350*x+60*np.sin(2*np.pi*27*x);p=2*np.pi*np.cumsum(f)/sr;put(fx,lp(np.sin(p)+.5*np.sin(2.01*p)+.3*nz(d)[:len(x)],3800)*np.sin(np.linspace(0,np.pi,len(x)))**.6,a,g)
screech(C['eyes']+1.5,.02);screech(C['follow']+1.6,.022);motor(C['follow'],C['police']-C['follow']-.2,.13,70);flap(C['follow']+.2,7,.42,.6);steps(C['police']+.05,6,.17,.5,95);murmur(C['police']+1,1.2,.3);page(at('police','The next')+.05,.6)
page(C['news']+.05,.7);thud(at('news','Mothman')+.1,1.2,110,15);[thud(C['more']+.15+i*.3,.6,80,16) for i in range(4)];scr(C['bird']+.1,.6,.16);page(C['bird']+.2,.4);creak(BR+.2,1.3,38,55,.3)
bell(C['dozens']+.3,55,.08);bell(C['dozens']+1.8,55,.06);flap(at('warning','Did Mothman')-.2,5,.6,.4);swell(at('warning','come to')-.4,1.4,.06);murmur(C['cause']+.1,1,.12);crack(at('cause','had cracked'),.6);thud(at('cause','had cracked')+.05,1,100,12)
flap(C['last']+.3,8,.62,.35);screech(at('last','people still')+.4,.012)
done('dark')
