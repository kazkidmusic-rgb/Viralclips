import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
sr=48000;t=json.load(open('out/timing.json'));D=t['dur'];N=int(D*sr);R=np.random.default_rng(11);q=t['lines'];C={c['scene']:c['at'] for c in t['cuts']};A=lambda i:q[i]['start'];Z=lambda i:q[i]['end']
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
lp=lambda x,a:sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
mu=np.zeros(N);fx=np.zeros(N)
def put(b,x,at,g=1):
    i=int(at*sr)
    if 0<=i<N:x=x[:N-i];b[i:i+len(x)]+=x*g
nz=lambda d:R.standard_normal(int(d*sr));X=lambda d:np.arange(int(d*sr))/sr;hz=lambda m:440*2**((m-69)/12)
# music: "Silent Night" (Gruber, 1818, public domain) in a minor key, a slow music box over a quiet pad
def box(m,d=3.):x=X(d);f=hz(m);return (np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*3.01*f*x)*np.exp(-5*x)+.1*np.sin(2*np.pi*6.2*f*x)*np.exp(-11*x))*np.exp(-1.7*x)*np.minimum(1,x/.006)*np.minimum(1,(d-x)/.3)
def pad(m,d):x=X(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*x*(1+u)+u*900)/k**2.6 for k in(1,2,3) for u in(-.0013,.0016))*np.minimum(1,np.minimum(x/1.3,(d-x)/1.5))
B=.86;mel=[(0,79,1.5),(1.5,80,.5),(2,79,1),(3,75,3),(6,79,1.5),(7.5,80,.5),(8,79,1),(9,75,3),(12,86,2),(14,86,1),(15,82,3),(18,84,2),(20,84,1),(21,79,3),(24,80,2),(26,80,1),(27,84,1.5),(28.5,82,.5),(29,80,1),(30,79,1.5),(31.5,80,.5),(32,79,1),(33,75,3)]
har=[(0,[48,55,63]),(3,[48,55,60]),(6,[48,55,63]),(9,[48,55,60]),(12,[43,55,62]),(15,[43,58,62]),(18,[48,55,63]),(21,[48,55,60]),(24,[41,56,60]),(27,[41,56,60]),(30,[48,55,63]),(33,[48,55,60])]
hush=(C['lock']+1.0,A(12)-.1);end=C['end']
for rep in range(3):
    for b,m,_ in mel:
        a=.4+(b+36*rep)*B
        if a<C['turn']+1 and not hush[0]<a<hush[1]:put(mu,box(m-(12 if rep==1 else 0))*(1 if rep<1 else .9),a+R.uniform(-.015,.015),.2)
    for b,c in har:
        a=.1+(b+36*rep)*B
        if a<end-1.5:[put(mu,pad(m,min(3*B+1.6,end-a)),a,.05) for m in c]
for i,m in enumerate([60,67,72,75,79]):put(mu,box(m,2.2),end+1.45+i*.07,.17)
mu=lp(mu,3000)
# effects
def scr(at,d,g):
    n=0
    while n<d:l=.06+R.random()*.08;put(fx,bp(nz(l),2200,7000)*np.sin(np.linspace(0,np.pi,int(l*sr)))**.7,at+n,g*(.6+.6*R.random()));n+=l+.02+R.random()*.03
