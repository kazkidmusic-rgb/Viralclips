import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;D=29.9;N=int(SR*D);rng=np.random.default_rng(3);V=json.load(open('vo_am_michael.json'));st=[v['start'] for v in V];en=[v['end'] for v in V]
vo,_=sf.read('vo_am_michael.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo=sosfilt(butter(2,70,'hp',fs=SR,output='sos'),vo);vo+=.25*sosfilt(butter(2,[90,220],'bp',fs=SR,output='sos'),vo);vo/=abs(vo).max()
mus=np.zeros((N,2));fx=np.zeros((N,2));hz=lambda m:440*2**((m-69)/12)
def put(B,t,x,g=1,p=0):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0 and i>=0:B[i:i+n,0]+=x[:n]*g*np.sqrt((1-p)/2);B[i:i+n,1]+=x[:n]*g*np.sqrt((1+p)/2)
T=lambda d:np.arange(int(d*SR))/SR
def pluck(m,d=1.6):t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t+.3*k)*np.exp(-t*(2.6+1.7*k))/k**1.3 for k in range(1,7))*np.minimum(1,t/.004)
def pad(m,d):t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*k*t*(1+c)+k)/k**1.9 for k in range(1,6) for c in(-.0016,0,.0018));return x*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.8)/3
def drum(f0=95):t=T(.6);return np.sin(2*np.pi*(45*t+(f0-45)*(1-np.exp(-t*28))/28))*np.exp(-t*8)
def shk():t=T(.09);return sosfilt(butter(2,6500,'hp',fs=SR,output='sos'),rng.normal(size=len(t)))*np.exp(-t*50)
BPM=100;b=60/BPM;CH=[(50,[62,66,69,74]),(47,[59,62,66,71]),(43,[59,62,67,74]),(45,[61,64,69,73])];MEL=[78,None,81,83,81,None,78,76,74,None,76,78,81,None,None,None,79,None,78,76,74,None,71,74,76,None,73,76,81,None,None,None]
k=0;t=0
while t<D:
    B,C=CH[k%4];d=4*b
    for m in C[:3]:put(mus,t,pad(m-12,min(d+.6,D-t)),.10,.35*((m%3)-1))
    put(mus,t,pad(B-12,min(d+.3,D-t)),.16)
    for j in range(8):
        put(mus,t+j*b/2,pluck(C[[0,2,1,3,2,1,3,2][j]]),.13,.5*(-1)**j)
        if k>=1:put(mus,t+j*b/2,shk(),.05 if j%2 else .025,.3)
    if k>=1:
        for j,g in((0,1),(1.5,.6),(2,.8),(3.5,.5)):put(mus,t+j*b,drum(),.33*g)
    for j in range(8):
        m=MEL[(k*8+j)%32]
        if m and k>=1:put(mus,t+j*b/2,pluck(m,1.9),.13,-.15)
    t+=d;k+=1
put(mus,D-1.55,pad(50,1.5),.3)
def whoosh(d=.85,hi=2600):
    n=int(d*SR);x=rng.normal(size=n);t=np.linspace(0,1,n);o=np.zeros(n)
    for f,c in((400,.3),(900,.42),(1700,.5),(hi,.56)):o+=sosfilt(butter(2,[f*.7,f*1.4],'bp',fs=SR,output='sos'),x)*np.exp(-((t-c)/.16)**2)
    return o/abs(o).max()
def blub(f,d=.12):t=T(d);return np.sin(2*np.pi*(f*t+f*2.6*t*t/d/2))*np.sin(np.pi*t/d)**1.5
def bell(m,d=1.4):t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*q)*g for r,q,g in((1,3.4,1),(2.76,5.5,.45),(5.4,9,.2)))
CO,CA,CE=st[2]-.25,st[5]-.25,st[7]-.25
sea=sosfilt(butter(2,[180,1500],'bp',fs=SR,output='sos'),rng.normal(size=N));tt=np.arange(N)/SR;g=np.clip((CO-tt)/.5,0,1)*(.6+.4*np.sin(tt*1.7));fx+=(sea*g*.05)[:,None]
uw=sosfilt(butter(2,320,'lp',fs=SR,output='sos'),rng.normal(size=N));fx+=(uw*np.clip((tt-CO)/.5,0,1)*(.7+.3*np.sin(tt*.9))*.12)[:,None]
for x0 in(1.1,3.7,5.2):
    for j in range(2):t=T(.22);f=1500+500*np.sin(np.pi*t/.22);put(fx,x0+j*.27,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.22)**2*(1+.4*np.sin(2*np.pi*55*t)),.045,.6)
for c in(CO,CA,CE):put(fx,c-.42,whoosh(),.5);put(fx,c,drum(130),.6);put(fx,c+.02,bell(81),.1)
for c in(CO+.2,CA+.2):put(fx,c,whoosh(1.4,1200),.2)
for i in range(70):
    x0=rng.uniform(CO,D-.5);put(fx,x0,blub(rng.uniform(260,900),rng.uniform(.06,.15)),rng.uniform(.03,.09),rng.uniform(-.8,.8))
for i in range(22):put(fx,CO+.1+i*.055,blub(rng.uniform(300,800)),.13,-.7+i*.05)
for i in range(3):put(fx,st[3]-.2+.38+i*.24,bell([74,78,81][i]),.17,(-.4,.1,.4)[i])
x0=np.ceil((st[3]+.6)*1.25)/1.25
while x0<CA-.3:put(fx,x0,drum(75),.42);put(fx,x0+.17,drum(65),.25);x0+=.8
r0=st[6]
t=T(.5);put(fx,r0+1.25,np.sin(2*np.pi*(700*t-520*t*t))*np.exp(-t*7),.13)
for i,m in enumerate([62,66,69,74]):put(fx,r0+2.75+i*.17,bell(m+12),.1,.3)
for i,m in enumerate([64,69,73,76]):put(fx,r0+3.6+i*.15,bell(m+12),.1,-.3)
for i,m in enumerate([74,78,81,86,90,93]):put(fx,r0+4.2+i*.085,bell(m+12),.09,-.5+i*.2)
put(fx,st[8]+.55,drum(150),.7);[put(fx,st[8]+.55+i*.05,bell(m),.12) for i,m in enumerate((74,78,81,86))]
ir=rng.normal(size=(int(1.6*SR),2))*np.exp(-np.arange(int(1.6*SR))/SR*4)[:,None];ir/=np.sqrt((ir**2).sum(0));w=np.stack([fftconvolve(mus[:,c],ir[:,c])[:N] for c in(0,1)],1);mus=mus*.8+w*.35
env=sosfilt(butter(1,3,'lp',fs=SR,output='sos'),abs(vo));duck=1/(1+7*np.clip(env,0,1))
mus/=abs(mus).max();fx/=max(1,abs(fx).max());y=vo[:,None]*.72+mus*.36*duck[:,None]+fx*.42*(.45+.55*duck[:,None]);y*=np.clip((D-tt)/.5,0,1)[:,None]**.7*np.clip(tt/.05,0,1)[:,None];y=np.tanh(y*1.1)/1.1;sf.write('mix.wav',y/abs(y).max()*.9,SR);print('ok',abs(y).max())
