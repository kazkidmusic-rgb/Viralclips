"""TOP10FLIPBOOK sound effects for every YouTube video: soft, short, matched to what moves.
bus,log = mix(N, cues)   cues = [(second, name, gain, pan, pitch), ...]   gain 1 = normal, pan -1..1, pitch in semitones
auto(shots, starts, modules, cards) finds the moments every video shares: text labels, number cards, photos."""
import numpy as np,math
from scipy.signal import butter,sosfilt
SR=48000;R=np.random.default_rng(11)
T=lambda d:np.arange(int(d*SR))/SR
def F(x,k,*f):return sosfilt(butter(2,f if len(f)>1 else f[0],k,fs=SR,output='sos'),x)
nz=lambda d:R.normal(size=int(d*SR))
def en(d,a=.005,c=5.):t=T(d);return np.minimum(1,t/a)*np.exp(-t*c)*np.minimum(1,(d-t)/.02)
def sw(d,f0,f1,k=1.):t=T(d)/d;return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(t**k))/SR)
hump=lambda d,p=1.,c=.5:np.interp(T(d)/d,[0,c,1],[0,1,0])**p
def tone(f,d,c=6.,h=((1,1.),(2.01,.22),(3.9,.10))):return sum(a*np.sin(2*np.pi*f*k*T(d))*np.exp(-T(d)*c*k**.6) for k,a in h)*np.minimum(1,T(d)/.004)
def add(*L):
    n=max(int(s*SR)+len(x) for s,x in L);o=np.zeros(n)
    for s,x in L:i=int(s*SR);o[i:i+len(x)]+=x
    return o
def band(d,f0,f1,q=.6,p=1.5,c=.5):
    """moving wind: noise through a sliding band"""
    x=nz(d);k=12;o=np.zeros(len(x));t=T(d)/d
    for i in range(k):f=f0*(f1/f0)**(i/(k-1));o+=F(x,'bp',f*(1-q*.4),min(f*(1+q*.5),20000))*np.maximum(0,1-abs(t*(k-1)-i))
    return o*hump(d,p,c)
