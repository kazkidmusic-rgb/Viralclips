exec(open('src/sfx.py').read())
# music: a low, uneasy tune written for this video. One scare: the horse, after the last word (h). The artist's scenes stay quiet.
mel=[(0,57),(3,60),(4,63),(8,62),(11,60),(12,56),(16,57),(20,64),(24,63),(32,57),(35,60),(36,65),(40,64),(43,63),(44,60),(48,57)]
Am,F1,Dm,E7=(45,52,57,60),(41,48,53,56),(38,50,53,57),(40,47,52,56)
har=[(0,Am,8),(8,F1,8),(16,Am,8),(24,E7,8),(32,Dm,8),(40,E7,8),(48,Am,8)]
h=float(open('out/hit.txt').read());end=C['end'];tune(mel,har,.5,56,end-.2,quiet=((C['midnight']-.2,end),))
drone([(0,.15),(C['exists'],.05),(C['called'],.18),(C['behind'],.07),(C['theory'],.15),(C['then'],.24),(C['tall'],.16),(C['artist'],.08),(C['accident'],.05),(C['accident']+4,.03),(C['died'],.02),(C['installed'],.05),(C['cursed'],.17),(C['midnight'],.22),(h-1.0,.3),(h-.4,0),(h,.1),(end,.01),(D,0)])
def gate(L):
    p=[]
    for a,b,g in L:p+=[(a,0),(a+.2,g),(b-.2,g),(b,0)]
    return p
wind(gate([(0,C['exists'],.24),(C['called'],C['behind'],.16),(C['then'],C['artist'],.26),(C['accident'],C['installed'],.06),(C['cursed'],h-.45,.27)]))
def jet(at,d,g):n=int(d*sr);x=X(d);y=bp(nz(d),160,1500)[:n]+.8*lp(nz(d),220)[:n];put(fx,y*np.sin(np.linspace(0,np.pi,n))**1.6,at,g)
def hoof(at,g=1):thud(at,g,66,11);tick(at,g*.9,620);tick(at+.02,g*.5,1150);crunch(at+.03,.12*g)
def snort(at,g=.5,d=.75):n=int(d*sr);x=X(d);y=bp(nz(d),180,1900)[:n]*(.55+.45*np.sign(np.sin(2*np.pi*(34-12*x/d)*x)));put(fx,y*np.exp(-3.2*x/d)*np.minimum(1,x/.05),at,g)
def neigh(at,d,g,f=900):n=int(d*sr);x=X(d);k=x/d;fr=f*(1+.45*np.sin(np.pi*np.minimum(1,k*1.6))-.55*k)*(1+.11*np.sin(2*np.pi*13*x));p=2*np.pi*np.cumsum(fr)/sr;y=np.sin(p)+.7*np.sin(2*p)+.5*np.sin(3*p)+.3*np.sin(4.02*p)+.35*bp(nz(d),900,4200)[:n];y=np.tanh(1.6*y)*(.7+.3*np.sin(2*np.pi*13*x+1));put(fx,y*fade(n,.04,.5),at,g)
def metal(at,d,g):creak(at,d,30,46,g);creak(at+.05,d,52,70,g*.6)
scr(0,1.1,.09)
for k in('exists','called','behind','theory','tall','artist','installed','cursed'):scr(C[k],.35,.045)
steps(.3,6,.42,.25,85);growl(3.3,1.7,.5,44);swell(3.0,1.0,.07);snort(4.9,.4)
jet(C['exists'],3.8,.3)
growl(C['called']+.1,1.5,.5,42);beat(C['called']+.3,.6);snort(C['called']+1.0,.5)
bow(C['behind']+.3,2.5,.025,330,318,4);scr(C['behind']+1,.35,.2)
[thud(C['theory']+.6+i*.7,1.0,50,6) for i in range(3)];metal(C['theory']+.6,1.0,.35);[tick(C['theory']+1.2+i*.31,.4,900) for i in range(11)];steps(C['theory']+2.3,6,.36,.2,70);whisper(C['theory']+5.0,3.0,.09);bow(C['theory']+4.7,3.4,.03,415,392,4)
for q in(.55,.8):thud(C['then']+q+.05,1.5,38,2.4);crack(C['then']+q,.5)
growl(C['then']+.7,1.2,.7,40);[hoof(C['then']+.2+i*.17,.4) for i in range(2)]
bow(C['tall']+.1,2.0,.03,190,250,4);[hoof(C['tall']+2.2+i*.62,1.1) for i in range(3)];snort(C['tall']+4.1,.55)
[scr(C['artist']+.6+i*.7,.4,.09) for i in range(4)];creak(C['artist']+1.4,.8,26,32,.12)
# respectful: a creak and the lamp going down, nothing more
creak(C['accident']+3.7,.9,22,18,.16);tick(C['accident']+5.6,.4,700)
jet(C['installed'],4.0,.16);metal(C['installed']+.3,2.2,.28);thud(C['installed']+2.75,1.3,52,7)
whisper(C['cursed']+.4,2.6,.1);growl(C['cursed']+1.6,1.6,.45,43);beat(C['cursed']+.5,.5);beat(C['cursed']+1.6,.55)
steps(C['midnight']+.1,int((h-.8-C['midnight'])/.5),.5,.34,80)
[beat(C['midnight']+.4+i*.8,.5+i*.12) for i in range(3)];hoof(h-1.3,.9);hoof(h-.95,1.2);snort(h-.72,.35,.35)
scare(h,1.0);neigh(h,1.15,.5);neigh(h+.03,1.0,.3,1230);hoof(h,1.6)
mix(h,end,(57,60,64,69,72))
