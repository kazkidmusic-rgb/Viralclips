import numpy as np,soundfile as sf,json,sys
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
import s1,man
SR=48000;D=s1.END;N=int(SR*D);rng=np.random.default_rng(3)
vo,_=sf.read('vo.wav');vo=resample_poly(vo[:int(D*24000)],2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo=sosfilt(butter(2,70,'hp',fs=SR,output='sos'),vo);vo+=.25*sosfilt(butter(2,[90,220],'bp',fs=SR,output='sos'),vo);vo/=abs(vo).max()
mus=np.zeros((N,2));fx=np.zeros((N,2));hz=lambda m:440*2**((m-69)/12)
def put(B,t,x,g=1,p=0):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0 and i>=0:B[i:i+n,0]+=x[:n]*g*np.sqrt((1-p)/2);B[i:i+n,1]+=x[:n]*g*np.sqrt((1+p)/2)
T=lambda d:np.arange(int(d*SR))/SR
def pluck(m,d=1.6):t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t+.3*k)*np.exp(-t*(2.6+1.7*k))/k**1.3 for k in range(1,7))*np.minimum(1,t/.004)
def pad(m,d):t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*k*t*(1+c)+k)/k**1.9 for k in range(1,6) for c in(-.0016,0,.0018));return x*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.8)/3
def drum(f0=95):t=T(.6);return np.sin(2*np.pi*(45*t+(f0-45)*(1-np.exp(-t*28))/28))*np.exp(-t*8)
def shk():t=T(.09);return sosfilt(butter(2,6500,'hp',fs=SR,output='sos'),rng.normal(size=len(t)))*np.exp(-t*50)
def whoosh(d=.85,hi=2600):
    n=int(d*SR);x=rng.normal(size=n);t=np.linspace(0,1,n);o=np.zeros(n)
    for f,c in((400,.3),(900,.42),(1700,.5),(hi,.56)):o+=sosfilt(butter(2,[f*.7,f*1.4],'bp',fs=SR,output='sos'),x)*np.exp(-((t-c)/.16)**2)
    return o/abs(o).max()
def blub(f,d=.12):t=T(d);return np.sin(2*np.pi*(f*t+f*2.6*t*t/d/2))*np.sin(np.pi*t/d)**1.5
def bell(m,d=1.4):t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*q)*g for r,q,g in((1,3.4,1),(2.76,5.5,.45),(5.4,9,.2)))
tt=np.arange(N)/SR;nz_=lambda:rng.normal(size=N);bp=lambda x,a,b:sosfilt(butter(2,[a,b],'bp',fs=SR,output='sos'),x)
T0=[a for a,_ in s1.SHOTS]+[D]
def env(a,b,f=.6):return np.clip((tt-a)/f,0,1)*np.clip((b-tt)/f,0,1)
# ---- music: calm opening, light travel groove from number 10, thin and dark in the neon and storm scenes
b=60/96;CH=[(50,[62,66,69,74]),(47,[59,62,66,71]),(43,[59,62,67,74]),(45,[61,64,69,73]),(50,[62,66,69,74]),(42,[61,66,69,73]),(43,[59,62,67,71]),(45,[62,64,69,76])]
MEL=[78,None,None,76,74,None,None,None,71,None,74,None,76,None,None,None,79,None,78,None,74,None,71,None,73,None,76,None,69,None,None,None]
k=0;t=0.
while t<D:
    B,C=CH[k%8];d=4*b;gr=t>T0[4] and not(T0[11]-1<t<T0[13]-1);dr=.6 if T0[11]<t<T0[12] else 1.
    for m in C[:3]:put(mus,t,pad(m-12,min(d+.6,D-t)),.12,.35*((m%3)-1))
    put(mus,t,pad(B-12,min(d+.3,D-t)),.17)
    for j in range(8):
        if j%2==0 or gr:put(mus,t+j*b/2,pluck(C[[0,2,1,3,2,1,3,2][j]]),.12*dr,.5*(-1)**j)
        if gr:put(mus,t+j*b/2,shk(),.045 if j%2 else .02,.3)
    if gr:
        for j,g in((0,.9),(1.5,.45),(2,.65),(3.5,.35)):put(mus,t+j*b,drum(),.26*g)
    for j in range(8):
        m=MEL[(k*8+j)%32]
        if m and(k%4<2 or gr):put(mus,t+j*b/2,pluck(m,2.),.10,-.15)
    t+=d;k+=1
