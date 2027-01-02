exec(open('src/sfx.py').read())
# music: curious at first, full of wonder later; written for this video; no jump scare
mel=[(0,60),(3,64),(4,67),(8,69),(11,67),(12,64),(16,62),(19,65),(20,69),(24,67),(32,64),(35,67),(36,72),(40,71),(43,67),(44,62),(48,64)]
Cj,Am,F1,G1=(48,55,60,64),(45,52,57,60),(41,48,53,57),(43,50,55,59)
har=[(0,Cj,8),(8,Am,8),(16,F1,8),(24,Cj,8),(32,Am,8),(40,G1,8),(48,Cj,8)]
end=C['end'];tune(mel,har,.5,56,end-.2,tr=2)
drone([(0,.04),(C['disc'],.13),(C['hide'],.1),(C['photo'],.05),(C['ice'],.1),(C['but'],.13),(C['greek'],.02),(C['shadows'],.03),(C['sat'],.06),(C['test'],.01),(C['curve'],.05),(C['trust'],.05),(end,.01),(D,0)])
def gate(L):
    p=[]
    for a,b,g in L:p+=[(a,0),(a+.25,g),(b-.25,g),(b,0)]
    return p
wind(gate([(C['disc'],C['hide'],.06),(C['ice'],C['but'],.28),(C['greek'],C['shadows'],.05)]))
def murmur(a,d,g):n=int(d*sr);y=nz(d)[:n];put(fx,bp(y,220,950)*(.55+.45*np.sin(2*np.pi*3.7*X(d))*np.sin(2*np.pi*1.3*X(d)+1))*fade(n,.3,.3),a,g)
def bell(at,m=84,g=.05):x=X(1.6);f=440*2**((m-69)/12);put(fx,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.76*f*x))*np.exp(-3.2*x),at,g)
def beep(at,f=1250,g=.05):x=X(.14);put(fx,np.sin(2*np.pi*f*x)*np.hanning(len(x)),at,g)
def bird(at):
    for k in range(3):x=X(.09);f=np.linspace(2900+R.random()*500,3700,len(x));put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*np.hanning(len(x)),at+k*.13,.035)
scr(0,1.1,.09)
for k in('hide','photo','greek','shadows','test','cities','curve','trust'):scr(C[k],.35,.045)
whoosh(1.7,.8,.35);creak(1.75,.7,50,24,.35);thud(2.4,.8,80,12)
swell(C['disc']+.2,3.2,.05);bow(C['disc']+.4,2.6,.016,392,370,3)
[creak(C['hide']+.7+i*.35,.3,50,66,.16) for i in range(5)];whoosh(C['hide']+.7,1.5,.35);steps(C['hide']+.75,4,.36,.25,85);whisper(C['hide']+2.4,1.9,.09);thud(C['hide']+2.5,.4,110,18)
tick(C['photo']+.4,2,1600);tick(C['photo']+.47,1.6,2300);[scr(C['photo']+.95+i*.36,.33,.2) for i in range(6)]
[creak(C['ice']+x,1.1,16,24,.4) for x in(.6,2.6,4.9)];[crack(C['ice']+x,.22) for x in(1.4,3.7)];bow(C['ice']+2.5,2.1,.015,620,600,3);wv=lp(nz(6.5),500)[:int(6.5*sr)]*(.4+.6*np.sin(np.pi*X(6.5)/2.6)**2);put(fx,wv*fade(len(wv),.3,.3),C['ice'],.35)
swell(C['but']+.2,1.8,.06);tick(C['but']+.6,.8,900)
[bird(C['greek']+x) for x in(.5,2.2,3.7)];thud(C['greek']+.6,.6,120,20);scr(C['greek']+.7,2.0,.1);bell(C['greek']+1.6,79)
[(thud(C['shadows']+.15+i*1.1,.4,130,22),bell(C['shadows']+.2+i*1.1,76+i*4,.045)) for i in range(3)];swell(C['shadows']+2.6,2.6,.05)
[beep(C['sat']+.3+i*.9) for i in range(6)];[beep(C['sat']+.47+i*.9,1250,.022) for i in range(6)];scr(C['sat']+2.8,.5,.2);bell(C['sat']+3.5,83)
[bird(C['test']+x) for x in(.2,1.5,2.5)];thud(C['test']+.5,.7,110,18);bell(C['test']+1,79)
[(thud(C['cities']+.1+i*.35,.4,130,22),scr(C['cities']+1.4+i*.25,.4,.15)) for i in range(3)];[tick(C['cities']+2.9+i*.5,1.2,1200) for i in range(4)]
[bell(C['curve']+.2+i*.12,72+[0,2,4,7,9,12,14][i],.035) for i in range(7)];[scr(C['curve']+1.2+i*.3,.35,.16) for i in range(3)];swell(C['curve']+2.0,1.5,.05);bell(C['curve']+3,88)
murmur(C['trust']+.3,7.6,.17);thud(C['trust']+3.6,.5,110,18);tick(C['trust']+2.6,.8,1000)
mix(None,end,(60,64,67,72,79))
