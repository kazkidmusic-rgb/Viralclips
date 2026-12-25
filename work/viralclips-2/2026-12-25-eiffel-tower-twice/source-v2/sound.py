import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve,lfilter
sr=48000;t=json.load(open('src/drawn-timing.json'));w=json.load(open('out/warp.json'));D=w['new'][-1];W=lambda at:float(np.interp(at,w['old'],w['new']));N=int(D*sr);R=np.random.default_rng(7);q=t['lines'];C={c['scene']:c['at'] for c in t['cuts']}
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
lp=lambda x,a:sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
mu=np.zeros(N);fx=np.zeros(N)
def put(b,x,at,g=1):
    i=int((W(at) if b is fx else at)*sr)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=x*g
nz=lambda d:R.standard_normal(int(d*sr));X=lambda d:np.arange(int(d*sr))/sr
hz=lambda m:440*2**((m-69)/12)
def tone(f0,f1,d,h=1):
    x=X(d);f=np.linspace(f0,f1,len(x));p=2*np.pi*np.cumsum(f)/sr;return sum(np.sin(p*k)/k**1.6 for k in range(1,h+1))*np.minimum(1,np.minimum(x/.01,(d-x)/.03))
# --- calm music: soft felt piano over a warm, quiet pad, no drums
def piano(m,d=3.2):
    x=X(d);f=hz(m);y=sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*x)*np.exp(-x*(1.1+.55*k))/k**2.1 for k in range(1,6));return y*np.minimum(1,x/.018)*np.minimum(1,(d-x)/.4)
def pad(m,d):
    x=X(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*x*(1+u)+u*900)/k**2.4 for k in(1,2,3) for u in(-.0012,.0014))*np.minimum(1,np.minimum(x/1.1,(d-x)/1.3))
B=60/72;end=W(C['end']);prog=[(38,[57,62,65,69]),(34,[58,62,65,69]),(43,[58,62,67,70]),(33,[57,61,64,67])]
top=[[(0,77),(2,76)],[(0,74)],[(1,74),(2.5,70)],[(0,73)],[(0,69),(2,74)],[(1,77)],[(0,74),(2,70)],[(0.5,69)]]
k=0
while k*4*B<end-.5:
    o=k*4*B;r,ch=prog[k%4];L=min(4*B+1.3,end+1.2-o)
    for m in[r+12]+ch[:3]:put(mu,pad(m,L),o,.075)
    put(mu,piano(r+12),o,.30)
    for j,m in enumerate([ch[0],ch[2],ch[1],ch[3]]):put(mu,piano(m),o+(j+.5)*B+R.uniform(-.012,.012),.13)
    for b,m in top[k%8]:put(mu,piano(m),o+b*B,.16)
    k+=1
for i,m in enumerate([38,50,57,62,65,69]):put(mu,piano(m,2.0),W(C['end']+1.45)+i*.06,.22)
mu=lp(mu,2200)
# --- effects
def scr(at,d,g):
    n=0
    while n<d:
        l=.06+R.random()*.08;put(fx,bp(nz(l),2200,7500)*np.sin(np.linspace(0,np.pi,int(l*sr)))**.7,at+n,g*(.6+.6*R.random()));n+=l+.02+R.random()*.03
def thud(at,g=.7,f=70):x=X(.35);put(fx,np.sin(2*np.pi*(f*x+3*(1-np.exp(-x/.03))))*np.exp(-x*13),at,g);put(fx,bp(nz(.05),300,2500)*np.exp(-X(.05)*70),at,g*.7)
def pop(at,g=.35,f=420):put(fx,tone(f,f*2.4,.07),at,g)
def bell(at,f,g=.2,d=1.1):x=X(d);put(fx,(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*2.76*f*x)*np.exp(-5*x)+.25*np.sin(2*np.pi*5.4*f*x)*np.exp(-9*x))*np.exp(-4*x),at,g)
def step(at,g=.13):put(fx,bp(nz(.05),200,1400)*np.exp(-X(.05)*75),at,g*4)
def whoosh(at,d=.35,g=.12):n=int(d*sr);put(fx,bp(nz(d),500,3500)[:n]*np.sin(np.linspace(0,np.pi,n))**2,at,g)
def reg(at):bell(at+.09,2100,.22);bell(at+.09,2650,.16);[put(fx,bp(nz(.03),1500,6000)*np.exp(-X(.03)*120),at+k*.045,.4) for k in range(2)]
def whistle(at,d,g=.12):x=X(d);y=np.sin(2*np.pi*np.cumsum(2750+130*np.sin(2*np.pi*32*x))/sr)*(1+.5*np.sin(2*np.pi*32*x));put(fx,(y+bp(nz(d),2000,5000)[:len(x)]*.25)*np.minimum(1,np.minimum(x/.02,(d-x)/.04)),at,g)
scr(0,1.3,.10)
for k,v in{'street':.4,'paper':.35,'disg':.35,'hotel':.45,'scrap':.35,'crowd':.35,'money':.35,'shame':.35,'cafe':.35,'sale':.4}.items():scr(C[k],v,.07)
pop(1.7);reg(1.75);thud(4.12,.6);[step(4.25+k*.11) for k in range(9)]
k=C['street']+.21
while k<C['paper']:step(k,.10);k+=np.pi/7.5
whoosh(C['paper'],.4,.16);[bell(q[2]['start']+2.75+k*.17+R.random()*.05,2900+R.random()*1500,.05,.35) for k in range(12)]
bell(C['idea']+.55,1320,.24,1.4);bell(C['idea']+.62,1760,.18,1.4)
for a in(.75,1.35,1.95):pop(C['disg']+a,.4,330+a*160)
def babble(at,d,g,lo=250,hi=1100):
    n=int(d*sr);y=np.zeros(n)
    for _ in range(9):f=R.uniform(2.5,5.5);y+=bp(R.standard_normal(n),lo*R.uniform(.8,1.3),hi*R.uniform(.8,1.3))*np.clip(np.sin(2*np.pi*f*X(d)[:n]+R.uniform(0,6)),0,1)
    put(fx,y*np.minimum(1,np.minimum(X(d)[:n]/.15,(d-X(d)[:n])/.2)),at,g)
