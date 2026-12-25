exec(open('src/sfx.py').read())
# music: a slow, dreamy music-box lullaby written for this video; no jump scare, on purpose
mel=[(0,72),(3,71),(4,67),(8,69),(11,67),(12,64),(16,65),(19,67),(20,69),(24,67),(32,72),(35,74),(36,71),(40,68),(43,67),(44,65),(48,64)]
C1,A1,F1,Fm=(48,55,60,64),(45,52,57,64),(53,57,60,65),(53,56,60,65)
har=[(0,C1,8),(8,A1,8),(16,F1,8),(24,C1,8),(32,F1,8),(40,Fm,8),(48,C1,8)]
end=C['end'];tune(mel,har,.52,56,end-.2)
drone([(0,.03),(C['tell'],.02),(C['fake'],.06),(C['mall'],.05),(C['neverh'],.12),(C['strange'],.15),(C['report'],.05),(C['details'],.09),(C['fabric'],.09),(C['later'],.02),(C['rebuild'],.05),(C['certain'],.04),(C['think'],.06),(C['howmuch'],.12),(C['told'],.06),(end,.01),(D,0)])
def ting(at,g=.1,f=1568):x=X(1.4);put(fx,(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*2.01*f*x)*np.exp(-5*x))*np.exp(-3.2*x)*np.minimum(1,x/.004),at,g)
def page(at,g=.35):n=int(.55*sr);x=X(.55);put(fx,bp(nz(.55),700,5200)[:n]*np.sin(np.linspace(0,np.pi,n))**1.5*(1+.6*np.sin(2*np.pi*19*x)),at,g);tick(at+.5,.4,900)
def slap(at,g=.6):thud(at,g*.6,130,24);tick(at,g,1300)
# the mall: a far murmur, echoing steps, the chime before an announcement
def murmur(a,b,g):
    n=int((b-a)*sr);x=X(b-a);y=bp(nz(b-a),260,900)[:n];e=np.interp(x,np.linspace(0,b-a,int((b-a)*7)+2),R.random(int((b-a)*7)+2));put(fx,y*(.4+.8*e)*fade(n,.6,.6),a,g)
def chime(at,g=.08):[ting(at+i*.42,g,hz(m)) for i,m in enumerate((79,76,72))]
scr(0,1.1,.09)
for k in('tell','real','report','later','term','rebuild','certain','think','told'):scr(C[k],.35,.045)
page(.2);page(1.5,.2);[scr(1.9+i*.24,.2,.13) for i in range(5)];bow(2.6,1.5,.014,520,505,3)
[slap(C['tell']+1+i*.75,.6) for i in range(4)];thud(C['tell']+2.9,.35,140,22)
for i in range(3):slap(C['real']+i*.6+.1,.8);scr(C['real']+i*.6+.45,.16,.16);ting(C['real']+i*.6+.6,.05)
[scr(C['fake']+.2+i*.3,.26,.22) for i in range(6)];thud(C['fake']+2.0,.4,75,9);bow(C['fake']+1.7,1.1,.018,430,410,3)
murmur(C['mall'],C['neverh'],.35);chime(C['mall']+.4,.09);[(thud(C['mall']+1.6+i*.55,.28,100,18),tick(C['mall']+1.62+i*.55,.35,1500)) for i in range(7)]
whoosh(C['neverh']+.3,1.0,.22);thud(C['neverh']+1.6,1.2,80,11);tick(C['neverh']+1.6,1.0,700)
rev(C['strange']+2.0,1.8,.16);bow(C['strange']+.2,1.9,.018,600,630,4);[ting(C['strange']+.3+i*.33,.045,hz(m)) for i,m in enumerate((84,83,79,78,75))]
murmur(C['report']+.3,C['details'],.22);thud(C['report']+1.8,.4,140,22)
murmur(C['details'],C['fabric'],.4);[(thud(C['details']+.2+i*.5,.25,100,18),tick(C['details']+.22+i*.5,.3,1500)) for i in range(5)];[ting(C['details']+x,.07,f) for x,f in((.5,1318),(1.1,1568),(1.7,1175))]
page(C['fabric']+.35,.6);thud(C['fabric']+1.05,1.0,62,8);bow(C['fabric']+1.1,1.4,.016,410,392,3)
[slap(C['later']+.1+i*.8,.7) for i in range(2)]
whoosh(C['term']+.4,.8,.12);thud(C['term']+1.6,.4,72,9)
for i in range(4):whoosh(C['rebuild']+.7+i*1.05,.65,.24);slap(C['rebuild']+1.35+i*1.05,.7)
thud(C['certain']+.3,.4,140,22);whoosh(C['certain']+1.8,1.5,.14);thud(C['certain']+3.1,.8,60,8);bow(C['certain']+3.1,1.3,.014,470,455,3)
[tick(C['think']+.2+i*.5,.45,1800+300*(i%2)) for i in range(6)];bow(C['think']+.3,2.1,.01,700,690,2)
[page(C['howmuch']+.3+i*.42,.17) for i in range(5)];breath(C['howmuch']+.5,.13,1.6)
[ting(C['told']+.5+i*.4,.045,hz(m)) for i,m in enumerate((72,76,79,84))];bow(end-1.3,1.2,.012,520,510,2)
[page(end+1.2+i*.35,.12) for i in range(3)]
mix(None,end,(60,67,72,76,79))
