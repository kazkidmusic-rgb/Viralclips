exec(open('src/sfx.py').read())
# music: a tense, slow desert tune written for this video; no jump scare, on purpose
mel=[(0,62),(3,65),(4,69),(8,68),(11,65),(12,62),(16,61),(19,64),(20,70),(24,69),(32,62),(35,67),(36,70),(40,69),(42,65),(44,64),(48,62)]
Dm,Bb,Gm,Am=(50,57,62,65),(46,53,58,62),(43,55,58,62),(45,52,57,61)
har=[(0,Dm,8),(8,Bb,8),(16,Am,8),(24,Dm,8),(32,Gm,8),(40,Am,8),(48,Dm,8)]
end=C['end'];tune(mel,har,.5,56,end-.2)
drone([(0,.1),(C['strange'],.12),(C['really'],.15),(C['stories'],.08),(C['sky'],.09),(C['docs'],.03),(C['spy'],.12),(C['high'],.05),(C['ground'],.09),(C['half'],.03),(C['secrets'],.05),(C['aliens'],.16),(C['none'],.07),(end,.01),(D,0)])
def gate(L):
    p=[]
    for a,b,g in L:p+=[(a,0),(a+.15,g),(b-.15,g),(b,0)]
    return p
wind(gate([(0,C['stories']+3.9,.17),(C['sky'],C['docs'],.12),(C['spy'],C['high'],.1),(C['ground'],C['half'],.12),(C['none'],end,.07)]))
def crickets(a,b,g):
    x=a
    while x<b:
        for k in range(3):
            y=X(.045);put(fx,np.sin(2*np.pi*4300*y)*np.hanning(len(y)),x+k*.065,g)
        x+=.62+R.random()*.12
crickets(.3,C['stories'],.045);crickets(C['sky'],C['docs'],.045);crickets(C['ground'],C['half'],.03)
def hum(a,b,g,f=60):n=int((b-a)*sr);x=X(b-a);put(fx,(np.sign(np.sin(2*np.pi*f*x))*.3+np.sin(2*np.pi*2*f*x))[:n]*(.8+.2*np.sin(2*np.pi*.9*x))*fade(n,.3,.3),a,g)
def ufot(at,d,g=.07,f=520):n=int(d*sr);x=X(d);put(fx,(np.sin(2*np.pi*np.cumsum(f*(1+.09*np.sin(2*np.pi*5.5*x)+.15*np.sin(2*np.pi*.35*x)))/sr))*fade(n,.3,.4),at,g)
def jet(at,d,g):n=int(d*sr);x=X(d);y=bp(nz(d),160,1500)[:n]+.8*lp(nz(d),220)[:n];put(fx,y*np.sin(np.linspace(0,np.pi,n))**1.6,at,g)
def page(at,g=.3):n=int(.5*sr);put(fx,bp(nz(.5),700,5200)[:n]*np.sin(np.linspace(0,np.pi,n))**1.5*(1+.6*np.sin(2*np.pi*19*X(.5))),at,g)
def stamp(at,g=1):thud(at,g,84,13);tick(at,g,750)
def metal(at,d,g):creak(at,d,30,46,g);creak(at+.05,d,52,70,g*.6)
scr(0,1.1,.09)
for k in('strange','stories','sky','docs','high','ground','half','secrets'):scr(C[k],.35,.045)
hum(.2,C['strange'],.045);bow(3.0,1.8,.02,560,600,4);[tick(4.7,.5,900)]
breath(C['strange']+.3,.2,1.3);beat(C['strange']+.9,.5)
hum(C['really'],C['stories'],.05,50);metal(C['really']+.6,1.2,.5);thud(C['really']+1.8,.6,55,7);swell(C['really']+1.2,1.6,.04)
[tick(C['stories']+.2+i*.23+R.random()*.1,.5,1900) for i in range(14)];ufot(C['stories']+.3,3.2,.04,330)
def bub_(at):x=X(.12);f=np.linspace(260+R.random()*200,700,len(x));put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*np.hanning(len(x)),at,.12)
[bub_(C['stories']+4+i*.13) for i in range(11)];thud(C['stories']+3.9,.5,70,9)
hum(C['stories']+5.5,C['sky'],.05,55);[tick(C['stories']+5.7+i*.3,.45,2100) for i in range(11)];metal(C['stories']+5.5,.6,.25)
ufot(C['sky']+.1,4.0,.085,560)
page(C['docs']+1.5,.5);[page(C['docs']+2.1+i*.4,.12) for i in range(3)];stamp(C['docs']+3.5,1.2);thud(C['docs']+.5,.35,140,22)
metal(C['spy']+.1,.9,.5);thud(C['spy']+1.1,1.1,48,6);jet(C['spy']+.7,1.7,.4)
jet(C['high'],6.2,.45);jet(C['high']+2,5.5,.2);[scr(C['high']+3.2+i*.2,.2,.13) for i in range(3)]
jet(C['ground'],4.2,.22);thud(C['ground']+1.2,.45,140,22);bow(C['ground']+.4,2.6,.014,480,466,3)
[tick(C['half']+.2+i*.1,.6,1200) for i in range(9)];[(page(C['half']+2.25+i*.35,.3),thud(C['half']+2.6+i*.35,.3,130,24)) for i in range(5)];thud(C['half']+4.4,.5,90,14)
stamp(C['secrets']+.56,1.3)
thud(C['aliens']+.02,.9,60,8);ufot(C['aliens']+.1,1.4,.09,430)
whoosh(C['none'],.7,.5);thud(C['none']+.1,.6,52,6);bow(C['none']+.9,2.1,.012,600,585,2);creak(C['none']+2.3,.7,36,48,.14)
ufot(end+.4,1.7,.03,620)
mix(None,end,(62,65,69,74,77))
