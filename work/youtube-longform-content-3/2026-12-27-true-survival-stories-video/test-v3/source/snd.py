"""tense score for the test: low drone, heartbeat, short strings that build, hits on the cuts, silence when the phone dies, warm chords when she is found"""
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
dead=V(20)-.05;srch=V(21)-.35;wait=V(26)-.5;turn=V(27)-.35;life=V(28)-.1;c6=T0['card6'];r0=T0['lost'];dk_=T0['dark'];dg=T0['dig'];cv=T0['incave'];ph=T0['call']
def drone(a,b,m,g):x=strings(m,b-a,380,1.5,1.2)+.8*np.sin(2*pi_*hz(m-12)*tm(b-a+1.2))*np.minimum(1,tm(b-a+1.2)/1.5)*np.clip((b-a+1.2-tm(b-a+1.2))/1.2,0,1);put(mus,a,x,g)
drone(0,T0['ten'],38,.5);drone(T0['ten'],c6-.2,38,.42);drone(r0,dk_,38,.42);drone(dk_,cv,36,.6);drone(cv,dead,34,.36);drone(srch,wait,38,.55);drone(wait,turn,33,.34)
# high thin strings: nerves
for a,b,m,g in((V(2)-.4,T0['ten'],74,.10),(V(8),T0['allwhite'],74,.07),(T0['allwhite'],dk_,75,.10),(dk_,dg,77,.10),(V(17),dead,74,.09),(dead+.1,srch-.1,86,.045),(V(22),T0['close'],74,.09),(T0['close'],wait,75,.13),(wait+.2,turn,81,.06)):put(mus,a,strings(m,b-a,3800,1.,.5,.006)*(1+.35*np.sin(2*pi_*7*tm(b-a+.5))),g,.3)
# short strings in eighths that build up and stop
def ost(a,b,notes,g0,g1,bpm=104):
    q=30/bpm;n=int((b-a)/q)
    for i in range(n):u=i/max(1,n-1);s=(1.,.55,.7,.55)[i%4];put(mus,a+i*q,spic(notes[i%len(notes)],u*.8+.2),(g0+(g1-g0)*u**1.3)*s,.35*(1 if i%2 else -1));i%8==0 and put(mus,a+i*q,spic(notes[0]-12,.4),(g0+(g1-g0)*u)*1.1)
ost(T0['ten']+.12,T0['beamq'],[50,53,57,53,50,53,58,53],.16,.34);ost(r0+1.4,dk_-.9,[50,50,57,50,53,50,57,56],.10,.27);ost(dk_,cv-.05,[48,51,55,51,48,51,56,55],.22,.42,112);ost(V(19),dead-.02,[46,50,53,50,46,50,55,53],.10,.24)
ost(srch,V(25)-.2,[50,53,57,53,50,53,58,57],.16,.36,112);ost(V(25)-.2,wait-.05,[50,53,58,53,51,55,60,58],.36,.46,120)
# heartbeat
def beat(a,b,g,bpm):
    t=a
    while t<b:put(mus,t,heart(),g);t+=60/bpm
beat(.3,T0['ten']-.2,.55,58);beat(T0['beamq'],c6-.3,.75,72);beat(cv+.6,dead-.2,.55,62);beat(wait+.3,turn-.2,.62,50)
for x,g in((T0['ten']+.1,.8),(V(5)-.3,.9),(r0,.75),(T0['allwhite'],.55),(dk_+.3,.9),(dg,.8),(dead,.85),(srch,.9),(V(24)-.2,.6),(T0['close'],.7)):put(mus,x,boom(),g)
for x,d,g in((T0['ten'],1.9,.30),(c6,1.3,.26),(dk_+.2,1.8,.32),(cv,1.7,.36),(srch,1.5,.26),(wait,2.4,.42)):put(mus,x-d,rise(d),g)
# the turn: light, then warm major chords
for t,ch in((turn,(45,57,62)),(life,(38,57,62,66)),(life+3.3,(43,55,59,62)),(life+6.6,(45,57,61,64)),(life+9.4,(38,54,57,62,66,69))):
    d=4.6
    for i,m in enumerate(ch):put(mus,t-.1,pad(m,d),.42,.4*(i%3-1));put(mus,t-.1,strings(m+(12 if m<50 else 0),d-1.,1500,.8,1.),.16,.3*(1-i%3))