def thud(at,g=.7,f=62,k=11):x=X(.45);put(fx,np.sin(2*np.pi*(f*x+2.5*(1-np.exp(-x/.03))))*np.exp(-x*k),at,g);put(fx,bp(nz(.09),150,900)*np.exp(-X(.09)*45),at,g*.8)
def crunch(at,g):n=int(.2*sr);put(fx,bp(nz(.2),900,4500)[:n]*np.exp(-X(.2)*16)*(R.random(n)>.6),at,g)
def tick(at,g=.2,f=2600):put(fx,bp(nz(.02),f*.7,f*1.4)*np.exp(-X(.02)*220),at,g*3)
def creak(at,d,f0,f1,g):n=int(d*sr);f=np.linspace(f0,f1,n)*(1+.13*np.sin(np.linspace(0,15,n)));im=((np.cumsum(f)/sr%1)<.06)-.06;put(fx,(bp(im,450,1500)+.5*bp(im,1900,3000))*np.sin(np.linspace(0,np.pi,n))**.5,at,g)
def whoosh(at,d,g):n=int(d*sr);put(fx,bp(nz(d),400,3000)[:n]*np.sin(np.linspace(0,np.pi,n))**2,at,g)
def beat(at,g):thud(at,g,52,14);thud(at+.2,g*.65,46,14)
wind=bp(R.standard_normal(N),220,750)*(.55+.45*np.sin(2*np.pi*.13*np.arange(N)/sr));wl=np.interp(np.arange(N)/sr,[0,C['santa'],C['santa']+.4,C['awake'],C['fire'],end,end+.4,D],[.16,.16,.04,.06,.05,.05,.12,.08]);fx+=wind*wl
scr(0,1.1,.09)
for k,v in{'santa':.4,'awake':.35,'fire':.4,'listen':.35,'stairs':.35,'door':.35,'lookup':.35,'know':.3}.items():scr(C[k],v,.045)
for i in range(7):a=1+2.6*(i+1)/7;thud(a,.55);crunch(a,.25)
for m,a in((84,.35),(88,.5),(91,.65)):put(fx,box(m,1.2),C['santa']+a,.09)
k=C['awake']+.1;i=0
while k<A(3)+.6:tick(k,.17,2600 if i%2 else 2100);k+=.5;i+=1
thud(A(3)+.62,.6,90);[put(fx,box(48,2.4)+.6*box(55.3,2.4),A(3)+.66+j*1.25,.22) for j in range(2)]
for i in range(4):thud(A(3)+1.6+i*.45,.35+.13*i,58);crunch(A(3)+1.65+i*.45,.12)
creak(A(5)+.9,.7,38,30,.2);creak(A(5)+2.5,.6,44,34,.22)
creak(C['door']+.35,1.6,30,58,.32)
[thud(A(7)+.4+j*.42,.16,85) for j in range(4)]
whoosh(A(7)+2.1,.4,.4);thud(A(7)+2.48,.9,70);[thud(A(7)+3.95+j*.22,.25,85) for j in range(4)];thud(A(7)+4.9,.6,60)
for j in range(16):put(fx,bp(nz(.03),900,2600)*np.exp(-X(.03)*90),C['shake']+.05+j*.095+R.random()*.02,.12)
k=C['shake'];
while k<C['behind']:beat(k,.3);k+=.8
tick(A(10)+.3,.25,3000);tick(A(10)+.62,.5,1500);thud(A(10)+.63,.6,120)
k=C['behind']+.1
while k<C['smile']:beat(k,.2);k+=.95
[thud(C['behind']+.5+j*.75,.22,66) for j in range(3)]
for j in range(3):tick(A(12)+1.0+j*1.25,.22,1300);tick(A(12)+1.25+j*1.25,.2,1700)
k=C['know']
while k<Z(18):beat(k,.32);k+=.62
def swell(at,d,g):x=X(d);y=sum(np.sin(2*np.pi*f*(1+.05*x/d)*x+i) for i,f in enumerate((110,116.5,164.8,174.6,233,247)));put(fx,lp(y,1400)*(x/d)**2.2*np.minimum(1,(d-x)/.04),at,g)
swell(C['turn']+.4,Z(18)+.55-C['turn']-.4,.085);creak(A(18)+1.4,1.5,24,48,.2)
h=Z(18)+.55;thud(h,1.7,42,4);x=X(1.4);put(fx,lp(sum(np.sign(np.sin(2*np.pi*f*x)) for f in(155.6,164.8,220,233)),1800)*np.exp(-x*2.8),h,.13);whoosh(h,.5,.35)
scr(end+.25,1.15,.1)
# --- the scarier layer
def fade(n,a,z):i=np.arange(n)/sr;return np.minimum(1,np.minimum(i/a,(n/sr-i)/z)).clip(0)
def growl(at,d,g,f=44):n=int(d*sr);x=X(d);p=np.cumsum(f*(1+.12*np.sin(2*np.pi*.7*x)+.05*np.interp(x,np.linspace(0,d,int(d*18)+2),R.standard_normal(int(d*18)+2))))/sr;y=2*(p%1)-1;y=y*(1+.8*np.sin(2*np.pi*23*x))+.5*nz(d)[:n];put(fx,(bp(y,90,320)+.6*bp(y,480,900)+.25*bp(y,1500,2300))*fade(n,d*.35,d*.3),at,g)
def whisper(at,d,g):
    n=int(d*sr);x=X(d)
    for _ in range(3):
        k=int(d*5.5)+2;e=np.interp(x,np.sort(R.uniform(0,d,k)),R.random(k)*(R.random(k)>.3));c=R.uniform(1100,2100);y=R.standard_normal(n);put(fx,(bp(y,c*.75,c*1.25)+.7*bp(y,3000,6200)*np.roll(e,900))*e*fade(n,.15,.25),at,g)
def bow(at,d,g,f0,f1,k=5): # a shivering string cluster
    n=int(d*sr);x=X(d);y=np.zeros(n)
    for i in range(k):f=np.geomspace(f0,f1,n)*(1+.055*i)*(1+.006*np.sin(2*np.pi*(6+i)*x+i));p=np.cumsum(f)/sr;y+=2*(p%1)-1
    put(fx,(lp(y,4200)-lp(y,350))*fade(n,d*.3,d*.12)*(1+.45*np.sin(2*np.pi*11*x)),at,g)
