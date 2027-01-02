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
T0=np.arange(N)/sr
def box(m,d=3.):x=X(d);f=hz(m);return (np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*3.01*f*x)*np.exp(-5*x)+.1*np.sin(2*np.pi*6.2*f*x)*np.exp(-11*x))*np.exp(-1.7*x)*np.minimum(1,x/.006)*np.minimum(1,(d-x)/.3)
def pad(m,d):x=X(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*x*(1+u)+u*900)/k**2.6 for k in(1,2,3) for u in(-.0013,.0016))*np.minimum(1,np.minimum(x/1.3,(d-x)/1.5))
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
def swell(at,d,g):x=X(d);y=sum(np.sin(2*np.pi*f*(1+.05*x/d)*x+i) for i,f in enumerate((110,116.5,164.8,174.6,233,247)));put(fx,lp(y,1400)*(x/d)**2.2*np.minimum(1,(d-x)/.04),at,g)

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

def hz_(m):return hz(m)
def drone(pts,g=1): # low rumble; pts = [(time, level)]
    dr=sum(np.sin(2*np.pi*f*T0+2*np.sin(2*np.pi*.11*k*T0)) for k,f in enumerate((36.7,41.2,55,58.3),1));fx[:]+=lp(dr,160)*np.interp(T0,*zip(*pts))*g
def wind(pts):fx[:]+=bp(R.standard_normal(N),220,750)*(.55+.45*np.sin(2*np.pi*.13*T0))*np.interp(T0,*zip(*pts))
def steps(at,n,dt,g=.2,f=85):[thud(at+i*dt,g,f) for i in range(n)]
def scare(h,g=1):
    rev(h,1.6,.6*g);bow(h,1.25,.17*g,690,1150,7);bow(h+.02,1.2,.10*g,1400,980,5);growl(h,1.35,1.0*g,48);thud(h,1.7*g,42,4);thud(h,1.6*g,34,3);whoosh(h,.5,.35*g)
def tune(mel,har,B,length,end,tr=0,quiet=()):
    """soft music box over a pad; mel = (beat, midi), har = (beat, chord, beats)"""
    r=0
    while .4+r*length*B<end:
        for b,m in mel:
            a=.4+(b+length*r)*B
            if a<end-1 and not any(x<a<y for x,y in quiet):put(mu,box(m+tr-(12 if r%2 else 0)),a+R.uniform(-.015,.015),.2)
        for b,c,n in har:
            a=.1+(b+length*r)*B
            if a<end-1.5:[put(mu,pad(m+tr,min(n*B+1.6,end-a)),a,.05) for m in c]
        r+=1
def mix(h,end,endchord=(60,67,72,75,79)):
    global mu,fx
    for i,m in enumerate(endchord):put(mu,box(m,2.2),end+1.45+i*.07,.17)
    scr(end+.25,1.15,.1)
    M=lp(mu,3000);F_=lp(fx,7500)
    ir=lambda s,d,k:(lambda r:r/np.sqrt((r**2).sum()))(lp(np.random.default_rng(s).standard_normal(int(d*sr))*np.exp(-X(d)*k),4500))
    v,_=sf.read('out/voice.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V/=abs(V).max();VR=fftconvolve(V,ir(4,1.6,4))[:N]*.05
    ev=lp(abs(V),5);a=ev>.05;rms=lambda y:np.sqrt((y[a]**2).mean());db=lambda y:20*np.log10(rms(V*.8)/rms(y))
    M*=rms(V*.8)/rms(M)*10**(-23/20);FX=F_*(1-.68*np.clip(ev/.1,0,1));FX*=np.interp(T0,[h-.9,h-.02,h,h+1.5,h+1.7],[1,1.3,2.1,1.6,1]) if h else 1;FX*=rms(V*.8)/rms(FX)*10**(-14.5/20)
    k=1/max(1,abs(FX).max()/1.35);FX=np.tanh(FX/1.35)*1.35
    out=np.stack([V*.8+VR+M*.85+fftconvolve(M,ir(s,1.6,4))[:N]*.55+FX+fftconvolve(FX,ir(s+5,1.4,4.5))[:N]*.3 for s in(1,2)],1)
    out*=np.minimum(1,(D-T0)/.35)[:,None];hp=abs(FX[int(h*sr):int((h+.8)*sr)] if h else FX).max()/abs(V*.8).max();out=np.tanh(out*1.05);sf.write('out/mix.wav',out,sr)
    print('under the voice: music %.1f dB, effects %.1f dB; scare peak %.2f x voice'%(db(M),db(FX),hp))
    L=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);c=t['cuts'];print(' | '.join('%s %.0f'%(x['scene'],L(FX[int(x['at']*sr):int(y['at']*sr)])-20*np.log10(rms(V*.8))) for x,y in zip(c,c[1:]+[{'at':D}])))
