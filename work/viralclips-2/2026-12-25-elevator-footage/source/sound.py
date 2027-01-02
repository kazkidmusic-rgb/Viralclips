exec(open('src/sfx.py').read())
# music: a quiet, sad music-box tune written for this video; no jump scare, on purpose
mel=[(0,64),(2,67),(4,71),(8,69),(10,67),(12,64),(16,62),(18,64),(20,67),(24,66),(32,64),(34,67),(36,72),(40,71),(42,67),(44,69),(48,67),(50,66),(52,64)]
E1,C1,G1,B1,A1=(40,52,59,67),(48,55,60,64),(43,55,59,62),(47,54,59,63),(45,52,57,60)
har=[(0,E1,8),(8,C1,8),(16,G1,8),(24,B1,8),(32,A1,8),(40,E1,8),(48,B1,4),(52,E1,8)]
end=C['end']
tune(mel,har,.48,60,end-.2,quiet=((C['corr']+.9,C['water']),))
drone([(0,.07),(C['press'],.05),(C['step'],.08),(C['hands'],.11),(C['nobody'],.15),(C['name'],.01),(C['hotel'],.03),(C['corr'],.1),(C['corr']+1.1,.17),(C['water'],.03),(C['roof'],.06),(C['tank'],.1),(C['tank']+1,.05),(C['web'],.06),(C['haunt'],.12),(C['chase'],.14),(C['file'],.02),(C['cam2'],.06),(C['rest'],.02),(end,0)])
wind([(0,0),(C['name']-.05,0),(C['name'],.05),(C['hotel'],.06),(C['corr']-.05,.04),(C['corr'],0),(C['roof']-.05,0),(C['roof'],.16),(C['tank'],.15),(C['web']-.1,.12),(C['web'],0),(end,0)])
hum=sum(np.sin(2*np.pi*f*T0)/k for k,f in enumerate((60,120,180,240),1));lv=[(0,.05),(C['name']-.1,.05),(C['name'],0),(C['cam2']-.01,0),(C['cam2'],.05),(C['rest']-.05,.05),(C['rest'],0),(D,0)];fx+=hum*np.interp(T0,*zip(*lv))
scr(0,1.1,.09)
for k in('name','hotel','water','roof','tank','file','rest'):scr(C[k],.35,.045)
def static(at,d,g=.3):n=int(d*sr);y=nz(d)[:n]*(np.repeat(R.random(n//600+1),600)[:n]>.35);put(fx,bp(y,900,6000)*fade(n,.005,.02),at,g)
def ding(at,f=880,g=.2):x=X(1.4);put(fx,(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*2.76*f*x)*np.exp(-6*x))*np.exp(-3*x)*np.minimum(1,x/.002),at,g)
def slide(at,d,g):n=int(d*sr);put(fx,(bp(nz(d),180,900)[:n]+.25*np.sin(2*np.pi*88*X(d)))*fade(n,.1,.12),at,g);thud(at+d,.4,80,14)
ding(.85,880,.16);slide(1.0,.7,.25);steps(2.0,4,.32,.14)
for i in range(5):tick(C['press']+.15+(i+1)*.3-.05,.7,1500);ding(C['press']+.15+(i+1)*.3-.04,1175,.05)
steps(C['step']+.15,3,.3,.16);static(C['hands'],.12,.14);bow(C['hands']+.4,3.0,.022,560,572,3)
static(C['nobody'],.14,.2);bow(C['nobody']+.6,1.7,.034,600,585,4);beat(C['nobody']+.6,.32);beat(C['nobody']+1.5,.32)
tick(C['corr']+1.0,.9,1100);thud(C['corr']+1.0,.8,50,5);breath(C['corr']+1.2,.15,.8)
for i in range(6):x=X(.2);put(fx,np.sin(2*np.pi*(900+500*x/.2)*x)*np.exp(-22*x),C['water']+.35+i*.57,.16)
creak(C['water']+.9,.7,40,52,.12);steps(C['roof']+.2,8,.38,.18,100);thud(C['tank']-.4,.35,95,10)
thud(C['tank']+.9,.9,44,4)
for i in range(16):tick(C['web']+.15+i*.13+R.uniform(0,.05),.22+.01*i,2200);
swell(C['web']+1.2,2.6,.035);[tick(C['web']+2.2+i*.1,.2,2500) for i in range(14)]
bow(C['haunt']+.1,1.9,.026,700,760,4);thud(C['haunt']+.8,.9,85,10);bow(C['chase']+.1,2.2,.028,640,690,4);steps(C['chase']+.15,3,.26,.2);thud(C['chase']+.8,.9,85,10)
whoosh(C['file']+.1,.5,.1);scr(A(15)+1.5,.55,.12)
static(C['cam2'],.12,.16);slide(C['cam2']+.75,1.4,.24)
[scr(C['rest']+.1+i*.2,.14,.07) for i in range(9)];whoosh(Z(17)+.4,.8,.1)
mix(None,end,(52,64,67,71,76))
