exec(open('src/sfx.py').read())
music(555,'dark',.4,0)
drone([(0,.18),(C['moved'],.05),(C['claimed'],.24),(C['sounds'],.26),(at('sounds','and an over'),.34),(C['book'],.1),(C['critics'],.05),(C['conflict'],.07),(C['real'],.03),(C['unver'],.2),(C['last'],.14),(C['end'],.01),(D,0)])
wind([(0,.35),(C['moved'],.05),(C['claimed'],.12),(at('sounds','and an over'),.35),(C['book'],.03),(C['real'],.25),(C['unver'],.1),(C['last'],.1),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('critics','last')];crickets([span('open',.05)]);birds([span('moved',.025)]);murmur(C['moved']+.3,1.8,.2);thud(C['moved']+2.2,.7,120,16)
clock(C['claimed']+.1,C['book']-.3,.7,1);[creak(C['claimed']+.9+i*.8,.55,45+i*4,68+i*5,.6) for i in range(4)];swell(C['claimed']+1.2,2,.1);breath(C['claimed']+2.6,.07,1.3);creak(C['sounds']+.1,2.3,30,64,.8);whisper(C['sounds']+1.2,1.6,.4)
def growl(a,d,g):
    x=X(d);put(fx,(np.sign(np.sin(2*np.pi*41*x+2*np.sin(2*np.pi*6*x)))*.5+np.sin(2*np.pi*82*x))*(.6+.4*np.sin(2*np.pi*17*x))*np.sin(np.linspace(0,np.pi,len(x))),a,g)
growl(at('sounds','and an over')+.8,2.6,.035);[thud(at('sounds','and an over')+.2+i*1.1,.9,46,6) for i in range(4)]
thud(C['book']+1.05,1.1,115,15);applause(at('book','and inspired')+1.2,1.5,.15);swell(at('book','and inspired')+.2,1.5,.05);page(C['critics']+.4,.5);[bell(C['critics']+1.5+i*.6,70+i,.035) for i in range(3)];murmur(C['conflict']+.4,2.8,.25);crack(C['conflict']+.15,.5)
bell(C['real']+.5,55,.08);bell(C['real']+2.2,55,.06);creak(C['unver']+.4,.9,40,62,.5);whisper(C['unver']+.5,1.2,.25);thud(at('unver','remain')+.35,1.1,112,15);crack(C['last']+.25,.7);[page(at('last','and the second')+.1+i*.35,.35) for i in range(6)]
done('dark')