# ---- places
wind=bp(nz_(),250,900)*(.55+.45*np.sin(tt*.7)*np.sin(tt*.31+1));wg=.05*env(0,8.7)+.10*env(T0[6],T0[10])+.07*env(T0[10],T0[11])+.22*env(T0[11],T0[12])+.06*env(T0[13],T0[15])+.14*env(T0[16],T0[18]);fx+=(wind*wg*1.6)[:,None]
rn=bp(nz_(),1800,9000);r2=np.clip(np.sin((tt-T0[15])*2.6-.6),0,1)*env(T0[15],T0[16],.2);rg=.11*env(T0[11]+.5,T0[12]-.1,.8)+.07*r2;fx+=np.stack([rn*rg,np.roll(rn,999)*rg],1)
for x0,g in((T0[11]+1.0,.55),(T0[11]+7.0,.35)):n=int(3.2*SR);x=sosfilt(butter(2,130,'lp',fs=SR,output='sos'),rng.normal(size=n))*np.exp(-np.arange(n)/SR*1.5)*np.minimum(1,np.arange(n)/SR/.05);put(fx,x0,x/abs(x).max(),g)
# ---- footsteps from the drawn feet
def step(wet,g):
    n=int(.16*SR);t=np.arange(n)/SR;x=rng.normal(size=n);x=sosfilt(butter(2,[500,2600] if wet else [300,1900],'bp',fs=SR,output='sos'),x)*np.exp(-t*(20 if wet else 34));x/=abs(x).max();return x*g*rng.uniform(.8,1.1)+(.5*g*np.sin(2*np.pi*(420*t+1500*t*t))*np.exp(-t*30) if wet else .35*g*np.sin(2*np.pi*75*t)*np.exp(-t*40))
import math;ns=0
for q,(a,cl) in enumerate(s1.SHOTS):
    s=cl(.1) if q not in(4,18,2) else None;m=getattr(s,'m',None)
    if m is None:continue
    L=T0[q+1]-a;s=cl(L+.1);m=s.m;pr=[None,None]
    for i in range(int(L*240)):
        for z in(0,1):
            n=math.floor(m.d(i/240)/man.LC+z/2)
            if pr[z] is not None and n>pr[z]:
                x=m.wx(m.d(i/240))
                if -200<x<9000:put(fx,a+i/240,step(q in(0,3),.16*min(1.2,.35+m.s*.55)),1,.1);ns+=1
            pr[z]=n
print('steps',ns)
# ---- cues
def flip(d=.34):
    n=int(d*SR);x=rng.normal(size=n);t=np.linspace(0,1,n);y=sosfilt(butter(2,[1200,7000],'bp',fs=SR,output='sos'),x)*(np.exp(-((t-.35)/.2)**2)*.6+np.exp(-((t-.9)/.05)**2));return y/abs(y).max()