for i,m in enumerate((74,78,81,79,78,74,76,78,81)):put(mus,life+.1+1.1*i,piano(m),.22,(-.3,.3,0)[i%3])
beat(life,D-3,.22,60)
ir=rng.normal(size=(int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0));hall=np.stack([flt(oaconvolve(mus[:,c],ir[:,c])[:N],'hp',140) for c in(0,1)],1);cut_=np.where((tt>dead+.5)&(tt<srch-.05),np.exp(-(tt-dead-.5)*1.4),1.)[:,None];mus=(mus+.42*hall)*cut_
arc=env([(0,.7),(T0['ten']-.1,1.),(T0['ten']+.1,.9),(T0['beamq'],1.2),(c6,.8),(r0,.7),(T0['allwhite'],.85),(dk_,1.25),(cv-.05,1.6),(cv+.5,.6),(V(19),.6),(dead,.85),(srch-.05,.8),(srch+.05,1.),(T0['close'],1.35),(wait-.05,1.75),(wait+.5,.5),(turn,.55),(life,1.),(life+1.5,1.05),(D,.9)])
mus=mus/np.sqrt((mus**2).mean())*arc[:,None]
# ---------------- place: storm, digging, steps
w1=flt(rng.normal(size=N),'bp',220,760)*(.62+.38*np.sin(tt*.9)*np.sin(tt*.37+1));w2=flt(rng.normal(size=N),'bp',700,1500)*(.4+.6*np.clip(np.sin(tt*.55+.6),0,1)**2)
storm=env([(0,.35),(5,.8),(T0['ten']-.2,.9),(T0['ten']+.1,.06),(T0['beamq'],.4),(c6-.2,.5),(c6,.0),(r0,.4),(T0['allwhite'],.8),(dk_,1.),(cv-.1,1.15),(cv+.35,.28),(ph,.14),(dead,.13),(srch-.1,.13),(srch+.1,.95),(T0['close'],1.),(wait-.05,1.),(wait+.3,.16),(turn,.14),(life,.25),(D,.06)])
wd=(w1+.55*w2)*storm;fx+=np.stack([wd,np.roll(wd,1733)],1)*.34
def scoop():t=tm(.42);x=flt(rng.normal(size=len(t)),'bp',500,3200)*np.exp(-((t-.13)/.075)**2);return x/abs(x).max()
def crunch():t=tm(.2);x=flt(rng.normal(size=len(t)),'bp',700,2600)*np.exp(-t*24)*np.minimum(1,t/.008);return x/abs(x).max()
for i in range(4):put(fx,dg+.12+i/1.55,scoop(),.32,.2)
for a,b,g in((.4,7.,.10),(r0+.5,r0+5,.09),(srch+.3,T0['close']-.3,.15),(T0['found']+.2,T0['found']+1.2,.12)):
    for i,x in enumerate(np.arange(a,b,.52)):put(fx,x,crunch(),g*rng.uniform(.7,1.),.3*(-1)**i)
def bip(f,d=.11):t=tm(d);return np.sin(2*pi_*f*t)*np.minimum(1,t/.008)*np.clip((d-t)/.03,0,1)
for i in range(6):put(fx,V(19)+.8+.16*i,bip(1180),.06,.3)
put(fx,V(17)+.5,bip(880,.16),.09,.3);put(fx,V(17)+.72,bip(1175,.2),.09,.3)
t=tm(.7);z=flt(rng.normal(size=len(t)),'bp',900,3400)*(np.sin(t*90)>.1);put(fx,V(18)+.1,z,.045,.3);put(fx,dead-.45,z[:int(.42*SR)],.06,.3)
rot=flt(rng.normal(size=N),'lp',300)*np.clip(np.sin(2*pi_*11*tt),0,1)*env([(0,0),(T0['beamq']-.1,0),(T0['beamq']+.4,1),(c6-.4,.9),(c6,0),(D,0)]);fx+=rot[:,None]*.3
def page(d=.6):t=np.linspace(0,1,int(d*SR));x=flt(rng.normal(size=len(t)),'bp',600,3200)*np.exp(-((t-.45)/.2)**2);return x/abs(x).max()
put(fx,c6,page(),.16);put(fx,r0,page(.5),.12)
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
