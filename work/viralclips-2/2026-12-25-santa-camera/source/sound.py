exec(open('src/sfx.py').read())
# music: "Jolly Old Saint Nicholas" (19th century, public domain), turned to minor, on a slow music box
L1=[70,70,70,70,69,69,69,None,67,67,67,67,70,None,None,None];L2=[63,63,63,63,62,62,67,None,69,67,69,70,69,None,None,None];L3=[63,63,63,63,62,62,67,None,69,67,69,70,67,None,None,None]
mel=[(i,m) for i,m in enumerate(L1+L2+L1+L3) if m]
Gm,D7,Eb,Cm=(43,55,58,62),(50,57,60,66),(51,55,58,63),(48,55,60,63)
har=[(b,c,4) for b,c in zip(range(0,64,4),(Gm,D7,Gm,Gm,Cm,Gm,D7,D7,Gm,D7,Gm,Gm,Cm,Gm,D7,Gm))]
end=C['end'];h=Z(22)+.42;Q_=lambda *s:[C[x] for x in s]
tune(mel,har,.62,64,end-.3,quiet=((C['legs'],C['police']),(A(10)-.4,A(11)),(C['turned']+.4,C['lock']),(h-.6,C['found']+.3)))
drone([(0,.02),(C['notif'],.05),(C['roofcam'],.13),(C['wrong'],.18),(C['legs'],.24),(C['police'],.08),(C['again'],.14),(A(10),.2),(C['notif2'],.1),(C['treecam'],.18),(C['turned'],.22),(C['grin'],.28),(C['lock'],.12),(C['split'],.2),(C['wave'],.2),(C['window'],.18),(h,.3),(C['found']-.1,.2),(C['found'],.05),(C['cams'],.1),(C['walls'],.2),(end,.03)])
wind([(0,.1),(C['proof']-.1,.1),(C['proof'],0),(C['found']-.05,0),(C['found'],.1),(C['cams'],.02),(end,0)])
scr(0,1.1,.09)
for k in range(3):thud(1.3+k*.4,.3,190,25)
for k in('proof','footage','police','check','lock','last','window','found','cams'):scr(C[k],.35,.045)
def buzz(at,g=.5):
    for j in(0,.32):x=X(.24);put(fx,lp(np.sign(np.sin(2*np.pi*155*x)),900)*np.minimum(1,np.minimum(x/.01,(.24-x)/.03)),at+j,g*.35)
    for j,f in((0,988),(.14,1319)):x=X(.5);put(fx,np.sin(2*np.pi*f*x)*np.exp(-9*x),at+j,g*.3)
def static(at,d,g=.3):n=int(d*sr);y=nz(d)[:n]*(np.repeat(R.random(n//600+1),600)[:n]>.35);put(fx,bp(y,900,6000)*fade(n,.005,.02),at,g)
def laugh(at,n,g,f=150,dt=.21): # a hoarse, too slow laugh
    for i in range(n):
        d=.15;x=X(d);F0=f*(1-.035*i)*(1+.12*np.exp(-x*18));p=np.cumsum(np.full(len(x),1.)*F0)/sr;y=(2*(p%1)-1)*(1+.5*np.sin(2*np.pi*37*x))+.7*R.standard_normal(len(x));put(fx,(bp(y,550,1100)*1.4+.6*bp(y,1500,2500)+.35*lp(y,300))*fade(len(x),.02,.07),at+i*dt+R.uniform(-.015,.015),g*(1-.05*i))
def siren(at,d,g):x=X(d);f=720+230*np.sin(2*np.pi*.42*x);put(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),1100)*fade(len(x),.6,.9),at,g)
buzz(A(3)-.35,.9);static(C['roofcam'],.25,.3);bow(C['roofcam']+.3,2.4,.03,560,545,3)
static(C['wrong']+.62,.22,.35);crack(C['wrong']+.75,.3);growl(C['wrong']+.7,1.0,.4,38)
for a in(.35,.95):
    for j in range(3):crack(A(7)+a+j*.055,.55)
    static(A(7)+a,.16,.25);growl(A(7)+a,.7,.5,36)
bow(A(7)+.35,1.9,.05,720,760,5);[crack(Z(7)+j*.12,.3) for j in range(4)]
for j in range(3):x=X(.4);put(fx,(np.sin(2*np.pi*440*x)+np.sin(2*np.pi*480*x))*fade(len(x),.02,.03),C['police']+.1+j*.62,.05)
beat(C['police']+.4,.3);beat(C['police']+1.3,.3)
static(C['again'],.22,.3);static(A(10)-.42,.5,.45);steps(A(10)-.5,3,.17,.8,70);thud(A(10)+.1,.9,45,6);creak(A(10)+.5,1.0,28,44,.25)
buzz(A(12)-.35,1.0);beat(C['notif2']+.3,.35);beat(C['notif2']+1.1,.35)
breath(C['check']+.2,.25,1.1);static(C['treecam'],.25,.35);breath(C['treecam']+.7,.32,1.4);creak(C['treecam']+1.2,1.2,24,38,.22)
static(A(15)+.4,.3,.5);thud(A(15)+.55,1.1,44,5);crack(A(15)+.55,.5);bow(A(15)+.55,2.2,.06,800,860,6);growl(A(15)+.7,1.8,.5,38)
swell(C['turned']+.8,C['grin']-C['turned']-.7,.05);creak(C['grin']+.1,.8,22,48,.4);growl(C['grin'],1.5,.6,36);laugh(Z(16)-.1,4,.3,120,.2)
steps(C['lock']+.05,8,.2,.35,95);breath(C['lock']+.3,.22,.5);breath(C['lock']+1.0,.22,.5);thud(C['lock']+1.95,.9,75,9);tick(C['lock']+2.55,.8,1500);thud(C['lock']+2.6,.8,130,18)
breath(C['whisp']+.2,.2,.8);k=C['whisp']+.1
while k<C['last']:beat(k,.32);k+=.78
whisper(A(19)-.1,2.2,.12);static(A(19)+1.35,.2,.35);thud(A(19)+1.38,1.2,42,5);bow(A(19)+1.38,1.7,.075,900,980,6);growl(A(19)+1.4,1.5,.55,40)
breath(C['last']+.3,.22,1.0);static(C['wave'],.2,.3);[creak(C['wave']+.2+j*.39,.3,40,55,.22) for j in range(5)];bow(C['wave'],2.2,.03,610,590,4);laugh(Z(21)-.1,3,.22,125,.2)
nails(C['window']+.9,.7,.12);creak(C['window']+.2,.9,26,40,.2);laugh(A(22)+1.8,8,.42,140,.23);laugh(A(22)+2.0,7,.25,185,.25)
scare(h);laugh(h+.1,4,.6,95,.17);whoosh(C['found']-.8,.7,.25)
siren(C['found'],3.0,.05);tick(C['cams']+.2,.3);[tick(C['cams']+.25+j*.28,.45,1900) for j in range(4)]
[creak(C['cams']+.3+j*.7,.5,50,62,.1) for j in range(3)]
nails(A(25)+.6,.7,.16);[crack(A(25)+1.3+j*.07,.45) for j in range(4)];[tick(A(25)+1.55+j*.16,.6,1700) for j in range(5)];whisper(A(25)+1.6,3.0,.18);growl(A(25)+1.8,2.2,.4,34)
e=Z(25)+1.0;static(e-.2,.3,.4);thud(e,1.1,42,5);bow(e,1.5,.08,860,1060,6);laugh(e+.25,5,.4,110,.2)
mix(h,end,(55,67,70,74,79))
