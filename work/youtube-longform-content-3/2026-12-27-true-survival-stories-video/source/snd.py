"""tense score for ten rescues: every story has its own key, pulse, build and rescue sound; quiet just before help comes"""
import numpy as np,soundfile as sf,math,sys
from scipy.signal import butter,sosfilt,resample_poly,oaconvolve
import run as R,sfx,intro
SR=48000;D=R.END;N=int(SR*D);rng=np.random.default_rng(3);T0=dict(zip(R.NAME,R.T0));J=R.J if hasattr(R,'J') else __import__('base').J;V=lambda i:J[i]['start'];VE=lambda i:J[i]['end']
flt=lambda x,k,*f:sosfilt(butter(2,f if len(f)>1 else f[0],k,fs=SR,output='sos'),x);tt=np.arange(N)/SR;tm=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12)
mus=np.zeros((N,2));fx=np.zeros((N,2))
def put(B,t,x,g=1.,p=0.):
    i=int(t*SR);j=max(0,-i);i=max(0,i)
    if i<N:x=x[j:j+N-i];B[i:i+len(x),0]+=x*g*math.sqrt((1-p)/2)*1.41;B[i:i+len(x),1]+=x*g*math.sqrt((1+p)/2)*1.41
saw=lambda f,t,ph=0.:2*((f*t+ph)%1)-1
def strings(m,d,cut=1400,a=.5,r=.8,vib=.004):
    """a small group of bowed strings"""
    t=tm(d+r);f=hz(m);x=sum(saw(f*(1+q)*1.,t+vib/5.5*np.sin(2*pi_*(5.1+.3*k)*t+k),rng.uniform())for k,q in enumerate((-.004,-.0015,.001,.0035)))/4;return flt(flt(x,'lp',cut),'hp',90)*np.minimum(1,t/a)*np.clip((d+r-t)/r,0,1)
pi_=np.pi
def spic(m,g=1.):
    """one short bow stroke"""
    t=tm(.30);f=hz(m);x=sum(saw(f*(1+q),t,rng.uniform()) for q in(-.004,0,.004))/3;x=flt(x,'lp',900+1700*g);return x*np.minimum(1,t/.006)*np.exp(-t*13)+.12*flt(rng.normal(size=len(t)),'bp',1200,4000)*np.exp(-t*70)
def boom(d=2.6):t=tm(d);f=38+52*np.exp(-t*13);x=np.sin(2*pi_*np.cumsum(f)/SR)*np.exp(-t*2.1)+.3*flt(rng.normal(size=len(t)),'lp',240)*np.exp(-t*8);return x/abs(x).max()
def heart():t=tm(.5);f=lambda z:np.sin(2*pi_*np.cumsum(44+38*np.exp(-t*30))/SR)*np.exp(-t*15)*z;x=f(1.);k=int(.21*SR);y=np.zeros(len(t)+k);y[:len(t)]+=x;y[k:]+=.7*x;return y
def rise(d):t=tm(d);u=t/d;n=rng.normal(size=len(t));x=flt(n,'bp',500,2600)*u**2.4*.8+np.sin(2*pi_*np.cumsum(180*2**(1.6*u))/SR)*u**3*.35;return x*np.clip((d-t)/.03,0,1)
def piano(m,d=4.):t=tm(d);f=hz(m);return sum(a*np.sin(2*pi_*f*k*t)*np.exp(-t*(.8+.7*k)) for k,a in((1,1.),(2,.32),(3,.1),(4,.05)))*np.minimum(1,t/.012)
def pad(m,d):t=tm(d);f=hz(m);return sum(np.sin(2*pi_*f*q*t+i)/(1+i) for i,q in enumerate((1.,1.003,.997,2.001)))*np.sin(pi_*np.clip(t/d,0,1))**.7/3
def env(P):return np.interp(tt,[p[0] for p in P],[p[1] for p in P])
# ---------------- form
def drone(a,b,m,g):x=strings(m,b-a,380,1.5,1.2)+.8*np.sin(2*pi_*hz(m-12)*tm(b-a+1.2))*np.minimum(1,tm(b-a+1.2)/1.5)*np.clip((b-a+1.2-tm(b-a+1.2))/1.2,0,1);put(mus,a,x,g)
def ost(a,b,notes,g0,g1,bpm=104,div=2):
    q=60/bpm/div;n=int((b-a)/q)
    for i in range(n):u=i/max(1,n-1);s=(1.,.55,.7,.55)[i%4];put(mus,a+i*q,spic(notes[i%len(notes)],u*.8+.2),(g0+(g1-g0)*u**1.3)*s,.35*(1 if i%2 else -1));i%8==0 and put(mus,a+i*q,spic(notes[0]-12,.4),(g0+(g1-g0)*u)*1.1)
