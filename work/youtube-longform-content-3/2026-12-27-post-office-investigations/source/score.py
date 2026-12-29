"""quiet detective jazz for the postal inspectors: walking double bass, brushes, soft vibraphone and a muted lead. A case opens sparse and curious; when it is solved the band plays a warm, full chorus."""
import numpy as np,math
from scipy.signal import butter,sosfilt,oaconvolve
SR=48000;pi=np.pi;rng=np.random.default_rng(11)
flt=lambda x,k,*f:sosfilt(butter(2,f if len(f)>1 else f[0],k,fs=SR,output='sos'),x);tm=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12)
def bass(m,d=.62):t=tm(d);f=hz(m)*(1+.012*np.exp(-t*30));p=2*pi*np.cumsum(f)/SR;return (np.sin(p)+.55*np.sin(2*p)*np.exp(-t*5)+.28*np.sin(3*p)*np.exp(-t*9)+.10*np.sin(4*p)*np.exp(-t*14))*np.exp(-t*2.6)*np.minimum(1,t/.008)*np.clip((d-t)/.06,0,1)
def vibes(m,d=2.8):t=tm(d);f=hz(m);return (np.sin(2*pi*f*t)+.22*np.sin(2*pi*f*4*t)*np.exp(-t*7)+.05*np.sin(2*pi*f*10*t)*np.exp(-t*22))*np.exp(-t*1.7)*(1+.16*np.sin(2*pi*4.6*t))*np.minimum(1,t/.004)*np.clip((d-t)/.2,0,1)
def horn(m,d):
    t=tm(d);f=hz(m)*(1-.012*np.exp(-t*14))*(1+.004*np.sin(2*pi*5.2*t)*np.clip((t-.25)*3,0,1));p=2*pi*np.cumsum(f)/SR;x=sum(a*np.sin(k*p) for k,a in((1,1.),(2,.55),(3,.42),(4,.2),(5,.1)));return flt(x,'lp',1500)*np.minimum(1,t/.07)*np.clip((d-t)/.14,0,1)
