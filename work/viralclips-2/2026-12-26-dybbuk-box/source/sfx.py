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
# ---- more sounds and the composer, shared by all videos
def gate(L):
    p=[]
    for a,b,g in sorted(L):p+=[(a,0),(a+.2,g),(max(a+.21,b-.2),g),(b,0)]
    return p
def lvl(L):q=gate(L);return np.interp(T0,[a for a,_ in q],[b for _,b in q])
def noisebed(y,L):fx[:]+=y[:N]*lvl(L)
def span(k,g,k2=None): # a scene (or from scene k up to k2) with a level
    c=t['cuts'];i=[x['scene'] for x in c].index(k);b=C[k2] if k2 else (c[i+1]['at'] if i+1<len(c) else D);return (C[k],b,g)
def bell(at,m=84,g=.05):x=X(1.6);f=440*2**((m-69)/12);put(fx,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.76*f*x))*np.exp(-3.2*x),at,g)
def gong(at,m=48,g=.2,d=4.5):x=X(d);f=440*2**((m-69)/12);put(fx,sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-k*x) for r,a,k in((.5,.5,.5),(1,1,.8),(1.19,.5,1),(2,.5,1.4),(2.74,.35,2),(4.1,.2,3)))*np.minimum(1,(d-x)/.4),at,g)
def beep(at,f=1250,g=.05,d=.14):x=X(d);put(fx,np.sin(2*np.pi*f*x)*np.hanning(len(x)),at,g)
def birds(L,g=.03):
    for a,b,*_ in L:
        while a<b-.5:
            for k in range(3):x=X(.09);f=np.linspace(2900+R.random()*500,3700,len(x));put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*np.hanning(len(x)),a+k*.13,g)
            a+=.9+R.random()*1.3
def murmur(a,d,g):n=int(d*sr);y=nz(d)[:n];put(fx,bp(y,220,950)*(.55+.45*np.sin(2*np.pi*3.7*X(d))*np.sin(2*np.pi*1.3*X(d)+1))*fade(n,.3,.3),a,g)
def crickets(L,g=1):x=T0;y=np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*31*x)>0)*(np.sin(2*np.pi*1.15*x)>.1)+.6*np.sin(2*np.pi*4750*x)*(np.sin(2*np.pi*27*x)>0)*(np.sin(2*np.pi*.83*x+2)>.25);fx[:]+=lp(y,6000)*lvl(L)*g*.1
def waves(L):w=lp(nz(D+.1),420)[:N]*(.35+.65*np.sin(np.pi*T0/3.4)**2)+.25*bp(nz(D+.1),500,2200)[:N]*np.sin(np.pi*T0/3.4+.5)**6;noisebed(w,L)
def rainb(L):noisebed(bp(nz(D+.1),900,6500)[:N]*.5*(.85+.15*np.sin(2*np.pi*.3*T0)),L)
def hum(L,f=60):noisebed(np.sin(2*np.pi*f*T0)+.5*np.sin(2*np.pi*2*f*T0+1)+.25*np.sin(2*np.pi*4*f*T0),L)
def fire(L):
    noisebed(lp(nz(D+.1),300)[:N]*.6,L)
    for a,b,g in L:
        z=a
        while z<b:put(fx,bp(nz(.02),900,5000)*np.exp(-X(.02)*200),z,g*(1+3*R.random()));z+=.04+R.random()*.2
def static(at,d,g):n=int(d*sr);y=nz(d)[:n];put(fx,(bp(y,600,2800)*(.45+.55*(np.sin(2*np.pi*5.3*X(d))*np.sin(2*np.pi*3.1*X(d))>0)))*fade(n,.04,.04),at,g)
def typew(at,n,dt=.13,g=.35):
    for i in range(n):a=at+i*dt+R.random()*.03;tick(a,g,1900);thud(a,g*.3,190,40)
def keys(at,n,dt=.11,g=.18):[tick(at+i*dt+R.random()*.04,g,2700+R.random()*900) for i in range(n)]
def shutter(at,g=.5):tick(at,g*3,1600);tick(at+.07,g*2.4,2300)
def knock(at,n=3,g=.7,dt=.32):[(thud(at+i*dt,g,150,26),tick(at+i*dt,g*.8,700)) for i in range(n)]
def drip(at,g=.12):x=X(.16);f=900+900*x/.16;put(fx,np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*22),at,g)
def clock(a,b,g=.8,dt=.5):
    i=0
    while a<b:tick(a,g,1500 if i%2 else 1150);a+=dt;i+=1
def motor(at,d,g,f=62,fo=.6):n=int(d*sr);x=X(d);k=f*(1+.03*np.sin(2*np.pi*.7*x));p=2*np.pi*np.cumsum(k)/sr;put(fx,lp((np.sign(np.sin(p))*.35+np.sin(2*p)*.5+np.sin(3.02*p)*.3)*(.75+.25*np.sin(2*np.pi*23*x)),900)*fade(n,min(.3,d/4),min(fo,d/3)),at,g)
def horn(at,d=2,g=.12,f=98):n=int(d*sr);x=X(d);put(fx,lp(sum(np.sin(2*np.pi*f*k*x+.02*np.sin(2*np.pi*4*x))/k for k in(1,2,3,4,5)),900)*fade(n,.25,.5),at,g)
def morse(at,s,g=.05,f=700,u=.09):
    for c in s:
        if c==' ':at+=u*2;continue
        d=u*(3 if c=='-' else 1);n=int(d*sr);put(fx,np.sin(2*np.pi*f*X(d))*fade(n,.006,.006),at,g);at+=d+u