def beat(a,b,g,bpm):
    t=a
    while t<b:put(mus,t,heart(),g);t+=60/bpm
def bell(m,d=3.):t=tm(d);f=hz(m);return sum(a*np.sin(2*pi_*f*k*t)*np.exp(-t*q) for k,a,q in((1,1.,1.6),(2.76,.3,3.2),(5.4,.12,6.)))*np.minimum(1,t/.004)
def pluck(m,d=2.6):t=tm(d);f=hz(m);return sum((.7**k)*np.sin(2*pi_*f*(k+1)*t)*np.exp(-t*(1.4+.9*k)) for k in range(6))*np.minimum(1,t/.004)*.6
def horn(m,d=2.4):t=tm(d);f=hz(m);x=flt(saw(f*1.,t)+saw(f*1.002,t,.3),'lp',900)*.5;return x*np.minimum(1,t/.25)*np.clip((d-t)/.6,0,1)
# number: tonic, pulse, start, first trouble, the worst, quiet from, help seen, safe, end; minor scale steps; sound of the rescue
C_=[i for i,n in enumerate(R.NAME) if n.startswith('card')];cs=[T0[R.NAME[i]] for i in C_]+[V(171)-.3]
ST=[(50,96,V(10),V(13),V(15)-.6,V(16)-.1,V(18),'pluck'),(48,84,V(24),V(27),V(29)+1.6,V(30)-.1,V(31),'horn'),(52,108,V(36),V(40),V(43)+1.,V(44)-.1,V(45),'piano'),(45,76,V(49),V(54),V(57)+2.4,V(58)-.1,V(59),'bell'),
    (50,112,V(66),V(73),V(74)-.1,V(81)-.35,V(81),'piano'),(53,92,V(86),V(92),V(94)+.2,V(96)-.1,V(97),'pluck'),(47,104,V(100),V(103),V(104)-.1,V(106)-.1,V(110),'horn'),(55,80,V(113)+2,V(117),V(119),V(120)-.1,V(123),'bell'),
    (43,88,V(130),V(135),V(137)-.1,V(139)+1.6,V(147),'horn'),(50,72,V(151),V(161),V(163)+2.4,V(164)+1.,V(168),'all')]
