exec(open('src/sfx.py').read())
# music: a slow, uneasy music-box tune written for this video
mel=[(0,69),(3,68),(4,69),(8,72),(11,71),(12,64),(16,65),(19,64),(20,62),(24,64),(32,69),(35,68),(36,69),(40,74),(43,72),(44,71),(48,69)]
Am,E7,Dm,F1=(45,57,60,64),(44,52,59,62),(50,53,57,62),(41,53,57,60)
har=[(0,Am,8),(8,E7,8),(16,Dm,8),(24,Am,8),(32,F1,8),(40,E7,8),(48,Am,8)]
end=C['end'];h=C['close']+.03
tune(mel,har,.52,56,end-.2,quiet=((C['feed']+1.8,C['phone']),(C['search'],C['found']+1)))
lev=lambda pts:np.interp(T0,*zip(*pts))
drone([(0,.05),(C['never']+.6,.12),(C['japan']-.1,.2),(C['japan'],.05),(C['fridge'],.08),(C['one'],.05),(C['sure'],.07),(C['cams'],.06),(C['feed'],.1),(C['close']-.1,.26),(h,.3),(C['phone'],.05),(C['police'],.08),(C['search'],.13),(C['closet'],.2),(C['found']-.3,.24),(C['found'],.06),(C['bottles'],.07),(C['year'],.06),(C['thief'],.06),(C['inside'],.15),(end,.03),(D,0)])
# the refrigerator and the camera hum
hum=lambda f:sum(np.sin(2*np.pi*f*k*T0)/k for k in(1,2,3,5))
fx+=hum(50)*lev([(0,0),(C['fridge']-.05,0),(C['fridge']+.1,.09),(C['one']-.05,.09),(C['one'],.02),(C['cams'],0),(D,0)])
fx+=hum(60)*lev([(0,0),(C['feed']-.02,0),(C['feed'],.045),(C['phone']-.03,.05),(C['phone'],0),(D,0)])
wind([(0,.03),(C['never'],.08),(C['japan'],.01),(C['police']-.05,0),(C['police'],.1),(C['search'],.05),(C['found'],.02),(C['inside']-.05,.01),(C['inside'],.1),(end,0),(D,0)])
def slide(at,d,g):n=int(d*sr);x=X(d);put(fx,(bp(nz(d),240,1500)[:n]*(1+.6*np.sin(2*np.pi*17*x))+.5*bp(nz(d),90,220)[:n])*fade(n,.12,.12),at,g)
def static(at,d,g):n=int(d*sr);y=nz(d)[:n]*(np.repeat(R.random(n//600+1),600)[:n]>.35);put(fx,bp(y,900,6000)*fade(n,.005,.02),at,g)
scr(0,1.1,.09)
for k in('japan','fridge','sure','cams','phone','police','bottles','year','thief','inside'):scr(C[k],.35,.045)
for i in range(4):tick(.7+i*.4,.25,3000)
slide(C['never']+.75,1.5,.16);creak(C['never']+1.0,1.7,18,32,.35);breath(C['never']+2.3,.2,1.2);bow(C['never']+2.2,1.5,.025,620,650,4)
thud(C['fridge']+.05,.35,110,16)
for i in range(4):whoosh(C['fridge']+.45+i*.5,.22,.14);tick(C['fridge']+.55+i*.5,.45,1500)
creak(C['one']+.2,1.0,22,36,.3)
[tick(C['sure']+.6+i*.06,.3,2600) for i in range(5)];tick(C['sure']+1.4,1.0,1200);thud(C['sure']+1.42,.5,90,20)
[tick(C['cams']+.15+i*.12,.35,2100) for i in range(6)];tick(C['cams']+.9,.7,3100);x_=X(.18);put(fx,np.sin(2*np.pi*1760*x_)*np.exp(-9*x_),C['cams']+.93,.09)
static(C['feed'],.14,.2);[(thud(C['feed']+2.4+i*.52,.55,72,12),creak(C['feed']+2.47+i*.52,.3,28,40,.22)) for i in range(4)];bow(C['feed']+2.6,2.3,.03,640,700,4)
static(C['close']-.02,.4,.35);scare(h,.8);static(C['phone']-.15,.15,.25)
[(put(fx,(np.sin(2*np.pi*425*X(.35))+np.sin(2*np.pi*480*X(.35)))*fade(int(.35*sr),.01,.02),C['phone']+.15+i*.7,.05)) for i in range(2)]
steps(C['police']+.1,5,.3,.24,95);[tick(C['police']+1.7+i*.13,.8,900) for i in range(4)];[tick(C['police']+k,.7,1500) for k in(1.6,2.95,3.05,3.15)]
steps(C['search']+.05,5,.4,.26,80);tick(C['search']+.05,.5,2400);creak(C['search']+.7,.7,30,44,.25)
beat(C['closet']+.2,.4);beat(C['closet']+1.05,.46);o=Z(11)+.35;slide(o,1.1,.34);creak(o+.1,1.0,20,34,.3);breath(o+1.0,.25,.9)
[breath(C['found']+.3+i*1.15,.12,.7) for i in range(4)];creak(C['found']+2.2,.9,24,30,.14)
[(tick(C['bottles']+.25+i*.22,.4,1300),thud(C['bottles']+.25+i*.22,.16,210,26)) for i in range(5)]
[scr(C['year']+.2+i*.2,.12,.05) for i in range(6)];[whoosh(C['year']+1.95+i*.158,.12,.12) for i in range(11)]
beat(C['thief']+.6,.3);whoosh(C['thief']+.2,.6,.1)
[breath(C['inside']+.5+i*1.5,.13,1.1) for i in range(4)];[breath(C['inside']+1.2+i*1.5,.09,.9) for i in range(3)];creak(C['inside']+4.2,1.5,18,30,.35);slide(C['inside']+4.9,.8,.14)
mix(h,end,(57,64,69,72,76))