def breath(at,g,d=1.2):n=int(d*sr);y=nz(d)[:n];put(fx,(bp(y,350,1300)+.4*bp(y,2200,3600))*np.sin(np.linspace(0,np.pi,n))**1.4*(1+.35*np.sin(2*np.pi*27*X(d))),at,g)
def rev(at,d,g):n=int(d*sr);put(fx,(bp(nz(d),200,2600)[:n]+.8*np.sin(2*np.pi*70*X(d)))*np.linspace(0,1,n)**3.5,at-d,g)
def nails(at,d,g):
    n=int(d*sr);x=X(d);y=bp(nz(d),1900,3300)[:n]*(.35+(np.sin(2*np.pi*(34+16*x/d)*x)>0));y+=.35*np.sin(2*np.pi*np.cumsum(2300+500*x/d+90*np.sin(2*np.pi*31*x))/sr);put(fx,y*fade(n,.05,.12),at,g)
def crack(at,g):
    for j in range(3):put(fx,bp(nz(.03),700,4200)*np.exp(-X(.03)*130),at+j*.018+R.random()*.01,g)
    thud(at,g*.35,120,25)
n0=np.arange(N)/sr;dr=sum(np.sin(2*np.pi*f*n0+2*np.sin(2*np.pi*.11*k*n0)) for k,f in enumerate((36.7,41.2,55,58.3),1))
fx+=lp(dr,160)*np.interp(n0,[0,C['santa']-.1,C['santa'],C['awake'],A(3),C['stairs'],C['shake'],C['lock']+1,C['behind'],C['smile'],Z(18),h,h+.1,end],[.1,.14,.02,.05,.10,.16,.14,.07,.17,.19,.26,.26,.05,.03])
for i in range(7):thud(1+2.6*(i+1)/7,.5,40,7)
rev(3.62,.7,.3);bow(3.58,.5,.05,740,790);growl(3.4,.7,.35)
[put(fx,box(36,3)+.7*box(42.3,3),A(3)+.66+j*1.25,.3) for j in range(2)]
nails(A(3)+1.75,.5,.07);[thud(A(3)+1.6+i*.45,.45,42,7) for i in range(4)];breath(A(3)+3.0,.3,1.0)
whisper(C['listen']+.7,2.7,.13)
growl(A(5)-.1,3.6,.42,40);whisper(A(5)+2.0,1.8,.14);breath(Z(5)-.1,.34,.9)
breath(C['door']+1.5,.34,1.3)
rev(A(7)+2.48,1.1,.42);bow(A(7)+2.44,.85,.10,520,880);thud(A(7)+2.48,1.0,38,5)
breath(C['lock']+1.35,.2,.9);breath(C['lock']+2.25,.17,.8)
nails(C['behind']+.55,.75,.10);nails(C['behind']+1.75,.6,.085);[thud(Z(11)+.05+j*.0,.5,60) for j in range(1)]
growl(A(12)+.1,2.6,.42,37);nails(Z(12)+.05,.8,.13);breath(Z(12)+.1,.3,.8)
bow(C['smile'],C['know']-C['smile'],.016,1480,1570,3);whisper(A(16)-.1,2.6,.12);growl(Z(16)-.1,1.0,.4,36)
for j in range(9):crack(A(18)+1.05+j*.235+R.random()*.05,.3+.03*j)
growl(A(18)+1.2,2.6,.5,34);rev(h,1.6,.6)
bow(h,1.25,.17,690,1150,7);bow(h+.02,1.2,.10,1400,980,5);growl(h,1.35,1.0,48);thud(h,1.6,34,3)
fx=lp(fx,7500)
ir=lambda s,d,k:(lambda r:r/np.sqrt((r**2).sum()))(lp(np.random.default_rng(s).standard_normal(int(d*sr))*np.exp(-X(d)*k),4500))
# the voice exactly as in the demo video
v,_=sf.read('out/voice.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V/=abs(V).max();VR=fftconvolve(V,ir(4,1.6,4))[:N]*.05
ev=lp(abs(V),5);a=ev>.05;rms=lambda y:np.sqrt((y[a]**2).mean());db=lambda y:20*np.log10(rms(V*.8)/rms(y))
mu*=rms(V*.8)/rms(mu)*10**(-23/20);FX=fx*(1-.68*np.clip(ev/.1,0,1));FX*=np.interp(np.arange(N)/sr,[h-.9,h-.02,h,h+1.5,h+1.7],[1,1.3,2.1,1.6,1]);FX*=rms(V*.8)/rms(FX)*10**(-14.5/20)
out=np.stack([V*.8+VR+mu*.85+fftconvolve(mu,ir(s,1.6,4))[:N]*.55+FX+fftconvolve(FX,ir(s+5,1.4,4.5))[:N]*.3 for s in(1,2)],1)
out*=np.minimum(1,(D-np.arange(N)/sr)/.35)[:,None];hp=abs(out[int(h*sr):int((h+.6)*sr)]).max();vp=abs(V*.8).max();out=np.tanh(out*1.05)
print('dB under the voice: music',round(db(mu),1),'effects',round(db(FX),1),'final hit peak vs voice peak',round(hp/vp,2))
sf.write('out/mix.wav',out,sr);sf.write('out/fx.wav',FX/rms(V*.8),sr)