gr=lambda d,n,f,g=.03:add((0,np.zeros(int(d*SR))),*[(float(R.uniform(0,max(.01,d-.1))),F(nz(g*2),'bp',f*R.uniform(.7,1),f*R.uniform(1.4,2))*en(g*2,.002,1/g)*R.uniform(.3,1)) for _ in range(n)])
S=dict(
 pop=lambda:sw(.11,330,760)*en(.11,.004,26),
 unpop=lambda:sw(.14,620,260)*en(.14,.004,20),
 plip=lambda:sw(.07,900,1250)*en(.07,.003,45),
 stamp=lambda:add((0,sw(.32,150,62)*en(.32,.004,11)),(0,.35*F(nz(.12),'lp',1400)*en(.12,.002,34))),
 thud=lambda:add((0,sw(.26,120,58)*en(.26,.005,13)),(0,.30*F(nz(.2),'bp',160,900)*en(.2,.004,20))),
 tock=lambda:add((0,tone(420,.16,34)),(0,.3*F(nz(.03),'bp',900,3000)*en(.03,.001,120))),
 tick=lambda:F(nz(.03),'bp',1500,3600)*en(.03,.001,150)+.5*sw(.03,1500,1300)*en(.03,.001,140),
 shutter=lambda:add((0,F(nz(.05),'bp',900,4200)*en(.05,.001,80)),(.075,.8*F(nz(.07),'bp',600,3000)*en(.07,.002,55)),(.0,.4*sw(.08,240,140)*en(.08,.002,40))),
 swish=lambda:band(.34,500,2300),
 swipe=lambda:band(.17,700,2600,p=1.),
 whoosh=lambda:band(.95,220,1500,p=1.7,c=.62),
 whoosh_long=lambda:band(1.9,140,1050,p=1.6,c=.6),
 swell=lambda:sum(np.sin(2*np.pi*f*T(2.2)) for f in(196,246.9,293.7,392))*hump(2.2,1.6,.55),
 chime=lambda:add(*[(i*.075,tone(f,1.5,3.6)*.8) for i,f in enumerate((587.3,740,880))]),
 ding=lambda:tone(1174.7,1.3,4.2),
 mar=lambda:tone(587.3,.5,11,((1,1.),(3.93,.18))),
 glint=lambda:add(*[(i*.055,tone(f,.8,6)*.5) for i,f in enumerate((1760,2217,2637))]),
 shimmer=lambda:add(*[(float(R.uniform(0,1.3)),tone(float(R.choice([1174.7,1480,1760,2217,2349])),.9,5)*R.uniform(.2,.6)) for _ in range(13)]),
 puff=lambda:F(nz(.6),'bp',300,1700)*en(.6,.03,8),
 spark=lambda:add((0,.8*F(nz(.4),'bp',900,4200)*en(.4,.01,12)),(.03,gr(.5,18,3200,.006)*.8)),
 drip=lambda:add((0,sw(.13,520,1350,1.6)*en(.13,.004,24)),(.10,.35*sw(.10,760,1500)*en(.10,.004,30))),
 plop=lambda:add((0,sw(.2,240,620,1.5)*en(.2,.006,17)),(0,.2*F(nz(.25),'bp',500,2200)*en(.25,.01,14))),
 splash=lambda:add((0,F(nz(.7),'bp',500,3400)*en(.7,.012,8)),(.05,.4*gr(.6,14,1500,.02))),
 bubbles=lambda:add(*[(float(R.uniform(0,1.6)),(lambda f:sw(.09,f,f*1.7)*en(.09,.005,28))(R.uniform(330,760))*R.uniform(.3,.9)) for _ in range(13)]),
 glug=lambda:add(*[(i*.27,(lambda f:sw(.17,f,f*1.5)*en(.17,.01,14))(210+34*i)) for i in range(8)]),
 trickle=lambda:F(nz(2.6),'bp',700,2600)*hump(2.6,.7)*.6*(.7+.3*np.sin(T(2.6)*23)*np.sin(T(2.6)*37))+add((0,np.zeros(int(2.6*SR))),*[(float(R.uniform(0,2.3)),(lambda f:.5*sw(.07,f,f*1.5)*en(.07,.004,36))(R.uniform(700,1500))) for _ in range(20)])[:int(2.6*SR)],
 brush=lambda:F(nz(.85),'bp',700,2900)*hump(.85,.8,.35)*(.75+.25*np.sin(T(.85)*88)),
 scratch=lambda:add(*[(i*.07,F(nz(.055),'bp',1300,3800)*hump(.055)) for i in range(4)]),
 chip=lambda:add((0,tone(1250,.06,70)*.5),(0,F(nz(.05),'bp',1200,3600)*en(.05,.001,90)),(.05,.4*gr(.2,7,1500,.012))),
 crumble=lambda:add((0,.6*F(nz(1.1),'bp',110,480)*en(1.1,.04,3.6)),(0,gr(1.2,46,700,.022))),
 crack=lambda:add((0,F(nz(.09),'bp',500,2400)*en(.09,.001,46)),(.05,.6*F(nz(.07),'bp',400,1600)*en(.07,.001,50)),(.02,.4*sw(.12,190,90)*en(.12,.003,24))),
 rumble=lambda:F(nz(2.4),'bp',48,190)*hump(2.4,1.2,.3)*(.75+.25*np.sin(T(2.4)*17)),
 thunder=lambda:F(nz(3.),'bp',55,260)*np.interp(T(3.),[0,.12,.5,.8,1.4,3],[0,1,.5,.75,.4,0]),
 sand=lambda:F(nz(2.),'bp',1500,4600)*hump(2.,.8,.3)*.8,
 gust=lambda:band(2.4,240,760,p=1.4),
 neon=lambda:(np.sign(np.sin(2*np.pi*117*T(.5)))*.4+np.sin(2*np.pi*234*T(.5)))*en(.5,.004,6)*np.where((T(.5)>.05)&(T(.5)<.085),.15,1.),
 ice=lambda:gr(2.2,60,3600,.007)+add((0,np.zeros(int(2.2*SR))),*[(float(R.uniform(0,1.6)),tone(R.uniform(1500,2700),.4,12)*.18) for _ in range(9)])[:int(2.2*SR)],
 up=lambda:sw(1.1,260,620)*hump(1.1,.8,.6)*(1+.0*T(1.1)),
 down=lambda:sw(1.6,620,250)*hump(1.6,.8,.3),
 ufo=lambda:np.sin(2*np.pi*np.cumsum(430+46*np.sin(2*np.pi*6.5*T(1.1)))/SR)*hump(1.1,.7,.5),
 nope=lambda:add((0,tone(196,.15,14)),(.16,tone(155.6,.24,10))),
 beep=lambda:add((0,tone(988,.5,8)),(.30,.35*tone(988,.5,8))),
 ok=lambda:add((0,tone(784,.4,8)),(.13,tone(1174.7,.7,6))),
 flame=lambda:F(nz(1.1),'bp',160,1100)*hump(1.1,1.2,.35)*(.7+.3*np.sin(T(1.1)*70)*np.sin(T(1.1)*43)),
 bell=lambda:add(*[(s,g*tone(f,.6,8,((1,1.),(2.7,.5),(4.3,.2)))) for s,f,g in((0,830,1),(.17,790,.6),(.42,840,.7))]),
 chirp=lambda:add(*[(i*.13,sw(.08,2300+200*(i%2),3100)*hump(.08)) for i in range(4)]),
 rustle=lambda:F(nz(1.2),'bp',1400,4200)*hump(1.2,.9,.4)*(.55+.45*np.sin(T(1.2)*41)*np.sin(T(1.2)*27)),
 knock=lambda:add((0,tone(300,.14,30)),(.15,.7*tone(280,.14,30))),
 clock=lambda:add((0,tone(1050,.05,80)),(.5,.8*tone(840,.05,80))),
 count=lambda:add(*[(.09*i,tone(700+18*i,.05,70)) for i in range(24)]),
 party=lambda:add((0,F(nz(.12),'bp',500,2600)*en(.12,.001,36)),(.08,gr(1.1,40,2600,.008)*.6)),
 fanfare=lambda:add(*[(s,g*tone(f,1.5,3.2)) for s,f,g in((0,587.3,.7),(.13,740,.7),(.26,880,.8),(.42,1174.7,1.))]),
 flap=lambda:add(*[(i*.36,band(.26,180,520,p=1.)) for i in range(3)]),
)
LEN=dict(rumble=.8,thunder=.8,gust=.7,sand=.55,whoosh=.8,whoosh_long=.8,trickle=.55,flame=.75,neon=.8,shimmer=.8,swell=.55,rustle=.65,ice=.6,brush=.7,puff=.8,nope=.8,down=.45,up=.5,ufo=.55,count=.6,chirp=.6,beep=.6,ding=.6,glint=.65,bell=.5,stamp=1.25,thud=1.2,shutter=.95)
def pitch(x,n):
    if not n:return x
    r=2**(n/12);return np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
