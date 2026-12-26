import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;V=json.load(open('voice.json'));INTRO=5.4;OUT=3.6;D=INTRO+40+OUT;N=int(SR*D);rng=np.random.default_rng(3)
vo=np.zeros(N)
for i in range(11):
    x,_=sf.read(f'v{i}.wav');x=resample_poly(x,2,1);t0=.35 if i==0 else INTRO+(i-1)*4+.30;j=int(t0*SR);vo[j:j+len(x)]+=x
vo=sosfilt(butter(2,70,'hp',fs=SR,output='sos'),vo);vo+=.25*sosfilt(butter(2,[90,220],'bp',fs=SR,output='sos'),vo);vo/=abs(vo).max()
mus=np.zeros((N,2));fx=np.zeros((N,2));hz=lambda m:440*2**((m-69)/12)
def put(B,t,x,g=1,p=0):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0 and i>=0:B[i:i+n,0]+=x[:n]*g*np.sqrt((1-p)/2);B[i:i+n,1]+=x[:n]*g*np.sqrt((1+p)/2)
T=lambda d:np.arange(int(d*SR))/SR
def pluck(m,d=1.6):t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t+.3*k)*np.exp(-t*(2.6+1.7*k))/k**1.3 for k in range(1,7))*np.minimum(1,t/.004)
def pad(m,d):t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*k*t*(1+c)+k)/k**1.9 for k in range(1,6) for c in(-.0016,0,.0018));return x*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.8)/3
def drum(f0=95):t=T(.6);return np.sin(2*np.pi*(45*t+(f0-45)*(1-np.exp(-t*28))/28))*np.exp(-t*8)
def shk():t=T(.09);return sosfilt(butter(2,6500,'hp',fs=SR,output='sos'),rng.normal(size=len(t)))*np.exp(-t*50)
BPM=90;b=60/BPM;CH=[(50,[62,66,69,74]),(47,[59,62,66,71]),(43,[59,62,67,74]),(45,[61,64,69,73])];MEL=[78,None,81,83,81,None,78,76,74,None,76,78,81,None,None,None,79,None,78,76,74,None,71,74,76,None,73,76,81,None,None,None]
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

tt=np.arange(N)/SR;S=np.load('sim.npz');uw=sosfilt(butter(2,320,'lp',fs=SR,output='sos'),rng.normal(size=N));fx+=(uw*(.7+.3*np.sin(tt*.9))*np.clip((tt-INTRO)/.4,.25,1)*.12)[:,None]
c=S['c'];st=[i/24 for i in range(1,96) if c[i]>.12 and c[i-1]<=.12];print('jets at',st)
for n in range(10):
    t0=INTRO+n*4;put(fx,t0-.35,whoosh(.7),.30);put(fx,t0,drum(130),.45);put(fx,t0+.02,bell(74+[0,2,4,7,9,12,14,16,19,21][n]),.10)
    for x in st:put(fx,t0+x-.05,whoosh(.8,900),.42,.1)
    for x in(.05,1.05+.45,2.95):
        for q in range(5):put(fx,t0+x+q*.075,blub(rng.uniform(300,800)),.10,-.45)
for n in range(10):put(fx,.05+n*.09,bell(74+[0,2,4,7,9,12,14,16,19,21][n],.8),.10,-.6+n*.13)
for i,m in enumerate((74,78,81,86)):put(fx,D-OUT+.1+i*.09,bell(m),.13)
ir=rng.normal(size=(int(1.6*SR),2))*np.exp(-np.arange(int(1.6*SR))/SR*4)[:,None];ir/=np.sqrt((ir**2).sum(0));w=np.stack([fftconvolve(mus[:,c],ir[:,c])[:N] for c in(0,1)],1);mus=mus*.8+w*.35
env=sosfilt(butter(1,3,'lp',fs=SR,output='sos'),abs(vo));duck=1/(1+7*np.clip(env,0,1))
mus/=abs(mus).max();fx/=max(1,abs(fx).max());y=vo[:,None]*.72+mus*.36*duck[:,None]+fx*.42*(.45+.55*duck[:,None]);y*=np.clip((D-tt)/.5,0,1)[:,None]**.7*np.clip(tt/.05,0,1)[:,None];y=np.tanh(y*1.1)/1.1;sf.write('mix.wav',y/abs(y).max()*.9,SR);print('ok',abs(y).max())
