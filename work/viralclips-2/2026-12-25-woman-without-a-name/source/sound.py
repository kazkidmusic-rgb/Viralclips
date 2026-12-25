exec(open('src/sfx.py').read())
# music: a cold, slow music-box tune written for this video; no jump scare, on purpose
mel=[(0,62),(2,69),(4,65),(8,64),(10,62),(12,57),(16,62),(18,65),(20,70),(24,69),(32,67),(34,65),(36,64),(40,65),(42,62),(44,64),(48,62)]
Dm,Bb,Gm,Am=(50,57,62,65),(46,53,58,62),(43,55,58,62),(45,52,57,64)
har=[(0,Dm,8),(8,Am,8),(16,Bb,8),(24,Dm,8),(32,Gm,8),(40,Am,8),(48,Dm,8)]
end=C['end']
tune(mel,har,.5,56,end-.2)
lev=lambda pts:np.interp(T0,*zip(*pts))
drone([(0,.09),(C['labels'],.05),(C['tag'],.09),(C['erase'],.08),(C['cases'],.04),(C['inside'],.07),(C['trace'],.05),(C['hotels'],.06),(C['mask'],.13),(C['claudia'],.03),(C['none'],.12),(C['ruling'],.05),(C['decades'],.06),(C['travel'],.05),(C['last'],.09),(end,.01),(D,0)])
wind([(0,.2),(C['labels']-.05,.2),(C['labels'],.02),(C['tag'],0),(C['hotels']-.05,0),(C['hotels'],.1),(C['mask'],.12),(C['claudia']-.05,.1),(C['claudia'],0),(C['travel']-.05,0),(C['travel'],.08),(C['last'],.2),(end-.1,.16),(end,0),(D,0)])
scr(0,1.1,.09)
for k in('labels','erase','inside','trace','none','ruling','decades','travel','last'):scr(C[k],.35,.045)
def bell(at,g,f=1870):x=X(1.8);put(fx,(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*2.7*f*x)*np.exp(-5*x))*np.exp(-3.2*x)*np.minimum(1,x/.001),at,g);tick(at,.5,2400)
def snip(at):put(fx,bp(nz(.09),2600,7000)*np.hanning(int(.09*sr)),at,.5);tick(at+.09,.9,3300)
def rub(at,d,g):
    for i in range(int(d/.11)):put(fx,bp(nz(.1),500,2400)*np.hanning(int(.1*sr)),at+i*.11,g)
def rip(at,d,g):n=int(d*sr);put(fx,bp(nz(d),700,5000)[:n]*(R.random(n)>.55)*fade(n,.02,.08),at,g)
bow(.8,3.4,.018,520,512,3);thud(2.5,.4,80,14)
[scr(C['labels']+1+i*.45,.25,.12) for i in range(3)];bow(C['labels']+2.4,1.9,.026,600,585,4)
[snip(C['tag']+.35+i*.35) for i in range(3)];rip(C['tag']+1.2,.5,.2)
[rub(C['erase']+.5+i*.6,.5,.2) for i in range(4)]
# the station: a far rumble, a hall clock, two cases put down
[(tick(C['cases']+.3+i*1.0,.35,1900)) for i in range(5)]
n_=int(4.6*sr);put(fx,lp(nz(4.6),130)[:n_]*(1+.7*np.sin(2*np.pi*2.4*X(4.6)))*fade(n_,1.2,1.2),C['cases']+.1,.55)
def chime(at,m,g):x=X(1.6);f=hz(m);put(fx,(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-2.4*x)*np.minimum(1,x/.01),at,g)
[chime(C['cases']+.35+i*.42,m,.07) for i,m in enumerate((76,72,67))]
thud(C['cases']+2.3,1.0,75,10);thud(C['cases']+2.42,.9,68,10)
[tick(C['inside']+.05+i*.12,1.0,1400) for i in range(2)];creak(C['inside']+.1,.6,40,60,.25)
[scr(C['inside']+2.25+i*.15,.1,.1) for i in range(12)];bow(C['inside']+2.4,1.6,.02,700,720,3)
[scr(C['trace']+.2+i*.42,.33,.1) for i in range(4)];steps(C['trace']+.2,5,.42,.14,90)
[thud(C['hotels']+.25+i*.58,.4,95,16) for i in range(5)];[tick(C['hotels']+.27+i*.58,.4,1500) for i in range(5)]
[whoosh(C['mask']+i*.55,.25,.13) for i in range(4)];bow(C['mask']+.9,1.7,.026,560,600,4)
for k,w in(('claudia',.95),('gen',.85),('vera',.55)):bell(C[k]+.12,.11);[scr(C[k]+w+i*.14,.1,.12) for i in range(4)]
[scr(C['none']+.6+i*.5,.24,.16) for i in range(3)];thud(C['none']+2.1,.6,66,9)
thud(C['ruling']+1.36,.9,82,12)
[tick(C['decades']+.3+i*.35,.55,1200) for i in range(8)];[tick(C['decades']+.5+i*.7,.14,2600) for i in range(7)]
[scr(C['travel']+.1+i*.9,.6,.08) for i in range(4)];[tick(C['travel']+k,.5,1300) for k in(.6,1.2,1.8)];thud(C['travel']+2.4,.2,70,10)
[crunch(C['last']+.15+i*.58,.2-.014*i) for i in range(10)];bow(C['last']+3.0,2.6,.016,440,436,3)
mix(None,end,(62,65,69,74,77))