babble(C['hotel'],1.6,.035)
b=q[5]['start']
for k in(1.55,1.75,2.0,2.3,2.55,2.8,3.05):bell(b+k,R.uniform(300,900),.13,.5);put(fx,bp(nz(.12),500,4000)*np.exp(-X(.12)*30),b+k,.16)
thud(b+2.75,.6,55);thud(b+3.4,.8)
n=int(.85*sr);put(fx,bp(nz(.85),3000,8500)[:n]*np.sin(np.linspace(0,np.pi,n))**.6,C['hush']+.5,.10)
babble(C['crowd'],1.9,.10,400,1700);[thud(C['crowd']+.1+k*.39,.25,80) for k in range(5)]
reg(q[7]['start']+1.75);[put(fx,bp(nz(.05),1800,7000)*np.exp(-X(.05)*60),q[7]['start']+2+k*.07,.10) for k in range(12)]
k=C['train'];i=0
while k<C['twist']-.05:put(fx,bp(nz(.11),250,2400)*np.exp(-X(.11)*26),k,.30 if i%4==0 else .16);k+=.115;i+=1
for f in(622,740,932):put(fx,tone(f*.985,f,.75,4),C['train']+.15,.05)
n=int(1.5*sr);x=X(1.5);put(fx,np.sin(2*np.pi*np.cumsum(260+650*(x/1.5)**2+40*np.sin(2*np.pi*7*x))/sr)*np.minimum(1,(1.5-x)/.1),C['twist'],.10);bell(q[10]['start']-.42,1560,.12,.5)
for i,m in enumerate([58,57,56,55]):put(fx,tone(hz(m)*1.01,hz(m)*(.93 if i==3 else .99),.2 if i<3 else .6,7),q[10]['start']+.75+i*.24,.05)
[step(q[10]['start']+2.4+k*.39) for k in range(5)]
whoosh(q[11]['start']+1.15,.3,.16);bell(C['cafe']+.1,1900,.07,.6)
[step(C['sale']+.1+k*.35) for k in range(4)];thud(C['sale']+1.3,.5,90);thud(q[12]['end']-0.47+.08,1.0,60)
whistle(C['chase']+.05,.22);whistle(C['chase']+.35,.55);whistle(q[13]['end']+.1,.22);whistle(q[13]['end']+.38,.7)
k=C['chase']
while k<C['end']-.05:step(k,.13);step(k+.09,.09);k+=.2417
scr(C['end']+.2,1.15,.13);thud(C['end']+1.42,.35,100)
ir=lambda s,d,k:(lambda r:r/np.sqrt((r**2).sum()))(lp(np.random.default_rng(s).standard_normal(int(d*sr))*np.exp(-X(d)*k),4500))
fx=lp(fx,7000)
# the voice exactly as in the demo video: same settings, same slight room
v,_=sf.read('out/voice2.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V/=abs(V).max()
rv=ir(4,1.6,4);VR=fftconvolve(V,rv)[:N]*.05
ev=lp(abs(V),5);a=ev>.05;rms=lambda y:np.sqrt((y[a]**2).mean());db=lambda y:20*np.log10(rms(V*.8)/rms(y))
mu*=rms(V*.8)/rms(mu)*10**(-23/20)                      # music 23 dB under the voice, steady
FX=fx*.55*(1-.55*np.clip(ev/.1,0,1))
out=np.stack([V*.8+VR+mu*.85+fftconvolve(mu,ir(s,1.6,4))[:N]*.5+FX+fftconvolve(FX,ir(s,.7,8))[:N]*.2 for s in(1,2)],1)
out*=np.minimum(1,(D-np.arange(N)/sr)/.3)[:,None];out=np.tanh(out*1.05)
print('dB under the voice: music',round(db(mu),1),'effects',round(db(FX),1))
sf.write('out/mix.wav',out,sr);sf.write('out/music.wav',mu,sr)