def get(name):
    x=F(np.asarray(S[name](),float),'lp',7000);w=int(.05*SR);e=np.sqrt(np.convolve(x*x,np.ones(w)/w,'same')).max();return x/e*LEN.get(name,1.)*.1
def mix(N,cues,room=.16):
    B=np.zeros((N,2));cues=sorted(cues)
    for c in cues:
        t,name,g,p,st=(tuple(c)+(1.,0.,0.)[len(c)-2:])[:5] if len(c)<5 else c
        x=pitch(get(name),st)*g;i=int(t*SR)
        if i<0 or i>=N:continue
        x=x[:N-i];B[i:i+len(x),0]+=x*math.sqrt((1-p*.6)/2)*1.41;B[i:i+len(x),1]+=x*math.sqrt((1+p*.6)/2)*1.41
    from scipy.signal import oaconvolve
    ir=R.normal(size=(int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/SR*7)[:,None];ir/=np.sqrt((ir**2).sum(0))
    return B+room*np.stack([oaconvolve(B[:,c],ir[:,c])[:N] for c in(0,1)],1)
def auto(shots,starts,mods,cards,only=None):
    """labels are found by drawing every scene a few times on an empty canvas and noting when each text starts"""
    import skia;seen={};now=[0.]
    def lab(c,s,x,y,t,*a,**k):
        if t>0:
            k_=(cur[0],s);v=now[0]-t
            if k_ not in seen or v>seen[k_][0]+.2 and False:seen[k_]=(v,(x-960)/960)
    cur=[0];old=[m.label for m in mods]
    for m in mods:m.label=lab
    cv=skia.NoDrawCanvas(1920,1080) if hasattr(skia,'NoDrawCanvas') else skia.Surface(1920,1080).getCanvas()
    for q,(a,cl) in enumerate(shots):
        if q in cards or (only is not None and q%4!=only):continue
        L=starts[q+1]-a;s=cl(L+.8);cur[0]=q
        for i in range(int(L/.5)+1):
            t=min(i*.5+.4,L-.02);now[0]=a+t;cv.save();s.draw(cv,t,int(t*24));cv.restore()
    for m,o in zip(mods,old):m.label=o
    C=[(t+.02,'pop',.8,max(-1,min(1,p)),(0,2,-2,4)[i%4]) for i,(t,p) in enumerate(sorted(seen.values()))]
    for q in cards:a=starts[q];C+=[(a+.42,'stamp',1.,-.4,0),(a+.86,'shutter',.9,.4,0),(a+1.0,'swish',.55,-.5,0)]
    return C,seen