def keys(m,d):t=tm(d);f=hz(m);return (np.sin(2*pi*f*t+.5*np.sin(2*pi*f*2*t)*np.exp(-t*4)))*np.exp(-t*.9)*np.minimum(1,t/.012)*np.clip((d-t)/.3,0,1)
def brush(d,g=5.):t=tm(d);return flt(rng.normal(size=len(t)),'bp',2600,7800)*np.exp(-t*g)*np.minimum(1,t/.03)
def hat():t=tm(.07);return flt(rng.normal(size=len(t)),'hp',6500)*np.exp(-t*60)
def low(d=2.4):t=tm(d);f=44+30*np.exp(-t*12);x=np.sin(2*pi*np.cumsum(f)/SR)*np.exp(-t*2.2);return x/abs(x).max()
CARDS=['card%d'%n for n in range(10,0,-1)]
REVEAL=dict(card10='italytown',card9='border',card8='witness',card7='himself',card6='checks',card5='finger',card4='sixteen',card3='fcourt',card2='upit',card1='outhe')
KEY=[0,-2,3,-4,1,-3,2,-5,-1,0];BPM=(96,102,92,100,88,104,98,94,90,96)
# minor swing: (bass line of one bar, chord above it)
CH=[([38,41,45,44],[53,57,60,64]),([43,46,50,49],[53,58,62,65]),([36,40,43,42],[52,57,58,64]),([41,45,43,40],[53,57,60,64]),([46,45,43,41],[53,57,62,65]),([43,41,40,43],[53,58,62,64]),([45,43,42,40],[55,58,61,64]),([38,45,41,37],[53,57,60,64])]
LEAD=[[(0,74,1.4),(1.67,77,.6),(2.67,76,1.2)],[(.67,74,.5),(1.33,70,.5),(2,69,1.6)],[(1,72,.8),(2,70,.5),(2.67,67,1.2)],[(0,69,2.4)],[(.67,70,.5),(1.33,74,.5),(2,77,1.6)],[(0,76,1.),(1.33,74,.5),(2,70,1.6)],[(.67,73,.5),(1.33,76,.5),(2,79,.6),(2.67,76,1.)],[(0,74,2.8)]]
def make(R,D,N):
    M=np.zeros((N,2));T=dict(zip(R.NAME,R.T0));tt=np.arange(N)/SR;arc=[(0,.75)]
    def put(t,x,g=1.,p=0.):
        i=int(t*SR);j=max(0,-i);i=max(0,i)
        if i<N:x=x[j:j+N-i];M[i:i+len(x),0]+=x*g*math.sqrt((1-p)/2)*1.41;M[i:i+len(x),1]+=x*g*math.sqrt((1+p)/2)*1.41
    def band(a,b,k,bpm,full,v=0):
        q=60/bpm;n=int((b-a)/q+.85)
        for i in range(n):
            bar=i//4;z=i%4;t=a+i*q;L,C=CH[(bar+v)%8];put(t,bass(L[z]+k),.34 if full or z%2==0 else .20,-.08)
            put(t,brush(.34 if z%2==0 else .2,6 if z%2==0 else 11),.030 if full else .018,.25)
            if z%2==1:put(t+q*2/3,hat(),.030 if full else .016,.35)
            if z==0 or (full and z==2 and bar%2):
                for j,m in enumerate(C):put(t+(.0 if z==0 else q*2/3)+.012*j,keys(m+k,q*(3.2 if z==0 else 1.2)),.055 if full else .034,-.35+.2*j)
            if not full and z==2 and bar%2==0:put(t+q*2/3,vibes(C[(bar//2+1)%4]+12+k),.085,.4);put(t+q*4/3,vibes(C[(bar//2+2)%4]+12+k),.065,.4)
            if full and z==0:
                for s,m,d in LEAD[(bar+v)%8]:
                    if t+s*q+d*q<b:(put(t+s*q,vibes(m+k),.12,.3) if (bar//4+v)%2 else put(t+s*q,horn(m-12+k,d*q),.085,-.25))
    band(.2,T['ten'],0,92,False);band(T['ten'],T['card10']-.1,0,96,True,3);arc+=[(T['ten']-.2,.7),(T['ten']+.4,1.),(T['card10']-1.4,.9),(T['card10']-.9,1.5),(T['card10']-.1,1.2)]
    for i,c in enumerate(CARDS):
        a=T[c];b=T[REVEAL[c]];e=T[CARDS[i+1]] if i<9 else T['closing'];k=KEY[i];put(a+.02,low(),.38)
        for j,m in enumerate((62,65,69,76)):put(a+.05+.09*j,vibes(m+k,3.6),.12,-.3+.2*j)
        band(a+1.2,b+.02,k,BPM[i],False,i%8);band(b+.05,e-.1,k,BPM[i],True,(i*3)%8);arc+=[(a,.8),(a+3,.85),(b-.5,.8),(b+.2,1.05),(e-1.4,.95),(e-.9,1.5),(e-.1,1.2)]
    band(T['closing'],D-3.,0,96,True,0);[put(D-3.+.10*j,vibes(m,2.9),.13,-.3+.2*j) for j,m in enumerate((62,65,69,72,76))];arc+=[(T['closing'],1.),(D-.8,.8),(D,.5)]
    from base import v,ve
    # moments where the band makes room: the coffin, the diner, the door that opens, the hours in the dark
    for a,b,lo,hi in((v(3)-.4,v(4)-.2,.3,.8),(v(84)+.9,v(85)-.1,.35,1.1),(v(125)-.1,v(127)-.1,.45,1.),(v(146)-.3,v(151)-.2,.42,.6),(v(153)-.2,v(154)-.25,.2,1.15)):
        arc[:]=[p for p in arc if not a-.95<p[0]<b+.95];lo=max(lo,.5);arc.extend([(a-.9,.8),(a+.2,lo),(b-.5,lo),(b+.9,hi)])
    ir=rng.normal(size=(int(1.3*SR),2))*np.exp(-np.arange(int(1.3*SR))/SR*4.4)[:,None];ir/=np.sqrt((ir**2).sum(0));M=M+.30*np.stack([flt(oaconvolve(M[:,c],ir[:,c])[:N],'hp',220) for c in(0,1)],1)
    arc.sort();M*=np.interp(tt,[p[0] for p in arc],[p[1] for p in arc])[:,None];r=np.sqrt((M**2).mean());return (np.tanh(M/r*.42)/.42).astype(np.float32)
