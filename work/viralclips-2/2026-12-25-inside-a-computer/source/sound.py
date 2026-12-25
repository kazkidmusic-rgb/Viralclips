exec(open('src/sfx.py').read())
# music: soft, a little cold, written for this video. A low tone grows under the last question and stops dead. No jump scare.
mel=[(0,64),(2,67),(4,71),(8,69),(11,67),(12,64),(16,66),(18,69),(20,74),(24,71),(32,64),(34,67),(36,72),(40,71),(43,67),(44,66),(48,64)]
Em,C1,D1,Bm=(52,55,59,64),(48,52,55,60),(50,54,57,62),(47,50,54,59)
har=[(0,Em,8),(8,C1,8),(16,D1,8),(24,Em,8),(32,C1,8),(40,Bm,8),(48,Em,8)]
end=C['end'];cut=C['convince']+3.4+.05;tune(mel,har,.5,56,end-.2,quiet=((C['convince']+.5,end),))
drone([(0,.05),(C['paper'],.04),(C['future'],.09),(C['worlds'],.1),(C['outnumber'],.07),(C['you'],.13),(C['unsettling'],.15),(C['evidence'],.08),(C['assume'],.03),(C['think'],.05),(C['convince'],.12),(cut-.03,.42),(cut,0),(D,0)])
# computer fan
fan=bp(nz(D),120,900)[:N]*.5+.3*np.sin(2*np.pi*120*T0)+.12*np.sin(2*np.pi*240*T0)
fx+=fan*np.interp(T0,[0,2.3,2.5,C['child'],C['paper'],C['future']+1.5,C['future']+3,C['you'],C['evidence'],C['assume']-.1,C['assume']+.1,C['convince'],cut-.03,cut,D],[0,0,.05,.05,.02,.02,.1,.07,.06,.05,.015,.05,.13,0,0])
def blip(at,f=1300,g=.05,d=.06):x=X(d);put(fx,np.sin(2*np.pi*f*x)*np.hanning(len(x)),at,g)
def zap(at,d=.3,g=.2):
    n=int(d*sr);k=n//9+1;y=np.repeat(R.random(k)*2-1,9)[:n];f=np.repeat(R.choice([180,420,760,1300],n//1800+1),1800)[:n];x=np.arange(n)/sr
    put(fx,(y*.5+np.sign(np.sin(2*np.pi*f*x))*.35)*(np.repeat(R.random(n//900+1),900)[:n]>.35)*fade(n,.003,.01),at,g)
scr(0,1.1,.09)
for k in('memories','child','paper','future','outnumber','unsettling','evidence','assume'):scr(C[k],.35,.045)
steps(.2,int((C['memories']-.4)/.42),.42,.22,95);zap(2.25,.5,.2);zap(3.5,.2,.16)
[(tick(C['memories']+.15+i*.13,1,1700),blip(C['memories']+.15+i*.13,900+i*150)) for i in range(4)]
creak(C['child']+.1,.7,36,52,.3);creak(C['child']+.85,.4,52,38,.25);zap(C['child']+.7,.6,.14)
beat(C['now']+.2,.5);zap(C['now']+.92,.36,.2);zap(C['now']+1.45,.45,.16);beat(C['now']+1.3,.5)
def page(at,g=.3):n=int(.5*sr);put(fx,bp(nz(.5),700,5200)[:n]*np.sin(np.linspace(0,np.pi,n))**1.5*(1+.6*np.sin(2*np.pi*19*X(.5))),at,g)
page(C['paper']+.1);thud(C['paper']+1.6,.5,130,20);scr(C['paper']+4.6,.6,.2);tick(C['paper']+3,.5,1500)
[whoosh(C['future']+.2+i*.75,.6,.16) for i in range(3)];thud(C['future']+3.1,1.5,44,4);swell(C['future']+1.8,1.5,.05);[blip(C['future']+3.3+i*.14,[900,1200,1500,1100][i%4],.03) for i in range(20)]
i=0;a=C['worlds']+1.1
while a<C['outnumber']-.2:blip(a,700+i*28,.045,.05);a+=max(.04,.2-.006*i);i+=1
[blip(C['outnumber']+.9+i*.15,820+(i%5)*110,.05) for i in range(19)];thud(C['outnumber']+3.9,.7,60,8);bow(C['outnumber']+4.7,2,.012,520,505,3)
beat(C['you']+.3,.55);beat(C['you']+1.2,.6);breath(C['you']+1.0,.18,1.0)
bow(C['unsettling']+.1,2,.028,370,349,5);[blip(C['unsettling']+.7+i*.12,1500,.025) for i in range(9)]
page(C['evidence']+.2);swell(C['evidence']+3.2,1.4,.05);zap(C['evidence']+3.1,.3,.2);[blip(C['evidence']+3.3+i*.1,1000+i*60,.03) for i in range(13)];thud(C['evidence']+5,.5,120,20)
[thud(C['assume']+.35+i*.55,.6,150-i*12,20) for i in range(4)];thud(C['assume']+2.6,.35,220,26);[creak(C['assume']+3+i*1.45,.7,40,52,.12) for i in range(3)];thud(C['assume']+3.9,.45,120,20)
tick(C['think']+.4,.5,1500);[blip(C['think']+.6+i*.25,760,.04) for i in range(3)]
whoosh(C['convince']+.1,1.6,.2);[blip(C['convince']+2+i*.14,1000+i*50,.03) for i in range(8)]
mix(None,end,(64,67,71,76,79))
