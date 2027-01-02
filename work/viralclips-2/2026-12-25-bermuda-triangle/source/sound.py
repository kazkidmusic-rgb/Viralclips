exec(open('src/sfx.py').read())
# music: a slow, dark sea tune written for this video; no jump scare
mel=[(0,62),(3,65),(4,69),(8,67),(11,65),(12,62),(16,60),(19,62),(20,65),(24,64),(32,62),(35,67),(36,70),(40,69),(43,65),(44,64),(48,62)]
Dm,Bb,Gm,Am=(50,57,62,65),(46,53,58,62),(43,55,58,62),(45,52,57,61)
har=[(0,Dm,8),(8,Bb,8),(16,Am,8),(24,Dm,8),(32,Gm,8),(40,Am,8),(48,Dm,8)]
end=C['end'];tune(mel,har,.5,56,end-.2,tr=2)
drone([(0,.12),(C['called'],.07),(C['famous'],.05),(C['none'],.13),(C['wonder'],.1),(C['aliens'],.14),(C['portal'],.2),(C['science'],.12),(C['twist'],.1),(C['noaa'],.02),(C['why'],.18),(C['legend'],.05),(end,.01),(D,0)])
def gate(L):
    p=[]
    for a,b,g in L:p+=[(a,0),(a+.2,g),(b-.2,g),(b,0)]
    return p
# deep waves: slow swells of low noise
w=lp(nz(D),420)[:N]*(.35+.65*np.sin(np.pi*T0/3.4)**2)+.25*bp(nz(D),500,2200)[:N]*np.sin(np.pi*T0/3.4+.5)**6
q=gate([(0,C['called'],.55),(C['none'],C['wonder'],.55),(C['wonder'],C['aliens'],.3),(C['aliens'],C['portal'],.5),(C['science'],C['twist'],.75),(C['why'],C['legend'],.55)])
fx+=w*np.interp(T0,[a for a,_ in q],[b for _,b in q])
wind(gate([(0,C['called'],.1),(C['none'],C['wonder'],.16),(C['science'],C['science']+2.3,.3),(C['science']+4,C['twist'],.3),(C['why'],C['legend'],.13)]))
def prop(at,d,g,f=62,fo=.6):
    n=int(d*sr);x=X(d);k=f*(1+.03*np.sin(2*np.pi*.7*x));p=2*np.pi*np.cumsum(k)/sr;y=(np.sign(np.sin(p))*.35+np.sin(2*p)*.5+np.sin(3.02*p)*.3)*(.75+.25*np.sin(2*np.pi*23*x));put(fx,lp(y,900)*fade(n,.3,fo),at,g)
def radio(a,d,g):n=int(d*sr);y=nz(d)[:n];put(fx,(bp(y,600,2600)*(.35+.65*(np.sin(2*np.pi*5.3*X(d))*np.sin(2*np.pi*3.1*X(d))>0)))*fade(n,.03,.02),a,g)
def ufot(at,d,g=.07,f=520):n=int(d*sr);x=X(d);put(fx,(np.sin(2*np.pi*np.cumsum(f*(1+.09*np.sin(2*np.pi*5.5*x)+.15*np.sin(2*np.pi*.35*x)))/sr))*fade(n,.3,.4),at,g)
scr(0,1.1,.09)
for k in('called','between','famous','noaa','why','legend'):scr(C[k],.35,.045)
prop(.3,4.6,.06,58,1.6);bow(3.4,2.0,.018,415,392,4)
[scr(C['called']+.35+i*.34,.32,.26) for i in range(3)]
[tick(C['between']+x,.8,1300) for x in(.5,1.2,1.8)];[scr(C['between']+2.6+i*.38,.3,.16) for i in range(6)];bow(C['between']+2.8,3.4,.016,370,349,4)
thud(C['famous']+.3,.8,70,10);radio(C['famous']+.6,2.6,.07)
[prop(C['five']+i*.55,2.7,.085,60+i*3,.9) for i in range(5)];radio(C['five']+.4,4.2,.05)
prop(C['none'],1.3,.07,58,1.1);radio(C['none'],.95,.12)   # the radio stops dead
prop(C['rescue'],3.1,.13,48,1.1);radio(C['rescue']+.2,2.4,.09);swell(C['rescue']+2.2,1.4,.04)
whisper(C['wonder']+.4,3.2,.09);[tick(C['wonder']+.7+i*.5,.6,1000) for i in range(3)]
ufot(C['aliens'],2.0,.1,470);creak(C['aliens']+.5,1.2,22,30,.3)
swell(C['portal']+.2,3.2,.07);n=int(4.1*sr);x=X(4.1);put(fx,np.sin(2*np.pi*np.cumsum(70+22*np.sin(2*np.pi*.6*x))/sr)*fade(n,.5,.4),C['portal'],.5);[creak(C['portal']+.6+i*1.5,.9,18,26,.3) for i in range(2)]
def thunder(at,g):thud(at,1.6*g,40,2.2);n=int(1.8*sr);put(fx,lp(nz(1.8),260)[:n]*np.exp(-2.1*X(1.8)),at+.04,1.5*g);crack(at,.4*g)
# lightning is drawn every 1.5 s of film time
k=np.ceil(C['science']/1.5)*1.5
while k<C['twist']-.3:thunder(k,.8 if not C['science']+2.2<k<C['science']+4 else .35);k+=1.5
n=int(6*sr);put(fx,bp(nz(6),1800,7000)[:n]*fade(n,.3,.4),C['science'],.05);creak(C['science']+.6,1.4,20,28,.35);[tick(C['science']+2.4+i*.19,.9,1900) for i in range(8)]
thud(C['twist']+.05,.8,55,6)
thud(C['noaa']+1,.35,130,20);[scr(C['noaa']+3+i*.35,.3,.16) for i in range(5)];thud(C['noaa']+5.4,.45,120,20);[tick(C['noaa']+.5+i*.62,.4,1500) for i in range(13)]
growl(C['why']+.6,1.8,.35,44);beat(C['why']+.4,.5);beat(C['why']+1.4,.55);beat(C['why']+2.4,.6)
swell(C['legend']+.5,2.8,.05);creak(C['legend']+.6,2.4,20,30,.25);thud(C['legend']+3.4,.9,52,7);page_=bp(nz(.5),700,5200)[:int(.5*sr)]*np.sin(np.linspace(0,np.pi,int(.5*sr)))**1.5;put(fx,page_,C['legend']+.1,.3)
mix(None,end,(62,65,69,74,77))