def buzz(d):t=T(d);return (np.sign(np.sin(2*np.pi*100*t))*.3+np.sin(2*np.pi*200*t)*.4+np.sin(2*np.pi*1200*t)*.05)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.2)
put(fx,3.0,whoosh(1.5,1400),.45);t=T(1.7);put(fx,5.75,np.sin(2*np.pi*np.cumsum(320+60*np.sin(2*np.pi*6*t))/SR)*np.sin(np.pi*t/1.7)**.6,.13,.4);put(fx,6.85,drum(180),.45);put(fx,7.0,drum(160),.45);put(fx,7.2,blub(900,.18),.2,.4)
for i,x in enumerate((7.42,7.59,7.76)):put(fx,x,whoosh(.3,5000),.16,(-.4,.4,0)[i]);put(fx,x,bell(84+i*4,.8),.09,(-.4,.4,0)[i])
put(fx,8.6,whoosh(.7),.35);put(fx,8.8,bell(62,3),.18);put(fx,10.6,whoosh(.9),.4)
for i in range(8):put(fx,T0[2]+.62+i*.37,flip(),.34,-.2+.05*i)
for i,m in enumerate((74,78,81,86)):put(fx,T0[2]+3.45+i*.07,bell(m,1.6),.13,-.3+.2*i)
put(fx,T0[2]+3.47,drum(140),.55)
for x in(T0[4],T0[5],T0[18]):put(fx,x,flip(.55),.5);put(fx,x-.05,whoosh(.7),.25)
for x in(T0[4]+.45,T0[18]+.45):put(fx,x,drum(130),.8);put(fx,x+.02,bell(81),.12)
put(fx,T0[4]+.72,flip(.2),.35,.4);put(fx,T0[5]+1.18,drum(200),.4,-.4);put(fx,T0[5]+1.2,bell(86,.7),.12,-.4);put(fx,T0[8]+.3,whoosh(1.4,900),.4);put(fx,T0[9]+2.55,whoosh(.35),.18);put(fx,T0[9]+2.95,bell(83,.8),.09)
for j in range(6):put(fx,T0[10]+.59+j*.42,drum(80+8*j),.7);put(fx,T0[10]+.59+j*.42,step(0,.35),1)
for x in(T0[10]+4.25,T0[10]+5.05,T0[11]+4.4,T0[11]+5.9):put(fx,x,blub(620,.09),.16)
for q in range(3):put(fx,T0[12]+.3+.22*q,buzz(3.6-.22*q),.05,(-.4,0,.4)[q]);put(fx,T0[12]+.3+.22*q,bell(74+q*4,1.),.1,(-.4,0,.4)[q])
put(fx,T0[12]+1.9,bell(86,2.),.14);n=int(2.2*SR);put(fx,T0[13]+2.05,bp(rng.normal(size=n),3000,9000)*np.minimum(1,np.arange(n)/SR/.2)*np.exp(-np.arange(n)/SR*.9),.10,.1)
put(fx,T0[14]+.35,blub(300,.25),.25)
for q in(0,1):
    for i in range(12):
        x=(i+.66-q*.5)/1.7
        if .5<x<4.2:t=T(.25);put(fx,T0[14]+x,sum(np.sin(2*np.pi*f*t)*np.exp(-t*r) for f,r in((2100,24),(3350,32),(5200,45)))/3,.12,(-.1,.4)[q])
put(fx,T0[14]+3.0,drum(180),.55);put(fx,T0[14]+3.12,drum(160),.55);put(fx,T0[14]+4.4,flip(.35),.3);put(fx,T0[15]+.1,whoosh(4.2,1600),.3);put(fx,T0[17]+.7,whoosh(2.2,1200),.3)
ir=rng.normal(size=(int(1.6*SR),2))*np.exp(-np.arange(int(1.6*SR))/SR*4)[:,None];ir/=np.sqrt((ir**2).sum(0));w=np.stack([fftconvolve(mus[:,c],ir[:,c])[:N] for c in(0,1)],1);mus=mus*.8+w*.35
en=sosfilt(butter(1,3,'lp',fs=SR,output='sos'),abs(vo));duck=1/(1+7*np.clip(en,0,1));mus/=abs(mus).max();fx/=max(1,abs(fx).max())
y=vo[:,None]*.74+mus*.33*duck[:,None]+fx*.40*(.5+.5*duck[:,None]);y*=np.clip((D-tt)/.6,0,1)[:,None]**.7*np.clip(tt/.05,0,1)[:,None];y=np.tanh(y*1.1)/1.1;sf.write('mix.wav',y/abs(y).max()*.9,SR);print('ok')
