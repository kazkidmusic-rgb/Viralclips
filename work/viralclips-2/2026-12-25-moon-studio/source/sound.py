exec(open('src/sfx.py').read())
# music: a slow tune, mysterious at first and full of wonder later, written for this video; no jump scare
mel=[(0,57),(3,64),(4,69),(8,67),(11,64),(12,62),(16,60),(19,64),(20,72),(24,71),(28,69),(32,65),(35,69),(36,72),(40,74),(43,72),(44,67),(48,69)]
Am,G_,F1,C1=(45,52,57,60),(43,50,55,59),(41,48,53,57),(48,52,55,60)
har=[(0,Am,8),(8,G_,8),(16,F1,8),(24,Am,8),(32,F1,8),(40,C1,8),(48,Am,8)]
end=C['end'];tune(mel,har,.5,56,end-.2,tr=7)
drone([(0,.07),(C['tv'],.03),(C['notice'],.06),(C['flag'],.1),(C['staged'],.09),(C['twist'],.12),(C['hand'],.05),(C['laser'],.05),(C['photos'],.07),(C['evidence'],.05),(end,.01),(D,0)])
def reel(a,b,g):
    x=a
    while x<b:tick(x,g,1500);x+=.0625
def radio(a,d,g):n=int(d*sr);y=nz(d)[:n];put(fx,(bp(y,600,2600)*(.35+.65*(np.sin(2*np.pi*5.3*X(d))*np.sin(2*np.pi*3.1*X(d))>0)))*fade(n,.05,.1),a,g)
def beep(at,f=1500,d=.22,g=.035):x=X(d);put(fx,np.sin(2*np.pi*f*x)*fade(len(x),.008,.02),at,g)
def helmet(a,b,g=.14):
    x=a
    while x<b-.9:breath(x,g,.95);x+=1.6
def clunk(at,g=1):thud(at,g,72,13);tick(at,g,700);tick(at+.05,g*.6,1200)
scr(0,1.1,.09)
for k in('tv','notice','stars','shadows','camera','terrain','laser','photos'):scr(C[k],.35,.045)
helmet(.2,2.0);reel(1.6,C['tv'],.16);whoosh(1.7,2.2,.12);clunk(4.4,.6)
radio(C['tv']+.2,4.4,.1);[beep(C['tv']+x) for x in(.5,2.6,4.3)];[thud(C['tv']+.5+i*.92,.2,80,12) for i in range(5)]
bow(C['notice']+.4,2.4,.016,430,415,3);[scr(C['notice']+.6+i*.8,.4,.06) for i in range(3)]
[whoosh(C['flag']+i*.6,.5,.2) for i in range(4)];scr(C['flag']+.6,.6,.18)
helmet(C['stars'],C['shadows'],.16);thud(C['stars']+.45,.6,60,8)
[scr(C['shadows']+.6+i*.45,.3,.2) for i in range(3)];bow(C['shadows']+.3,2.6,.014,390,372,3)
reel(C['staged'],C['twist']+.5,.2);thud(C['staged']+1,.6,190,26);tick(C['staged']+1,1.4,1700)
clunk(C['twist']+.55,1.5);swell(C['twist']+.9,1.0,.05)
helmet(C['hand'],C['camera'],.14);[(creak(C['hand']+.1+i*.42,.3,70,90,.16),whoosh(C['hand']+.1+i*.42,.35,.12)) for i in range(4)]
tick(C['camera']+1,2.2,1600);tick(C['camera']+1.08,1.8,2300);whoosh(C['camera']+1.3,.5,.22);thud(C['camera']+1.8,.35,120,20)
[thud(C['terrain']+.5+i*.55,.55,110,18) for i in range(3)];[scr(C['terrain']+2.2+i*.12,.25,.14) for i in range(3)]
def pulse(at):
    for k,g in((0,.07),(.8,.05)):x=X(.55);f=np.linspace(700,1500,len(x)) if k==0 else np.linspace(1500,700,len(x));put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*fade(len(x),.02,.3),at+k,g)
i=0
while C['laser']+i*1.6<C['photos']-1:pulse(C['laser']+i*1.6);i+=1
thud(C['laser']+2,.4,110,16)
[scr(C['photos']+.4+i*.5,.35,.2) for i in range(4)];thud(C['photos']+2.5,.8,62,8);bow(C['photos']+2.5,1.8,.016,440,425,3)
helmet(C['evidence']+.2,end-.6,.12);[beep(C['evidence']+x) for x in(.4,2.9)];swell(C['evidence']+.2,3.4,.035)
mix(None,end,(64,69,72,76,81))
