exec(open('src/sfx.py').read())
music(538,'tense',.56,-1) if False else music(538,'dark',.52,-1)
drone([(0,.12),(C['fbi'],.05),(C['paper'],.06),(C['wider'],.08),(C['someone'],.13),(C['david'],.04),(C['contact'],.1),(C['compare'],.08),(C['arrest'],.13),(C['twist'],.07),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('fbi','paper','someone','david','compare','twist','last')];clock(.4,C['fbi']-.2,.7);[page(.5+i*.5,.3) for i in range(5)];fire([(C['fbi'],at('fbi','and the investigation'),.1)])
I=at('fbi','and the investigation');[thud(I+.1+i*.12,.4,90,16) for i in range(8)];murmur(I+.6,2,.2)
a=C['paper']
while a<C['wider']-.2:thud(a,.45,95,20);tick(a+.12,1.5,900);page(a+.2,.25);a+=.36
[page(C['wider']+.2+i*.25,.35) for i in range(9)];clock(C['someone']+.1,at('someone','recognized')-.1,.8);swell(at('someone','recognized')-.05,1.6,.07);beat(at('someone','recognized')+.3,.9);beat(at('someone','recognized')+1.2,.8)
bell(C['david']+.4,76);bell(C['david']+.8,79);bell(C['david']+1.2,72);[scr(at('david','his brother')+.2+i*.3,.22,.14) for i in range(3)]
for k in(.05,.95):
    x=X(.65);put(fx,(np.sin(2*np.pi*440*x)+np.sin(2*np.pi*480*x))*(.6+.4*np.sin(2*np.pi*22*x))*fade(len(x),.02,.05),C['contact']+k,.05)
[(tick(C['compare']+1.3+i*.45,2,1500),scr(C['compare']+1.3+i*.45,.2,.16)) for i in range(4)]
J=at('arrest','and later');wind([(C['arrest']-.1,.02),(C['arrest']+.3,.5),(J-.2,.5),(J+.1,.02),(D,0)]);[crunch(C['arrest']+.1+i*.3,.4) for i in range(8)];[thud(J+.5+i*.28,1,170,24) for i in range(2)]
[page(C['twist']+.2+i*.4,.35) for i in range(6)];scr(at('twist','helped')+.4,1.3,.2);tick(at('last','became')+.2,3,1400);bell(at('last','became')+.3,79)
done('odd')
