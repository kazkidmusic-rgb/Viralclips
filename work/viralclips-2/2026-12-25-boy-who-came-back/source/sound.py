exec(open('src/sfx.py').read())
# music: a quiet music-box tune written for this video; no jump scare, on purpose
mel=[(0,67),(2,63),(4,62),(8,60),(10,63),(12,67),(16,68),(18,67),(20,65),(24,62),(32,63),(34,65),(36,67),(40,72),(42,70),(44,67),(48,63),(50,62),(52,60)]
Cm,Ab,Fm,G7=(48,55,60,63),(44,51,56,60),(41,53,56,60),(43,50,59,62)
har=[(0,Cm,8),(8,Ab,8),(16,Fm,8),(24,G7,8),(32,Cm,8),(40,Ab,8),(48,G7,4),(52,Cm,8)]
end=C['end'];h=C['not']+.12
tune(mel,har,.5,60,end-.2,quiet=((C['fbi']+1.2,C['man']+.4),))
lev=lambda pts:np.interp(T0,*zip(*pts))
drone([(0,.03),(C['call'],.1),(C['spain']-.05,.08),(C['spain'],.03),(C['changed'],.1),(C['name'],.05),(C['fly'],.03),(C['claim'],.13),(C['welcome']-.05,.1),(C['welcome'],.02),(C['months'],.05),(C['doubt'],.1),(C['puzzle'],.13),(C['fbi'],.13),(C['scan'],.17),(h-.1,.26),(h,.28),(C['man'],.1),(C['dark'],.08),(C['still'],.05),(end,.01),(D,0)])
wind([(0,.06),(C['call']-.05,.09),(C['call'],0),(C['fly']-.05,0),(C['fly'],.13),(C['fly']+1.7,.13),(C['fly']+1.8,.02),(C['claim'],.03),(C['welcome'],.02),(C['dark']-.05,0),(C['dark'],.08),(C['still'],.15),(end-.1,.12),(end,0),(D,0)])
scr(0,1.0,.09)
for k in('spain','changed','name','claim','welcome','months','doubt','older','puzzle','fbi','man','dark','still'):scr(C[k],.35,.045)
def bell(at,g,f=1870):x=X(1.8);put(fx,(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*2.7*f*x)*np.exp(-5*x))*np.exp(-3.2*x)*np.minimum(1,x/.001),at,g)
def ring(at,d,g):x=X(d);put(fx,(np.sin(2*np.pi*1180*x)+.8*np.sin(2*np.pi*1490*x)+.3*np.sin(2*np.pi*2950*x))*(np.sin(2*np.pi*21*x)>-.2)*fade(len(x),.01,.08),at,g)
def ping(at,m,g):x=X(.5);f=hz(m);put(fx,np.sin(2*np.pi*f*x)*np.exp(-9*x)*np.minimum(1,x/.004),at,g)
# the bicycle bell, then nobody
bell(.95,.07,2300);bell(1.12,.07,2300);bow(1.6,1.2,.018,520,505,3);creak(1.7,.8,40,28,.12)
[whoosh(C['call']+i*.35,.2,.09) for i in range(1,4)]
i=0
while C['call']+1.8+i*.9<C['spain']-.35:ring(C['call']+1.8+i*.9,.5,.09);i+=1
x=C['spain']+.3
for j in range(7):put(fx,bp(nz(.05),3000,5600)*np.hanning(int(.05*sr)),x+j*.3,.1);put(fx,bp(nz(.05),3000,5600)*np.hanning(int(.05*sr)),x+j*.3+.08,.08)
whoosh(C['changed']+.5,.7,.16);bow(C['changed']+1.8,1.0,.032,610,590,4)
thud(C['name']+.1,.35,120,20);tick(C['name']+.12,.6,1500);beat(C['name']+1.2,.25)
n_=int(1.75*sr);put(fx,(bp(nz(1.75),120,700)[:n_]+.4*bp(nz(1.75),1200,2600)[:n_])*fade(n_,.3,.2),C['fly'],.3);[ping(C['fly']+1.85+i*.3,m,.08) for i,m in enumerate((79,76))]
steps(C['fly']+1.9,3,.3,.16)
bow(C['claim']+.3,3.2,.022,480,500,4);n_=int(1.7*sr);put(fx,lp(nz(1.7),170)[:n_]*(1+.6*np.sin(2*np.pi*17*X(1.7)))*fade(n_,.3,.3),C['claim'],.8);whoosh(C['claim']+1.8,1.5,.16)
steps(C['welcome']+.1,5,.3,.18);creak(C['welcome']+1.3,.6,40,54,.18)
[tick(C['months']+.1+i*.5,.4,2100) for i in range(5)];[ping(C['months']+.35+i*.62,90+i%3,.03) for i in range(4)]
[scr(C['doubt']+.4+i*.45,.25,.12) for i in range(4)];[tick(C['doubt']+.2+i*.8,.35,1900) for i in range(4)]
[scr(C['older']+.5+i*.3,.24,.12) for i in range(2)];bow(C['older']+1.0,1.2,.022,540,560,3);[tick(C['accent']+.2+i*.8,.35,1900) for i in range(3)]
[thud(C['puzzle']+k,.35,190,24) for k in(.75,1.05)];creak(C['puzzle']+1.2,.6,50,40,.2)
[(thud(C['fbi']+.5+i*.167,.3,150,26),tick(C['fbi']+.5+i*.167,.3,1100)) for i in range(10)]
[ping(C['scan']+.1+i*.3,84,.055) for i in range(8)];beat(C['scan']+.5,.4);beat(C['scan']+1.4,.46);rev(h,1.1,.35)
# the hardest hit: the result
thud(h,1.5,48,5);thud(h+.02,1.1,92,9);tick(h,1.2,900);bow(h,1.5,.05,330,322,5)
whoosh(C['man']+.5,.7,.18);bow(C['man']+1.0,2.6,.02,460,452,3);scr(C['man']+2.6,.5,.1)
creak(C['dark']+.5,1.3,20,30,.28);tick(C['still']+.05,.3,1300)
mix(h,end,(60,63,67,72,75))
