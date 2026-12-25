exec(open('src/sfx.py').read())
# music: a light, slightly sneaky tune written for this video; no jump scare, on purpose
mel=[(0,67),(2,71),(3,72),(4,74),(8,72),(10,71),(12,67),(16,64),(18,67),(20,72),(24,71),(32,67),(34,70),(36,74),(40,72),(42,69),(44,66),(48,67)]
G_,C_,E_,D_=(55,59,62,67),(48,55,60,64),(52,59,64,67),(50,57,62,66)
har=[(0,G_,8),(8,E_,8),(16,C_,8),(24,G_,8),(32,(51,58,63,67),8),(40,D_,8),(48,G_,8)]
end=C['end'];tune(mel,har,.45,56,end-.2)
drone([(0,.02),(C['swap']-.05,.02),(C['swap'],.09),(C['rejected'],.03),(C['know'],.13),(C['market'],.02),(C['flip'],.1),(C['again'],.02),(C['differ'],.05),(C['unset'],.15),(C['reason'],.04),(C['never'],.13),(end,.01),(D,0)])
# the shop: fridges humming, a till now and then
hum=lambda a,b,g:put(fx,(lp(nz(b-a),240)+.25*np.sin(2*np.pi*100*X(b-a)))*fade(int((b-a)*sr),.25,.25),a,g)
hum(C['market'],C['flip'],.22);hum(C['again'],C['unnoticed'],.22);hum(C['unset'],C['reason'],.3)
def ting(at,g=.1,f=2350):x=X(.7);put(fx,(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*2.76*f*x)*np.exp(-9*x))*np.exp(-9*x)*np.minimum(1,x/.001),at,g)
def beep(at):x=X(.11);put(fx,np.sin(2*np.pi*1050*x)*fade(len(x),.005,.02),at,.05)
def glass(at,g=.5):thud(at,g,190,24);ting(at,.05*g*2,1500)
def lid(at):
    for i in range(3):put(fx,bp(nz(.12),900,3200)*np.hanning(int(.12*sr)),at+i*.16,.22)
    thud(at+.5,.45,210,30)
def smack(at):put(fx,bp(nz(.06),500,2200)*np.hanning(int(.06*sr)),at,.35);put(fx,bp(nz(.05),700,2600)*np.hanning(int(.05*sr)),at+.16,.28)
scr(0,1.1,.09)
for k in('taste','pick','rejected','market','choose','flip','again','unnoticed','prefer','term','differ','unset','reason'):scr(C[k],.35,.045)
glass(.35);glass(1.0);thud(1.5,.3,130,20)
for x in(.05,.85):ting(C['taste']+x+.05,.09);smack(C['taste']+x+.5)
glass(C['pick']+.35,.4);[ting(C['pick']+.7+i*.16,.05,1175*2**(i*4/12)) for i in range(3)]
rev(C['swap']+.5,.6,.2);whoosh(C['swap']+.5,.9,.5);creak(C['swap']+.55,.8,60,90,.12);glass(C['swap']+1.45,.8);glass(C['swap']+1.53,.6)
ting(C['rejected']+.4,.09);smack(C['rejected']+.85);thud(C['rejected']+1.3,.35,140,20)
beat(C['know']+.15,.6);beat(C['know']+.95,.6);bow(C['know']+.2,1.2,.018,450,470,3)
steps(C['market']+.1,6,.32,.26,92);[beep(C['market']+x) for x in(.7,1.5,2.9)];thud(C['market']+2.2,.35,150,24)
ting(C['choose']+.1,.08);smack(C['choose']+.5);ting(C['choose']+1.2,.08);smack(C['choose']+1.55);thud(C['choose']+2.7,.4,150,24);beep(C['choose']+3.6)
lid(C['flip']+.2);whoosh(C['flip']+1.1,.8,.55);glass(C['flip']+1.9,.9);bow(C['flip']+1.2,1.9,.018,390,410,3)
thud(C['again']+.1,.35,150,24);ting(C['again']+1.6,.09);smack(C['again']+2.15);beep(C['again']+2.9)
[thud(C['explain']+x,.35,150,24) for x in(.05,.95)];beep(C['explain']+1.6)
[thud(C['unnoticed']+.2+i*.12,.3,130+i*12,24) for i in range(8)];bow(C['unnoticed']+.95,.9,.014,620,600,2)
glass(C['prefer']+.3,.4);thud(C['prefer']+1.3,.3,140,22);[scr(C['prefer']+3+i*.28,.2,.16) for i in range(2)];smack(C['prefer']+4.4)
whoosh(C['term']+.8,.4,.25);thud(C['term']+1,.5,70,10)
glass(C['differ']+.3,.5);glass(C['differ']+2.9,.5);thud(C['differ']+3.72,1.0,62,8)
steps(C['unset']+.3,3,.6,.2,80);bow(C['unset']+.2,2.0,.018,350,335,4);breath(C['unset']+.8,.14,1.2)
[tick(C['reason']+.6+i*.115,.16,1600+R.random()*600) for i in range(26)]
[scr(C['never']+.55+i*.17,.14,.16) for i in range(6)];thud(C['never']+1.65,.9,56,6);bow(C['never']+1.6,1.3,.016,440,430,3)
whoosh(end+1.6,.5,.2);glass(end+2.1,.4)
mix(None,end,(67,71,74,79,83))
