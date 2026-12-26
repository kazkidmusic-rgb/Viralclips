exec(open('src/sfx.py').read())
music(546,'odd',.34,-4)
# the hum itself: two soft low tones that beat slowly; silent where the video is silent
def lv(P):return np.interp(T0,*zip(*P))
E1=C['end'];P=[(0,0),(.8,.0),(2.2,1),(C['fridge']-.1,1),(C['fridge']+.5,.7),(C['fridge']+1.9,.7),(C['fridge']+2.1,.75),(C['power'],.8),(at('power','the electricity'),.8),(at('power','the electricity')+.15,.0),(at('power','the electricity')+.75,.0),(at('power','the electricity')+1.3,1.25),(C['ask'],1),(C['nothing'],.8),(C['nothing']+.12,0),(C['world']-.2,0),(C['world']+.8,.55),(C['taos'],.6),(C['engine'],1),(C['research'],.8),(C['cases'],.25),(C['signal'],.6),(at('signal','of one')-.3,.7),(at('signal','of one')-.1,.1),(C['people'],.3),(C['people']+.8,1.2),(C['last'],.7),(C['last']+3,1.2),(E1-.3,.9),(E1,0),(D,0)]
hm=np.sin(2*np.pi*63*T0)+.8*np.sin(2*np.pi*64.1*T0)+.45*np.sin(2*np.pi*126.5*T0)+.22*np.sin(2*np.pi*190*T0)*(.6+.4*np.sin(2*np.pi*.7*T0))
fx[:]+=(hm*.07*lv(P))[:N]
scr(0,1.1,.08);crickets([span('open',.05),span('taos',.05),span('last',.05)]);creak(.9,.6,50,70,.2);[scr(C[k],.35,.045) for k in('world','research','cases','signal')]
thud(C['fridge']+.5,.5,110,20);[tick(C['fridge']+.6+i*.07,1,3000) for i in range(4)];thud(C['fridge']+1.9,.8,90,16);tick(C['power']+.1,2,900);thud(at('power','the electricity')-.1,1.2,130,22);tick(at('power','the electricity')-.1,4,1300)
[breath(C['ask']-.1+i*1.3,.05,1.2) for i in range(2)];clock(C['nothing']+.1,C['world']-.2,.45,1);breath(C['nothing']+.5,.07,1.1);[bell(C['world']+.3+i*.28,72+[0,3,7,10,12][i%5],.022) for i in range(10)]
wind([(C['taos'],.12),(C['engine'],.0),(at('research','environmental')-.1,.02),(at('research','environmental')+.2,.4),(at('research','and forms'),.02),(D,0)]);[tick(C['research']+.3+i*.4,1,1500) for i in range(6)];tone(at('research','and forms')+.2,2,.012,3100,3100)
[thud(C['cases']+.25+i*.55,.6,130,20) for i in range(3)];thud(at('signal','of one')-.25,1.2,115,16);beat(C['people']+.6,.9);beat(C['people']+1.6,.9);beat(C['people']+2.6,.9);whisper(at('last','what kept')-.4,1.4,.16)
done('odd')
