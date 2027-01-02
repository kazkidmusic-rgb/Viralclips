import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
sr=48000;t=json.load(open('out/timing.json'));D=t['dur'];N=int(D*sr);R=np.random.default_rng(4);q=t['lines'];C={c['scene']:c['at'] for c in t['cuts']}
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
lp=lambda x,a:sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
T=np.arange(N)/sr;mix=np.zeros(N);wet=np.zeros(N)
def put(b,x,at,g=1):
    i=int(at*sr);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
nz=lambda d:R.standard_normal(int(d*sr))
def env(n,a,r):e=np.ones(n);a=int(a*sr);r=int(r*sr);e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
# drone: slowly rising tension
g=np.interp(T,[0,3,15,23,27.6,27.8,D],[.35,.45,.65,.9,1.15,.3,.2])
dr=sum(np.sin(2*np.pi*f*T+np.sin(2*np.pi*.13*k*T))*a for k,(f,a) in enumerate([(55,1),(58.3,.6),(82.5,.5),(110.6,.35),(116.5,.25),(164.8,.12)],1))
wet+=dr*.035*g
wet+=bp(R.standard_normal(N),250,900)*(.5+.5*np.sin(2*np.pi*.17*T))*.05*np.interp(T,[0,2.7,3,10.3,10.8,D],[.3,.3,1,1,.35,.3])
# music box: a slightly wrong lullaby
def bell(f,d=1.8):
    x=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.76*f*x)*np.exp(-6*x)+.2*np.sin(2*np.pi*5.4*f*x)*np.exp(-12*x))*np.exp(-2.6*x)
mel=[76,72,76,79,77,74,71,72,76,72,69,68,71,68,64,63];tm=.25;i=0
while tm<23:
    f=440*2**((mel[i%16]-69+(12 if i%7==0 else 0))/12)*(1+.006*np.sin(i*2.1));put(wet,bell(f),tm,.034);tm+=.62+(.012*i);i+=1
# pencil scratches
def scr(at,d,g):
    n=0
    while n<d:
        l=.07+R.random()*.09;x=bp(nz(l),2200,7500)*np.sin(np.linspace(0,np.pi,int(l*sr)))**.7;put(mix,x,at+n,g*(.6+.6*R.random()));n+=l+.015+R.random()*.03
scr(0,2.35,.085)
for s,d in[(2,.55),(3,.45),(4,.45),(5,.4),(6,.55),(8,.35)]:scr(C[s],d,.1)
def hit(d=1.2,f0=95,f1=38):
    x=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f1*x+(f0-f1)*.06*(1-np.exp(-x/.06))))*np.exp(-x*4.2)
for s,g_ in[(2,.3),(3,.4),(4,.5),(7,.55)]:put(wet,hit(),C[s],g_)
def creak(d,f0,f1):
    n=int(d*sr);f=np.linspace(f0,f1,n)*(1+.13*np.sin(np.linspace(0,17,n))+.05*np.interp(np.arange(n),np.linspace(0,n,40),R.standard_normal(40)));p=np.cumsum(f)/sr;im=((p%1)<.06).astype(float)-.06;return (bp(im,500,1500)+.6*bp(im,1900,3200))*env(n,.08,.2)
put(wet,creak(1.6,28,55),C[3]+.45,.34)      # gate
for k in range(3):put(wet,bp(nz(.16),90,700)*np.exp(-np.arange(int(.16*sr))/sr*38),C[4]+.12+k*.27,.95) # knocks
for k in range(5):put(mix,bp(nz(.03),1800,5000)*np.exp(-np.arange(int(.03*sr))/sr*160),C[4]+1.1+k*.25+R.random()*.06,.32) # handle
# heartbeat, faster to the end
x=16.
while x<27.4:
    put(mix,hit(.35,70,46),x,.3+.02*(x-16));put(mix,hit(.3,62,42),x+.2,.2+.015*(x-16));x+=np.interp(x,[16,27],[1.1,.62])
# breathing inside the wardrobe
for k in range(2):
    put(mix,bp(nz(1),500,1700)*np.sin(np.linspace(0,np.pi,sr))**1.5,C[7]+.15+k*1.45,.13);put(mix,bp(nz(.8),250,900)*np.sin(np.linspace(0,np.pi,int(.8*sr)))**1.5,C[7]+.95+k*1.35,.15)
op=q[10]['start']+.55;put(wet,creak(1.35,24,62),op,.42)
n=int(1.7*sr);e=np.linspace(0,1,n)**3;put(wet,bp(nz(1.7),400,5000)[:n]*e,C[9]-1.7,.17)
# last hit: strings screech + furious scribble
E=D-C[9];n=int(E*sr);x=np.arange(n)/sr
st=sum(np.sign(np.sin(2*np.pi*f*(1+.004*np.sin(2*np.pi*(6+k)*x))*x)) for k,f in enumerate([622,659,698,932,988,1397]));st=bp(st,500,4500)*np.exp(-x*2.4)
put(wet,st,C[9],.085);put(wet,hit(1.6,120,34),C[9],1.0);scr(C[9],.55,.32)
# room
ir=R.standard_normal(int(1.6*sr))*np.exp(-np.arange(int(1.6*sr))/sr*4);ir=lp(ir,4500);ir/=np.sqrt((ir**2).sum())
def room(s):
    r=np.random.default_rng(s).standard_normal(len(ir))*np.exp(-np.arange(len(ir))/sr*4);r=lp(r,4500);r/=np.sqrt((r**2).sum());return fftconvolve(wet,r)[:N]
v,_=sf.read('out/voice.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V/=abs(V).max()
ev=lp(abs(V),6);duck=1-.62*np.clip(ev/.1,0,1)
vr=fftconvolve(V,ir)[:N]*.05
out=np.stack([(mix+wet*.8+room(s)*.4)*duck*.62+V*.8+vr for s in(1,2)],1)
out*=env(N,.01,.35)[:,None];out=np.tanh(out*1.05)
bed=(out[:,0]-V*.84);act=ev>.05;print('voice/bed dB',20*np.log10(np.sqrt((V[act]**2).mean())*.84/np.sqrt((((mix+wet*.8)*duck*.62)[act]**2).mean())))
sf.write('out/mix.wav',out,sr)