MIN=(0,3,7,3,0,3,8,3,0,2,7,2,0,3,10,7)
P=[(0,.75),(V(2),1.1),(V(3)-.2,.9),(cs[0]-.2,.8)];QU=[]
drone(0,V(3)-.2,38,.5);put(mus,V(1),strings(74,V(3)-V(1),3600,1.2,.6,.006),.09,.3);beat(.4,V(3)-.3,.5,58);put(mus,V(3)-.15,boom(),.9);put(mus,V(3)-1.7,rise(1.5),.28);ost(V(3)+.2,cs[0]-.6,[50,53,57,53,50,53,58,57],.12,.30);drone(V(3),cs[0],38,.4)
for k,(m,bpm,t1,t2,qu,see,safe,snd) in enumerate(ST):
    a,b=cs[k],cs[k+1];N8=[m+i for i in MIN];lo=m-12 if m>47 else m
    put(mus,a,boom(),.6);put(mus,a-1.3,rise(1.25),.20);drone(a+.1,t1,lo,.32);drone(t1,t2,lo-2,.42);drone(t2,see-.1,lo,.5);put(mus,t1-.1,boom(),.6);put(mus,t2-.1,boom(),.8);t2-t1>3 and put(mus,t2-1.7,rise(1.6),.26)
    put(mus,t1,strings(m+24,t2-t1,3400,1.2,.6,.006)*(1+.3*np.sin(2*pi_*6.5*tm(t2-t1+.6))),.07,.3)
    if qu>t2+1:put(mus,t2,strings(m+25,qu-t2,3600,1.,.4,.006)*(1+.35*np.sin(2*pi_*7*tm(qu-t2+.4))),.09,.3);ost(t2+.1,qu-.05,N8,.16,.36,bpm+6)
    ost(t1+.2,t2-.3,N8[:8],.07,.2,bpm);beat(t1+.4,t2-.2,.4,bpm*.6);beat(t2+.3,see-.3,.6,bpm*.62);QU.append((qu,see));see-qu>1.2 and put(mus,qu+.1,strings(m+36,see-qu,3000,.8,.4,.005),.03,-.3)
    # help comes: the same story key, now major and warm
    e=b-.5;j=0;t=see;CH=((0,4,7,12),(5,9,12,17),(7,11,14,19),(0,4,7,16));end_chord=False
    while t<e-.8:
        d=min(4.4,e-t+.8);lift=.6 if t<safe-.2 else 1.
        for i,q in enumerate(CH[j%4]):n=m+q+(12 if m<47 else 0);put(mus,t-.05,pad(n,d+.6),.30*lift,.4*(i%3-1));put(mus,t-.05,strings(n,d,1400,.8,1.),.12*lift,.3*(1-i%3))
        for i in range(int(d/1.1)):
            n=m+12+CH[j%4][(i*2+j)%4]+(12 if m<47 else 0);u=t+1.1*i
            for w in(('pluck','piano','bell') if snd=='all' else (snd,)):
                if w=='horn':
                    if i%2==0:put(mus,u,horn(n-12),.16*lift,.2)
                elif w=='pluck':[put(mus,u+.18*z,pluck(n+(0,4,7)[z] if j%4==0 else n+(0,5,12)[z]),.15*lift,(-.4,0,.4)[z]) for z in range(3)]
                else:put(mus,u,(bell(n+12) if w=='bell' else piano(n)),(.10 if w=='bell' else .2)*lift,(-.3,.3,0)[i%3])
        t+=4.4;j+=1
    P+=[(a+.05,.7),(t1,.85),(t2-.05,1.15),(t2+.1,1.05),(qu-.05,1.25),(qu+1.4,.8),(see-.05,.75),(see+2.2,.9),(max(safe,see+2.3),1.),(b-.8,.85)]
z=V(171)-.3;t=z;j=0
while t<D-1:
    for i,q in enumerate(((50,57,62,66),(55,59,62,67),(57,61,64,69),(47,54,59,62))[j%4]):put(mus,t,pad(q,5.),.32,.4*(i%3-1));put(mus,t,strings(q,4.2,1400,.8,1.),.12,.3*(1-i%3));put(mus,t+.55*i,piano(q+12),.18,(-.3,.3,0)[i%3]);put(mus,t+2.2+.55*i,piano(q+12+(0,0,5,0)[i]),.13,(.3,-.3,0)[i%3])
    t+=4.4;j+=1
P+=[(z,.8),(D,.9)]
HELS=[(V(17)-.2,V(18)-.3),(V(57)+2.6,V(58)-.3),(V(40)+.2,V(40)+3.4),(V(95),V(97)+4.),(V(108)+2.6,V(110)+3.6),(V(123),V(124)-.3)]
STEPS=[(.6,2.2,.08),(V(22),V(22)+4,.09),(V(50),V(51),.1),(V(79),V(80)-.2,.11),(V(83),V(83)+2.6,.09),(V(99),V(99)+2.4,.08),(V(101),V(102)+2,.1),(V(113),V(113)+3.4,.09),(V(116),V(117)-.4,.1),(V(129),V(130)-.2,.09),(V(133)+1.6,V(134)+.5,.1),(V(140),V(140)+3.,.09)]
ir=rng.normal(size=(int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0));hall=np.stack([flt(oaconvolve(mus[:,c],ir[:,c])[:N],'hp',140) for c in(0,1)],1);cut_=np.ones(N)
for a,b in QU:
    if b-a>.8:cut_=np.minimum(cut_,1-.35*np.clip((tt-a-.3)/1.6,0,1)*np.clip((b+1.8-tt)/2.,0,1))
