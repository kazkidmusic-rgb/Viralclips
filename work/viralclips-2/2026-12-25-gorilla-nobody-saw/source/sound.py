exec(open('src/sfx.py').read())
# music: a light, curious music-box tune written for this video; no jump scare, on purpose
mel=[(0,64),(2,67),(3,69),(4,71),(8,69),(10,67),(12,64),(16,62),(18,66),(20,69),(24,67),(32,64),(34,67),(35,71),(36,72),(40,71),(42,69),(44,66),(48,64)]
Em,C_,D_,Bm=(52,59,64,67),(48,55,60,64),(50,57,62,66),(47,54,59,62)
har=[(0,Em,8),(8,C_,8),(16,D_,8),(24,Em,8),(32,C_,8),(40,Bm,8),(48,Em,8)]
end=C['end'];tune(mel,har,.46,56,end-.2)
drone([(0,.12),(C['brain']-.05,.12),(C['brain'],.02),(C['bizarre'],.01),(C['walk']-.1,.12),(C['walk'],.07),(C['stop'],.09),(C['pound'],.1),(C['never'],.02),(C['staring'],.05),(C['term'],.03),(C['beam'],.08),(C['unset'],.16),(C['look']-.05,.12),(C['look'],.03),(C['without'],.07),(end,.01),(D,0)])
def bounce(at,g=.5):thud(at,g,118,20);tick(at,g*.35,900)
def catch(at,g=.3):put(fx,bp(nz(.05),300,1800)*np.exp(-X(.05)*70),at,g*2)
def squeak(at,g):
    d=.07+.09*R.random();n=int(d*sr);f=np.linspace(1500+900*R.random(),2100+900*R.random(),n);p=np.cumsum(f)/sr;put(fx,(np.sin(2*np.pi*p)+.4*np.sin(4*np.pi*p))*fade(n,.01,.04),at,g)
def play(a,b,g=1):
    x=np.ceil(a/.72)*.72
    while x<b:bounce(x+.25,.42*g);catch(x+.5,.3*g);x+=.72
    x=a+.3
    while x<b:squeak(x,.035*g);x+=.5+R.random()*.9
scr(0,1.1,.09)
for k in('brain','screen','task','count','never','staring','term','look'):scr(C[k],.35,.045)
growl(.9,1.9,.3,42);thud(2.2,.8,46,6)
for i in range(3):breath(C['brain']+.3+i*.9,.07,.8)
n_=int(5.4*sr);put(fx,(bp(nz(5.4),200,900)[:n_]*.5+.12*np.sign(np.sin(2*np.pi*22*X(5.4))))*fade(n_,.3,.3),C['screen']+.1,.14)
play(C['screen']+.6,C['task']-.1,.45);tick(C['task']+.1,.8,1400);bounce(C['task']+.55,.5)
play(C['count'],C['bizarre'],1);n=0
while C['count']+n*.72<C['bizarre']-.2:tick(C['count']+n*.72+.02,.35,2300);n+=1
play(C['bizarre'],C['walk'],.7);rev(C['walk']-.1,1.6,.25)
play(C['walk'],C['stop'],.6);[thud(C['walk']+.2+i*.52,.75,64,9) for i in range(7)]
play(C['stop'],C['pound'],.3);thud(C['stop']+.1,.9,58,8);breath(C['stop']+.7,.2,.8)
[thud(C['pound']+.14+i*.2856,1.15,88,13) for i in range(8)]
play(C['away'],C['never'],.5);[thud(C['away']+.2+i*.52,.7-.13*i,64,9) for i in range(4)]
tick(C['never']+.5,.8,1100);tick(C['never']+1.45,.9,900);bow(C['never']+1.5,1.2,.014,440,430,2)
play(C['staring'],C['term'],.35);[tick(C['staring']+.3+i*.5,.3,2000) for i in range(5)]
whoosh(C['term']+1.2,.5,.2);thud(C['term']+1.65,.5,70,10)
play(C['beam'],C['unset'],.5);[thud(C['beam']+1.5+i*.7,.42,56,8) for i in range(6)]
bow(C['unset'],2.3,.02,330,350,4);breath(C['unset']+.4,.26,1.6);beat(C['unset']+1.2,.6)
[tick(C['look']+.2+i*.5,.45,1800+300*(i%2)) for i in range(int((end-C['look']-.3)/.5))]
bow(C['without']+.2,2.6,.012,520,505,3);[bounce(end+x,g) for x,g in((.37,.5),(1.1,.35),(1.85,.2))]
mix(None,end,(64,67,71,76,79))
