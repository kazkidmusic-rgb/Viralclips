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
REVEAL=dict(card10='keeps',card9='hen_',card8='road_',card7='earsm',card6='magnet',card5='tread_',card4='lakew',card3='thought',card2='side',card1='two')
LASTQ=dict(card10=10,card9=22,card8=33,card7=45,card6=54,card5=65,card4=78,card3=92,card2=103,card1=120)
KEY=[0,-2,-5,3,-4,1,-3,2,-6,0]
def make(R,D,N):
    M=np.zeros((N,2));T=dict(zip(R.NAME,R.T0));tt=np.arange(N)/SR;arc=[(0,.7)]
    def put(t,x,g=1.,p=0.):
        i=int(t*SR);j=max(0,-i);i=max(0,i)
        if i<N:x=x[j:j+N-i];M[i:i+len(x),0]+=x*g*math.sqrt((1-p)/2)*1.41;M[i:i+len(x),1]+=x*g*math.sqrt((1+p)/2)*1.41
    def drone(a,b,m,g):x=strings(m,b-a,380,1.5,1.2);t=tm(b-a+1.2);n=min(len(x),len(t));put(a,x[:n]+.7*np.sin(2*pi*hz(m-12)*t[:n])*np.minimum(1,t[:n]/1.5)*np.clip((b-a+1.2-t[:n])/1.2,0,1),g)
    def tik(m,g):t=tm(.09);return np.sin(2*pi*hz(m)*t)*np.exp(-t*60)+.4*flt(rng.normal(size=len(t)),'hp',4000)*np.exp(-t*90)
    def claim(a,b,k,v=0,q3=None):                     # riddle: tiptoe bass, a curious little tune, ticking wood; three beats to guess, then a breath
        q=30/(104,112,98)[v%3];e=(q3 if q3 else b-.4)-.15;n=max(1,int((e-a-.4)/q));B=([38,0,45,0,41,0,45,44],[38,0,41,0,43,0,45,0],[38,45,0,45,37,45,0,44],[38,0,0,41,43,0,45,49])[v%4];Q=([0,0,74,77,0,76,0,73],[74,0,73,74,0,81,0,0],[0,77,0,76,0,74,73,0],[0,0,81,0,79,77,0,76])[(v+1)%4]
        for i in range(n):
            u=i/n;z=a+.4+i*q
            if B[i%8]:put(z,pluck(B[i%8]+12+k),.24+.10*u,-.15)
            if Q[i%8] and (i//8)%2==(v%2 if n>20 else 0) or (Q[i%8] and u>.55):put(z,pluck(Q[i%8]+k),.13+.09*u,.3)
            put(z,tik(96 if i%2 else 91,1),(.012,.02)[i%2]+.025*u,.4*(-1)**i)
        put(a+.3,pad(62+k,e-a),.10);put(a+.3,pad(65+k,e-a),.09)
        if q3:
            for j in range(3):put(q3+j,spic(50+k+j,.5+.2*j),.34+.10*j);put(q3+j+.5,spic(57+k+j,.4+.2*j),.18+.06*j,.2);put(q3+j,pluck(74+k+j),.22)
            put(b-1.5,rise(1.25),.16);arc.extend([(a,.8),(q3-.2,.95),(q3+2.7,1.2),(b-.25,.25),(b,1.),(b+2.5,.75)])
        else:put(b-1.5,rise(1.4),.15);arc.extend([(a-.1,.6),(a+(b-a)*.6,.95),(b-.45,1.15),(b-.2,.35),(b,.95),(b+2.5,.75)])
    def proof(a,b,k):                     # answer: open chords and a light walking pulse
        put(a-.05,boom(1.8),.26);[put(a+.07*z,piano(m+k+12,2.5),.16,.2*(z%2)) for z,m in enumerate((62,66,69,74))];t=a;i=0;C=[(38,57,62,66),(43,55,59,62),(35,54,59,62),(45,57,61,64)]
        while t<b-.6:
            d=min(6.4,b-t+1.2);c=C[i%4]
            for j,m in enumerate(c):put(t-.1,pad(m+k,d+1.),.24,.4*(j%3-1))
            put(t+.02,piano(c[1+i%3]+12+k),.15,-.2);d>4 and put(t+3.2,piano(c[1+(i+1)%3]+12+k),.11,.25)
            for z in range(int(min(6.4,b-t)/.8)):put(t+.8*z,pluck(c[(0,2,1,2)[z%4]]+(12 if z%4==0 else 0)+k),.10*(1.,.6,.8,.6)[z%4],.3*(-1)**z)
            t+=6.4;i+=1
        arc.append((b-.6,.62))
    from base import v,ve
    c10=T['card10'];claim(0,T['rules'],0);proof(T['rules'],c10-.1,0)
    for i,c in enumerate(CARDS):
        a=T[c];b=T[REVEAL[c]];e=T[CARDS[i+1]] if i<9 else T['closing'];put(a+.02,boom((2.6,1.7,3.2)[i%3]),(.75,.45,.6)[i%3]);i%3==0 and put(a-1.1,rise(1.05),.16);i%3==1 and put(a+.05,piano(38+KEY[i],5.),.45);claim(a,b,KEY[i],i,ve(LASTQ[c])+.35);proof(b,e,KEY[i])
    proof(T['closing'],D-2.5,0);arc.append((D,.6))
    for a,b,lo,hi in((v(97)-.1,v(98)-.2,.35,.7),(v(114)-.1,v(115)-.2,.3,.8),(v(125)-.1,v(126)-.15,.2,1.1)):
        arc[:]=[p for p in arc if not a-.5<p[0]<b+.1];arc.extend([(a-.45,.8 if lo>.1 else .2),(a,lo),(b-.05,lo),(b+.05,hi)])
    ir=rng.normal(size=(int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0));M=M+.4*np.stack([flt(oaconvolve(M[:,c],ir[:,c])[:N],'hp',140) for c in(0,1)],1)
    arc.sort();M*=np.interp(tt,[p[0] for p in arc],[p[1] for p in arc])[:,None];r=np.sqrt((M**2).mean());return (np.tanh(M/r*.45)/.45).astype(np.float32)