cut_=cut_[:,None];mus=(mus+.42*hall)*cut_
arc=env(sorted(P));mus=mus/np.sqrt((mus**2).mean())*arc[:,None]
# no jumps: the slow level of the music may still rise and fall, but only a third as much, and never at once
from scipy.ndimage import gaussian_filter1d as gf
h_=480;q_=(mus**2).mean(1)[:N//h_*h_].reshape(-1,h_).mean(1);L_=10*np.log10(gf(q_,34)+1e-7);md=np.median(L_);G_=gf(np.clip((md-L_)*.8,-8,16),28);mus*=10**(np.interp(np.arange(N),(np.arange(len(G_))+.5)*h_,G_)/20)[:,None]
# ---------------- places
T1={n:(R.T0[i+1] if i+1<len(R.T0) else D) for i,n in enumerate(R.NAME)}
def span(L,g,f=.35):
    e=np.zeros(N)
    for a,b in L:e=np.maximum(e,np.clip((tt-a)/f+1,0,1)*np.clip((b-tt)/f+1,0,1))
    return e*g
S_=lambda *n:[(T0[x],T1[x]) for x in n if x in T0]
w1=flt(rng.normal(size=N),'bp',220,760)*(.62+.38*np.sin(tt*.9)*np.sin(tt*.37+1));w2=flt(rng.normal(size=N),'bp',700,1500)*(.4+.6*np.clip(np.sin(tt*.55+.6),0,1)**2)
wi=np.maximum.reduce([span([(0,V(3)-.2)],.9),span([(V(63),V(68))],.7),span([(V(68),V(75))],.4),span([(V(75),V(81))],.6),span([(V(101),V(108))],.55),span([(V(111),V(123))],.45),span([(V(128),V(134))],.7),span([(V(135),V(139)+2)],.35),span([(V(140),V(142))],.9),span([(V(142),V(149)-2)],.35),span([(V(150),V(170))],.45),span([(V(36),V(37)+1)],.8)])
wd_=(w1+.55*w2)*wi;fx+=np.stack([wd_,np.roll(wd_,1733)],1)*.34
ra=(flt(rng.normal(size=N),'hp',1800)*.5+flt(rng.normal(size=N),'bp',500,1500)*.5)*np.maximum(span([(V(36),V(37)+1)],1.),span([(V(100)+1,V(108)+1)],.6));fx+=np.stack([ra,np.roll(ra,911)],1)*.13
wa=flt(rng.normal(size=N),'bp',160,900)*(.5+.5*np.sin(tt*.8))**2*np.maximum(span([(V(150),V(156)-.2)],1.),span([(V(161),V(170)+1)],.8));fx+=np.stack([wa,np.roll(wa,2101)],1)*.3
def thunder(d=4.):t=tm(d);x=flt(rng.normal(size=len(t)),'lp',170)*np.exp(-t*1.1)*(1+.6*np.sin(t*9));return x/abs(x).max()
put(fx,V(36)+1.6,thunder(),.7);put(fx,V(36)+3.9,thunder(),.4,.5)
HEL=span(HELS,1.,.6);rot=flt(rng.normal(size=N),'lp',420)*np.clip(np.sin(2*pi_*11*tt),0,1)*HEL;fx+=rot[:,None]*.32
def crunch():t=tm(.2);x=flt(rng.normal(size=len(t)),'bp',700,2600)*np.exp(-t*24)*np.minimum(1,t/.008);return x/abs(x).max()
for a,b,g in STEPS:
    for i,x in enumerate(np.arange(a,b,.52)):put(fx,x,crunch(),g*rng.uniform(.7,1.),.3*(-1)**i)
def whis(d=.55):t=tm(d);f=2450+45*np.sign(np.sin(2*pi_*28*t));return np.sin(2*pi_*np.cumsum(f)/SR)*np.minimum(1,t/.02)*np.clip((d-t)/.06,0,1)
for a in(V(71)+2.,V(71)+2.8):put(fx,a,whis(),.04,.5)
def bip(f,d=.11):t=tm(d);return np.sin(2*pi_*f*t)*np.minimum(1,t/.008)*np.clip((d-t)/.03,0,1)
put(fx,V(75)+1.2,bip(880,.16),.08,.3);put(fx,V(75)+1.42,bip(1175,.2),.08,.3)
def crack():t=tm(.8);x=flt(rng.normal(size=len(t)),'bp',250,2200)*np.exp(-t*9);return x/abs(x).max()
put(fx,V(134)+1.,crack(),.5);put(fx,V(130)+.4,crack(),.35)
def fire_():t=tm(3.);x=flt(rng.normal(size=len(t)),'bp',900,3500)*(rng.uniform(size=len(t))>.9985);x=oaconvolve(x,np.exp(-tm(.01)*900))[:len(t)];return x/abs(x).max()
put(fx,V(91)+2.4,fire_(),.07);put(fx,V(165),fire_(),.07)
def page(d=.6):t=np.linspace(0,1,int(d*SR));x=flt(rng.normal(size=len(t)),'bp',600,3200)*np.exp(-((t-.45)/.2)**2);return x/abs(x).max()
for i in C_:put(fx,T0[R.NAME[i]],page(),.12);put(fx,R.T0[i+1],page(.5),.09)
# ---------------- mix
vo,_=sf.read('vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo=flt(vo,'hp',70);vo+=.25*flt(vo,'bp',90,220);vo/=abs(vo).max();vr=np.sqrt((vo[abs(vo)>.02]**2).mean());v=vo*.74
rms=lambda x:np.sqrt((x**2).mean());en=sosfilt(butter(1,2.2,'lp',fs=SR,output='sos'),abs(vo));duck=(1/(1+3.6*np.clip(en,0,1)*2.2))[:,None]
MG=.74*vr*10**(-9.5/20);mus=np.tanh(mus/rms(mus)*.45)/.45*MG;fx=fx/rms(fx)*.74*vr*10**(-19/20);fade=(np.clip(tt/.5,0,1)*np.clip((D-tt)/1.6,0,1))[:,None]
bg=(mus*duck+fx*(.5+.5*duck))*fade;y=v[:,None]+bg;q=abs(vo)>.02;db=lambda x:20*np.log10(rms(x)+1e-9);print('voice',round(db(v[q]),1),'music under voice',round(db((mus*duck)[q]),1),'music in pauses',round(db((mus*duck)[~q]),1),'storm',round(db(fx[q]),1))
O=int(intro.OFF/24*SR);I=np.zeros((N+O,2));I[:O]=0
for t,m,g in((1.05,50,.9),(1.05,62,.7),(1.3,65,.5),(1.55,69,.5),(1.8,74,.6)):x=piano(m,2.4)*g*MG*.7;i=int(t*SR);x=x[:len(I)-i];I[i:i+len(x)]+=x[:,None]
b=boom()*MG*1.6;i=int(1.05*SR);I[i:i+len(b)]+=b[:,None];x=rise(1.6)*MG*.7;i=O-len(x);I[i:O]+=x[:,None]
sfx.S['page']=lambda:page(.34);sfx.LEN['page']=1.;import cues;io=sfx.mix(int(5*SR),cues.INTRO)*.74*vr*10**(-4.5/20)/.1*1.4;I[:len(io)]+=io
I[O:]+=y;y=np.tanh(I*1.02)/1.02;sf.write('mix4.wav',(y/abs(y).max()*.9).astype(np.float32),SR);np.savez_compressed('parts.npz',v=v[::6],m=(mus*duck).mean(1)[::6]);print('ok',D)
