exec(open('src/sfx.py').read())
music(566,'dark',.35,0)
drone([(0,.05),(C['figure'],.26),(C['mask'],.1),(C['moved'],.24),(C['ended'],.0),(C['again'],.1),(at('again','by a similar'),.24),(C['wonder'],.08),(C['famous'],.15),(C['invest'],.07),(C['imagine'],.2),(C['last'],.12),(C['end']-.4,0),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('mask','invest')];murmur(.6,at('open','interrupted')-.7,.2)
[bell(.9+i*.22,m,.03) for i,m in enumerate((72,76,79))];static(at('open','interrupted'),C['figure']+.45-at('open','interrupted'),.24)
def bent(a,d,g):
    x=X(d);f=190+60*np.sin(2*np.pi*.8*x)+35*np.sin(2*np.pi*3.3*x);p=2*np.pi*np.cumsum(f)/sr;put(fx,lp(np.sin(p)+.5*np.sign(np.sin(1.51*p)),1500)*fade(len(x),.1,.15),a,g)
def laugh(a,g):
    for k in range(7):
        x=X(.15);f0=(300-k*17)*(1+.05*(k%2));p=2*np.pi*(f0*x-420*x*x);y=lp(np.sign(np.sin(p))*.6+np.sin(2.02*p)*.5+nz(.15)[:len(x)]*.25,1700)*np.sin(np.linspace(0,np.pi,len(x)));put(fx,y*(.6+.4*np.sin(2*np.pi*38*x)),a+k*.2,g)
bent(C['figure']+.45,C['mask']-C['figure']-.5,.03);laugh(C['figure']+1.4,.06);bent(C['moved'],C['ended']-C['moved'],.034);laugh(at('moved','and spoke')+.1,.07);laugh(at('moved','and spoke')+1.9,.055);[static(C['moved']+.5+i*1.3,.18,.1) for i in range(5)]
tick(C['ended']+.02,3.5,900);thud(C['ended']+.02,1,90,14);clock(C['again']+.1,at('again','another'),.7);static(at('again','another')+.02,at('again','by a similar')-.3-at('again','another'),.2);[tick(at('again','another')+.3+i*.16,2.6,1200+(i%3)*200) for i in range(12)]
bent(at('again','by a similar')-.3,C['wonder']-at('again','by a similar')+.1,.03);laugh(at('again','by a similar')+.2,.055);breath(C['wonder']+.4,.06,1.2);bent(C['famous']+.2,1.6,.015);thud(at('famous','unsolved')+.05,1.2,112,15)
[beep(C['invest']+.4+i*.9,900,.02) for i in range(3)];page(at('invest','but the')+.05,.5);tick(C['imagine']+1.08,3.2,900);static(C['imagine']+1.1,.42,.22);bent(C['imagine']+1.5,C['last']-C['imagine']-1.6,.028);tick(at('last','waiting')+.6,3.4,800);thud(at('last','waiting')+.6,.9,95,14)
done('dark')