def gull(at,g=.04):
    for k in range(3):x=X(.32);f=1500-500*(x/.32)+120*np.sin(2*np.pi*14*x);p=2*np.pi*np.cumsum(f)/sr;put(fx,(np.sin(p)+.4*np.sin(2*p))*np.hanning(len(x)),at+k*.38,g*(1-.2*k))
def siren(at,d,g=.04):n=int(d*sr);x=X(d);f=700+260*np.sin(2*np.pi*.45*x);put(fx,lp(np.sin(2*np.pi*np.cumsum(f)/sr)+.3*np.sin(4*np.pi*np.cumsum(f)/sr),2500)*fade(n,.6,.8),at,g)
def door(at,g=.4,d=1.1):creak(at,d,22,46,g);thud(at+d,g*1.6,75,14)
def page(at,g=.3):whoosh(at,.32,g);scr(at+.05,.2,g*.35)
def bubbles(L,g=.05):
    for a,b,*_ in L:
        while a<b:x=X(.08);f=350+R.random()*500;put(fx,np.sin(2*np.pi*(f*x+900*x*x))*np.hanning(len(x)),a,g);a+=.08+R.random()*.3
def tone(at,d,g,f,f2=None,v=0):n=int(d*sr);x=X(d);k=np.linspace(f,f2 or f,n)*(1+v*np.sin(2*np.pi*5.2*x));put(fx,np.sin(2*np.pi*np.cumsum(k)/sr)*fade(n,min(.3,d/4),min(.4,d/3)),at,g)
def flap(at,n,dt=.28,g=.5):[whoosh(at+i*dt,.24,g) for i in range(n)]
def applause(at,d,g):
    for i in range(int(d*70)):put(fx,bp(nz(.02),900,3800)*np.exp(-X(.02)*170),at+R.random()*d,g*R.random())
def boom(at,g=1.2):thud(at,g,40,3.5);put(fx,lp(nz(2.5),180)*np.exp(-X(2.5)*1.6),at,g*1.6)
# a new melody for every video: chord notes walk up and down over a slow progression, fixed by the seed
def music(seed,mood='dark',B=.5,tr=0):
    r=np.random.default_rng(seed);m=dict(Dm=(50,57,62,65),Bb=(46,53,58,62),Gm=(43,55,58,62),Am=(45,52,57,60),F=(41,53,57,60),C=(48,55,60,64),Em=(40,52,55,59),G=(43,50,55,59),A7=(45,52,57,61),D=(50,57,62,66),Bm=(47,54,59,62))
    pr=dict(dark=['Dm Bb Gm A7 Dm Gm A7','Dm Gm Dm A7 Bb Gm A7','Dm Dm Bb A7 Gm A7 Dm'],sad=['Am F C G Am F Am','Dm Bb F C Dm Gm Am','Am Em F C F G Am'],odd=['Em C Am Em G C Em','Am C Em Am F Em Am','Dm F Am Dm C Gm Am'],warm=['C Am F G Am F C','F C Dm Bb F G C','G Em C D G C G'])[mood]
    ch=pr[r.integers(len(pr))].split();rh=[(0,3,4),(0,2,4),(0,3,6),(0,4),(0,3,5)];note=67;mel=[];har=[]
    for i,c in enumerate(ch):
        har.append((i*8,m[c],8));pool=sorted({n%12+o for n in m[c] for o in(60,72)});pool=[n for n in pool if 59<n<77]
        for b in rh[r.integers(5)]:
            w=np.array([np.exp(-abs(abs(n-note)-2.5)/2.2) for n in pool]);note=pool[r.choice(len(pool),p=w/w.sum())];mel.append((i*8+b,note))
    tune(mel,har,B,len(ch)*8,C['end']-.2,tr=tr);return m[ch[0]]
def done(c=None,h=None):mix(h,C['end'],dict(dark=(62,65,69,74,77),sad=(57,64,69,72,76),odd=(59,64,67,71,76),warm=(60,64,67,72,79)).get(c,(60,67,72,75,79)))
_w0=wind
def wind(L):return _w0(gate([x for x in L if len(x)==3]) if any(len(x)==3 for x in L) else L)
ALI={}
def at(scene,w):return next(c['a'] for c in t['chunks'] if c['a']>=C[scene]-.4 and ALI.get(w,w) in c['t'])
def dr(**k):drone([(0,k.pop('open',.1))]+[(C[a],g) for a,g in sorted(k.items(),key=lambda z:C[z[0]])]+[(C['end']-.3,.01),(D,0)])
