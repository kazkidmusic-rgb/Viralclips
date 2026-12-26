exec(open('src/sfx.py').read())
# music: "We Three Kings" (John Henry Hopkins Jr., 1857, public domain) on a slow music box
a1=[(0,71),(2,69),(3,67),(5,64),(6,66),(7,67),(8,66),(9,64)]
mel=a1+[(b+12,m) for b,m in a1]+[(24,67),(26,67),(27,69),(29,69),(30,71),(32,71),(33,74),(34,72),(35,71),(36,69),(37,71),(38,69),(39,67),(41,66),(42,64)]
Em,B7,Gc,Dc,Ac=(40,52,59,64),(47,54,59,63),(43,55,59,62),(50,57,62,66),(45,52,57,60)
har=[(0,Em,6),(6,B7,3),(9,Em,3),(12,Em,6),(18,B7,3),(21,Em,3),(24,Gc,3),(27,Dc,3),(30,Gc,6),(36,Ac,3),(39,B7,3),(42,Em,6)]
end=C['end'];h=Z(26)+.42;bl=C['bell']+.55
tune(mel,har,.44,48,end-.2,quiet=((A(1)+1.1,C['gopen']),(C['noblink'],A(13)-.1),(C['silent'],C['stand']),(bl-.4,end)))
drone([(0,.01),(C['knock'],.03),(C['pale'],.12),(C['ask'],.15),(C['seat'],.03),(C['flick']+.8,.05),(C['flick']+1.2,.2),(C['noblink'],.2),(C['stare'],.22),(C['dead'],.24),(C['nobody'],.1),(C['leave'],.08),(C['point'],.2),(C['count'],.14),(C['sense'],.06),(C['whisp'],.14),(C['frame'],.2),(C['silent'],.12),(C['turnd'],.2),(C['fork'],.22),(C['smile'],.27),(h,.3),(C['stand']-.1,.2),(C['stand'],.16),(C['thank'],.24),(C['street'],.16),(bl,.26),(end,.03)])
wind([(0,0),(C['gopen'],0),(C['gopen']+.6,.12),(C['pale'],.17),(C['ask'],.12),(C['seat']-.05,.1),(C['seat'],0),(C['thank']-.1,0),(C['thank']+.3,.12),(C['street'],.14),(C['bell'],.05),(end,0)])
scr(0,1.1,.09)
for k in('knock','pale','ask','seat','noeat','nobody','leave','whisp','frame','fork','street'):scr(C[k],.35,.045)
def ding(at,f=659,g=.3,d=1.1):x=X(d);put(fx,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.76*f*x)*np.exp(-6*x)+.25*np.sin(2*np.pi*5.4*f*x)*np.exp(-14*x))*np.exp(-3.6*x)*np.minimum(1,x/.002),at,g)
def bell(at,g=.3,k=1.):ding(at,659*k,g);ding(at+.42,523*k,g,1.5)
for j in range(5):tick(.9+j*.43+R.uniform(0,.1),.16,3300);ding(1.0+j*.47,2900+j*130,.02,.3)
for j in(0,.3,.6):thud(A(1)+1.35+j,1.1,95,16);tick(A(1)+1.35+j,.5,700)
creak(C['gopen']+.15,1.3,30,60,.4);thud(C['gopen']+1.5,.4,60)
bow(C['pale'],2.1,.03,540,520,4);breath(C['pale']+.8,.25,1.2)
whisper(A(4)-.1,1.5,.16);breath(Z(5),.2,.7);creak(C['seat']+1.3,.6,45,60,.2);thud(A(6)+1.55,.4,70)
def zap(at,g):n=int(.13*sr);x=X(.13);put(fx,(np.sign(np.sin(2*np.pi*120*x))*.5+bp(nz(.13),1500,7000)[:n])*(R.random(n//200+1).repeat(200)[:n]>.4)*fade(n,.003,.03),at,g)
for j,x_ in enumerate((1.05,1.3,1.6,1.9,2.3,2.65,2.95,3.2)):zap(A(7)+x_,.3);tick(A(7)+x_,.5,1800)
growl(A(7)+1.9,1.4,.4,38);bow(A(7)+1.0,2.3,.03,600,630,4)
[tick(C['noeat']+.2+j*.5,.5,2100) for j in range(9)];creak(C['noblink'],1.2,18,30,.22);bow(C['noblink'],3.4,.028,930,960,4)
breath(C['stare']+.2,.36,1.4);creak(C['stare']+.8,1.1,22,40,.25);k=C['noblink']
while k<C['nobody']-.3:beat(k,.3);k+=.82
whisper(A(12)-.15,2.2,.2);growl(A(12)+.9,1.2,.45,36);thud(A(12)+.95,1.0,42,5)
steps(C['leave']+.4,2,.4,.16);creak(C['point']+.3,.9,24,38,.2);[crack(C['point']+1.2+j*.13,.28) for j in range(5)];bow(C['point'],2.4,.026,720,745,4)
whisper(A(16)-.15,1.5,.2);growl(A(16)-.05,1.2,.45,36)
for i in range(7):thud(A(17)+.1+i*.31,.45+.05*i,70-3*i,9);tick(A(17)+.1+i*.31,.4,1500)
scr(A(19)+1.1,.6,.12);breath(C['whisp']+.2,.2,.8);whisper(A(21)-.1,2.4,.14)
thud(C['frame'],1.3,40,4);bow(C['frame'],1.8,.06,780,740,6);growl(C['frame']+.1,1.5,.4,36)
whoosh(C['silent']+.5,.35,.16);k=C['silent']+.7
while k<C['faces']:beat(k,.42);k+=.76
breath(C['turnd']+.3,.26,1.0);creak(C['turnd']+.5,1.4,20,34,.28);breath(C['turnd']+1.4,.22,.8)
for j in range(3):nails(C['fork']+.15+j*.62,.42,.085) # the fork on the plate
creak(C['smile']+.1,1.2,20,46,.4);bow(C['smile'],1.5,.055,840,900,6);growl(C['smile'],1.4,.5,38);[crack(C['smile']+.3+j*.2,.3) for j in range(5)]
for a in(.55,.95,1.3,1.65,2.0,2.3):crack(C['faces']+.2+a,.6);thud(C['faces']+.2+a,.6,55,8)
swell(C['faces']+.3,h-C['faces']-.35,.06);whisper(C['faces']+.4,2.8,.16)
scare(h);whoosh(C['stand']-.7,.65,.25);thud(C['stand']-.1,1.0,38,5)
creak(C['stand']+.2,1.1,18,34,.4);steps(C['stand']+1.1,2,.35,.4,60);whisper(A(28)-.1,2.3,.22);growl(A(28)+.8,1.4,.45,34);breath(Z(28),.3,.7)
for j in range(13):bell(A(29)+.9+j*.27+R.uniform(0,.08),.06+.012*j,[1,.94,1.06,.89,1.12,.97][j%6])
steps(C['bell']-.1,2,.3,.4,65);bell(bl-.42,.5,.94);rev(bl+.1,.6,.3);thud(bl+.1,1.3,42,5);bow(bl+.1,1.35,.09,900,1080,6);growl(bl+.1,1.3,.6,40)
mix(h,end,(52,64,67,71,76))
