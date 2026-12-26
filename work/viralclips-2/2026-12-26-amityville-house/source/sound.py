exec(open('src/sfx.py').read())
music(555,'dark',.4,0)
dr(open=.17,moved=.05,claimed=.24,flee=.26,book=.08,talk=.03,conflict=.06,unver=.2,last=.12)
wind([(0,.35),(C['moved'],.05),(C['claimed'],.12),(C['flee'],.35),(C['book'],.03),(C['unver'],.1),(C['last'],.12),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('talk','last')];crickets([span('open',.05),span('flee',.05)]);bell(at('open','That part'),55,.07);birds([span('moved',.025)]);murmur(C['moved']+.3,1.6,.2);thud(C['moved']+2.2,.7,120,16)
A=at('claimed','They hear');B=at('claimed','They feel');clock(C['claimed']+.1,A,.7,1);creak(A+.1,2,30,64,.8);whisper(A+1.2,1.4,.4);[creak(B+.2+i*.7,.55,45+i*4,68+i*5,.6) for i in range(3)];swell(B+.1,2,.1);breath(B+1.2,.07,1.3)
def growl(a,d,g):
    x=X(d);put(fx,(np.sign(np.sin(2*np.pi*41*x+2*np.sin(2*np.pi*6*x)))*.5+np.sin(2*np.pi*82*x))*(.6+.4*np.sin(2*np.pi*17*x))*np.sin(np.linspace(0,np.pi,len(x))),a,g)
growl(B+.7,1.8,.035);steps(C['flee']+.1,9,.21,.5,95);breath(C['flee']+.5,.09,.8);breath(C['flee']+1.3,.09,.8);motor(C['flee']+1.6,1.8,.1,60)
thud(C['book']+1.05,1.1,115,15);applause(at('book','And then')+1.1,1.4,.15);swell(at('book','And then')+.2,1.5,.05);murmur(at('talk','they made'),2.4,.25);[bell(at('talk','Over many')-.2+i*.33,84+i%2*3,.03) for i in range(6)];thud(at('conflict','it really'),1,100,12)
creak(C['unver']+.4,.9,40,62,.5);whisper(C['unver']+.5,1.2,.25);thud(at('unver','has ever')+.35,1.1,112,15);crack(C['last']+.25,.7);[page(at('last','The other')+.1+i*.35,.35) for i in range(6)]
done('dark')
