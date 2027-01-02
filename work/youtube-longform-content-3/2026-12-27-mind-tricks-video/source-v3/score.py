"""investigative score: every claim opens with a hit and builds up, a short hush, then the evidence resolves it into calm, clear chords with a light walking pulse"""
import numpy as np,math
from scipy.signal import butter,sosfilt,oaconvolve
SR=48000;pi=np.pi;rng=np.random.default_rng(5)
flt=lambda x,k,*f:sosfilt(butter(2,f if len(f)>1 else f[0],k,fs=SR,output='sos'),x);tm=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12);saw=lambda f,t,ph=0.:2*((f*t+ph)%1)-1
def strings(m,d,cut=1400,a=.5,r=.8,vib=.004):
    t=tm(d+r);f=hz(m);x=sum(saw(f*(1+q),t+vib/5.5*np.sin(2*pi*(5.1+.3*k)*t+k),rng.uniform()) for k,q in enumerate((-.004,-.0015,.001,.0035)))/4;return flt(flt(x,'lp',cut),'hp',90)*np.minimum(1,t/a)*np.clip((d+r-t)/r,0,1)
def spic(m,g):t=tm(.30);f=hz(m);x=sum(saw(f*(1+q),t,rng.uniform()) for q in(-.004,0,.004))/3;return flt(x,'lp',900+1700*g)*np.minimum(1,t/.006)*np.exp(-t*13)
def pluck(m):t=tm(.6);f=hz(m);return sum(a*np.sin(2*pi*f*k*t)*np.exp(-t*(7+3*k)) for k,a in((1,1.),(2,.5),(3,.25),(4,.1)))*np.minimum(1,t/.004)
def boom(d=2.6):t=tm(d);f=38+52*np.exp(-t*13);x=np.sin(2*pi*np.cumsum(f)/SR)*np.exp(-t*2.1)+.25*flt(rng.normal(size=len(t)),'lp',240)*np.exp(-t*8);return x/abs(x).max()
def rise(d):t=tm(d);u=t/d;return (flt(rng.normal(size=len(t)),'bp',500,2600)*u**2.4*.7+np.sin(2*pi*np.cumsum(180*2**(1.4*u))/SR)*u**3*.3)*np.clip((d-t)/.03,0,1)
def pad(m,d):t=tm(d);f=hz(m);return sum(np.sin(2*pi*f*q*t+i)/(1+i) for i,q in enumerate((1.,1.003,.997,2.001)))*np.sin(pi*np.clip(t/d,0,1))**.7/3
def piano(m,d=4.):t=tm(d);f=hz(m);return sum(a*np.sin(2*pi*f*k*t)*np.exp(-t*(.8+.7*k)) for k,a in((1,1.),(2,.32),(3,.1)))*np.minimum(1,t/.012)
CARDS=['card%d'%n for n in range(10,0,-1)]
REVEAL=dict(card10='pushes',card9='stillwrong',card8='shadow',card7='flashlag',card6='opposite',card5='eyeball',card4='moves',card3='catches',card2='fade2',card1='busy')
KEY=[0,-2,-5,3,-4,1,-3,2,-6,0]
def make(R,D,N):
    M=np.zeros((N,2));T=dict(zip(R.NAME,R.T0));tt=np.arange(N)/SR;arc=[(0,.7)]
    def put(t,x,g=1.,p=0.):
        i=int(t*SR);j=max(0,-i);i=max(0,i)
        if i<N:x=x[j:j+N-i];M[i:i+len(x),0]+=x*g*math.sqrt((1-p)/2)*1.41;M[i:i+len(x),1]+=x*g*math.sqrt((1+p)/2)*1.41
    def drone(a,b,m,g):x=strings(m,b-a,380,1.5,1.2);t=tm(b-a+1.2);n=min(len(x),len(t));put(a,x[:n]+.7*np.sin(2*pi*hz(m-12)*t[:n])*np.minimum(1,t[:n]/1.5)*np.clip((b-a+1.2-t[:n])/1.2,0,1),g)
    def claim(a,b,k,v=0):                     # question: low drone, thin high note, short strings that grow
        drone(a,b,38+k,.42);put(a+1,strings(74+k,b-a-1.2,3400,1.2,.4,.006),.055,.3);q=30/(100,92,108)[v%3];n=int((b-.35-a-.5)/q);P=([50,53,57,53,50,53,58,56],[50,57,53,58,50,57,56,53],[50,50,53,50,57,50,56,53],[62,57,53,57,60,57,53,51])[v%4]
        for i in range(n):u=i/max(1,n-1);put(a+.5+i*q,spic(P[i%8]+k,.2+.5*u),(.08+.20*u**1.3)*(1.,.55,.7,.55)[i%4],.35*(-1)**i)
        v%3!=1 and put(b-1.6,rise(1.5),.20 if v%3==0 else .13);v%3==1 and [put(b-2.2+.55*z,piano(74+k-z),.13,.2) for z in range(4)];arc.extend([(a-.1,.55),(a+.05,.95),(a+(b-a)*.6,.95),(b-.45,1.3),(b-.2,.35),(b,.8),(b+2.5,.62)])
    def proof(a,b,k):                     # answer: open chords and a light walking pulse
        put(a-.05,boom(1.8),.38);t=a;i=0;C=[(38,57,62,66),(43,55,59,62),(35,54,59,62),(45,57,61,64)]
        while t<b-.6:
            d=min(6.4,b-t+1.2);c=C[i%4]
            for j,m in enumerate(c):put(t-.1,pad(m+k,d+1.),.24,.4*(j%3-1))
            put(t+.02,piano(c[1+i%3]+12+k),.15,-.2);d>4 and put(t+3.2,piano(c[1+(i+1)%3]+12+k),.11,.25)
            for z in range(int(min(6.4,b-t)/.8)):put(t+.8*z,pluck(c[(0,2,1,2)[z%4]]+(12 if z%4==0 else 0)+k),.10*(1.,.6,.8,.6)[z%4],.3*(-1)**z)
            t+=6.4;i+=1
        arc.append((b-.6,.62))
    c10=T['card10'];claim(0,T['rules'],0);proof(T['rules'],c10-.1,0)
    for i,c in enumerate(CARDS):
        a=T[c];b=T[REVEAL[c]];e=T[CARDS[i+1]] if i<9 else T['closing'];put(a+.02,boom((2.6,1.7,3.2)[i%3]),(.75,.45,.6)[i%3]);i%3==0 and put(a-1.1,rise(1.05),.16);i%3==1 and put(a+.05,piano(38+KEY[i],5.),.45);claim(a,b,KEY[i],i);proof(b,e,KEY[i])
    proof(T['closing'],D-2.5,0);arc.append((D,.6))
    from base import v,ve,wd
    # while the viewer works on a trick the music steps back; after "did you see the penguin" it comes back
    for a,b,lo,hi in((ve(16),v(17)-.3,.6,.9),(ve(21),v(22)-.3,.6,1.),(ve(32),v(33)-.3,.55,.9),(ve(41),v(42)-.3,.55,1.),(ve(52),v(53)-.3,.5,.9),(ve(64),ve(65)+.3,.45,.18),(ve(65)+.4,v(66)-.3,.18,.5),(ve(79),v(80)-.4,.42,.9),(ve(91),v(92)-.2,.5,.2),(v(92)-.1,v(96)-.3,.2,.6),(ve(103),v(104)-.3,.55,1.1),(ve(114),v(116)-.3,.4,.8),(ve(128),v(129)-.3,.6,.9),(v(134),v(135)-.2,.7,.15),(v(135),wd(135,'penguin')-.05,.08,1.25)):
        arc[:]=[p for p in arc if not a-.5<p[0]<b+.1];arc.extend([(a-.45,.8 if lo>.1 else .2),(a,lo),(b-.05,lo),(b+.05,hi)])
    ir=rng.normal(size=(int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0));M=M+.4*np.stack([flt(oaconvolve(M[:,c],ir[:,c])[:N],'hp',140) for c in(0,1)],1)
    arc.sort();M*=np.interp(tt,[p[0] for p in arc],[p[1] for p in arc])[:,None];r=np.sqrt((M**2).mean());return (np.tanh(M/r*.45)/.45).astype(np.float32)
