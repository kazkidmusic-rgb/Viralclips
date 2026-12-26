exec(open('src/sfx.py').read())
# music: a hopeful music-box tune written for this video
mel=[(0,67),(2,72),(4,76),(6,74),(8,72),(10,69),(12,67),(16,69),(18,72),(20,77),(22,76),(24,74),(28,71),(32,67),(34,72),(36,76),(38,79),(40,77),(42,76),(44,74),(46,71),(48,72)]
Cm,Am,Fm,Gm=(48,55,60,64),(45,52,57,60),(41,53,57,60),(43,55,59,62)
har=[(0,Cm,8),(8,Am,8),(16,Fm,8),(24,Gm,8),(32,Cm,4),(36,Am,4),(40,Fm,4),(44,Gm,4),(48,Cm,8)]
end=C['end'];h=Z(5)+.12
tune(mel,har,.5,56,end-.2,quiet=((C['storm'],C['wake']+.6),(C['call'],C['stream'])))
lev=lambda pts:np.interp(T0,*zip(*pts))
drone([(0,.05),(C['noch'],.01),(C['storm'],.05),(C['storm']+.2,.16),(C['broke'],.24),(h,.34),(C['fall'],.12),(C['wake']-.15,.12),(C['wake'],0),(C['call'],.02),(C['quiet'],.07),(C['stream'],0),(C['lights'],.03),(C['one'],.07),(C['jungle'],0),(D,0)])
# rushing air while she falls, cut off the moment she is on the ground
fx+=bp(R.standard_normal(N),300,1600)*(.8+.2*np.sin(2*np.pi*.9*T0))*lev([(0,0),(.9,.1),(2.5,.2),(C['noch']-.05,.22),(C['noch'],0),(h,0),(h+.4,.3),(C['fall'],.34),(C['wake']-.12,.5),(C['wake']-.08,0),(D,0)])
# plane engines
eng=sum(np.sin(2*np.pi*f*T0+np.sin(2*np.pi*3.1*T0)*.6)/k for k,f in enumerate((74,76.5,148,222),1));fx+=lp(eng,420)*lev([(0,0),(C['board'],.05),(C['cabin']-.05,.09),(C['cabin'],.06),(C['storm']-.05,.06),(C['storm'],.13),(h-.1,.17),(h,.2),(h+.9,0),(D,0)])
# rain
fx+=bp(R.standard_normal(N),1500,6500)*lev([(0,0),(C['storm']-.05,0),(C['storm'],.09),(C['fall']-.1,.1),(C['fall'],.02),(C['fall']+1,0),(D,0)])
# jungle: insects, birds, frogs
J_=[(0,0),(C['surv']-.05,0),(C['surv'],.05),(C['board']-.05,.05),(C['board'],0),(C['wake']+.45,0),(C['wake']+1.6,.05),(C['quiet'],.055),(C['help'],.04),(C['detail']-.05,.03),(C['detail'],0),(C['jungle']-.05,0),(C['jungle']+.4,.05),(end,.02),(D,0)]
ins=np.sin(2*np.pi*4300*T0)*(np.sin(2*np.pi*31*T0)>.2)*(np.sin(2*np.pi*.7*T0)>-.3)+.6*np.sin(2*np.pi*3500*T0)*(np.sin(2*np.pi*23*T0+1)>.3)
fx+=(lp(ins,5200)*.35+bp(R.standard_normal(N),3000,5200)*.4)*lev(J_)
def bird(at,g,f=2100):
    for j in range(R.integers(2,5)):x=X(.13);put(fx,np.sin(2*np.pi*(f*x+(500 if j%2 else -600)*x**2/.13))*np.sin(np.pi*x/.13)**1.5,at+j*.17,g)
for a,b in((C['surv']+.2,C['board']-.8),(C['wake']+1.5,C['call']-.6),(C['stream']+.3,C['detail']-.8),(C['jungle']+.3,end-.5)):
    x=a
    while x<b:bird(x,.055,R.choice([1500,1900,2400,2900]));x+=R.uniform(.7,1.4)
# the stream
fx+=(bp(R.standard_normal(N),500,1900)*(.7+.3*np.sin(2*np.pi*1.7*T0))+.5*bp(R.standard_normal(N),2200,4200))*lev([(0,0),(C['stream']-.1,0),(C['stream']+.3,.1),(C['help'],.07),(C['detail']-.05,.05),(C['detail'],0),(C['jungle'],0),(C['jungle']+1,.04),(end,0),(D,0)])
def thunder(at,g,d=2.6):n=int(d*sr);x=X(d);y=lp(nz(d),190)[:n]*(1+.7*np.sin(2*np.pi*3.3*x+R.random()*6)*np.sin(2*np.pi*1.1*x));put(fx,y*np.exp(-1.5*x)*np.minimum(1,x/.02)*3,at,g);crack(at,.5*g);thud(at,g*.9,48,5)
scr(0,1.1,.09)
for k in('noch','board','cabin','help','detail'):scr(C[k],.35,.045)
scr(C['noch']+.25,.2,.16);scr(C['noch']+.5,.2,.16)
steps(C['board']+.2,11,.3,.14)
thunder(C['storm']+.75,.8);thunder(C['storm']+2.35,1.1);creak(C['storm']+1.4,1.6,24,50,.3);creak(C['broke']+.1,.9,30,90,.45)
# the loudest moment: the plane breaks apart
rev(h,.9,.5);thunder(h,1.9,3.0);thud(h,1.7,40,4);[crack(h+.05+i*.09,1.0) for i in range(6)];creak(h+.05,1.3,60,16,.6);whoosh(h+.1,1.0,.5)
for i in range(14):tick(h+.3+R.random()*1.3,.3,R.uniform(1200,3500))
beat(C['wake']+.15,.35);beat(C['wake']+1.0,.32);breath(C['wake']+.5,.24,1.0)
[crunch(C['stream']+.2+i*np.pi/6,.2) for i in range(12)];[tick(C['stream']+.2+i*.33,.12,1700) for i in range(11)]
[crunch(C['help']+.1+i*.3,.2) for i in range(5)]
[scr(C['detail']+.1+i*.13,.08,.04) for i in range(14)]
def ping(at,m,g):x=X(1.1);f=hz(m);put(fx,np.sin(2*np.pi*f*x)*np.exp(-5*x)*np.minimum(1,x/.004),at,g)
for i in range(12):ping(C['lights']+.05+i*.105,(72,76,79,84)[i%4],.05)
for i in range(10):tick(C['one']+.12+i*.11,.18,900)
ping(C['one']+1.35,84,.1)
# the quiet scenes would drown next to the storm, so lift them
fx*=lev([(0,1.6),(C['storm']-.05,1.9),(C['storm'],1),(h-.15,1),(h,.8),(h+1.4,.9),(C['wake']-.1,1),(C['wake'],1.8),(C['quiet'],1.8),(C['stream'],2.8),(C['lights']-.1,2),(C['lights'],1.4),(C['one'],1.6),(C['jungle'],3.2),(D,2.5)])
mix(h,end)
