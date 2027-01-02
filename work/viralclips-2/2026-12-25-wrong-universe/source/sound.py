exec(open('src/sfx.py').read())
# music: a dreamy, slightly wrong music box, written for this video; no jump scare
mel=[(0,69),(3,72),(4,76),(8,75),(11,72),(12,69),(16,68),(19,71),(20,76),(24,74),(32,72),(35,69),(36,65),(40,68),(43,71),(44,72),(48,69)]
Am,F1,E7,C1=(45,52,57,60),(41,48,53,57),(40,47,52,56),(48,52,55,60)
har=[(0,Am,8),(8,F1,8),(16,E7,8),(24,Am,8),(32,F1,8),(40,E7,8),(48,Am,8)]
end=C['end'];tune(mel,har,.5,56,end-.2,tr=-5)
drone([(0,.12),(C['mandela'],.04),(C['released'],.02),(C['beginning'],.14),(C['tail'],.03),(C['evidence'],.13),(C['timeline'],.09),(C['psych'],.02),(C['change'],.03),(C['question'],.13),(C['never'],.08),(C['know'],.14),(end,.01),(D,0)])
def murmur(a,d,g):n=int(d*sr);y=nz(d)[:n];put(fx,bp(y,220,900)*(.55+.45*np.sin(2*np.pi*3.7*X(d))*np.sin(2*np.pi*1.3*X(d)+1))*fade(n,.15,.2),a,g)
def static(at,d,g):n=int(d*sr);y=nz(d)[:n]*(np.repeat(R.random(n//600+1),600)[:n]>.35);put(fx,bp(y,900,6000)*fade(n,.005,.02),at,g)
def warp(at,d,a,b,g):x=X(d);f=np.linspace(a,b,len(x))*(1+.03*np.sin(2*np.pi*6*x));put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*fade(len(x),.15,.25),at,g)
def page(at,g=.3):n=int(.5*sr);put(fx,bp(nz(.5),700,5200)[:n]*np.sin(np.linspace(0,np.pi,n))**1.5*(1+.6*np.sin(2*np.pi*19*X(.5))),at,g)
scr(0,1.1,.09)
for k in('mandela','headlines','released','tail','brands','psych','change','never'):scr(C[k],.35,.045)
warp(.9,1.7,180,420,.05);whoosh(.9,1.2,.25);bow(1.2,1.6,.018,520,560,4)
static(C['mandela']+.05,.35,.16);murmur(C['mandela']+.4,5.8,.1);[thud(C['mandela']+1+i*.4,.3,90,14) for i in range(3)]
static(C['news'],.2,.16);murmur(C['news']+.2,1.4,.14)
[put(fx,(np.sin(2*np.pi*196*X(2.2))+.5*np.sin(2*np.pi*392.7*X(2.2)))*np.exp(-2*X(2.2)),C['funeral']+.05,.09)]
[(page(C['headlines']+i*.2,.3),thud(C['headlines']+.1+i*.2,.35,120,20)) for i in range(3)]
creak(C['released']+.2,1.0,24,34,.35);thud(C['released']+1.2,.8,60,8);murmur(C['released']+1.0,2.3,.16);[tick(C['released']+3.3+i*.35,1.1,1300) for i in range(3)];scr(C['released']+3.4,.4,.2)
warp(C['beginning'],1.9,300,620,.045);whoosh(C['beginning']+.1,1.4,.3)
[tick(C['tail']+.3+i*.12,.4,2100) for i in range(3)];warp(C['tail']+1.9,.4,500,340,.05);scr(C['tail']+2.35,.45,.22)
i=0
while C['brands']+1+i*.5<C['evidence']-.1:tick(C['brands']+1+i*.5,1,900);tick(C['brands']+1.05+i*.5,.8,1400);i+=1
warp(C['evidence']+1.5,1.5,220,440,.05);warp(C['evidence']+1.5,1.5,220,165,.05);whoosh(C['evidence']+1.5,1.4,.4);crack(C['evidence']+1.5,.25)
steps(C['timeline']+.1,8,.42,.25,95);bow(C['timeline']+.2,3.4,.016,700,680,3);warp(C['timeline']+1.8,.8,600,900,.03)
murmur(C['psych']+.1,.1,.01);[scr(C['psych']+.7+i*.45,.3,.13) for i in range(4)]
[scr(C['change']+.3+i*.38,.35,.16) for i in range(5)];[warp(C['change']+2.7+i*.16,.18,500+i*70,640+i*70,.045) for i in range(5)];whisper(C['change']+3.0,2.6,.08)
x=C['question']+.1
while x<C['never']-.1:tick(x,1.2,1100);x+=.5
[scr(C['never']+.9+i*.16,.2,.24) for i in range(8)]
whisper(C['know']+.1,2.0,.07);warp(C['know']+.1,2.3,330,311,.035);beat(C['know']+.4,.4);beat(C['know']+1.3,.45)
mix(None,end,(57,64,69,72,76))
