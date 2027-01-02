exec(open('src/sfx.py').read())
music(520,'dark',.5,0)
drone([(0,.08),(C['name'],.14),(C['wanted'],.08),(C['years'],.12),(C['team'],.08),(C['unknown'],.18),(C['ask'],.14),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('name','wanted','first','team','expect','half','unknown')]
typew(.3,9);page(1.1,.6);thud(1.9,.6,100,16);bow(3.2,2.0,.017,415,392,4);bell(2.2,72,.04)
scr(C['name']+.1,1.5,.3);scr(C['name']+1.1,.7,.4);swell(C['name']+1.2,1.2,.05)
scr(C['symbols']+.1,2.6,.32)
murmur(C['wanted']+.2,3.2,.2);[page(C['wanted']+.2+i*.28,.35) for i in range(5)];growl(C['wanted']+1.2,2,.12)
scr(C['first']+.6,1.6,.28);thud(C['first']+2,1.2,80,12);bell(C['first']+2.1,79)
clock(C['years']+.1,C['team']-.2,1.0,.2);[page(C['years']+.3+i*.3,.25) for i in range(7)]
keys(C['team']+.3,28,.13,.3);hum([span('team',.1)],110);[beep(C['team']+1.7+i*.35,1100+i*90,.035) for i in range(6)]
murmur(C['expect'],3,.16);clock(C['expect']+.3,C['noname']-.2,.7)
page(C['noname']+.2,.5);scr(C['noname']+1.2,.5,.25);thud(C['noname']+1.2,.8,70,10)
noisebed(bp(nz(D+.1)[:N],2500,7000),[span('half',.05)]);clock(C['half'],C['unknown']-.3,.8)
thud(C['unknown']+.3,1.1,58,8);whisper(C['unknown']+1,2.4,.08);bow(C['ask']+.3,2.4,.016,392,370,4);thud(C['ask']+1.4,.6,60,9)
done('dark')
